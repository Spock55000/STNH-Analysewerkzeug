"""
Wie schnell und wie sparsam ist das Werkzeug? Steht im Debug-Verlauf und im Problembericht.

  Pace.turn    eine Seite geht auf. Gemessen wird vom Klick, bis alles gezeichnet ist. Ab SLOW steht es im Verlauf
  Pace.pages   Seite -> (wie oft, längste Zeit in ms, Summe)
  Pace.opened  dasselbe für ein Fenster: vom Klick, der es öffnet, sonst von seinem Entstehen an (activity.born)
  Pace.drag    Ziehen an einem Fenster oder einer Trennlinie: der langsamste Schritt. Was ruckelt, steht danach im Verlauf
  Pace.tell    alle EVERY Minuten eine Zeile mit Arbeitsspeicher und Prozessorzeit, beim Beenden eine Zusammenfassung
  Pace.moved   Fenster auf einen anderen Bildschirm oder in eine andere Größe gebracht
  Pace.still   seit wann niemand etwas bedient hat. Danach richtet sich, wie oft nachgesehen wird und wann der Index der Mod aus dem Speicher geht

Das Messen kostet zwei Rückrufe je Wechsel und alle paar Minuten eine Frage an Windows.
"""
from __future__ import annotations

import sys
import time
import tkinter as tk

import activity
import lang
import winhelp
from lang import num

SLOW = 150                                       # ms, ab hier merkt man einen Wechsel
EVERY = 5                                        # Minuten zwischen zwei Zeilen zur Leistung
REST, PLAYING = 15 * 60, 2 * 60                  # Sekunden ohne Bedienung, bis der Index der Mod aus dem Speicher geht, und wenn Stellaris läuft


def memory() -> float:
    """Was das Werkzeug gerade belegt, in MB. 0 = nicht festzustellen."""
    if sys.platform != "win32":
        return 0.0
    import ctypes
    from ctypes import wintypes as w

    class Counters(ctypes.Structure):
        _fields_ = [("cb", w.DWORD), ("faults", w.DWORD), *((n, ctypes.c_size_t) for n in ("peak", "set", "a", "b", "c", "d", "page", "page_peak", "private"))]
    k = ctypes.WinDLL("kernel32")
    k.GetCurrentProcess.restype = w.HANDLE
    k.K32GetProcessMemoryInfo.argtypes = [w.HANDLE, ctypes.c_void_p, w.DWORD]
    c = Counters(cb=ctypes.sizeof(Counters))
    return c.private / 2 ** 20 if k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb) else 0.0


