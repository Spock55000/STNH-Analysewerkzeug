"""
Farbige Schilder und Marken in einer Tabelle, die beim Rollen mitlaufen.

Eine Tabelle von Tk kann nur ganze Zeilen färben. Lägen die Schilder einzeln darüber, kämen sie beim Rollen einen Augenblick zu spät. Darum malt hier eine Zeichenfläche alle sichtbaren
Zeilen selbst: Hintergrund, Text, Schild und Marke in einem Zug. Sie verdeckt den Körper der Tabelle ganz. Darunter arbeitet die echte Tabelle weiter: Sortieren, Filtern, Spalten,
Auswahl, Tastatur und Menüs gehören ihr, und jede Bewegung der Maus geht an sie weiter. Geht hier etwas schief, verschwindet die Fläche, und die Tabelle ist zu sehen wie immer.

  fit   Text, der in eine Spalte passt
  Skin  die Fläche. Nur für Listen ohne Gruppen
"""
from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

import ownbind

BARE = "Skin.Treeview"                           # Stil der Tabelle unter der Fläche: Zellen ohne Text. Den sähe niemand, er kostete beim Rollen aber die meiste Zeit
MOUSE = ("<ButtonPress-1>", "<B1-Motion>", "<ButtonRelease-1>", "<ButtonPress-3>", "<Motion>", "<Leave>", "<MouseWheel>")


def fit(text: str, room: int, measure) -> str:
    """So viel vom Text, wie hineinpasst, mit … am Ende. measure(Text) -> Pixel"""
    if room <= 0:
        return ""
    if measure(text) <= room:
        return text
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if measure(text[:mid].rstrip() + "…") <= room:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo].rstrip() + "…" if lo else ""


