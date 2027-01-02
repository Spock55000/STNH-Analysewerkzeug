"""
Fenster „Wirtschaft je Reich“ (economy.py): links die Partien, rechts der Verlauf, was auffällt, und Handel und Untertanen zu einem Datum. Nur lesen, ohne KI.

  Lines   eine Linie je Reich. Farbe, Strichart und der Name am Ende sagen dasselbe, damit es auch Farbenblinde lesen können
  Window  das Fenster. Es wertet nur aus, wenn Stellaris beendet ist: Ein Spielstand zeigt auch, was man im Spiel nicht sehen darf
"""
from __future__ import annotations

import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk

import economy as eco
import faces
import flow
import places
import savekeeper
import winhelp
from lang import num, tr
from playwin import ticks
from tips import tip

# feste Reihenfolge, für Farbenblinde geprüft: (auf hellem Grund, auf dunklem Grund)
COLOURS = (("#257de0", "#338ced"), ("#f47230", "#e76624"), ("#00b894", "#00a888"), ("#f2a600", "#d28e05"), ("#ee7fac", "#e24d8b"), ("#008a17", "#0aac23"), ("#6a4ce2", "#9887ef"), ("#ec4647", "#eb6263"))
DASHES = ((), (8, 4), (2, 3), (12, 4, 2, 4), (5, 5), (14, 5), (8, 3, 2, 3, 2, 3), (3, 6))
SMALL = ("Segoe UI", 9)
CHOSEN = "Selbst gewählte Dateien"
FAIR = "Gedacht zum Nachsehen nach der Partie. Ein Spielstand zeigt auch, was du im Spiel über deine Mitspieler nicht sehen darfst. Darum wird erst ausgewertet, wenn Stellaris beendet ist."


def short(text: str, most: int = 24) -> str:
    return text if len(text) <= most else text[:most - 1] + "…"


