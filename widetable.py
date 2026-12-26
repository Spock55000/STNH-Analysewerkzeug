"""
Waagerechter Rollbalken für Tabellen. Er erscheint nur, wenn etwas nicht hineinpasst.

Spalten, die sich der Fensterbreite anpassen, schrumpfen von selbst: Es gäbe nie etwas zu rollen. Darum verteilt diese Klasse den Platz selbst:
  letzte Spalte      so breit, wie ihr längster Text braucht
  Spalten davor      höchstens ihre vorgesehene Breite, sonst schöbe ein langer Titel alles andere aus dem Bild
  freier Platz       zuerst für Spalten, deren Text noch nicht ganz zu sehen ist
Eine von Hand gezogene Spalte behält ihre Breite.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

ROWS = 4000                                      # so viele Zeilen werden höchstens gemessen, sonst stockt es bei sehr langen Listen
TILT = 60                                        # Pixel je Raste zur Seite, bei Vergrößerung 1
WIDEST = 6000                                    # Pixel; Tk rechnet mit breiteren Fenstern nicht mehr richtig


def share(room: int, wanted: list[tuple[int, int, int]]) -> list[int]:
    """Breiten für room Pixel. wanted je Spalte: (vorgesehen, gebraucht, Gewicht für den Rest). Gewicht 0 = bleibt schmal, wenn alles hineinpasst."""
    last = len(wanted) - 1
    out = [max(1, max(plan, need) if n == last and not weight else need if n == last else min(plan, need) if weight else plan) for n, (plan, need, weight) in enumerate(wanted)]
    free = room - sum(out)
    for n in sorted(range(len(out)), key=lambda n: wanted[n][1] - out[n]):       # wem wenig fehlt, der bekommt es zuerst
        if free > 0 and (missing := wanted[n][1] - out[n]) > 0:
            more = min(free, missing)
            out[n] += more
            free -= more
    if free > 0 and (total := sum(w for _, _, w in wanted)):
        for n, (_, _, w) in enumerate(wanted):
            out[n] += free * w // total
    return out


def pixels(delta: int, scale: float = 1.0) -> int:
    """Weg für eine Meldung des Mausrads. Eine Raste sind 120, ein Touchpad meldet auch weniger: Das wird nie zu 0."""
    way = max(1, round(abs(delta) / 120 * TILT * scale)) if delta else 0
    return -way if delta > 0 else way


def tilt(app, scale: float = 1.0):
    """Mausrad gekippt oder mit Umschalt gedreht. Tk rollt Tabellen dann nur einen Pixel je Raste. Gilt für alle Tabellen in allen Fenstern."""
    def roll(e):
        w = app.nametowidget(e.widget) if isinstance(e.widget, str) else e.widget
        if tuple(w.xview()) == (0.0, 1.0):
            return None                                      # passt alles hinein
        w.xview_scroll(pixels(e.delta, scale), "units")      # „unit“ ist hier ein Pixel
        return "break"                                       # sonst rollte die Spalte darunter zugleich nach oben oder unten
    app.bind_class("Treeview", "<Shift-MouseWheel>", roll)


class Wide:
    def __init__(self, tree: ttk.Treeview, scale: float = 1.0):
        self.tree, self.pad, self.step = tree, int(18 * scale), 20
        self.cols = (["#0"] if "tree" in str(tree.cget("show")) else []) + list(tree["columns"])
        self.plan = {c: int(tree.column(c, "width")) for c in self.cols}
        self.weight = {c: self.plan[c] if tree.tk.getboolean(tree.column(c, "stretch")) else 0 for c in self.cols}
        self.own: dict[str, int] = {}                        # von Hand gezogen
        self._job, self._pressed, self._room = None, None, 0
        for c in self.cols:
            tree.column(c, stretch=False, minwidth=int(40 * scale))      # sonst rechnet Tk dagegen
        self.bar = ttk.Scrollbar(tree.master, orient="horizontal", command=tree.xview)
        tree.configure(xscrollcommand=self.bar.set)
        for name in ("insert", "item", "set", "delete"):
            self._listen(name)
        tag = f"Wide{id(self)}"                              # eigene Marke: So kommen sich die Klicks der Seite und diese nicht in die Quere
        tree.bindtags((tag, *tree.bindtags()))
        for seq, fn in (("<Configure>", lambda e: e.width != self._room and self.later()), ("<<TreeviewOpen>>", lambda e: self.later()),
                        ("<ButtonPress-1>", self._press), ("<ButtonRelease-1>", self._release)):
            tree.bind_class(tag, seq, fn)
        tree.wide = self

    def _listen(self, name: str):
        """Nach jeder Änderung am Inhalt neu messen, aber erst, wenn die Liste fertig gefüllt ist."""
        real = getattr(self.tree, name)
        reads = {"item": 2, "set": 2}.get(name)              # so viele Angaben hat ein bloßes Nachsehen höchstens

        def changed(*a, **kw):
            if reads is None or kw or len(a) > reads:
                self.later()
            return real(*a, **kw)
        setattr(self.tree, name, changed)

    def later(self):
        if self._job is None:
            self._job = self.tree.after(80, self.layout)

    # ---------- Messen ----------
    def _rows(self) -> list[tuple[str, int]]:
        """Sichtbare Zeilen mit ihrer Tiefe."""
        out, todo = [], [(i, 0) for i in self.tree.get_children()]
        if self.cols[0] != "#0":
            return todo[::max(1, -(-len(todo) // ROWS))]
        while todo and len(out) < ROWS:
            row, deep = todo.pop(0)
            out.append((row, deep))
            if self.tree.tk.getboolean(self.tree.item(row, "open") or 0):
                todo[:0] = [(i, deep + 1) for i in self.tree.get_children(row)]
        return out

    def needs(self) -> dict[str, int]:
        """Spalte -> Pixel, die ihr längster Text braucht."""
        tree, style = self.tree, ttk.Style(self.tree)
        face = tkfont.Font(tree, font=style.lookup(str(tree.cget("style")) or "Treeview", "font") or "TkDefaultFont")
        head = tkfont.Font(tree, font=style.lookup("Treeview.Heading", "font") or "TkHeadingFont")
        texts: dict[str, set[str]] = {c: set() for c in self.cols}
        data = [c for c in self.cols if c != "#0"]
        out = {c: head.measure(tree.heading(c, "text")) + self.pad for c in self.cols}
        for row, deep in self._rows():
            for c, v in zip(data, tree.item(row, "values") or ()):
                texts[c].add(str(v))
            if self.cols[0] == "#0":
                out["#0"] = max(out["#0"], face.measure(tree.item(row, "text")) + (deep + 1) * self.step + self.pad)
        for c in data:                                       # die längsten nach Zeichen, unter ihnen der breiteste
            out[c] = max([out[c]] + [face.measure(t) + self.pad for t in sorted(texts[c], key=len)[-6:]])
        return {c: min(w, WIDEST) for c, w in out.items()}

    # ---------- Verteilen ----------
    def layout(self):
        self._job = None
        tree = self.tree
        try:
            room = tree.winfo_width()
        except tk.TclError:                                  # Fenster ist schon zu
            return
        if room <= 1:                                        # noch nicht zu sehen, <Configure> kommt noch
            return
        self._room, room = room, room - 4                    # Rand der Tabelle
        need = self.needs()
        widths = share(room, [(w, w, 0) if (w := self.own.get(c)) else (self.plan[c], need[c], self.weight[c]) for c in self.cols])
        for c, w in zip(self.cols, widths):
            if int(tree.column(c, "width")) != w:
                tree.column(c, width=w)
        if (sum(widths) > room) != bool(self.bar.winfo_manager()):
            if self.bar.winfo_manager():
                self.bar.pack_forget()
                tree.xview_moveto(0)
            else:
                self.bar.pack(side="bottom", fill="x", before=tree.master.pack_slaves()[0])

    # ---------- Von Hand ziehen ----------
    def _press(self, e):
        self._pressed = {c: int(self.tree.column(c, "width")) for c in self.cols} if self.tree.identify_region(e.x, e.y) == "separator" else None

    def _release(self, _e):
        before, self._pressed = self._pressed, None
        moved = next((c for c in self.cols if before and int(self.tree.column(c, "width")) != before[c]), "")
        if moved:
            self.own[moved] = int(self.tree.column(moved, "width"))
            self.later()
