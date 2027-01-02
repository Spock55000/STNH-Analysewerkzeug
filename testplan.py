"""
Testplan: Was ist in diesem Durchgang noch zu prüfen? Eigenes Fenster, zum Beispiel für einen Touchscreen neben dem Spiel.

  parse / merge   Textliste einlesen („[ ] 1.2 Handel“, darunter eingerückt die Beschreibung), Stand und Notizen bleiben dabei erhalten
  Plan            die Punkte in testplan.json, jede Änderung wird sofort gespeichert
  draft           Entwurf aus einem Punkt mit Fehler
  guess           Reich, um das es in einer Liste geht
  linked          ein schon gemeldeter Fall, den der Punkt nachprüft: „passt“ und „Fehler“ werden dann zu einem Nachtest (retested.py)
  planlists       welcher Punkt in welcher Liste steht, der Ordner für Testdateien und „Meine Listen“
  Window          Liste nach Reich, darunter Schritte, was richtig wäre, Notiz und große Knöpfe
"""
from __future__ import annotations

import json
import re
import subprocess
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk

import caseflow
import cases as cs
import faces
import flow
import followup
import newgame
import panes
import planlists
import pool
import report as rp
import retested
import touch
import winhelp
from lang import tr
import places
from tips import tip

OPEN, OK, BUG, SKIP, LATER = "offen", "ok", "fehler", "nicht", "später"
STATES = {OPEN: "offen", OK: "✓ in Ordnung", BUG: "✗ Fehler", SKIP: "– nicht prüfbar", LATER: "⏳ später"}
TODO = (OPEN, LATER)
NO_EMPIRE = "Ohne Reich"
FIELDS = ("no", "title", "empire", "steps", "expect", "wrong")
MORE = ("head", "note", "when", "case", "made", "id", "plan", "linked", "was", "turned", "since", "said", "pooled", "list", "before")      # linked: Kennung des Falls. Danach, was dieser Punkt dort geändert hat: Status vorher und neu, Version des Nachtests davor, Kennung des Nachtests. pooled: so ging das Ergebnis zuletzt in den Testpool. list: Kennung seiner Liste. before: aus der Zeit vor den Listen, zieht mit seiner Datei um
CASE_ID = re.compile(r"\d{4}-\d\d-\d\d_\d{6}")

POINT = re.compile(r"\s*[-*•]?\s*\[([ xX])\]\s*(.*)")
NUMBER = re.compile(r"((?:[A-Za-z]{1,2})?\d+(?:\.\d+)*[a-z]?)[.):]?\s+(.+)")
KEY = re.compile(r"(Richtig(?: wäre)?|Erwartet|Expected|Fehler(?: wäre)?|Falsch(?: wäre)?|Wrong|Reich|Empire|Notiz|Note|Fall|Case)\s*:\s*(.*)", re.I)
KEYS = {"richtig": "expect", "erwartet": "expect", "expected": "expect", "fehler": "wrong", "falsch": "wrong", "wrong": "wrong", "reich": "empire", "empire": "empire", "notiz": "note", "note": "note", "fall": "linked", "case": "linked"}
WRONG = re.compile(r"^\s*(?:Fehler|Falsch)(?: wäre)?\s*:\s*", re.I | re.M)
RULE = re.compile(r"[=\-_*~#\s]*")
EMPIRES = re.compile(r"(?<!\w)(Undine|Borg|Föderation|Federation|Klingon\w*|Romulan\w*|Cardassia\w*|Dominion|Ferengi|Bajor\w*|Breen|Tholian\w*|Gorn|Andoria\w*|"
                     r"Vulkani\w*|Vulcan\w*|Tellarit\w*|Trill|Hirogen|Krenim|Vidiia\w*|Kazon|Voth|Talaxia\w*|Haakonia\w*|Suliban|Xindi|Terran\w*|Orion\w*|Nausicaa\w*|"
                     r"Tzenkethi|Talaria\w*|Sheliak|Son'a|Remaner|Reman\w*)(?!\w)", re.I)


# --------------------------------------------------------------------------
# Textliste
# --------------------------------------------------------------------------

def parse(text: str) -> tuple[list[dict], dict[str, str]]:
    """(Punkte, Text je Überschrift). Überschrift ist die letzte Zeile vor einem Punkt, die nicht eingerückt ist. Was sonst dazwischen steht,
    bleibt als Text bei ihr."""
    points, notes, head, loose, now, key = [], {}, "", [], None, ""

    def close():
        """Freie Zeilen seit dem letzten Punkt: Überschrift und Text."""
        nonlocal head, loose
        lines = [x for x in loose if x.strip()]
        if lines:
            clean = lambda x: x.strip().strip("#=*").strip().rstrip(":")
            head = clean(next((x for x in reversed(lines) if _loud(x)), lines[-1]))
            rest = "\n".join(x.rstrip() for x in lines if clean(x) != head)
            notes[head] = "\n".join(x for x in (notes.get(head, ""), rest) if x)
        loose = []
    for raw in text.replace("\t", "    ").splitlines():
        line = raw.strip()
        if m := POINT.fullmatch(line):
            close()
            n = NUMBER.fullmatch(m.group(2).strip())
            now = {"no": n.group(1) if n else "", "title": n.group(2).strip() if n else m.group(2).strip(), "empire": "", "head": head, "steps": "", "expect": "",
                   "wrong": "", "note": "", "linked": "", "state": OPEN if m.group(1) == " " else OK}
            points.append(now)
            key = "steps"
        elif now is not None and line and raw[0] == " ":
            k = KEY.fullmatch(line)
            if k and KEYS[k.group(1).split()[0].lower()] == "linked":
                if CASE_ID.fullmatch(k.group(2).strip()):    # nur eine Kennung, nie ein Pfad. Alles andere bleibt Text
                    now["linked"], key = k.group(2).strip(), "steps"
                    continue
                k = None
            if k:
                key = KEYS[k.group(1).split()[0].lower()]
                line = k.group(2)
            if key == "empire":
                now["empire"], key = line, "steps"
            else:
                now[key] = f"{now[key]}\n{line}".strip()
        elif not line:
            key = "steps" if now else key                    # nach einer Leerzeile gehört Eingerücktes wieder zur Beschreibung
        elif not RULE.fullmatch(line):
            now = None
            loose.append(raw)
    close()
    return points, {h: t for h, t in notes.items() if t or not any(p["head"] == h for p in points)}


def _loud(line: str) -> bool:
    """Sieht die Zeile nach einer Überschrift aus?"""
    s = line.strip()
    return s.startswith(("#", "=")) or s.endswith(":") or (s.isupper() and len(s) > 3)


def guess(points: list[dict], texts: dict[str, str], name: str = "") -> str:
    """Reich, um das es in der Liste geht, nur als Vorschlag. Dateiname und Überschriften zählen mehr als das, was in den Schritten vorkommt."""
    own = [p["empire"] for p in points if p["empire"]]
    if own:
        return max(dict.fromkeys(own), key=own.count)
    votes: dict[str, int] = {}
    heads = {p["head"] for p in points} | set(texts)
    for text, weight in ((name.replace("_", " "), 20), ("\n".join((*sorted(heads), *texts.values())), 5), ("\n".join(f"{p['title']}\n{p['steps']}" for p in points), 1)):
        for word in EMPIRES.findall(text):
            word = word[0].upper() + word[1:].lower()
            votes[word] = votes.get(word, 0) + weight
    return max(votes, key=votes.get, default="")


def read_text(path: Path) -> str:
    raw = Path(path).read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:                                # älterer Editor
        return raw.decode("cp1252", "replace")


# --------------------------------------------------------------------------
# Punkte
# --------------------------------------------------------------------------

