"""Reiter „Bugreport“ und „Testmod“ der Oberfläche."""
from __future__ import annotations

import json
import os
import re
import sys
import threading
import tkinter as tk
import urllib.request
import webbrowser
from pathlib import Path
from tkinter import ttk, filedialog, messagebox

import bugsearch
import casefiles
import cases as cs
import chain
import digest
import hardware
import kinds
import locate
import modnews
import places
import logs
import osinfo

import report as rp
import stepkeys
import tags
import testmod as tm
import versions as vs
import winhelp
from lang import tr
from tips import tip

tr_ = tr                    # in ReportPage.__init__ heißt ein Rahmen „tr“



# ==========================================================================
# Bugreport
# ==========================================================================
class ReportPage(stepkeys.StepKeys):
    # Oberfläche durchgehend deutsch – der Forumsbeitrag wird erst am Ende übersetzt
    FIELDS = [("title", "Titel (kurz)"), ("title_en", "Titel im Forum (englisch)"), ("mod_version", "Mod-Version"), ("game_version", "Spielversion"),
              ("save_start_version", "Spielstand begonnen mit"), ("empire", "Reich"), ("year", "Jahr"),
              ("map", "Karte"), ("what_where", "Was / Wo"), ("recent_action", "Letzte Aktion"),
              ("recent_event", "Letztes Event"), ("area", "Zuständig"), ("system", "Betriebssystem"),
              ("game_mode", "Gespielt im"), ("gpu", "Grafikkarte"), ("ram", "Arbeitsspeicher")]
    COMBOS = ("mod_version", "save_start_version", "area", "map", "system", "gpu")
    MAPS = ["1400+ Map", "1400+ Map with borders", "3K Map"]       # frei überschreibbar
    HINTS = {
        "title": "kurz, z. B. Borg-Ende-Event zeigt keinen Reichsnamen (so steht er in deinen Listen)",
        "title_en": "leer = der Titel darüber, „🌐 Felder ins Englische“ übersetzt ihn hierher",
        "empire": "Name deines Reichs",
        "map": "wählen oder eintragen",
        "year": "Spieljahr",
        "what_where": "Wo im Spiel? z. B. Event nach Borg-Ende",
        "area": "wer ist zuständig?",
        "recent_action": "z. B. letzten Borg-Planeten erobert",
        "recent_event": "z. B. STH_borg.1007",
        "system": "auf welchem PC wurde gespielt?",
    }
    # Code, `Schlüssel` und Spieltexte in „…“ werden beim Übersetzen nicht angefasst
    PROTECT = re.compile(r"```.*?```|`[^`\n]+`|„[^“”\n]*[“”]|»[^«\n]*«|“[^”\n]*”|\"[^\"\n]+\"", re.S)

    def __init__(self, app, page: ttk.Frame):
        self.app = app
        self.saves: list[Path] = []
        self.shots: list[Path] = []
        self.shots_own = False                          # hat der Tester die Liste hier selbst geändert? Dann kommt nichts mehr von selbst dazu
        self.save_links: dict[Path, str] = {}           # angehakt: dieser Spielstand wird nicht hochgeladen, der Beitrag verweist auf den Link
        self.known_saves: dict[Path, tuple[cs.Case, str]] = {}      # Spielstand -> gemeldeter Fall mit demselben Inhalt und sein Link
        self.vars: dict[str, tk.StringVar] = {}
        self._parts: list[str] = []
        self._system: str | None = None
        self.edition = ""                               # Fassung der Mod, gehört zum Fall
        self.tags: list[str] | None = None              # Tags fürs Forum, None = noch nicht entschieden, dann gilt der Vorschlag
        self._mode_boxes: list[ttk.Combobox] = []       # Auswahl Einzelspieler/Mehrspieler, hier und im Anfänger-Modus
        self._auto_mode = False                         # aus dem Spielstand vorbelegt, nicht selbst gewählt
        self.auto: dict[str, str] = {}                  # von selbst eingetragen: Feld -> Wert, siehe typed()
        self.var_hw = tk.BooleanVar(value=False)        # Grafikkarte und Arbeitsspeicher im Bericht
        self.hw_own: bool | None = None                 # selbst angehakt oder abgewählt, None = richtet sich nach dem Fehler
        self._hw_filled = False                         # nur einmal je Fall: Wer ein Feld leert, bekommt es nicht wieder gefüllt
        self._hw_here: tuple[list[str], str] | None = None
        self._idea = ""                                 # Kurzfassung, die die KI vorgeschlagen hat (schon englisch)
        pan = ttk.PanedWindow(page, orient="horizontal")
        pan.pack(fill="both", expand=True)
        left = ttk.Frame(pan, padding=(0, 0, 8, 0))
        right = ttk.Frame(pan, padding=(8, 0, 0, 0))
        pan.add(left, weight=1)
        pan.add(right, weight=1)

        # --- Kopfdaten
        grid = ttk.Frame(left)
        grid.pack(fill="x")
        layout = [["title"], ["title_en"], ["mod_version", "game_version", "save_start_version"], ["empire", "year", "map"],
                  ["what_where", "area"], ["recent_action", "recent_event"], ["system", "game_mode"], ["gpu", "ram"]]
        top = ttk.Frame(left)
        top.pack(fill="x", before=grid, pady=(0, 2))
        ttk.Label(top, text="Art des Fehlers:").pack(side="left", padx=(0, 4))
        self.kind = ""                                  # Schlüssel aus kinds.NAMES, gehört zum Fall
        self.unfolded = False
        self._kind_boxes: list[ttk.Combobox] = []
        self.kind_box(top).pack(side="left")
        self.btn_fold = ttk.Button(top, command=self._fold)
        line = ttk.Frame(left)
        line.pack(fill="x", before=grid, pady=(0, 2))
        ttk.Label(line, text="Tags:").pack(side="left", padx=(0, 4))
        tip(ttk.Button(line, text="🏷 Ändern …", style="Small.TButton", command=self.pick_tags), "Welche Tags der Beitrag im Forum bekommt").pack(side="right")
        self.lbl_tags = app._wrapped(ttk.Label(line, text="–"))
        self.lbl_tags.pack(side="left", fill="x", expand=True)
        self._cells: list[tuple[ttk.Frame, list[tuple[str, list]]]] = []       # Zeile -> (Feld, [(Baustein, Lage)])
        self._shown: set[str] = set()
        self.combos: dict[str, ttk.Combobox] = {}
        self.entries: dict[str, ttk.Entry] = {}
        labels = dict(self.FIELDS)
        for r, row in enumerate(layout):
            fr = ttk.Frame(grid)
            fr.grid(row=r, column=0, sticky="ew", pady=2)
            self._cells.append((fr, []))
            if "gpu" in row:
                self.hw_box(fr).pack(side="left", padx=(0, 8))
            for key in row:
                ttk.Label(fr, text=labels[key] + ":").pack(side="left", padx=(0, 4))
                self._cells[-1][1].append((key, []))
                keep = ("map",) if app.edition == locate.PUBLIC else ("save_start_version", "map")
                v = app.var_title if key == "title" else tk.StringVar(value=app.cfg.get(f"rep_{key}", "") if key in keep else "")      # der Titel steht auch in der Fehlersuche
                self.vars[key] = v
                self.auto[key] = v.get()
                if key == "game_mode":
                    self.mode_box(fr).pack(side="left", padx=(0, 10))
                    v.trace_add("write", lambda *_: self._mode_shown())
                    continue
                if key in self.COMBOS:
                    w = ttk.Combobox(fr, textvariable=v, width=22)
                    self.combos[key] = w
                    w.bind("<<ComboboxSelected>>", lambda e, k=key: self._chosen(k))
                else:
                    w = ttk.Entry(fr, textvariable=v, width=14 if len(row) > 1 else 60)
                self.entries[key] = w
                w.pack(side="left", fill="x", expand=True, padx=(0, 10))
                v.trace_add("write", lambda *_: self.preview())
                if key in self.HINTS:
                    self._placeholder(w, v, self.HINTS[key])
        for fr, cells in self._cells:                   # Lage merken: je Feld seine Beschriftung und das Feld, bei der Grafikkarte auch der Haken
            parts = [(w, w.pack_info()) for w in fr.pack_slaves()]
            extra = len(parts) - 2 * len(cells)
            for n, (_, mine) in enumerate(cells):
                mine += parts[(extra + 2 * n if n else 0):extra + 2 * n + 2]
        grid.columnconfigure(0, weight=1)
        self.lbl_title = ttk.Label(left, style="Muted.TLabel")
        self.lbl_title.pack(anchor="w")

        # --- Anhänge
        att = ttk.Frame(left)
        att.pack(fill="x", pady=(8, 0))
        sv = ttk.Frame(att)
        sv.pack(side="left", fill="both", expand=True, padx=(0, 6))
        ttk.Label(sv, text="Spielstände", style="Head.TLabel").pack(anchor="w")
        self.lst_saves = tk.Listbox(sv, height=3, relief="flat", highlightthickness=0)
        self.lst_saves.pack(fill="x")
        b = ttk.Frame(sv)
        b.pack(fill="x", pady=2)
        ttk.Button(b, text="Neuester", command=self.add_newest_save).pack(side="left")
        ttk.Button(b, text="Wählen …", command=self.pick_saves).pack(side="left", padx=4)
        tip(ttk.Button(b, text="✕", width=3, command=lambda: self._remove(self.lst_saves, self.saves)), "Markierte Spielstände entfernen").pack(side="left")
        sh = ttk.Frame(att)
        sh.pack(side="left", fill="both", expand=True)
        ttk.Label(sh, text="Screenshots", style="Head.TLabel").pack(anchor="w")
        self.lst_shots = tk.Listbox(sh, height=3, relief="flat", highlightthickness=0)
        self.lst_shots.pack(fill="x")
        b = ttk.Frame(sh)
        b.pack(fill="x", pady=2)
        ttk.Button(b, text="Dateien …", command=self.pick_shots).pack(side="left")
        ttk.Button(b, text="Aus Fehlersuche", command=self.shot_from_bug).pack(side="left", padx=4)
        tip(ttk.Button(b, text="✕", width=3, command=lambda: self._remove(self.lst_shots, self.shots)), "Markierte Bilder entfernen").pack(side="left")
        self._att_row, self.var_upload = att, tk.BooleanVar(value=False)
        self.chk_upload = ttk.Checkbutton(left, variable=self.var_upload, command=self._link_saves)      # nur zu sehen, wenn es etwas zu verweisen gibt
        lg = ttk.Frame(left)
        lg.pack(fill="x", pady=(4, 0))
        self.var_log = tk.BooleanVar(value=True)
        ttk.Checkbutton(lg, text="error.log anhängen:", variable=self.var_log,
                        command=self.preview).pack(side="left")
        self.cmb_log = ttk.Combobox(lg, state="readonly", width=40)
        self.cmb_log.pack(side="left", padx=4)
        self.cmb_log.bind("<<ComboboxSelected>>", lambda e: self.preview())
        self.var_glog = tk.BooleanVar(value=True)
        ttk.Checkbutton(lg, text="game.log-Auszug", variable=self.var_glog, command=self.preview).pack(
            side="left", padx=(10, 0))
        self.var_glog_info = tk.StringVar()
        ttk.Label(lg, textvariable=self.var_glog_info, style="Muted.TLabel").pack(side="left", padx=4)
        self._glog_cache: tuple = ((), 0.0, "")
        self.app.texts_extra = getattr(self.app, "texts_extra", []) + [self.lst_saves, self.lst_shots]
        self.files: list[Path] = []
        self.var_files = tk.StringVar()
        ttk.Label(left, textvariable=self.var_files, style="Muted.TLabel").pack(anchor="w")

        # --- Freitexte
        self.txt = {}
        for key, label in (("summary", "Kurzfassung / Frage an die Entwickler (steht immer ganz oben im Beitrag)"),
                           ("problem", "Problem"), ("cause", "Mögliche Ursache"), ("fix", "Lösungsvorschlag")):
            head = ttk.Frame(left)
            head.pack(fill="x", pady=(6, 0))
            ttk.Label(head, text=label, style="Head.TLabel").pack(side="left")
            if key == "problem":
                tip(ttk.Button(head, text="Σ Aus dem ganzen Fall …", command=lambda: digest.to_report(app)),
                    "Eine KI fasst alle Runden zu Titel, Problem, Ursache, Lösung und Zuständigkeit zusammen, mit Vorschau").pack(side="right")
            t = app._textbox(left, height=2, mono=(key == "fix"))      # Mindesthöhe, bei Platz wachsen sie
            t.master.pack(fill="both", expand=key != "summary")
            t.bind("<KeyRelease>", lambda e: self.preview())
            self.txt[key] = t
        self.var_tested = tk.BooleanVar(value=False)
        chk = ttk.Frame(left)
        chk.pack(fill="x")
        ttk.Checkbutton(chk, text="Lösung in der Testmod getestet", variable=self.var_tested,
                        command=self.preview).pack(side="left")
        self.var_boxed = tk.BooleanVar(value=bool(app.cfg.get("report_boxed", True)))
        ttk.Checkbutton(chk, text="Problem und Ursache als Kasten", variable=self.var_boxed,
                        command=lambda: (app.cfg.update(report_boxed=self.var_boxed.get()), self.preview())).pack(
            side="left", padx=12)
        self.var_short = tk.BooleanVar(value=bool(app.cfg.get("report_short", True)))
        ttk.Checkbutton(chk, text="Langer Bericht: kurzer Beitrag, Rest als Datei", variable=self.var_short,
                        command=lambda: (app.cfg.update(report_short=self.var_short.get()), self.preview())).pack(
            side="left")
        bt = ttk.Frame(left)
        bt.pack(fill="x", pady=6)
        ttk.Button(bt, text="⇦ Aus Fehlersuche übernehmen", command=self.from_bugsearch).pack(side="left")
        self.btn_tr = ttk.Button(bt, text="🌐 Felder ins Englische (lokal)", command=self.translate)
        self.btn_tr.pack(side="left", padx=6)
        self.btn_undo_tr = ttk.Button(bt, text="↶ Deutsch zurück", command=self.undo_translation, state="disabled")
        self.btn_undo_tr.pack(side="left")
        self._before_tr: dict | None = None
        ttk.Button(bt, text="Leeren", command=self.clear_clicked).pack(side="right")

        # --- Vorschau / Ausgabe
        ttk.Label(right, text="Forum-Titel", style="Head.TLabel").pack(anchor="w")
        tr = ttk.Frame(right)
        tr.pack(fill="x")
        self.var_full_title = tk.StringVar()
        ttk.Entry(tr, textvariable=self.var_full_title, state="readonly").pack(side="left", fill="x", expand=True)
        tip(ttk.Button(tr, text="📋", width=3, command=lambda: app.copy_str(self.var_full_title.get())), "Titel kopieren").pack(side="left", padx=4)
        ttk.Label(right, text="Suchwörter für die Duplikat-Suche im Forum", style="Muted.TLabel").pack(anchor="w", pady=(6, 0))
        sr = ttk.Frame(right)
        sr.pack(fill="x")
        self.var_search = tk.StringVar()
        ttk.Entry(sr, textvariable=self.var_search, state="readonly").pack(side="left", fill="x", expand=True)
        tip(ttk.Button(sr, text="📋", width=3, command=lambda: app.copy_str(self.var_search.get())), "Suchwörter kopieren").pack(side="left", padx=4)

        self.lbl_light = ttk.Label(right, text="", style="Head.TLabel")          # Ampel: was fehlt noch?
        self.lbl_light.pack(anchor="w", pady=(6, 0))
        self.lbl_check = ttk.Label(right, text="", style="Muted.TLabel", wraplength=700, justify="left")
        self.lbl_check.pack(anchor="w")
        hr = ttk.Frame(right)
        hr.pack(fill="x", pady=(8, 2))
        ttk.Label(hr, text="Beitrag (Discord-Markdown)", style="Head.TLabel").pack(side="left")
        self.lbl_parts = ttk.Label(hr, text="", style="Muted.TLabel")
        self.lbl_parts.pack(side="left", padx=10)
        tip(ttk.Button(hr, text="⧉", width=3, command=lambda: places.mirror(app, self.txt_prev, "own_preview", "Beitrag (Discord-Markdown)")),
            "Diesen Text im eigenen Fenster zeigen, z. B. auf dem zweiten Monitor").pack(side="right")
        self.part_btns = ttk.Frame(right)               # eigene Zeile, bricht bei vielen Nachrichten um
        self.part_btns.pack(fill="x", pady=(0, 4))
        self._part_buttons = []
        right.bind("<Configure>", lambda e: self._flow_parts(e.width - 8), add="+")
        st = ttk.Frame(right)
        st.pack(fill="x", pady=(0, 4))
        self._step = 0
        self.btn_step = ttk.Button(st, text="", style="Accent.TButton", command=self.next_step)
        self.btn_step.pack(side="left", fill="x", expand=True)
        ttk.Button(st, text="↺ von vorn", command=self.reset_steps).pack(side="left", padx=4)
        self.btn_forum = ttk.Button(hr, text="↗ Forum", command=self.open_forum)     # nur öffentliche Fassung
        self._wait = 0                                  # Sekunden bis zum Ende der Forumssperre
        self.init_keys(app)
        ttk.Checkbutton(st, text=f"⌨ Mit Taste {self.hotkey_name}", variable=self.var_hotkey,
                        command=self._toggle_hotkey).pack(side="left", padx=4)
        cs_row = ttk.Frame(right)
        cs_row.pack(fill="x", pady=(0, 4))
        ttk.Label(cs_row, text="Status des Falls:").pack(side="left")
        self.cmb_status = ttk.Combobox(cs_row, state="readonly", width=21, height=len(cs.STATUS), values=[tr_(x) for x in cs.STATUS])
        self.tip_status = tip(self.cmb_status, "")._tip
        self.cmb_status.pack(side="left", padx=4)
        self.cmb_status.bind("<<ComboboxSelected>>", lambda e: self.set_status(cs.STATUS[self.cmb_status.current()]))
        ttk.Label(cs_row, text="Link zum Beitrag:").pack(side="left", padx=(8, 0))
        self.var_link = tk.StringVar()
        ent = ttk.Entry(cs_row, textvariable=self.var_link)
        ent.pack(side="left", fill="x", expand=True, padx=4)
        for ev in ("<Return>", "<FocusOut>"):
            ent.bind(ev, lambda e: self.link_entered())
        tip(ttk.Button(cs_row, text="↗", width=3, command=self.open_link), "Beitrag in Discord öffnen").pack(side="left")
        self.status, self._saved_link = cs.STATUS[0], ""
        self.show_status()
        self.txt_prev = app._textbox(right, height=16)
        self.txt_prev.master.pack(fill="both", expand=True)
        ttk.Button(right, text="📦  Paket-Ordner erstellen (Text + alle Anhänge) und öffnen", style="Accent.TButton",
                   command=self.package).pack(fill="x", pady=(6, 0))
        ttk.Label(right, style="Muted.TLabel", wraplength=700, justify="left",
                  text="Ablauf im Forum: Suchwörter in „Search and Create Post“ einfügen (Duplikate prüfen) → "
                       "Titel einfügen → Nachricht 1 einfügen → Anhänge einfügen (Strg + V) → "
                       "Tags anklicken, der letzte Schritt nennt sie → weitere Nachrichten als Antwort.").pack(anchor="w", pady=4)
        self.refresh_logs()

    # ---------- Tags ----------
    def tag_proposal(self) -> list[str]:
        app = self.app
        files = [h.file for h in getattr(app, "bug_hits", []) if h.art in ("Event", "Objekt")][:12]
        return tags.suggest(tags.names(app.cfg), self.kind, files, self.vars["recent_event"].get().strip(), self.vars["what_where"].get().strip(),
                            self.txt["cause"].get("1.0", "end"))

    def chosen_tags(self) -> list[str]:
        """Was gilt: die eigene Wahl, sonst der Vorschlag."""
        return self.tag_proposal() if self.tags is None else self.tags

    def show_tags(self):
        now = self.chosen_tags()
        self.lbl_tags.configure(text=tags.label(now, self.tags is not None) + (f"  ⚠ {tr_(tags.warning(now))}" if tags.warning(now) else ""))

    def pick_tags(self) -> tags.Picker:
        def changed(name, on):
            now = list(on) if name is None else [t for t in self.chosen_tags() if t != name] + [name] * on
            order = tags.names(self.app.cfg)
            self.tags = sorted(now, key=lambda t: order.index(t) if t in order else 99)
            self.preview()
            self.app.save_case()
            return self.tags
        return tags.Picker(self.app, self.chosen_tags(), [], changed, "Tags für diesen Beitrag", self.tag_proposal())

    @property
    def LAST(self) -> str:
        return f"Letzter Schritt – danach diese Tags anklicken: {tags.with_open(self.chosen_tags())}"

    # ---------- Fehlerart ----------
    def kind_box(self, parent) -> ttk.Combobox:
        box = ttk.Combobox(parent, state="readonly", width=14)
        box.bind("<<ComboboxSelected>>", lambda e: self.set_kind(list(kinds.NAMES)[box.current()]))
        self._kind_boxes.append(box)
        return box

    def set_kind(self, kind: str):
        self.kind, self.unfolded = kind if kind in kinds.NAMES else "", False
        self._show_cells(fresh=True)
        self.preview()

    def _fold(self):
        self.unfolded = not self.unfolded
        self._show_cells(fresh=True)

    def _show_cells(self, fresh: bool = False):
        """Nur die nötigen Felder zeigen. fresh=False: höchstens etwas dazu, damit beim Tippen nichts verschwindet."""
        every = {k for _, cells in self._cells for k, _ in cells}
        want = kinds.shown(self.kind, set(self.typed()), every, self.unfolded)
        want |= set() if fresh else self._shown
        for box in self._kind_boxes:
            box.configure(values=[tr(x) for x in kinds.NAMES.values()])
            box.set(tr(kinds.NAMES[self.kind]))
        hidden = len(every - want)
        self.btn_fold.configure(text=f"▸ Weitere Felder ({hidden})" if hidden else "▾ Weniger Felder")
        if self.kind and (hidden or self.unfolded):
            self.btn_fold.pack(side="left", padx=8)
        else:
            self.btn_fold.pack_forget()
        if want == self._shown:
            return
        self._shown = want
        for fr, cells in self._cells:
            for w in fr.pack_slaves():
                w.pack_forget()
            mine = [parts for key, parts in cells if key in want]
            for parts in mine:
                for w, info in parts:
                    w.pack(**info)
            fr.grid() if mine else fr.grid_remove()

    # ---------- Grafikkarte und Arbeitsspeicher ----------
    def hw_box(self, parent) -> ttk.Checkbutton:
        return tip(ttk.Checkbutton(parent, text="In den Bericht:", variable=self.var_hw, command=self._hw_clicked),
                   "Bei Abstürzen und Grafikfehlern von selbst angehakt")

    def _hw_clicked(self):
        self.hw_own = self.var_hw.get()
        self.preview()

    def _hw_look(self):
        """Vor jeder Vorschau: Haken nach dem Fehler setzen und die Angaben dieses PCs eintragen. Gelesen wird erst, wenn es gebraucht wird."""
        if self.hw_own is None:
            said = (self.vars["title"].get(), self.vars["title_en"].get(), self.vars["what_where"].get(), self.txt["problem"].get("1.0", "end"), self.app.txt_desc.get("1.0", "end"))
            want = self.kind in kinds.HARDWARE if self.kind else any(hardware.matters(x) for x in said)
            if want != self.var_hw.get():
                self.var_hw.set(want)
        if not self.var_hw.get() or self._hw_filled:
            return
        self._hw_filled = True                          # zuerst: Das Eintragen ruft die Vorschau wieder auf
        if self._hw_here is None:
            self._hw_here = hardware.cards(), hardware.memory()
        cards, ram = self._hw_here
        self.combos["gpu"].configure(values=cards)
        # Welche von mehreren Karten das Spiel benutzt, ist nicht sicher: Es gilt die zuletzt gewählte, sonst bleibt das Feld leer
        gpu = cards[0] if len(cards) == 1 else next((c for c in cards if c.split(",")[0] == self.app.cfg.get("gpu")), "")
        for k, v in (("gpu", gpu), ("ram", ram)):
            if v and not self.vars[k].get():
                self.auto[k] = v
                self.vars[k].set(v)

    # ---------- Einzelspieler oder Mehrspieler ----------
    GAME_MODES = {"single": "Einzelspieler", "multi": "Mehrspieler"}

    def mode_box(self, parent) -> ttk.Combobox:
        """Auswahl der Spielart. Gespeichert wird „single“ oder „multi“, angezeigt wird das Wort der gewählten Sprache."""
        box = ttk.Combobox(parent, state="readonly", width=14)
        box.bind("<<ComboboxSelected>>", lambda e: self._mode_chosen(box))
        self._mode_boxes.append(box)
        return box

    def _mode_chosen(self, box: ttk.Combobox):
        self._auto_mode = False
        self.vars["game_mode"].set(list(self.GAME_MODES)[box.current()])

    def _mode_shown(self):
        """Nach jeder Änderung und nach einem Sprachwechsel."""
        mode = self.vars["game_mode"].get()
        for box in self._mode_boxes:
            box.configure(values=[tr(x) for x in self.GAME_MODES.values()])
            box.set(tr(self.GAME_MODES.get(mode, "")))
        self.preview()

    def guess_mode(self, info: rp.SaveInfo):
        """Vorbelegen aus dem Spielstand. Was selbst gewählt ist, bleibt."""
        if info.game_mode and (self._auto_mode or not self.vars["game_mode"].get()):
            self.vars["game_mode"].set(info.game_mode)
            self.auto["game_mode"] = info.game_mode
            self._auto_mode = True

    @property
    def multiplayer(self) -> bool:
        return self.vars["game_mode"].get() == "multi"

    # ---------- Hilfen ----------
    @staticmethod
    def _placeholder(w, var: tk.StringVar, text: str):
        """Grauer Hinweistext im leeren Feld – verschwindet beim Hineinklicken, wird nie Teil des Werts."""
        lbl = ttk.Label(w, text=text, style="Hint.TLabel", cursor="xterm")

        def upd(*_):
            try:
                focused = w.focus_get() is w
            except (KeyError, tk.TclError):
                focused = False
            if var.get() or focused:
                lbl.place_forget()
            else:
                lbl.place(x=max(5, w._root().look.radius + 2), rely=0.5, anchor="w")      # nicht auf die runde Ecke
        var.trace_add("write", upd)
        w.bind("<FocusIn>", upd, add="+")
        w.bind("<FocusOut>", upd, add="+")
        lbl.bind("<Button-1>", lambda e: (w.focus_set(), upd()))
        lbl.bind("<<ThemeChanged>>", upd)
        w.after_idle(upd)
        return lbl

    def _remove(self, lst: tk.Listbox, items: list):
        self.shots_own = self.shots_own or items is self.shots and bool(lst.curselection())
        for i in reversed(lst.curselection()):
            lst.delete(i)
            items.pop(i)
        self.look_for_uploads()
        self.preview()
        self.app.sync_files()

    def refresh_logs(self):
        d = Path(self.app.cfg.get("log_dir", ""))
        opts = []
        if (d / "error.log").is_file():
            opts.append("error.log (" + tr("aktuell") + ")")
        if (d / "backup").is_dir():
            opts += [f"backup/{p.name}" for p in sorted((d / "backup").glob("error_*.log"), reverse=True)[:15]]
        self.cmb_log.configure(values=opts)
        if opts and not self.cmb_log.get():
            self.cmb_log.set(opts[0])

    def use_log(self, path: Path):
        """Dieses error.log anhängen (Fall aus dem Reiter Log-Fehler)."""
        self.refresh_logs()
        want = f"backup/{path.name}" if path.parent.name == "backup" else "error.log"
        self.cmb_log.set(next((v for v in self.cmb_log.cget("values") if str(v).startswith(want)), self.cmb_log.get()))
        self.var_log.set(True)

    def _log_needles(self) -> list[str]:
        app = self.app
        desc = app.txt_desc.get("1.0", "end")
        needles = bugsearch.find_event_ids(desc + " " + self.vars["recent_event"].get())
        needles += [h.key for h in getattr(app, "bug_hits", []) if h.art in ("Event", "Objekt")]
        return list(dict.fromkeys(needles))

    def _game_log_excerpt(self) -> str:
        """Zwischengespeichert: game.log ist groß, die Vorschau wird bei jedem Tastendruck neu gebaut."""
        if not self.var_glog.get():
            self.var_glog_info.set("")
            return ""
        d = Path(self.app.cfg.get("log_dir", ""))
        needles = tuple(self._log_needles())
        try:
            mt = (d / "game.log").stat().st_mtime
        except OSError:
            mt = 0.0
        if self._glog_cache[:2] != (needles, mt):
            text = logs.game_log_excerpt(d, list(needles)) if needles else ""
            self._glog_cache = (needles, mt, text)
        text = self._glog_cache[2]
        n = sum(1 for l in text.splitlines() if l and not l.startswith(("=====", "…")))
        self.var_glog_info.set(f"({n} Zeilen)" if text else "(keine passenden Zeilen)" if needles
                               else "(kein Event im Fall)")
        return text

    # ---------- Derselbe Spielstand in einem gemeldeten Fall ----------
    def _own_copy(self, p: Path) -> Path:
        """Die Kopie im Fallordner: der Stand beim Anhängen. Autosaves überschreibt das Spiel."""
        case = self.app.case_id(create=False)
        return self.app.files.copies(case).get(str(p), p) if case else p

    def look_for_uploads(self):
        """Steckt ein angehängter Spielstand schon in einem Beitrag? Verglichen wird der Inhalt."""
        app, own = self.app, self.app.case_id(create=False)
        reported = {c.id: c for c in app.known_cases if c.id != own and not c.kind and c.status not in cs.UNSENT and cs.DISCORD_LINK.fullmatch(c.link)
                    and (not c.edition or c.edition == (self.edition or app.edition))}          # das Beta-Forum sieht nicht jeder
        self.known_saves = {}
        for p in self.saves if reported else []:
            if c := next((reported[i] for i in app.files.cases_with(self._own_copy(p)) if i in reported), None):
                self.known_saves[p] = (c, self._first_post(c, p))
        self.save_links = {p: link for p, link in self.save_links.items() if p in self.saves}
        self._show_uploads()

    def _first_post(self, c: cs.Case, p: Path) -> str:
        """Verweist jener Fall selbst schon weiter, zählt der Beitrag, in dem die Datei wirklich hängt."""
        try:
            links = json.loads(c.file.read_text(encoding="utf-8"))["bugreport"].get("save_links") or {}
            for src, link in links.items():
                if cs.DISCORD_LINK.fullmatch(link) and casefiles.same(self.app.files.copies(c.id).get(src, Path(src)), self._own_copy(p)):
                    return link
        except (OSError, ValueError, KeyError, AttributeError, TypeError):
            pass
        return c.link

    def _show_uploads(self):
        if not self.known_saves and not self.save_links:
            self.chk_upload.pack_forget()
            return
        titles = list(dict.fromkeys(c.title[:50] for c, _ in self.known_saves.values()))
        self.chk_upload.configure(text=f"Nicht hochladen, nur verlinken: Derselbe Spielstand hängt schon an „{titles[0]}“" if titles else
                                  "Nicht hochladen, nur verlinken: Derselbe Spielstand hängt schon an einem Beitrag")
        self.var_upload.set(bool(self.save_links))
        self.chk_upload.pack(fill="x", pady=(2, 0), after=self._att_row)

    def _link_saves(self):
        self.save_links = ({p: link for p, (_, link) in self.known_saves.items()} or self.save_links) if self.var_upload.get() else {}
        self.app.save_case()
        self.preview()
        self._show_uploads()

    def _log_path(self) -> Path | None:
        if not self.var_log.get() or not self.cmb_log.get():
            return None
        d = Path(self.app.cfg.get("log_dir", ""))
        sel = self.cmb_log.get()
        return d / "error.log" if sel.startswith("error.log") else d / sel

    def add_save(self, p: Path):
        if p in self.saves:
            return
        info = rp.read_save(p)
        self.saves.append(p)
        self.lst_saves.insert("end", f"{p.name}  ·  {info.empire}  ·  {info.date}  ·  {info.size_mb} MB")
        if not self.vars["empire"].get():
            self.vars["empire"].set(info.realm)
            self.auto["empire"] = info.realm
        if not self.vars["year"].get():
            self.vars["year"].set(info.year)
            self.auto["year"] = info.year
        self.guess_mode(info)
        if not self.vars["game_version"].get() and info.version:
            self.vars["game_version"].set(info.version.split()[-1])
            self.auto["game_version"] = info.version.split()[-1]
        self.look_for_uploads()
        copy = self.app.files.base in p.parents         # im Fallordner fehlen die älteren Spielstände der Kampagne
        if not copy and (not self.vars["save_start_version"].get() or getattr(self, "_auto_start", False)):
            start = vs.version_at(Path(self.app.var_mod.get()), vs.campaign_start_time(p))
            if self.app.edition == locate.PUBLIC:       # Steam merkt sich nicht, wann welche Version da war
                if self.app.mode != "anfaenger":
                    self.app.var_info.set("„Spielstand begonnen mit“ lässt sich bei der öffentlichen Fassung nicht ermitteln. "
                                          "Wenn du es weißt, trag es bitte ein.")
            elif start:
                self.vars["save_start_version"].set(start)
                self.auto["save_start_version"] = start
                self._auto_start = True
                self.app.var_info.set(f"Savegame-Start-Version {start} (Kampagne begonnen um "
                                      f"{vs.fmt(vs.campaign_start_time(p))}, laut Git-Verlauf)")
            elif not vs.find_git():
                self.app.var_info.set("Git nicht gefunden – Savegame-Start-Version bitte von Hand wählen.")
            else:
                self.app.var_info.set("Startversion unbekannt (Kampagne älter als dein Klon) – bitte von Hand.")
        self.app.sync_files()
        self.preview()

    def add_newest_save(self):
        newest = rp.newest_saves(self.app.save_root, 1)
        if newest:
            self.add_save(newest[0])
        else:
            messagebox.showinfo("Spielstand", f"Keine Spielstände gefunden in\n{self.app.save_root}")

    def pick_saves(self):
        for p in filedialog.askopenfilenames(initialdir=str(self.app.save_root), filetypes=[("Spielstand", "*.sav")]):
            self.add_save(Path(p))

    def add_shot(self, p: Path):
        if p.is_file() and p not in self.shots:
            self.shots.append(p)
            self.lst_shots.insert("end", p.name)
            self.preview()
            self.app.sync_files()

    def pick_shots(self):
        for p in filedialog.askopenfilenames(filetypes=[("Bilder", "*.png *.jpg *.jpeg *.webp")]):
            self.shots_own = True
            self.add_shot(Path(p))

    def shot_from_bug(self):
        for img in self.app.images:
            self.add_shot(img)
        if not self.app.images:
            messagebox.showinfo("Screenshot", "In der Fehlersuche ist kein Bild angehängt.")

    def bring_shots(self):
        """Bilder der Fehlersuche kommen von selbst, auch später angehängte, bis jemand die Liste hier selbst ändert. So kommt Entferntes nicht wieder.
        Gemeldetes bleibt, wie es ist."""
        before = len(self.shots)
        if self.shots_own or self.status not in cs.UNSENT or self.app.batch:
            return
        for img in list(self.app.images):
            self.add_shot(img)
        if n := len(self.shots) - before:
            self.app.var_info.set("1 Bild aus der Fehlersuche übernommen. ✕ nimmt es nur aus dem Bericht." if n == 1 else
                                  f"{n} Bilder aus der Fehlersuche übernommen. ✕ nimmt sie nur aus dem Bericht.")

    def typed(self) -> dict[str, str]:
        """Felder mit eigenem Inhalt. Was das Werkzeug von selbst eingetragen hat, zählt nicht."""
        return {k: v.get().strip() for k, v in self.vars.items() if v.get().strip() and v.get() != self.auto.get(k)}

    def clear_clicked(self):
        """Der Stand davor bleibt gespeichert, bis wieder etwas eingetragen wird."""
        self.app.autosave.flush()
        own = self.shots_own or bool(self.shots)
        self.clear()
        self.shots_own = own                            # derselbe Fall: Geleertes füllt sich nicht von selbst wieder
        self.app.autosave.mark()

    def clear(self):
        for k, v in self.vars.items():
            if k not in ("save_start_version", "map", "mod_version", "game_version"):
                v.set("")
        for t in self.txt.values():
            t.delete("1.0", "end")
        self.saves.clear(); self.lst_saves.delete(0, "end")
        self.save_links, self.known_saves = {}, {}
        self._show_uploads()
        self.shots.clear(); self.lst_shots.delete(0, "end")
        self.shots_own = False
        self.var_tested.set(False)
        self.files.clear()
        self._auto_start = self._auto_mode = self._hw_filled = False
        self.hw_own = None
        self.edition = ""
        self.kind, self.unfolded, self.tags = "", False, None
        self.auto = {k: v.get() for k, v in self.vars.items() if v.get()}       # bleibt vom vorigen Bericht stehen
        self._show_cells(fresh=True)
        self.preview()

    def system_here(self) -> str:
        """Betriebssystem dieses PCs, einmal ermittelt."""
        if self._system is None:
            game = Path(self.app.var_game.get())
            self._system = osinfo.detect(game if game.is_dir() else None)
        return self._system

    def _chosen(self, key: str):
        if key == "mod_version":
            self.edition = self.app.edition             # die Liste zeigt die Versionen der eingestellten Fassung
        elif key == "gpu":
            self.app.set_option("gpu", self.vars["gpu"].get().split(",")[0])
        self.preview()

    def fill_auto(self):
        """Versionen automatisch eintragen."""
        app = self.app
        if not self.vars["mod_version"].get():
            self.edition = app.edition
            self.vars["mod_version"].set(rp.mod_hash(app.version))
            self.auto["mod_version"] = self.vars["mod_version"].get()
        elif not self.edition and app.version and self.vars["mod_version"].get() == rp.mod_hash(app.version):
            self.edition = app.edition                  # Fall aus einer älteren Version des Werkzeugs
        if not self.vars["game_version"].get():
            self.vars["game_version"].set(rp.game_version(Path(app.var_game.get())))
            self.auto["game_version"] = self.vars["game_version"].get()
        here = self.system_here()
        if not self.vars["system"].get():
            self.vars["system"].set(here)
            self.auto["system"] = here
        self.combos["system"].configure(values=list(dict.fromkeys([x for x in (here, *osinfo.CHOICES) if x])))
        versions = vs.recent_versions(Path(app.var_mod.get()), 6)
        vals = [h for h, _ in versions]
        self.combos["mod_version"].configure(values=vals)
        self.combos["save_start_version"].configure(values=vals)
        self._version_dates = dict(versions)
        areas = app.cfg.get("zustaendig", {})
        self.combos["area"].configure(values=[f"{k} ({v})" for k, v in areas.items()] + ["unknown"])
        self.combos["map"].configure(values=self.MAPS)

    # ---------- Speichern / Laden (Fälle) ----------
    def export(self) -> dict:
        return {"vars": {k: v.get() for k, v in self.vars.items()}, "edition": self.edition, "hardware": self.hw_own, "kind": self.kind, **({} if self.tags is None else {"tags": self.tags}),
                "txt": {k: t.get("1.0", "end").strip() for k, t in self.txt.items()},
                "tested": self.var_tested.get(), "saves": [str(p) for p in self.saves], "save_links": {str(p): link for p, link in self.save_links.items() if p in self.saves},
                "shots": [str(p) for p in self.shots], "shots_own": self.shots_own, "files": [str(p) for p in self.files],
                "german": self._before_tr or {}}

    def import_(self, d: dict, images: list[str] | None = None):
        """images: Bilder der Fehlersuche, wie sie im Fall stehen."""
        self.clear()
        self.auto = {}
        german = d.get("german")
        self.keep_german({("title_en" if k == "title" else k): ("" if k == "title" else v) for k, v in german.items()} if isinstance(german, dict) else None)
        self.edition = d.get("edition", "") if d.get("edition", "") in rp.EDITIONS else ""
        self.hw_own = d["hardware"] if isinstance(d.get("hardware"), bool) else None
        self._hw_filled = any(d.get("vars", {}).get(k) for k in ("gpu", "ram"))      # der PC, auf dem gespielt wurde
        self.tags = cs.tags_of(d)
        for k, v in d.get("vars", {}).items():
            if k in self.vars:
                self.vars[k].set(v)
        for k, v in zip(("title", "title_en"), cs.titles(d)):       # vor 1.83.0 gab es nur einen
            self.vars[k].set(v)
        for k, v in d.get("txt", {}).items():
            if k in self.txt:
                self._set(self.txt[k], v)
        self.var_tested.set(bool(d.get("tested")))
        for p in d.get("saves", []):
            if (f := self.app.kept(p)).is_file():
                self.add_save(f)
                links = d.get("save_links")
                if isinstance(links, dict) and cs.DISCORD_LINK.fullmatch(str(links.get(p, ""))):
                    self.save_links[f] = links[p]
        self._show_uploads()
        for p in d.get("shots", []):
            self.add_shot(self.app.kept(p))
        self.shots_own = cs.shots_own(d, images or [])
        self.files = [Path(p) for p in d.get("files", []) if Path(p).is_file()]
        self.set_kind(d.get("kind", ""))

    # ---------- Übernahme aus der Fehlersuche ----------
    def from_bugsearch(self):
        app = self.app
        self.fill_auto()
        desc = bugsearch.split_task(app.txt_desc.get("1.0", "end").strip())[0]
        own = desc.split("— Aus Screenshot gelesen —")[0].strip()
        m = re.search(r"^TITEL:\s*(.+)$", desc, re.M)
        ev = re.search(r"^EVENT-ID:\s*([A-Za-z]\w*\.\d+)", desc, re.M)
        if ev:
            self.vars["recent_event"].set(ev.group(1))
        if not self.vars["title"].get().strip() and (title := bugsearch.guess_title(desc, app.var_terms.get())):       # nie nur ein Datum
            self.vars["title"].set(title)
            self.auto["title"] = title
        if m and not self.vars["what_where"].get():
            self.vars["what_where"].set(f"Fenster „{m.group(1).strip(' .')}“")
        self._set(self.txt["problem"], own or self._problem_from_screen(desc))
        facts = getattr(app, "_bug_facts", []) or []
        fact_txt = ("Gesicherter Befund (automatischer Abgleich, keine KI):\n" +
                    "\n".join(f"- {f}" for f in facts)) if facts else ""
        if fact_txt:
            self._set(self.txt["cause"], fact_txt)
        analysis = getattr(app, "_last_bug_analysis", "")
        if analysis:
            de, en = app_split(analysis)
            cause = re.search(r"#+\s*Ursache\s*(.*?)(?=^#+\s|\Z)", de, re.S | re.M)
            fix = re.search(r"#+\s*Lösung\s*(.*?)(?=^#+\s|\Z)", de, re.S | re.M)
            note = {"TEILWEISE": "\n(Cross-check: only partially confirmed – root cause still open.)",
                    "KORRIGIERT": "\n(Corrected by a second AI, not yet tested in game.)",
                    "WIDERLEGT": "\n(Cross-check: REFUTED – do not report as is.)"}.get(
                getattr(app, "_verdict", ""), "")
            self._set(self.txt["cause"], "\n\n".join(x for x in (fact_txt, (cause.group(1).strip() if cause
                                                                           else de.strip()) + note) if x))
            if fix:
                self._set(self.txt["fix"], fix.group(1).strip())
            # Kurzfassung der KI nur als Vorschlag in ein leeres Feld, nie bei widerlegter Analyse
            idea = bugsearch.summary_of(analysis)
            if idea and getattr(app, "_verdict", "") != "WIDERLEGT" and self.txt["summary"].get("1.0", "end").strip() in ("", self._idea):
                self._idea = idea
                self._set(self.txt["summary"], idea)
        for img in app.images:
            self.add_shot(img)
        if not self.saves and not self._text_issue():       # für einen falschen Text braucht niemand den Spielstand
            self.add_newest_save()
        if not self.vars["area"].get():
            files = [h.file for h in getattr(app, "bug_hits", [])[:8]]
            self.vars["area"].set(rp.guess_area(files, app.cfg.get("zustaendig", {})))
        self.preview()
        self._step = 0
        app.jlog("Bugreport aus Fehlersuche übernommen", files={"bugreport_entwurf.json": json.dumps(
            self.export(), ensure_ascii=False, indent=1)})
        app.save_case()
        if app.cmb_model.get().strip() and getattr(app, "_engines", ([], False))[0]:
            self.translate(own_title="title_en" in self.typed())    # Forum ist englisch -> gleich übersetzen

    @staticmethod
    def _problem_from_screen(desc: str) -> str:
        """Kurze Problembeschreibung aus dem vom Bildmodell gelesenen Block statt des ganzen Rohtextes."""
        def field(name: str) -> str:
            m = re.search(rf"^{name}:\s*(.*?)(?=^[A-ZÄÖÜ\-]{{4,}}:|\Z)", desc, re.S | re.M)
            v = m.group(1).strip() if m else ""
            return "" if v.lower().strip(" .") in ("keine", "none", "") else v
        title, text, odd, key = field("TITEL"), field("TEXT"), field("AUFFÄLLIG"), field("SCHLÜSSEL")
        if not (title or text or odd):
            return desc
        out = []
        if title:
            out.append(f"Fenster „{title}“" + (f" (Schlüssel {key})" if key else "") + ":")
        if odd:
            out.append(odd)
        if text:
            out.append(f"Angezeigter Text: „{text if len(text) <= 300 else text[:300] + ' …'}“")
        return "\n".join(out)

    @staticmethod
    def _set(t: tk.Text, s: str):
        t.delete("1.0", "end")
        t.insert("1.0", s)

    # ---------- Übersetzen (lokal) ----------
    def _mask(self, text: str, store: list[str]) -> str:
        def rep(m):
            store.append(m.group(0))
            return f"⟦{len(store) - 1}⟧"
        return self.PROTECT.sub(rep, text)

    def keep_german(self, fields: dict | None):
        """Fassung vor der Übersetzung. Sie gehört zum Fall, sonst holte der Knopf den Text eines anderen zurück."""
        self._before_tr = fields or None
        self.btn_undo_tr.configure(state="normal" if fields else "disabled")

    def undo_translation(self):
        """Stellt die Felder wieder her, wie sie vor der letzten Übersetzung waren."""
        if self._before_tr:
            for k, v in self._before_tr.items():
                if k in self.txt:
                    self._set(self.txt[k], v)
                else:
                    self.vars[k].set(v)
            self.keep_german(None)
            self.app.var_info.set("Deutsche Fassung wiederhergestellt.")
            self.preview()

    def translate(self, own_title: bool = False):
        """Der Titel bleibt, wie er ist, seine Übersetzung kommt in das Feld für das Forum.
        own_title: Dort steht schon etwas Getipptes, das wird nicht ungefragt ersetzt. Beim Klick auf „🌐 Felder ins Englische“ schon."""
        app = self.app
        raw = {k: self.vars[k].get() for k in ("title", "what_where", "recent_action", "map") if k != "title" or not own_title}
        raw.update({k: self.txt[k].get("1.0", "end").strip() for k in ("summary", "problem", "cause", "fix")})
        if "title" in raw:
            raw["title_en"] = self.vars["title_en"].get()    # nur gemerkt, für „Deutsch zurück“
        store: list[str] = []
        marks: dict[str, list[str]] = {}
        fields = {}
        for k, v in raw.items():
            masked = self._mask(v, store)
            rest = re.sub(r"⟦\d+⟧", "", masked)
            if not re.search(r"[A-Za-zÄÖÜäöüß]{2,}", rest) or v.strip() in (*self.MAPS, self._idea):
                continue                       # nur Code/Spieltext oder feste Auswahl -> bleibt wie es ist
            if k == "title_en":
                continue
            fields[k] = masked
            marks[k] = re.findall(r"⟦\d+⟧", masked)
        if not fields:
            app.var_info.set("Nichts zu übersetzen – Code und Spieltexte in „…“ bleiben bewusst deutsch.")
            return
        prompt = ("Translate the values of this JSON from German (or Finnish) to clear, concise British English for a bug report in the "
                  "Discord forum of the Stellaris mod 'Star Trek New Horizons'. Markers like ⟦0⟧ stand for code or "
                  "quoted German in-game text: copy every marker exactly once, unchanged, at the matching place. "
                  "Keep file paths, keys, event IDs and [commands] unchanged. Do not add information. "
                  "Keep 'title' under 80 characters. Return ONLY the JSON with the same keys.\n\n"
                  + json.dumps(fields, ensure_ascii=False, indent=1))
        model = app.cmb_model.get().strip()
        case = app.case_id()                       # dorthin kommt die Übersetzung, auch wenn dann ein anderer Fall offen ist
        self.btn_tr.configure(state="disabled")
        app.var_info.set(f"Übersetze Bugreport mit {model} …")

        def work():
            try:
                quick = {"think": False} if "thinking" in app._abilities.get(model, ()) else {}      # Übersetzen braucht kein Nachdenken
                body = json.dumps(quick | {"model": model, "stream": False, "format": "json",
                                   "keep_alive": app.cfg.get("ollama_keep_alive", "3m"),
                                   "messages": [{"role": "user", "content": prompt}],
                                   "options": {"temperature": 0.1, "num_ctx": 16384}}).encode()
                req = urllib.request.Request(app.cfg["ollama_url"].rstrip("/") + "/api/chat", data=body,
                                             headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=600) as r:
                    data = json.loads(r.read().decode("utf-8"))
                out = json.loads(data.get("message", {}).get("content", "{}"))
                app.q.put(("for_case", (case, "translated", (out, raw, marks, store))))
            except Exception as exc:  # noqa: BLE001
                err = str(exc)        # exc gibt es nach dem except-Block nicht mehr
                app.q.put(("callback", lambda: self._translation_failed(err)))
        threading.Thread(target=work, daemon=True).start()

    def _translation_failed(self, err: str):
        self.btn_tr.configure(state="normal")
        if self.app.batch:                                  # dort wartet niemand auf einen Klick
            self.app.var_info.set(f"Übersetzen fehlgeschlagen: {err}")
        else:
            messagebox.showerror("Übersetzen", f"Fehlgeschlagen: {err}")

    def _apply_translation(self, out: dict, raw: dict, marks: dict, store: list):
        """raw: die Felder, wie sie beim Start waren. Was seitdem geändert wurde, bleibt stehen."""
        skipped, now = [], {k: t.get("1.0", "end").strip() for k, t in self.txt.items()} | {k: v.get() for k, v in self.vars.items()}
        for k, tokens in marks.items():
            if now[k] != raw[k] or k == "title" and now["title_en"] != raw["title_en"]:
                skipped.append(k)
                continue
            val = out.get(k)
            if not isinstance(val, str) or not val.strip():
                skipped.append(k)
                continue
            if sorted(re.findall(r"⟦\d+⟧", val)) != sorted(tokens):
                skipped.append(k)              # Modell hat geschützte Teile verändert -> Original behalten
                continue
            val = re.sub(r"⟦(\d+)⟧", lambda m: store[int(m.group(1))], val).strip()
            if k in self.txt:
                self._set(self.txt[k], val)
            else:
                self.vars["title_en" if k == "title" else k].set(val)
        self.btn_tr.configure(state="normal")
        self.keep_german({k: now[k] for k in raw if k != "title"})
        self.app.jlog("Bugreport übersetzt", meta={"nicht übersetzt": ", ".join(skipped)},
                      files={"uebersetzung_antwort.json": json.dumps(out, ensure_ascii=False, indent=1)})
        names = dict(self.FIELDS) | {"summary": "Kurzfassung", "problem": "Problem", "cause": "Ursache", "fix": "Lösung"}
        self.app.var_info.set("Bugreport übersetzt – Code und Spieltexte in „…“ unverändert. Bitte gegenlesen."
                              + (f" Nicht übersetzt (bitte von Hand): {', '.join(names.get(k, k) for k in skipped)}"
                                 if skipped else ""))
        self.preview()
        self.app.save_case()

    # ---------- Vorschau und Paket ----------
    def build(self) -> rp.Report:
        v = {k: var.get().strip() for k, var in self.vars.items()}
        for k in ("save_start_version", "map"):
            if k == "map" or self.app.edition == locate.BETA:
                self.app.cfg[f"rep_{k}"] = v[k]
        log = self._log_path()
        ex = self._game_log_excerpt()
        excerpts = {"game_log_excerpt.txt": ex} if ex else {}
        if not self.var_hw.get():
            v["gpu"] = v["ram"] = ""
        v["title"] = v.pop("title_en") or v["title"]           # im Forum, bei der Taste und im Paket gilt der englische
        saves = {p: self._own_copy(p) for p in self.saves}      # hochgeladen wird der Stand beim Anhängen, nicht ein inzwischen überschriebener Autosave
        texts = {k: cs.private(t.get("1.0", "end")) for k, t in self.txt.items()}
        return rp.Report(**{k: cs.private(x) for k, x in v.items()}, **texts, edition=self.edition, excerpts=excerpts, boxed=self.var_boxed.get(), short=self.var_short.get(),
                         fix_tested=self.var_tested.get(), saves=list(saves.values()), save_links={saves[p]: link for p, link in self.save_links.items() if p in saves}, screenshots=list(self.shots),
                         logs=[log] if log else [], files=list(self.files))

    def _text_issue(self) -> bool:
        """Reiner Textfehler? Eine gewählte Fehlerart geht vor."""
        app = self.app
        return self.kind == "text" if self.kind else chain.is_text_issue(app.txt_desc.get("1.0", "end"), app.var_task.get(), app._bug_ctx_text)

    def preview(self):
        self._show_cells()
        self._hw_look()
        self.show_tags()
        r = self.build()
        self.var_full_title.set(r.full_title())
        n = len(r.title.strip()) + len(f"[{r.mod_version}] - ")
        title = f"Titel: {n}/{rp.TITLE_LIMIT} Zeichen"
        self.lbl_title.configure(text=title)
        self.var_search.set(r.search_words())
        self._parts = r.parts()
        import dataclasses
        left = rp.german_left(dataclasses.replace(r, boxed=False).body() + "\n" + r.title)   # Kasten nicht prüfen-blind
        p = self.app.pal
        needs = set(kinds.NEEDS[self.kind])
        if not self.kind and self._text_issue():
            needs.discard("save")                       # ein falscher Text steht in der Mod, dafür braucht niemand den Spielstand
        light, notes = cs.checklist(r, left, self._earlier(), self.app.mode == "anfaenger", self.var_hw.get(), needs)
        head, colour = {"rot": ("● Noch nicht melden", "bad"), "gelb": ("● Kann raus, besser wäre mehr", "warn"),
                        "grün": ("● Vollständig, kann gemeldet werden", "ok")}[light]
        self.lbl_light.configure(text=head, foreground=p[colour])
        self.lbl_check.configure(text="\n".join(notes))
        self.var_files.set("Weitere Anhänge: " + ", ".join(f.name for f in self.files) if self.files else "")
        if self.vars["save_start_version"].get() and self.vars["mod_version"].get() and \
                self.vars["save_start_version"].get() != self.vars["mod_version"].get():
            self.lbl_title.configure(text=title + " · Hinweis: Spielstand mit älterer Mod-Version begonnen")
        sep = "\n\n" + "─" * 30 + " nächste Nachricht " + "─" * 30 + "\n\n"
        self._set(self.txt_prev, sep.join(self._parts))
        for w in self.part_btns.winfo_children():
            w.destroy()
        self._part_buttons = []
        for i, part in enumerate(self._parts, 1):
            b = ttk.Button(self.part_btns, text=self._part_label(i),
                           command=lambda p=part, n=i: self.copy_part(p, n))
            self._part_buttons.append(b)
        self.lbl_parts.configure(text=f"{len(self._parts)} Nachrichten, Grenze {rp.DISCORD_LIMIT} Zeichen je Nachricht"
                                 if len(self._parts) > 1 else
                                 f"gekürzt – voller Bericht als {rp.DETAILS} im Anhang" if r.is_short() and r.summary.strip() else
                                 "gekürzt – bitte das Feld „Kurzfassung“ ausfüllen" if r.is_short() else "")
        self._flow_parts()
        self._update_step_label()
        if self.public and not self.btn_forum.winfo_manager():
            self.btn_forum.pack(side="right")
        elif not self.public:
            self.btn_forum.pack_forget()

    @property
    def public(self) -> bool:
        """Gehört dieser Bericht ins öffentliche Forum?"""
        return (self.edition or self.app.edition) == locate.PUBLIC

    def open_forum(self):
        self.show_post(rp.PUBLIC_FORUM)

    # ---------- Status und frühere Fälle ----------
    def _earlier(self) -> list:
        app = self.app
        case = {"desc": app.txt_desc.get("1.0", "end"), "terms": app.var_terms.get(), "bugreport": self.export(),
                "hits": [vars(h) for h in app.bug_hits], "log_ids": app._log_ids}
        return cs.earlier(cs.case_names(case), app.known_cases, app.case_id(create=False))

    def show_status(self):
        for box in self._mode_boxes:                    # Wörter in der gewählten Sprache
            box.configure(values=[tr(x) for x in self.GAME_MODES.values()])
            box.set(tr(self.GAME_MODES.get(self.vars["game_mode"].get(), "")))
        self.cmb_status.configure(values=[tr(x) for x in cs.STATUS])
        self.cmb_status.set(tr(self.status) if self.status else "")
        self.tip_status.text = cs.in_forum(self.status) or cs.forum_list()

    def load_status(self, status: str, link: str):
        """Aus einem gespeicherten Fall. Alte Fälle haben keinen Status und bekommen auch keinen untergeschoben."""
        self.status, self._saved_link = status if status in cs.STATUS else "", link
        self.var_link.set(link)
        self.show_status()

    def set_status(self, status: str):
        self.status = status
        self.show_status()
        self.app.jlog("Status geändert", meta={"Status": status, "Link": self.link})
        self.app.save_case()
        self.app.var_info.set(f"Status des Falls: {status}")

    @property
    def link(self) -> str:
        return self.var_link.get().strip()

    def link_entered(self):
        """Mit dem Link zum Beitrag ist der Fall gemeldet."""
        if self.link == self._saved_link:
            return
        if self.link and not cs.DISCORD_LINK.fullmatch(self.link):
            self.app.var_info.set("Das ist kein Link zu einem Discord-Beitrag (https://discord.com/channels/…) – nicht gespeichert.")
            return
        self._saved_link = self.link
        if self.link and self.tags is None and self.status in cs.UNSENT:
            self.tags = self.chosen_tags()              # mit diesen Tags steht er jetzt im Forum
        self.set_status("gemeldet" if self.link and self.status in cs.UNSENT else self.status)

    def open_link(self):
        self.show_post(self.link)

    def show_post(self, link: str):
        """Beitrag in der Discord-App zeigen, ohne App im Browser."""
        if cs.DISCORD_LINK.fullmatch(link):
            if not winhelp.open_in_discord(link):
                webbrowser.open(link)
        else:
            self.app.var_info.set("Kein Link zum Beitrag eingetragen. In Discord: Rechtsklick auf den Beitrag → Link kopieren.")

    def _part_label(self, i: int) -> str:
        return f"📋 {'Nachricht ' if len(self._parts) <= 6 else ''}{i} ({rp.msg_len(self._parts[i - 1])}/{rp.DISCORD_LIMIT})"

    def _flow_parts(self, width: int = 0):
        """Nachrichten-Knöpfe nebeneinander, bei zu wenig Platz in weiteren Zeilen."""
        width = width or self.part_btns.winfo_width()
        if width < 50 or not self._part_buttons:
            width = max(width, 700)
        x = row = col = 0
        for b in self._part_buttons:
            w = b.winfo_reqwidth() + 4
            if col and x + w > width:
                x, row, col = 0, row + 1, 0
            b.grid(row=row, column=0, sticky="w", padx=(x, 0), pady=1)
            x, col = x + w, col + 1

    # ---------- Schritt für Schritt ins Forum ----------
    def _steps(self) -> list[tuple[str, object]]:
        steps: list[tuple[str, object]] = [("Suchwörter (Duplikate prüfen)", self.var_search.get()),
                                           ("Titel", self.var_full_title.get())]
        for i, part in enumerate(self._parts, 1):
            steps.append((f"Nachricht {i}" + (" (erster Beitrag)" if i == 1 else " (als Antwort)"), part))
            if i == 1:
                steps.append(("Anhänge in die Zwischenablage legen", self.copy_attachments))
        return steps

    def _update_step_label(self):
        steps, wait = self._steps(), self._wait
        if self._step >= len(steps):
            self.btn_step.configure(text=f"✓ Alles kopiert – Tags anklicken: {tags.with_open(self.chosen_tags())}. Dann unten den Link eintragen", state="normal")
            return
        label = steps[self._step][0]
        verb = "" if callable(steps[self._step][1]) else "kopieren: "
        txt = f"▶ Schritt {self._step + 1}/{len(steps)} – {verb}{label}"
        self.btn_step.configure(text=(f"⏳ {wait} s Sperre im Forum – dann " + txt[2:]) if wait else txt,
                                state="disabled" if wait else "normal")

    def reset_steps(self):
        self._step = 0
        self._update_step_label()

    def next_step(self):
        if self._wait:                                   # per Taste erreichbar, auch wenn der Knopf gesperrt ist
            return
        steps = self._steps()
        if self._step >= len(steps):
            if self.var_hotkey.get():                    # fertig: die Taste wieder freigeben
                self.hotkey_off()
            self.reset_steps()
            return
        label, what = steps[self._step]
        self._note = ""
        if callable(what):
            if not what():
                self._show_bubble("", label)
                return
        else:
            self.app.copy_str(what)
            self.app.var_info.set(f"Kopiert: {label} – jetzt in Discord einfügen (Strg + V).")
        self._step += 1
        # Ab der zweiten Nachricht gilt die Sperre (Slowmode) des Forums
        nxt = steps[self._step][0] if self._step < len(steps) else ""
        wait = int(self.app.cfg.get("discord_slowmode_s", 6)) if nxt.startswith("Nachricht") and \
            not nxt.startswith("Nachricht 1") else 0

        def tick(left):
            self._wait = max(left, 0)
            self._update_step_label()
            self._show_bubble(label, nxt)
            if left > 0:
                self.app.after(1000, lambda: tick(left - 1))
        tick(wait)

    def copy_part(self, part: str, n: int):
        """Kopiert Nachricht n; die nächste wird erst nach der Sperrzeit des Forums freigegeben."""
        self.app.copy_str(part)
        wait = int(self.app.cfg.get("discord_slowmode_s", 6))
        if n < len(self._part_buttons) and wait > 0:
            nxt = self._part_buttons[n]
            nxt.configure(state="disabled")

            def tick(left):
                if not nxt.winfo_exists():
                    return
                if left <= 0:
                    nxt.configure(state="normal", text=self._part_label(n + 1))
                    return
                nxt.configure(text=f"⏳ {left} s")
                self.app.after(1000, lambda: tick(left - 1))
            tick(wait)

    def copy_attachments(self) -> bool:
        """Paket erstellen und alle Dateien daraus in die Zwischenablage legen."""
        made = self._make_package()
        if not made:
            return False
        folder, r, big = made
        files = rp.attachments(folder)
        if not files:
            self.app.var_info.set("Keine Anhänge in diesem Bericht – weiter mit dem nächsten Schritt.")
            return True
        if not winhelp.copy_files(files[:rp.MAX_FILES], self.app.winfo_id()):
            self.app.var_info.set("Zwischenablage nicht verfügbar – Dateien bitte aus dem Ordner ziehen.")
            self._open(folder)
            return True
        self.app.var_info.set(f"{min(len(files), rp.MAX_FILES)} Anhänge kopiert – jetzt in Discord einfügen (Strg + V).")
        if big or len(files) > rp.MAX_FILES:
            self._open(folder)
            self._tell("Anhänge", "\n\n".join(
                ([f"Discord nimmt {rp.MAX_FILES} Dateien je Nachricht. Die übrigen {len(files) - rp.MAX_FILES} bitte aus "
                  "dem Ordner nachreichen."] if len(files) > rp.MAX_FILES else []) + ([self._big_note(big)] if big else [])))
        return True

    @staticmethod
    def _open(folder: Path):
        if sys.platform == "win32":
            os.startfile(str(folder))

    def _big_note(self, big: list[str]) -> str:
        limit = float(self.app.cfg.get("discord_upload_mb", 50))
        return (f"Hinweis: {', '.join(big)} ist größer als {limit:g} MB (Grenze in einstellungen.json: "
                "discord_upload_mb) – Discord könnte das ablehnen.")

    def _make_package(self) -> tuple[Path, rp.Report, list[str]] | None:
        """(Ordner, Bericht, zu große Dateien) – None, wenn der Titel fehlt."""
        r = self.build()
        if not r.title.strip():
            self._tell("Bugreport", "Bitte zuerst einen Titel eingeben.")
            return None
        self.app.save_cfg()
        self.app.save_case()
        folder = rp.make_package(r, self.app.app_dir / "bugreports", cs.clean_file)
        self.app.jlog("Bugreport-Paket erstellt", meta={"Ordner": str(folder), "Nachrichten": len(r.parts())},
                      files={"forum_titel.txt": r.full_title(),
                             "forum_beitrag.md": ("\n\n----- nächste Nachricht -----\n\n").join(r.parts())})
        limit = float(self.app.cfg.get("discord_upload_mb", 50))
        self.app.var_info.set(f"Bugreport-Paket: {folder}")
        return folder, r, [p.name for p in rp.attachments(folder) if p.stat().st_size > limit * 1_048_576]

    def package(self):
        made = self._make_package()
        if not made:
            return
        folder, r, big = made
        msg = f"Paket erstellt:\n{folder}"
        if big:
            msg += "\n\n" + self._big_note(big)
        if len(r.parts()) > 1:
            msg += (f"\n\nDer Beitrag hat {len(r.parts())} Nachrichten. Das Forum hat eine Sperre von 5 s: "
                    "der Knopf für die nächste Nachricht wird nach dem Kopieren kurz gesperrt.")
        messagebox.showinfo("Bugreport", msg)
        self._open(folder)


