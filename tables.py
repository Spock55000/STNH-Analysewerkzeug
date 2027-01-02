"""
Tabellen sortieren und mit der Tastatur anspringen, für alle Listen des Werkzeugs gleich.

  Klick auf eine Überschrift   aufsteigend (▲), noch einmal absteigend (▼), dann wieder die Ausgangsordnung
  Umschalt + Klick             nimmt eine weitere Spalte dazu (▲1 ▼2): erst nach der einen, bei Gleichem nach der anderen
  Buchstaben tippen            springt zum ersten Eintrag, der so beginnt; mehrere schnell getippte zählen zusammen („th_“), derselbe noch einmal geht weiter
  Überschrift ziehen           verschiebt die Spalte, eine Linie zeigt wohin
  Rechtsklick auf Überschrift  Menü zu dieser Spalte, siehe Table.head_menu
  ▾ an einer Überschrift       filtert nach den Werten dieser Spalte, siehe tablefilter.py. Strg + Umschalt + L zeigt alles auch ohne Maus
  Strg + C                     kopiert die markierten Zeilen mit Überschriften, in Excel landet jede Angabe in ihrer Spalte
  Strg + A                     markiert alle sichtbaren Zeilen, wo man mehrere markieren kann

Zahlen, Größen und Daten sortieren nach ihrem Wert, Leeres steht immer am Ende. In Listen mit Gruppen wird innerhalb der Gruppe sortiert.
"""
from __future__ import annotations

import csv
import re
import time
import tkinter as tk
import unicodedata
import weakref
from tkinter import filedialog, ttk

import lang
import tablefilter
import ownbind
import tips
import widetable
from lang import tr

LAST = "last"                                               # Zeilen mit dieser Marke bleiben am Ende
MOST = 3                                                    # Spalten, nach denen zugleich sortiert wird
PAUSE = 1.0                                                 # Sekunden, bis neu getippt statt weitergetippt wird
DATE = re.compile(r"(\d{1,2})\.(\d{1,2})\.(\d{4})(?:\s+(\d{1,2}):(\d\d))?")
NUMBER = re.compile(r"([+-]?\d+(?:[.,]\d+)?)\s*(KB|MB|GB|%)?")
UNIT = {"KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}
SIGNS = "☑✓●⚠✗☐"                                          # Zellen, in denen nur ein Zeichen steht: angekreuzt zuerst
NOTHING = ("", "–")
_all: "weakref.WeakSet[Table]" = weakref.WeakSet()


def plain(s: str) -> str:
    """Klein, ohne Akzente (ä = a) und ohne Symbole davor."""
    s = "".join(c for c in unicodedata.normalize("NFKD", s.casefold()) if not unicodedata.combining(c))
    return re.sub(r"^[^\w]+", "", s)


def value(text: str) -> tuple:
    """Sortierschlüssel für das, was in der Zelle steht."""
    text = str(text).strip()
    if m := DATE.fullmatch(text):
        d, mo, y, h, mi = (int(x or 0) for x in m.groups())
        return 0, (((y * 100 + mo) * 100 + d) * 100 + h) * 100 + mi
    if m := NUMBER.fullmatch(text):
        return 0, float(m.group(1).replace(",", ".")) * UNIT.get(m.group(2), 1)
    if text and text[0] in SIGNS and not plain(text):
        return 1, ((-1, SIGNS.index(text[0]), ""),)
    return 1, tuple((0, int(p), "") if p.isdecimal() else (1, 0, p) for p in re.split(r"(\d+)", plain(text)) if p)      # „Zeile 9“ vor „Zeile 10“


def turn(col: str, now: tuple[str, bool] | None, home: tuple[str, bool] | None = None) -> tuple[str, bool] | None:
    """Nächste Ordnung nach einem Klick: (Spalte, absteigend). home: Ausgangsordnung, None = wie die Liste gefüllt wurde."""
    if now is None or now[0] != col:
        return col, False
    if now == home:
        return col, not now[1]
    return home if now[1] else (col, True)


def turn_more(keys: list[tuple[str, bool]], col: str, home: tuple[str, bool] | None = None) -> list[tuple[str, bool]]:
    """Umschalt + Klick: Die Spalte kommt dazu, dreht sich beim zweiten Mal um und fällt beim dritten wieder weg."""
    out = list(keys)
    n = next((i for i, (c, _) in enumerate(out) if c == col), None)
    if n is None:
        return (out + [(col, False)])[:MOST] if len(out) < MOST else out[:-1] + [(col, False)]
    if out[n][1] and len(out) > 1:
        del out[n]
    else:
        out[n] = (col, not out[n][1])
    return out


EVEN = "even"                                               # Marke jeder zweiten Zeile, sie ist leicht getönt
FORMULA = re.compile(r"\s*[=+\-@\t\r]")


def cell(text: str) -> str:
    """Eine Zelle zum Einfügen in Excel: einzeilig, und nie eine Formel. Zahlen mit Vorzeichen bleiben Zahlen."""
    text = " ".join(str(text).split())
    return "'" + text if FORMULA.match(text) and not NUMBER.fullmatch(text) else text


def tone(p: dict) -> str:
    """Hintergrund jeder zweiten Zeile: nur so weit weg vom normalen, dass man die Zeile halten kann."""
    a, b = ([int(p[k][i:i + 2], 16) for i in (1, 3, 5)] for k in ("field", "fg"))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * .055) for x, y in zip(a, b))