class Plan(planlists.Lists):
    def __init__(self, file: Path):
        self.file = Path(file)
        self.points: list[dict] = []
        self.lists: list[dict] = []                          # siehe planlists.Lists
        self.broken = ""
        self._old = b""                                      # Datei von früher, noch ohne Listen. Vor dem ersten Speichern kommt sie zur Seite
        if self.file.is_file():
            try:
                raw_file = self.file.read_bytes()
                d = json.loads(raw_file.decode("utf-8"))
                self.points = [{k: str(p.get(k) or "") for k in (*FIELDS, *MORE, "state")} for p in d["points"]]
                for p, raw in zip(self.points, d["points"]):
                    if "wrong" not in raw and (m := WRONG.search(p["expect"])):      # bis 1.51.1 stand „Fehler: …“ mit unter „Richtig wäre“
                        p["expect"], p["wrong"] = p["expect"][:m.start()].strip(), p["expect"][m.end():].strip()
                if "lists" in d:
                    self.lists = [{k: str(x.get(k) or "") for k in ("id", "name", "kind", "key", "mark")} | {"on": bool(x.get("on")), "texts": {str(k): str(v) for k, v in (x.get("texts") or {}).items()}} for x in d["lists"]]
                    self.lists = [x for x in self.lists if x["id"] and x["kind"] in planlists.KINDS]
                    for p in self.points:
                        if not self.of(p):                   # von Hand geändert: kein Punkt ohne Liste, sonst sähe ihn niemand
                            p["list"] = self.home(p)["id"]
                else:
                    self.sort_out({str(k): str(v) for k, v in d.get("texts", {}).items()})
                    self._old = raw_file if self.lists else b""
            except (OSError, ValueError, KeyError, TypeError, AttributeError):
                keep = self.file.with_name(f"testplan_defekt_{time.strftime('%Y%m%d_%H%M%S')}.json")
                try:                                         # nie überschreiben, was sich nicht lesen ließ
                    self.file.replace(keep)
                except OSError:
                    keep = self.file
                self.broken = keep.name
                self.points, self.lists = [], []
        for p in self.points:
            p["state"] = p["state"] if p["state"] in STATES else OPEN
        self._number()

    def _number(self):
        used = [int(p["id"]) for p in self.points if p.get("id", "").isdigit()]
        n = max(used, default=0)
        for p in self.points:
            if not p.get("id"):
                n += 1
                p["id"] = str(n)

    @property
    def texts(self) -> dict[str, str]:
        """Überschrift -> Text, der zu keinem Punkt gehört."""
        return {h: t for x in self.lists for h, t in x["texts"].items()}

    def data(self) -> dict:
        return {"points": self.points, "lists": self.lists}

    def save(self):
        if self._old:
            keep = planlists.unused(self.file.with_name(f"testplan_vor_listen_{time.strftime('%Y%m%d_%H%M%S')}.json"))
            keep.write_bytes(self._old)                      # misslingt das, wird auch nichts umgestellt
            self._old = b""
        self.tidy()
        caseflow.write(self.file, self.data())

    def keep(self) -> str:
        """Sicherung daneben. Ergebnis: Name dieser Datei."""
        to = planlists.unused(self.file.with_name(f"testplan_{time.strftime('%Y%m%d_%H%M%S')}.json"))
        caseflow.write(to, self.data())
        return to.name

    def get(self, pid: str) -> dict | None:
        return next((p for p in self.points if p["id"] == pid), None)

    def add(self, **fields) -> dict:
        p = {k: "" for k in (*FIELDS, *MORE)} | {"state": OPEN} | fields
        self.points.append(p)
        if not self.of(p):
            p["list"] = self.home(p)["id"]
        self._number()
        return p

    def merge(self, points: list[dict], texts: dict[str, str], into: dict | None = None) -> tuple[int, int]:
        """(neu, geändert). Derselbe Punkt (Liste, Nummer und Titel) behält Stand und Notiz, nichts wird gelöscht. Eine andere Liste bleibt unberührt, auch wenn in
        beiden „1.1 Handel“ steht. into: die Liste, sonst die eines Plans der Entwickler oder „Eigene Punkte“."""
        name = lambda p: (p["no"].lower(), p["title"].lower())
        have, before, new, changed, heads = {}, {}, 0, 0, {}
        for p in self.points:
            have.setdefault((p["list"], *name(p)), p)
            if p["before"]:
                before.setdefault(name(p), p)
        for p in points:
            home = into or self.home(p)
            heads.setdefault(p.get("head", ""), home)
            old = have.get((home["id"], *name(p)))
            if not old and home["kind"] == planlists.FILE and (old := before.pop(name(p), None)):      # er kam früher aus dieser Datei
                old["list"], old["before"] = home["id"], ""
                have[home["id"], *name(p)] = old
            if not old:
                have[home["id"], *name(p)] = self.add(**p | {"list": home["id"]})
                new += 1
                continue
            fresh = {k: p[k] for k in ("empire", "head", "steps", "expect", "wrong", "linked") if p.get(k)}
            if any(old[k] != v for k, v in fresh.items()):
                old.update(fresh)
                changed += 1
        for head, text in texts.items():
            (into or heads.get(head) or self.make(planlists.OWN))["texts"][head] = text
        for x in self.lists:                                 # was mit umgezogen ist, steht nicht zweimal da
            if x["kind"] == planlists.OLD and into and not self.inside(x):
                x["texts"] = {h: t for h, t in x["texts"].items() if h not in into["texts"]}
        self.save()
        return new, changed

    @staticmethod
    def group(p: dict) -> str:
        """Name der Gruppe: Reich und Überschrift. Steht das Reich schon in der Überschrift, genügt sie."""
        a, b = p["empire"], p["head"]
        return f"{a} · {b}" if a and b and a.lower() not in b.lower() else b or a or NO_EMPIRE

    def parts(self) -> list[tuple[str, list[dict], str]]:
        """(Name, Punkte, freier Text) je Gruppe der angehakten Listen: nach Reich, darin nach Überschrift, in der Reihenfolge der Liste. „Ohne Reich“ steht am Ende."""
        rows, shown = [], self.shown()
        for x in shown:
            points, out = self.inside(x), {}
            empires = list(dict.fromkeys(p["empire"] or p["head"] for p in points))
            for p in sorted(points, key=lambda p: empires.index(p["empire"] or p["head"])):
                out.setdefault(self.group(p), []).append(p)
            used = {p["head"] for p in points}
            out |= {t: [] for t in x["texts"] if t not in used and t not in out}
            for name, ps in sorted(out.items(), key=lambda g: g[0] == NO_EMPIRE):
                text = x["texts"].get(ps[0]["head"] if ps else name, "")
                rows.append((self.titled(x, name, ps) if len(shown) > 1 else name, ps, text))
        return rows

    @staticmethod
    def titled(x: dict, group: str, points: list[dict]) -> str:
        """Bei mehreren Listen steht ihr Name davor. Ein Plan und ein Vergleich nennen ihn schon in der Überschrift."""
        name = tr(x["name"])
        if x["kind"] in (planlists.PLAN, planlists.NEWS) and points:
            return f"{name} · {points[0]['empire']}" if points[0]["empire"] else name
        if points and points[0]["empire"] and points[0]["empire"].lower() in name.lower():      # „Undine Beta · Handel“ statt „Undine Beta · Undine · Handel“
            group = points[0]["head"] or NO_EMPIRE
        return name if group == NO_EMPIRE else f"{name} · {group}"

    def groups(self) -> list[tuple[str, list[dict]]]:
        return [(name, points) for name, points, _ in self.parts()]

    def text(self, group: str) -> str:
        """Freier Text zu einer Gruppe."""
        return next((text for name, _, text in self.parts() if name == group), "")

    def set_empire(self, old: str, new: str, points: list[dict] | None = None) -> int:
        """Alle Punkte mit diesem Reich (leer = ohne) umstellen. points: nur diese, sonst die der angehakten Listen."""
        hit = [p for p in (self.active() if points is None else points) if p["empire"] == old]
        for p in hit:
            p["empire"] = new
        return len(hit)

    def reopen(self) -> str:
        """Die angehakten Listen wieder offen, ohne Notizen und ohne Verweis auf die alten Entwürfe. Vorher wird der ganze Stand gesichert; Ergebnis: Name dieser Datei."""
        keep = self.keep()
        for p in self.active():
            p.update(state=OPEN, note="", when="", case="", made="", was="", turned="", since="", said="", pooled="")      # verknüpft bleibt er
        self.save()
        return keep

    def point_to(self, cases: list[str], main: str) -> int:
        """Punkte, deren Entwurf in einem anderen aufgegangen ist, zeigen danach auf diesen. Ergebnis: Anzahl."""
        hit = [p for p in self.points if p["case"] in cases]
        for p in hit:
            p.update(case=main, made="")                     # Notizen schreiben die Beschreibung des Hauptfalls nicht um
        if hit:
            self.save()
        return len(hit)

    def siblings(self, p: dict) -> list[dict]:
        """Alle Punkte zum selben Fall, auch dieser."""
        return [x for x in self.points if x["linked"] and x["linked"] == p["linked"]] or [p]

    def next_after(self, pid: str) -> str:
        """Nächster offener Punkt in der gezeigten Reihenfolge, danach wieder von vorn, zuletzt die auf später gelegten."""
        ids = [p["id"] for _, ps in self.groups() for p in ps]
        i = ids.index(pid) + 1 if pid in ids else 0
        turn = [self.get(x) for x in ids[i:] + ids[:i] if x != pid]
        return next((p["id"] for state in TODO for p in turn if p["state"] == state), "")


# --------------------------------------------------------------------------
# Entwurf
# --------------------------------------------------------------------------

def describe(p: dict) -> str:
    """Beschreibung für die Fehlersuche."""
    return "\n".join(x for x in (f"Testpunkt {p['no']} {p['title']}".replace("  ", " "), p["steps"], f"Richtig wäre: {p['expect']}" if p["expect"] else "",
                                 f"Fehler wäre: {p['wrong']}" if p["wrong"] else "",
                                 f"Im Spiel: {p['note']}" if p["note"] else "") if x)


def draft(p: dict, when: str, version: str, game: str, edition: str, system: str) -> dict:
    return {"when": when, "title": p["title"], "desc": describe(p), "status": "Entwurf",
            "bugreport": {"edition": edition, "vars": {"title": p["title"][:90], "mod_version": version, "game_version": game, "empire": p["empire"], "system": system},
                          "txt": {}}}


# --------------------------------------------------------------------------
# Fenster
# --------------------------------------------------------------------------