def app_split(text: str) -> tuple[str, str]:
    m = re.search(r"^#+\s*Discord.*$", text, re.M | re.I)
    return (text, "") if not m else (text[:m.start()], text[m.end():])


# ==========================================================================
# Testmod
# ==========================================================================
class TestmodPage:
    RESULT_LABEL = {"ok": "✓ funktioniert", "fail": "✗ geht nicht", "changed": "⚠ nach Test geändert", "": "– ungetestet"}

    def __init__(self, app, page: ttk.Frame):
        self.app = app
        self._sugg: list[tuple[str, str, str]] = []
        top = ttk.Frame(page)
        top.pack(fill="x")
        self.var_state = tk.StringVar()
        ttk.Label(top, textvariable=self.var_state, style="Head.TLabel").pack(side="left")
        ttk.Button(top, text="Testmod einrichten", command=self.setup).pack(side="right")
        self.lbl_how = ttk.Label(page, style="Muted.TLabel", wraplength=1400, justify="left")
        self.lbl_how.pack(anchor="w", pady=(4, 8))
        self.show_edition()

        pan = ttk.PanedWindow(page, orient="horizontal")
        pan.pack(fill="both", expand=True)
        left = ttk.Frame(pan, padding=(0, 0, 8, 0))
        right = ttk.Frame(pan, padding=(8, 0, 0, 0))
        pan.add(left, weight=1)
        pan.add(right, weight=1)

        # --- Vorschläge der KI-Analyse
        ttk.Label(left, text="Vorschläge der KI-Analyse (aktueller Fall)", style="Head.TLabel").pack(anchor="w")
        self.lst_sugg = tk.Listbox(left, height=4, relief="flat", highlightthickness=0,
                                   selectmode="extended", exportselection=False)
        self.lst_sugg.pack(fill="x")
        sb = ttk.Frame(left)
        sb.pack(fill="x", pady=(2, 6))
        ttk.Button(sb, text="In die Felder laden", command=self.sugg_to_fields).pack(side="left")
        ttk.Button(sb, text="Markierte als Textkorrektur speichern", command=self.sugg_save).pack(side="left", padx=4)
        self.var_sugg_info = tk.StringVar()
        ttk.Label(sb, textvariable=self.var_sugg_info, style="Muted.TLabel").pack(side="left", padx=6)

        # --- Dateien
        ttk.Label(left, text="Geänderte Dateien", style="Head.TLabel").pack(anchor="w")
        self.tree = app._tree(left, [("rel", "Datei", 330, True), ("state", "Status", 150, False),
                                     ("test", "Test", 150, False), ("note", "Notiz", 200, True)])
        self.tree.configure(height=4)
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show_diff())
        b = ttk.Frame(left)
        b.pack(fill="x", pady=2)
        ttk.Label(b, text="Aus dem Fall:").pack(side="left")
        self.cmb_files = ttk.Combobox(b, width=46)
        self.cmb_files.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(b, text="Übernehmen", command=self.add_case_file).pack(side="left")
        ttk.Button(b, text="Andere …", command=self.add_file).pack(side="left", padx=4)
        b2 = ttk.Frame(left)
        b2.pack(fill="x", pady=2)
        ttk.Button(b2, text="Öffnen", command=self.open_file).pack(side="left")
        ttk.Button(b2, text="Herausnehmen", command=self.remove).pack(side="left", padx=4)

        # --- Textkorrektur
        ttk.Label(left, text="Textkorrektur (ersetzt einzelne Schlüssel)", style="Head.TLabel").pack(anchor="w", pady=(8, 2))
        g = ttk.Frame(left)
        g.pack(fill="x")
        self.var_key, self.var_de, self.var_en = tk.StringVar(), tk.StringVar(), tk.StringVar()
        ttk.Label(g, text="Schlüssel:").grid(row=0, column=0, sticky="w")
        self.cmb_key = ttk.Combobox(g, textvariable=self.var_key)
        self.cmb_key.grid(row=0, column=1, sticky="ew", pady=1)
        self.cmb_key.bind("<<ComboboxSelected>>", lambda e: self.load_loc(quiet=True))
        for r, (lbl, var) in enumerate((("Deutsch", self.var_de), ("Englisch", self.var_en)), 1):
            ttk.Label(g, text=lbl + ":").grid(row=r, column=0, sticky="w")
            ttk.Entry(g, textvariable=var).grid(row=r, column=1, sticky="ew", pady=1)
        g.columnconfigure(1, weight=1)
        lb = ttk.Frame(left)
        lb.pack(fill="x", pady=4)
        ttk.Button(lb, text="Original aus STNH laden", command=self.load_loc).pack(side="left")
        ttk.Button(lb, text="Textkorrektur speichern", command=self.save_loc).pack(side="left", padx=6)
        self.var_src = tk.StringVar(value="")
        ttk.Label(lb, textvariable=self.var_src, style="Muted.TLabel").pack(side="left", padx=6)
        self.lst_loc = tk.Listbox(left, height=4, relief="flat", highlightthickness=0,
                                  selectmode="extended", exportselection=False)
        self.lst_loc.pack(fill="x")
        self.lst_loc.bind("<<ListboxSelect>>", lambda e: self._loc_pick())
        b3 = ttk.Frame(left)
        b3.pack(fill="x", pady=2)
        ttk.Button(b3, text="Herausnehmen", command=self.remove_loc).pack(side="left")
        self.app.texts_extra = getattr(self.app, "texts_extra", []) + [self.lst_loc, self.lst_sugg]

        # --- Testergebnis
        ttk.Label(right, text="Ergebnis im Spiel (für markierte Dateien und Texte)", style="Head.TLabel").pack(
            anchor="w", pady=(8, 2))
        rb = ttk.Frame(right)
        rb.pack(fill="x")
        ttk.Button(rb, text="✓ funktioniert", command=lambda: self.mark("ok")).pack(side="left")
        ttk.Button(rb, text="✗ funktioniert nicht", command=lambda: self.mark("fail")).pack(side="left", padx=4)
        ttk.Button(rb, text="↺ ungetestet", command=lambda: self.mark("")).pack(side="left")

        # --- Bugreport
        rp_ = ttk.Frame(right)
        rp_.pack(fill="x", pady=(10, 0))
        ttk.Button(rp_, text="→ Bugreport (getestete Lösung)", style="Accent.TButton",
                   command=self.to_report).pack(side="left")
        self.var_fails = tk.BooleanVar(value=bool(app.cfg.get("report_failed_attempts", True)))
        ttk.Checkbutton(rp_, text="Fehlversuche kurz erwähnen", variable=self.var_fails,
                        command=lambda: app.cfg.update(report_failed_attempts=self.var_fails.get())).pack(
            side="left", padx=8)
        ttk.Label(right, style="Muted.TLabel", wraplength=600, justify="left",
                  text="Ohne Markierung kommen alle Änderungen dieses Falls mit „✓ funktioniert“ in den Bericht. "
                       "Fehlversuche (✗) erscheinen als eine Zeile „Tried without success“ – das erspart den "
                       "Entwicklern, dasselbe noch einmal zu probieren.").pack(anchor="w", pady=(2, 0))

        ttk.Label(right, text="Lösung laut KI-Analyse (Skriptänderungen selbst in die Kopie eintragen)",
                  style="Head.TLabel").pack(anchor="w", pady=(10, 0))
        self.txt_sol = app._textbox(right, height=8)
        self.txt_sol.master.pack(fill="x")
        ttk.Label(right, text="Unterschied zum Original", style="Head.TLabel").pack(anchor="w", pady=(10, 0))
        self.txt_diff = app._textbox(right)
        self.txt_diff.master.pack(fill="both", expand=True)
        self.refresh()

    @property
    def tm(self) -> tm.TestMod:
        return tm.TestMod(Path(self.app.var_mod.get()))

    def _case(self) -> str:
        return self.app.case_id(create=False)

    # ---------- Anzeige ----------
    def refresh(self):
        t = self.tm
        self.var_state.set(f"Testmod: {t.root}" if t.exists else "Testmod noch nicht eingerichtet")
        self.tree.delete(*self.tree.get_children())
        self.lst_loc.delete(0, "end")
        if t.exists:
            for s in t.status():
                res = t.result("file", s["rel"])
                tag = "FEHLT_BEIDE" if "geändert" in s["state"] or "fehlt" in s["state"] else ""
                self.tree.insert("", "end", iid=s["rel"], tags=(tag,),
                                 values=(s["rel"], tr(s["state"]), tr(self.RESULT_LABEL.get(res, res)), s.get("note", "")))
            for key, langs in t.loc_entries().items():
                res = t.result("loc", key)
                mark = {"ok": "✓", "fail": "✗"}.get(res, "–")
                self.lst_loc.insert("end", f"{mark} {key}  –  " + " | ".join(
                    f"{ {'german': 'DE', 'english': 'EN'}.get(l, l)}: {v[:60]}" for l, v in langs.items()))
        self.refresh_suggestions()

    def refresh_suggestions(self):
        """Vorschläge aus der letzten KI-Analyse und Dateien/Schlüssel aus den Treffern des Falls."""
        app = self.app
        analysis = getattr(app, "_last_bug_analysis", "") or ""
        self._sugg, files = bugsearch.parse_suggestions(analysis)
        self._sugg_warn = {}
        self.lst_sugg.delete(0, "end")
        for i, (lang, key, text) in enumerate(self._sugg):
            missing = self._unsaved_targets(text)
            if missing:
                self._sugg_warn[i] = missing
            self.lst_sugg.insert("end", ("⚠ " if missing else "") +
                                 f"{ {'german': 'DE', 'english': 'EN'}[lang]}  {key}:  {text[:110]}")
        warn = sorted({n for m in self._sugg_warn.values() for n in m})
        if warn:
            self.var_sugg_info.set("⚠ event_target:" + ", ".join(warn) + " wird nirgends gespeichert – der Text "
                                   "bliebe leer. Erst die Skriptänderung (rechts) in die Kopie eintragen.")
        elif analysis and not self._sugg:
            self.var_sugg_info.set("Die Analyse enthält keine Textänderungen.")
        elif not analysis:
            self.var_sugg_info.set("Noch keine KI-Analyse in diesem Fall.")
        else:
            self.var_sugg_info.set(f"{len(self._sugg)} Vorschlag/Vorschläge")
        m = re.search(r"^#+\s*Lösung\s*(.*?)(?=^#+\s*(?:Textänderungen|Discord)|\Z)", analysis, re.S | re.M)
        self.txt_sol.delete("1.0", "end")
        self.txt_sol.insert("1.0", m.group(1).strip() if m else "")
        hits = getattr(app, "bug_hits", [])
        for h in hits:
            if h.art in ("Skript", "Event", "Objekt") and h.file.split("/")[0] in ("common", "events", "interface") \
                    and h.file not in files:
                files.append(h.file)
        mod = Path(app.var_mod.get())
        self.cmb_files.configure(values=[f for f in files if (mod / f).is_file()])
        if not self.cmb_files.get() and self.cmb_files.cget("values"):
            self.cmb_files.current(0)
        keys = [k for _, k, _ in self._sugg]
        texts = [h for h in hits if h.art == "Text"]
        objs = [h.key.lower() for h in hits if h.art in ("Event", "Objekt")]
        own = [h.key for h in texts if any(h.key.lower().startswith(o) for o in objs)]
        keys += own                                               # Texte des Events / Objekts
        keys += [h.key for h in texts if h.key not in own][:3]   # dazu die besten Texttreffer
        keys += list(self.tm.loc_entries()) if self.tm.exists else []
        self.cmb_key.configure(values=list(dict.fromkeys(keys)))

    def _unsaved_targets(self, text: str) -> list[str]:
        """event_target:NAME im Text, aber nirgends save_(global_)event_target_as = NAME (Mod + Testmod)."""
        names = set(re.findall(r"event_target:([A-Za-z0-9_]+)", text))
        if not names:
            return []
        search = getattr(self.app, "search", None)
        files = getattr(search, "_files", None) if search else None
        if files is None:
            return []                                   # ohne geladene Mod-Dateien keine sichere Aussage
        found = set()
        rx = re.compile(r"save_(?:global_)?event_target_as\s*=\s*\"?(" + "|".join(map(re.escape, names)) + r")\b")
        for _, lines in files:
            for line in lines:
                if "event_target_as" in line:
                    found |= set(rx.findall(line))
        root = self.tm.root
        if root.is_dir():
            for p in root.rglob("*.txt"):
                try:
                    found |= set(rx.findall(p.read_text(encoding="utf-8-sig", errors="replace")))
                except OSError:
                    pass
        return sorted(names - found)

    # ---------- Einrichten / Dateien ----------
    def show_edition(self):
        """Ablauf mit den Namen aus dem Launcher."""
        self.lbl_how.configure(text="Ablauf: Vorschläge der Analyse übernehmen oder selbst ändern → im Spiel testen (Playlist "
                               "„STNH Test“: Star Trek: New Horizons, darunter STNH Testfixes public) → Ergebnis markieren "
                               "(✓ / ✗) → „→ Bugreport“. Die öffentliche Fassung bleibt unverändert."
                               if self.app.edition == locate.PUBLIC else
                               "Ablauf: Vorschläge der Analyse übernehmen oder selbst ändern → im Spiel testen (Playlist "
                               "„STNH Test“: New Horizons Beta Testing, darunter STNH Testfixes) → Ergebnis markieren "
                               "(✓ / ✗) → „→ Bugreport“. Die STNH-Beta bleibt unverändert.")

    def setup(self):
        from report import game_version
        t = self.tm
        if t.exists and not messagebox.askyesno("Testmod", "Die Testmod existiert schon. Beschreibung neu schreiben?"):
            return
        t.setup(game_version(Path(self.app.var_game.get())))
        self.refresh()
        messagebox.showinfo("Testmod", f"Angelegt:\n{t.root}\n{t.mods_dir / (t.folder + '.mod')}\n\n"
                                       "Jetzt im Paradox-Launcher eine Playlist „STNH Test“ anlegen:\n"
                                       f"1. {t.base_mod_name}\n2. {t.name}")

    def _ensure(self) -> bool:
        if not self.tm.exists:
            self.setup()
        return self.tm.exists

    def _take_file(self, p: Path):
        t = self.tm
        try:
            p.resolve().relative_to(t.mod_root.resolve())
        except ValueError:
            messagebox.showerror("Testmod", "Bitte eine Datei aus dem STNH-Ordner wählen.")
            return
        note = self.app.var_terms.get()[:60] if hasattr(self.app, "var_terms") else ""
        target = t.add_file(p, note, case=self.app.case_id())
        self.app.jlog("Testmod: Datei übernommen", meta={"Datei": str(target)})
        self.refresh()
        self.app.var_info.set(f"Kopie zum Ändern angelegt: {target}")
        self._open(target)

    def add_case_file(self):
        rel = self.cmb_files.get().strip()
        if rel and self._ensure():
            self._take_file(self.tm.mod_root / rel)

    def add_file(self):
        if not self._ensure():
            return
        p = filedialog.askopenfilename(initialdir=str(self.tm.mod_root), title="STNH-Datei zum Ändern wählen")
        if p:
            self._take_file(Path(p))

    def _selected(self) -> str | None:
        sel = self.tree.selection()
        return sel[0] if sel else None

    @staticmethod
    def _open(path: Path):
        if sys.platform == "win32":
            os.startfile(str(path))

    def open_file(self):
        rel = self._selected()
        if rel:
            self._open(self.tm.root / rel)

    def show_diff(self):
        rel = self._selected()
        if rel:
            d = self.tm.diff(rel)
            self.txt_diff.delete("1.0", "end")
            self.txt_diff.insert("1.0", d or tr("(noch keine Änderung gegenüber dem Original)"))

    def remove(self):
        rel = self._selected()
        if rel and messagebox.askyesno("Testmod", f"{rel} aus der Testmod nehmen?\n(Die Datei wird ins Archiv "
                                                  "des Werkzeugs verschoben, nicht gelöscht.)"):
            self.tm.remove_file(rel, self.app.app_dir / "testmod_archiv")
            self.app.jlog("Testmod: Datei herausgenommen", meta={"Datei": rel})
            self.refresh()

    # ---------- Texte ----------
    def _sel_keys(self) -> list[str]:
        keys = list(self.tm.loc_entries())
        return [keys[i] for i in self.lst_loc.curselection() if i < len(keys)]

    def _loc_pick(self):
        """Markierte Textkorrektur in die Eingabefelder holen (zum Nachbessern)."""
        sel = self._sel_keys()
        if len(sel) == 1:
            langs = self.tm.loc_entries()[sel[0]]
            self.var_key.set(sel[0])
            self.var_de.set(langs.get("german", ""))
            self.var_en.set(langs.get("english", ""))
            self.var_src.set("In den Feldern: deine Korrektur aus der Testmod")

    def _index(self):
        app = self.app
        if app.index is None:
            import scanner
            app.var_info.set("Lese Lokalisierung …")
            app.update_idletasks()
            app.index = scanner.build_loc_index(Path(app.var_mod.get()), Path(app.var_game.get()))
        return app.index

    def load_loc(self, quiet: bool = False):
        """Holt den Text des Schlüssels aus der STNH-Beta (nie aus der Testmod)."""
        key = self.var_key.get().strip()
        if not key:
            return
        idx = self._index()
        de = idx.entries.get("german", {}).get(key)
        en = idx.entries.get("english", {}).get(key)
        if not de and not en:
            similar = self._similar_keys(key)
            self.var_de.set("")                       # keine alten Texte unter falschem Schlüssel stehen lassen
            self.var_en.set("")
            self.var_src.set("Schlüssel gibt es in STNH nicht – Felder geleert")
            if not quiet:
                messagebox.showinfo(
                    "Textkorrektur", f"„{key}“ gibt es in STNH nicht.\n\n"
                    + (f"Ähnliche vorhandene Schlüssel (Tippfehler?):\n  " + "\n  ".join(similar) + "\n\n"
                       if similar else "")
                    + "Ist es ein neuer Schlüssel (z. B. für eine geänderte Event-Datei), Texte eintragen und "
                      "„Textkorrektur speichern“ – vorher fragt das Werkzeug noch einmal nach.")
            return
        self.var_de.set(de.text if de else "")
        self.var_en.set(en.text if en else "")
        self.var_src.set("In den Feldern: Original aus STNH (öffentliche Fassung, ohne Testmod)" if self.app.edition == locate.PUBLIC else
                         "In den Feldern: Original aus STNH (Beta-Stand, ohne Testmod)")

    def _similar_keys(self, key: str) -> list[str]:
        import difflib
        idx = self._index()
        pool = set(idx.entries.get("english", {})) | set(idx.entries.get("german", {}))
        stem = key.rsplit(".", 1)[0] if "." in key else key.rsplit("_", 1)[0]
        near = sorted(k for k in pool if k.startswith(stem))[:6]
        return near or difflib.get_close_matches(key, pool, n=4, cutoff=0.8)

    def _key_used_by(self, key: str) -> list[str]:
        """Skriptdateien (Testmod zuerst, dann STNH), die den Schlüssel benutzen."""
        out = []
        rx = re.compile(r"(?<![\w.])" + re.escape(key) + r"(?![\w.])")
        root = self.tm.root
        if root.is_dir():
            for p in root.rglob("*.txt"):
                try:
                    if rx.search(p.read_text(encoding="utf-8-sig", errors="replace")):
                        out.append("Testmod: " + p.relative_to(root).as_posix())
                except OSError:
                    pass
        search = getattr(self.app, "search", None)
        for rel, lines in (getattr(search, "_files", None) or []):
            if any(key in l and rx.search(l) for l in lines):
                out.append("STNH: " + rel)
        return out

    def confirm_new(self, key: str) -> bool:
        """Neue Schlüssel nie ohne Rückfrage anlegen."""
        used = self._key_used_by(key)
        similar = self._similar_keys(key)
        msg = f"„{key}“ gibt es in STNH nicht. Neu anlegen?\n\n"
        if used:
            msg += "Benutzt von:\n  " + "\n  ".join(used[:5])
        else:
            msg += ("⚠ Kein Skript benutzt diesen Schlüssel bisher – im Spiel würde er nicht erscheinen.\n"
                    "Erst die Event-Datei in der Testmod ändern (Öffnen), dann den Text anlegen.")
        if similar:
            msg += "\n\nÄhnliche vorhandene Schlüssel (Tippfehler?):\n  " + "\n  ".join(similar)
        return messagebox.askyesno("Neuer Schlüssel", msg)

    def save_loc(self):
        key = self.var_key.get().strip()
        if not key or not (self.var_de.get().strip() or self.var_en.get().strip()):
            messagebox.showinfo("Textkorrektur", "Schlüssel und mindestens einen Text eingeben.")
            return
        idx = self._index()
        is_new = key not in idx.entries.get("german", {}) and key not in idx.entries.get("english", {}) \
            and key not in (self.tm.loc_entries() if self.tm.exists else {})
        if is_new and not self.confirm_new(key):
            return
        if not self._ensure():
            return
        texts = {"german": self.var_de.get(), "english": self.var_en.get()}
        self.tm.set_loc(key, texts, case=self.app.case_id())
        self.app.jlog("Testmod: Textkorrektur gespeichert", f"DE: {texts['german']}\nEN: {texts['english']}",
                      meta={"Schlüssel": key})
        self.app.var_info.set(f"Textkorrektur gespeichert: {key} – Spiel neu starten zum Testen.")
        self.var_src.set("In den Feldern: deine Korrektur aus der Testmod")
        self.refresh()

    def remove_loc(self):
        keys = self._sel_keys()
        if keys and messagebox.askyesno("Testmod", "Textkorrektur(en) herausnehmen?\n" + "\n".join(keys)):
            for k in keys:
                self.tm.remove_loc(k)
            self.app.jlog("Testmod: Textkorrektur herausgenommen", meta={"Schlüssel": ", ".join(keys)})
            self.refresh()

    # ---------- Vorschläge ----------
    def _sel_sugg(self) -> list[tuple[str, str, str]]:
        return [self._sugg[i] for i in self.lst_sugg.curselection() if i < len(self._sugg)]

    def sugg_to_fields(self):
        sel = self._sel_sugg() or self._sugg[:1]
        if not sel:
            return
        key = sel[0][1]
        self.var_key.set(key)
        self.var_de.set("")
        self.var_en.set("")
        self.load_loc(quiet=True)                       # Original als Grundlage, dann Vorschlag drüber
        for lang, k, text in self._sugg:
            if k == key:
                (self.var_de if lang == "german" else self.var_en).set(text)
        self.var_src.set("In den Feldern: Vorschlag der KI (noch nicht gespeichert)")

    def sugg_save(self):
        sel = self._sel_sugg()
        if not sel:
            messagebox.showinfo("Vorschläge", "Bitte Vorschläge markieren (Strg/Umschalt für mehrere).")
            return
        idx = [i for i in self.lst_sugg.curselection() if i in getattr(self, "_sugg_warn", {})]
        if idx and not messagebox.askyesno(
                "Vorschläge", "Mindestens ein Vorschlag benutzt ein event_target, das weder STNH noch die Testmod "
                              "speichert:\n  " + ", ".join(sorted({n for i in idx for n in self._sugg_warn[i]})) +
                              "\n\nOhne die passende Skriptänderung bleibt der Text im Spiel leer. Trotzdem speichern?"):
            return
        if not self._ensure():
            return
        by_key: dict[str, dict[str, str]] = {}
        for lang, key, text in sel:
            by_key.setdefault(key, {})[lang] = text
        for key, texts in by_key.items():
            self.tm.set_loc(key, texts, case=self.app.case_id())
        self.app.jlog("Testmod: KI-Vorschläge übernommen",
                      "\n".join(f"{l} {k}: {t}" for l, k, t in sel))
        self.app.var_info.set(f"{len(by_key)} Textkorrektur(en) aus der Analyse gespeichert – Spiel neu starten.")
        self.refresh()

    # ---------- Testergebnis ----------
    def mark(self, result: str):
        rels, keys = list(self.tree.selection()), self._sel_keys()
        if not rels and not keys:
            t, case = self.tm, self._case()
            loc_keys = list(t.loc_entries())
            k = self.var_key.get().strip()
            if k in loc_keys:                      # Schlüssel steht in den Feldern -> den meinen
                keys = [k]
            else:
                cands = [("file", x["rel"]) for x in t.status()
                         if not case or t.meta("file", x["rel"]).get("case", case) == case]
                cands += [("loc", x) for x in loc_keys if not case or t.meta("loc", x).get("case", case) == case]
                if len(cands) == 1:
                    (rels if cands[0][0] == "file" else keys).append(cands[0][1])
                else:
                    messagebox.showinfo(
                        "Testergebnis", "Welche Änderung hast du getestet? Bitte anklicken:\n\n"
                        "• eine Datei in „Geänderte Dateien“ oder\n"
                        "• eine Textkorrektur in der Liste unter „Original aus STNH laden“\n"
                        "(Strg/Umschalt für mehrere) – dann noch einmal ✓ oder ✗.")
                    return
        note = ""
        if result == "fail":
            from tkinter import simpledialog
            note = simpledialog.askstring("Testergebnis", "Was hat das Spiel gezeigt? (optional, kurz – kommt als "
                                                          "eine Zeile in den Bugreport)", parent=self.app) or ""
        case = self.app.case_id()
        for r in rels:
            self.tm.mark("file", r, result, note, case=case)
        for k in keys:
            self.tm.mark("loc", k, result, note, case=case)
        self.app.journal.note_round(case, test=f"{self.RESULT_LABEL.get(result, result)}: {', '.join(rels + keys)}"
                                    + (f" ({note})" if note else ""))
        self.app.jlog("Testergebnis", note, meta={"Ergebnis": self.RESULT_LABEL.get(result, result),
                                                  "Dateien": ", ".join(rels), "Schlüssel": ", ".join(keys)})
        self.refresh()

    # ---------- Bugreport ----------
    def _loc_block(self, keys: list[str], loc: dict) -> str:
        """Textkorrekturen als YAML-Block: Fundstelle, alter Text, neuer Text – je Sprache."""
        idx = self._index()
        lines = []
        for key in keys:
            for lang in ("english", "german"):
                new = loc.get(key, {}).get(lang)
                if not new:
                    continue
                old = idx.entries.get(lang, {}).get(key)
                if old:
                    lines.append(f"# {old.file}, line {old.line}")
                    lines.append(f'# before: {key}:0 "{old.text}"')
                else:
                    sib = self._sibling(key, lang)
                    lines.append(f"# NEW key – add next to {sib.key} ({sib.file}, line {sib.line})" if sib
                                 else f"# NEW key – add to localisation/{lang}/")
                lines.append(f' {key}:0 "{new}"')
        return "```yaml\n" + "\n".join(lines) + "\n```" if lines else ""

    def _sibling(self, key: str, lang: str):
        """Vorhandener Nachbarschlüssel (gleicher Anfang), neben den ein neuer Schlüssel gehört."""
        store = self._index().entries.get(lang, {})
        stem = key
        while stem:
            cut = max(stem.rfind("."), stem.rfind("_"))
            if cut <= 0:
                return None
            stem = stem[:cut]
            near = sorted(k for k in store if k.startswith(stem) and store[k].source == "mod")
            if near:
                return store[next((k for k in near if k in key), near[0])]
        return None

    def _failed_lines(self, case: str) -> list[str]:
        out = []
        for a in self.tm.attempts():
            if case and a.get("case") and a["case"] != case \
                    and a["case"] not in getattr(self, "_extra_fail_cases", set()):
                continue
            note = a.get("note") or "did not work"
            if a["kind"] == "loc":
                for lang, txt in a.get("texts", {}).items():
                    out.append(f"- `{a['id']}` ({lang}): `{txt[:150]}` → {note}")
            else:
                out.append(f"- change in `{a['id']}` → {note}")
        return out[:8]

    def to_report(self):
        t = self.tm
        if not t.exists:
            messagebox.showinfo("Testmod", "Die Testmod ist noch nicht eingerichtet.")
            return
        case = self._case()
        self._extra_fail_cases = set()
        loc = t.loc_entries()
        rels, sel_keys = list(self.tree.selection()), self._sel_keys()
        if not rels and not sel_keys:
            def in_case(kind, ident):
                c = t.meta(kind, ident).get("case", "")
                return not case or not c or c == case
            all_rels = [x["rel"] for x in t.status() if in_case("file", x["rel"])]
            all_keys = [k for k in loc if in_case("loc", k)]
            rels = [r for r in all_rels if t.result("file", r) == "ok"]
            sel_keys = [k for k in all_keys if t.result("loc", k) == "ok"]
            # ✓-Änderungen und Fehlversuche, die unter einem anderen Fall gespeichert sind (z. B. Fall neu geladen)
            other_rels = [x["rel"] for x in t.status() if x["rel"] not in all_rels and t.result("file", x["rel"]) == "ok"]
            other_keys = [k for k in loc if k not in all_keys and t.result("loc", k) == "ok"]
            other_fail = [a for a in t.attempts() if case and a.get("case") and a["case"] != case]
            self._extra_fail_cases = set()
            if other_rels or other_keys or other_fail:
                lines = [f"✓ {r}" for r in other_rels] + [f"✓ {k}" for k in other_keys] + \
                        [f"✗ {a['id']}" for a in other_fail]
                if messagebox.askyesno("Bugreport", "In der Testmod gibt es außerdem Einträge aus einem anderen "
                                                    "Fall (z. B. weil der Fall neu geladen wurde):\n\n  "
                                       + "\n  ".join(lines[:12]) + "\n\nMit in diesen Bugreport übernehmen?"):
                    rels += other_rels
                    sel_keys += other_keys
                    self._extra_fail_cases = {a["case"] for a in other_fail}
            if not rels and not sel_keys:
                if not (all_rels or all_keys):
                    messagebox.showinfo("Testmod", "In diesem Fall gibt es noch keine Änderungen in der Testmod.")
                    return
                if not messagebox.askyesno("Bugreport", "Noch nichts als „✓ funktioniert“ markiert.\n\n"
                                                        "Alle Änderungen dieses Falls als UNGETESTET übernehmen?"):
                    return
                rels, sel_keys = all_rels, all_keys
        tested = all(t.result("file", r) == "ok" for r in rels) and all(t.result("loc", k) == "ok" for k in sel_keys)
        parts = []
        for rel in rels:
            try:
                d = t.diff(rel)
            except OSError:
                d = ""
            if d:
                parts.append(f"```diff\n{d}\n```")
        if sel_keys:
            block = self._loc_block(sel_keys, loc)
            if block:
                parts.append("Localisation (tested via a `localisation/replace/` override):\n" + block)
        if self.var_fails.get():
            fails = self._failed_lines(case)
            if fails:
                parts.append("Tried without success:\n" + "\n".join(fails))
        if not parts:
            messagebox.showinfo("Testmod", "Keine Änderungen gegenüber dem Original gefunden.")
            return
        page = self.app.report_page
        new = "\n\n".join(parts)
        cur = page.txt["fix"].get("1.0", "end").strip()
        if cur and cur != new:
            ans = messagebox.askyesnocancel(
                "Bugreport", "Im Feld „Suggested fix“ steht schon etwas.\n\n"
                             "Ja = ersetzen\nNein = darunter anhängen\nAbbrechen = nichts tun")
            if ans is None:
                return
            if ans is False:
                new = cur + "\n\n" + new
        page._set(page.txt["fix"], new)
        page.var_tested.set(tested)
        page.preview()
        self.app.jlog("Testmod → Bugreport", new, meta={"getestet": "ja" if tested else "nein"})
        self.app.var_info.set(f"In den Bugreport übernommen: {len(rels)} Datei(en), {len(sel_keys)} Textkorrektur(en)"
                              + ("" if tested else " – NICHT alles als funktioniert markiert"))
        self.app.main.select(self.app.page_rep)