def beside(first: list[str], every: list[str]) -> list[str]:
    """first in seiner Reihenfolge, alle übrigen aus every gleich hinter ihrer bisherigen Vorgängerin."""
    out = list(first)
    for n, c in enumerate(every):
        if c not in out:
            out.insert(out.index(every[n - 1]) + 1 if n else 0, c)
    return out


def new_menu(parent) -> tk.Menu:
    p = parent._root().pal
    return tk.Menu(parent, tearoff=False, bg=p["field"], fg=p["fg"], activebackground=p["sel"], activeforeground=p["selfg"], disabledforeground=p["muted"], selectcolor=p["fg"], relief="flat")


class Table:
    HINT = "Klick sortiert: ▲, ▼, dann wieder wie am Anfang. Umschalt + Klick nimmt eine weitere Spalte dazu, zum Beispiel erst nach „Stand der Prüfung“ und darin nach „Status“. Trennlinie ziehen ändert die Breite, Doppelklick darauf passt sie an. Rechtsklick zeigt mehr. ▾ filtert."

    def __init__(self, tree: ttk.Treeview, sort: bool = True, name: str = ""):
        """sort=False: nur Springen, z. B. bei den Abhängigkeiten, deren Reihenfolge die Verschachtelung zeigt. name: darunter merkt sich das Werkzeug Breiten und mehr."""
        tree.name = name or "-".join(tree["columns"])
        self.tree, self.keys, self.own = tree, [], None      # keys: (Spalte, absteigend), die wichtigste zuerst. own: eigene Sortierung der Seite, bekommt (Spalte, dazunehmen?)
        self.home: tuple[str, bool] | None = None            # Ausgangsordnung einer Seite, None = wie die Liste gefüllt wurde
        self.has_names = "tree" in str(tree.cget("show"))
        self.cols = (["#0"] if self.has_names else []) + list(tree["columns"])
        self.main = "#0" if self.has_names else next((c for c in tree["columns"] if tree.tk.getboolean(tree.column(c, "stretch"))), self.cols[0])      # dort sucht das Springen
        self._order: dict[str, int] = {}
        self._job, self._buffer, self._at = None, "", 0.0
        # Filtern (tablefilter.py): Spalten, die es anbieten. Eine Seite mit eigener Sortierung setzt dazu every, parts und refill
        self.picks: tuple[str, ...] = ()
        self.filters: dict[str, set[str]] = {}               # Spalte -> gewählte Werte, „“ = leer
        self.out: list[str] = []                             # Zeilen, die ein Filter gerade ausblendet
        self.every = lambda col: self.rows()                 # was ohne Spaltenfilter in der Liste stünde
        self.parts = lambda row, col: [t] if (t := self.text(row, col).strip()) not in NOTHING else []
        self.ranks: dict[str, tuple] = {}                    # Spalte -> Werte vom ersten bis zum letzten, wenn das Alphabet nichts taugt
        self.order: dict[str, tuple] = {}                    # Spalte -> Werte in ihrer eigenen Reihenfolge
        self.names = lambda col, v: v                        # Wert -> Anzeige
        self.refill = self.apply
        self.extra = lambda menu, row: None                  # eigene Punkte einer Seite oben im Menü einer Zeile
        self.bar = self.open_pick = self.lbl = None
        self.total = lambda: len(self.every(""))             # für „12 von 43 sichtbar“
        self.striped, self._soon = True, None
        self.csv = not self.has_names                        # Listen mit Gruppen haben ihre eigene Ausgabe
        self.hidden: list[str] = []
        self.empty: set[str] = set()                         # Spalten ohne einen einzigen Wert: Sie erscheinen von selbst wieder, die eigene Auswahl bleibt davon unberührt
        self.renamed: dict[str, str] = {}                    # frühere Namen von Werten, für gemerkte Filter
        self.sequence = list(tree["columns"])                # Reihenfolge von links nach rechts, auch ausgeblendete
        self._grab: tuple[str, int] | None = None            # (Spalte, wo gedrückt), solange eine Überschrift gezogen werden könnte
        self._mark: tk.Frame | None = None
        self.note = ""                                       # Hinweis in der Zeile mit den Filtern
        tag = f"Table{id(self)}"                             # vor allem anderen: Mit Umschalt markiert Tk nur Zeilen, der Befehl der Überschrift kommt nie an
        tree.bindtags((tag, *tree.bindtags()))
        ownbind.bind(tree, tag, "<ButtonPress-3>", self._right)
        ownbind.bind(tree, tag, "<<TreeviewSelect>>", lambda e: self.count())
        for seq in ("<<TreeviewOpen>>", "<<TreeviewClose>>"):
            ownbind.bind(tree, tag, seq, lambda e: self.soon())
        for seq in ("<Control-c>", "<Control-C>"):
            tree.bind(seq, lambda e: self.copy_rows() or "break")
        self._item, tree.item = tree.item, self.item
        if not sort:
            self._insert, tree.insert = tree.insert, self.insert
        got = widetable.prefs(tree).get("order")
        self.sequence.sort(key=lambda c: got.index(c) if isinstance(got, list) and c in got else 99)
        if isinstance(got, list):                            # eine Spalte, die es damals noch nicht gab, kommt neben ihre alte Nachbarin
            self.sequence = beside([c for c in self.sequence if c in got], list(tree["columns"]))
        got = widetable.prefs(tree).get("hidden")
        self.hide(*(got if isinstance(got, list) else ()), save=False)
        self.paint()
        for c in self.cols:                                  # Überschrift und Inhalt stehen untereinander
            tree.heading(c, anchor=str(tree.column(c, "anchor")))
        if sort:
            for c in self.cols:
                tree.heading(c, command=lambda c=c: self.click(c))
            self._insert, tree.insert = tree.insert, self.insert
            self._delete, tree.delete = tree.delete, self.delete
            ownbind.bind(tree, tag, "<Shift-ButtonPress-1>", self._more)
            ownbind.bind(tree, tag, "<ButtonPress-1>", self._arrow)
            ownbind.bind(tree, tag, "<B1-Motion>", self._drag)
            ownbind.bind(tree, tag, "<ButtonRelease-1>", self._drop)
            for seq in ("<Control-Shift-L>", "<Control-Shift-l>"):
                tree.bind(seq, self._keys_menu)
            tips.HeadTip(tree, tag, self.HINT)
        tree.bind("<Key>", self.key, add="+")
        for seq in ("<Control-a>", "<Control-A>"):
            tree.bind(seq, lambda e: self.mark_all())
        tree.table = self
        _all.add(self)

    # ---------- Sortieren ----------
    @property
    def now(self) -> tuple[str, bool] | None:
        """Die wichtigste Ordnung."""
        return self.keys[0] if self.keys else None

    def step(self, col: str, more: bool = False):
        """Ordnung nach einem Klick, ohne die Zeilen anzufassen."""
        self.keys = turn_more(self.keys, col, self.home) if more and self.keys else [x for x in [turn(col, self.now if len(self.keys) < 2 or self.now[0] != col else None, self.home)] if x]
        self.arrow()

    def insert(self, parent, index, iid=None, **kw):
        """Merkt sich die Ausgangsordnung und sortiert nach dem Füllen von selbst wieder."""
        if not parent and not self.out and not self.tree.get_children():
            self._order.clear()
        row = self._insert(parent, index, iid, **kw)
        self._order[row] = len(self._order)
        if (self.now or self.filters) and not self.own and not self._job:
            self._job = self.tree.after_idle(self.apply)
        self.soon()
        return row

    def item(self, row, option=None, **kw):
        if "tags" in kw or "open" in kw:
            self.soon()
        return self._item(row, option, **kw)

    # ---------- Jede zweite Zeile, Anzahl ----------
    def soon(self):
        """Erst, wenn die Liste fertig gefüllt ist."""
        if self._soon is None:
            self._soon = self.tree.after_idle(self.stripe)

    def seen(self) -> list[str]:
        """Zeilen, wie sie untereinander stehen, ohne zugeklappte."""
        out, todo = [], list(self.tree.get_children())
        if not self.has_names:
            return todo
        while todo:
            out.append(row := todo.pop(0))
            if (inner := self.tree.get_children(row)) and self.tree.tk.getboolean(self._item(row, "open") or 0):
                todo[:0] = inner
        return out

    def stripe(self):
        self._soon = None
        tree = self.tree
        try:
            tree.tk.call(tree._w, "tag", "remove", EVEN)
            if self.striped:
                rows = self.seen()[1::2]
                if coloured := [t for t in tree.tk.splitlist(tree.tk.call(tree._w, "tag", "names")) if t != EVEN and str(tree.tag_configure(t, "background"))]:
                    skip = {i for t in coloured for i in tree.tag_has(t)}      # hat schon eine eigene Farbe
                    rows = [i for i in rows if i not in skip]
                tree.tk.call(tree._w, "tag", "add", EVEN, rows)
            for x in getattr(tree, "dots", ()):
                x.later()
        except tk.TclError:                                  # Fenster ist schon zu
            return
        self.count()

    def paint(self):
        if hasattr(self.tree._root(), "pal"):
            self.tree.tag_configure(EVEN, background=tone(self.tree._root().pal))

    def counted(self):
        """Eine Zeile unter der Liste: wie viele markiert und wie viele zu sehen sind."""
        self.lbl = ttk.Label(self.tree.master, style="Hint.TLabel", font=("Segoe UI", 8), padding=(4, 0))
        self.lbl.pack(side="bottom", fill="x", before=self.tree.master.pack_slaves()[0])
        self.count()

    def count(self):
        if self.lbl:
            n, shown = len(self.tree.selection()), len(self.tree.get_children())
            every = max(shown, self.total())
            self.lbl.configure(text="" if not every else (f"{n} markiert, " if n else "") + f"{shown} von {every} sichtbar")

    # ---------- Kopieren ----------
    def shown_cols(self) -> list[str]:
        """Spalten von links nach rechts, wie sie zu sehen sind."""
        now = [str(c) for c in self.tree.tk.splitlist(self.tree.cget("displaycolumns"))]
        return (["#0"] if self.has_names else []) + (list(self.tree["columns"]) if now == ["#all"] else now)

    def lines(self, rows) -> list[list[str]]:
        """Überschriften und Zeilen, wie man sie sieht."""
        cols = self.shown_cols()
        return [[cell(tr(self.title(c))) for c in cols]] + [[cell(self.text(r, c)) for c in cols] for r in rows]

    def copy_rows(self):
        marked = set(self.tree.selection())
        rows, app = [r for r in self.seen() if r in marked], self.tree._root()
        if rows:
            app.copy_str("\n".join("\t".join(x) for x in self.lines(rows)))
            app.var_info.set("1 Zeile mit Überschriften kopiert." if len(rows) == 1 else f"{len(rows)} Zeilen mit Überschriften kopiert.")

    def add_copy(self, m: tk.Menu, row: str, col: str):
        n = len(self.tree.selection())
        m.add_command(label=tr("📋 Zeile kopieren" if n < 2 else "📋 Zeilen kopieren") + (f" ({n})" if n > 1 else ""), command=self.copy_rows)
        m.add_command(label=tr("Nur diese Zelle kopieren"), command=lambda: self.tree._root().copy_str(cell(self.text(row, col))), state="normal" if self.text(row, col).strip() else "disabled")

    # ---------- Spalten ausblenden ----------
    def hide(self, *cols: str, save: bool = True):
        """Genau diese Spalten ausblenden. Die Hauptspalte bleibt immer."""
        self.hidden = [c for c in self.cols if c in cols and c not in ("#0", self.main)]
        self.arrange()
        if save:
            widetable.keep(self.tree, hidden=self.hidden)

    def arrange(self):
        self.tree.configure(displaycolumns=[c for c in self.sequence if c not in self.hidden and (c not in self.empty or c == self.main)])
        if wide := getattr(self.tree, "wide", None):
            wide.later()
        for dots in getattr(self.tree, "dots", ()):
            dots.later()

    def without(self, cols: set[str]):
        """Diese Spalten sind bei allen Zeilen leer. Danach wird gefiltert oder sortiert? Dann bleibt sie stehen."""
        cols = {c for c in cols if c not in self.filters and c not in {k for k, _ in self.keys}}
        if cols != self.empty:
            self.empty = cols
            self.arrange()

    def standard(self):
        self.sequence = list(self.tree["columns"])
        self.hide()
        widetable.keep(self.tree, order=[])

    # ---------- Spalten verschieben ----------
    def edges(self) -> list[int]:
        """Pixel, an denen die sichtbaren Spalten beginnen, und das Ende der letzten."""
        wide = [int(self.tree.column(c, "width")) for c in self.shown_cols()]
        out = [round(-self.tree.xview()[0] * sum(wide))]
        for w in wide:
            out.append(out[-1] + w)
        return out

    def slot(self, x: int) -> int:
        """Vor welcher sichtbaren Spalte landet, was hier losgelassen wird? Die Namen in einer Liste mit Gruppen bleiben vorn."""
        e = self.edges()
        return min(range(int(self.has_names), len(e)), key=lambda n: abs(e[n] - x))

    def move(self, col: str, to: int):
        """Vor die sichtbare Spalte Nummer to."""
        shown = self.shown_cols()
        at = shown.index(col)
        shown.insert(to, col)
        del shown[at + (to <= at)]
        self.sequence = beside([c for c in shown if c != "#0"], self.sequence)
        self.arrange()
        widetable.keep(self.tree, order=[] if self.sequence == list(self.tree["columns"]) else self.sequence)

    def _drag(self, e):
        if not self._grab:
            return None
        tree, scale = self.tree, self.tree._root().scale
        if self._mark is None:
            if abs(e.x - self._grab[1]) < 8 * scale:         # noch ein Klick
                return None
            tree.tk.call(tree._w, "heading", self._grab[0], "state", "!pressed")
            self._mark = tk.Frame(tree, width=max(2, round(3 * scale)), bg=tree._root().pal["accent"])
        self._mark.place(x=max(0, self.edges()[self.slot(e.x)] - 1), y=0, relheight=1)
        return "break"

    def _drop(self, e):
        grab, mark, self._grab, self._mark = self._grab, self._mark, None, None
        if not mark:
            return None
        mark.destroy()
        try:
            self.tree.tk.call("set", "ttk::treeview::State(pressMode)", "none")      # Tk erfährt vom Loslassen nichts mehr
        except tk.TclError:
            pass
        self.move(grab[0], self.slot(e.x))
        return "break"

    # ---------- Als Datei ----------
    def save_csv(self):
        """Was zu sehen ist, wie es zu sehen ist. Trennzeichen ; und BOM, damit Excel Spalten und Umlaute richtig zeigt."""
        app, rows = self.tree._root(), self.seen()
        p = filedialog.asksaveasfilename(parent=self.tree.winfo_toplevel(), defaultextension=".csv", initialfile=f"stnh_{self.tree.name}.csv", filetypes=[("CSV", "*.csv")])
        if not p:
            return
        try:
            with open(p, "w", newline="", encoding="utf-8-sig") as fh:
                csv.writer(fh, delimiter=";").writerows(self.lines(rows))
        except OSError as exc:
            app.var_info.set(f"Nicht gespeichert: {exc}")
            return
        app.var_info.set(f"{len(rows)} Zeilen exportiert: {p}")

    # ---------- Gemerkte Filter ----------
    def saved(self) -> dict[str, dict[str, list[str]]]:
        got = widetable.prefs(self.tree).get("saved")
        now = lambda v: next((v.replace(a, b) for a, b in self.renamed.items() if a in v), v)
        return {str(n): {c: [now(str(v)) for v in vs] for c, vs in f.items() if isinstance(vs, list)} for n, f in got.items() if isinstance(f, dict)} if isinstance(got, dict) else {}

    def save_filter(self, name: str, old: str = ""):
        """Die Filter von jetzt unter einem Namen. old: stattdessen einen gemerkten umbenennen."""
        have = self.saved()
        what = have.pop(old, None) if old else {c: sorted(v) for c, v in self.filters.items()}
        if name.strip() and what:
            widetable.keep(self.tree, saved=have | {name.strip()[:60]: what})

    def drop_filter(self, name: str):
        widetable.keep(self.tree, saved={n: f for n, f in self.saved().items() if n != name})

    def use_filter(self, name: str):
        """Werte, die es nicht mehr gibt, fallen weg und werden genannt. Eine leere Liste sagte nicht, warum."""
        self.filters, gone = {}, []
        for col, values in self.saved().get(name, {}).items():
            if col not in self.picks:
                continue
            here = {v for row in self.every(col) for v in self.parts(row, col) or [""]}
            stay = [v for v in values if v in here]
            gone += [self.label(col, v) for v in values if v not in here]
            if stay or not values:
                self.filters[col] = set(stay)
        note = f"⚠ „{name}“: Das gibt es hier gerade nicht: {', '.join(gone[:5])}" if gone else ""
        self.refresh(note)

    def filter_menu(self, parent) -> tk.Menu:
        m, have = new_menu(parent), self.saved()
        for n in sorted(have, key=plain):
            m.add_command(label=n, command=lambda n=n: self.use_filter(n))
        if have:
            m.add_separator()
        m.add_command(label=tr("Filter speichern unter …"), command=lambda: tablefilter.Name(self), state="normal" if self.filters else "disabled")
        for text, do in (("Umbenennen", lambda n: tablefilter.Name(self, n)), ("Löschen", self.drop_filter)):
            sub = new_menu(m)
            for n in sorted(have, key=plain):
                sub.add_command(label=n, command=lambda n=n, do=do: do(n))
            m.add_cascade(label=tr(text), menu=sub, state="normal" if have else "disabled")
        return m

    def delete(self, *rows):
        """Wird die Liste geleert, gehen auch die ausgeblendeten Zeilen, sonst gäbe es ihre Namen beim Füllen doppelt."""
        self._delete(*rows)
        if self.out and not self.tree.get_children():
            self._delete(*self.out)
            self.out = []

    def rows(self) -> list[str]:
        """Alle Zeilen der obersten Ebene, auch ausgeblendete, in der Ausgangsordnung."""
        return sorted([*self.tree.get_children(), *self.out], key=lambda i: self._order.get(i, 0))

    # ---------- Filtern ----------
    def offer(self, *cols: str):
        """Diese Spalten bekommen ein ▾."""
        self.picks = cols
        self.bar = tablefilter.Bar(self)
        self.arrow()

    def title(self, col: str) -> str:
        return next((t for w, c, t in reversed(lang._heads) if w is self.tree and str(c) == col), "")

    def label(self, col: str, v: str) -> str:
        return str(self.names(col, v)) if v else tr(tablefilter.EMPTY)

    def passes(self, row, but: str = "") -> bool:
        return tablefilter.fits(lambda col: self.parts(row, col), self.filters, but)

    def sorted_values(self, col: str, values) -> list[str]:
        own = self.order.get(col, ())
        return sorted(values, key=lambda v: (v == "", own.index(v) if v in own else len(own), value(self.label(col, v))))

    def counts(self, col: str) -> dict[str, int]:
        """Wert -> wie viele Zeilen ihn haben. Was die anderen Spalten schon ausblenden, zählt nicht mit. Gewählte bleiben immer dabei."""
        n = {v: 0 for v in self.filters.get(col, ())}
        for row in self.every(col):
            if self.passes(row, but=col):
                for v in dict.fromkeys(self.parts(row, col) or [""]):
                    n[v] = n.get(v, 0) + 1
        return {v: n[v] for v in self.sorted_values(col, n)}

    def pick(self, col: str, want: set[str] | None):
        """Diese Werte zeigen. None = alle."""
        if want is None:
            self.filters.pop(col, None)
        else:
            self.filters[col] = set(want)
        self.refresh()

    def clear(self):
        self.filters.clear()
        self.refresh()

    def refresh(self, note: str = ""):
        self.note = note
        self.refill()
        self.arrow()
        self.told()

    def told(self):
        """Zeile über der Liste nachführen."""
        if self.bar:
            self.bar.show(len(self.tree.get_children()))

    def open_filter(self, col: str) -> "tablefilter.Pick":
        if self.open_pick and self.open_pick.winfo_exists():
            self.open_pick.destroy()
        return tablefilter.Pick(self, col)

    def on_arrow(self, x: int, y: int) -> str:
        """Spalte, deren ▾ hier liegt, sonst leer."""
        if not self.picks or self.tree.identify_region(x, y) != "heading" or (col := self.column_at(x)) not in self.picks:
            return ""
        reach = round(24 * self.tree._root().scale)
        return col if any(self.tree.identify_region(x + d, y) != "heading" or self.column_at(x + d) != col for d in range(1, reach, 2)) else ""

    def _arrow(self, e):
        self._grab = None
        if not (col := self.on_arrow(e.x, e.y)):
            if self.tree.identify_region(e.x, e.y) == "heading" and (at := self.column_at(e.x)) != "#0":
                self._grab = at, e.x
            return None
        self.tree.after_idle(lambda: self.open_filter(col))
        return "break"

    def _keys_menu(self, _e):
        """Ohne Maus: alle Spalten mit ihrem Menü."""
        tree, m = self.tree, self.menu()
        if m.index("end") is not None:
            try:
                m.tk_popup(tree.winfo_rootx() + 20, tree.winfo_rooty() + 30)
            finally:
                m.grab_release()
        return "break"

    def menu(self) -> tk.Menu:
        m = new_menu(self.tree)
        for c in self.cols:
            sub = self.head_menu(c)
            if sub.index("end") is not None:
                m.add_cascade(label=tr(self.title(c)) or c, menu=sub)
        return m

    def column_at(self, x: int) -> str:
        n = int(self.tree.identify_column(x)[1:] or 0)
        return "#0" if n == 0 else str(self.tree.column(f"#{n}", "id"))

    def _more(self, e):
        """Umschalt + Klick auf eine Überschrift. Auf den Zeilen erweitert er weiter die Auswahl."""
        if self.tree.identify_region(e.x, e.y) != "heading":
            return None
        self.click(self.column_at(e.x), more=True)
        return "break"

    # ---------- Menü einer Überschrift ----------
    def _right(self, e):
        tree = self.tree
        if tree.identify_region(e.x, e.y) in ("heading", "separator"):
            m = self.head_menu(self.column_at(e.x))
        elif (row := tree.identify_row(e.y)) and not tree.bind("<Button-3>"):      # sonst hat die Seite ihr eigenes Menü
            if row not in tree.selection():
                tree.selection_set(row)
            m = new_menu(tree)
            self.extra(m, row)
            self.add_copy(m, row, self.column_at(e.x))
        else:
            return None
        if m.index("end") is not None:
            try:
                m.tk_popup(e.x_root, e.y_root)
            finally:
                m.grab_release()
        return "break"

    def head_menu(self, col: str) -> tk.Menu:
        m, wide = new_menu(self.tree), getattr(self.tree, "wide", None)
        if col in self.picks:
            m.add_command(label=tr("▾ Filtern …"), command=lambda: self.open_filter(col))
            m.add_command(label=tr("Filter löschen"), command=lambda: self.pick(col, None), state="normal" if col in self.filters else "disabled")
            m.add_cascade(label=tr("Gemerkte Filter"), menu=self.filter_menu(m))
            m.add_separator()
        if wide:
            m.add_command(label=tr("Breite anpassen"), command=lambda: wide.fit(col))
            m.add_command(label=tr("Alle Breiten anpassen"), command=wide.fit)
            m.add_command(label=tr("Breiten zurücksetzen"), command=wide.reset, state="normal" if wide.own else "disabled")
        if len(self.cols) > 2:
            m.add_separator()
            if col not in ("#0", self.main):
                m.add_command(label=tr("Spalte ausblenden"), command=lambda: self.hide(*self.hidden, col))
            if col != "#0":
                shown = self.shown_cols()
                at = shown.index(col) if col in shown else -1
                m.add_command(label=tr("Nach links"), command=lambda: self.move(col, at - 1), state="normal" if at > int(self.has_names) else "disabled")
                m.add_command(label=tr("Nach rechts"), command=lambda: self.move(col, at + 2), state="normal" if 0 <= at < len(shown) - 1 else "disabled")
            sub = m.ticks = new_menu(m)
            sub.vars = []
            for c in self.cols:
                if c != "#0":
                    sub.vars.append(var := tk.BooleanVar(self.tree, c not in self.hidden))
                    sub.add_checkbutton(label=tr(self.title(c)) + (f" ({tr('leer')})" if c in self.empty else ""), variable=var, command=lambda c=c: self.hide(*(set(self.hidden) ^ {c})), state="disabled" if c == self.main else "normal")
            sub.add_separator()
            sub.add_command(label=tr("Standard wiederherstellen"), command=self.standard)
            m.add_cascade(label=tr("Spalten"), menu=sub)
            if self.csv:
                m.add_separator()
                m.add_command(label=tr("Als CSV speichern …"), command=self.save_csv, state="normal" if self.tree.get_children() else "disabled")
        return m

    def click(self, col: str, more: bool = False):
        self.tree.focus_set()                               # danach darf gleich getippt werden
        if self.own:
            self.own(col, more)
            return
        self.step(col, more)
        self.apply()

    def show(self, now: tuple[str, bool] | None):
        """Für Seiten mit eigener Sortierung: Pfeil setzen."""
        self.keys = [now] if now else []
        self.arrow()

    def arrow(self):
        for c in self.cols:
            de = next((t for w, col, t in reversed(lang._heads) if w is self.tree and str(col) == c), "")
            at = next((n for n, (col, _) in enumerate(self.keys) if col == c), None)
            mark = "" if at is None else (" ▼" if self.keys[at][1] else " ▲") + (str(at + 1) if len(self.keys) > 1 else "")
            self.tree.tk.call(self.tree._w, "heading", c, "-text", tr(de) + mark)       # an lang vorbei, der Pfeil gehört nicht zum Text
            if c in self.picks and (look := getattr(self.tree._root(), "look", None)):
                self.tree.tk.call(self.tree._w, "heading", c, "-image", look.arrows[c in self.filters])

    def text(self, row: str, col: str) -> str:
        return str(self.tree.item(row, "text") if col == "#0" else self.tree.set(row, col))

    def apply(self):
        self._job = None
        if self.out or self.filters and not self.own:
            self._sift()
        tree, top = self.tree, self.tree.get_children()
        inside = [i for i in top if tree.get_children(i)]
        pure = all(not any(str(v).strip() for v in tree.item(i, "values") or ()) for i in inside)      # reine Gruppenzeilen behalten ihre Reihenfolge
        if not (inside and pure):
            self._sort("", top)
        for i in inside:
            self._sort(i, tree.get_children(i))
        if sel := tree.selection():
            tree.see(sel[0])
        self.told()
        self.soon()

    def _sift(self):
        """Zeilen ausblenden, die nicht zu den Filtern passen. Eine ausgeblendete ist auch nicht mehr markiert."""
        rows = self.rows()
        stay = [i for i in rows if self.passes(i)]
        gone = set(rows) - set(stay)
        if lost := [i for i in self.tree.selection() if i in gone]:
            self.tree.selection_remove(lost)
        self.out = [i for i in rows if i in gone]
        self.tree.set_children("", *stay)

    def _sort(self, parent: str, rows):
        rows = sorted(rows, key=lambda i: self._order.get(i, 0))
        for col, down in reversed(self.keys):               # erst nach der unwichtigsten: Gleiches behält beim nächsten Durchgang seine Reihenfolge
            cells = {i: self.text(i, col) for i in rows}
            stay = [i for i in rows if self.tree.tag_has(LAST, i)]
            full = [i for i in rows if cells[i].strip() not in NOTHING and i not in stay]
            empty = [i for i in rows if cells[i].strip() in NOTHING and i not in stay]
            own = self.ranks.get(col)
            rows = sorted(full, key=(lambda i: own.index(cells[i]) if cells[i] in own else len(own)) if own else lambda i: value(cells[i]), reverse=down) + empty + stay
        if list(self.tree.get_children(parent)) != rows:
            self.tree.set_children(parent, *rows)

    # ---------- Alles markieren ----------
    def mark_all(self):
        """Alle sichtbaren Zeilen: Was in einer zugeklappten Gruppe steckt, bleibt unberührt."""
        tree = self.tree
        if str(tree.cget("selectmode")) != "extended":
            return None
        rows, todo = [], list(tree.get_children())
        while todo:
            rows.append(row := todo.pop(0))
            if tree.item(row, "open"):
                todo[:0] = tree.get_children(row)
        tree.selection_set(rows)
        return "break"

    # ---------- Springen ----------
    def key(self, e):
        c = e.char
        if not c or not c.isprintable() or e.state & 0x4 and not e.state & 0x20000 or (c == " " and not self._buffer):
            return None
        now = time.monotonic()
        self._buffer = c if now - self._at > PAUSE else self._buffer + c
        self._at = now
        self.jump(self._buffer)
        return "break"

    def jump(self, typed: str) -> bool:
        tree = self.tree
        rows, todo = [], list(tree.get_children())
        while todo:
            rows.append(todo.pop(0))
            todo[:0] = tree.get_children(rows[-1])
        for col in dict.fromkeys([self.now[0] if self.now else self.main, self.main]):       # steht dort nichts Passendes (z. B. ein Datum), die Hauptspalte
            names = [plain(self.text(r, col)) for r in rows]
            want = plain(typed) or typed
            hits = [r for r, n in zip(rows, names) if n.startswith(want)]
            if not hits and len(set(want)) == 1:            # derselbe Buchstabe mehrmals: weiter zum nächsten
                hits = [r for r, n in zip(rows, names) if n.startswith(want[0])]
                sel = tree.selection()
                if sel and sel[0] in hits:
                    hits = hits[(hits.index(sel[0]) + 1) % len(hits):]
            if hits:
                above = hits[0]
                while above := tree.parent(above):
                    tree.item(above, open=True)
                tree.selection_set(hits[0])
                tree.focus(hits[0])
                tree.see(hits[0])
                return True
        return False


def mark_from_anywhere(win: tk.Toplevel, tree: ttk.Treeview):
    """Strg + A gilt im ganzen Fenster dieser einen Tabelle, ohne vorher hineinzuklicken. In Textfeldern markiert es weiter den Text."""
    def pressed(e):
        if isinstance(e.widget, (tk.Text, tk.Entry)) and str(e.widget.cget("state")) != "readonly":      # ttk.Entry ist auch ein tk.Entry
            return None
        return tree.table.mark_all()
    for seq in ("<Control-a>", "<Control-A>"):
        win.bind(seq, pressed)
    tree.focus_set()
    return pressed


def paint() -> None:
    """Nach einem Wechsel der Farbe."""
    for t in list(_all):
        try:
            t.paint()
        except tk.TclError:
            _all.discard(t)


def relabel() -> None:
    """Nach einem Sprachwechsel stehen die Überschriften ohne Pfeil da."""
    for t in list(_all):
        try:
            if t.filters and not t.own:                      # gefiltert wurde nach Wörtern in der alten Sprache
                t.filters.clear()
                t.apply()
            t.arrow()
            t.told()
            t.count()
        except tk.TclError:                                  # Fenster ist schon zu
            _all.discard(t)
