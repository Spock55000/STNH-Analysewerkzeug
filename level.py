"""
Stufen: Alles mit KI und alles für die Arbeit am Code gibt es nur in „Experte“. Anfänger und Fortgeschritten brauchen nichts außer Stellaris, der Mod und dem Werkzeug.

  Shelf   Bedienelemente, die es nur in „Experte“ gibt. Sie verschwinden und kommen an derselben Stelle wieder
  asked   Jemand will etwas, das es nur in „Experte“ gibt: anbieten umzuschalten. Kein Klick bleibt ohne Antwort
  check   Sicherung vor jeder Anfrage: Außerhalb von „Experte“ beginnt keine. Was dort begonnen hat, läuft zu Ende, auch nach dem Umschalten
  moved   einmal sagen, was umgezogen ist, für alle, die „Fortgeschritten“ schon vorher benutzt haben
"""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

import flow
from lang import tr

EXPERT = "experte"
MOVED = ("„Fortgeschritten“ ist jetzt einfacher und kommt ganz ohne KI aus. Nach „Experte“ umgezogen sind die Analyse mit lokaler KI, Claude und Gemini, das Übersetzen, die Reiter Lokalisierung, Events & Flags, Texte & Vorschau, MIDAS und die Benchmarks.\n\n"
         "Deine Fälle und Analysen sind alle noch da.\n\nZu „Experte“ wechseln?")


class Stopped(RuntimeError):
    """Außerhalb von „Experte“ gibt es keine Anfrage an eine KI."""


class Shelf:
    def __init__(self):
        self.on = True
        self.parts: list[tk.Widget] = []
        self.order: dict[str, list[tk.Widget]] = {}          # Reihe -> wie sie voll aussieht
        self.kept: dict[str, dict] = {}                      # ausgeblendet -> wie es gepackt war

    def add(self, *widgets: tk.Widget) -> None:
        self.parts += widgets
        for w in widgets:
            w.bind("<Destroy>", lambda e, w=w: e.widget is w and self._gone(w), add="+")

    def _gone(self, w: tk.Widget) -> None:
        """Auch aus der gemerkten Reihe, sonst bliebe das ganze geschlossene Fenster samt allem, was es gelesen hat, im Speicher."""
        if w in self.parts:
            self.parts.remove(w)
        self.kept.pop(str(w), None)
        self.order.pop(str(w.master), None)

    def show(self, on: bool) -> None:
        self.on = on
        for w in self.parts:
            self.look(w)

    def look(self, w: tk.Widget) -> None:
        """Nur dieses eine Element: Seine Bedingung hat sich vielleicht geändert."""
        row = w.master
        if isinstance(row, flow.Flow):
            row.off = {p for p in self.parts if p.master is row and not self.wanted(p)}
            row.layout_soon()
        elif self.wanted(w):
            self._back(w)
        else:
            self._away(w)

    def wanted(self, w: tk.Widget) -> bool:
        """Ein Element darf selbst sagen, ob es gerade gebraucht wird: mit einer Funktion „gate“."""
        return self.on and getattr(w, "gate", lambda: True)()

    def _away(self, w: tk.Widget) -> None:
        row, key = w.master, str(w)
        flow.free(row)
        if w.winfo_manager() == "grid":
            w.grid_remove()
            self.kept[key] = {"grid": True}
        elif w.winfo_manager() == "pack":
            self.order.setdefault(str(row), row.pack_slaves())
            self.kept[key] = w.pack_info()
            w.pack_forget()

    def _back(self, w: tk.Widget) -> None:
        """Vor das nächste Element, das in der vollen Reihe dahinter stand und gerade zu sehen ist."""
        info = self.kept.pop(str(w), None)
        if info is None:
            return
        if "grid" in info:
            w.grid()
            return
        row = w.master
        flow.free(row)
        full, there = self.order.get(str(row), []), row.pack_slaves()
        after = next((x for x in full[full.index(w) + 1:] if x in there), None) if w in full else None
        info.pop("in", None)
        w.pack(**info, **({"before": after} if after is not None else {}))


def asked(app, what: str = "") -> bool:
    """True, wenn „Experte“ jetzt gilt."""
    if app.expert:
        return True
    if messagebox.askyesno("Stufe „Experte“", f"„{tr(what)}“ gibt es nur in der Stufe „Experte“.\n\nJetzt umschalten? Der offene Fall bleibt, wie er ist." if what else "Das gibt es nur in der Stufe „Experte“.\n\nJetzt umschalten? Der offene Fall bleibt, wie er ist.", parent=app):
        app.set_mode(EXPERT)
    return app.expert


def check(app) -> None:
    if not app.expert and not app._busy:
        raise Stopped("In dieser Stufe wird keine KI gefragt.")


def moved(app) -> None:
    app.set_option("levels_told", True)
    if app.mode == "fortgeschritten" and messagebox.askyesno("Neu in dieser Version", MOVED, default="no", parent=app):
        app.set_mode(EXPERT)
