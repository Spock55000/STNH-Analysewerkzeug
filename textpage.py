"""Reiter „Texte & Vorschau“: im Spiel gesehene Texte suchen, ansehen, korrigieren und gesammelt melden."""
from __future__ import annotations

import flow
import re
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk, messagebox

import preview as pv
import panes
import refuse
import suggestbox
import textdrafts
import textquick
import level
import loclang
import aibutton
import ais
import lang as tool_lang
from lang import tr

STATUS_TAG = {"fehlt EN + DE": "FEHLT_BEIDE", "DE fehlt": "FEHLT_DE", "EN fehlt": "FEHLT_BESCHREIBUNG",
              "unübersetzt": "UNUEBERSETZT"}
STATUS_EN = {"fehlt EN + DE": "missing in English and German", "DE fehlt": "German entry missing",
             "EN fehlt": "English entry missing", "unübersetzt": "German entry is identical to the English text",
             "gleich (Eigenname?)": "German entry is identical to the English text",
             "übersetzt": "wording corrected"}
MANY = 2000                  # so viele Zeilen zeigt „alle fehlenden“ höchstens
RECENT = 8                   # so viele zuletzt angesehene Schlüssel
EXAMPLE = "Trace Fleet Deployments"
STEPS = ("1. Links einen Text eingeben, der dir im Spiel aufgefallen ist, oder seinen Schlüssel.", "2. Hier rechts siehst du dann, wie er im Spiel aussieht und wo er vorkommt.",
         "3. Links unten die Korrektur eintippen. Angefangenes bleibt erhalten, auch nach einem Neustart.", "4. „＋ In die Sammlung“ legt sie in deine Testmod. „→ Bugreport“ meldet am Ende alle zusammen.")
INLINE_LIMIT = 1300          # so viele Zeichen Korrekturen stehen direkt im Beitrag, mehr kommt als Datei


def current_language() -> str:
    """Sprache des Werkzeugs."""
    return tool_lang.current