class Window(tk.Toplevel):
    """Nicht an das Hauptfenster gebunden: Es bleibt stehen, wenn das Werkzeug verkleinert ist."""

    TODO = TODO
    ANSWERS = ((OK, "✓  Ja, passt"), (BUG, "✗  Nein, Fehler"), (SKIP, "–  Nicht prüfbar"), (LATER, "⏳  Später"))

    def __init__(self, app, plan: Plan):
        super().__init__(app)
        self.app, self.plan = app, plan
        app._testplan = self                                 # apply_theme färbt auch diese Liste
        self.now, self._job, self._filling = "", None, False
        self.title("Testplan")
        s = app.scale
        self.minsize(int(540 * s), int(690 * s))
        monitors = winhelp.monitors()
        size = int(760 * s), int(900 * s)
        at, zoomed = places.back(app, {k: app.cfg.get(f"testplan_{name}") for k, name in (("geometry", "window"), ("zoomed", "zoomed"), ("scale", "scale"), ("monitor", "monitor"))}, monitors, size)
        self.geometry(at or places.place("", monitors, size, places.bar(app)))
        if zoomed:
            self.after(50, lambda: self.winfo_exists() and self.state("zoomed"))
        self.after(120, lambda: places.fit(app, self))
        self._seen = None                                    # Lage nach dem Öffnen: Erst eine Änderung von Hand wird gemerkt
        f = ttk.Frame(self, padding=12)
        f.pack(fill="both", expand=True)

        top = ttk.Frame(f)
        top.pack(fill="x", pady=(0, 8))
        self.var_top = tk.BooleanVar(self, value=bool(app.cfg.get("testplan_top")))
        ttk.Checkbutton(top, text="Immer im Vordergrund", variable=self.var_top, command=self.set_top).pack(side="left")
        self.var_todo = tk.BooleanVar(self, value=bool(app.cfg.get("testplan_todo")))
        ttk.Checkbutton(top, text="Nur offene", variable=self.var_todo, command=self.todo_only).pack(side="left", padx=12)
        tip(ttk.Button(top, text="🧪 Testpool …", command=lambda: pool.show(self)), "Wer testet gerade welchen Punkt? Punkte nehmen und Ergebnisse senden, immer mit Vorschau.").pack(side="right", padx=6)

        more = ttk.Frame(f)
        more.pack(fill="x", pady=(0, 8))
        self.btn_lists = tip(ttk.Button(more, command=self.fold), "Hier wählst du, welche deiner Listen in der Tabelle stehen, und holst neue dazu.")
        self.btn_lists.pack(side="left")
        self.btn_give = tip(ttk.Button(more, text="🌐 Punkt für andere Tester …", command=self.give), "Einen neuen Punkt anlegen, in einem neuen oder vorhandenen Testplan. Vorher siehst du den ganzen Text.")
        self.btn_give.pack(side="right")
        self.btn_own = tip(ttk.Button(more, text="＋ Eigener Punkt", command=lambda: Edit(self, None)), "Einen Punkt nur für dich eintippen.")
        self.btn_own.pack(side="right", padx=6)
        ttk.Button(top, text="Reich …", command=lambda: self.plan.active() and Empire(self)).pack(side="right")
        ttk.Button(top, text="Alles wieder offen", command=self.reopen).pack(side="right", padx=6)
        ttk.Button(top, text="Schließen", command=self.close).pack(side="right", before=top.pack_slaves()[2])      # oben, damit unten kein Platz wegfällt und niemand es statt eines Ergebnisses trifft
        flow.Wrap(top, s)                                    # im schmalen Fenster brechen die Reihen um
        flow.Wrap(more, s)

        low = ttk.Frame(f)                                   # von unten nach oben, damit die Knöpfe auch in kleinen Fenstern bleiben
        low.pack(side="bottom", fill="x", pady=(10, 0))
        self.buttons: dict[str, ttk.Button] = {}
        for n, (state, text) in enumerate(self.ANSWERS):
            b = self.buttons[state] = ttk.Button(low, text=text, style="Touch.TButton", command=lambda x=state: self.answer(x))
        self.low, self.few, self.flat = low, None, False     # few: alle vier in einer Reihe, flat: weniger hoch
        self.var_info = tk.StringVar(self)
        info = ttk.Label(f, textvariable=self.var_info, style="Muted.TLabel")
        info.pack(side="bottom", anchor="w", pady=(6, 0))
        self.fixed = (top, more, info)
        self.panel = planlists.Panel(self, self)             # klappt über der Tabelle auf
        # Außen Tabelle und Punkt, im hohen Fenster untereinander, im breiten nebeneinander. Innen Beschreibung und Notiz, sie rollen, wenn beides nicht mehr passt
        self.outer = {wide: ttk.PanedWindow(f, orient="horizontal" if wide else "vertical", style="Wide.TPanedwindow") for wide in (False, True)}
        upper, self.scroll = ttk.Frame(f), flow.Scroll(f, s)
        inner = self.inner = ttk.PanedWindow(self.scroll.body, orient="vertical", style="Wide.TPanedwindow")
        inner.pack(fill="both", expand=True)
        lower, below = ttk.Frame(inner), ttk.Frame(inner)
        self.upper, self.wide = upper, None
        self.held = {wide: panes.Panes(pan, s, {upper: lambda wide=wide: self._least_list(wide), self.scroll: lambda wide=wide: self._least_point(wide)},
                                       lambda room, wide=wide: [self._list_size(room, wide)], lambda wide=wide: self._list_moved(wide), lambda wide=wide: self._forget(self.LIST[wide])) for wide, pan in self.outer.items()}
        self.held_note = panes.Panes(inner, s, {lower: self._least_about, below: self._least_note}, lambda room: [room - self.held_note.thick() - self._note_size(room)], self._note_moved, lambda: self._forget("testplan_note"))
        line = ttk.Frame(below)
        line.pack(fill="x", pady=(8, 2))
        self.note = app._textbox(below, height=3, mono=False)
        self.note.master.pack(fill="both", expand=True)
        ttk.Label(line, text="Notiz", style="Head.TLabel").pack(side="left")
        self.lbl_saved = ttk.Label(line, style="Muted.TLabel")
        self.lbl_saved.pack(side="right")
        self.note.bind("<<Modified>>", self._typed)

        inner.add(lower, weight=1)
        inner.add(below, weight=0)                           # die Notiz behält ihre Höhe, wenn das Fenster größer wird
        self.below, self.note_line = below, line
        self.tree = app._tree(upper, (("title", "Punkt", 340, True), ("case", "Fall", 150, True), ("state", "Stand", 130, False)), sort=False, wide=False)      # schmal am Bildschirmrand soll „Stand“ zu sehen bleiben
        self.tree.configure(selectmode="browse", style="Touch.Treeview")
        self.tree.bind("<<TreeviewSelect>>", lambda e: self._chosen())
        self.tree.bind("<Configure>", self._columns, add="+")
        self.tree.table.extra = self._menu
        head = ttk.Frame(lower)
        head.pack(fill="x", pady=(8, 4))
        tip(ttk.Button(head, text="🗑", style="Stop.TButton", width=3, command=self.remove), "Diesen Punkt löschen.").pack(side="right")
        self.btn_case = ttk.Button(head, text="↗ Entwurf öffnen", command=self.open_case)
        self.btn_edit = ttk.Button(head, text="✎ Ändern", command=lambda: self.now and Edit(self, self.plan.get(self.now)))
        self.btn_edit.pack(side="right", padx=6)
        self.lbl = app._wrapped(ttk.Label(head, style="Title.TLabel"))
        self.lbl.pack(side="left", fill="x", expand=True)
        about = ttk.Frame(lower)
        about.pack(fill="x", pady=(0, 4))
        self.btn_link = tip(ttk.Button(about, command=lambda: self.now and Link(self, self.plan.get(self.now))), "Prüft dieser Punkt einen Fall nach, den du schon gemeldet hast?")
        self.btn_link.pack(side="right")
        self.btn_add = tip(ttk.Button(about, text="➕ Nachtrag …", command=self.pass_on), "Den vorbereiteten Nachtrag ansehen, kopieren oder ins Repo senden.")
        self.lbl_link = app._wrapped(ttk.Label(about, style="Muted.TLabel"))
        self.lbl_link.pack(side="left", fill="x", expand=True)
        about.loose = True                                   # „Nachtrag“ kommt und geht
        self.txt = app._textbox(lower, height=8, mono=False)
        self.txt.master.pack(fill="both", expand=True)
        self.txt.configure(font=("Segoe UI", 12))
        self.txt.tag_configure("right", font=("Segoe UI", 12, "bold"), spacing1=8)
        self.head, self.about, self._fit_job, self._at_once, self._stirred, self._fitted = head, about, None, False, 0.0, 0.0
        for w in (f, *self.fixed, head, about):
            w.bind("<Configure>", lambda e: self._fit_soon(), add="+")
        self.box = f
        self._lay(False)
        self._buttons(False, False)

        self.swipes = [touch.Swipe(w, app.scale) for w in (self.tree, self.txt, self.note)] + [self.panel.swipe]
        for t in (self.note, self.txt):
            t.bind("<Destroy>", lambda e, t=t: t in app.texts and app.texts.remove(t))
        self.bind("<Configure>", lambda e: e.widget is self and self._moved())
        self.bind("<FocusIn>", lambda e: e.widget is self and self.panel.look_again())
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.panel.shut() if self.panel.open else self.close())        # die Notiz ist dann schon gespeichert
        self.set_top()
        app.apply_theme()
        self._last_file()
        self.fill()
        self.show_saved()
        self.after(600, self._settled)
        if plan.broken:
            self.var_info.set(f"testplan.json war nicht lesbar und liegt jetzt als {plan.broken} daneben. Es geht mit einer leeren Liste weiter.")

    # ---------- Fenster ----------
    def set_top(self):
        self.attributes("-topmost", self.var_top.get())
        self._option("testplan_top", self.var_top.get())

    def todo_only(self):
        self._option("testplan_todo", self.var_todo.get())
        self.fill()

    def _option(self, key: str, value):
        if self.app.cfg.get(key) != value:
            self.app.cfg[key] = value
            self.app.save_cfg()

    def _settled(self):
        if self.winfo_exists():
            self._seen = (self.geometry(), self.state())

    def _moved(self):
        """Lage merken. Ein Fenster, das nur ersatzweise auf dem Hauptmonitor steht, behält seinen gemerkten Platz, bis es jemand verschiebt."""
        if self._seen and (now := (self.geometry(), self.state())) != self._seen and now[1] != "iconic":
            self._seen = now
            self.app.cfg["testplan_zoomed"] = now[1] == "zoomed"
            self.app.cfg["testplan_monitor"] = list((winhelp.monitor_of(self) or ())[:4]) if now[1] == "zoomed" else []
            self.app.cfg["testplan_window"], self.app.cfg["testplan_scale"] = now[0], round(self.app.scale, 3)

    def _last_file(self):
        """Bis 1.283.0 merkte sich das Werkzeug nur die letzte Datei, wo auch immer sie lag. Einmal kommt sie in den Ordner und steht dort zum Einlesen bereit."""
        f = self.app.cfg.pop("testplan_file", None)
        if f is None:
            return
        self.app.save_cfg()
        if isinstance(f, str) and f.lower().endswith(planlists.ENDS) and (f := Path(f)).is_file():
            try:
                planlists.bring(self.panel.folder, f, lambda name: None)
            except OSError:                                  # dann eben über „Aus Datei …“
                pass

    def close(self):
        self.keep_note()
        self.app.save_cfg()
        self.destroy()

    # ---------- Aufteilung ----------
    LIST = {False: "testplan_list", True: "testplan_wide"}   # gemerkte Größe der Liste: Höhe, wenn sie oben steht, Breite, wenn sie links steht
    WIDE = 1000                                              # ab dieser Breite steht die Tabelle links vom Punkt, bei Vergrößerung 1

    def _row(self) -> int:
        return int(ttk.Style(self).lookup("Touch.Treeview", "rowheight") or 36)

    def _least_list(self, wide: bool, rows: int = 3) -> int:
        """Überschrift und drei Zeilen, nebeneinander die Breite. Passt sonst nichts mehr, nur noch eine Zeile."""
        if wide:
            return int(320 * self.app.scale)
        high = lambda n: self.tree.master.winfo_reqheight() - (int(str(self.tree.cget("height"))) - n) * self._row()
        free = self.held[wide].room() - self.held[wide].thick() - self._least_body()
        return min(high(rows), max(high(1), free))

    def _least_point(self, wide: bool) -> int:
        if wide:
            return int(400 * self.app.scale)
        return min(self._least_body(), self.held[wide].room() - self.held[wide].thick() - self._least_list(wide))

    _with_case = True

    def _show_case(self):
        """„Fall“ nur, wenn in wenigstens einer Zeile einer steht. Sonst nimmt die Spalte den Titeln den Platz weg."""
        want = any(self.tree.set(k, "case") for g in self.tree.get_children() for k in self.tree.get_children(g))
        if want != self._with_case:
            self._with_case = want
            self.tree.configure(displaycolumns=("title", "case", "state") if want else ("title", "state"))
            self._columns()

    def _columns(self, e=None):
        """„Stand“ bleibt immer ganz zu sehen. Tk lässt die Spalten nach dem Öffnen breiter, als Platz ist."""
        state, wide = int(130 * self.app.scale), e.width if e else self.tree.winfo_width()
        rest = max(2 * int(60 * self.app.scale), wide - state - 4)
        case = min(int(260 * self.app.scale), rest * 3 // 10) if self._with_case else 0
        for col, wide in (("state", state), *([("case", case)] if case else []), ("title", rest - case)):
            if int(self.tree.column(col, "width")) != wide:
                self.tree.column(col, width=wide)

    @staticmethod
    def _lines(t: tk.Text, n: int) -> int:
        """Höhe eines Textfelds mit n Zeilen, samt Rahmen."""
        return t.master.winfo_reqheight() - (int(str(t.cget("height"))) - n) * faces.high(t, t.cget("font"))

    def _least_about(self) -> int:
        """Titel, die Reihe mit „Fall verknüpfen“ und drei Zeilen Text."""
        return self.head.winfo_reqheight() + 12 + self.about.winfo_reqheight() + 4 + self._lines(self.txt, 3)

    def _least_note(self) -> int:
        return self.note_line.winfo_reqheight() + 10 + self._lines(self.note, 2)

    def _least_body(self) -> int:
        return self._least_about() + self.held_note.thick() + self._least_note()

    def _kept(self, key: str, least: int) -> int:
        """Gemerkte Größe in Pixeln. Was kleiner ist als die Mindestgröße, stammt aus einem Fenster, in dem etwas verschwunden war, und gilt nicht."""
        v = self.app.cfg.get(key)
        v = round(v * self.app.scale) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0
        return v if v >= least - 2 else 0

    def _list_size(self, room: int, wide: bool) -> int:
        return self._kept(self.LIST[wide], self._least_list(wide)) or room * (9 if wide else 8) // 20

    def _note_size(self, room: int) -> int:
        return self._kept("testplan_note", self._least_note()) or min(self.below.winfo_reqheight(), room // 3)

    def _list_moved(self, wide: bool):
        self._option(self.LIST[wide], round((self.upper.winfo_width() if wide else self.upper.winfo_height()) / self.app.scale))

    def _note_moved(self):
        self._option("testplan_note", round(self.below.winfo_height() / self.app.scale))

    def _forget(self, key: str):
        if self.app.cfg.pop(key, None) is not None:
            self.app.save_cfg()

    # „Meine Listen“
    def fold(self):
        self.panel.shut() if self.panel.open else self.panel.show(self.btn_lists)

    def _told_lists(self):
        """„2 von 6 Listen · Undine, Handel ▾“. Passen nicht alle Namen hin, stehen die ersten da."""
        on, n = self.plan.shown(), len(self.plan.lists)
        names, text = [tr(x["name"]) for x in on], ""
        for k, name in enumerate(names):
            more = ", ".join((text, name)) if text else name
            if len(more) > 44:
                text = f"{text or name[:40] + ' …'} +{len(names) - max(1, k)}" if len(names) > max(1, k) else text or name[:40] + " …"
                break
            text = more
        self.btn_lists.configure(text="📋 " + (tr("1 Liste" if n == 1 else f"{len(on)} von {n} Listen") if n else tr("Listen")) + (f" · {text}" if text else "") + "  ▾")

    def _lay(self, wide: bool):
        """Tabelle und Punkt nebeneinander oder untereinander."""
        if wide == self.wide:
            return
        self.wide = wide
        old, new = self.outer[not wide], self.outer[wide]
        for w in (self.upper, self.scroll):
            if str(w) in map(str, old.panes()):
                old.forget(w)
        old.pack_forget()
        new.add(self.upper, weight=1)
        new.add(self.scroll, weight=1)
        for w in (self.upper, self.scroll):
            w.lift()                                         # sie gehören dem Rahmen darüber und lägen sonst vielleicht unter der neuen Aufteilung
        new.pack(fill="both", expand=True)

    def _button_size(self, flat: bool) -> tuple[int, int]:
        """Breite und Höhe des größten der vier Knöpfe, wenn sie flach oder hoch wären. Rand und Rahmen kommen vom Knopf, wie er gerade ist."""
        look = ttk.Style(self)

        def inner(b, name):
            font, pad = look.lookup(name, "font"), [int(str(x)) for x in self.tk.splitlist(look.lookup(name, "padding"))]
            return faces.wide(b, font, b.cget("text")) + 2 * pad[0], faces.high(b, font) + 2 * pad[1]
        now, then = ("TouchLow.TButton" if x else "Touch.TButton" for x in (self.flat, flat))
        sizes = [(b.winfo_reqwidth() - inner(b, now)[0] + inner(b, then)[0], b.winfo_reqheight() - inner(b, now)[1] + inner(b, then)[1]) for b in self.buttons.values()]
        return max(w for w, _ in sizes), max(h for _, h in sizes)

    def _button_height(self, few: bool, flat: bool) -> int:
        return (self._button_size(flat)[1] + 6) * (1 if few else 2)

    def _buttons(self, few: bool, flat: bool):
        """Die vier großen Knöpfe: zwei Reihen oder eine, hoch oder flach."""
        if (few, flat) == (self.few, self.flat):
            return
        self.few, self.flat = few, flat
        for n, b in enumerate(self.buttons.values()):
            b.grid(row=0 if few else n // 2, column=n if few else n % 2, sticky="nsew", padx=3, pady=3)
            b.configure(style=self._style(str(b.cget("style")).split(".")[0].endswith("On")))
        for n in range(4):
            self.low.columnconfigure(n, weight=1 if few or n < 2 else 0, uniform="x" if few or n < 2 else "")

    def _style(self, on: bool) -> str:
        return ("TouchLow" if self.flat else "Touch") + ("On" if on else "") + ".TButton"

    REST, LONG = .06, .25                                    # so lange muss Ruhe sein, bevor neu gerechnet wird, und so lange wartet es beim Ziehen höchstens

    def _fit_soon(self):
        """Nach einer Pause sofort. Kommen die Meldungen dicht hintereinander, zieht gerade jemand am Fenster: dann erst, wenn es ruhig ist."""
        now = time.monotonic()
        quiet, self._stirred = now - self._stirred > self.REST, now
        if self._fit_job is not None:
            if self._at_once or now - self._fitted > self.LONG:
                return
            self.after_cancel(self._fit_job)
        self._at_once = quiet
        self._fit_job = self.after_idle(self._fit) if quiet else self.after(int(self.REST * 1000), self._fit)

    def _fit(self):
        """Wird es eng, geben zuerst die großen Knöpfe nach, dann die Liste, zuletzt rollen Beschreibung und Notiz."""
        self._fit_job, self._fitted = None, time.monotonic()
        if not self.winfo_exists() or self.box.winfo_height() <= 1 or not self.box.winfo_ismapped():
            return
        s, wide_, high = self.app.scale, self.box.winfo_width(), self.box.winfo_height()
        self._lay(wide_ >= self.WIDE * s and wide_ > high * 1.15)
        self.panel.follow()
        body = self._least_body()
        if int(str(self.inner.cget("height"))) != body:
            self.inner.configure(height=body)                # so hoch ist der rollbare Teil wenigstens
        held = self.held[self.wide]
        full = self._least_list(False) if held.room() <= 1 else self.tree.master.winfo_reqheight() - (int(str(self.tree.cget("height"))) - 3) * self._row()
        need = max(full, body) if self.wide else full + held.thick() + body
        room = high - 24 - sum(w.winfo_height() for w in self.fixed) - 22 - 10
        ways = ((True, False), (False, False)) if self.wide else ((False, False), (True, False))
        ways = [w for w in (*ways, (True, True), (False, True)) if not w[0] or 4 * (self._button_size(w[1])[0] + 6) <= wide_ - 24]      # in einer Reihe nur, wenn kein Wort abgeschnitten wird
        self._buttons(*next((w for w in ways if room - self._button_height(*w) >= need), min(ways, key=lambda w: self._button_height(*w))))
        held.soon()
        self.held_note.soon()

    # ---------- Liste ----------
    def case_name(self, p: dict) -> str:
        """Fall, den der Punkt nachprüft, sonst der Entwurf, der aus ihm entstanden ist."""
        if p["linked"]:
            c = next((c for c in self.app.known_cases if c.id == p["linked"]), None)
            return "🔗 " + (c.title if c else tr("gelöscht"))
        c = self.app.known.read(f) if (f := self.case_file(p)) else None
        return "✎ " + c.title if c else ""

    def fill(self, choose: str = ""):
        self._filling = True
        shut = {self.tree.item(i, "text") for i in self.tree.get_children() if not self.tree.item(i, "open")}
        self.tree.delete(*self.tree.get_children())
        ids, self._texts = [], {}
        for n, (name, points, text) in enumerate(self.plan.parts()):
            shown = [p for p in points if not self.var_todo.get() or p["state"] in TODO or p["id"] == (choose or self.now)]
            if self.var_todo.get() and not shown:
                continue
            left = sum(p["state"] in TODO for p in points)
            self._texts[f"g{n}"] = text
            row = self.tree.insert("", "end", iid=f"g{n}", text=name, open=name not in shut, tags=("head",),
                                   values=(tr(name) if name == NO_EMPIRE else name, "", (tr(f"{left} offen") if left else tr("fertig")) if points else ""))
            for p in shown:
                ids.append(p["id"])
                self.tree.insert(row, "end", iid=p["id"], tags=(p["state"],), values=("      " + self.name(p), self.case_name(p), tr(STATES[p["state"]])))
        self._filling = False
        self._show_case()
        want = choose or self.now
        want = want if want in ids else self.plan.next_after("") if self.plan.next_after("") in ids else ids[0] if ids else ""
        if want:
            self.tree.item(self.tree.parent(want), open=True)
            self.tree.selection_set(want)
            self.tree.see(want)
        else:
            self.show("")
        self.panel.fill()
        self._told_lists()
        self._fit_soon()
        points = self.plan.active()
        done = sum(p["state"] not in TODO for p in points)
        self.var_info.set(f"{done} von {len(points)} geprüft, {sum(p['state'] == BUG for p in points)} mit Fehler." if points else
                          "Keine Liste ist angehakt. Oben unter „📋 … Listen“ wählst du aus, welche Punkte hier stehen." if self.plan.points else
                          "Noch leer. Trage einen Punkt ein oder lies eine Textdatei ein, zum Beispiel mit Zeilen wie „[ ] 1.2 Handel“.")

    @staticmethod
    def name(p: dict) -> str:
        return f"{p['no']}  {p['title']}".strip()

    def _chosen(self):
        sel = self.tree.selection()
        if not self._filling and sel:
            if sel[0] != self.now or not self.plan.get(sel[0]):
                self.keep_note()
            self.show(sel[0])

    def show(self, pid: str):
        """Punkt zeigen, oder den freien Text einer Überschrift."""
        p = self.plan.get(pid)
        self.now = pid if p else ""
        text = self._texts.get(pid, "") if pid and not p else ""
        self.lbl.configure(text=self.name(p) if p else self.tree.set(pid, "title") if pid else "")
        self.txt.configure(state="normal")
        self.app._set_text(self.txt, p["steps"] if p else text)
        if p and p.get("plan"):
            self.txt.insert("end", ("\n\n" if p["steps"] else "") + tr(f"Aus Plan {p['plan']} der Entwickler."))
        for k, head in (("expect", "Richtig wäre:"), ("wrong", "Fehler wäre:")):
            if p and p[k]:
                self.txt.insert("end", ("\n" if self.txt.get("1.0", "end-1c") else "") + tr(head) + "\n", "right")
                self.txt.insert("end", p[k])
        c = self.app.known.read(f) if p and (f := self.case_file(p)) else None
        if c and (more := newgame.advice(c.new_game, c.begun, rp.mod_hash(self.app.version))):
            self.txt.insert("end", ("\n\n" if self.txt.get("1.0", "end-1c") else "") + "⚠ " + tr(more), "right")
        self.txt.configure(state="disabled")
        self._filling = True
        self.note.configure(state="normal")
        self.app._set_text(self.note, p["note"] if p else "")
        self.note.edit_modified(False)
        self.note.edit_reset()
        self._filling = False
        self.note.configure(state="normal" if p else "disabled")
        for state, b in self.buttons.items():
            b.configure(state="normal" if p else "disabled", style=self._style(bool(p) and p["state"] == state))
        self.btn_edit.configure(state="normal" if p else "disabled")
        self.show_link(p)
        if p and self.case_file(p):
            self.btn_case.pack(side="right", before=self.btn_edit)
        else:
            self.btn_case.pack_forget()

    def _menu(self, m: tk.Menu, row: str):
        """Rechtsklick. Ein Punkt aus einem Plan der Entwickler ist schon bei allen."""
        if (p := self.plan.get(row)) and not p["plan"]:
            m.add_command(label=tr("🌐 Auch anderen Testern geben …"), command=lambda: self.give(p))
            m.add_separator()

    def give(self, p: dict | None = None):
        """Ein Punkt für alle. p: ein eigener, dann sind die Felder schon ausgefüllt. Gesendet wird erst dort und nach einem Ja."""
        import newpoint
        self.keep_note()
        if not p:
            return newpoint.Window(self.app, self)
        c = next((c for c in self.app.known_cases if c.id == (p["linked"] or p["case"])), None) if p["linked"] or p["case"] else None
        return newpoint.Window(self.app, self, p["title"], followup.issue(self.app, c.link, c.report) if c else 0, p["steps"], p["expect"])

    # ---------- Notiz ----------
    def _typed(self, _=None):
        if not self.note.edit_modified():
            return
        self.note.edit_modified(False)
        if self._filling or not self.now:
            return
        if self._job:
            self.after_cancel(self._job)
        self._job = self.after(500, self.keep_note)

    def keep_note(self):
        if self._job:
            self.after_cancel(self._job)
            self._job = None
        p, text = self.plan.get(self.now), self.note.get("1.0", "end").strip()
        if p and p["note"] != text:
            p["note"] = text
            self._note_to_case(p)
            self.save()

    def save(self) -> bool:
        try:
            self.plan.save()
        except OSError as exc:
            self.failed(exc)
            return False
        self.show_saved()
        return True

    def failed(self, exc: OSError):
        self.lbl_saved.configure(text="Nicht gespeichert!", foreground=self.app.pal["bad"])
        self.var_info.set(f"Der Testplan ließ sich nicht speichern: {exc}")

    def show_saved(self):
        """Wann der Stand zuletzt gespeichert wurde. Das geschieht nach jeder Änderung von selbst."""
        try:
            at = time.localtime(self.plan.file.stat().st_mtime)
        except OSError:
            self.lbl_saved.configure(text="")
            return
        today = time.strftime("%Y%m%d", at) == time.strftime("%Y%m%d")
        self.lbl_saved.configure(text=f"Gespeichert um {time.strftime('%H:%M', at)}" if today else f"Gespeichert am {time.strftime('%d.%m. %H:%M', at)}",
                                 foreground=self.app.pal["muted"])

    # ---------- Knöpfe ----------
    def answer(self, state: str):
        p = self.plan.get(self.now)
        if not p:
            return
        self.keep_note()
        if state != p["state"]:
            self.undo(p)
        p["state"], p["when"] = state, time.strftime("%Y-%m-%d %H:%M")
        if state == BUG and not p["linked"] and not self.case_file(p) and (like := self.like(p)) and messagebox.askyesno(
                "Testplan", f"Gehört das zu diesem Fall, den du schon gemeldet hast?\n\n• {like.title[:120]}\n\nJa trägt es dort als Nachtest ein. Nein legt einen neuen Entwurf an.", parent=self):
            p["linked"] = like.id
        c = self.linked(p)
        if c and state in (OK, BUG):
            self.answered(p, c, state)
            return
        new = state == BUG and not self.case_file(p) and self.make_case(p)
        self.save()
        self.app.activity.note("Testplan", f"{p['no'] or p['id']} = {STATES[state]}")
        nxt = "" if state == BUG else self.plan.next_after(p["id"])     # beim Fehler bleibt er stehen: Da kommt meist noch eine Notiz
        self.fill(nxt or p["id"])
        self.var_info.set("Entwurf angelegt. Bild und Spielstand werden angehängt …" if new else
                          "Dazu gibt es schon einen Entwurf, es entsteht kein zweiter." if state == BUG and self.case_file(p) else
                          f"{self.name(p)[:60]}: {STATES[state]}. " + self.var_info.get())

    # ---------- Verknüpfter Fall ----------
    def linked(self, p: dict | None) -> cs.Case | None:
        """Der verknüpfte Fall, wenn es ihn gibt und er schon gemeldet ist."""
        c = next((c for c in self.app.known_cases if c.id == p["linked"]), None) if p and p["linked"] else None
        return c if c and followup.reported(self.app, c.id) else None

    def like(self, p: dict) -> cs.Case | None:
        """Gemeldeter Fall mit fast demselben Titel oder demselben Event oder Schlüssel. Nur eine Frage wert, verknüpft wird nie von selbst."""
        known = [c for c in self.app.known_cases if not c.kind and not c.archived and followup.reported(self.app, c.id)]
        flat = lambda s: " ".join(re.findall(r"\w+", s.casefold()))
        mine = flat(p["title"])
        same = lambda c: len(mine) > 9 and (mine in flat(c.title) or len(flat(c.title)) > 9 and flat(c.title) in mine)
        return next((c for c in known if same(c)), None) or next((c for c, _ in cs.earlier(cs.case_names({"desc": describe(p)}), known, "")), None)

    def show_link(self, p: dict | None):
        c = next((c for c in self.app.known_cases if c.id == p["linked"]), None) if p and p["linked"] else None
        self.btn_link.configure(text="🔗 Ändern …" if c else "🔗 Fall verknüpfen …", state="normal" if p else "disabled")
        self.lbl_link.configure(text=f"🔗 {c.title[:90]} · {tr(c.status)}" if c else "Den verknüpften Fall gibt es nicht mehr." if p and p["linked"] else "")
        if c and (c.adds_open or c.tests_open):
            self.btn_add.pack(side="right", padx=6)
        else:
            self.btn_add.pack_forget()

    def pass_on(self):
        if p := self.plan.get(self.now):
            followup.show(self.app, p["linked"])

    def answered(self, p: dict, c: cs.Case, state: str):
        """Der Punkt prüft einen gemeldeten Fall nach: kein neuer Entwurf, sondern ein Nachtest."""
        app, version = self.app, rp.mod_hash(self.app.version)
        self.note_answer(p, state)
        if state == OK:
            rest = [x for x in self.plan.siblings(p) if x["state"] != OK]
            said = ""
            if rest:
                said = f"Zum Fall gehören noch {len(rest)} andere Punkte. Er ändert sich erst, wenn alle passen." if len(rest) > 1 else "Zum Fall gehört noch 1 anderer Punkt. Er ändert sich erst, wenn alle passen."
            elif any(x["said"] for x in self.plan.siblings(p)):
                said = "Der Nachtest steht schon im Fall."
            elif not followup.settle(app, c.id):
                said = "Zu diesem Fall ist noch ein Fenster offen. Bitte zuerst dort fertig werden."
            else:
                old, since = retested.facts(app, c.id)[0], c.since
                if got := retested.enter(app, c.id, version, [{"map": "", "new_game": False, "works": True}]):
                    self.turned(p, old, got[2], since, got[0]["key"])
                    said = followup.join(f"Der Fall ist jetzt „{tr(got[2])}“." if got[2] else f"Der Status des Falls bleibt „{tr(old)}“.", "Der Nachtrag liegt bereit und ist noch nicht gesendet.")
            self.fill(self.plan.next_after(p["id"]) or p["id"])
            self.var_info.set(said)
            return
        self.fill(p["id"])
        self.var_info.set("Das Ergebnis kommt in den verknüpften Fall, es entsteht kein neuer Entwurf.")
        since = c.since

        def done(old: str, new: str, key: str):
            self.turned(p, old, new, since, key)
            if self.winfo_exists():
                self.fill()
        win = retested.show(app, c.id, works=False, version=version, new=p["note"], done=done, other=lambda: self.another(p))
        if win:
            win.lift()

    def another(self, p: dict):
        """Der verknüpfte Fall ist es doch nicht: wie bisher ein eigener Entwurf."""
        if self.winfo_exists() and self.plan.get(p["id"]) is p:
            new = not self.case_file(p) and self.make_case(p)
            self.save()
            self.fill(p["id"])
            self.var_info.set("Entwurf angelegt. Bild und Spielstand werden angehängt …" if new else "Dazu gibt es schon einen Entwurf, es entsteht kein zweiter.")

    def note_answer(self, p: dict, state: str):
        self.save()
        self.app.activity.note("Testplan", f"{p['no'] or p['id']} = {STATES[state]}")

    def turned(self, p: dict, old: str, new: str, since: str, said: str) -> None:
        """Was dieser Punkt am Fall geändert hat, damit es sich zurücknehmen lässt."""
        p.update(was=old if new else "", turned=new, since=since, said=said)
        self.save() if self.winfo_exists() else self.plan.save()
        self.app.activity.note("Testplan", f"Punkt {p['no'] or p['id']}, Fall {p['linked']}: Status {old or '–'} -> {new or 'bleibt'}")

    def undo(self, p: dict):
        """Die Antwort ändert sich: Der Fall bekommt seinen vorigen Status zurück, wenn ihn seitdem niemand geändert hat. Ein Nachtrag, der noch nirgends war, verschwindet mit."""
        app = self.app
        x = next((x for x in self.plan.siblings(p) if x["said"] and (x is p or x["state"] == OK)), None)
        if not x:
            return
        was, turned, since, said = x["was"], x["turned"], x["since"], x["said"]
        x.update(was="", turned="", since="", said="")
        c = self.linked(x)
        if not c or not followup.settle(app, c.id):
            return
        now = retested.facts(app, c.id)[0]

        def change(app):
            before = len(app._adds)
            retested.take_back(app, said)
            if len(app._adds) < before:                      # dann gilt er auch nicht mehr als nachgetestet
                app._retested = since
            if turned and now == turned:
                app.report_page.set_status(was)
        followup.write(app, c.id, change)
        app.activity.note("Testplan", f"Punkt {p['no'] or p['id']} geändert, Fall {c.id}: Status {now or '–'} -> {was if turned and now == turned else 'bleibt'}")

    # ---------- Entwurf ----------
    def case_file(self, p: dict) -> Path | None:
        """Entwurf zu diesem Punkt, auch aus dem Archiv. None, wenn es ihn nicht (mehr) gibt."""
        folder = self.app.CASES
        return next((f for f in (folder / f"{p['case']}.json", folder / "_archiv" / f"{p['case']}.json") if f.is_file()), None) if p["case"] else None

    def make_case(self, p: dict) -> bool:
        """Entwurf anlegen, ohne den offenen Fall anzufassen. Bild und Spielstand folgen im Hintergrund, analysiert wird nichts."""
        app = self.app
        app.CASES.mkdir(exist_ok=True)
        cid = cs.new_id(app.CASES)
        f = app.CASES / f"{cid}.json"
        made = draft(p, time.strftime("%Y-%m-%d %H:%M"), rp.mod_hash(app.version), rp.game_version(Path(app.var_game.get())), app.edition, app.report_page.system_here())
        try:
            caseflow.write(f, made)
        except OSError as exc:
            self.var_info.set(f"Der Entwurf ließ sich nicht anlegen: {exc}")
            return False
        p["case"], p["made"] = cid, made["desc"]
        app.activity.note("Fall", f"aus dem Testplan angelegt: {cid}")
        app.refresh_cases()
        app.cases_page.fill()
        serial, target = winhelp.clipboard_serial(), app.new_picture()
        fresh = not serial or serial != app.cfg.get("testplan_clip")         # dasselbe Bild nicht an zwei Entwürfe
        root = app.save_root

        def work():
            pic = save = None
            try:
                pic = target if fresh and winhelp.clipboard_image(target) else None
            except (OSError, subprocess.SubprocessError):
                pass
            try:
                save = next(iter(rp.newest_saves(root, 1)), None)
                failed = app.files.sync(cid, [x for x in (pic, save) if x])
                info = rp.read_save(save) if save else None
            except OSError as exc:
                failed, info = [str(exc)], None
            app.q.put(("callback", lambda: self._attach(cid, pic, save, info, failed, serial)))
        threading.Thread(target=work, daemon=True).start()
        return True

    def _attach(self, cid: str, pic: Path | None, save: Path | None, info, failed: list[str], serial: int):
        app = self.app
        if pic:
            app.cfg["testplan_clip"] = serial
        with caseflow.at(app, cid) as place:                 # er kann inzwischen offen, geändert oder gelöscht sein
            if place.gone:
                return
            if pic:
                app.set_image(pic, auto_read=False)
                app.report_page.add_shot(pic)
            if save:
                if info:
                    app.report_page.vars["empire"].set(info.realm or app.report_page.vars["empire"].get())
                app.report_page.add_save(save)
        if not place.other:
            app.save_case()
        text = "Entwurf angelegt: " + (tr("mit Bild") if pic else tr("ohne Bild, in der Zwischenablage war kein neues")) + ", " + (
            tr(f"Spielstand {save.name} vom {time.strftime('%d.%m. %H:%M', time.localtime(save.stat().st_mtime))}") if save and save.is_file() else tr("ohne Spielstand"))
        text += f". Nicht kopiert: {', '.join(failed)}" if failed else "."
        app.var_info.set(text)
        app.cases_page.fill()
        if self.winfo_exists():
            self.var_info.set(text)

    def _note_to_case(self, p: dict):
        """Spätere Notizen in den Entwurf nachtragen, solange seine Beschreibung noch die aus dem Testplan ist."""
        f, new = self.case_file(p), describe(p)
        if not f or not p["made"]:
            return
        app = self.app
        if app.case_id(create=False) == p["case"]:
            same = app.txt_desc.get("1.0", "end").strip() == p["made"].strip()
            if same:
                app._set_text(app.txt_desc, new)
        else:
            try:
                same = json.loads(f.read_text(encoding="utf-8")).get("desc", "").strip() == p["made"].strip()
            except (OSError, ValueError, AttributeError):
                return
            same = same and cs.write_fields(f, desc=new)
        p["made"] = new if same else ""                      # selbst umgeschrieben: ab jetzt in Ruhe lassen

    def open_case(self):
        p, app = self.plan.get(self.now), self.app
        f = self.case_file(p) if p else None
        if not f:
            return
        if app.batch:
            self.var_info.set("Das geht erst, wenn die laufende Arbeit fertig ist.")
            return
        self.keep_note()
        app.open_case_file(f)
        if app.mode == "anfaenger":
            app.beginner.enter()
        else:
            app.main.select(app.page_bug)
        if app.wm_state() == "iconic":
            app.deiconify()
        app.lift()

    def choose_file(self):
        folder = self.panel.folder
        try:
            folder.mkdir(exist_ok=True)
        except OSError:
            folder = folder.parent
        f = filedialog.askopenfilename(parent=self, title="Textdatei mit Testpunkten", initialdir=str(folder), filetypes=[("Textdateien", "*.txt *.md"), ("Alle", "*.*")])
        if f:
            self.read_file(Path(f))

    def read_file(self, f: Path):
        try:
            points, texts = parse(read_text(f))
        except OSError as exc:
            self.var_info.set(f"Datei nicht lesbar: {exc}")
            return
        if not points:
            messagebox.showinfo("Testplan", "In der Datei steht kein Testpunkt. Ein Punkt ist eine Zeile wie „[ ] 1.2 Handel“, darunter eingerückt die Beschreibung.", parent=self)
            return
        try:
            here = planlists.bring(self.panel.folder, f, planlists.clash(self))
        except OSError as exc:
            self.var_info.set(f"Die Datei ließ sich nicht in den Ordner „testplaene“ kopieren: {exc}")
            return
        if here:
            into = self.plan.make(planlists.FILE, here.name, planlists.nice(here.name))
            into["mark"] = planlists.mark(here)
            self.take(points, texts, here.name, into)

    def take(self, points: list[dict], texts: dict[str, str], name: str = "", into: dict | None = None) -> bool:
        """Punkte aufnehmen, aus einer Datei oder aus einem Plan der Entwickler. into: die Liste, in die sie kommen."""
        self.keep_note()
        there, lost = {c.id for c in self.app.known_cases if not c.kind}, 0
        for p in points:
            if p.get("linked") and p["linked"] not in there:      # die Liste kann von jemand anderem stammen
                p["linked"], lost = "", lost + 1
        try:
            new, changed = self.plan.merge(points, texts, into)
        except OSError as exc:
            self.fill()
            self.failed(exc)
            return False
        self.fill()
        self.show_saved()
        if name and new and any(not p["empire"] for p in points):
            Empire(self, into)
        told = f"{new} neu, {changed} geändert, {len(points) - new - changed} unverändert. Stand und Notizen bleiben."
        told = followup.join(told, f"{lost} genannte Fälle gibt es hier nicht." if lost > 1 else "1 genannten Fall gibt es hier nicht." if lost else "")
        self.var_info.set(f"{name}: {told}" if name else told)
        return True

    def reopen(self):
        """Neuer Durchgang mit den angehakten Listen."""
        n = sum(p["state"] != OPEN or bool(p["note"]) for p in self.plan.active())
        if not n:
            self.var_info.set("Es ist schon alles offen.")
            return
        names = "\n".join("• " + tr(x["name"]) for x in self.plan.shown())
        if not messagebox.askyesno("Testplan", f"Alle Punkte dieser Listen wieder auf „offen“ stellen und ihre Notizen leeren? Betroffen: {n}.\n\n{names}\n\nDer jetzige Stand wird vorher gesichert. Schon angelegte Entwürfe "
                                   "bleiben, wie sie sind.", parent=self, icon="warning", default="no"):
            return
        self.keep_note()
        try:
            name = self.plan.reopen()
        except OSError as exc:
            self.fill()
            self.failed(exc)
            return
        self.now = ""
        self.app.activity.note("Testplan", f"alles wieder offen, gesichert als {name}")
        self.fill()
        self.show_saved()
        self.var_info.set(f"Alles wieder offen. Der alte Stand mit Notizen liegt in {name}.")

    def rename_list(self, x: dict):
        got = simpledialog.askstring("Testplan", "Name der Liste:", initialvalue=tr(x["name"]), parent=self)
        if got and (got := " ".join(got.split())[:80]) and got != tr(x["name"]):
            self.keep_note()
            x["name"] = self.plan.free(got, x)
            if self.save():
                self.fill()

    def remove_list(self, x: dict):
        n = len(self.plan.inside(x))
        more = "Die Datei bleibt im Ordner „testplaene“ und lässt sich wieder einlesen." if x["kind"] == planlists.FILE else ""
        if not messagebox.askyesno("Testplan", followup.join(f"Diese Liste mit allen Punkten, ihrem Stand und ihren Notizen entfernen? Betroffen: {n}.", "") + f"\n\n• {tr(x['name'])}\n\n"
                                   + followup.join("Der jetzige Stand wird vorher gesichert. Schon angelegte Entwürfe bleiben, wie sie sind.", more), parent=self, icon="warning", default="no"):
            return
        self.keep_note()
        try:
            name = self.plan.keep()
            self.plan.drop(x)
            self.plan.save()
        except OSError as exc:
            self.fill()
            self.failed(exc)
            return
        self.now = ""
        self.app.activity.note("Testplan", f"Liste entfernt, gesichert als {name}")
        self.fill()
        self.show_saved()
        self.var_info.set(f"Liste entfernt. Der alte Stand liegt in {name}.")

    def remove(self):
        p = self.plan.get(self.now)
        if p and messagebox.askyesno("Testplan", f"Diesen Punkt löschen?\n\n• {self.name(p)}", parent=self, icon="warning", default="no"):
            nxt = self.plan.next_after(p["id"])
            self.plan.points.remove(p)
            self.now = ""
            self.save()
            self.fill(nxt)


class Link(tk.Toplevel):
    """Welchen gemeldeten Fall prüft dieser Punkt nach?"""

    def __init__(self, win: Window, point: dict):
        super().__init__(win)
        app, self.win, self.point = win.app, win, point
        self.title("Fall verknüpfen")
        self.transient(win)
        self.attributes("-topmost", win.var_top.get())
        s = app.scale
        self.geometry(f"{int(680 * s)}x{int(520 * s)}+{win.winfo_rootx() + 40}+{win.winfo_rooty() + 40}")
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, text=f"{win.name(point)}", style="Head.TLabel")).pack(fill="x")
        app._wrapped(ttk.Label(f, style="Muted.TLabel", text="Passt der Punkt, bekommt der Fall einen Nachtest mit „behoben“. Sonst öffnet sich „Nachgetestet“, statt eines neuen Entwurfs.")).pack(fill="x", pady=(2, 8))
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(0, 6))
        ttk.Label(row, text="Suche:").pack(side="left")
        self.var = tk.StringVar(self)
        ent = ttk.Entry(row, textvariable=self.var)
        ent.pack(side="left", fill="x", expand=True, padx=(6, 0))
        ent.focus_set()
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(10, 0))
        self.btn = ttk.Button(low, text="Verknüpfen", style="Touch.TButton", command=self.save, state="disabled")
        self.btn.pack(side="right")
        ttk.Button(low, text="Abbrechen", style="TouchStop.TButton", command=self.destroy).pack(side="right", padx=8)
        self.btn_off = ttk.Button(low, text="Verknüpfung lösen", style="Touch.TButton", command=lambda: self.put(""), state="normal" if point["linked"] else "disabled")
        self.btn_off.pack(side="left")
        self.tree = app._tree(f, (("title", "Titel", 380, True), ("status", "Status", 160, False), ("day", "Angelegt", 95, False)), name="plan-link")
        self.tree.configure(selectmode="browse")
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.btn.configure(state="normal" if self.tree.selection() else "disabled"))
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.save())
        self.known = sorted((c for c in app.known_cases if not c.kind and followup.reported(app, c.id)), key=lambda c: (c.archived, [-ord(x) for x in c.id]))      # Archiviertes zuletzt
        self.var.trace_add("write", lambda *_: self.fill())
        self.bind("<Escape>", lambda e: self.destroy())
        app.apply_theme()
        self.fill()
        want = point["linked"] or (like.id if (like := win.like(point)) else "")
        if self.tree.exists(want):
            self.tree.selection_set(want)
            self.tree.see(want)

    def fill(self):
        t = self.tree
        t.delete(*t.get_children())
        for c in cs.select(self.known, "alle", self.var.get()):
            t.insert("", "end", iid=c.id, values=(self.win.app.label(c), tr(c.status), c.day))
        self.btn.configure(state="disabled")

    def save(self):
        if got := self.tree.selection():
            self.put(got[0])

    def put(self, case: str):
        win, p = self.win, self.point
        self.destroy()
        if case != p["linked"]:
            win.undo(p)
            p["linked"] = case
            win.save()
            win.fill(p["id"])