class Skin:
    def __init__(self, app, tree: ttk.Treeview, dot: tuple, pill: tuple):
        """dot: (Spalte, Durchmesser, Funktion Zeile -> Farbe oder leer). pill: (Spalte, Funktion Zeile -> (Fläche, Schrift, Text) oder None), bei „Klassisch“ ohne."""
        self.app, self.tree, self.dot, self.pill = app, tree, dot, pill
        self.canvas = c = tk.Canvas(tree, highlightthickness=0, borderwidth=0, takefocus=0)
        self.off = ""                                        # warum die Fläche nicht mehr da ist
        self._job = None
        self._geo: tuple | None = None                       # Spalten: [(Name, links, Breite, Ausrichtung)]
        self._look: dict | None = None
        self._cut: dict[tuple[str, int], str] = {}
        self.rows: dict[int, str] = {}                       # gemalte Zeilen: Nummer -> Kennung
        self._first_y = self._shift = 0
        tree.dots = [*getattr(tree, "dots", ()), self]       # die Tabelle sagt Bescheid, wenn sich Spalten, Streifen oder Inhalt ändern
        for name in ("yscrollcommand", "xscrollcommand"):
            old = tree.cget(name)

            def moved(*a, old=old):
                if old:
                    tree.tk.call(*tree.tk.splitlist(old), *a)
                self.roll()
            tree.configure(**{name: moved})
        for name in ("insert", "delete", "item", "set"):
            self._listen(name)
        tag = f"Skin{id(self)}"
        tree.bindtags((*tree.bindtags(), tag))
        for seq in ("<Configure>", "<Map>", "<<TreeviewSelect>>", "<ButtonRelease-1>"):
            ownbind.bind(tree, tag, seq, lambda e: self.later())
        for seq in MOUSE:
            c.bind(seq, lambda e, seq=seq: self._pass(e, seq))
        c.bind("<ButtonPress-1>", self._press)
        self._last = None                                    # letzter Klick: Zeit, Ort

    def _listen(self, name: str):
        real, reads = getattr(self.tree, name), {"item": 2, "set": 2}.get(name)

        def changed(*a, **kw):
            if reads is None or kw or len(a) > reads:
                self.later()
            return real(*a, **kw)
        setattr(self.tree, name, changed)

    def _pass(self, e, seq: str):
        """Alles mit der Maus geht an die Tabelle darunter, auch Strg, Umschalt und der Doppelklick."""
        more = {"delta": e.delta} if seq == "<MouseWheel>" else {}
        self.tree.event_generate(seq, x=self.canvas.winfo_x() + e.x, y=self.canvas.winfo_y() + e.y, rootx=e.x_root, rooty=e.y_root, state=e.state, time=e.time, **more)
        return "break"

    def _press(self, e):
        """Tk zählt nur Klicks, die in demselben Fenster unmittelbar aufeinander folgen. Hier liegt immer der weitergereichte dazwischen, darum zählt die Fläche selbst, und die Tabelle bekommt beim zweiten beide am Stück."""
        last, self._last = self._last, (e.time, e.x, e.y)
        if not e.state & 0x5 and last and 0 <= e.time - last[0] <= 500 and abs(e.x - last[1]) < 6 and abs(e.y - last[2]) < 6:
            self._last = None                                # der dritte beginnt von vorn
            self._pass(e, "<ButtonPress-1>")
            self._pass(e, "<ButtonRelease-1>")
        return self._pass(e, "<ButtonPress-1>")

    # ---------- Wann? ----------
    def later(self):
        """Inhalt, Spalten, Auswahl oder Farben sind anders: alles neu, sobald sonst nichts zu tun ist."""
        self._geo = self._look = None
        if self._job is None and not self.off:
            self._job = self.tree.after_idle(self.draw)

    def roll(self):
        """Gerollt: sofort, im selben Zug wie die Tabelle."""
        if self._geo is None or self._job is not None:
            self.later()
        else:
            self._safe(self._roll)

    def draw(self):
        self._job = None
        self._safe(self._draw)

    def _safe(self, what):
        if self.off:
            return
        try:
            what()
        except Exception as exc:  # noqa: BLE001 – lieber die gewöhnliche Tabelle als eine leere Fläche
            try:
                self.canvas.place_forget()
                if not self.tree.winfo_exists():
                    return
                self._bare(False)
            except tk.TclError:                              # Fenster ist schon zu
                return
            self.off = str(exc) or type(exc).__name__
            self.app.activity.note("FEHLER", f"Tabelle ohne Schilder: {self.off}")

    def _bare(self, on: bool):
        style = ttk.Style(self.tree)
        if on and "text" in str(style.layout(f"{BARE}.Cell")):      # gilt je Design neu
            style.layout(f"{BARE}.Cell", [(n, {k: v for k, v in o.items() if k != "children"}) for n, o in style.layout("Treeview.Cell")])
        if str(self.tree.cget("style")) != (name := BARE if on else ""):
            self.tree.configure(style=name)

    # ---------- Maße und Farben ----------
    def _columns(self, row: str) -> list[tuple[str, int, int, str]]:
        """Von links nach rechts, wie sie zu sehen sind. row: eine sichtbare Zeile, sie verrät, wo die erste Spalte gerade beginnt."""
        tree, out, x, start = self.tree, [], 0, None
        for col in tree.table.shown_cols():
            wide = int(tree.column(col, "width"))
            if start is None and (box := tree.bbox(row, col)):
                start = box[0] - x
            out.append((col, x, wide, str(tree.column(col, "anchor"))))
            x += wide
        self._start = start or 0
        return out

    def _begin(self, row: str) -> int:
        """Dort beginnt die erste Spalte gerade."""
        return next((box[0] - x for col, x, _, _ in self._geo if (box := self.tree.bbox(row, col))), 0)

    def _looks(self) -> dict:
        tree, p, style = self.tree, self.app.pal, ttk.Style(self.tree)
        name = str(tree.cget("style")) or "Treeview"
        face = style.lookup(name, "font") or "TkDefaultFont"
        tags = {}
        for t in tree.tk.splitlist(tree.tk.call(tree._w, "tag", "names")):
            tags[t] = str(tree.tag_configure(t, "background")), str(tree.tag_configure(t, "foreground"))
        bold = tkfont.Font(tree, ("Segoe UI", 9, "bold"))
        return {"cols": [str(x) for x in tree["columns"]], "face": face, "font": tkfont.Font(tree, font=face), "bold": bold, "tags": tags, "bg": p["field"], "fg": p["fg"], "sel": p["sel"], "selfg": p["selfg"], "even": tags.get("even", ("", ""))[0]}

    def _place(self) -> tuple | None:
        """(Zeilen, erste sichtbare, Höhe einer Zeile, y der ersten) und die Fläche an ihrem Platz. None: Es gibt nichts zu malen."""
        tree = self.tree
        kids = tree.get_children()
        if not kids or tree.winfo_height() <= 1:
            self.canvas.place_forget()
            return None
        n = min(len(kids) - 1, max(0, round(tree.yview()[0] * len(kids))))
        box = tree.bbox(kids[n]) or n + 1 < len(kids) and tree.bbox(kids[n := n + 1]) or n > 0 and tree.bbox(kids[n := n - 1])
        if not box:
            self.canvas.place_forget()
            return None
        while n > 0 and (up := tree.bbox(kids[n - 1])):
            n, box = n - 1, up
        return kids, n, box[3], box[1]

    # ---------- Malen ----------
    def _draw(self):
        got = self._place()
        if not got:
            self.rows = {}
            return
        kids, first, high, y = got
        tree, c = self.tree, self.canvas
        self._bare(True)
        self._geo, self._look = self._columns(kids[first]), self._looks()
        if len(self._cut) > 20000:
            self._cut.clear()
        self._kids, self._high, self._base, self._chosen = kids, high, first, set(tree.selection())
        left = 1
        c.configure(bg=self._look["bg"])
        c.place(x=left, y=y, width=max(1, tree.winfo_width() - 2 * left), height=max(1, tree.winfo_height() - y - left))
        c.tk.call("raise", c._w)
        if mark := getattr(tree.table, "_mark", None):       # Linie beim Verschieben einer Spalte
            mark.lift()
        c.delete("all")
        self.rows, self._left = {}, left
        self._fill(first)

    def _fill(self, first: int):
        """Es fehlt nur noch, was neu hereingerollt ist."""
        last = min(len(self._kids), first + -(-(self.tree.winfo_height()) // self._high) + 1)
        for n in [n for n in self.rows if not first <= n < last]:
            self.canvas.delete(f"r{n}")
            del self.rows[n]
        for n in range(first, last):
            if n not in self.rows:
                self._row(n)

    def _roll(self):
        got = self._place()
        if not got:
            return
        kids, first, high, _ = got
        if kids != self._kids or high != self._high:
            self.later()
            return
        across, down = self._begin(kids[first]) - self._start, (self._base - first) * high
        if not across and not down:                          # beide Balken melden sich, meist hat sich nur einer bewegt
            return
        # Alles Gemalte rückt mit, dann kommt das Neue dazu
        self.canvas.move("all", across, down)
        self._start, self._base = self._start + across, first
        self._fill(first)

    def _row(self, n: int):
        c, tree, look, row, high = self.canvas, self.tree, self._look, self._kids[n], self._high
        y, tag, x0 = (n - self._base) * high, f"r{n}", self._start - self._left
        self.rows[n] = row
        item = tree.tk.call(tree._w, "item", row, "-values"), tree.tk.splitlist(tree.tk.call(tree._w, "item", row, "-tags"))
        values = dict(zip(look["cols"], tree.tk.splitlist(item[0])))
        own = [look["tags"][str(t)] for t in item[1] if str(t) in look["tags"] and str(t) != "even"]
        back, fore = next((b for b, _ in own if b), ""), next((f for _, f in own if f), "") or look["fg"]
        if row in self._chosen:
            back, fore = look["sel"], look["selfg"]
        elif not back and n % 2 and tree.table.striped:
            back = look["even"]
        if back:
            c.create_rectangle(0, y, 32000, y + high, fill=back, outline="", tags=tag)
        s = self.app.scale
        pad, mid, measure = round(4 * s), y + high // 2, look["font"].measure
        for col, x, wide, anchor in self._geo:
            text, x = str(values.get(col, "")), x + x0
            if col == self.pill[0] and self.app.look.modern and (sign := self.pill[1](row)):
                self._pill(tag, sign, x, y, wide, anchor)
                continue
            if col == self.dot[0] and (colour := self.dot[2](row)) and wide >= self.dot[1] * 2:
                d = self.dot[1]
                c.create_rectangle(x + 4, mid - d // 2, x + 4 + d, mid - d // 2 + d, fill=colour, outline="", tags=tag)
            if not text:
                continue
            room = wide - 2 * pad
            if (key := (text, room)) not in self._cut:
                self._cut[key] = fit(text.partition("\n")[0], room, measure)
            if text := self._cut[key]:
                at, side = (x + wide // 2, "center") if anchor == "center" else (x + wide - pad, "e") if anchor == "e" else (x + pad, "w")
                c.tk.call(c._w, "create", "text", at, mid, "-text", text, "-anchor", side, "-fill", fore, "-font", look["face"], "-tags", tag)      # unmittelbar, das ist die Schleife, die beim Rollen zählt

    def _pill(self, tag: str, sign: tuple, x: int, y: int, wide: int, anchor: str):
        c, face, s = self.canvas, self._look["bold"], self.app.scale
        colour, ink, text = sign
        high = min(self._high - 2, face.metrics("linespace") + round(4 * s))
        room = wide - round(4 * s)
        text = fit(text, room - round(8 * s), face.measure)
        width = min(room, face.measure(text) + round(18 * s))
        if width < 4 or not text:
            return
        left = x + ((wide - width) // 2 if anchor == "center" else round(2 * s))
        c.create_image(left, y + self._high // 2, image=self.app.look.pill(colour, width, high), anchor="w", tags=tag)
        c.create_text(left + width // 2, y + self._high // 2, text=text, fill=ink, font=face, tags=(tag, "pill"))
