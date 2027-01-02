"""Leiste, die umbricht: Was nicht mehr in die Reihe passt, kommt in die nächste. In einer Reihe sind alle Knöpfe gleich hoch."""
from __future__ import annotations

import time
import tkinter as tk
import weakref
from tkinter import ttk


class Calm:
    """Rechnet, sobald nichts anderes zu tun ist, aber nie ohne Ende: update_idletasks wartet, bis nichts mehr zu tun ist. Ändern sich zwei Teile
    gegenseitig immer wieder, käme es nie zurück, und das Fenster stünde still. Darum folgen höchstens MOST Durchgänge direkt aufeinander, dann kommt
    das Fenster an die Reihe. Sind es auch so mehr als MANY je Sekunde, geht es nur noch alle REST Millisekunden weiter, sonst arbeitet der Rechner dauernd."""
    MOST, MANY, REST = 40, 300, 250
    _job, _row, _since, _count = None, 0, 0.0, 0

    def later(self) -> None:
        if self._job is not None:
            return
        now, run = time.monotonic(), self.watched()
        if now - self._since > 1:
            self._since, self._count = now, 0
        if self._row == 0:
            run.after(1, self._turn)                         # kommt erst dran, wenn das Fenster wieder etwas tun darf
        self._row += 1
        self._count += 1
        self._job = run.after(self.REST, self.layout) if self._count > self.MANY else run.after(1, self.layout) if self._row > self.MOST else run.after_idle(self.layout)

    def _turn(self) -> None:
        self._row = 0

    def watched(self) -> tk.Misc:
        return self


