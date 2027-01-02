"""
„Partien“: links jede gesicherte Partie, rechts ihre Zeitleiste und wie lange ein Spieljahr gebraucht hat (playlog.py, tempo.py). Ohne KI, nur lesend.

  Facts   alles, was aus den Logs einer Partie zu lesen ist, einmal gerechnet und gemerkt
  Chart   eine Linie je Partie über den Spieljahren, höchstens zwei. Die Zahlen stehen auch als Tabelle da
  Lane    die Zeitleiste: was gilt, was verworfen ist, was ein Abstecher war
  Window  das Fenster
"""
from __future__ import annotations

import re
import threading
import time
import tkinter as tk
from dataclasses import dataclass, field
from pathlib import Path
from tkinter import simpledialog, ttk

import analyzerview
import errorlog
import faces
import flow
import galaxy
import galaxywin
import gamelogs
import logpanel
import measure
import measurewin
import places
import playlog
import tables
import tempo
from lang import num, tr
from tips import Tip, tip

CHOICE = "play_choice"                           # Einstellung: Stück -> gilt es, oder war es nur ein Blick?
SEC, POPS, PLANETS, EMPIRES = "Sekunden je Spieljahr", "Bevölkerung", "Planeten", "Reiche"
NEWYEAR, FIRSTS = "Sekunden am 1. Januar", "Sekunden an den übrigen Monatsersten"
KEYS = {POPS: "pops", PLANETS: "planets", EMPIRES: "empires"}
WHAT = (SEC, NEWYEAR, FIRSTS, *KEYS)
MAP = re.compile(rb"file: common/solar_system_initializers/STH_map_flags\.txt line: \d+\. (sth_\w+?)_map\b")
LOGGING = "In diesen Logs stehen keine Zahlen zu Bevölkerung und Reichen. STNH schreibt sie nur mit, wenn es im Spiel eingeschaltet ist: Contacts → Adv Diplomacy → Advanced country data logging options."