class Lines(tk.Canvas):
    """rows: [(Platz in COLOURS, Name, [(Jahr, Wert)])]"""

    def __init__(self, parent, app, high: int):
        super().__init__(parent, highlightthickness=0, borderwidth=0, height=high)
        self.app, self.rows, self.dates, self.at = app, [], {}, None
        self.bind("<Configure>", lambda e: self.draw())
        self.bind("<Motion>", self._over)
        self.bind("<Leave>", lambda e: self.delete("hover"))

    def show(self, rows, dates: dict[float, str]):
        """dates: Jahr als Zahl -> Datum im Spiel"""
        self.rows, self.dates = [r for r in rows if r[2]], dates
        self.draw()

    def colour(self, n: int) -> str:
        r, g, b = (v >> 8 for v in self.winfo_rgb(self.app.pal["field"]))
        return COLOURS[n % len(COLOURS)][(r * 299 + g * 587 + b * 114) / 1000 < 128]

    def draw(self):
        p, s, w, h = self.app.pal, self.app.scale, self.winfo_width(), self.winfo_height()
        self.delete("all")
        self.configure(bg=p["field"])
        self.at = None
        if w < 80 or h < 60:
            return
        if not self.rows:
            self.create_text(w // 2, h // 2, text=tr("Hier gibt es noch nichts zu zeigen."), fill=p["muted"], font=("Segoe UI", 10), width=w - 40)
            return
        xs = [x for *_, r in self.rows for x, _ in r]
        a, b, top = min(xs), max(xs), max(v for *_, r in self.rows for _, v in r)
        steps = ticks(max(top, 1))
        said = lambda v: f"{int(v):,}".replace(",", " ")
        left = int(14 * s) + max(faces.wide(self, SMALL, said(v)) for v in steps)
        right = int(34 * s) + max(faces.wide(self, SMALL, short(name)) for _, name, _ in self.rows)
        over, low = int(12 * s), h - int(24 * s)
        x = lambda v: left + (v - a) * (w - left - right) / ((b - a) or 1)
        y = lambda v: low - v * (low - over) / steps[-1]
        for v in steps:
            self.create_line(left, y(v), w - right, y(v), fill=p["border"])
            self.create_text(left - int(6 * s), y(v), text=said(v), anchor="e", fill=p["muted"], font=SMALL)
        room, first = max(1, int((w - left - right) / (46 * s))), int(a) + (a > int(a))
        every = next((n for n in (1, 2, 5, 10, 20, 50, 100) if (b - a) / n <= room), 200)
        for v in range(first + -first % every, int(b) + 1, every):
            self.create_text(x(v), low + int(12 * s), text=str(v), fill=p["muted"], font=SMALL)
        q, thick = max(3, round(2.5 * s)), max(2, round(2 * s))
        for n, _, r in self.rows:
            pts = [c for xx, v in r for c in (x(xx), y(v))]
            if len(r) > 1:
                self.create_line(*pts, fill=self.colour(n), width=thick, dash=DASHES[n % len(DASHES)], joinstyle="round", capstyle="round")
            for k in range(0, len(pts), 2):
                if len(r) < 40 or k == len(pts) - 2:
                    self.create_oval(pts[k] - q, pts[k + 1] - q, pts[k] + q, pts[k + 1] + q, fill=self.colour(n), outline=p["field"])
        step, ends = int(15 * s), sorted((y(r[-1][1]), n, name, x(r[-1][0])) for n, name, r in self.rows)
        at = [e[0] for e in ends]
        for k in range(1, len(at)):                          # Namen dürfen nicht übereinander stehen
            at[k] = max(at[k], at[k - 1] + step)
        if over_by := max(0, at[-1] - (low - step // 2)):
            at[-1] -= over_by
            for k in range(len(at) - 2, -1, -1):
                at[k] = min(at[k], at[k + 1] - step)
        for (yy, n, name, xx), where in zip(ends, at):
            self.create_line(xx + q, yy, w - right + int(10 * s), where, w - right + int(24 * s), where, fill=self.colour(n), width=1 if abs(yy - where) > 2 else thick)
            self.create_text(w - right + int(28 * s), where, text=short(name), anchor="w", fill=p["fg"], font=SMALL)
        self.at = (a, b, left, w - right, over, low)

    def _over(self, e):
        """Senkrechte Linie am nächsten Spielstand und die Werte aller Reiche dazu."""
        self.delete("hover")
        if not self.at or not left_of(e.x, self.at):
            return
        a, b, left, right, over, low = self.at
        want = a + (e.x - left) * (b - a) / max(1, right - left)
        near = min((x for *_, r in self.rows for x, _ in r), key=lambda x: abs(x - want))
        got = sorted(((v, n, name) for n, name, r in self.rows for x, v in r if x == near), reverse=True)
        p, s, x = self.app.pal, self.app.scale, left + (near - a) * (right - left) / ((b - a) or 1)
        self.create_line(x, over, x, low, fill=p["fg"], tags="hover")
        lines = list(dict.fromkeys((n, f"{num(v, 0)}  {short(name)}") for v, n, name in got))
        wide = max(faces.wide(self, SMALL, t) for t in [self.dates.get(near, ""), *(t for _, t in lines)]) + int(26 * s)
        step = int(16 * s)
        at, high = (x + int(8 * s) if x + int(8 * s) + wide < self.winfo_width() else x - int(8 * s) - wide), step * (len(lines) + 1) + int(6 * s)
        self.create_rectangle(at, over, at + wide, over + high, fill=p["bg"], outline=p["border"], tags="hover")
        self.create_text(at + int(6 * s), over + int(11 * s), text=self.dates.get(near, ""), anchor="w", fill=p["muted"], font=SMALL, tags="hover")
        for k, (n, text) in enumerate(lines, 1):
            yy = over + int(11 * s) + k * step
            self.create_line(at + int(6 * s), yy, at + int(16 * s), yy, fill=self.colour(n), width=3, tags="hover")
            self.create_text(at + int(20 * s), yy, text=text, anchor="w", fill=p["fg"], font=SMALL, tags="hover")


def left_of(x: float, at: tuple) -> bool:
    return at[2] - 8 <= x <= at[3] + 8


class Window(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app, self.store = app, savekeeper.Store(app.app_dir / savekeeper.FOLDER)
        self.plays: dict[str, list[Path]] = {}
        self.points: list[eco.Point] = []
        self.kept: dict[tuple, eco.Point | None] = {}        # was schon gelesen ist
        self.shown: dict[str, tk.BooleanVar] = {}
        self.busy = self.stop = False
        s = app.scale
        self.title("Wirtschaft je Reich")
        places.remember(app, self, "economy", (int(1180 * s), int(780 * s)))
        self.minsize(int(760 * s), int(520 * s))
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, text=FAIR, style="Muted.TLabel")).pack(fill="x", pady=(0, 8))
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(10, 0))
        ttk.Button(low, text="Schließen", command=self.destroy).pack(side="right")
        self.lbl = app._wrapped(ttk.Label(low))
        self.lbl.pack(side="left", fill="x", expand=True, padx=(0, 8))
        left = ttk.Frame(f)
        left.pack(side="left", fill="y", padx=(0, 12))
        bar = ttk.Frame(left)
        bar.pack(side="bottom", fill="x", pady=(6, 0))
        self.btn = tip(ttk.Button(bar, text="▶ Auswerten", style="Accent.TButton", command=self.run), "Liest alle Spielstände der gewählten Partie, einen nach dem anderen. Geändert wird nichts.")
        self.btn.pack(side="left")
        self.btn_stop = tip(ttk.Button(bar, text="⏹ Anhalten", style="Stop.TButton", command=self.halt), "Hört nach diesem Spielstand auf und zeigt, was bis dahin gelesen ist.")
        self.btn_stop.pack(side="left", padx=6)
        self.btn_pick = tip(ttk.Button(left, text="Spielstände wählen …", style="Small.TButton", command=self.pick), "Nimmt Spielstände aus einem anderen Ordner, zum Beispiel die vom Host. Mehrere markierst du mit Strg oder Umschalt.")
        self.btn_pick.pack(side="bottom", anchor="w", pady=(6, 0))
        self.tree = app._tree(left, (("name", "Partie", 210, True), ("last", "Zuletzt", 95, False), ("n", "Spielstände", 100, False)), name="economy", wide=False)
        self.tree.configure(selectmode="browse")
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.look())
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.run(), add="+")
        self.roll = flow.Scroll(f, s, (0, 0, int(16 * s), 0))
        self.roll.pack(side="left", fill="both", expand=True)
        r = self.roll.body
        head = ttk.Frame(r)
        head.pack(fill="x", pady=(0, 4))
        ttk.Label(head, text="Zeigen:").pack(side="left")
        self.what = tip(ttk.Combobox(head, state="readonly", width=34, values=[tr(x) for x in eco.CURVES]), "Was die Linien zeigen. Jeder Punkt ist ein Spielstand.")
        self.what.current(0)
        self.what.pack(side="left", padx=4)
        self.what.bind("<<ComboboxSelected>>", lambda e: self.draw())
        self.checks = ttk.Frame(r)
        self.checks.pack(fill="x", pady=(0, 4))
        self.chart = Lines(r, app, int(280 * s))
        self.chart.pack(fill="x")
        app._wrapped(ttk.Label(r, text="Zwischen zwei Punkten weiß A.R.G.U.S. nichts, die Linie verbindet sie nur. Die Militärstärke schwankt auch mit dem Vorrat an Dilithium.", style="Muted.TLabel")).pack(fill="x", pady=(4, 0))
        self.hints = self._table(r, "Was auffällt", (("realm", "Reich", 170, True), ("kind", "Was", 200, False), ("when", "Wann", 170, False), ("text", "Einzelheiten", 420, True)), "economy-hints")
        self.lbl_hint = app._wrapped(ttk.Label(r, style="Muted.TLabel"))
        self.lbl_hint.pack(fill="x", pady=(4, 0))
        self.hints.bind("<<TreeviewSelect>>", lambda e: self.explain())
        row = ttk.Frame(r)
        row.pack(fill="x", pady=(12, 0))
        ttk.Label(row, text="Stand am:").pack(side="left")
        self.date = tip(ttk.Combobox(row, state="readonly", width=14), "Die drei Tabellen darunter zeigen den Spielstand von diesem Datum.")
        self.date.pack(side="left", padx=4)
        self.date.bind("<<ComboboxSelected>>", lambda e: self.moment())
        self.realms = self._table(r, "Reiche der Spieler", (("realm", "Reich", 190, True), ("fleet", "Flottengröße", 110, False), ("power", "Militärstärke", 110, False), ("alloys", "Legierungen im Monat", 175, False), ("energy", "Energie im Monat", 130, False), ("subjects", "Untertanen", 95, False), ("gets", "Von Untertanen im Monat", 260, True)), "economy-realms")
        self.bonds = self._table(r, "Untertanen", (("subject", "Untertan", 180, True), ("lord", "Lehnsherr", 160, True), ("kind", "Vertrag", 140, False), ("since", "Seit", 95, False), ("loyalty", "Loyalität", 85, False), ("share", "Höchster Anteil", 110, False), ("pays", "Gibt im Monat ab", 300, True)), "economy-bonds")
        self.deals = self._table(r, "Handelsverträge", (("a", "Reich", 150, True), ("gives", "Gibt im Monat", 210, True), ("b", "Partner", 150, True), ("takes", "Bekommt im Monat", 210, True), ("since", "Seit", 95, False), ("worth", "Wert am Markt", 120, False)), "economy-deals")
        app._wrapped(ttk.Label(r, text="Verglichen werden nur die Mengen je Monat, mit den Marktpreisen aus der Mod. Steht ein Strich da, gibt es zu einem Rohstoff keinen Marktpreis.", style="Muted.TLabel")).pack(fill="x", pady=(4, 8))
        self.bind("<Escape>", lambda e: self.destroy())
        self.bind("<<ThemeChanged>>", lambda e: e.widget is self and self.draw(), add="+")
        app.apply_theme()
        self.fill()

    def _table(self, parent, title: str, cols, name: str) -> ttk.Treeview:
        ttk.Label(parent, text=title, style="Head.TLabel").pack(anchor="w", pady=(10, 2))
        box = ttk.Frame(parent)
        box.pack(fill="x")
        tree = self.app._tree(box, cols, name=name)
        tree.configure(height=5)
        tree.log_ids = True                                  # Namen von Reichen gehören nicht ins Protokoll
        return tree

    def destroy(self):
        self.stop = True
        super().destroy()

    # ---------- Wählen und lesen ----------
    def fill(self):
        t = self.tree
        t.log_ids = True
        t.delete(*t.get_children())
        own = self.plays.get(CHOSEN)
        self.plays = ({CHOSEN: own} if own else {}) | eco.plays(self.app.save_root, self.store)
        for n, (name, files) in enumerate(self.plays.items()):
            last = max((eco.stamp(f) for f in files if f.exists()), default=0)
            t.insert("", "end", iid=str(n), values=(tr(name) if name == CHOSEN else name, time.strftime("%d.%m.%Y", time.localtime(last)), len(files)))
        if self.plays:
            t.selection_set("0")
        else:
            self.lbl.configure(text="Keine Spielstände gefunden. Mit „Spielstände wählen …“ nimmst du welche aus einem anderen Ordner.")
        self.look()

    @property
    def files(self) -> list[Path]:
        n = next(iter(self.tree.selection()), "")
        return list(self.plays.values())[int(n)] if n else []

    def look(self):
        self.btn.configure(state="normal" if self.files and not self.busy else "disabled")
        self.btn_pick.configure(state="disabled" if self.busy else "normal")
        self.btn_stop.configure(state="normal" if self.busy and not self.stop else "disabled")

    def pick(self):
        got = filedialog.askopenfilenames(parent=self, title="Spielstände wählen", initialdir=str(self.app.save_root), filetypes=[(tr("Spielstand"), "*.sav")])
        if got:
            self.choose([Path(p) for p in got])

    def choose(self, files: list[Path]):
        self.plays = {CHOSEN: files}
        self.fill()
        self.run()

    def halt(self):
        self.stop = True
        self.lbl.configure(text="Hält nach diesem Spielstand an …")
        self.look()

    def run(self):
        files = self.files
        if self.busy or not files:
            return
        if winhelp.running("stellaris.exe"):
            self.lbl.configure(text="Stellaris läuft gerade. Ausgewertet wird erst nach dem Beenden.")
            return
        self.busy, self.stop = True, False
        self.look()
        app = self.app

        def say(text: str):
            app.q.put(("callback", lambda: self.winfo_exists() and self.lbl.configure(text=text)))

        def work():
            points, bad, cost, why = [], 0, {}, ""
            try:
                cost = eco.prices(app.cfg.get("game_root"), app.cfg.get("mod_root"))
                for n, p in enumerate(files, 1):
                    if self.stop:
                        break
                    say(f"Lese Spielstand {n} von {len(files)} …")
                    try:
                        st = p.stat()
                        key = p, st.st_size, st.st_mtime_ns
                        if key not in self.kept:
                            self.kept[key] = eco.read(p)
                        points.append(self.kept[key])
                    except (ValueError, OSError):
                        bad += 1
            except Exception as exc:  # noqa: BLE001
                why = f"Das ging nicht: {exc}"
            app.q.put(("callback", lambda: self.winfo_exists() and self.done(points, bad, cost, why)))
        threading.Thread(target=work, daemon=True).start()

    # ---------- Zeigen ----------
    def done(self, points: list, bad: int, cost: dict, why: str):
        halted, self.busy, self.stop = self.stop, False, False
        self.look()
        if why or not points:
            self.lbl.configure(text=why or ("Angehalten." if halted else "In diesen Spielständen ließ sich nichts lesen."))
            return
        self.cost = cost
        self.points, other, foreign = eco.branch(points)
        text = [f"{len(self.points)} Spielstände, {self.points[0].date} bis {self.points[-1].date}."]
        text += ["Vorher angehalten, der Rest fehlt."] * halted + [f"Nicht lesbar: {bad}."] * bool(bad)
        text += [f"Weggelassen, weil danach ein älterer Spielstand geladen wurde: {other}."] * bool(other) + [f"Aus einer anderen Partie: {foreign}."] * bool(foreign)
        if gaps := eco.holes(self.points):
            text.append(f"Mehr als 2 Jahre liegen zwischen: {', '.join(gaps[:4] + ['…'] * (len(gaps) > 4))}. Dort lassen sich Vorrat und Flotte nicht beurteilen.")
        self.lbl.configure(text=" ".join(tr(x) for x in text))
        self.names = eco.players(self.points)
        self.slots = {i: n for n, i in enumerate(sorted(self.names, key=int))}
        for w in self.checks.winfo_children():
            w.destroy()
        self.shown = {}
        for i in self.slots:
            v = self.shown[i] = tk.BooleanVar(self, True)
            c = ttk.Checkbutton(self.checks, text=short(self.names[i], 30), variable=v, command=self.draw)
            c.log_name = f"Reich {i}"                        # Namen von Reichen gehören nicht ins Protokoll
            c.pack(side="left", padx=(0, 12))
        flow.Wrap(self.checks, self.app.scale)
        self.found = eco.hints(self.points, cost)
        self.hints.delete(*self.hints.get_children())
        for n, h in enumerate(self.found):
            when = h.since if h.since == h.until else f"{h.since} – {h.until}"
            self.hints.insert("", "end", iid=str(n), values=(self.points[-1].realms.get(h.realm, eco.Realm(self.names.get(h.realm, h.realm))).name, tr(h.kind), when, tr(h.text)))
        self.explain()
        self.date.configure(values=[p.date for p in self.points])
        self.date.current(len(self.points) - 1)
        self.app.apply_theme()
        self.draw()
        self.moment()

    def explain(self):
        n = next(iter(self.hints.selection()), "")
        if n:
            h = self.found[int(n)]
            self.lbl_hint.configure(text=f"{tr(h.text)} {tr(eco.HARMLESS[h.kind])}")
        else:
            self.lbl_hint.configure(text="Auffällig heißt nicht geschummelt. Klick eine Zeile an, dann steht hier, wie es harmlos zustande kommt." if self.found else "Nichts Auffälliges gefunden. Das beweist nichts: Geprüft wird nur, was in den Spielständen steht.")

    def draw(self):
        what = list(eco.CURVES)[self.what.current()]
        self.chart.show([(self.slots[i], self.names[i], eco.curve(self.points, i, what)) for i, v in self.shown.items() if v.get()], {p.year: p.date for p in self.points})

    def moment(self):
        """Die Tabellen zum gewählten Datum."""
        for t in (self.realms, self.bonds, self.deals):
            t.delete(*t.get_children())
        if not self.points:
            return
        p = self.points[self.date.current()]
        name = lambda i: p.realms[i].name if i in p.realms else "–"
        some = lambda d: ", ".join(f"{num(v, 0)} {tr(eco.called(k))}" for k, v in sorted(d.items(), key=lambda x: -x[1]) if v >= .5) or "–"
        for i, r in p.realms.items():
            if r.player:
                self.realms.insert("", "end", iid=i, values=(r.name, num(r.fleet, 0), num(r.military, 0), num(r.income("alloys"), 0), num(r.income("energy"), 0), sum(b.lord == i for b in p.bonds), some(r.gets)))
        for n, b in enumerate(p.bonds):
            r = p.realms.get(b.subject)
            if r:
                self.bonds.insert("", "end", iid=f"{n}|{b.subject}", values=(r.name, name(b.lord), b.kind.replace("_", " "), b.since, "–" if r.loyalty is None else num(r.loyalty, 0), f"{100 * r.share[0]:.0f} %", some(r.pays)))
        for n, d in enumerate(p.deals):
            x, y = eco.worth(d.gives, self.cost), eco.worth(d.takes, self.cost)
            self.deals.insert("", "end", iid=f"{n}|{d.a}|{d.b}", values=(name(d.a), some(dict(d.gives)), name(d.b), some(dict(d.takes)), d.since, "–" if x is None or y is None else f"{num(x, 0)} : {num(y, 0)}"))