class TextPage:
    def __init__(self, app, page: ttk.Frame):
        self.app = app
        self.cat: pv.Catalog | None = None
        self.key = ""
        self.info: pv.Info | None = None
        self.lang = app.text_lang                      # die Sprache neben Englisch
        self.orig = dict.fromkeys((self.lang, "english"), "")
        self._imgs: list[tk.PhotoImage] = []           # Referenzen, sonst löscht Tk die Bilder
        self._icons: dict[str, tk.PhotoImage | None] = {}
        self._picture: tuple[str, tk.PhotoImage | None, str] = ("", None, "")
        self._after = None
        self.quick: textquick.Quick | None = None      # für die Vorschläge beim Tippen
        self._reading = False
        self._coming: list = []                              # was noch zu tun ist, sobald der Index wieder da ist, siehe back
        self._translating = ""                         # Schlüssel, für den die lokale KI gerade übersetzt
        self.base = dict(self.orig)                    # was ohne eigene Eingabe in den Feldern stünde: Text der Mod oder der Sammlung
        self.drafts = textdrafts.Store(app.CASES.parent / "staende" / "textentwuerfe.json")

        top = ttk.Frame(page)
        top.pack(fill="x")
        ttk.Label(top, text="Text oder Schlüssel:").pack(side="left")
        self.btn = ttk.Button(top, text="🔎  Suchen", style="Accent.TButton", command=self.search)
        self.btn.pack(side="right")
        self.var_prob = tk.BooleanVar(value=False)
        ttk.Checkbutton(top, text="nur fehlende / unübersetzte", variable=self.var_prob).pack(side="right", padx=8)
        self.var_q = tk.StringVar()
        ent = self.ent = ttk.Entry(top, textvariable=self.var_q)
        ent.pack(side="left", fill="x", expand=True, padx=6)
        ent.bind("<Return>", lambda e: self.search())
        self.box = suggestbox.Box(app, ent, self._suggest, lambda key: self.search(key, exact=True), self._recent, self._forget)
        app._wrapped(ttk.Label(page, style="Muted.TLabel",
                  text="Text so eingeben, wie er im Spiel steht, oder einen Schlüssel. Mit dem Haken und leerem Feld kommen alle fehlenden. "
                       "Alles ohne KI – nur „Lokal übersetzen“ benutzt das lokale Modell.")).pack(fill="x", pady=(4, 6))

        pan = ttk.PanedWindow(page, orient="horizontal")
        panes.Panes(pan, app.scale)
        pan.pack(fill="both", expand=True)
        left = flow.Back(pan, (0, 0, 8, 0))
        right = flow.Back(pan, (8, 0, 0, 0))
        pan.add(left, weight=1)
        pan.add(right, weight=1)

        # --- unten links zuerst packen, damit nichts verdrängt wird
        coll = ttk.Frame(left)
        coll.pack(side="bottom", fill="x")
        ttk.Label(coll, text="Sammlung (liegt in der Testmod, STNH bleibt unverändert)", style="Head.TLabel").pack(
            anchor="w", pady=(8, 2))
        self.lst = tk.Listbox(coll, height=5, relief="flat", highlightthickness=0, selectmode="extended",
                              exportselection=False)
        self.lst.pack(fill="x")
        self.lst.bind("<Double-1>", lambda e: self._open_selected())
        cb = ttk.Frame(coll)
        cb.pack(fill="x", pady=4)
        ttk.Button(cb, text="→ Bugreport", style="Accent.TButton", command=self.to_report).pack(side="right")
        ttk.Button(cb, text="Ansehen", command=self._open_selected).pack(side="left")
        ttk.Button(cb, text="Herausnehmen", command=self.remove).pack(side="left", padx=4)
        ttk.Button(cb, text="✓ im Spiel geprüft", command=lambda: self.mark("ok")).pack(side="left")
        app.texts_extra = getattr(app, "texts_extra", []) + [self.lst]

        edit = ttk.Frame(left)
        edit.pack(side="bottom", fill="x")
        self.var_head = tk.StringVar(value="Korrektur")
        ttk.Label(edit, textvariable=self.var_head, style="Head.TLabel").pack(anchor="w", pady=(8, 2))
        self.txt = {}
        for lang, label in (("english", "Englisch"), (self.lang, "")):
            r = ttk.Frame(edit)
            r.pack(fill="x", pady=1)
            if label:
                ttk.Label(r, text=label, width=14).pack(side="left", anchor="n")
            else:                                      # hier wählt man die andere Sprache. Zur Wahl stehen nur die, zu denen die Mod Texte hat
                self.cmb_lang = ttk.Combobox(r, state="readonly", width=12)
                self.cmb_lang.log_name = "Sprache neben Englisch"
                self.cmb_lang.bind("<<ComboboxSelected>>", lambda e: self._lang_chosen())
                self.cmb_lang.pack(side="left", anchor="n", padx=(0, 6))
            t = app._textbox(r, height=3, mono=False)
            t.master.pack(side="left", fill="x", expand=True)
            t.bind("<KeyRelease>", lambda e: (self._keep(), self._later()))
            self.txt[lang] = t
        eb = ttk.Frame(edit)
        eb.pack(fill="x", pady=4)
        ttk.Button(eb, text="＋ In die Sammlung", style="Accent.TButton", command=self.save).pack(side="left")
        self.btn_tr = aibutton.Button(eb, app, "ollama", other="Übersetzen", text="🖥 Lokal übersetzen", command=self.translate)
        self.btn_tr.pack(side="left", padx=4)
        ttk.Button(eb, text="↺ Original", command=self.reset).pack(side="left")
        self.badge = ttk.Label(eb, text="", style="Badge.TLabel")
        self.badge.pack(side="right")

        self.tree = app._tree(left, [("status", "Status", 130, False), ("key", "Schlüssel", 260, True),
                                     ("de", loclang.name(self.lang), 240, True), ("en", "Englisch", 240, True)], name="texts", picks=("status",), count=True)
        self.tree.configure(height=6, selectmode="browse")
        self.tree.bind("<<TreeviewSelect>>", lambda e: self._picked())
        self.tree.table.extra = self._menu

        ttk.Label(right, text="Vorschau", style="Head.TLabel").pack(anchor="w", pady=(0, 2))
        self.view = app._textbox(right, mono=False)
        self.view.master.pack(fill="both", expand=True)
        app.texts.remove(self.view)                    # immer dunkel wie im Spiel, sonst sind die Farben unlesbar
        v = self.view
        v.configure(bg="#14181f", fg="#e3e3e3", insertbackground="#14181f", selectbackground="#3d5a80",
                    highlightthickness=0, spacing1=2)
        v.tag_configure("title", font=("Segoe UI", 13, "bold"), foreground="#ffffff")
        v.tag_configure("role", font=("Segoe UI", 9, "bold"), foreground="#79b8ff", spacing1=10)
        v.tag_configure("key", font=("Consolas", 9), foreground="#8b949e")
        v.tag_configure("fact", foreground="#8b949e")
        v.tag_configure("cmd", font=("Consolas", 9), foreground="#c9a0ff", underline=True)
        v.tag_configure("bad", foreground="#f85149")
        v.tag_configure("code", font=("Consolas", 9), foreground="#c9d1d9")
        v.tag_configure("link", foreground="#79b8ff", underline=True)
        v.tag_bind("link", "<Enter>", lambda e: v.configure(cursor="hand2"))
        v.tag_bind("link", "<Leave>", lambda e: v.configure(cursor=""))
        self._show_lang()
        self._welcome()
        self.refresh()

    # ---------- Sprache ----------
    @property
    def langs(self) -> tuple:
        return (self.lang, loclang.code(self.lang)), ("english", "EN")

    def _lang_chosen(self):
        want = self.app.loc_langs[self.cmb_lang.current()]
        if want == self.lang:
            return
        if self._translating or self.app._busy:
            self._show_lang()
            refuse.why(self.app, self.app.why_busy())
            return
        self.app.cfg["texts_lang"] = want
        self.app.save_cfg()
        self.use_lang()

    def use_lang(self):
        """Andere Sprache neben Englisch. Angefangenes in der bisherigen bleibt gemerkt und steht nach dem Zurückschalten wieder da."""
        new, old = self.app.text_lang, self.lang
        if new == old:
            self._show_lang()
            return
        self.keep_typed()
        self.lang = new
        for d in (self.txt, self.orig, self.base):
            d[new] = d.pop(old)
        self.cat = self.quick = None
        self._show_lang()
        self.tree.heading("de", text=loclang.name(new))
        self.app.testmod_page.show_lang()
        key, self.key, self.info = self.key, "", None        # sonst schriebe das nächste Merken den Text der alten Sprache unter die neue
        self._res = []
        self.tree.delete(*self.tree.get_children())
        self._empty_fields()
        self._welcome()
        self.refresh()
        if key:
            self.search(key, exact=True)

    def _show_lang(self):
        self.cmb_lang.configure(values=[tr(loclang.name(x)) for x in self.app.loc_langs])
        self.cmb_lang.set(tr(loclang.name(self.lang)))

    def _said(self, status: str) -> str:
        return loclang.adapt(tr(status), self.lang)

    # ---------- Hilfe rechts ----------
    def _clear(self):
        """Vorschau leeren, auch die Verweise darin."""
        v = self.view
        v.delete("1.0", "end")
        v.configure(cursor="")
        for tag in v.tag_names():
            if tag.startswith("go_"):
                v.tag_delete(tag)

    def _link(self, text: str, command, style: str = ""):
        v = self.view
        tag = f"go_{len(v.tag_names())}"
        v.insert("end", text, (style, "link", tag))
        v.tag_bind(tag, "<Button-1>", lambda e: command())

    def _welcome(self):
        """Solange nichts gewählt ist: wofür der Reiter da ist."""
        self._clear()
        v = self.view
        v.insert("end", tr("Falsche oder fehlende Texte finden und melden") + "\n", "title")
        for x in STEPS:
            v.insert("end", tr(x) + "\n")
        own = loclang.OWN.get(current_language())
        if current_language() not in ("de", "en") and own not in self.app.loc_langs:
            v.insert("end", "\n" + tr(f"In deiner Sprache hat die Mod keine Texte. Neben Englisch steht darum: {tr(loclang.name(self.lang))}. Eine andere wählst du links am Feld.") + "\n", "fact")
        v.insert("end", "\n" + tr("Zum Ausprobieren:") + " ")
        self._link(EXAMPLE, lambda: self.search(EXAMPLE))
        v.insert("end", "\n")

    def _nothing(self, q: str, like: list[tuple[str, str]]):
        self.key, self.info = "", None
        self._empty_fields()
        self._clear()
        v = self.view
        v.insert("end", tr("Kein Text gefunden") + "\n", "title")
        if like:
            v.insert("end", tr("Meintest du …?") + "\n", "role")
            for key, text in like:
                self._link(text[:120], lambda key=key: self.search(key, exact=True))
                v.insert("end", f"   {key}\n" if text != key.lower() else "\n", "key")
        v.insert("end", "\n" + tr("Tipp: nur zwei, drei Wörter ohne Zahlen und Namen eingeben. Diese setzt das Spiel erst ein.") + "\n", "fact")

    def _empty_fields(self):
        for lang, _ in self.langs:
            self.orig[lang] = self.base[lang] = ""
            self.app._set_text(self.txt[lang], "")
        self.var_head.set("Korrektur")

    # ---------- Vorschläge beim Tippen ----------
    def _suggest(self, text: str):
        """Im Hintergrund. Zeilen für suggestbox oder eine Meldung."""
        app, index = self.app, self.app.index
        if index is None or not self.quick or self.quick.index is not index:
            mod, game = Path(app.cfg["mod_root"]), Path(app.cfg["game_root"])
            if not (mod / "localisation").is_dir():
                return "Dafür muss unter ⚙ Einstellungen der Ordner der Mod stimmen."
            if not self._reading:
                self._reading = True
                threading.Thread(target=self._read, args=(mod, game if game.is_dir() else None), daemon=True).start()
            return "Die Texte werden gerade eingelesen …"
        return [self._row(index, key) for key in self.quick.find(text)]

    def _read(self, mod: Path, game: Path | None):
        try:
            self.app._ensure_index(mod, game)
            self.quick = textquick.Quick(self.app.with_texts(self.app.index), self.lang)
        finally:
            self._reading = False
            self.app.q.put(("callback", self._ready))

    def _ready(self):
        self.app.var_info.set("Texte eingelesen.")
        if self.box.win and self.quick:                      # die Liste steht noch mit der Meldung da
            self.box.ask()

    def _row(self, index, key: str) -> tuple[str, str, str, str]:
        e, d = (index.entries.get(x, {}).get(key) if index else None for x in ("english", self.lang))
        text = (e or d).text if e or d else ""
        return key, ("✎ " if key in self.drafts.texts else "") + key, textquick.SIGNS.sub("", text).replace("\\n", " ")[:120], self._said(pv.status_of(index, key, self.lang)) if index else ""

    def _recent(self):
        """Angefangenes zuerst, dann zuletzt Angesehenes."""
        keys = dict.fromkeys([*reversed(self.drafts.texts), *(k for k in self.app.cfg.get("texte_recent") or [] if isinstance(k, str))])
        return [self._row(self.app.index, k) for k in list(keys)[:suggestbox.MOST]]

    def _forget(self):
        self.app.set_option("texte_recent", [])

    # ---------- Suche ----------
    def _catalog(self) -> pv.Catalog:
        """Im Hintergrund-Thread aufrufen."""
        app = self.app
        app._ensure_index(self._mod, self._game)
        app.with_texts(app.index)
        if self.cat is None or self.cat.s is not app.search or self.cat.lang != self.lang:
            self.cat = None
            self._icons.clear()
            self.cat = pv.Catalog(app.search, self._game, lambda m: app.q.put(("info", m)), self.lang)
        return self.cat

    @property
    def working(self) -> bool:
        """Liest oder übersetzt gerade im Hintergrund, der Index wird also gebraucht."""
        return bool(self._coming or self._translating or self._reading)

    def back(self, then) -> bool:
        """Liegt der Index noch im Speicher? Nach einer Weile ohne Bedienung geht er (gui.App.let_go), auch wenn diese Seite offen ist. Dann hier im Hintergrund neu lesen und danach then ausführen."""
        if self.cat:
            return True
        self._coming.append(then)
        if len(self._coming) > 1:                            # wird schon gelesen
            return False
        self._mod, self._game = self.app._paths()
        self.app.var_info.set("Die Texte werden gerade eingelesen …")

        def done(why: str = ""):
            todo, self._coming = self._coming, []
            self.app.var_info.set(f"Textsuche fehlgeschlagen: {why}" if why else "Texte eingelesen.")
            for do in () if why else dict.fromkeys(todo):    # dreimal getippt heißt nur einmal zeigen
                do()

        def work():
            try:
                self._catalog()
                self.app.q.put(("callback", done))
            except Exception as exc:  # noqa: BLE001
                why = str(exc) or type(exc).__name__
                self.app.q.put(("callback", lambda: done(why)))
        threading.Thread(target=work, daemon=True).start()
        return False

    def search(self, query: str = "", exact: bool = False):
        app = self.app
        q = (query or self.var_q.get()).strip().strip("„“\"")
        everything = not q and self.var_prob.get()
        if len(q) < 2 and not everything:
            messagebox.showinfo("Texte", "Bitte einen Text oder Schlüssel eingeben (mindestens zwei Zeichen).")
            return
        if getattr(app, "_busy", False):
            refuse.why(app, app.why_busy() if app._beside else "Es läuft gerade noch etwas – bitte kurz warten.")
            return
        self.box.close()
        self.var_q.set(q)
        app.check_mod_version()
        self._mod, self._game = app._paths()
        only = self.var_prob.get() and not exact
        app._set_busy(True, "Suche Text …")

        def work():
            try:
                cat = self._catalog()
                if everything:
                    res = cat.problems()
                    app.q.put(("callback", lambda: self._found(res[:MANY], len(res))))
                    return
                res = [(cat.status(q), q, cat.raw(self.lang, q) or "", cat.raw("english", q) or "")] if exact \
                    else cat.search_text(q, only)
                like = []
                if not res:
                    if not self.quick or self.quick.index is not app.index:
                        self.quick = textquick.Quick(app.index, self.lang)
                    like = self.quick.like(q)
                app.q.put(("callback", lambda: self._found(res, 0, q, like)))
            except Exception as exc:  # noqa: BLE001
                app.q.put(("error", f"Textsuche fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def open_key(self, key: str):
        """Von anderen Reitern: diesen Schlüssel zeigen."""
        if not level.asked(self.app, "👁 Texte & Vorschau"):
            return
        self.app.main.select(self.app.page_text)
        self.search(key, exact=True)

    def relabel(self):
        """Nach einem Sprachwechsel: Statuswörter und Vorschau neu beschriften."""
        for iid, row in zip(self.tree.table.rows(), getattr(self, "_res", [])):
            self.tree.set(iid, "status", self._said(row[0]))
        self.use_lang()
        if self.info:
            self.render()
        else:
            self._welcome()

    def _found(self, res, every: int = 0, q: str = "", like=()):
        """every: So viele gibt es wirklich, wenn nur ein Teil in der Liste steht."""
        self._keep()
        self._res = res
        self.tree.delete(*self.tree.get_children())
        for i, (st, key, de, en) in enumerate(res):
            self.tree.insert("", "end", iid=str(i), tags=(STATUS_TAG.get(st, ""),),
                             values=(self._said(st), self._marked(key), de.replace("\\n", " ")[:160], en.replace("\\n", " ")[:160]))
        self.app._set_busy(False, (f"{every} fehlende oder unübersetzte Texte" + (f", die ersten {len(res)} stehen in der Liste" if every > len(res) else "")) if every else
                           f"{len(res)} Treffer" + (" (nur die besten gezeigt)" if len(res) >= 300 else "") if res else "Kein Text gefunden")
        if res:
            self.tree.selection_set("0")
            self.tree.focus("0")
        else:
            self._nothing(q, list(like))

    def _marked(self, key: str) -> str:
        return ("✎ " if key in self.drafts.texts else "") + key

    def _key_of(self, row: str) -> str:
        return self._res[int(row)][1]

    def _picked(self):
        sel = self.tree.selection()
        if not sel or not self.back(self._picked):
            return
        key = self._key_of(sel[0])
        if self._translating and self.app.locked and key != self._translating:      # die Antwort läuft gerade in das Feld „Deutsch“
            self.tree.selection_set([str(i) for i, r in enumerate(self._res) if r[1] == self._translating])
            refuse.why(self.app, "Erst die Übersetzung abwarten oder abbrechen.")
            return
        self.show(key)

    def _menu(self, m: tk.Menu, row: str):
        """Eigene Punkte oben im Rechtsklick auf einen Treffer."""
        app = self.app
        _, key, de, en = self._res[int(row)]
        m.add_command(label=tr("Schlüssel kopieren"), command=lambda: app.copy_str(key))
        for name, text in ((f"Text kopieren: {loclang.name(self.lang)}", de), ("Englischen Text kopieren", en)):
            m.add_command(label=tr(name), command=lambda text=text: app.copy_str(text), state="normal" if text else "disabled")
        m.add_command(label=tr("Im Fall als Suchbegriff verwenden"), command=lambda: app.add_term(key))
        m.add_separator()

    # ---------- Angefangenes ----------
    def _keep(self):
        """Was getippt und noch nicht in der Sammlung ist, gleich merken. Gespeichert wird kurz danach."""
        if not self.key or self._translating and self.app.locked:
            return                                           # während der Übersetzung schreibt die KI in das Feld
        now = {lang: self._value(lang) for lang, _ in self.langs}
        others = {x: t for x, t in self.drafts.texts.get(self.key, {}).items() if x not in now}      # Angefangenes in einer anderen Sprache
        if self.drafts.put(self.key, others | {lang: t for lang, t in now.items() if t != self._flat(self.base[lang])}):
            for i, r in enumerate(getattr(self, "_res", [])):
                if r[1] == self.key and self.tree.exists(str(i)):
                    self.tree.set(str(i), "key", self._marked(self.key))
            self._heading()

    @staticmethod
    def _flat(text: str) -> str:
        """Wie _value: So käme der Text unverändert aus dem Feld zurück."""
        return text.strip("\n").replace("\r", "").replace("\n", "\\n")

    def keep_typed(self):
        self._keep()
        self.drafts.save()

    def _heading(self):
        mine = self.tm.exists and self.key in self.tm.loc_entries()
        self.var_head.set(f"Korrektur: {self.key}" + ("  (angefangen, noch nicht in der Sammlung)" if self.key in self.drafts.texts else "  (steht schon in der Testmod)" if mine else ""))

    # ---------- Anzeige ----------
    def show(self, key: str):
        cat = self.cat
        self.keep_typed()                                    # was beim vorigen Treffer steht
        self.key = key
        recent = [key] + [k for k in self.app.cfg.get("texte_recent") or [] if k != key]
        self.app.set_option("texte_recent", recent[:RECENT])
        self.info = cat.info(key)
        mine = self.tm.loc_entries().get(key, {}) if self.tm.exists else {}
        for lang, _ in self.langs:
            self.orig[lang] = cat.raw(lang, key) or ""
            self.base[lang] = mine.get(lang) or self.orig[lang]
            self.app._set_text(self.txt[lang], self.drafts.texts.get(key, {}).get(lang, self.base[lang]))
        self._heading()
        self._load_picture()
        self.render()

    def _load_picture(self):
        i = self.info
        if not i.image:
            self._picture = ("", None, i.note)
            return
        try:
            png, w, h = pv.load_image(i.image, i.frame, i.frames)
            img = tk.PhotoImage(data=png)
            room = max(300, self.view.winfo_width() - 30)
            if w > room:
                img = img.subsample(-(-w // room))
            self._picture = (i.image_name, img, i.note)
        except (OSError, ValueError, tk.TclError, IndexError) as exc:
            self._picture = (i.image_name, None, f"⚠ Bild nicht lesbar: {i.image.name} ({exc})")

    def _icon(self, name: str) -> tk.PhotoImage | None:
        name = name.split("|")[0]
        if name not in self._icons:
            img = None
            p, frames, _ = self.cat.sprite("GFX_text_" + name)
            if p:
                try:
                    png, w, h = pv.load_image(p, 1, frames)
                    if h <= 40 and w <= 60:
                        img = tk.PhotoImage(data=png)
                except (OSError, ValueError, tk.TclError, IndexError):
                    pass
            self._icons[name] = img
        return self._icons[name]

    def _later(self):
        if self._after:
            self.app.after_cancel(self._after)
        self._after = self.app.after(300, self.render)

    def _value(self, lang: str) -> str:
        t = self.txt[lang].get("1.0", "end-1c").strip("\n")
        return t.replace("\r", "").replace("\n", "\\n")

    def _write(self, lang: str, text: str):
        v = self.view
        for kind, s, col in self.cat.segments(lang, text):
            if kind == "icon":
                img = self._icon(s)
                if img:
                    v.image_create("end", image=img)
                else:
                    v.insert("end", f"◆{s}", "cmd")
                v.insert("end", " ")
            elif kind == "befehl":
                v.insert("end", s, "cmd")
            else:
                tag = f"c{col}" if col else ""
                if tag:
                    v.tag_configure(tag, foreground=col)
                v.insert("end", s, tag)
        v.insert("end", "\n")

    def render(self):
        self._after = None
        self.drafts.save()
        i, v = self.info, self.view
        if not i or not self.back(self.render):
            return
        self._clear()
        v.insert("end", f"{tr(i.kind)}\n", "title")
        name, img, note = self._picture
        if img:
            v.image_create("end", image=img, pady=6)
            v.insert("end", f"\n{name}\n", "key")
        if note:
            v.insert("end", tr(note) + "\n", "bad" if note.startswith("⚠") else "fact")
        for a, b in i.facts:
            v.insert("end", f"{tr(a)}: ", "fact")
            v.insert("end", tr(b) + "\n")
        fixes = self.tm.loc_entries() if self.tm.exists else {}
        for role, key in i.texts:
            v.insert("end", f"{tr(role)}  ", "role")
            v.insert("end", key + ("  ◀" if key == self.key else "") + "\n", "key")
            for lang, short in self.langs:
                text = self._value(lang) if key == self.key else \
                    fixes.get(key, {}).get(lang) or self.cat.raw(lang, key)
                v.insert("end", f"{short}  ", "fact")
                if text:
                    self._write(lang, text)
                else:
                    v.insert("end", tr("fehlt – im Spiel steht der Schlüssel oder nichts") + "\n", "bad")
        if i.places:
            v.insert("end", tr("Kommt vor in") + "\n", "role")
            for rel, no, line in i.places:
                if self.cat.s is self.app.search:
                    self._link(f"{rel} : {no}", lambda rel=rel, no=no: self.app.show_place(rel, no, self.key), "key")
                    v.insert("end", "\n")
                else:
                    v.insert("end", f"{rel} : {no}\n", "key")
                v.insert("end", f"    {line}\n", "code")
        v.insert("end", "\n" + tr("Lila unterstrichen = setzt das Spiel erst zur Laufzeit ein. "
                                "Nachbildung: Schrift und Aufteilung sind im Spiel anders.") + "\n", "fact")

    def reset(self):
        for lang, _ in self.langs:
            self.app._set_text(self.txt[lang], self.orig[lang])
        self._keep()
        self.render()

    # ---------- Übersetzen ----------
    def translate(self):
        en = self._value("english")
        if not self.key or not en.strip():
            messagebox.showinfo("Übersetzen", "Erst einen Eintrag mit englischem Text auswählen.")
            return
        if not self.back(self.translate):
            return
        engine = ais.pick(self.app, ais.LOCAL)
        if not engine or not self.app.may_ask(engine):
            return
        key, before = self.key, self.txt[self.lang].get("1.0", "end-1c")
        target = self.txt[self.lang]
        self._keep()
        self._translating = key

        def back():
            self._translating = ""
            if self.key == key:
                self.app._set_text(target, before)

        def job(complete):
            try:
                return complete(engine, pv.translation_prompt(self.cat, key, en, self.info))
            except Exception:
                self.app.q.put(("callback", back))
                raise

        def done(text: str):
            self._translating = ""
            if self.key != key:
                return
            text = re.sub(r"(?s)<think>.*?</think>", "", text).strip().strip("`").strip()
            text = re.sub(rf'^(?:{loclang.code(self.lang)}|{loclang.name(self.lang)}|{loclang.english(self.lang)})\s*:\s*', "", text)
            if len(text) > 1 and text[0] in "\"„“" and text[-1] in "\"“”":
                text = text[1:-1]
            text = text.replace("\n", "\\n")
            self.app._set_text(target, text)
            self._keep()
            bad = pv.check_translation(en, text)
            self.app.var_info.set("⚠ Übersetzung prüfen – Spielbefehle stimmen nicht: " + bad if bad else
                                  f"Übersetzungsvorschlag steht im Feld „{tr(loclang.name(self.lang))}“ – bitte lesen und erst dann übernehmen.")
            self.render()
        self.app.run_ai(engine, "", target, self.badge, done, job=job)

    # ---------- Sammlung ----------
    @property
    def tm(self):
        return self.app.testmod_page.tm

    def _case(self, create: bool = False) -> str:
        c = self.app.cfg.get("texte_case", "")
        if not c and create:
            c = self.app.cfg["texte_case"] = "TEXTE-" + time.strftime("%Y-%m-%d_%H%M%S")
            self.app.save_cfg()
        return c

    def _keys(self) -> list[str]:
        case = self._case()
        t = self.tm
        if not case or not t.exists:
            return []
        return [k for k in t.loc_entries() if t.meta("loc", k).get("case") == case]

    def refresh(self):
        self.lst.delete(0, "end")
        if not hasattr(self.app, "testmod_page"):
            return
        if self.app.text_lang != self.lang and hasattr(self.app, "text_page"):      # andere Fassung der Mod, vielleicht mit anderen Sprachen
            self.use_lang()
            return
        t = self.tm
        loc = t.loc_entries() if t.exists else {}
        for k in self._keys():
            mark = {"ok": "✓", "fail": "✗"}.get(t.result("loc", k), "–")
            self.lst.insert("end", f"{mark} {k}  –  " + " | ".join(
                f"{loclang.code(x)}: {t[:70]}" for x, t in loc[k].items() if t))

    def _sel(self) -> list[str]:
        keys = self._keys()
        return [keys[i] for i in self.lst.curselection() if i < len(keys)]

    def _open_selected(self):
        sel = self._sel()
        if sel:
            self.search(sel[0], exact=True)

    def save(self):
        if not self.key:
            messagebox.showinfo("Texte", "Erst links einen Text auswählen.")
            return
        page = self.app.testmod_page
        have = self.tm.loc_entries().get(self.key, {}) if self.tm.exists else {}
        texts = {l: self._value(l) for l, _ in self.langs}
        texts = {l: t for l, t in texts.items() if t.strip() and (t != self.orig[l] or l in have)}
        if not texts:
            messagebox.showinfo("Texte", "Es wurde noch nichts geändert.")
            return
        de, en = self._value(self.lang), self._value("english")
        if self.lang in texts and en.strip():
            bad = pv.check_translation(en, de)
            if bad and not messagebox.askyesno(
                    "Spielbefehle", f"{tr(loclang.name(self.lang))} und Englisch enthalten verschiedene Spielbefehle ([…], $…$, £…£, §):\n\n"
                                    f"{bad}\n\nIm Spiel kann dadurch etwas fehlen. Trotzdem übernehmen?"):
                return
        if not self.orig[self.lang] and not self.orig["english"] and not have and not page.confirm_new(self.key):
            return
        if not page._ensure():
            return
        t = self.tm
        case = self._case(create=True)
        t.set_loc(self.key, texts, case=case)
        other = t.meta("loc", self.key).get("case", "")
        self.app.jlog("Texte: Korrektur gesammelt", "\n".join(f"{l}: {x}" for l, x in texts.items()),
                      meta={"Schlüssel": self.key})
        self.base = {l: t.loc_entries().get(self.key, {}).get(l) or self.orig[l] for l, _ in self.langs}
        self._keep()                                         # jetzt steht es in der Sammlung
        self._heading()
        self.refresh()
        self.render()
        self.app.var_info.set(
            f"In der Sammlung: {self.key} ({len(self._keys())} Texte). Zum Prüfen das Spiel neu starten."
            if other == case else f"{self.key} gehört schon zu einem anderen Fall – dort aktualisiert (unter „Testmod“).")

    def remove(self):
        keys = self._sel()
        if keys and messagebox.askyesno("Sammlung", "Aus der Sammlung und der Testmod nehmen?\n" + "\n".join(keys[:15])):
            for k in keys:
                self.tm.remove_loc(k)
            if self.key in keys:                             # was noch im Feld steht, ist damit wieder nur angefangen
                self.base = dict(self.orig)
                self._keep()
                self._heading()
            self.app.jlog("Texte: herausgenommen", meta={"Schlüssel": ", ".join(keys)})
            self.refresh()

    def mark(self, result: str):
        keys = self._sel()
        if not keys:
            messagebox.showinfo("Sammlung", "Bitte die Texte anklicken, die du im Spiel gesehen hast "
                                            "(Strg/Umschalt für mehrere).")
            return
        for k in keys:
            self.tm.mark("loc", k, result, "")
        self.refresh()

    # ---------- Bugreport ----------
    def to_report(self):
        keys = self._sel() or self._keys()
        if not keys:
            messagebox.showinfo("Sammlung", "Die Sammlung ist leer. Erst Texte korrigieren und "
                                            "„＋ In die Sammlung“ drücken.")
            return
        app, t = self.app, self.tm
        untested = [k for k in keys if t.result("loc", k) != "ok"]
        idx = app.testmod_page._index()
        loc = t.loc_entries()

        def status(k):
            e, d = idx.entries["english"].get(k), idx.entries.get(self.lang, {}).get(k)
            return ("fehlt EN + DE" if not e and not d else "DE fehlt" if not d else "EN fehlt" if not e else
                    "unübersetzt" if e.text == d.text else "übersetzt")
        lines = []
        for k in keys[:12]:
            e = idx.entries.get(self.lang, {}).get(k) or idx.entries["english"].get(k)
            lines.append(f"- `{k}` – {loclang.adapt(STATUS_EN[status(k)], self.lang)}" + (f" (`{e.file.split('/')[-1]}`, line {e.line})" if e else ""))
        if len(keys) > 12:
            lines.append(f"- … and {len(keys) - 12} more, see attached file")
        block = app.testmod_page._loc_block(keys, loc)

        app.new_case()                                 # eigener Fall, nichts wird überschrieben
        case = app.case_id()
        app._set_text(app.txt_desc, f"Lokalisierung – {len(keys)} Textkorrektur(en)")
        page = app.report_page
        page.vars["title"].set(f"Localisation: {len(keys)} text corrections" if len(keys) > 1
                               else f"Localisation: {keys[0]}")
        langs = [l for l in dict.fromkeys((self.lang, "english", *(x for k in keys for x in loc[k]))) if any(loc[k].get(l) for k in keys)]
        page.vars["what_where"].set(", ".join(f"localisation/{l}" for l in langs))
        areas = app.cfg.get("zustaendig", {})
        page.vars["area"].set(f"loc ({areas['loc']})" if "loc" in areas else "")
        page._set(page.txt["problem"], "Texts seen in game that are missing, untranslated or wrong:\n" + "\n".join(lines))
        if len(block) <= INLINE_LIMIT:
            page._set(page.txt["fix"], "Corrected entries:\n" + block)
        else:
            page.files = self._write_files(keys, loc, langs)
            page._set(page.txt["fix"], f"All {len(keys)} corrected entries are attached as .yml "
                                       "(same keys, ready to copy into the localisation files).")
        page.var_tested.set(not untested)
        page.var_log.set(False)
        t.set_case("loc", keys, case)                  # gemeldet: gehört jetzt zu diesem Fall
        page.preview()
        app.main.select(app.page_rep)
        app.jlog("Texte → Bugreport", block, meta={"Schlüssel": len(keys), "ungeprüft": len(untested)})
        app.save_case()
        self.refresh()
        app.var_info.set(f"{len(keys)} Text(e) im Bugreport" + (f" – {len(untested)} davon nicht als im Spiel geprüft "
                         "markiert, der Bericht sagt darum nicht „tested“" if untested else ""))

    def _write_files(self, keys, loc, langs) -> list[Path]:
        folder = self.app.app_dir / "bugreports" / "_anhang"
        folder.mkdir(parents=True, exist_ok=True)
        stamp, out = time.strftime("%Y-%m-%d_%H%M%S"), []
        for lang in langs:
            rows = [f' {k}:0 "{loc[k][lang]}"' for k in keys if loc[k].get(lang)]
            p = folder / f"text_corrections_{stamp}_l_{lang}.yml"
            p.write_text(f"l_{lang}:\n" + "\n".join(rows) + "\n", encoding="utf-8-sig")
            out.append(p)
        return out