class Empire(tk.Toplevel):
    """Reich für viele Punkte auf einmal: für alle ohne eigenes, oder ein schon eingetragenes berichtigen."""

    def __init__(self, win: Window, only: dict | None = None):
        """only: nur diese Liste, sonst alle angehakten"""
        super().__init__(win)
        app, plan, self.win = win.app, win.plan, win
        lists = [only] if only else plan.shown()
        self.title("Reich eintragen")
        self.transient(win)
        self.attributes("-topmost", win.var_top.get())
        self.geometry(f"+{win.winfo_rootx() + 40}+{win.winfo_rooty() + 60}")
        self.resizable(False, False)
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        points = self.points = plan.inside(only) if only else plan.active()
        have = [p["empire"] for p in points]
        self.known = sorted(dict.fromkeys(have), key=bool)       # ohne Reich zuerst
        say = lambda e, n: tr(f"{n} Punkte mit „{e}“" if n > 1 else f"1 Punkt mit „{e}“") if e else tr(f"{n} Punkte ohne Reich" if n > 1 else "1 Punkt ohne Reich")
        ttk.Label(f, text="Für welche Punkte?", style="Head.TLabel").pack(anchor="w", pady=(0, 2))
        self.cmb = ttk.Combobox(f, values=[say(e, have.count(e)) for e in self.known], state="readonly", width=44)
        self.cmb.current(0)
        self.cmb.pack(fill="x")
        ttk.Label(f, text="Reich", style="Head.TLabel").pack(anchor="w", pady=(10, 2))
        self.var = tk.StringVar(self, guess(points, {h: t for x in lists for h, t in x["texts"].items()}, " ".join(x["name"] for x in lists if x["kind"] == planlists.FILE)))
        entry = ttk.Combobox(f, textvariable=self.var, values=[e for e in self.known if e])
        entry.pack(fill="x")
        entry.focus_set()
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(14, 0))
        ttk.Button(row, text="Eintragen", style="Touch.TButton", command=self.save).pack(side="right")
        ttk.Button(row, text="So lassen", style="Touch.TButton", command=self.destroy).pack(side="right", padx=8)
        self.bind("<Escape>", lambda e: self.destroy())
        app.apply_theme()

    def save(self):
        win, old, new = self.win, self.known[self.cmb.current()], self.var.get().strip()
        self.destroy()
        win.keep_note()
        n = win.plan.set_empire(old, new, self.points)
        if win.save():
            win.fill()
            win.var_info.set(f"Reich eingetragen: {new} ({n})." if new else f"Reich entfernt ({n}).")