class Back(tk.Frame):
    """Ein Rahmen, der nur etwas enthält. ttk.Frame malt seine ganze Fläche, auch wenn Inhalt darüber liegt. Bei fünf bildschirmgroßen ineinander merkt man das an jedem Wechsel einer Seite, dieser malt nur, was zu sehen ist.
    padding wie bei ttk, es verteilt sich aber auf beide Seiten gleich. Die Farbe kommt von paint()."""
    _all: "weakref.WeakSet[Back]" = weakref.WeakSet()
    _ground = ""

    def __init__(self, parent, padding=0, **kw):
        p = [int(float(x)) for x in (padding if isinstance(padding, (tuple, list)) else str(padding).split())] or [0]
        left, top, right, low = (p * 4)[:4] if len(p) != 2 else (*p, *p)
        super().__init__(parent, borderwidth=0, highlightthickness=0, padx=(left + right) // 2, pady=(top + low) // 2, **({"bg": Back._ground} if Back._ground else {}), **kw)
        Back._all.add(self)

    @classmethod
    def paint(cls, colour: str) -> None:
        cls._ground = colour
        for w in list(cls._all):
            try:
                w.configure(bg=colour)
            except tk.TclError:                              # sein Fenster ist schon zu
                cls._all.discard(w)


class Hold(Back):
    """Ein Platz, dessen Inhalt beim Ziehen am Fenster stehen bleibt: Erst zieht nur der Rahmen mit, der Inhalt ordnet sich, sobald kurz Ruhe ist, dazwischen in
    Abständen, die der Rechner auch schafft. Ein einzelner Größenwechsel wirkt sofort. Der Inhalt entsteht mit hold(...) und bekommt keinen eigenen Platz mit pack."""
    REST, LONG, CLOSE, STEPS = .06, .25, 1.0, 2              # so lange Ruhe; so lange wartet es beim Ziehen wenigstens; so dicht folgen Schritte beim Ziehen aufeinander, auch auf einem langsamen Rechner; und ab so vielen ist es eins

    def __init__(self, parent):
        super().__init__(parent)
        self.inner: tk.Misc | None = None
        self.laid = 0                                        # so oft wurde der Inhalt geordnet, für die Tests
        self._size, self._job, self._quick, self._stirred, self._start, self._cost, self._open = (0, 0), None, 0, 0.0, 0.0, 0.0, False
        self.bind("<Configure>", self._moved)

    def hold(self, w: tk.Misc) -> tk.Misc:
        self.inner = w
        w.place(x=0, y=0, relwidth=1, relheight=1)
        return w

    def _moved(self, e):
        if e.widget is not self or (e.width, e.height) == self._size:
            return
        now = time.monotonic()
        if self._open:                                       # so lange hat das letzte Ordnen höchstens gedauert
            self._open, self._cost = False, min(self.CLOSE, now - self._start)
        self._quick = self._quick + 1 if now - self._stirred < self.CLOSE else 0
        self._stirred, self._size = now, (e.width, e.height)
        if self._job is not None:
            self.after_cancel(self._job)
            self._job = None
        if self._quick < self.STEPS or now - self._start > max(self.LONG, 3 * self._cost):
            self._lay()
        else:
            self._job = self.after(int(max(self.REST, min(.5, self._cost)) * 1000), self._lay)      # wo ein Schritt lange dauert, ist eine kurze Pause noch keine Ruhe

    def _lay(self):
        self._job, self._start, self._open = None, time.monotonic(), True
        self.laid += 1
        self.inner.place_configure(relwidth=0, relheight=0, width=self._size[0], height=self._size[1])


class Flow(Calm, ttk.Frame):
    GAP, NEAR, LINE = 12, 4, 4                               # zwischen Gruppen, in einer Gruppe, zwischen Reihen

    def __init__(self, parent, scale: float = 1.0):
        super().__init__(parent, height=1)
        self.gap, self.near, self.line = round(self.GAP * scale), round(self.NEAR * scale), round(self.LINE * scale)
        self.groups: list[tuple[tk.Widget, ...]] = []
        self.off: set = set()                                # ausgeblendet, siehe level.Shelf
        self.on, self.hint, self._job = True, None, None
        self.bind("<Configure>", lambda e: self.later())
        self.bind("<Map>", lambda e: self.later())

    def add(self, *widgets: tk.Widget) -> None:
        """Eine Gruppe, zum Beispiel Beschriftung und Auswahlfeld. Sie wird nie getrennt."""
        self.groups.append(widgets)
        for w in widgets:
            w.bind("<Configure>", lambda e: self.later(), add="+")      # andere Sprache oder Form: andere Breite
        self.later()

    def layout_soon(self) -> None:
        for g in self.groups:
            if self.off & set(g):
                for w in g:
                    w.place_forget()
        self.later()

    def show(self, on: bool) -> None:
        """Ausgeblendet bleibt der Platz frei, dann steht dort hint."""
        if on != self.on:
            self.on = on
            self.layout()

    def rows(self, room: int) -> list[list[tuple]]:
        out, used = [[]], 0
        for g in self.groups:
            if self.off & set(g):
                continue
            wide = sum(w.winfo_reqwidth() for w in g) + self.near * (len(g) - 1)
            if out[-1] and used + self.gap + wide > room:
                out.append([])
                used = 0
            used += wide + (self.gap if out[-1] else 0)
            out[-1].append(g)
        return out

    def layout(self) -> None:
        self._job = None
        try:
            room = self.winfo_width()
        except tk.TclError:                                  # Fenster ist schon zu
            return
        if room <= 1:
            return
        y = 0
        for row in self.rows(room):
            high, x = max((w.winfo_reqheight() for g in row for w in g), default=0), 0
            for g in row:
                for w in g:
                    if self.on:
                        w.place(x=x, y=y + high // 2, anchor="w", **({"height": high} if isinstance(w, (ttk.Button, ttk.Menubutton)) else {}))
                    else:
                        w.place_forget()
                    x += w.winfo_reqwidth() + self.near
                x += self.gap - self.near
            y += high + self.line
        high = max(1, y - self.line)
        if self.hint is not None:
            if self.on:
                self.hint.place_forget()
            else:
                self.hint.place(x=0, y=high // 2, anchor="w", width=room)
                self.hint.configure(wraplength=room)
        if int(self.cget("height")) != high:
            self.configure(height=high)


class Hidden:
    """Verdeckte Reihen eines Fensters, die noch rechnen müssen. Wird irgendetwas im Fenster sichtbar, sieht es nach, welche jetzt an der Reihe sind.
    Die Reihe selbst erfährt davon nicht immer: In einem Rollbereich auf einem verdeckten Reiter bleibt sie für Tk die ganze Zeit eingeblendet."""

    def __init__(self, top: tk.Misc):
        self.top, self.rows, self.job = top, set(), None
        top.bind("<Map>", lambda e: self.soon(), add="+")    # kommt auch für alles, was darin liegt

    @classmethod
    def of(cls, w: tk.Misc) -> "Hidden":
        top = w.winfo_toplevel()
        if not hasattr(top, "hidden_rows"):
            top.hidden_rows = cls(top)
        return top.hidden_rows

    def soon(self) -> None:
        if self.rows and self.job is None:
            self.job = self.top.after_idle(self.look)

    def look(self) -> None:
        self.job = None
        for wrap in list(self.rows):
            try:
                seen = wrap.row.winfo_viewable()
            except tk.TclError:                              # gibt es nicht mehr
                self.rows.discard(wrap)
                continue
            if seen:
                self.rows.discard(wrap)
                wrap.later()


class Wrap(Calm):
    """Eine gewöhnliche Reihe (pack, links und rechts), die umbricht, sobald sie zu schmal wird. Solange alles passt, rührt sie nichts an."""
    SIMPLE = (ttk.Button, ttk.Label, ttk.Checkbutton, ttk.Combobox, ttk.Entry, ttk.Menubutton, ttk.Progressbar)

    def __init__(self, row: ttk.Frame, scale: float = 1.0):
        self.row, self.line, self.least = row, round(4 * scale), round(110 * scale)
        self.items: list[tuple[tk.Widget, dict]] = []        # nur im Umbruch belegt: was wie gepackt war
        self._job, self._seen = None, set()
        row.bind("<Configure>", lambda e: self.later(), add="+")
        row.wrap = self
        self.later()

    @classmethod
    def fits(cls, row: tk.Widget) -> bool:
        """Eine Reihe nur aus einfachen Bedienelementen nebeneinander?"""
        kids = row.pack_slaves()
        return type(row) is ttk.Frame and not hasattr(row, "wrap") and not getattr(row, "loose", False) and len(kids) > 1 and all(isinstance(w, cls.SIMPLE) and w.pack_info()["side"] in ("left", "right") for w in kids)

    def watched(self) -> tk.Misc:
        return self.row

    @staticmethod
    def _pads(info: dict) -> tuple[int, int]:
        x = info["padx"]
        return (int(str(x[0])), int(str(x[1]))) if isinstance(x, (tuple, list)) else (int(str(x)),) * 2

    def _wide(self, w: tk.Widget, info: dict) -> int:
        """So breit muss es wenigstens sein. Eingabefelder, die mitwachsen, dürfen schmaler werden, umbrechende Texte auch."""
        want = w.winfo_reqwidth()
        if isinstance(w, ttk.Entry) and str(info.get("expand")) == "1":
            return min(want, self.least)
        if isinstance(w, ttk.Label) and str(w.cget("wraplength")) not in ("", "0"):
            return min(want, 2 * self.least)
        return want

    def natural(self) -> int:
        """So breit ist die Reihe, wenn alles nebeneinander steht."""
        pad = [int(str(x)) for x in self.row.tk.splitlist(self.row.cget("padding"))] or [0]
        sides_ = pad[0] + (pad[2] if len(pad) > 2 else pad[0])
        return sides_ + sum(w.winfo_reqwidth() + sum(self._pads(i)) for w, i in self.items or [(w, w.pack_info()) for w in self.row.pack_slaves()])

    def pack_again(self) -> None:
        """Zurück zur gewöhnlichen Reihe, z. B. bevor sich ihr Inhalt ändert."""
        items, self.items = self.items, []
        for w, info in items:
            w.place_forget()
            w.pack(**info)

    def layout(self) -> None:
        self._job = None
        row = self.row
        try:
            if not row.winfo_viewable():                     # vorher steht die Breite nicht fest: Inhalt und Reihe schöben sich gegenseitig hin und her
                Hidden.of(row).rows.add(self)
                return
            pad = [int(str(x)) for x in row.tk.splitlist(row.cget("padding"))] or [0]
            left_, top, right_, bottom = (pad * 4)[:4] if len(pad) != 3 else (*pad, pad[1])
            room = row.winfo_width() - left_ - right_
            items = self.items or [(w, w.pack_info()) for w in row.pack_slaves()]
        except tk.TclError:                                  # Fenster ist schon zu
            return
        if room <= 1 or not items:
            return
        for w, _ in items:
            if w not in self._seen:                          # andere Sprache, anderer Text: neu rechnen
                self._seen.add(w)
                w.bind("<Configure>", lambda e: self.later(), add="+")
        soft = lambda w: isinstance(w, ttk.Label) and str(w.cget("wraplength")) not in ("", "0")
        if sum((self._wide(w, i) if soft(w) else w.winfo_reqwidth()) + sum(self._pads(i)) for w, i in items) <= room:
            self.pack_again()
            return
        first = not self.items
        self.items = items
        order = [x for x in items if x[1]["side"] == "left"] + [x for x in items if x[1]["side"] == "right"][::-1]
        groups: list[list] = []
        for x in order:                                      # eine Beschriftung bleibt bei ihrem Feld
            if groups and isinstance(groups[-1][-1][0], ttk.Label) and isinstance(x[0], ttk.Entry):
                groups[-1].append(x)
            else:
                groups.append([x])
        gap, rows, used = 2 * self.line, [[]], 0
        size = lambda g: sum(self._wide(w, i) for w, i in g) + self.line * (len(g) - 1)
        for g in groups:
            if rows[-1] and used + gap + size(g) > room:
                rows.append([])
                used = 0
            used += size(g) + (gap if rows[-1] else 0)
            rows[-1].append(g)
        y = 0
        for line in rows:
            flat = [x for g in line for x in g]
            left = room - sum(size(g) for g in line) - gap * (len(line) - 1)
            grow = [w for w, i in flat if str(i.get("expand")) == "1" or isinstance(w, ttk.Label) and str(w.cget("wraplength")) not in ("", "0")]
            wide = {w: min(room, self._wide(w, i)) + (max(0, left) // len(grow) if w in grow else 0) for w, i in flat}
            high, x = max(w.winfo_reqheight() for w, _ in flat), 0
            for g in line:
                for w, _ in g:
                    if first:
                        w.pack_forget()
                    w.place(x=x, y=y + high // 2, anchor="w", width=wide[w], **({"height": high} if isinstance(w, ttk.Button) else {}))
                    x += wide[w] + self.line
                x += gap - self.line
            y += high + self.line
        high = y - self.line + top + bottom
        if first or int(row.cget("height") or 0) != high:      # first: Die Reihe war zwischendurch gewöhnlich gepackt, dann gilt noch deren Höhe
            row.configure(height=high)


class Scroll(Calm, Back):
    """Rahmen, der rollt, wenn sein Inhalt höher ist als der Platz. Sonst ist er so hoch wie der Platz, und vom Rollbalken ist nichts zu sehen. Der Inhalt kommt in body."""

    def __init__(self, parent, scale: float = 1.0, padding=0):
        super().__init__(parent)
        self.canvas = tk.Canvas(self, highlightthickness=0, borderwidth=0, yscrollincrement=round(20 * scale))
        self.bar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.bar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        # Die Hülle ist so hoch wie der Inhalt, wenigstens so hoch wie der Platz. Das führt Tk selbst nach und meldet es, wenn der Inhalt später wächst
        self.hull = Back(self.canvas)
        self.hull.columnconfigure(0, weight=1)
        self.body = Back(self.hull, padding)
        self.body.grid(row=0, column=0, sticky="nsew")
        self.item = self.canvas.create_window(0, 0, anchor="nw", window=self.hull, width=round(500 * scale))      # layout setzt die richtige. Ohne feste Breite schöben umbrechende Hinweise sie hin und her
        self._job = self._last = self._want = None
        self._hid: list[tuple] = []                          # wann und bei welchen Maßen der Balken zuletzt ging
        for w in (self.canvas, self.hull, self.body):
            w.bind("<Configure>", lambda e: self.later(), add="+")
        self.canvas.bind("<Map>", lambda e: self._shown(), add="+")
        top = self.winfo_toplevel()
        for seq in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            top.bind(seq, self._wheel, add="+")
        top.bind("<FocusIn>", self._focus, add="+")

    def _shown(self) -> None:
        """Was eingestellt wurde, solange der Bereich verdeckt war, wendet Tk auf den Inhalt erst beim nächsten Malen an. Liegt der Inhalt über der ganzen Fläche, kommt das nie."""
        self._last = None
        self.later()

    def layout(self) -> None:
        self._job = None
        try:
            wide, high, need, want = self.canvas.winfo_width(), self.canvas.winfo_height(), self.body.winfo_reqheight(), self.body.winfo_reqwidth()
            if want != self._want:                           # selbst gemerkt: Ab Tk 9 nennt cget hier auch „10c“
                self._want = want
                self.canvas.configure(width=want)            # so breit möchte der Inhalt sein, das zählt beim Verteilen
        except tk.TclError:                                  # Fenster ist schon zu
            return
        if wide <= 1 or (wide, high, need) == self._last:
            return
        self._last = wide, high, need
        self.canvas.configure(bg=ttk.Style(self).lookup("TFrame", "background") or self.canvas.cget("bg"))      # beim Rollen bis ganz unten bleibt manchmal ein schmaler Streifen frei
        self.hull.rowconfigure(0, weight=1, minsize=high)
        self.canvas.itemconfigure(self.item, width=wide)
        self.canvas.configure(scrollregion=(0, 0, wide, max(high, need)))
        if need > high and not self.scrolls():
            self.bar.pack(side="right", fill="y", before=self.canvas)
        elif need <= high and self.scrolls() and not self._swings((self.winfo_width(), high, need)):
            self.bar.pack_forget()
            self.canvas.yview_moveto(0)

    def _swings(self, now: tuple) -> bool:
        """Ist der Inhalt schmal niedriger als breit, käme und ginge der Balken ohne Ende. Beim vierten Mal in fünf Sekunden bleibt er. In einer Sekunde
        schafft ein langsamer Rechner keine vier, dort flackerte das Fenster endlos."""
        t = time.monotonic()
        self._hid = [(k, at) for k, at in self._hid if t - at < 5] + [(now, t)]
        return sum(k == now for k, _ in self._hid) > 3

    def scrolls(self) -> bool:
        return bool(self.bar.winfo_manager())

    def _inside(self, w) -> bool:
        return isinstance(w, tk.Misc) and self.scrolls() and str(w).startswith(str(self.body) + ".")      # die Liste einer Auswahl ist für Python nur ein Name

    def _wheel(self, e):
        if not self._inside(e.widget) or isinstance(e.widget, (tk.Text, tk.Listbox, ttk.Treeview)) and tuple(e.widget.yview()) != (0.0, 1.0):
            return                                           # ein volles Feld rollt selbst
        self.canvas.yview_scroll(-3 if e.num == 4 or getattr(e, "delta", 0) > 0 else 3, "units")

    def _focus(self, e):
        """Mit Tab erreicht, aber außer Sicht: hinrollen."""
        if not self._inside(e.widget):
            return
        high, top = self.canvas.winfo_height(), e.widget.winfo_rooty() - self.canvas.winfo_rooty()
        low = top + e.widget.winfo_height()
        if top < 0 or low > high:
            now = self.canvas.canvasy(0)
            self.canvas.yview_moveto((now + (top if top < 0 or low - top > high else low - high)) / max(1, self.body.winfo_height()))


def free(row: tk.Misc) -> None:
    """Bevor in einer Reihe etwas dazukommt oder verschwindet. Danach rechnet sie neu."""
    if hasattr(row, "wrap"):
        row.wrap.pack_again()
        row.wrap.later()


def stack(box: tk.Misc, least: int = 0) -> None:
    """Untereinander Gepacktes neu ordnen: Wird es eng, geben nur die Teile nach, die auch wachsen dürfen, bis auf least Pixel.
    pack nähme den Platz den untersten weg, und das sind meist Knöpfe."""
    parts = [(w, w.pack_info()) for w in box.pack_slaves()]
    for w, _ in parts:                                       # erst alle lösen: pack und grid zugleich in einem Rahmen verbietet Tk
        w.pack_forget()
    for n, (w, info) in enumerate(parts):
        fill, grows = str(info["fill"]), str(info["expand"]) == "1"
        w.grid(row=n, column=0, padx=info["padx"], pady=info["pady"], sticky=("we" if fill in ("x", "both") else "w" if str(info["anchor"]) == "w" else "") + ("ns" if fill in ("y", "both") else ""))
        box.rowconfigure(n, weight=int(grows), minsize=least if grows else 0)
    box.columnconfigure(0, weight=1)


def renew(root: tk.Misc) -> None:
    """Nach einem Wechsel von Sprache oder Form: Alles ist anders breit."""
    todo = [root]
    while todo:
        w = todo.pop()
        todo += w.winfo_children()
        if hasattr(w, "wrap"):
            free(w)


def everywhere(root: tk.Misc, scale: float) -> None:
    """Alle passenden Reihen unter root."""
    todo = [root]
    while todo:
        w = todo.pop()
        todo += w.winfo_children()
        if Wrap.fits(w):
            Wrap(w, scale)
