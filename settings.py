"""Fenster „Einstellungen“ (⚙): Sprache, Farbe, Form und Ordner an einer Stelle, in allen Stufen dasselbe."""
from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk

import debugclean
import lang
import locate
import look
import places
import tags
from lang import tr
from tips import tip

EDITIONS = {locate.BETA: "Beta", locate.PUBLIC: "Öffentliche Fassung (Steam-Workshop)"}

# Name, Einstellung, woran man den richtigen Ordner erkennt
FOLDERS = (("STNH (Ordner mit common, events, localisation)", "mod_root", "localisation"), ("Stellaris", "game_root", "common"),
           ("Logs (error.log, game.log)", "log_dir", ""), ("Spielstände", "save_root", ""))


def folder_ok(path: str, sub: str = "") -> bool:
    return bool(path.strip()) and (Path(path) / sub).is_dir()


class Settings(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Einstellungen")
        self.transient(app)
        self.resizable(True, False)
        self.minsize(int(860 * app.scale), 0)
        places.remember(app, self, "settings")
        f = ttk.Frame(self, padding=(20, 14))
        f.pack(fill="both", expand=True)
        f.columnconfigure(1, weight=1)

        ttk.Label(f, text="Sprache").grid(row=0, column=0, sticky="w", pady=4, padx=(0, 14))
        self.picker = lang.Picker(f, app._flags, app.set_language, lambda: app.pal)
        self.picker.grid(row=0, column=1, sticky="w")
        ttk.Label(f, text="Farbe").grid(row=1, column=0, sticky="w", pady=4)
        both = ttk.Frame(f)
        both.grid(row=1, column=1, sticky="w")
        self.cmb = ttk.Combobox(both, state="readonly", width=16)
        self.cmb.pack(side="left")
        self.cmb.bind("<<ComboboxSelected>>", lambda e: app.set_theme(list(look.THEMES)[self.cmb.current()]))
        ttk.Label(both, text="Form").pack(side="left", padx=(20, 8))
        self.cmb_form = ttk.Combobox(both, state="readonly", width=16)
        self.cmb_form.pack(side="left")
        self.cmb_form.bind("<<ComboboxSelected>>", lambda e: app.set_theme(form=list(look.FORMS)[self.cmb_form.current()]))

        ttk.Label(f, text="Fassung der Mod").grid(row=2, column=0, sticky="w", pady=4)
        self.cmb_edition = ttk.Combobox(f, state="readonly", width=38)
        self.cmb_edition.grid(row=2, column=1, sticky="w")
        self.cmb_edition.bind("<<ComboboxSelected>>", lambda e: self._choose_edition())
        self.lbl_misfit = ttk.Label(f, wraplength=int(800 * app.scale), justify="left")
        self.lbl_misfit.grid(row=3, column=1, columnspan=3, sticky="w")

        ttk.Label(f, text="Ordner", style="Head.TLabel").grid(row=4, column=0, columnspan=4, sticky="w", pady=(16, 2))
        self.rows: dict[str, tuple[tk.StringVar, ttk.Label, str]] = {}
        for n, (text, key, sub) in enumerate(FOLDERS, 5):
            var = {"mod_root": app.var_mod, "game_root": app.var_game}.get(key) or tk.StringVar(self, app.cfg[key])
            ttk.Label(f, text=text).grid(row=n, column=0, sticky="w", pady=3, padx=(0, 14))
            e = ttk.Entry(f, textvariable=var)
            e.grid(row=n, column=1, sticky="ew")
            for ev in ("<Return>", "<FocusOut>"):
                e.bind(ev, lambda _, k=key: self.apply(k))
            tip(ttk.Button(f, text="…", width=3, command=lambda k=key: self.pick(k)), "Ordner wählen").grid(row=n, column=2, padx=6)
            mark = ttk.Label(f, width=3)
            mark.grid(row=n, column=3)
            self.rows[key] = (var, mark, sub)
        ttk.Label(f, style="Muted.TLabel", text="✓ = gefunden. Das Werkzeug liest dort nur, es ändert nichts.").grid(
            row=9, column=1, columnspan=3, sticky="w", pady=(2, 0))

        self.var_look = tk.BooleanVar(self, bool(app.cfg.get("local_tools", True)))
        ttk.Checkbutton(f, text="Lokale KI darf selbst in Mod, Stellaris und Fallordner nachsehen (nur lesen)", variable=self.var_look,
                        command=lambda: app.set_option("local_tools", bool(self.var_look.get()))).grid(row=10, column=0, columnspan=4, sticky="w", pady=(14, 0))

        self.var_costs = tk.BooleanVar(self, bool(app.cfg.get("ask_costs", True)))
        ttk.Checkbutton(f, text="Vor jeder Anfrage an Claude fragen, sie kostet Kontingent", variable=self.var_costs,
                        command=lambda: app.set_option("ask_costs", bool(self.var_costs.get()))).grid(row=11, column=0, columnspan=4, sticky="w", pady=(6, 0))

        self.var_after = tk.BooleanVar(self, bool(app.cfg.get("after_game", True)))
        ttk.Checkbutton(f, text="Nach dem Beenden von Stellaris eine Übersicht zeigen", variable=self.var_after,
                        command=lambda: app.set_option("after_game", bool(self.var_after.get()))).grid(row=12, column=0, columnspan=4, sticky="w", pady=(6, 0))

        self.var_spell = tk.BooleanVar(self, bool(app.cfg.get("spell", True)))
        ttk.Checkbutton(f, text="Unbekannte Wörter in Titel, Beschreibung und Bugreport unterstreichen (Rechtsklick zeigt Vorschläge)", variable=self.var_spell,
                        command=self._spell).grid(row=13, column=0, columnspan=4, sticky="w", pady=(6, 0))
        self.lbl_spell = ttk.Label(f, style="Muted.TLabel", wraplength=int(800 * app.scale), justify="left")
        self.lbl_spell.grid(row=14, column=0, columnspan=4, sticky="w", padx=(22, 0))
        self._spell_state()

        line = ttk.Frame(f)
        line.grid(row=15, column=0, columnspan=4, sticky="ew", pady=(10, 0))
        ttk.Label(line, text="Tags im Bug-Forum, mit Komma getrennt:").pack(side="left")
        self.var_tags = tk.StringVar(self, ", ".join(tags.names(app.cfg)))
        e = ttk.Entry(line, textvariable=self.var_tags)
        ttk.Button(line, text="Standard", command=lambda: (self.var_tags.set(", ".join(tags.DEFAULT)), self._tags())).pack(side="right")
        e.pack(side="left", fill="x", expand=True, padx=6)
        for ev in ("<Return>", "<FocusOut>"):
            e.bind(ev, lambda _: self._tags())

        row = ttk.Frame(f)
        row.grid(row=16, column=0, columnspan=4, sticky="ew", pady=(18, 0))
        app.version_button(row).pack(side="left")
        ttk.Button(row, text="🩺 Absturzbericht", command=app.show_crash_report).pack(side="left", padx=8)
        ttk.Button(row, text="🧹 Debug-Ordner aufräumen", command=lambda: debugclean.Window(app)).pack(side="left")
        ttk.Button(row, text="💾 Gleiche Spielstände zusammenlegen", command=app.merge_saves).pack(side="left", padx=8)
        ttk.Button(row, text="Schließen", style="Accent.TButton", command=self.close).pack(side="right")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.close())
        self.relabel()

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
        """Nach einem Wechsel von Sprache, Farbe oder Form."""
        self.picker.show()
        for box, names, key in ((self.cmb, look.THEME_NAMES, "theme"), (self.cmb_form, look.FORMS, "form")):
            box.configure(values=[tr(x) for x in names.values()])
            box.current(list(names).index(self.app.cfg[key]))
        self.found = [ed for ed in EDITIONS if ed in self.app.editions()]
        self.cmb_edition.configure(values=[tr(EDITIONS[ed]) for ed in self.found])
        self.cmb_edition.set(tr(EDITIONS[self.app.edition]))
        self.lbl_misfit.configure(text=self.app.misfit(), foreground=self.app.pal["warn"])
        for var, mark, sub in self.rows.values():
            ok = folder_ok(var.get(), sub)
            mark.configure(text="✓" if ok else "✗", foreground=self.app.pal["ok" if ok else "bad"])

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
        var = self.rows[key][0]
        if not self.app.set_folder(key, var.get().strip()):
            var.set(self.app.cfg[key])
        self.relabel()

    def close(self):
        for key in self.rows:                               # auch das Feld, in dem der Mauszeiger noch steht
            self.apply(key)
        self._tags()
        self.destroy()