class Edit(tk.Toplevel):
    """Punkt eintippen oder ändern."""

    def __init__(self, win: Window, point: dict | None):
        super().__init__(win)
        app, self.win, self.point = win.app, win, point
        self.title("Testpunkt ändern" if point else "Neuer Testpunkt")
        self.transient(win)
        self.attributes("-topmost", win.var_top.get())
        s = app.scale
        self.geometry(f"{int(560 * s)}x{int((660 if point else 750) * s)}+{win.winfo_rootx() + 40}+{win.winfo_rooty() + 40}")
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        row = ttk.Frame(f)
        row.pack(side="bottom", fill="x", pady=(12, 0))
        ttk.Button(row, text="Speichern", style="Touch.TButton", command=self.save).pack(side="right")
        ttk.Button(row, text="Abbrechen", style="TouchStop.TButton", command=self.leave).pack(side="right", padx=8)
        self.protocol("WM_DELETE_WINDOW", self.leave)
        self.lists, self.var_list = [None, *(x for x in win.plan.lists if x["kind"] != planlists.OWN)], tk.StringVar(self)      # None: „Eigene Punkte“, gibt es vielleicht noch nicht
        if not point:
            app._wrapped(ttk.Label(f, text="Nur für dich, nichts wird verschickt.")).pack(fill="x")
            ttk.Label(f, text="In welche Liste?", style="Head.TLabel").pack(anchor="w", pady=(6, 2))
            own = win.plan.find(planlists.OWN)
            self.cmb = ttk.Combobox(f, textvariable=self.var_list, state="readonly", values=[tr(x["name"]) if x else tr(own["name"] if own else planlists.NAMES[planlists.OWN]) for x in self.lists])
            self.cmb.log_name = "In welche Liste?"
            self.cmb.current(0)
            self.cmb.pack(fill="x")
        now = win.plan.get(win.now)
        have = point or {"no": "", "title": "", "empire": now["empire"] if now else "", "steps": "", "expect": "", "wrong": ""}
        self.vars = {k: tk.StringVar(self, value=have[k]) for k in ("no", "title", "empire")}
        for k, text in (("no", "Nummer (freiwillig)"), ("title", "Was ist zu prüfen?"), ("empire", "Reich")):
            ttk.Label(f, text=text, style="Head.TLabel").pack(anchor="w", pady=(6, 2))
            if k == "empire":
                known = list(dict.fromkeys(p["empire"] for p in win.plan.points if p["empire"]))
                w = ttk.Combobox(f, textvariable=self.vars[k], values=known)
            else:
                w = ttk.Entry(f, textvariable=self.vars[k])
            w.pack(fill="x")
            if k == "title":
                w.focus_set()
        self.txt = {}
        for k, text in (("steps", "Voraussetzung und Schritte"), ("expect", "Richtig wäre"), ("wrong", "Fehler wäre")):
            ttk.Label(f, text=text, style="Head.TLabel").pack(anchor="w", pady=(6, 2))
            t = self.txt[k] = app._textbox(f, height=3, mono=False)
            t.master.pack(fill="both", expand=True)
            t.insert("1.0", have[k])
            t.bind("<Destroy>", lambda e, t=t: t in app.texts and app.texts.remove(t))
        self.had = self.typed()
        self.bind("<Escape>", lambda e: self.leave())
        app.apply_theme()

    def typed(self) -> dict[str, str]:
        return {k: v.get().strip() for k, v in self.vars.items()} | {k: t.get("1.0", "end").strip() for k, t in self.txt.items()}

    def leave(self):
        """Esc drückt man leicht aus Versehen: Eingetipptes geht nicht ohne Frage verloren."""
        if self.typed() == self.had or messagebox.askyesno("Testplan", "Deine Änderungen an diesem Punkt verwerfen?", parent=self, default="no"):
            self.destroy()

    def save(self):
        got = self.typed()
        if not got["title"]:
            self.win.var_info.set("Bitte eintragen, was zu prüfen ist.")
            return
        win = self.win
        win.keep_note()
        if self.point:
            self.point.update(got)
        else:
            home = self.lists[max(0, self.cmb.current())] or win.plan.make(planlists.OWN)
            home["on"] = True
            self.point = win.plan.add(list=home["id"], **got)
        win.save()
        self.destroy()
        win.fill(self.point["id"])