@dataclass
class Facts:
    story: playlog.Story
    tempo: tempo.Tempo
    counts: dict[int, dict[str, float]] = field(default_factory=dict)
    writers: list[tuple[str, int, int]] = field(default_factory=list)
    spikes: dict[str, list] = field(default_factory=dict)
    errors: list[tuple] = field(default_factory=list)      # (Spieltag, Anzahl, Meldung, Datei, Zeile), was am häufigsten kommt zuerst
    profile: str = ""                            # was script_profiler im Spiel gemessen hat, wie es dort steht
    more: int = 0                                # so viele andere Partien stecken in denselben Logs
    map: str = ""
    mod: str = ""
    settings: str = ""                           # Einstellungen der Partie aus dem neuesten Spielstand, siehe galaxy.py

    def series(self, what: str) -> list[tuple[int, float]]:
        if what in (NEWYEAR, FIRSTS):                        # der Stotterer verschwände im Mittel des Jahres
            by: dict[int, list[float]] = {}
            for d, sec, _ in self.spikes.get("year" if what == NEWYEAR else "month", []):
                by.setdefault(d // 360, []).append(sec)
            return [(y, max(v)) for y, v in sorted(by.items())]
        return [(y.year, y.sec) for y in self.tempo.years] if what == SEC else [(y, r[KEYS[what]]) for y, r in sorted(self.counts.items()) if r[KEYS[what]]]

    @property
    def about(self) -> dict[str, str]:
        """Was beim Vergleichen gleich sein sollte."""
        return {"Mod": self.mod, "Stellaris": self.story.version, "Map": self.map, "Settings": self.settings}


def gather(sessions: list[gamelogs.Session], chosen: dict[str, bool]) -> Facts | None:
    """Alle game.log einer Partie zusammen. None: Es ließ sich nichts daraus lesen."""
    kept: dict[Path, bytes] = {}

    def load(f: Path) -> bytes:
        kept[f] = gamelogs.data(f)
        return kept[f]
    logs = [s for s in sessions if s.kind == "game"]
    got = [g for g in playlog.story([(s.file, s.start) for s in logs], chosen, load) if g.pieces]
    if not got:
        return None
    main = max(got, key=lambda g: sum(p.until - p.at for p in g.pieces))
    out = Facts(main, tempo.measure(main), more=len(got) - 1, mod=next((s.mod for s in logs if s.mod), ""))
    files, every = {p.log for p in main.pieces}, []
    for s in sorted(logs, key=lambda s: s.start):
        if s.file.name not in files:
            continue
        data = kept[s.file]
        good = [(p.start // 360, p.end // 360) for p in main.valid if p.log == s.file.name]
        out.counts |= {y: r for y, r in tempo.counts(data).items() if any(a <= y <= b for a, b in good)}
        every.append(data)
        if m := MAP.search(data):
            out.map = out.map or m[1].decode()
    out.errors = faults([s for s in sessions if s.kind == "error"], main)
    out.profile = "\n\n".join(f"{s.file.name}\n{gamelogs.read(s.file)[:200_000]}" for s in sessions if s.kind == "script_profiling_summary")
    whole = b"".join(every)
    out.writers, out.spikes = tempo.writers(whole), tempo.spikes(whole)
    return out


FAULT = re.compile(r"^\[(\d\d):(\d\d):(\d\d)\]", re.M)


def faults(logs: list[gamelogs.Session], g: playlog.Story, most: int = 300) -> list[tuple]:
    """Meldungen aus dem error.log derselben Sitzungen, mit dem Spieldatum ihrer ersten Zeile."""
    found: dict[str, list] = {}
    for s in logs:
        text = gamelogs.read(s.file)
        first = FAULT.search(text)
        for group in errorlog.parse(text) if first else ():
            for e in group.entries:
                if e.id in found:
                    found[e.id][1] += e.count
                    continue
                head = text.find(e.text.split("\n")[0][:200])
                m = FAULT.match(text, text.rfind("\n", 0, head) + 1) if head >= 0 else None
                sec = lambda m: int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
                at = s.start + (sec(m) - sec(first)) % 86400 if m else None
                file, line = next(iter(e.refs), ("", 0))
                found[e.id] = [playlog.played(g, at) if at else None, e.count, e.text.split("\n")[0][:300], file, line]
    return [tuple(x) for x in sorted(found.values(), key=lambda x: (not x[3], -x[1]))[:most]]


def newest(folder: Path) -> Path | None:
    """Der neueste Spielstand einer Partie. Ihr Ordner kann längst gelöscht sein."""
    try:
        return max(folder.glob("*.sav"), key=lambda p: p.stat().st_mtime, default=None)
    except OSError:
        return None


def ticks(top: float, most: int = 4) -> list[float]:
    """Glatte Werte von null bis über top."""
    step = 10 ** len(str(int(top)))
    for d in (50, 20, 10, 5, 4, 2, 1):
        if top / (step / d) <= most:
            step /= d
            break
    return [n * step for n in range(int(top / step) + 2)]


class Chart(tk.Canvas):
    """rows: [(Name, [(Jahr, Wert)])]. Die zweite Linie ist zusätzlich gestrichelt, Farbe allein unterscheidet sie nie."""

    def __init__(self, parent, app, high: int):
        super().__init__(parent, highlightthickness=0, borderwidth=0, height=high)
        self.app, self.rows, self.levels, self.marks, self.unit, self.at = app, [], [], [], "", None
        self.bind("<Configure>", lambda e: self.draw())
        self.bind("<Motion>", self._over)
        self.bind("<Leave>", lambda e: self.delete("hover"))

    def show(self, rows, levels=(), marks=(), unit: str = ""):
        self.rows, self.levels, self.marks, self.unit = [r for r in rows if r[1]], list(levels), list(marks), unit
        self.draw()

    def draw(self):
        p, s, w, h = self.app.pal, self.app.scale, self.winfo_width(), self.winfo_height()
        self.delete("all")
        self.configure(bg=p["field"])
        self.at = None
        small = ("Segoe UI", 9)
        if w < 80 or h < 60:
            return
        if not self.rows:
            self.create_text(w // 2, h // 2, text=tr("Dafür steht zu wenig im Log."), fill=p["muted"], font=("Segoe UI", 10), width=w - 40)
            return
        years = [y for _, r in self.rows for y, _ in r]
        a, b, top = min(years), max(years), max(v for _, r in self.rows for _, v in r)
        steps = ticks(top or 1)
        left = int(14 * s) + max(faces.wide(self, small, f"{int(v)}") for v in steps)
        right, over, low = int(16 * s), int((30 if len(self.rows) > 1 else 12) * s), h - int(24 * s)
        x = lambda y: left + (y - a) * (w - left - right) / max(1, b - a)
        y_ = lambda v: low - v * (low - over) / steps[-1]
        for v in steps:
            self.create_line(left, y_(v), w - right, y_(v), fill=p["border"])
            self.create_text(left - int(6 * s), y_(v), text=f"{int(v)}", anchor="e", fill=p["muted"], font=small)
        room = max(1, int((w - left - right) / (46 * s)))
        every = next((n for n in (1, 2, 5, 10, 20, 50, 100) if (b - a) / n <= room), 200)
        for y in range(a - a % -every, b + 1, every):
            self.create_text(x(y), low + int(12 * s), text=str(y), fill=p["muted"], font=small)
        for v in self.levels:                                # Stufen: vermutete Spielgeschwindigkeiten
            if v <= steps[-1]:
                self.create_line(left, y_(v), w - right, y_(v), fill=p["muted"], dash=(2, 4))
        for m in self.marks:
            self.create_line(x(m.year), over, x(m.year), low, fill=p["muted"], dash=(6, 3))
        for n, (name, r) in enumerate(self.rows[:2]):
            color, pts = p["warn" if n else "accent"], [c for y, v in r for c in (x(y), y_(v))]
            if len(r) > 1:
                self.create_line(*pts, fill=color, width=max(2, round(2 * s)), joinstyle="round", capstyle="round", **({"dash": (8, 4)} if n else {}))
            q = max(3, round((4 if len(r) < 2 else 2.5) * s))
            for k in range(0, len(pts), 2):
                if len(r) < 40 or k == len(pts) - 2:
                    self.create_oval(pts[k] - q, pts[k + 1] - q, pts[k] + q, pts[k + 1] + q, fill=color, outline=p["field"])
        if len(self.rows) > 1:                               # bei einer Linie sagt es die Überschrift
            at = left
            for n, (name, _) in enumerate(self.rows[:2]):
                self.create_line(at, over // 2, at + int(24 * s), over // 2, fill=p["warn" if n else "accent"], width=max(2, round(2 * s)), **({"dash": (8, 4)} if n else {}))
                text = name if len(name) <= 34 else name[:33] + "…"
                self.create_text(at + int(30 * s), over // 2, text=text, anchor="w", fill=p["fg"], font=small)
                at += int(56 * s) + faces.wide(self, small, text)
        self.at = (a, b, left, w - right, over, low)

    def _over(self, e):
        """Senkrechte Linie am nächsten Jahr und die Werte dazu."""
        self.delete("hover")
        if not self.at:
            return
        a, b, left, right, over, low = self.at
        y = max(a, min(b, a + round((e.x - left) * (b - a) / max(1, right - left))))
        got = [(name, v) for name, r in self.rows for yy, v in r if yy == y]
        if not got:
            return
        p, s = self.app.pal, self.app.scale
        x = left + (y - a) * (right - left) / max(1, b - a)
        self.create_line(x, over, x, low, fill=p["fg"], tags="hover")
        text = f"{y}: " + "  ·  ".join(f"{num(v, 0)} {self.unit}".strip() for _, v in got)
        wide, high = faces.wide(self, ("Segoe UI", 9), text) + int(12 * s), int(20 * s)
        at = min(max(left, x + int(8 * s)), right - wide)
        self.create_rectangle(at, over, at + wide, over + high, fill=p["bg"], outline=p["border"], tags="hover")
        self.create_text(at + int(6 * s), over + high // 2, text=text, anchor="w", fill=p["fg"], font=("Segoe UI", 9), tags="hover")


class Lane(tk.Canvas):
    """Jeder Ast eine Zeile tiefer, damit nichts übereinander liegt."""

    def __init__(self, parent, app):
        super().__init__(parent, highlightthickness=0, borderwidth=0, height=int(70 * app.scale))
        self.app, self.pieces, self.cases, self.spots, self.dots = app, [], [], [], []
        self.bind("<Configure>", lambda e: self.draw())
        self._tip = Tip(self, "")
        self.bind("<Motion>", self._over, add="+")

    def show(self, pieces: list[playlog.Piece], cases=()):
        """cases: [(Spieltag, Titel)], eigene Fälle aus diesen Sitzungen"""
        self.pieces, self.cases = pieces, list(cases)
        self.draw()

    def rows(self) -> list[list[playlog.Piece]]:
        out: list[list[playlog.Piece]] = []
        for p in self.pieces:
            if out and p.start > out[-1][-1].end - 1 and (p.valid or not out[-1][-1].valid or p.start == out[-1][-1].end + 1) and p.why != playlog.BACK:
                out[-1].append(p)
            else:
                out.append([p])
        return out[-6:]                                      # mehr Zeilen braucht niemand auf einmal, die neuesten zählen

    def draw(self):
        p, s, w = self.app.pal, self.app.scale, self.winfo_width()
        self.delete("all")
        self.configure(bg=p["bg"])
        self.spots, self.dots = [], []
        if not self.pieces or w < 80:
            return
        rows, bar, step = self.rows(), int(14 * s), int(19 * s)
        shown = [x for r in rows for x in r]
        a, b = min(x.start for x in shown), max(x.end for x in shown)
        high = len(rows) * step + int(20 * s)
        if int(self.cget("height")) != high:
            self.configure(height=high)
        x = lambda d: int(4 * s) + (d - a) * (w - int(8 * s)) / max(1, b - a)
        for n, r in enumerate(rows):
            for q in r:
                left, right, y = x(q.start), max(x(q.end), x(q.start) + 3), n * step
                self.create_rectangle(left, y, right, y + bar, fill=p["accent"] if q.valid else p["field"], outline=p["accent"] if q.valid else p["muted"], dash=() if q.valid else (3, 2))
                self.spots.append((left, y, right, y + bar, q))
        r, y = max(4, int(4 * s)), high - int(9 * s)
        for d, title in self.cases:                          # Fälle als Punkte auf der Achse
            if a <= d <= b:
                self.create_line(x(d), 0, x(d), y - r, fill=p["warn"], dash=(2, 3))
                self.create_oval(x(d) - r, y - r, x(d) + r, y + r, fill=p["warn"], outline=p["bg"])
                self.dots.append((x(d), y, title, d))
        for d, anchor in ((a, "w"), (b, "e")):
            self.create_text(x(d), high - int(9 * s), text=playlog.date(d), anchor=anchor, fill=p["muted"], font=("Segoe UI", 9))

    def _over(self, e):
        q = next((q for a, b, c, d, q in self.spots if a - 2 <= e.x <= c + 2 and b <= e.y <= d), None)
        near = [f"{playlog.date(d)}: {title}" for x, y, title, d in self.dots if abs(e.x - x) < 10 and abs(e.y - y) < 12]
        text = "\n".join(near[:6]) if near else "" if not q else f"{playlog.date(q.start)} – {playlog.date(q.end)}, " + tr("gilt" if q.valid else "Abstecher in einen alten Spielstand" if q.trip else "verworfen") + time.strftime(". %d.%m.%Y %H:%M", time.localtime(q.at))
        if text != self._tip.text:
            self._tip.hide()
            self._tip.text = text
            if text:
                self._tip._wait()


class Window(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app, self.store = app, gamelogs.Store(app.app_dir / gamelogs.FOLDER)
        self.kept: dict[tuple, Facts | None] = {}
        self.want = 0
        self.sessions: dict[str, list[gamelogs.Session]] = {}
        s = app.scale
        self.title("Partien")
        places.remember(app, self, "play", (int(1180 * s), int(760 * s)))
        self.minsize(int(720 * s), int(520 * s))
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(10, 0))
        ttk.Button(low, text="Schließen", command=self.destroy).pack(side="right")
        self.btn_english = tip(ttk.Button(low, text="📋 Kurz auf Englisch", command=self.copy), "Kopiert eine kurze Zusammenfassung für die Entwickler. Namen von Spielern stehen nicht darin.")
        self.btn_english.pack(side="left")
        self.btn_case = tip(ttk.Button(low, text="→ Fall anlegen", command=self.to_case), "Beginnt einen neuen Fall mit diesen Zahlen. Gesendet wird nichts.")
        self.btn_case.pack(side="left", padx=6)
        self.bar = ttk.Frame(low)                            # hier kommt der Log-Analyzer dazu
        self.bar.pack(side="left")
        self.btn_view = tip(ttk.Button(self.bar, text="📊 Im Log-Analyzer öffnen", style="Accent.TButton", command=self.analyzer), "Öffnet Grinsels Log-Analyzer im Browser, mit den Logs dieser Partie schon geladen. Es bleibt alles auf deinem PC.")
        self.btn_view.pack(side="left")
        self.var_all = tk.BooleanVar(self, False)
        tip(ttk.Checkbutton(self.bar, text="mit verworfenen Jahren", variable=self.var_all), "Sonst zeigt der Log-Analyzer nur, was am Ende gilt. Verworfene Jahre brächten seine Kurven durcheinander.").pack(side="left", padx=8)
        self.lbl_low = app._wrapped(ttk.Label(low, style="Muted.TLabel"))
        self.lbl_low.pack(side="left", fill="x", expand=True, padx=8)
        left = ttk.Frame(f)
        left.pack(side="left", fill="y", padx=(0, 12))
        bar = ttk.Frame(left)
        bar.pack(side="bottom", fill="x", pady=(6, 0))
        tip(ttk.Button(bar, text="⚙ Spiel-Logs …", style="Small.TButton", command=lambda: app.show_settings("logs")), "Ob und wo gesichert wird, wie viel Platz es braucht, und alte Sicherungen einlesen.").pack(side="left")
        self.btn_economy = tip(ttk.Button(bar, text="📈 Wirtschaft …", style="Small.TButton", command=app.show_economy), "Zeigt aus den Spielständen einer Partie, wie sich Einkommen, Flotten, Handel und Untertanen der Spieler entwickeln.")
        self.btn_economy.pack(side="left", padx=(6, 0))
        self.btn_measure = tip(ttk.Button(bar, text="⏱ Messlauf …", style="Small.TButton", command=lambda: measurewin.Window(app, self)), "Vergleicht zwei Fassungen der Mod mit demselben Spielstand und führt dich Schritt für Schritt durch.")
        if app.expert:
            self.btn_measure.pack(side="left", padx=(6, 0))
        self.btn_name = tip(ttk.Button(bar, text="Zuordnen …", style="Small.TButton", command=self.assign), "Legt die Logs ohne Spielstand in den Ordner einer Partie.")
        self.btn_name.pack(side="left", padx=6)
        self.tree = app._tree(left, (("name", "Partie", 190, True), ("last", "Zuletzt", 95, False), ("size", "Größe", 80, False)), name="plays", wide=False)
        self.tree.configure(selectmode="browse")
        self.tree.log_ids = True                             # Namen von Partien gehören nicht ins Protokoll
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.pick())
        self.roll = flow.Scroll(f, s, (0, 0, int(16 * s), 0))
        self.roll.pack(side="left", fill="both", expand=True)
        r = self.right = self.roll.body
        self.lbl_name = app._wrapped(ttk.Label(r, style="Title.TLabel"))
        self.lbl_name.pack(fill="x")
        self.lbl_told = app._wrapped(ttk.Label(r))
        self.lbl_told.pack(fill="x", pady=(2, 6))
        box = ttk.Frame(r)
        box.pack(fill="x", pady=(0, 6))
        self.btn_settings = tip(ttk.Button(box, text="⚙ Einstellungen …", style="Small.TButton", command=self.show_settings, state="disabled"), "Zeigt alle Einstellungen dieser Partie aus ihrem neuesten Spielstand.")
        self.btn_settings.pack(side="right", anchor="n", padx=(8, 0))
        self.lbl_settings = app._wrapped(ttk.Label(box, style="Muted.TLabel"))
        self.lbl_settings.pack(side="left", fill="x", expand=True)
        self.lane = Lane(r, app)
        self.lane.pack(fill="x")
        self.row_ask = ttk.Frame(r)
        self.lbl_ask = app._wrapped(ttk.Label(self.row_ask))
        self.lbl_ask.pack(fill="x")
        ways = ttk.Frame(self.row_ask)
        ways.pack(anchor="w", pady=(4, 0))
        tip(ttk.Button(ways, text="Der ältere Stand gilt", command=lambda: self.decide(True)), "Die Jahre danach zählen dann nicht mehr mit.").pack(side="left")
        tip(ttk.Button(ways, text="Es war nur ein Blick", command=lambda: self.decide(False)), "Die Partie geht dort weiter, wo sie vorher war.").pack(side="left", padx=6)
        head = self.head = ttk.Frame(r)
        head.pack(fill="x", pady=(10, 4))
        ttk.Label(head, text="Zeigen:").pack(side="left")
        self.what = tip(ttk.Combobox(head, state="readonly", width=24, values=[tr(x) for x in WHAT]), "Was die Kurve zeigt, je Spieljahr ein Wert.")
        self.what.current(0)
        self.what.pack(side="left", padx=(4, 14))
        ttk.Label(head, text="Vergleichen mit:").pack(side="left")
        self.other = tip(ttk.Combobox(head, state="readonly", width=30), "Legt eine zweite Partie daneben, über dieselben Spieljahre.")
        self.other.log_value = lambda: f"Nr. {self.other.current()}"
        self.other.pack(side="left", padx=4)
        for c in (self.what, self.other):
            c.bind("<<ComboboxSelected>>", lambda e: self.pick())
        flow.Wrap(head, s)
        self.chart = Chart(r, app, int(240 * s))
        self.chart.pack(fill="x")
        self.lbl_marks = app._wrapped(ttk.Label(r))
        self.lbl_marks.pack(fill="x", pady=(6, 0))
        app._wrapped(ttk.Label(r, text=tempo.LIMITS, style="Muted.TLabel")).pack(fill="x", pady=(4, 8))
        self.errors = app._tree(self._part(r, "Meldungen im error.log"), (("date", "Spieldatum", 110, False), ("n", "Anzahl", 75, False), ("text", "Meldung", 420, True), ("at", "Datei : Zeile", 260, True)), name="play-errors", left=("date",))
        self.errors.configure(height=6)
        self.errors.table.extra = self.error_menu
        self.errors.bind("<Double-1>", lambda e: (row := self.errors.identify_row(e.y)) and self.place(row), add="+")
        self.years = app._tree(self._part(r, "Zahlen je Jahr"), (("year", "Jahr", 70, False), ("sec", "Sekunden", 95, False), ("over", "Über der Stufe", 130, False), ("still", "Stillstand", 110, False), ("pops", POPS, 110, False), ("planets", PLANETS, 95, False), ("empires", EMPIRES, 85, False)), name="play-years")
        self.years.configure(height=6)
        self.writers = app._tree(self._part(r, "Was schreibt am meisten ins Log?"), (("file", "Datei", 380, True), ("n", "Zeilen", 100, False), ("at", "vor allem Zeile", 130, False)), name="play-writers")
        self.writers.configure(height=6)
        app._wrapped(ttk.Label(r, text="Viele Zeilen heißen nicht, dass das Skript viel Rechenzeit braucht. Es ist nur ein Hinweis, wo man nachsehen kann.", style="Muted.TLabel")).pack(fill="x", pady=(4, 0))
        ttk.Label(r, text="Messung des Spiels selbst", style="Head.TLabel").pack(anchor="w", pady=(8, 2))
        self.lbl_profile = app._wrapped(ttk.Label(r, text=measure.HOW, style="Muted.TLabel"))
        self.lbl_profile.pack(fill="x")
        self.txt = app._textbox(r, height=12)
        self.txt.configure(wrap="none")
        self.txt.bind("<Destroy>", lambda e: self.txt in app.texts and app.texts.remove(self.txt))
        self.bind("<Escape>", lambda e: self.destroy())
        self.bind("<<ThemeChanged>>", lambda e: e.widget is self and self.pick(), add="+")
        app.apply_theme()
        self.fill()

    @staticmethod
    def _part(parent, title: str) -> ttk.Frame:
        ttk.Label(parent, text=title, style="Head.TLabel").pack(anchor="w", pady=(8, 2))
        box = ttk.Frame(parent)
        box.pack(fill="x")
        return box

    # ---------- Laden ----------
    def fill(self):
        chosen = self.name
        self.sessions = {}
        for x in self.store.sessions():
            self.sessions.setdefault(x.game, []).append(x)
        t = self.tree
        t.delete(*t.get_children())
        self.names = list(self.sessions)
        for n, name in enumerate(self.names):
            rows = self.sessions[name]
            t.insert("", "end", iid=str(n), values=(tr(name) if name == gamelogs.NONE else name, time.strftime("%d.%m.%Y", time.localtime(rows[0].start)), logpanel.show_size(sum(x.size for x in rows))))
        self.other.configure(values=[tr("nichts"), *self.names])
        self.other.current(0)
        if self.names:
            t.selection_set(str(self.names.index(chosen) if chosen in self.names else 0))
        else:
            self.lbl_name.configure(text="Noch keine Partie gesichert.")
            self.lbl_told.configure(text="Spiel einmal mit offenem Werkzeug. Nach dem Beenden von Stellaris steht die Partie hier. Alte Sicherungen liest du unter „⚙ Spiel-Logs …“ ein.")
        self.look(None)

    @property
    def name(self) -> str:
        n = next(iter(self.tree.selection()), "")
        return self.names[int(n)] if n and int(n) < len(self.names) else ""

    @property
    def chosen(self) -> dict[str, bool]:
        got = self.app.cfg.get(CHOICE)
        return {k: v for k, v in got.items() if isinstance(v, bool)} if isinstance(got, dict) else {}

    def key(self, name: str) -> tuple:
        return name, tuple((s.file.name, s.size) for s in self.sessions[name]), tuple(sorted(self.chosen.items()))

    def pick(self):
        """Rechnen, wenn es noch nicht geschehen ist, neben dem Fenster."""
        if not self.name:
            return
        n = self.other.current()
        names = [self.name, *([self.names[n - 1]] if n > 0 and self.names[n - 1] != self.name else [])]
        self.want += 1
        want, app, chosen = self.want, self.app, self.chosen
        todo = [(self.key(x), self.sessions[x]) for x in names if self.key(x) not in self.kept]
        if not todo:
            self.show([self.kept[self.key(x)] for x in names], names)
            return
        self.lbl_told.configure(text="Lese die Logs …")
        mod, game = galaxywin.roots(app)
        saves = {self.key(x): app.save_root / x for x in names if x != gamelogs.NONE}

        def work():
            got = {}
            for key, rows in todo:
                try:
                    got[key] = gather(rows, chosen)
                except (OSError, EOFError, ValueError):      # unvollständig oder gerade gelöscht
                    got[key] = None
                if got[key] and key in saves and (p := newest(saves[key])):
                    got[key].settings = galaxy.line(galaxy.of(p, mod, game))
            app.q.put(("callback", lambda: self.winfo_exists() and (self.kept.update(got), want == self.want and self.show([self.kept[self.key(x)] for x in names], names))))
        threading.Thread(target=work, daemon=True).start()

    # ---------- Zeigen ----------
    def show(self, facts: list[Facts | None], names: list[str]):
        a, b = facts[0], facts[1] if len(facts) > 1 else None
        self.lbl_name.configure(text=tr(names[0]) if names[0] == gamelogs.NONE else names[0])
        self.look(a)
        self.btn_settings.configure(state="normal" if a and a.settings else "disabled")
        self.lbl_settings.configure(text=tr("Einstellungen") + ": " + a.settings if a and a.settings else "")
        if not a:
            self.lbl_told.configure(text="In diesen Logs steht nichts aus einer Partie.")
            self.lane.show([], [])
            self.chart.show([])
            return
        hours = sum(p.until - p.at for p in a.story.pieces) / 3600
        self.lbl_told.configure(text="\n".join(x for x in (playlog.told(a.story) + ".", " · ".join(x for x in (a.story.version, a.mod and f"Mod {a.mod}", a.map, tr(f"{num(hours)} Stunden gespielt")) if x),
                                                           tr(f"In denselben Logs stecken noch {a.more} andere Partien.") if a.more else "") if x))
        self.lane.show(a.story.pieces, self.cases(a))
        if a.story.ask:
            q = next((p for p in a.story.pieces if p.key == a.story.ask), a.story.pieces[-1])
            self.lbl_ask.configure(text=f"Zuletzt wurde kurz der Stand {playlog.date(q.start)} geladen. Geht die Partie dort weiter, oder war es nur ein Blick?")
            self.row_ask.pack(fill="x", pady=(4, 0), before=self.head)
        else:
            self.row_ask.pack_forget()
        what = WHAT[max(0, self.what.current())]
        self.chart.show([(n, f.series(what)) for n, f in zip(names, facts) if f], [x * 12 for x in a.tempo.levels] if what == SEC else [], a.tempo.marks if what == SEC and not b else [], "s" if what in (SEC, NEWYEAR, FIRSTS) else "")
        self.lbl_marks.configure(text=self.told(a, b, names, what))
        self.table(a)

    def told(self, a: Facts, b: Facts | None, names: list[str], what: str) -> str:
        if what in (NEWYEAR, FIRSTS):
            return tr("So lange stand das Log an diesem Tag. STNH schreibt am 1. Januar seine Testausgaben, das trägt vermutlich dazu bei. Wie viel, zeigt nur ein Vergleich mit und ohne sie.")
        if what != SEC:
            return "" if a.counts else tr(LOGGING)
        if b:
            v = tempo.versus(a.tempo, b.tempo, a.about, b.about)
            if not v.rows:
                return tr("Diese beiden Partien haben keine Spieljahre gemeinsam.")
            k, end = round((v.factor - 1) * 100), round((v.late - 1) * 100)
            n, other = len(v.rows), names[1]
            differ = [tr("Einstellungen") if x == "Settings" else x for x in v.differ]
            return " ".join((tr(f"{n} gemeinsame Jahre: Kein Unterschied zu „{other}“, der ins Gewicht fällt.") if abs(k) <= 5 else tr(f"{n} gemeinsame Jahre: „{other}“ braucht {k} % länger.") if k > 0 else tr(f"{n} gemeinsame Jahre: „{other}“ braucht {-k} % weniger Zeit."),
                             tr(f"In den letzten zehn davon sind es {end} % mehr.") if end - k > 10 else tr(f"In den letzten zehn davon sind es {-end} % weniger.") if k - end > 10 else "",
                             tr(f"Achtung: Es unterscheidet sich mehr als eins davon ({', '.join(differ)}). Woran es liegt, lässt sich so nicht sagen.") if len(v.differ) > 1 else tr(f"Unterschied: {differ[0]}.") if v.differ else "")).strip()
        slow = tempo.drift(a.tempo.years)
        out = [tempo.said(m) for m in a.tempo.marks[:4]] or ([tr(f"Es wird nach und nach langsamer: Ab {slow[0]} dauert ein Jahr mehr als anderthalbmal so lange wie in der schnellsten Zeit, am Ende {num(slow[1])}-mal so lange.")] if slow else []) or ([tr("Kein Jahr fällt deutlich aus der Reihe.")] if a.tempo.years else [])
        if a.tempo.levels and a.tempo.years:
            out.append(tr("Gestrichelt: vermutete Spielgeschwindigkeiten."))
        if (y := [x[1] for x in a.spikes.get("year", [])]) and max(y) >= 3:
            out.append(tr(f"Am 1. Januar stand das Log bis zu {max(y)} Sekunden."))
        return " ".join(out)

    # ---------- Was das Werkzeug dazu weiß ----------
    def cases(self, a: Facts) -> list[tuple[int, str]]:
        """Eigene Fälle, die beim Spielen dieser Partie angelegt wurden. Ihre Kennung nennt die Zeit, daraus folgt das Spieldatum."""
        out = []
        for c in self.app.known_cases:
            try:
                at = time.mktime(time.strptime(c.id[:17], "%Y-%m-%d_%H%M%S"))
            except ValueError:
                continue
            if (d := playlog.played(a.story, at)) is not None:
                out.append((d, c.title))
        return out

    def error_menu(self, m: tk.Menu, row: str):
        file, line, _ = self.places[int(row)]
        if file:
            m.add_command(label=tr("Stelle zeigen"), command=lambda: self.place(row))
            m.add_command(label=tr(self.app.COMPARE), command=lambda: self.app.compare_at(file.split("/")[-1], (), (file,), parent=self))
            m.add_separator()

    def place(self, row: str):
        file, line, _ = self.places[int(row)]
        if file:
            self.app.show_place(file, line)
            self.app.lift()

    def analyzer(self):
        """Eine Partie, oder zwei nebeneinander, wenn oben eine zum Vergleichen gewählt ist."""
        n, app = self.other.current(), self.app
        names = [self.name, *([self.names[n - 1]] if n > 0 and self.names[n - 1] != self.name else [])]
        todo = [(x, self.kept.get(self.key(x)), [s for s in self.sessions[x] if s.kind == "game"]) for x in names]
        everything = bool(self.var_all.get())
        self.btn_view.configure(state="disabled")
        self.lbl_low.configure(text="Bereite die Logs vor …")

        def work():
            try:
                logs = []
                for name, facts, rows in todo:
                    parts = [(s, gamelogs.data(s.file)) for s in sorted(rows, key=lambda s: s.start)]
                    logs.append((name, b"".join(d if everything or not facts else playlog.only_valid(d, s.start, s.file.name, facts.story) for s, d in parts)))
                page, why = analyzerview.build(self.store.folder, logs), ""
            except (OSError, EOFError, ValueError) as exc:
                page, why = None, f"Das ging nicht: {exc}"
            app.q.put(("callback", lambda: self.winfo_exists() and self.ready(page, why)))
        threading.Thread(target=work, daemon=True).start()

    def ready(self, page, why: str):
        self.btn_view.configure(state="normal")
        self.lbl_low.configure(text=why)
        if page:
            analyzerview.show(page)

    def show_settings(self):
        if self.name and self.name != gamelogs.NONE and (p := newest(self.app.save_root / self.name)):
            galaxywin.Window(self.app, self, p)

    def table(self, a: Facts):
        self.places = []
        self.app._set_text(self.txt, a.profile)
        self.txt.master.pack(fill="x", pady=(4, 0)) if a.profile else self.txt.master.pack_forget()
        e = self.errors
        e.delete(*e.get_children())
        for d, count, text, file, line in a.errors:
            e.insert("", "end", iid=str(len(self.places)), values=(playlog.date(d) if d is not None else "–", count, text, f"{file} : {line}" if file and line else file))
            self.places.append((file, line, text))
        t, w = self.years, self.writers
        t.delete(*t.get_children())
        by = {y.year: y for y in a.tempo.years}
        for n in sorted(by.keys() | a.counts.keys()):
            y, c = by.get(n), a.counts.get(n, {})
            t.insert("", "end", iid=str(n), values=(n, num(y.sec, 0) if y else "", f"{round(y.over * 100)} %" if y and y.level else "", f"{round(y.still / 60)} min" if y and y.still >= 60 else "", *(num(c[k], 0) if c.get(k) else "" for k in ("pops", "planets", "empires"))))
        w.delete(*w.get_children())
        for n, (f, lines, at) in enumerate(a.writers):
            w.insert("", "end", iid=str(n), values=(f, num(lines, 0), at))

    def look(self, a: Facts | None):
        on = "normal" if a and a.tempo.years else "disabled"
        self.btn_view.configure(state="normal" if a else "disabled")
        for b in (self.btn_english, self.btn_case):
            b.configure(state=on)
        self.btn_name.configure(state="normal" if self.name == gamelogs.NONE else "disabled")

    # ---------- Bedienen ----------
    def decide(self, holds: bool):
        a = self.kept.get(self.key(self.name))
        if a and a.story.ask:
            self.app.set_option(CHOICE, self.chosen | {a.story.ask: holds})
            self.pick()

    def assign(self):
        name = simpledialog.askstring("Zuordnen", "Zu welcher Partie gehören diese Logs? Name des Ordners:", parent=self)
        if name and name.strip():
            self.store.move(self.sessions[gamelogs.NONE], name.strip())
            self.fill()

    def english(self) -> str:
        a = self.kept.get(self.key(self.name))
        return tempo.english("Performance from game.log", a.tempo, a.about) if a else ""

    def copy(self):
        if text := self.english():
            self.app.copy_str(text)
            self.lbl_low.configure(text="Kopiert.")

    def to_case(self):
        app = self.app
        if app.locked:
            app.hindered()
            return
        text = self.english()
        app.new_case()
        app._set_text(app.txt_desc, text)
        app.main.select(app.page_bug)
        app.lift()
