"""Fenster „Einstellungen“ (⚙): links Bereiche, rechts was dazugehört, in allen Stufen dasselbe."""
from __future__ import annotations

import subprocess
import sys
import threading
import time
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import ais
import autosync
import backups
import brand
import cloud
import costs
import debugclean
import editors
import flow
import lang
import locate
import logpanel
import mcpserver
import mcpwin
import modpanel
import look
import newversion
import outlets
import pinwin
import places
import practice
import role
import sample
import seenmark
import standfolder
import tags
import whose
import wrongtext
import zoom
from lang import tr
from online import NotThere
import tips
from tips import tip

EDITIONS = {locate.BETA: "Beta", locate.PUBLIC: "Öffentliche Fassung (Steam-Workshop)"}

ARCHIVE = {"hide": "ausblenden", "show": "immer anzeigen"}

# Name, Einstellung, woran man den richtigen Ordner erkennt
MOD = ("STNH (Ordner mit common, events, localisation)", "mod_root", "localisation")      # gewählt wird er in „Meine Fassungen der Mod“
FOLDERS = (("Stellaris", "game_root", "common"),
           ("Logs (error.log, game.log)", "log_dir", ""), ("Spielstände", "save_root", ""))


def folder_ok(path: str, sub: str = "") -> bool:
    return bool(path.strip()) and (Path(path) / sub).is_dir()


# Bereiche, links in dieser Reihenfolge
PAGES = {"general": "Allgemein", "look": "Aussehen", "folders": "Ordner", "ai": "KI", "cases": "Meldungen", "logs": "Spiel-Logs", "care": "Wartung", "about": "Über A.R.G.U.S."}