class Pace:
    def __init__(self, app):
        self.app, self.pages, self._from, self._run = app, {}, 0.0, 0
        self.touched, self.most = time.monotonic(), 0.0
        self._began = self._told = time.monotonic()
        self._used = time.process_time()
        self._where, self._job = "", None
        self._steps: dict[str, list] = {}                    # was gerade gezogen wird -> [Schritte, längster in ms, Auftrag zum Aufschreiben], siehe drag
        self._drawing = False
        for seq in ("<KeyPress>", "<ButtonPress>", "<MouseWheel>"):
            app.bind_all(seq, self.touch, add="+")
        app.bind_class("Toplevel", "<Map>", self.opened, add="+")
        app.bind_class("Toplevel", "<Configure>", self._sized, add="+")
        app.bind_class("TPanedwindow", "<B1-Motion>", lambda e: self.drag(f"Trennlinie in {self.name(e.widget.winfo_toplevel())}"), add="+")
        app.bind("<Configure>", self._shifted, add="+")
        app.after(EVERY * 60_000, self._regular)

    # ---------- Ruhe ----------
    def touch(self, _=None) -> None:
        self.touched = time.monotonic()

    def still(self) -> float:
        """Sekunden ohne Bedienung."""
        return time.monotonic() - self.touched

    # ---------- Leistung ----------
    def _regular(self) -> None:
        self.tell()
        self.app.after(EVERY * 60_000, self._regular)

    def tell(self) -> None:
        now, used, mb = time.monotonic(), time.process_time(), memory()
        self.most = max(self.most, mb)
        past, spent = max(1, now - self._told), used - self._used
        self._told, self._used = now, used
        self.app.activity.note("Leistung", f"Speicher {mb:.0f} MB (höchstens {self.most:.0f}), Prozessorzeit {num(spent)} s in {past / 60:.0f} Minuten ({num(100 * spent / past)} %)")

    def summary(self) -> str:
        """Für das Ende des Protokolls und für den Problembericht."""
        self.most = max(self.most, memory())
        worst = sorted(((most, n, total / n, page) for page, (n, most, total) in self.pages.items()), reverse=True)[:5]
        return "\n".join([f"Laufzeit {(time.monotonic() - self._began) / 60:.0f} Minuten, Prozessorzeit {num(time.process_time())} s, Speicher höchstens {self.most:.0f} MB",
                          *(f"{page}: höchstens {most} ms, im Mittel {mean:.0f} ms, {n}-mal geöffnet" for most, n, mean, page in worst)])

    def end(self) -> None:
        for line in self.summary().split("\n"):
            self.app.activity.note("Leistung", line)

    # ---------- Bildschirm ----------
    def place(self) -> str:
        """Auf welchem Bildschirm steht das Fenster, und wie groß?"""
        a = self.app
        x, y, w, h = a.winfo_rootx(), a.winfo_rooty(), a.winfo_width(), a.winfo_height()
        seen = lambda m: max(0, min(x + w, m[2]) - max(x, m[0])) * max(0, min(y + h, m[3]) - max(y, m[1]))
        all_ = winhelp.monitors()
        n = max(range(len(all_)), key=lambda i: seen(all_[i])) if all_ else -1
        return f"Fenster {w} × {h}" + (f" auf Monitor {n + 1} ({all_[n][2] - all_[n][0]} × {all_[n][3] - all_[n][1]})" if n >= 0 else "") + f", Vergrößerung {a.scale:.2f}"

    def _shifted(self, e) -> None:
        if e.widget is self.app:
            self._sized(e)
            if self._job:
                self.app.after_cancel(self._job)
            self._job = self.app.after(1500, self.moved)     # erst, wenn es steht

    def moved(self) -> None:
        self._job = None
        now = self.place()
        if now != self._where:
            if self._where:                                  # beim Start steht es schon im Protokoll
                self.app.activity.note("Leistung", now)
            self._where = now


    # ---------- Wechsel ----------
    def pressed(self) -> None:
        """Der Klick, der gleich eine Seite öffnet."""
        self._from = time.perf_counter()

    def turn(self, page: str) -> None:
        now = time.perf_counter()
        start = self._from if now - self._from < 1 else now
        self._from, self._run = 0.0, self._run + 1
        run = self._run
        self._drawn(lambda: run == self._run and self._done(page, start))      # sonst ging inzwischen schon die nächste auf

    def _drawn(self, then) -> None:
        """Erst kommt alles an die Reihe, was noch zu ordnen und zu malen ist. Ein zweites Mal, weil Ordnen neues Malen auslöst."""
        self.app.after_idle(lambda: self.app.after(1, lambda: self.app.after_idle(then)))

    def _done(self, page: str, start: float) -> None:
        took = round((time.perf_counter() - start) * 1000)
        n, most, total = self.pages.get(page, (0, 0, 0))
        self.pages[page] = n + 1, max(most, took), total + took
        if took >= SLOW:
            self.app.activity.note("Wechsel", f"{page}: {took} ms")

    # ---------- Fenster ----------
    def name(self, win: tk.Misc) -> str:
        """Der Titel ohne das, was ein Fenster vom Fall oder von einer Datei dazuschreibt. Die Zusammenfassung geht auch in Problemberichte."""
        title = "" if win is self.app else lang._titles.get(win, "")
        return f"Fenster „{title.split(': ')[0].rsplit(' – ', 1)[-1]}“" if title else "Hauptfenster" if win is self.app else "Fenster"

    def opened(self, e) -> None:
        """Nur beim ersten Erscheinen. Hinweise beim Zeigen und Aufklapplisten zählen nicht."""
        if (start := activity.born.pop(e.widget, None)) and not e.widget.wm_overrideredirect():
            page = self.name(e.widget)
            self._drawn(lambda: self._done(page, start))

    def _sized(self, e) -> None:
        """Nur eine andere Größe. Verschieben kostet nichts."""
        size = e.width, e.height
        before, e.widget.pace_size = getattr(e.widget, "pace_size", size), size
        if before != size and (e.widget is self.app or not e.widget.wm_overrideredirect()):
            self.drag(f"Größe von {self.name(e.widget)}")

    def drag(self, what: str) -> None:
        """Ein Schritt beim Ziehen. Gemessen wird bis zum fertigen Bild, und immer nur einer auf einmal."""
        if self._drawing:
            return
        self._drawing, start = True, time.perf_counter()
        self._drawn(lambda: self._dragged(what, start))

    def _dragged(self, what: str, start: float) -> None:
        self._drawing = False
        n, most, job = self._steps.get(what, (0, 0, None))
        if job:
            self.app.after_cancel(job)
        self._steps[what] = [n + 1, max(most, round((time.perf_counter() - start) * 1000)), self.app.after(1000, lambda: self._let_loose(what))]

    def _let_loose(self, what: str) -> None:
        n, most, _ = self._steps.pop(what)
        if n >= 3 and most >= SLOW:                          # ein einzelner Schritt ist kein Ziehen, sondern etwa das Vergrößern auf den ganzen Bildschirm
            self.app.activity.note("Wechsel", f"{what} gezogen: bis {most} ms je Schritt, {n} Schritte")