# ==========================================================================
# Mod-Versionen
# ==========================================================================
class NewsPage:
    """Was ist neu zwischen zwei Beta-Versionen? Nach Definitionen, mit Bezug zu Fällen und Testmod."""

    def __init__(self, app, page: ttk.Frame):
        self.app = app
        self.commits: list[tuple[str, str, str]] = []
        self.changes: list[modnews.Change] = []
        self.shown: list[modnews.Change] = []
        top = ttk.Frame(page)
        top.pack(fill="x", pady=(0, 6))
        ttk.Label(top, text="Von:").pack(side="left")
        self.cmb_old = ttk.Combobox(top, state="readonly", width=30)
        self.cmb_old.pack(side="left", padx=(4, 10))
        ttk.Label(top, text="bis:").pack(side="left")
        self.cmb_new = ttk.Combobox(top, state="readonly", width=30)
        self.cmb_new.pack(side="left", padx=(4, 10))
        self.btn = ttk.Button(top, text="▶  Was ist neu?", style="Accent.TButton", command=self.run)
        self.btn.pack(side="left")
        self.var_hits = tk.BooleanVar(value=False)
        ttk.Checkbutton(top, text="nur was meine Fälle oder die Testmod betrifft", variable=self.var_hits,
                        command=self.fill).pack(side="left", padx=12)
        ttk.Label(top, text="Suche:").pack(side="left")
        self.var_search = tk.StringVar()
        ttk.Entry(top, textvariable=self.var_search, width=24).pack(side="left", padx=4)
        self.var_search.trace_add("write", lambda *_: self.fill())
        self.var_sum = tk.StringVar(value="Liest nur den Git-Verlauf deiner Beta – ändert nichts, Fork muss nicht "
                                          "offen sein. Es zählen Versionen, die Fork schon geholt hat.")
        ttk.Label(page, textvariable=self.var_sum, style="Muted.TLabel", wraplength=1400, justify="left").pack(
            anchor="w", pady=(0, 6))
        pan = ttk.PanedWindow(page, orient="horizontal")
        pan.pack(fill="both", expand=True)
        left, right = ttk.Frame(pan, padding=(0, 0, 8, 0)), ttk.Frame(pan, padding=(8, 0, 0, 0))
        pan.add(left, weight=3)
        pan.add(right, weight=2)
        self.tree = app._tree(left, [("kind", "Art", 70, False), ("name", "Name", 280, True),
                                     ("state", "Änderung", 110, False), ("file", "Datei", 280, True),
                                     ("hint", "Betrifft", 260, True)])
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show())
        ttk.Label(right, text="Unterschied (- alt, + neu)", style="Head.TLabel").pack(anchor="w")
        self.txt = app._textbox(right)
        self.txt.master.pack(fill="both", expand=True)

    def forget(self):
        """Vergleich gehört zu einem anderen Mod-Ordner."""
        self.commits, self.changes = [], []
        for c in (self.cmb_old, self.cmb_new):
            c.configure(values=[])
            c.set("")
        self.app._set_text(self.txt, "")
        self.fill()

    def refresh(self):
        """Versionsliste laden; Vorgabe: zuletzt installierte Version -> aktuelle."""
        mod = Path(self.app.var_mod.get())
        if not (mod / ".git").is_dir():
            self.var_sum.set("Im Mod-Ordner gibt es keinen Git-Verlauf (.git) – Vergleich nicht möglich.")
            return
        try:
            commits = modnews.Repo(mod / ".git").commits(12)
        except Exception as exc:  # noqa: BLE001
            self.var_sum.set(f"Git-Verlauf nicht lesbar: {exc}")
            return
        if not commits or commits == self.commits:
            return
        self.commits = commits
        vals = [f"{v}  ({d})" for _, v, d in commits]
        self.cmb_old.configure(values=vals)
        self.cmb_new.configure(values=vals)
        self.cmb_new.current(0)
        shas = [c[0] for c in commits]
        before = [s for _, s in vs.reflog(mod) if s in shas and s != shas[0]]
        self.cmb_old.current(shas.index(before[-1]) if before else min(1, len(vals) - 1))

    def _cases(self) -> list[tuple[str, set[str]]]:
        out = []
        base = self.app.CASES
        for f in list(base.glob("*.json")) + list((base / "_archiv").glob("*.json")):
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            title = (cs.titles(d.get("bugreport", {}))[0] or d.get("title") or f.stem)[:60]
            hits = d.get("hits", [])
            names = {h["key"] for h in hits if h.get("art") in ("Event", "Objekt")
                     or h.get("text") in ("vergebene Technologie",)}
            names |= {h["key"] for h in hits if h.get("art") == "Text"
                      and any(h["key"].startswith(n) for n in names)}
            if names and not any(t == title and n == names for t, n in out):
                out.append((title, names))
        return out

    def run(self):
        self.refresh()
        i, j = self.cmb_old.current(), self.cmb_new.current()
        if i < 0 or j < 0 or i == j:
            messagebox.showinfo("Mod-Versionen", "Bitte zwei verschiedene Versionen wählen.")
            return
        if i < j:                       # Liste ist neueste zuerst: „von“ muss die ältere sein
            i, j = j, i
            self.cmb_old.current(i)
            self.cmb_new.current(j)
        old, new = self.commits[i], self.commits[j]
        app = self.app
        mod = Path(app.var_mod.get())
        t = tm.TestMod(mod)
        testfiles = [x["rel"] for x in t.status()] if t.exists else []
        testkeys = list(t.loc_entries()) if t.exists else []
        cases = self._cases()
        app._set_busy(True, "Vergleiche Versionen …")

        def work():
            try:
                ch, files = modnews.compare(modnews.Repo(mod / ".git"), old[0], new[0],
                                            lambda m: app.q.put(("info", m)))
                modnews.mark(ch, files, cases, testfiles, testkeys)
                app.q.put(("callback", lambda: self._done(ch, files, old[1], new[1])))
            except Exception as exc:  # noqa: BLE001
                err = f"Versionsvergleich fehlgeschlagen: {exc}"
                app.q.put(("error", err))
        threading.Thread(target=work, daemon=True).start()

    def _done(self, ch, files, old, new):
        self.changes = ch
        text = modnews.report(ch, old, new)
        n = {s: sum(c.state == s for c in ch) for s in ("neu", "geändert", "entfernt")}
        hits = sum(1 for c in ch if c.hint)
        self.var_sum.set(f"{old} → {new}: {len(files)} Dateien, " + ", ".join(f"{v} {k}" for k, v in n.items()) +
                         (f". {hits} Änderungen betreffen deine Fälle oder die Testmod (stehen oben)." if hits else
                          ". Keine Änderung betrifft direkt deine Fälle oder die Testmod."))
        self.fill()
        self.app._set_text(self.txt, text)
        out = self.app.journal.base / "versionen"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{old}_{new}.txt").write_text(text, encoding="utf-8")
        self.app._set_busy(False, f"Versionsvergleich {old} → {new} fertig (Text: debug\\versionen\\{old}_{new}.txt).")

    def fill(self):
        term = self.var_search.get().strip().lower()
        self.shown = [c for c in self.changes if (c.hint or not self.var_hits.get()) and
                      (not term or term in c.name.lower() or term in c.file.lower())]
        self.shown.sort(key=lambda c: (not c.hint, c.kind, c.file))
        self.tree.delete(*self.tree.get_children())
        for i, c in enumerate(self.shown[:5000]):
            self.tree.insert("", "end", iid=str(i), tags=("FEHLT_BEIDE",) if c.hint else (),
                             values=(tr(c.kind), c.name, tr(c.state), c.file, tr(c.hint)))

    def show(self):
        sel = self.tree.selection()
        if sel:
            c = self.shown[int(sel[0])]
            self.app._set_text(self.txt, f"{c.name}  ({c.state})\n{c.file}\n\n" + (c.diff() or "(kein Textunterschied)"))
