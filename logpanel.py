"""
Einstellungen, Bereich „Spiel-Logs“: sichern an oder aus, auch im Hintergrund, alte Sicherungen einlesen, Platz (gamelogs.py, logkeeper.py).
Darunter dasselbe für Spielstände, die beim Spielen mitgesichert werden (savekeeper.py).
"""
from __future__ import annotations

import os
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import brand
import gamelogs
import savekeeper
import winhelp
from lang import num, tr
from tips import tip

SIZES = (1, 2, 5, 10, 20, 50, 0)                 # GB, 0 = keine Grenze


def show_size(n: int) -> str:
    return f"{num(n / 1024 ** 3)} GB" if n >= 1024 ** 3 else f"{num(n / 1024 ** 2)} MB"


class Panel(ttk.Frame):
    def __init__(self, parent, win):
        super().__init__(parent)
        self.win, self.app = win, win.app
        self.store = gamelogs.Store(self.app.app_dir / gamelogs.FOLDER)
        app = self.app
        app._wrapped(ttk.Label(self, style="Muted.TLabel", text="Stellaris leert game.log und error.log bei jedem Start. Das Werkzeug legt sie nach dem Spielen gepackt in den Ordner „spiellogs“, je Partie ein Ordner. Sie bleiben auf deinem PC, denn darin stehen Namen von Mitspielern.")).pack(fill="x", pady=(0, 8))
        self.var_on = win._switch(self, "Logs nach dem Spielen sichern", "Es wird nur kopiert. In den Ordnern des Spiels ändert sich nichts.", gamelogs.OPTION)
        self.var_always = win._switch(self, "Logs auch im Hintergrund sichern", "Startet mit Windows einen kleinen Helfer ohne Fenster. Er sichert auch, wenn A.R.G.U.S. zu ist, und tut nichts anderes.", gamelogs.ALWAYS, default=False, command=self.always)
        self.row_old = win.item(self, "Alter Autostart", "Im Autostart von Windows liegt noch eines der alten Skripte. Zusammen mit diesem hier würde doppelt gesichert.")
        tip(ttk.Button(self.row_old, text="Ersetzen …", command=self.replace), "Legt die alten Verknüpfungen in den Papierkorb und schaltet das Sichern im Hintergrund ein. Vorher wird gefragt.").pack()
        self.row_take = win.item(self, "Alte Sicherungen", "")
        self.btn_take = tip(ttk.Button(self.row_take, text="Einlesen …", command=self.take), "Kopiert die Sicherungen der alten Skripte hierher und ordnet sie den Partien zu. Die Originale bleiben.")
        self.btn_take.pack()
        place = win.item(self, "Platz", "")
        self.lbl_size = place.note
        self.lbl_size.pack(anchor="w")
        self.cmb = win._box(place, 18, lambda i: app.set_option(gamelogs.LIMIT, SIZES[i]))
        self.cmb.log_name = "Platz für Spiel-Logs"
        tip(self.cmb, "Ab dieser Größe sagt das Werkzeug Bescheid. Gelöscht wird nie von selbst.")
        row = ttk.Frame(place)
        row.pack(anchor="e", pady=(4, 0))
        self.btn_less = tip(ttk.Button(row, text="🧹 Aufräumen …", command=self.less), "Zeigt, was weg müsste, damit der Rest unter die Grenze passt, und fragt dann.")
        self.btn_less.pack(side="left")
        self.btn_open = tip(ttk.Button(row, text="📂 Ordner öffnen", command=self.open), "Öffnet den Ordner mit den gesicherten Logs.")
        self.btn_open.pack(side="left", padx=(6, 0))
        self.saves(win)
        self.look()

    def saves(self, win):
        """Zweiter Teil der Seite: Spielstände."""
        app = self.app
        self.copies = savekeeper.Store(app.app_dir / savekeeper.FOLDER)
        ttk.Label(self, text="Spielstände", style="Head.TLabel").pack(anchor="w", pady=(14, 2))
        app._wrapped(ttk.Label(self, style="Muted.TLabel", text="Stellaris überschreibt seine automatischen Spielstände. Mit diesem Schalter legt A.R.G.U.S. beim Spielen jeden neuen in den Ordner „spielstaende“, mit Datum und Uhrzeit. Ob du als Mitspieler im Mehrspieler eigene automatische Spielstände bekommst, ist nicht sicher. Sonst brauchst du die vom Host.")).pack(fill="x", pady=(0, 8))
        self.var_saves = win._switch(self, "Spielstände beim Spielen mitsichern", "Es wird nur kopiert. Ist „Logs auch im Hintergrund sichern“ an, geht es auch bei geschlossenem Werkzeug.", savekeeper.OPTION, default=False)
        place = win.item(self, "Platz für Spielstände", "")
        self.lbl_saves = place.note
        self.lbl_saves.pack(anchor="w")
        self.cmb_saves = win._box(place, 18, lambda i: (app.set_option(savekeeper.LIMIT, SIZES[i]), self.look()))
        self.cmb_saves.log_name = "Platz für Spielstände"
        tip(self.cmb_saves, "Ab dieser Größe sagt das Werkzeug Bescheid. Gelöscht wird nie von selbst.")
        row = ttk.Frame(place)
        row.pack(anchor="e", pady=(4, 0))
        self.btn_fewer = tip(ttk.Button(row, text="🧹 Aufräumen …", command=self.fewer), "Zeigt, was weg müsste, damit der Rest unter die Grenze passt, und fragt dann.")
        self.btn_fewer.pack(side="left")
        tip(ttk.Button(row, text="📂 Ordner öffnen", command=lambda: self.open(self.copies.folder)), "Öffnet den Ordner mit den gesicherten Spielständen.").pack(side="left", padx=(6, 0))

    # ---------- Anzeigen ----------
    def look(self):
        app, limit = self.app, self.app.cfg.get(gamelogs.LIMIT)
        rows, empty = self.store.sessions(), self.store.empties()
        used, games = sum(s.size for s in rows), len({s.game for s in rows})
        self.cmb.configure(values=[tr("ohne Grenze") if not n else f"{n} GB" for n in SIZES])
        self.cmb.current(SIZES.index(limit) if limit in SIZES else SIZES.index(5))
        self.lbl_size.configure(text=" ".join(tr(x) for x in (f"{len(rows)} Logs aus {games} Partien belegen {show_size(used)}." if rows else "Noch nichts gesichert.",
                                                                f"{len(empty)} leere Logs ohne Partie wurden nicht aufgehoben. Entweder wurde da nicht gespielt, oder das Mitschreiben in der Mod war aus." if empty else "") if x))
        self.btn_less.configure(state="normal" if limit and self.store.oldest(limit * 1024 ** 3) else "disabled")
        self.btn_less._tip.text = "Zeigt, was weg müsste, damit der Rest unter die Grenze passt, und fragt dann." if limit and used > limit * 1024 ** 3 else "Die Logs passen noch unter die Grenze."
        limit, rows = app.cfg.get(savekeeper.LIMIT), self.copies.copies()
        self.cmb_saves.configure(values=[tr("ohne Grenze") if not n else f"{n} GB" for n in SIZES])
        self.cmb_saves.current(SIZES.index(limit) if limit in SIZES else SIZES.index(20))
        self.lbl_saves.configure(text=f"{len(rows)} Spielstände aus {len({c.game for c in rows})} Partien belegen {show_size(sum(c.size for c in rows))}." if rows else "Noch nichts gesichert.")
        self.btn_fewer.configure(state="normal" if limit and self.copies.oldest(limit * 1024 ** 3) else "disabled")
        old = self.store.old(Path(app.cfg.get("log_dir") or "?"))
        self.old = old
        self.row_take.note.configure(text=f"{len(old)} Sicherungen der früheren Skripte liegen im Log-Ordner von Stellaris.")
        self.row_take.note.pack(anchor="w")
        for place, on in ((self.row_take, bool(old)), (self.row_old, bool(gamelogs.old_starters()))):
            if on != bool(getattr(place, "shown", True)):    # die Zeile und ihr Strich darunter
                place.shown = on
                for w, more in ((place.master, {}), (place.line, {"pady": (8, 8)})):
                    w.pack(fill="x", **more) if on else w.pack_forget()

    # ---------- Bedienen ----------
    def always(self):
        app, on = self.app, bool(self.var_always.get())
        if on and not messagebox.askyesno("Logs auch im Hintergrund sichern", "Mit Windows startet dann ein kleiner Helfer. Er hat kein Fenster und kein Symbol, sieht alle 15 Sekunden nach, ob Stellaris läuft, und kopiert nach dem Spielen die beiden Logs. Ins Internet geht er nie.\n\nAusschalten kannst du ihn hier jederzeit. Einschalten?", parent=self.win):
            self.var_always.set(False)
            return
        if not self.switch(on):
            self.var_always.set(not on)
            messagebox.showinfo("Logs auch im Hintergrund sichern", "Windows hat den Eintrag im Autostart nicht angenommen. Das Sichern bei offenem Werkzeug geht weiter.", parent=self.win)

    def switch(self, on: bool) -> bool:
        """Erst der Eintrag, dann die Einstellung: Der Helfer hört auf, sobald sie aus ist."""
        call = brand.helper("logkeeper.py")
        if not gamelogs.set_autostart(call if on else None):
            return False
        self.app.set_option(gamelogs.ALWAYS, on)
        if on:
            self.start(call)
        return True

    @staticmethod
    def start(call: list[str]):
        """Gleich loslegen, nicht erst nach dem nächsten Anmelden. Läuft er schon, beendet sich der zweite von selbst."""
        subprocess.Popen(call, close_fds=True, creationflags=getattr(subprocess, "DETACHED_PROCESS", 0))

    def replace(self):
        files = gamelogs.old_starters()
        if files and messagebox.askyesno("Alter Autostart", "In den Papierkorb kommen:\n\n{}\n\nDafür startet der neue Helfer mit Windows. Deine bisherigen Sicherungen bleiben. Ein altes Skript, das gerade läuft, endet erst mit dem nächsten Neustart. Ersetzen?".replace("{}", "\n".join(f.name for f in files)), parent=self.win):
            if self.switch(True):
                self.var_always.set(True)
                winhelp.recycle(files)
            self.look()

    def take(self):
        app, files, saves = self.app, self.old, self.app.save_root
        if not messagebox.askyesno("Alte Sicherungen", f"{len(files)} Sicherungen einlesen? Die Originale bleiben, wo sie sind.", parent=self.win):
            return
        self.btn_take.configure(state="disabled")

        def work():
            try:
                n = self.store.take_old(files, saves, lambda i: app.q.put(("info", f"Lese alte Sicherungen … {i}/{len(files)}")))
                said = f"{n} Logs eingelesen. Doppelte und leere sind nicht dabei."
            except OSError as exc:
                said = f"Das Einlesen ging nicht: {exc}"
            app.q.put(("callback", lambda: (app.var_info.set(said), self.winfo_exists() and (self.btn_take.configure(state="normal"), self.look()))))
        threading.Thread(target=work, daemon=True).start()

    def less(self):
        limit = self.app.cfg.get(gamelogs.LIMIT)
        rows = self.store.oldest(limit * 1024 ** 3) if limit else []
        if rows and messagebox.askyesno("Spiel-Logs aufräumen", f"{len(rows)} ältere Logs mit zusammen {show_size(sum(s.size for s in rows))} in den Papierkorb legen?", icon="warning", default="no", parent=self.win):
            winhelp.recycle([s.file for s in rows])
            self.look()

    def fewer(self):
        limit = self.app.cfg.get(savekeeper.LIMIT)
        rows = self.copies.oldest(limit * 1024 ** 3) if limit else []
        if rows and messagebox.askyesno("Spielstände aufräumen", f"{len(rows)} ältere Spielstände mit zusammen {show_size(sum(c.size for c in rows))} in den Papierkorb legen? Es sind nur die Kopien von A.R.G.U.S., die Spielstände von Stellaris bleiben.", icon="warning", default="no", parent=self.win):
            winhelp.recycle([c.file for c in rows])
            self.look()

    def open(self, folder: Path | None = None):
        folder = folder or self.store.folder
        folder.mkdir(parents=True, exist_ok=True)
        if sys.platform == "win32":
            os.startfile(str(folder))