class Settings(tk.Toplevel):
    """Links die Bereiche, rechts nur das, was dazugehört. Alles wirkt sofort.
    Gebaut wird ein Bereich erst, wenn ihn jemand ansieht: Alle acht auf einmal kosteten auf einem großen Bildschirm über eine Sekunde."""
    NEED = "settings_need"                                   # [wofür, Breite, Höhe]: So viel braucht der größte Bereich, siehe _fit

    def __init__(self, app, page: str = ""):
        super().__init__(app)
        self.withdraw()                                      # erscheint erst, wenn alles steht
        self.app, s = app, app.scale
        self.title("Einstellungen")
        self.transient(app)
        f = ttk.Frame(self, padding=(14, 14))
        f.pack(fill="both", expand=True)
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(12, 0))
        ttk.Button(low, text="Schließen", command=self.close).pack(side="right")
        self.parts = [k for k in PAGES if k != "ai" or app.expert]      # KI gibt es nur in „Experte“
        self.nav = tk.Listbox(f, width=17, height=len(self.parts), relief="flat", highlightthickness=0, borderwidth=0, activestyle="none", exportselection=False, font=("Segoe UI", 12))
        self.nav.pack(side="left", fill="y", padx=(0, 16))
        self.nav.log_name = "Bereich"
        self.nav.bind("<<ListboxSelect>>", lambda e: self.nav.curselection() and self.open(self.parts[self.nav.curselection()[0]]))
        app.texts_extra.append(self.nav)
        self.nav.bind("<Destroy>", lambda e: self.nav in app.texts_extra and app.texts_extra.remove(self.nav))
        self.stage = ttk.Frame(f)
        self.stage.pack(side="left", fill="both", expand=True)
        self.stage.grid_rowconfigure(0, weight=1)
        self.stage.grid_columnconfigure(0, weight=1)
        self.pages: dict[str, ttk.Frame] = {}
        self.notes: list[ttk.Label] = []
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.close())
        self.now, self.need = "", self._known()
        self.open(page if page in self.parts else app.cfg.get("settings_page") if app.cfg.get("settings_page") in self.parts else "general")
        if not any(self.need):                               # einmal je Version, Sprache, Form und Stufe: Nur so ist bekannt, wie groß das Fenster sein muss
            self.all()
        app.apply_theme()
        self._parts_shown()
        self._fit()
        places.remember(app, self, "settings_size", (self.winfo_reqwidth(), self.winfo_reqheight()))
        self.deiconify()
        self.nav.focus_set()

    # ---------- Bereiche ----------
    def _build(self, key: str):
        """Ein Bereich mit allem, was darin steht."""
        if key not in self.pages:
            page = self.pages[key] = ttk.Frame(self.stage)
            ttk.Label(page, text=PAGES[key], style="Title.TLabel").pack(anchor="w", pady=(0, 6))
            getattr(self, "_page_" + key)(page)
            self._fresh(key)

    def all(self):
        """Jeden Bereich, auch die noch nie gezeigten."""
        for key in self.parts:
            self._build(key)

    def _for(self) -> str:
        """Wovon abhängt, wie groß die Bereiche sind."""
        app = self.app
        return f"{app.TOOL} {lang.current} {app.cfg['form']} {app.scale:.3f} {app.expert} {role.of(app.cfg)}"

    def _known(self) -> tuple[int, int]:
        old = self.app.cfg.get(self.NEED)
        ok = isinstance(old, list) and len(old) == 3 and old[0] == self._for() and all(type(x) is int and 0 < x < 20_000 for x in old[1:])
        return (old[1], old[2]) if ok else (0, 0)

    def open(self, key: str):
        new = key not in self.pages
        self._build(key)
        if key != self.now:
            if self.now:
                self._leave()
                self.pages[self.now].grid_remove()
            self.now = key
            self.pages[key].grid(row=0, column=0, sticky="nsew")
            if new and self.winfo_viewable():                # beim Öffnen des Fensters kommt das erst am Ende
                self._fit()
            if self.app.cfg.get("settings_page") != key:
                self.app.set_option("settings_page", key)
        self.nav.selection_clear(0, "end")
        self.nav.selection_set(self.parts.index(key))
        self.nav.activate(self.parts.index(key))

    def _fit(self):
        """So groß wie der größte Bereich, dann ändert sich beim Wechseln nichts. Die noch nicht gebauten zählen mit dem, was sie beim letzten Mal brauchten."""
        for w in self.pages.values():
            w.grid(row=0, column=0, sticky="nsew")
        self.update_idletasks()
        if "ai" in self.pages:                               # der rollende Bereich sagt sonst erst, wie breit er sein möchte, wenn er zu sehen war
            self.roll.layout()
            self.update_idletasks()
        least = self._known()                                # nach einem Wechsel von Sprache oder Form unbekannt, dann zählt nur, was gebaut ist
        wide, high = max(least[0], *(w.winfo_reqwidth() for w in self.pages.values())), max(least[1], *(w.winfo_reqheight() for w in self.pages.values()))
        for k, w in self.pages.items():
            if k != self.now:
                w.grid_remove()
        if len(self.pages) == len(self.parts) and (wide, high) != least or any(least) and (wide > least[0] or high > least[1]):
            self.app.cfg[self.NEED] = [self._for(), wide, high]      # gespeichert wird es mit dem Platz des Fensters beim Schließen
        self.stage.configure(width=wide, height=high)
        self.stage.grid_propagate(False)
        self.update_idletasks()
        self.minsize(min(self.winfo_reqwidth(), self.winfo_screenwidth()), min(self.winfo_reqheight(), self.winfo_screenheight() - places.bar(self.app)))

    def item(self, page: ttk.Frame, title: str, note: str = "", under: bool = False) -> ttk.Frame:
        """Eine Zeile: links Name und Erklärung, rechts (oder darunter) Platz für die Bedienung. Ergebnis: dieser Platz."""
        s = self.app.scale
        row = ttk.Frame(page)
        row.pack(fill="x")
        line = ttk.Separator(page)
        line.pack(fill="x", pady=(8, 8))
        words = ttk.Frame(row)
        place = ttk.Frame(row)
        if under:
            words.pack(fill="x")
            place.pack(fill="x", pady=(4, 0))
        else:
            place.pack(side="right", padx=(16, 0))
            words.pack(side="left", fill="x", expand=True)
        ttk.Label(words, text=title).pack(anchor="w")
        lbl = ttk.Label(words, text=note, style="Muted.TLabel", wraplength=int((680 if under else 400) * s), justify="left")
        if note:
            lbl.pack(anchor="w")
        place.note, place.line = lbl, line
        return place

    def _switch(self, page, title: str, note: str, key: str, default: bool = True, command=None) -> tk.BooleanVar:
        var = tk.BooleanVar(self, bool(self.app.cfg.get(key, default)))
        box = ttk.Checkbutton(self.item(page, title, note), variable=var, command=command or (lambda: self.app.set_option(key, bool(var.get()))))
        box.log_name = title
        box.pack()
        return var

    def _box(self, place, width: int, choose) -> ttk.Combobox:
        box = ttk.Combobox(place, state="readonly", width=width)
        box.pack()
        box.bind("<<ComboboxSelected>>", lambda e: choose(box.current()))
        return box

    def _page_general(self, page):
        app = self.app
        place = self.item(page, "Sprache", "Gilt für das Werkzeug. Berichte fürs Forum bleiben englisch.")
        self.picker = lang.Picker(place, app._flags, app.set_language, lambda: app.pal)
        self.picker.pack()
        self.row_lang = ttk.Frame(page)
        self.lbl_lang = ttk.Label(self.row_lang, style="Muted.TLabel", wraplength=int(460 * app.scale), justify="left")
        self.lbl_lang.pack(side="left", fill="x", expand=True)
        ttk.Button(self.row_lang, text="✏ Falschen Text melden …", style="Small.TButton", command=lambda: wrongtext.show(app)).pack(side="right", anchor="n", padx=(16, 0))
        self.at_lang = ttk.Frame(page)                       # hält den Platz: Die Zeile steht nur da, wenn es etwas zu sagen gibt
        self.at_lang.pack(fill="x")
        self._lang_note()
        place = self.item(page, "Ich bin", "Ändert nicht, wie viel das Werkzeug zeigt, das tut die Stufe oben im Fenster. Welche Fassungen der Mod du hast, trägst du unter „Ordner“ ein.")
        self.cmb_role = self._box(place, 34, self._choose_role)
        place = self.item(page, "Fassung der Mod", "Welche du gerade spielst und prüfst")
        self.cmb_edition = self._box(place, 34, lambda i: self._choose_edition())
        self.lbl_misfit = ttk.Label(page, wraplength=int(680 * app.scale), justify="left")
        self.lbl_misfit.pack(anchor="w")
        self.var_spell = self._switch(page, "Unbekannte Wörter unterstreichen", "In Titel, Beschreibung und Bugreport. Rechtsklick zeigt Vorschläge.", "spell", command=self._spell)
        self.lbl_spell = ttk.Label(page, style="Muted.TLabel", wraplength=int(680 * app.scale), justify="left")
        self.lbl_spell.pack(anchor="w", pady=(0, 6))
        self.var_after = self._switch(page, "Übersicht nach dem Spielen", "Zeigt nach dem Beenden von Stellaris, was die Partie hinterlassen hat.", "after_game")
        self._spell_state()
        place = self.item(page, "Editor für die Testmod", "Damit öffnen sich deine Kopien. Der eingebaute zeigt die Lösung der Analyse und den Unterschied zum Original daneben.")
        self.cmb_editor = self._box(place, 34, self._choose_editor)
        place = self.item(page, "Hinweise beim Zeigen")
        self.cmb_tip_style = self._box(place, 16, lambda n: self._choose_tip(tips.STYLE, n))
        self.cmb_tip = self._box(place, 8, lambda n: self._choose_tip(tips.SIZE, n))
        self.cmb_tip.log_name, self.cmb_tip_style.log_name = "Größe der Hinweise", "Farbe der Hinweise"
        for box in (self.cmb_tip, self.cmb_tip_style):
            box.pack_configure(side="left", padx=(6, 0))
        tip(self.cmb_tip, "Größe der Hinweise, oder „aus“.")
        tip(self.cmb_tip_style, "„kontrastreich“ hebt den Kasten vom Fenster ab.")

    def _choose_tip(self, key: str, n: int):
        self.app.set_option(key, list(tips.SIZES if key == tips.SIZE else tips.STYLES)[n])

    def _show_tips(self):
        for key, box, names, first in ((tips.SIZE, self.cmb_tip, tips.SIZES, "normal"), (tips.STYLE, self.cmb_tip_style, tips.STYLES, "strong")):
            now = self.app.cfg.get(key)
            box.configure(values=[tr(x) for x in names.values()])
            box.current(list(names).index(now if now in names else first))

    def _lang_note(self):
        text = lang.note(lang.current)
        self.lbl_lang.configure(text=text)
        self.row_lang.pack(fill="x", pady=(0, 10), before=self.at_lang) if text else self.row_lang.pack_forget()

    def _editors(self) -> list[tuple[str, str]]:
        """(Wert, Name) der Auswahl. Ein selbst gewähltes Programm bleibt in der Liste."""
        known, now = editors.found(), str(self.app.cfg.get("editor") or "")
        out = [(editors.OWN, tr("eingebaut")), (editors.WINDOWS, tr("Standard von Windows"))] + [(path, name) for name, path in known.items()]
        if now not in [v for v, _ in out]:
            out.append((now, editors.name(now) + ("" if editors.usable(now) else f" ({tr('fehlt')})")))
        return out + [("?", tr("Anderes Programm …"))]

    def _show_editor(self):
        rows = self._editors()
        self.cmb_editor.configure(values=[n for _, n in rows])
        self.cmb_editor.current([v for v, _ in rows].index(str(self.app.cfg.get("editor") or "")))

    def _choose_editor(self, n: int):
        value = self._editors()[n][0]
        if value == "?":
            value = filedialog.askopenfilename(parent=self, title="Editor wählen", filetypes=[(tr("Programm"), "*.exe")])
            if not value:
                self._show_editor()
                return
            value = str(Path(value))
            if not editors.usable(value):
                messagebox.showinfo("Editor für die Testmod", "Bitte eine .exe auf diesem PC wählen.", parent=self)
                self._show_editor()
                return
        self.app.set_option("editor", value)
        self._show_editor()

    def _page_look(self, page):
        app = self.app
        self.btn_reset = ttk.Button(page, text="Auf Standard zurücksetzen", command=self._reset)
        self.btn_reset.place(relx=1, rely=0, anchor="ne")
        self.btn_looks: dict[tuple[str, str], ttk.Button] = {}
        for key, title, names in (("theme", "Farbe", look.THEME_NAMES), ("form", "Form", look.FORMS)):
            place = self.item(page, title, under=True)
            for n, (value, name) in enumerate(names.items()):
                b = self.btn_looks[key, value] = ttk.Button(place, text=name, compound="top", command=lambda k=key, v=value: self._look(k, v))
                b.grid(row=n // 4, column=n % 4, padx=(0, 6), pady=(0, 6))
            if key == "theme":
                line = ttk.Frame(place)
                line.grid(row=2, column=0, columnspan=4, sticky="we")
                self.var_safe = tk.BooleanVar(self, bool(app.cfg.get("safe_colours")))
                box = ttk.Checkbutton(line, text="Bei Farbschwäche: Blau und Orange statt Grün und Rot", variable=self.var_safe, command=lambda: app.set_safe_colours(self.var_safe.get()))
                box.log_name = "Farbschwäche"
                box.pack(side="left", anchor="n")
                ttk.Label(line, style="Muted.TLabel", justify="left", wraplength=int(330 * app.scale), text="„Hoher Kontrast“ ist Weiß auf Schwarz, für schwache Augen oder grelles Licht.").pack(side="left", padx=(int(16 * app.scale), 0))
        side = ttk.Frame(place)                              # neben der Form, sonst wird das Fenster bei 150 % zu hoch
        side.grid(row=0, column=3, sticky="ne", padx=(int(24 * app.scale), 0))
        line = ttk.Frame(side)
        line.pack(fill="x")
        ttk.Label(line, text="Icon").pack(side="left")
        self.btn_link = tip(ttk.Button(line, text="🔗 Verknüpfung anlegen", style="Small.TButton", command=self._shortcut), "Verknüpfung mit dem gewählten Icon, startet wie Starten.bat.")
        low = ttk.Frame(page)                                # ganz unten, neben der Rückmeldung: Oben wäre das Fenster damit zu breit
        self.btn_pin = tip(ttk.Button(low, text=pinwin.BUTTON, style="Small.TButton", command=lambda: pinwin.Window(app, self)), "Legt eine Verknüpfung ins Startmenü und zeigt dir Schritt für Schritt, wie du sie anheftest. Den letzten Klick erlaubt Windows keinem Programm.")
        if sys.platform == "win32":
            self.btn_link.pack(side="right")                 # in derselben Zeile, sonst passt das Fenster bei 1080 Zeilen und 150 % nicht mehr
            self.btn_pin.pack(side="right", anchor="n", padx=(12, 0))
        place = ttk.Frame(side)
        place.pack()
        self.btn_icons: dict[str, ttk.Button] = {}
        for which, name in brand.ICONS.items():
            img = brand.small(app, which, round(48 * app.scale))
            b = self.btn_icons[which] = ttk.Button(place, text=name, compound="top", command=lambda w=which: self._icon(w), **({"image": img} if img else {}))
            b.pack(side="left", padx=(6, 0))
        self.lbl_zoom = (place := self.item(page, "Größe", "Zusätzlich zur Vergrößerung von Windows")).note
        self.btn_again = ttk.Button(place, text="Jetzt neu starten", command=self._again)
        a, b, c, d = zoom.area(app)
        self.levels = [n for n in zoom.LEVELS if n <= zoom.most((c - a, d - b), app.natural)]
        self.cmb_zoom = ttk.Combobox(place, state="readonly", width=7, values=[f"{n} %" for n in self.levels])
        self.cmb_zoom.log_name = "Größe"
        self.cmb_zoom.pack(side="right")
        self.cmb_zoom.bind("<<ComboboxSelected>>", lambda e: (app.set_option("zoom", self.levels[self.cmb_zoom.current()]), self._zoomed()))
        low.pack(fill="x")
        self.lbl_link = ttk.Label(low, style="Muted.TLabel", wraplength=int(520 * app.scale), justify="left")
        self.lbl_link.pack(side="left", anchor="w")
        self._watch()

    def _choose_role(self, n: int):
        self.app.set_role(list(role.ROLES)[n])
        self._fit()

    def _page_folders(self, page):
        app = self.app
        self.rows: dict[str, tuple[tk.StringVar, ttk.Label, str]] = {}
        self.mods = modpanel.Panel(self.item(page, "Meine Fassungen der Mod", under=True), app, self.relabel)
        self.mods.pack(fill="both", expand=True)
        for w in (self.mods.master, self.mods.master.master):      # wird das Fenster größer, bekommt die Tabelle den Platz
            w.pack_configure(fill="both", expand=True)
        table = ttk.Frame(page)
        table.pack(fill="x")
        table.columnconfigure(2, weight=1)
        for n, (text, key, sub) in enumerate(FOLDERS):
            var = {"game_root": app.var_game}.get(key) or tk.StringVar(self, app.cfg[key])
            ttk.Label(table, text=text).grid(row=n, column=0, sticky="w", padx=(0, 12), pady=2)
            mark = ttk.Label(table, width=3)
            mark.grid(row=n, column=1)
            e = ttk.Entry(table, textvariable=var, width=50)
            e.log_name = text
            e.grid(row=n, column=2, sticky="we")
            tip(ttk.Button(table, text="…", width=3, command=lambda k=key: self.pick(k)), "Ordner wählen.").grid(row=n, column=3, padx=(6, 0))
            for ev in ("<Return>", "<FocusOut>"):
                e.bind(ev, lambda _, k=key: self.apply(k))
            self.rows[key] = (var, mark, sub)
        ttk.Separator(page).pack(fill="x", pady=(8, 8))
        self.stands = standfolder.Place(self.item(page, "Gesicherte Stellaris-Stände", under=True), app, self._stands_moved)
        self.stands.pack(fill="x")
        ttk.Label(page, style="Muted.TLabel", text="✓ = gefunden. Das Werkzeug liest dort nur, es ändert nichts.").pack(anchor="w")

    HOW = "1. Im Fall unter „Suchen“ „📋 Prompt kopieren“ öffnen und „für den Browser“ wählen.\n2. Im Browser bei ChatGPT einfügen, Bilder zum Fehler dazu ins Eingabefeld ziehen.\n3. Die ganze Antwort kopieren und mit „📥 KI-Antwort einfügen …“ in den Fall holen."

    def _page_ai(self, page):
        self.roll = flow.Scroll(page, self.app.scale, (0, 0, int(20 * self.app.scale), 0))        # der Bereich ist höher als die anderen, das Fenster soll nicht mitwachsen
        self.roll.pack(fill="both", expand=True)
        page = self.roll.body
        self._choice(page)
        ttk.Label(page, text="Welche KI geht auf welchem Weg?", style="Head.TLabel").pack(anchor="w", pady=(0, 4))
        table = ttk.Frame(page)
        table.pack(fill="x")
        self.ways: dict[str, ttk.Label] = {}
        far = next(iter(cloud.PROVIDERS.values()))
        rows = (("KI", "Von", "Weg im Werkzeug", "Kosten", "Zustand"), ("Lokale KI", "eigener PC", "Knopf „Lokal analysieren“, über Ollama", "keine", "local"),
                ("Claude", "Anthropic", "Knopf „Mit Claude analysieren“, über Claude Code", "Kontingent", "claude"), (far.name, far.company, f"Knopf „Mit {far.name} analysieren“, mit eigenem Schlüssel", "je nach Konto", far.id),
                ("ChatGPT", "OpenAI", "Knopf „Mit ChatGPT analysieren“, über Codex", "Kontingent", "chatgpt"),
                ("ChatGPT", "OpenAI", "„Prompt kopieren → für den Browser“, Antwort einfügen", "je nach Konto", "paste"), ("Andere", "–", "wie ChatGPT", "je nach Konto", "paste2"))
        for y, row in enumerate(rows):
            for x, text in enumerate(row):
                lbl = ttk.Label(table, text=text if not y or x < 4 else "", font=("Segoe UI", 9, "bold") if not y else ("Segoe UI", 9), wraplength=int((250 if x == 2 else 130) * self.app.scale), justify="left")
                lbl.grid(row=y, column=x, sticky="nw", padx=(0, int(12 * self.app.scale)), pady=1)
                if y and x == 4:
                    self.ways[text] = lbl
        row = ttk.Frame(page)
        row.pack(fill="x", pady=(6, 0))
        ttk.Button(row, text="🧭 Experte einrichten …", command=self._expert).pack(side="left", padx=(0, 6))
        tip(ttk.Button(row, text="📊 Benchmarks", command=self.app.show_bench), "Wie gut arbeiten die lokalen KIs? Fälle mit bekannter Lösung.").pack(side="left", padx=(0, 6))
        ttk.Button(row, text="ChatGPT: So geht es", command=lambda: messagebox.showinfo("ChatGPT: So geht es", self.HOW, parent=self)).pack(side="left")
        ttk.Separator(page).pack(fill="x", pady=(8, 8))
        self._ways()
        self.var_look = self._switch(page, "Lokale KI darf selbst nachsehen", "In Mod, Stellaris und Fallordner. Sie liest nur.", "local_tools")
        self.var_more = self._switch(page, "Mehr für die KI nachschlagen und nachprüfen", "Reich aus dem Spielstand, ausgezählte Tabellen, Vergleich mit dem Grundspiel, lange Dateien. Ohne KI-Anfrage.", "look_more")
        self.var_costs = self._switch(page, "Vor jeder Anfrage an Claude fragen", "Jede Anfrage kostet Kontingent.", "ask_costs")
        self.var_costs_gpt = self._switch(page, "Vor jeder Anfrage an ChatGPT fragen", "Gilt für den Weg über Codex. Jede Anfrage zählt auf das Kontingent deines ChatGPT-Kontos.", costs.OPTIONS[ais.CHATGPT])
        self.var_mcp = self._switch(page, "Claude Code und Codex dürfen hier nachsehen (Versuch)", "Sieben Abfragen, nur lesend. Gilt nur in der Stufe „Experte“.", mcpserver.ON, False)
        self.btn_mcp = tip(ttk.Button(page, text="📋 Eintrag zeigen …", style="Small.TButton", command=lambda: mcpwin.Window(self.app, self)), "Zeigt, was du bei Claude Code oder Codex eintragen musst. Das Werkzeug ändert dort nichts selbst.")
        self.btn_mcp.pack(anchor="e", pady=(0, 8))
        ttk.Label(page, text="Weitere KI", style="Head.TLabel").pack(anchor="w", pady=(0, 4))
        self.clouds: dict[str, dict] = {}
        for p in cloud.PROVIDERS.values():
            self._cloud(page, p)
        self.roll.canvas.configure(height=int(300 * self.app.scale))

    ROLES = ("Hauptkraft", "Prüfer 1", "Prüfer 2", "Prüfer 3")

    def _choice(self, page):
        """Welche KI benutzt der Tester, und in welcher Reihenfolge? Davon hängt ab, was überall auf den Knöpfen steht."""
        app = self.app
        ttk.Label(page, text="Welche KI benutzt du?", style="Head.TLabel").pack(anchor="w", pady=(0, 4))
        app._wrapped(ttk.Label(page, style="Muted.TLabel", text="Abgewählte verschwinden aus dem ganzen Werkzeug. Gefragt wird vor jeder Anfrage, die Kontingent oder Geld kostet, auch weiterhin.")).pack(fill="x")
        row = ttk.Frame(page)
        row.pack(fill="x", pady=(4, 0))
        self.uses: dict[str, tk.BooleanVar] = {}
        for a in ais.table().values():
            var = self.uses[a.id] = tk.BooleanVar(self, ais.used(app, a.id))
            ttk.Checkbutton(row, text="Lokale KI" if ais.local(a.id) else a.name, variable=var, command=self._used).pack(side="left", padx=(0, 16))
        self.var_none = tk.BooleanVar(self, not ais.used(app, ais.LOCAL))
        box = ttk.Checkbutton(page, text="Ich benutze keine lokale KI (Ollama wird dann weder gesucht noch gestartet)", variable=self.var_none, command=lambda: (self.uses[ais.LOCAL].set(not self.var_none.get()), self._used()))
        box.log_name = "Ich benutze keine lokale KI"
        box.pack(anchor="w", pady=(4, 6))
        row = ttk.Frame(page)
        row.pack(fill="x")
        self.roles: list[ttk.Combobox] = []
        for n, name in enumerate(self.ROLES):
            ttk.Label(row, text=name + ":").grid(row=0, column=2 * n, sticky="w", padx=(0 if not n else 12, 4))
            box = ttk.Combobox(row, state="readonly", width=11)
            box.log_name = name
            box.grid(row=0, column=2 * n + 1)
            box.bind("<<ComboboxSelected>>", lambda e, n=n: self._role(n))
            self.roles.append(box)
        self.btn_usual = ttk.Button(page, text="↺ Wie von Anfang an", style="Small.TButton", command=self._usual)
        self.lbl_roles = app._wrapped(ttk.Label(page, style="Muted.TLabel"))
        self.lbl_roles.pack(fill="x", pady=(4, 0))
        self.at_usual = ttk.Frame(page)
        self.at_usual.pack(fill="x")
        ttk.Separator(page).pack(fill="x", pady=(8, 8))
        self._show_choice()

    def _names(self) -> dict[str, str]:
        return {a.id: tr("Lokale KI") if ais.local(a.id) else a.name for a in ais.table().values() if ais.used(self.app, a.id)}

    def _show_choice(self):
        if not hasattr(self, "roles"):
            return
        app, names, own = self.app, self._names(), ais.ranked(self.app)
        rows, chain = ais.order(app), ais.chain(app)
        for e, var in self.uses.items():
            var.set(ais.used(app, e))
        self.var_none.set(not ais.used(app, ais.LOCAL))
        self.offers = []
        for n, box in enumerate(self.roles):
            can = [e for e in rows if e not in chain[:n]] if n <= len(chain) else []
            can = can + [""] if n and can else can           # „–“: ab hier prüft niemand mehr
            self.offers.append(can)
            box.configure(values=[names.get(e, "–") for e in can], state="readonly" if can else "disabled")
            box.set(names.get(chain[n], "–") if n < len(chain) else "–")
        self.lbl_roles.configure(text="Du benutzt keine KI. Alles, was eine braucht, ist ausgeblendet." if not rows else
                                 "Auf den Knöpfen steht deine Hauptkraft, die übrigen sind im Menü „Andere KI“. Fällt ein Prüfer aus, kommt der nächste dran." if own else
                                 "Noch wie von Anfang an: Lokale KI und Claude haben je einen eigenen Knopf. Sobald du hier etwas wählst, gilt deine Reihenfolge.")
        self.btn_usual.pack(in_=self.at_usual, anchor="w", pady=(4, 0)) if own or len(rows) < len(self.uses) else self.btn_usual.pack_forget()

    def _used(self):
        app, off = self.app, {e: False for e, var in self.uses.items() if not var.get()}
        app.cfg[ais.USE] = off
        if isinstance(own := app.cfg.get(ais.ORDER), list):
            app.cfg[ais.ORDER] = [e for e in own if e not in off]
        self._ais_done()

    def _role(self, n: int):
        """Wer hier gewählt wird, rückt an diese Stelle, die anderen rutschen nach."""
        app, new = self.app, self.offers[n][self.roles[n].current()]
        rows = ais.chain(app)
        app.cfg[ais.ORDER] = ([e for e in rows[:n] if e != new] + [new] + [e for e in rows[n:] if e != new])[:4] if new else rows[:n]
        self._ais_done()

    def _usual(self):
        for key in (ais.USE, ais.ORDER):
            self.app.cfg.pop(key, None)
        self._ais_done()

    def _ais_done(self):
        self.app.ais_changed()
        self._show_choice()
        self._cloud_show()

    def _expert(self):
        import setupwin
        setupwin.show(self.app)

    def _ways(self):
        """Zustand je KI. Gefragt wird dafür keine."""
        if not hasattr(self, "ways"):                        # in dieser Stufe gibt es den Bereich KI nicht
            return
        app = self.app
        n = len(getattr(app, "_engines", ([], False))[0])
        said = {"local": (f"bereit, {n} Modelle" if n != 1 else "bereit, 1 Modell") if n else "Ollama antwortet nicht", "chatgpt": {"": "bereit", "signed_out": "nicht angemeldet", "unsafe": "hier nicht sicher"}.get(app.codex_state, "nicht gefunden"), "claude": "gefunden" if app.engine_ready("claude") else "nicht gefunden", "paste": "geht immer", "paste2": "geht immer"}
        said |= {p: "Schlüssel hinterlegt" if cloud.ready(p) else "kein Schlüssel" for p in cloud.PROVIDERS}
        for key, lbl in self.ways.items():
            lbl.configure(text=said[key], foreground=app.pal["muted" if said[key] in ("Ollama antwortet nicht", "nicht gefunden", "kein Schlüssel", "nicht angemeldet", "hier nicht sicher") else "ok"])

    def _cloud(self, page, p: cloud.Provider):
        """Eine KI im Internet: Schlüssel, Modell, Verbindung prüfen. Das Feld zeigt den gespeicherten Schlüssel nie."""
        app, s = self.app, self.app.scale
        place = self.item(page, p.name, f"Mit deinem eigenen Schlüssel von {p.company}. Danach gibt es im Fall den Knopf „Mit {p.name} analysieren“. Der Schlüssel liegt nur im Anmeldespeicher von Windows.", under=True)
        row = ttk.Frame(place)
        row.pack(fill="x")
        ttk.Label(row, text="Schlüssel:").pack(side="left")
        ent = ttk.Entry(row, show="•", width=34)
        ent.log_name = f"Schlüssel für {p.name}"             # im Protokoll steht nur die Länge
        ent.pack(side="left", fill="x", expand=True, padx=6)
        ent.bind("<Return>", lambda e: self._cloud_key(p))
        ttk.Button(row, text="Speichern", command=lambda: self._cloud_key(p)).pack(side="left")
        drop = ttk.Button(row, text="Schlüssel löschen", style="Stop.TButton", command=lambda: self._cloud_drop(p))
        drop.pack(side="left", padx=(6, 0))
        tip(ttk.Button(row, text="↗ Schlüssel holen", command=lambda: webbrowser.open(p.key_page)), "Öffnet die Seite des Anbieters im Browser. Mit dem Google-Konto anmelden, „Create API key“ wählen und den Schlüssel hierher kopieren.").pack(side="left", padx=(6, 0))
        row = ttk.Frame(place)
        row.pack(fill="x", pady=(6, 0))
        ttk.Label(row, text="Modell:").pack(side="left")
        cmb = ttk.Combobox(row, state="readonly", width=34)
        cmb.log_name = f"Modell von {p.name}"
        cmb.pack(side="left", padx=6)
        cmb.bind("<<ComboboxSelected>>", lambda e: self._cloud_model(p, cmb.current()))
        test = ttk.Button(row, text="Verbindung testen", command=lambda: self._cloud_test(p))
        test.pack(side="left")
        ttk.Button(row, text="↗ Preise", command=lambda: webbrowser.open(p.prices)).pack(side="left", padx=6)
        ttk.Button(row, text="↗ Bedingungen", command=lambda: webbrowser.open(p.terms)).pack(side="left")
        var = tk.BooleanVar(self, bool(app.cfg.get(costs.OPTIONS[p.id], True)))
        ttk.Checkbutton(place, text=f"Vor jeder Anfrage an {p.name} fragen", variable=var, command=lambda: app.set_option(costs.OPTIONS[p.id], bool(var.get()))).pack(anchor="w", pady=(6, 0))
        lbl = ttk.Label(place, wraplength=int(680 * s), justify="left")
        lbl.pack(anchor="w", pady=(4, 0))
        ttk.Label(place, style="Muted.TLabel", wraplength=int(680 * s), justify="left",
                  text=f"Ausschnitte der Mod gehen an {p.company}. Was {p.company} damit darf, hängt vom Land und davon ab, ob die Abrechnung eingeschaltet ist, siehe „Bedingungen“. "
                       "Für Programme, die man Nutzern in der EU, der Schweiz und Großbritannien gibt, erlauben sie nur die bezahlte Fassung. Bitte dort die Abrechnung einschalten. "
                       "Arbeitest du mit einer nicht öffentlichen Beta, lies das bitte vorher.").pack(anchor="w", pady=(4, 0))
        self.clouds[p.id] = {"ent": ent, "drop": drop, "cmb": cmb, "test": test, "lbl": lbl, "ask": var, "told": ""}

    def _cloud_show(self):
        self._ways()
        for engine, w in getattr(self, "clouds", {}).items():
            p, has_key = cloud.PROVIDERS[engine], cloud.ready(engine)
            w["cmb"].configure(values=[m.id + (f" ({tr(m.note)})" if m.note else "") for m in p.models])
            w["cmb"].current(p.models.index(cloud.model(p, self.app.cfg)))
            for b in ("drop", "test"):
                w[b].configure(state="normal" if has_key else "disabled")
            w["ask"].set(bool(self.app.cfg.get(costs.OPTIONS[engine], True)))
            w["lbl"].configure(text=w["told"] or ("✓ Schlüssel hinterlegt" if has_key else "Nicht eingerichtet. Das Werkzeug geht auch ohne."), foreground=self.app.pal["ok" if has_key and not w["told"].startswith("✗") else "bad" if w["told"].startswith("✗") else "muted"])

    def _cloud_key(self, p: cloud.Provider):
        w = self.clouds[p.id]
        if not w["ent"].get().strip():
            return
        try:
            cloud.keep(p, w["ent"].get())
            w["told"] = ""
        except (cloud.Failed, NotThere) as exc:
            w["told"] = f"✗ {tr(str(exc))}"
        if cloud.ready(p.id):
            w["ent"].delete(0, "end")                        # steht jetzt nur noch im Anmeldespeicher
        self._cloud_done()

    def _cloud_drop(self, p: cloud.Provider):
        if messagebox.askyesno("Schlüssel löschen", f"Den Schlüssel für {p.name} aus dem Anmeldespeicher von Windows löschen? Bei {p.company} selbst bleibt er gültig, bis du ihn dort löschst.", parent=self, default="no"):
            cloud.forget(p)
            self.clouds[p.id]["told"] = ""
            self._cloud_done()

    def _cloud_model(self, p: cloud.Provider, n: int):
        chosen = self.app.cfg.get("cloud_models")
        self.app.set_option("cloud_models", (chosen if isinstance(chosen, dict) else {}) | {p.id: p.models[n].id})
        self.clouds[p.id]["told"] = ""
        self._cloud_done()

    def _cloud_done(self):
        self._cloud_show()
        self.app.cloud_changed()

    def _cloud_test(self, p: cloud.Provider):
        """Eine winzige Anfrage, nach der üblichen Rückfrage."""
        app, w = self.app, self.clouds[p.id]
        if not costs.allowed(app, costs.text(1, "", p.id), p.id):
            return
        model, secret = cloud.model(p, app.cfg).id, cloud.key(p)
        w["test"].configure(state="disabled")
        w["told"] = "Frage nach …"
        w["lbl"].configure(text=w["told"])

        def end(told: str):
            w["told"] = told
            if self.winfo_exists():
                self._cloud_show()

        def work():
            began = time.monotonic()
            try:
                cloud.turn(p, secret, model, [{"role": "user", "content": "Antworte nur mit dem Wort ok."}])
                told = tr(f"✓ {model} antwortet, nach {lang.num(time.monotonic() - began)} s")
            except RuntimeError as exc:
                told = f"✗ {tr(str(exc))}"
            app.q.put(("callback", lambda: end(told)))
        threading.Thread(target=work, daemon=True).start()

    def _page_cases(self, page):
        app = self.app
        self.cmb_archive = self._box(self.item(page, "Archivierte Fälle in „Meldungen“", "Ausgeblendet nennt ein Knopf über der Tabelle ihre Zahl und zeigt sie."), 18, lambda i: self._archive())
        self.var_repo = self._switch(page, "Beim Start nach neuen Meldungen sehen", "Liest still die öffentliche Seite des Berichte-Repos und schickt nichts. Am Knopf „🔄 Abgleichen“ steht dann eine Zahl.", autosync.START)
        self.every = autosync.Choice(self.item(page, "Danach wieder nachsehen, alle", "Während einer Analyse wartet das Werkzeug damit. In deine Fälle kommt erst etwas, wenn du auf „🔄 Abgleichen“ klickst."), app)
        self.every.pack()
        self.var_discord = self._switch(page, "Discord benutzen", "Aus: Gemeldet wird nur noch im Berichte-Repo, und niemand fragt nach einem Link. Vorhandene Links bleiben in deinen Fällen.", outlets.KEY, command=lambda: app.use_discord(bool(self.var_discord.get())))
        self.var_discord.set(outlets.discord())              # ohne eigene Wahl gilt der gemeinsame Schalter
        if role.of(app.cfg) == role.DEV:
            self.var_dev = self._switch(page, "Versuch: Entwickler als eigene Stufe", "Oben im Menü steht dann „Entwickler“ mit bei den Stufen. Es ist dieselbe Ansicht wie die Rolle, nur ein anderer Weg dorthin.", role.LEVEL, False,
                                        lambda: (app.set_option(role.LEVEL, bool(self.var_dev.get())), app.role_changed()))
            self.var_seen = self._switch(page, "Zeigen, dass du einen Bericht angesehen hast", "Öffnest du einen offenen Bericht, steht er im Berichte-Repo auf „Angesehen“, für alle zu sehen. Dafür musst du angemeldet sein und dort Rechte haben.", seenmark.KEY, default=False)
        self.cmb_place = self._box(self.item(page, "Beiträge öffnen in", "Ein Rechtsklick auf den Knopf lässt dir jedes Mal die Wahl."), 18, lambda i: app.set_option(outlets.PLACE, (outlets.APP, outlets.BROWSER)[i]))
        self.cmb_place.log_name = "Beiträge öffnen in"
        place = self.item(page, "Dein Name in älteren Berichten", "So heißt du in Berichten, die aus Discord übernommen sind. Mehrere Namen sind möglich, sie gehen nirgends hinaus.")
        self.var_nick = tk.StringVar(self)
        self.cmb_nick = ttk.Combobox(place, textvariable=self.var_nick, width=26, postcommand=lambda: self.cmb_nick.configure(values=whose.offered(app)))
        self.cmb_nick.log_name = "Dein Name in älteren Berichten"
        self.cmb_nick.log_value = lambda: "gewählt"          # Namen gehören nicht ins Protokoll
        self.cmb_nick.pack(anchor="e")
        for ev in ("<<ComboboxSelected>>", "<Return>", "<FocusOut>"):
            self.cmb_nick.bind(ev, lambda _: self._nick())
        self.nicks = ttk.Frame(place)                        # je Name ein Knopf, der ihn wieder herausnimmt
        self._nicks()
        place = self.item(page, "Tags im Bug-Forum", "Mit Komma getrennt. Schon vergebene Tags in deinen Fällen bleiben.", under=True)
        self.var_tags = tk.StringVar(self, ", ".join(tags.names(app.cfg)))
        ttk.Button(place, text="Standard", command=lambda: (self.var_tags.set(", ".join(tags.DEFAULT)), self._tags())).pack(side="right", padx=(6, 0))
        e = ttk.Entry(place, textvariable=self.var_tags)
        e.log_name = "Tags im Bug-Forum"
        e.pack(side="left", fill="x", expand=True)
        for ev in ("<Return>", "<FocusOut>"):
            e.bind(ev, lambda _: self._tags())

    def _nick(self):
        """Der Name aus dem Feld kommt dazu, das Feld ist wieder leer."""
        if now := self.var_nick.get().strip():
            self.var_nick.set("")
            whose.learn(self.app, now)
            self._nicks()

    def _drop_nick(self, name: str):
        whose.keep_names(self.app, [x for x in whose.names(self.app.cfg) if x != name])
        self._nicks()

    def _nicks(self):
        got = whose.names(self.app.cfg)
        for w in self.nicks.winfo_children():
            w.destroy()
        for name in got:
            b = tip(ttk.Button(self.nicks, text=f"{name}  ✕", style="Small.TButton", command=lambda n=name: self._drop_nick(n)), "Diesen Namen wieder herausnehmen.")
            b.log_name = "Name aus älteren Berichten"
            b.pack(anchor="e", pady=(4, 0))
        self.nicks.pack(anchor="e") if got else self.nicks.pack_forget()
        self.app.report_page.show_repo()

    def _page_logs(self, page):
        self.logs = logpanel.Panel(page, self)
        self.logs.pack(fill="both", expand=True)

    def _page_care(self, page):
        app = self.app
        if newversion.packed():                              # wer es über Fork holt, bekommt neue Versionen dort
            ttk.Button(self.item(page, "Neue Version", "Sieht bei GitHub nach und spielt sie auf Wunsch ein. Vorher wird der alte Stand gesichert."), text="⬆ Nach neuer Version sehen …", command=lambda: newversion.show(app)).pack()
            self.var_daily = self._switch(page, "Einmal am Tag nach neuer Version sehen", "Fragt nur die Seite dieses Werkzeugs bei GitHub. Gibt es eine, steht oben ein Hinweis. Eingespielt wird nur auf Klick.", "news_daily", default=False)
            ttk.Button(self.item(page, "Alte Sicherungen", "Vor jeder neuen Version entsteht eine. Du wählst aus, was weg kann, die neueste bleibt."), text="🧹 Alte Sicherungen aufräumen", command=lambda: backups.Window(app)).pack()
        for title, note, text, command in (("Läuft alles?", "Ordner, Git, KI, Wörterbücher, Platz und Fälle. Liest nur und kostet nichts.", "🔎 Einrichtung prüfen", app.show_checkup),
                                           ("Problem mit A.R.G.U.S.?", "Stellt einen Bericht zusammen. Verschickt wird nichts von selbst.", "🛠 Problem melden …", app.show_trouble),
                                           ("Debug-Ordner", "Alte Protokolle löschen, nach einer Vorschau.", "🧹 Debug-Ordner aufräumen", lambda: debugclean.Window(app)),
                                           *((("Abgleichen üben", "Dasselbe Fenster mit erfundenen Berichten. Nichts wird gespeichert, nichts geht ins Repo.", "🎓 Übung öffnen …", lambda: practice.Window(app)),) if app.expert else ()),
                                           ("Spielstände", "Gleiche Spielstände belegen danach nur einmal Platz. Kein Fall verliert etwas.", "💾 Gleiche Spielstände zusammenlegen", app.merge_saves)):
            ttk.Button(self.item(page, title, note), text=text, command=command).pack()

    def _page_about(self, page):
        app = self.app
        app.version_button(self.item(page, "Version", "Was in jeder Version dazugekommen ist")).pack()
        ttk.Button(self.item(page, "Problem mit A.R.G.U.S.?", "Für Fehler im Werkzeug selbst, nicht in der Mod"), text="🛠 Problem melden …", command=app.show_trouble).pack()
        self.lbl_about = ttk.Label(page, style="Muted.TLabel", wraplength=int(680 * app.scale), justify="left")
        self.lbl_about.pack(anchor="w")
        brand.about(page, app)

    def _look(self, key: str, value: str):
        self.app.set_theme(**{"name" if key == "theme" else "form": value})      # ruft auch relabel

    def _zoomed(self):
        """Der Knopf erscheint, wenn die gewählte Größe noch nicht gilt."""
        app = self.app
        wish = app.cfg.get("zoom") if app.cfg.get("zoom") in zoom.LEVELS else 100
        self.cmb_zoom.current(self.levels.index(min(wish, self.levels[-1])))
        self.lbl_zoom.configure(text="Gilt nach einem Neustart des Werkzeugs." if min(wish, self.levels[-1]) != app.zoom else
                                "Zusätzlich zur Vergrößerung von Windows" + ("" if self.levels[-1] == zoom.LEVELS[-1] else ". Mehr passt nicht auf diesen Bildschirm."))
        if min(wish, self.levels[-1]) != app.zoom:
            self.btn_again.pack(side="right", padx=(6, 0), before=self.cmb_zoom)
        else:
            self.btn_again.pack_forget()

    def _watch(self):
        """Solange etwas läuft, startet nichts neu."""
        self.btn_again.configure(state="disabled" if self.app.working else "normal")
        self.after(500, self._watch)

    def _again(self):
        if not self.app.working:
            self.close()
            self.app.start_again()

    def _stands_moved(self):
        win = getattr(self.app, "_vanilla", None)            # das Fenster zum Vergleichen zeigt dieselben Stände
        if win and win.winfo_exists():
            win.fill_stands()
            win.place_.refresh()

    def _reset(self):
        if messagebox.askyesno("Aussehen zurücksetzen", "Farbe, Form, Icon, Größe und die Plätze aller Fenster auf Standard zurücksetzen?\n\nAlles andere bleibt: Ordner, KI, Tags, Fälle, Vorschläge und gemerkte Filter.", parent=self, default="no"):
            self.app.reset_look()

    def _icon(self, which: str):
        self.app.set_icon(which)
        self.relabel()
        self.lbl_link.configure(text="Zeigt die Taskleiste noch das alte Icon, hilft ein Neustart des Werkzeugs.")

    def _leave(self):
        """Was in einem Feld steht, das den Zeiger noch hat, gilt auch."""
        if self.now == "folders":
            if self._keep_folders():
                self.relabel()
        elif self.now == "cases":
            self._tags()

    def _archive(self):
        page = self.app.cases_page
        page.away_shown = False
        self.app.set_option("archive", list(ARCHIVE)[self.cmb_archive.current()])
        page.fill()

    def _shortcut(self):
        """Nur auf Knopfdruck. powershell braucht einen Augenblick."""
        self.btn_link.configure(state="disabled")
        self.lbl_link.configure(text="Verknüpfung wird angelegt …")
        which = brand.chosen(self.app.cfg)

        def work():
            try:
                told = f"Angelegt: {brand.shortcut(which)}"
            except (OSError, subprocess.SubprocessError) as exc:
                told = f"Die Verknüpfung ließ sich nicht anlegen: {exc}"
            self.app.q.put(("callback", lambda: self._linked(told)))
        threading.Thread(target=work, daemon=True).start()

    def _linked(self, told: str):
        if self.winfo_exists():
            self.btn_link.configure(state="normal")
            self.lbl_link.configure(text=told)

    def _tags(self):
        """Schon vergebene Tags in den Fällen bleiben, auch wenn einer aus der Liste fällt."""
        app, new = self.app, tags.parse(self.var_tags.get())
        if (new or list(tags.DEFAULT)) != tags.names(app.cfg):
            app.set_option("tags", [] if new == list(tags.DEFAULT) else new)
            app.report_page.show_tags()
            app.cases_page.fill()
        self.var_tags.set(", ".join(tags.names(app.cfg)))

    def _spell(self):
        app = self.app
        app.set_option("spell", bool(self.var_spell.get()))
        app.spell.start() if app.spell.on else app.spell.stop()
        self._spell_state()

    def _spell_state(self):
        words = self.app.spell.words
        self.lbl_spell.configure(text="" if words is None or not self.app.spell.on else
                                 "Das geht hier nicht: Windows hat kein deutsches Wörterbuch (Windows-Einstellungen, Sprache, Deutsch, Rechtschreibprüfung)." if not words.able else
                                 "Wörterbücher: Deutsch von Windows, Englisch aus den Texten des Spiels. Gemerkte Wörter stehen nur in den Einstellungen des Werkzeugs."
                                 if not any(x.startswith("en") for x in words.books) else "Wörterbücher: Deutsch und Englisch von Windows. Gemerkte Wörter stehen nur in den Einstellungen des Werkzeugs.")

    def relabel(self):
        """Nach einem Wechsel von Sprache, Farbe oder Form, und wenn sich anderswo etwas geändert hat, das hier steht."""
        for key in self.pages:
            self._fresh(key)
        self._parts_shown()
        self._fit()

    def _fresh(self, key: str):
        """Was in einem Bereich von Sprache, Farbe oder einer Einstellung abhängt."""
        getattr(self, f"_fresh_{key}", lambda: None)()

    def _fresh_look(self):
        cfg = self.app.cfg
        for (key, value), b in self.btn_looks.items():       # Farben in der Form von jetzt, Formen in der Farbe von jetzt
            img = sample.show(self.app, f"{key} {value}", *((value, cfg["form"]) if key == "theme" else (cfg["theme"], value)))
            b.configure(image=img, style="Pick.TButton" if value == cfg[key] else "Choice.TButton")
        self._zoomed()
        for which, b in self.btn_icons.items():
            b.configure(style="Pick.TButton" if which == brand.chosen(cfg) else "Choice.TButton")

    def _fresh_ai(self):
        self._show_choice()
        self._cloud_show()

    def _fresh_about(self):
        self.lbl_about.configure(text=lang.note(lang.current))

    def _fresh_cases(self):
        self.cmb_archive.configure(values=[tr(x) for x in ARCHIVE.values()])
        self.cmb_archive.current(self.app.cfg.get("archive") == "show")
        self.var_discord.set(outlets.discord())              # der gemeinsame Schalter kann sich ändern, während das Fenster offen ist
        self.cmb_place.configure(values=[tr("Discord-App"), tr("Browser")])
        self.cmb_place.current(int(self.app.cfg.get(outlets.PLACE) == outlets.BROWSER))

    def _fresh_general(self):
        cfg = self.app.cfg
        self.picker.show()
        self._lang_note()
        self._show_editor()
        self._show_tips()
        self.found = [ed for ed in EDITIONS if ed in self.app.editions()]
        self.cmb_edition.configure(values=[tr(EDITIONS[ed]) for ed in self.found])
        self.cmb_edition.set(tr(EDITIONS[self.app.edition]))
        self.cmb_role.configure(values=[tr(x) for x in role.ROLES.values()])
        self.cmb_role.set(tr(role.ROLES[role.of(cfg)]))
        self.lbl_misfit.configure(text=self.app.misfit(), foreground=self.app.pal["warn"])

    def _fresh_folders(self):
        self.mods.fill()
        for key, (var, mark, sub) in self.rows.items():
            ok = folder_ok(var.get(), sub)
            if key in role.KEYS and not var.get().strip():   # die braucht nicht jeder
                mark.configure(text="–", foreground="")
                continue
            mark.configure(text="✓" if ok else "✗", foreground=self.app.pal["ok" if ok else "warn"])

    def _fine(self) -> bool:
        """Sind alle Ordner da, die jeder braucht?"""
        typed = getattr(self, "rows", {})
        return all(folder_ok(typed[key][0].get() if key in typed else str(self.app.cfg[key]), sub) for _, key, sub in FOLDERS if key not in role.KEYS or (typed[key][0].get() if key in typed else str(self.app.cfg[key])).strip())

    def _parts_shown(self):
        """Die Liste links."""
        at, fine = self.parts.index(self.now), self._fine()
        self.nav.delete(0, "end")
        for key, name in ((k, PAGES[k]) for k in self.parts):
            self.nav.insert("end", f" {tr(name)}" + ("  ⚠" if key == "folders" and not fine else ""))
        self.nav.selection_set(at)
        self.nav.activate(at)

    def _choose_edition(self):
        self.app.set_edition(self.found[self.cmb_edition.current()])
        self.relabel()

    def pick(self, key: str):
        var = self.rows[key][0]
        d = filedialog.askdirectory(parent=self, initialdir=var.get() or None)
        if d:
            var.set(str(Path(d)))
            self.apply(key)

    def apply(self, key: str):
        self._keep_folder(key)
        self.relabel()

    def _keep_folder(self, key: str) -> bool:
        """Hat sich etwas geändert?"""
        var, before = self.rows[key][0], self.app.cfg[key]
        if self.app.set_folder(key, var.get().strip()):
            return self.app.cfg[key] != before
        var.set(before)
        return True

    def _keep_folders(self) -> bool:
        return any([self._keep_folder(key) for key in self.rows])

    def close(self):
        """Übernimmt auch das Feld, in dem der Zeiger noch steht. Was nie gebaut wurde, hat nichts zu übernehmen."""
        if "folders" in self.pages:
            self._keep_folders()
        if "cases" in self.pages:
            self._tags()
            self._nick()
        self.destroy()
