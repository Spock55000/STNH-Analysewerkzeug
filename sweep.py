"""
Großprüfung: einen ganzen Bereich der Mod durchsehen, erst ohne KI, dann in Häppchen mit der lokalen KI. Von selbst wird Claude nie gefragt,
nur auf Knopfdruck zu markierten Zeilen mit „Verdacht“.

  AREAS     die Bereiche. Ein neuer ist ein weiteres Modul, was es braucht, steht in sweepbase.py
  packs     Häppchen: Stufen derselben Eigenschaft bleiben zusammen
  read      Antwort der KI. Was sie nicht wörtlich belegen kann oder nachweislich nicht stimmt, zählt nicht
  second    Antwort von Claude auf die Gegenprüfung
  State     Zwischenstand auf der Platte (grosspruefung/<Fassung>_<Bereich>.json), nach jedem Häppchen gespeichert
  Window    Tabelle, Filter, Start und Halt. Entwürfe entstehen nur aus dem, was markiert ist

„sicher“ heißt: steht so in den Dateien. „Verdacht“ heißt: Eine kleine KI hält es für möglich, oder das Werkzeug hat etwas ohne KI gefunden, das anders gemeint sein kann.
"""
from __future__ import annotations

import hashlib
import json
import re
import threading
import time
import tkinter as tk
from dataclasses import dataclass, field
from pathlib import Path
from tkinter import messagebox, ttk

import cases as cs
import civics
import costs
import councilors
import lang
import places
import report as rp
import traits
import winhelp
from lang import tr
from sweepbase import MAYBE, SURE

AREAS = {"traits": traits, "civics": civics, "councilors": councilors}
MARK = "GROSSPRÜFUNG"                            # daran erkennt das Debug-Protokoll die Anfrage, siehe gui.complete
AUTO = "sweep"                                   # Kennzeichen im gespeicherten Fall
SAYS = ("bestätigt", "widerlegt", "unklar")      # Urteil von Claude zu einem Verdacht
QUOTE, EXCUSED = "Zitat falsch", "nachweislich falsch"        # warum eine Behauptung der KI nicht zählt
CHECK = 5                                        # Zeilen je Anfrage an Claude: Es sieht zu jeder selbst in den Dateien nach
SIZE, MOST = 10, 13                              # Einträge je Häppchen; mehr nur, um Stufen nicht zu trennen
LINE = re.compile(r"^\W*P\s?(\d+)\W*\|(.+)$", re.M)
GONE = re.compile(r"\b(?:fehlt|fehlen|existiert nicht|gibt es nicht|nicht vorhanden|missing|does not exist|puuttuu)\b", re.I)
QUOTED = re.compile(r"[„\"“`']([^„\"“”`']{3,60})[“”\"`']")


def packs(things: list) -> list[list]:
    out: list[list] = []
    families: dict[str, list] = {}
    for t in things:
        families.setdefault(t.base, []).append(t)
    for family in families.values():
        for i in range(0, len(family), MOST):
            part = family[i:i + MOST]
            if not out or (len(out[-1]) >= SIZE) or len(out[-1]) + len(part) > MOST:
                out.append([])
            out[-1] += part
    return out


def prompt(area, world, pack: list, language: str = "") -> str:
    """language: Sprache der Antwort, sonst die der Oberfläche."""
    asked = "\n".join(f"{k}: {question}" for k, (_, question, _) in area.CHECKS.items())
    items = "\n\n".join(f"## P{n}\n{area.tell(world, t)}" for n, t in enumerate(pack, 1))
    return f"""{MARK}: {area.NAME}

Du prüfst Einträge aus der Stellaris-Mod „Star Trek: New Horizons“ gegen eine feste Checkliste. Die meisten sind in Ordnung.
{area.CONTEXT}

CHECKLISTE:
{asked}

Regeln:
- Melde nur, was du mit einem wörtlichen Zitat aus genau diesem Eintrag belegen kannst. Im Zweifel „ok“.
- Behaupte nie, dass etwas in der Mod fehlt. Du siehst nur diese Einträge.
- Das Zitat ist die Stelle, die nicht stimmt. Der Grund sagt, was stattdessen dort stehen müsste.
- Rechtschreibung, Stil und fehlende Übersetzungen sind hier nicht gefragt.

Antworte nur mit Zeilen in dieser Form, für jeden Eintrag mindestens eine, ohne weiteren Text:
P1 | ok
P2 | A | "wörtliches Zitat" | Grund in höchstens 25 Wörtern

Schreibe jeden Grund {lang.ANSWER_IN[language or lang.current]}.

Die Einträge ({len(pack)}):

{items}
"""


def known_name(world, text: str) -> bool:
    """Gibt es etwas mit diesem angezeigten Namen oder Schlüssel? Der Schlüssel heißt oft anders als der Text."""
    if not world.low.get("shown"):
        world.low["shown"] = {e.text.strip().lower() for v in world.texts.values() for e in v.values() if len(e.text) < 80} | {k.lower() for v in world.texts.values() for k in v}
    return text.strip().lower() in world.low["shown"]


def read(area, world, pack: list, answer: str, dropped: list | None = None) -> dict[str, list[dict]]:
    """Schlüssel -> Verdachtsfälle. Wozu nichts Brauchbares dasteht, der Schlüssel fehlt. dropped: bekommt (Schlüssel, Grund) jeder Behauptung, die nicht zählt."""
    dropped = [] if dropped is None else dropped
    out: dict[str, list[dict]] = {}
    flat = lambda s: " ".join(re.sub(r"[\"„“”`]", "", s).split()).lower()
    for m in LINE.finditer(answer):
        n, parts = int(m.group(1)), [p.strip() for p in m.group(2).strip().strip("|").split("|")]
        if not 1 <= n <= len(pack):
            continue
        t, letter = pack[n - 1], parts[0].strip("*() ").upper()[:1]
        if parts[0].strip("*() .").lower() == "ok":
            out.setdefault(t.key, [])
        elif letter in area.CHECKS and len(parts) >= 3:
            found = out.setdefault(t.key, [])                # beantwortet ist es, auch wenn die Behauptung gleich durchfällt
            quote, why = parts[1].strip(" \"„“”`"), " ".join(parts[2].split())[:240]
            if len(flat(quote)) < 4 or flat(quote) not in flat(area.tell(world, t)):
                dropped.append((t.key, QUOTE))
                continue
            if area.excused(world, t, letter):
                dropped.append((t.key, EXCUSED))
                continue
            if GONE.search(why) and any(known_name(world, q) for q in QUOTED.findall(why)):
                dropped.append((t.key, EXCUSED))
                continue                                     # „X fehlt“, dabei gibt es X unter einem anderen Schlüssel
            if not any(f["check"] == letter for f in found):
                found.append({"check": letter, "quote": quote[:200], "why": why})
    return out


def second_prompt(area, world, pack: list) -> str:
    """pack: Zeilen der Tabelle. Claude darf in Mod und Grundspiel lesen."""
    items = []
    for n, g in enumerate(pack, 1):
        said = "\n".join(f"- {r['key']} ({r['place']}): {r['note']}" + (f" Zitat: {r['quote']}" if r.get("quote") else "") for r in g.rows[:6])
        items.append(f"## P{n}\n{'Vom Werkzeug ohne KI gefunden' if g.own else 'Behauptung der lokalen KI'} ({g.kind}):\n{said}\n\nEintrag:\n" + "\n\n".join(area.tell(world, world.items[r["key"]]) for r in g.rows[:3]))
    return f"""{MARK}, Gegenprüfung: {area.NAME}

Es geht um Verdachtsfälle in der Stellaris-Mod „Star Trek: New Horizons“. Bei jedem steht, woher er kommt: von einer kleinen lokalen KI, viele ihrer Behauptungen sind falsch, oder vom Werkzeug selbst, das ohne KI nur an bestimmten Stellen nachsieht. Prüfe jeden streng nach.
Der Arbeitsordner ist die Mod, das Grundspiel liegt daneben. Sieh mit Grep und Read nach, statt zu raten: Die Wirkung kann in Events, Bausteinen (inline_scripts) oder anderen Dateien stehen.
{area.CONTEXT}

Urteile:
BESTÄTIGT: Es ist wirklich ein Fehler, du kannst ihn mit Datei und Zeile belegen.
WIDERLEGT: Es stimmt nicht, oder es ist normal und so gewollt.
UNKLAR: Aus den Dateien nicht zu entscheiden.

Antworte am Ende nur mit einer Zeile je Punkt, in genau dieser Form:
P1 | BESTÄTIGT | Grund in höchstens 40 Wörtern, mit Datei und Zeile

Schreibe jeden Grund {lang.ANSWER_IN[lang.current]}.

Die Punkte ({len(pack)}):

""" + "\n\n".join(items)


def second(pack: list, answer: str) -> list[tuple]:
    """[(Zeile, Urteil, Grund)]. Wozu nichts Brauchbares dasteht, das bleibt offen."""
    out = {}
    for m in LINE.finditer(answer):
        n, parts = int(m.group(1)), [p.strip() for p in m.group(2).strip().strip("|").split("|", 1)]
        said = next((s for s in SAYS if parts[0].strip("*() ").lower().startswith(s)), "")
        if 1 <= n <= len(pack) and said:
            out[n] = (pack[n - 1], said, " ".join(parts[1].split())[:500] if len(parts) > 1 else "")
    return list(out.values())


# --------------------------------------------------------------------------
# Zwischenstand
# --------------------------------------------------------------------------

class State:
    def __init__(self, file: Path):
        self.file, self.sure, self.items, self.version, self.total, self.skipped = Path(file), [], {}, "", 0, 0
        try:
            d = json.loads(self.file.read_text(encoding="utf-8"))
            self.sure, self.items = [x for x in d["sure"] if isinstance(x, dict)], {k: v for k, v in d["items"].items() if isinstance(v, dict)}
            self.version, self.total = str(d.get("version", "")), int(d.get("total", 0))
            self.skipped = int(d.get("skipped", 0))
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            self.sure, self.items = [], {}

    def save(self) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        new = self.file.with_suffix(".tmp")
        new.write_text(json.dumps({"version": self.version, "total": self.total, "skipped": self.skipped, "sure": self.sure, "items": self.items}, ensure_ascii=False, indent=1), encoding="utf-8")
        new.replace(self.file)

    def checked(self, area, world, version: str) -> None:
        """Ergebnis der Prüfung ohne KI. Was es nicht mehr gibt, fällt auch bei der KI weg. Urteile von Claude bleiben, solange der Eintrag derselbe ist."""
        same = lambda f: (f.get("kind"), f.get("key"), f.get("cause"), f.get("mark"))
        judged = {same(f): f["claude"] for f in self.sure if f.get("claude")}
        self.sure = [{"level": f.level, "kind": f.kind, "key": f.key, "cause": f.cause, "note": f.note, "english": f.english, "place": f.place or f"{world.items[f.key].file}:{world.items[f.key].line}",
                      "name": area.said(world, "german", world.items[f.key].base) or area.said(world, "english", world.items[f.key].base)} for f in area.sure(world)]
        for f in self.sure:
            if f["level"] == MAYBE:
                f["mark"] = self.mark(area, world, world.items[f["key"]])
                if said := judged.get(same(f)):
                    f["claude"] = said
        self.items = {k: v for k, v in self.items.items() if k in world.items}
        self.version, self.total, self.skipped = version, len(world.items), world.skipped
        self.save()

    @staticmethod
    def mark(area, world, t) -> str:
        return hashlib.sha1(area.tell(world, t).encode()).hexdigest()[:16]

    def todo(self, area, world) -> list:
        """Noch nicht geprüft, oder seitdem geändert."""
        return [t for t in sorted(world.items.values(), key=lambda t: (t.file, world.items[t.base].line, t.tier, t.line)) if self.items.get(t.key, {}).get("mark") != self.mark(area, world, t)]

    def add(self, area, world, got: dict[str, list[dict]], model: str) -> None:
        for key, found in got.items():
            t = world.items[key]
            self.items[key] = {"mark": self.mark(area, world, t), "model": model, "base": t.base, "place": f"{t.file}:{t.line}", "found": found,
                               "name": area.said(world, "german", t.base) or area.said(world, "english", t.base)}
        self.save()

    def judged(self, got: list[tuple]) -> None:
        """Urteile von Claude dort festhalten, wo der Verdacht steht. Wird der Eintrag neu geprüft, fallen sie mit ihm weg."""
        for g, said, why in got:
            for r in g.rows:
                r["claude"] = r["found"]["claude"] = {"says": said, "why": why}
        self.save()


@dataclass
class Group:
    """Eine Zeile der Tabelle: Funde mit derselben Ursache."""
    level: str
    kind: str
    cause: str
    rows: list[dict] = field(default_factory=list)          # key, name, note, place, english
    known: str = ""                                         # Fall, der genau das schon abdeckt

    @property
    def title(self) -> str:
        names = list(dict.fromkeys(r["name"] or r["key"] for r in self.rows))
        return names[0] + (f"  (+{len(names) - 1})" if len(names) > 1 else "")

    @property
    def own(self) -> bool:
        """Ohne KI gefunden, vom Werkzeug selbst."""
        return "quote" not in self.rows[0]

    @property
    def says(self) -> str:
        """Urteil von Claude, leer, solange auch nur ein Teil der Zeile ungeprüft ist."""
        got = [r.get("claude") or {} for r in self.rows]
        return got[0].get("says", "") if all(got) else ""

    def ids(self) -> dict[str, str]:
        return {f"{AUTO} {self.level} {self.kind} {self.cause}".lower(): self.rows[0]["key"]}


def groups(area, state: State) -> list[Group]:
    out: dict[tuple, Group] = {}
    own: dict[tuple, dict] = {}                              # Verdacht ohne KI: Meldet ihn die lokale KI auch, bleibt es bei der einen Zeile
    for f in state.sure:
        level = f.get("level", SURE)                         # fehlt in Ständen bis 1.96.0
        row = {**f, "found": f}
        out.setdefault((level, f["kind"], f["cause"]), Group(level, f["kind"], f["cause"])).rows.append(row)
        if level == MAYBE:
            own[f["kind"], f["key"]] = row
    for key, item in state.items.items():
        for f in item.get("found", []):
            if f.get("check") in area.CHECKS:
                kind, _, english = area.CHECKS[f["check"]]
                if row := own.get((kind, key)):
                    row["also"] = f"{f['why']} Zitat: {f['quote']}"
                    if item.get("mark") == row.get("mark"):
                        row["claude"] = row.get("claude") or f.get("claude")
                    continue
                out.setdefault((MAYBE, kind, item["base"]), Group(MAYBE, kind, item["base"])).rows.append(
                    {"key": key, "name": item.get("name", ""), "note": f["why"], "place": item.get("place", ""), "english": english, "quote": f["quote"], "claude": f.get("claude"), "found": f})
    return sorted(out.values(), key=lambda g: (g.level != SURE, g.kind, g.title.lower()))


# --------------------------------------------------------------------------
# Entwürfe
# --------------------------------------------------------------------------

def draft(area, g: Group, version: str, edition: str) -> dict:
    """Beschreibung deutsch, Bericht englisch. Ein Verdacht bleibt als solcher zu erkennen."""
    sure, first, many = g.level == SURE, g.rows[0], len(g.rows) > 1
    shown = g.rows[:15]
    desc = [f"{g.kind}: {g.title}", "", "Von der Großprüfung ohne KI gefunden, steht so in den Dateien." if sure else
            ("Verdacht aus der Großprüfung, ohne KI gefunden" if g.own else "Verdacht der lokalen KI aus der Großprüfung") + (f", von Claude gegengeprüft: {g.says}. {first['claude']['why']}" if g.says else ", noch nicht bestätigt."), ""]
    desc += [f"- {r['key']} ({r['place']}): {r['note']}" + (f" Zitat: {r['quote']}" if r.get("quote") else "") + (f"\n  Die lokale KI meldet dasselbe: {r['also']}" if r.get("also") else "") for r in shown]
    desc += [f"- dazu {len(g.rows) - len(shown)} weitere"] if len(g.rows) > len(shown) else []
    source = "found by a script check" if sure else "suspicion raised by " + ("a script check" if g.own else "a small local AI") + (f", confirmed by {'an' if g.own else 'a second'} AI" if g.says == SAYS[0] else ", not confirmed yet")
    problem = [f"{area.ENGLISH}{'s' if many else ''}: {source}."]
    problem += [f"- `{r['key']}` ({r['place']}): {r['english']}" for r in shown] + ([f"- and {len(g.rows) - len(shown)} more"] if len(g.rows) > len(shown) else [])
    file, _, line = first["place"].rpartition(":")
    return {"when": time.strftime("%Y-%m-%d %H:%M"), "title": desc[0], "desc": "\n".join(desc).strip(), "status": "Entwurf", "auto": AUTO, "log_ids": g.ids(),
            "terms": ", ".join(dict.fromkeys(r["key"] for r in g.rows[:5])),
            "task": "Prüfe, ob das wirklich ein Fehler ist oder so gewollt sein kann. Vergleiche mit dem Grundspiel.",
            "bugreport": {"edition": edition, "vars": {"title": f"{area.ENGLISH} {first['key']}: {first['english'].split('. ')[0]}"[:90], "what_where": f"{file}, line {line}", "mod_version": version},
                          "txt": {"problem": "\n".join(problem)}}}


def create(area, chosen: list[Group], folder: Path, version: str, edition: str) -> list[str]:
    out = []
    folder.mkdir(exist_ok=True)
    for g in chosen:
        if not g.known:
            cid = cs.new_id(folder)
            (folder / f"{cid}.json").write_text(json.dumps(draft(area, g, version, edition), ensure_ascii=False, indent=1), encoding="utf-8")
            out.append(cid)
    return out


# --------------------------------------------------------------------------
# Fenster
# --------------------------------------------------------------------------

class Window(tk.Toplevel):
    COLUMNS = (("level", "Sicherheit", 90, False), ("kind", "Art", 140, False), ("name", "Name", 270, True), ("n", "Anzahl", 65, False), ("note", "Bemerkung", 420, True), ("claude", "Claude", 90, False), ("known", "Schon ein Fall?", 170, True))
    ALL = "alle"
    WAIT = 15                                    # Sekunden zwischen zwei Blicken, ob Stellaris noch läuft

    def __init__(self, app):
        super().__init__(app)
        self.app, self.found, self.world = app, [], None
        self.stop = False
        self.title("Großprüfung")
        s = app.scale
        places.remember(app, self, "sweep", (int(1280 * s), int(720 * s)))
        self.minsize(int(860 * s), int(460 * s))
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, style="Muted.TLabel", text="Sieht einen ganzen Bereich der Mod durch. „sicher“ steht so in den Dateien, dafür braucht es keine KI. „Verdacht“ kommt meist von der lokalen KI und kann falsch sein. "
                               "Claude prüft nur nach, was du markierst, und nur auf Knopfdruck.")).pack(fill="x")
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(8, 4))
        ttk.Label(row, text="Bereich:").pack(side="left")
        self.cmb_area = ttk.Combobox(row, state="readonly", width=24, values=[tr(a.NAME) for a in AREAS.values()])
        self.cmb_area.current(0)
        self.cmb_area.bind("<<ComboboxSelected>>", lambda e: self.load())
        self.cmb_area.pack(side="left", padx=(4, 10))
        self.btn_sure = ttk.Button(row, text="▶ Prüfen, ohne KI", style="Accent.TButton", command=self.run)
        self.btn_sure.pack(side="left")
        self.btn_ai = ttk.Button(row, text="🖥 Mit der lokalen KI prüfen", command=self.run_ai)
        self.btn_ai.pack(side="left", padx=6)
        self.btn_stop = ttk.Button(row, text="⏹ Nach diesem Häppchen anhalten", command=self.halt, state="disabled")
        self.btn_stop.pack(side="left")
        self.badge = ttk.Label(row, text="", style="Badge.TLabel")
        self.badge.pack(side="right")
        self.var_state = tk.StringVar(self)
        app._wrapped(ttk.Label(f, textvariable=self.var_state)).pack(fill="x")
        self.bar = ttk.Progressbar(f, maximum=1)
        self.bar.pack(fill="x", pady=(4, 6))
        find = ttk.Frame(f)
        find.pack(fill="x", pady=(0, 4))
        self.cmb_level = ttk.Combobox(find, state="readonly", width=12, values=[tr(x) for x in (self.ALL, SURE, MAYBE)])
        self.cmb_level.current(0)
        self.cmb_kind = ttk.Combobox(find, state="readonly", width=20)
        for text, box in (("Sicherheit:", self.cmb_level), ("Art:", self.cmb_kind)):
            ttk.Label(find, text=text).pack(side="left")
            box.pack(side="left", padx=(4, 10))
            box.bind("<<ComboboxSelected>>", lambda e: self.fill())
        ttk.Label(find, text="Suche:").pack(side="left")
        self.var_search = tk.StringVar(self)
        ttk.Entry(find, textvariable=self.var_search, width=30).pack(side="left", padx=4)
        self.var_search.trace_add("write", lambda *_: self.fill())
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(10, 0))
        self.btn_make = ttk.Button(low, text="Entwürfe anlegen", command=self.make, state="disabled")
        self.btn_make.pack(side="left")
        self.btn_claude = ttk.Button(low, text="☁ Von Claude gegenprüfen", command=self.run_claude, state="disabled")
        self.btn_claude.pack(side="left", padx=6)
        self.var_count = tk.StringVar(self)
        ttk.Label(low, textvariable=self.var_count, style="Muted.TLabel").pack(side="left", padx=10)
        ttk.Button(low, text="Schließen", command=self.close).pack(side="right")
        self.txt = app._textbox(f, height=9)
        self.txt.master.pack(side="bottom", fill="x", pady=(8, 0))
        self.txt.bind("<Destroy>", lambda e: self.txt in app.texts and app.texts.remove(self.txt))
        self.tree = app._tree(f, self.COLUMNS)
        self.tree.tag_configure("off", foreground=app.pal["muted"])
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show())
        self.raw = tk.Text(self)                             # was die KI gerade schreibt, bleibt unsichtbar
        self.protocol("WM_DELETE_WINDOW", self.close)
        app.apply_theme()
        self.load()
        self._look()

    def close(self):
        """Läuft gerade die KI, hört sie nach dem Häppchen auf. Alles Fertige ist gespeichert."""
        self.stop = True
        self.destroy()

    # ---------- Bereich und Zwischenstand ----------
    @property
    def area(self):
        return list(AREAS.values())[self.cmb_area.current()]

    def load(self):
        name = list(AREAS)[self.cmb_area.current()]
        self.state_ = State(self.app.app_dir / "grosspruefung" / f"{self.app.edition}_{name}.json")
        self.world = None
        kinds = list(dict.fromkeys([*self.area.KINDS] + [c[0] for c in self.area.CHECKS.values()]))
        self.kinds = [self.ALL, *kinds]
        self.cmb_kind.configure(values=[tr(k) for k in self.kinds])
        self.cmb_kind.current(0)
        self.regroup()
        self.tell_state()

    def tell_state(self, extra: str = ""):
        st, version, self.extra = self.state_, rp.mod_hash(self.app.version), extra
        done = sum(1 for i in st.items.values())
        text = [f"{st.total} Einträge geprüft ohne KI, {done} davon auch mit der lokalen KI."] if st.version else ["Noch nichts geprüft."]
        if st.version and not st.sure:
            text.append("Ohne KI wurde hier nichts gefunden.")
        if st.version and st.skipped:
            text.append(f"Abgeschaltet und deshalb nicht geprüft: {st.skipped}.")
        if st.version and version and st.version != version:
            text.append(f"Der Stand ist von Mod-Version {st.version}, jetzt gibt es {version}. Neu geprüft wird nur, was sich geändert hat.")
        self.var_state.set("\n".join(text + ([extra] if extra else [])))
        self.bar.configure(maximum=max(1, st.total), value=done)

    def _look(self):
        if self.winfo_exists():
            busy = self.app._busy
            for b in (self.btn_sure, self.btn_ai):
                b.configure(state="disabled" if busy else "normal")
            self.cmb_area.configure(state="disabled" if busy else "readonly")
            self.btn_stop.configure(state="normal" if self.running and not self.stop else "disabled")
            self.after(300, self._look)

    @property
    def running(self) -> bool:
        return self.app._busy and self.app.ai_target is self.raw and self.app._apart

    def _build(self):
        """Mod einlesen, im Hintergrund. Ergebnis gilt, bis es eine neue Mod-Version gibt."""
        app, (mod, game) = self.app, self.paths
        app._ensure_index(mod, game)
        if self.world is None or self.world_of is not app.search:
            app.q.put(("info", "Großprüfung: Lese alle Einträge …"))
            self.world, self.world_of = self.area.build(app.deps_page.index(), app.index, game), app.search
            self.state_.checked(self.area, self.world, rp.mod_hash(app.version))
        return self.world

    def _ready(self) -> bool:
        if self.app._busy:
            return False
        self.paths = self.app._paths()
        if self.paths[1] is None:
            self.var_state.set("Dafür muss unter ⚙ Einstellungen der Stellaris-Ordner stimmen.")
            return False
        return True

    # ---------- Schritt 1: ohne KI ----------
    def run(self):
        if not self._ready():
            return
        app, self.world = self.app, None
        app._set_busy(True, "Großprüfung: Lese alle Einträge …")

        def work():
            try:
                self._build()
                app.q.put(("callback", self._done))
            except Exception as exc:  # noqa: BLE001
                app.q.put(("error", f"Prüfung fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _done(self):
        sure = sum(f["level"] == SURE for f in self.state_.sure)
        self.app._set_busy(False, f"Großprüfung ohne KI: {sure} sichere Funde und {len(self.state_.sure) - sure} mit Verdacht in {self.state_.total} Einträgen.")
        if self.winfo_exists():
            self.regroup()
            self.tell_state()

    # ---------- Schritt 2: lokale KI ----------
    def halt(self):
        self.stop = True
        self.tell_state("Hält nach dem laufenden Häppchen an …")

    def run_ai(self):
        app = self.app
        if not self._ready():
            return
        if not app.engine_ready("ollama"):
            self.tell_state("Es ist kein lokales Modell da. Läuft Ollama?")
            return
        self.stop, area, model = False, self.area, app.cmb_model.get().strip()
        playing = lambda: winhelp.running("stellaris.exe")

        def say(text: str):
            app.q.put(("callback", lambda: self.winfo_exists() and self.tell_state(text)))

        def job(complete) -> str:
            winhelp.stay_awake()                             # gilt, solange dieser Hintergrund-Lauf besteht
            world = self._build()
            app.q.put(("callback", self._more))
            queue = [(p, False) for p in packs(self.state_.todo(area, world))]
            count, left, spent, failed, silent = len(queue), len(queue), 0.0, 0, 0
            while queue and not self.stop and not app._cancel:
                while playing() and not self.stop and not app._cancel:
                    say("Wartet, solange Stellaris läuft. Danach geht es von selbst weiter.")
                    for _ in range(self.WAIT * 5):
                        if self.stop or app._cancel:
                            break
                        time.sleep(.2)
                if self.stop or app._cancel:
                    break
                pack, again = queue.pop(0)
                rest = f", noch etwa {max(1, round(spent / (count - left) * left / 60))} Minuten" if count > left else ""
                say(f"Häppchen {min(count, count - left + 1)} von {count}{rest}. Gespeichert wird nach jedem.")
                t0 = time.time()
                try:
                    answer = complete("ollama", prompt(area, world, pack))
                    failed = 0
                except Exception:  # noqa: BLE001
                    failed += 1
                    if app._cancel or failed >= 2:           # beim zweiten Mal in Folge liegt es nicht am Häppchen
                        raise
                    continue
                got = read(area, world, pack, answer)
                self.state_.add(area, world, got, model)
                if missing := [t for t in pack if t.key not in got]:
                    if again:
                        silent += len(missing)
                    else:                                    # in kleineren Stücken noch einmal, ganz am Schluss
                        queue += [(missing[i:i + 4], True) for i in range(0, len(missing), 4)]
                if not again:
                    spent, left = spent + time.time() - t0, left - 1
                app.q.put(("callback", self._more))
            return f"{silent}"
        app._ai_case, app._extra_dirs = "", []
        app.run_ai("ollama", "", self.raw, self.badge, self._ai_done, job=job, apart=True)

    # ---------- Schritt 3: Claude, nur auf Knopfdruck ----------
    def doubtful(self) -> list[Group]:
        """Markierte Zeilen mit Verdacht, zu denen es noch kein Urteil gibt."""
        return [g for g in self.chosen() if g.level == MAYBE and not g.says]

    @staticmethod
    def requests(n: int) -> int:
        return -(-n // CHECK)

    def run_claude(self):
        app, area, rows = self.app, self.area, self.doubtful()
        if not rows or not self._ready():
            return
        if not app.engine_ready("claude"):
            self.tell_state("Claude Code wurde nicht gefunden.")
            return
        n = self.requests(len(rows))
        if not messagebox.askyesno("Von Claude gegenprüfen", f"Markierte Zeilen mit Verdacht: {len(rows)}\nAnfragen an Claude: {n}\n\nDas kostet Kontingent. Claude sieht dabei in den Dateien von Mod und Grundspiel nach. "
                                   "Nach jeder Anfrage wird gespeichert.", default="no", parent=self):
            return
        self.stop, wanted = False, [self._id(g) for g in rows]
        self.empty = ""

        def job(complete) -> str:
            world = self._build()                            # kann nach einer neuen Mod-Version Einträge streichen
            left = [g for g in groups(area, self.state_) if self._id(g) in wanted and not g.says]
            parts = [left[i:i + CHECK] for i in range(0, len(left), CHECK)]
            for k, pack in enumerate(parts, 1):
                if self.stop or app._cancel:
                    break
                text = f"Claude prüft: Anfrage {k} von {len(parts)}."
                app.q.put(("callback", lambda text=text: self.winfo_exists() and self.tell_state(text)))
                try:
                    answer = complete("claude", second_prompt(area, world, pack))
                except costs.UsedUp as exc:                  # was fertig ist, steht schon im Zwischenstand
                    self.empty = str(exc)
                    break
                self.state_.judged(second(pack, answer))
                app.q.put(("callback", self._more))
            return ""
        app._ai_case, app._extra_dirs, app._paid = "", [], True      # gefragt wurde gerade
        app.run_ai("claude", "", self.raw, self.badge, lambda _: self._claude_done(wanted), job=job, apart=True, reads=True)

    def _claude_done(self, wanted: list[str]):
        if not self.winfo_exists():
            return
        self.badge.configure(text="")
        self.regroup()
        left = [i for i in wanted if i in self.rows and not self.rows[i].says]
        done = [g.says for i, g in self.rows.items() if i in wanted and g.says]
        self.tree.selection_set(left or [i for i in wanted if i in self.rows])
        text = f"Claude: {done.count(SAYS[0])} bestätigt, {done.count(SAYS[1])} widerlegt, {done.count(SAYS[2])} unklar."
        if left:
            text += f" Übrig sind {len(left)}, sie sind markiert. Ein Klick auf „☁ Von Claude gegenprüfen“ macht dort weiter."
        self.tell_state("\n".join(x for x in (tr(self.empty), tr(text)) if x))
        self.show()

    def _more(self):
        """Ein Häppchen ist fertig."""
        self.raw.winfo_exists() and self.raw.delete("1.0", "end")
        if self.winfo_exists():
            self.regroup()
            self.tell_state(self.extra)

    def _ai_done(self, silent: str):
        if not self.winfo_exists():
            return
        left = self.world and len(self.state_.todo(self.area, self.world))
        self.badge.configure(text="")
        self.regroup()
        self.tell_state((f"Angehalten. Übrig sind {left} Einträge, ein Klick macht dort weiter." if self.stop else
                         f"Fertig, aber zu {left} Einträgen kam keine brauchbare Antwort. Ein Klick fragt nur nach diesen." if left else "Fertig. Alle Einträge sind geprüft."))

    # ---------- Tabelle ----------
    def regroup(self):
        app = self.app
        self.found = groups(self.area, self.state_)
        for g in self.found:
            same = cs.earlier(g.ids(), [c for c in app.known_cases if not c.kind], "")
            g.known = f"{same[0][0].title[:60]} ({same[0][0].status or 'ohne Status'})" if same else ""
        self.fill()

    def visible(self, g: Group) -> bool:
        level, kind = (self.ALL, SURE, MAYBE)[self.cmb_level.current()], self.kinds[max(0, self.cmb_kind.current())]
        text = " ".join([g.kind, g.cause, *(f"{r['key']} {r['name']} {r['note']} {r['place']}" for r in g.rows)]).lower()
        return level in (self.ALL, g.level) and kind in (self.ALL, g.kind) and all(w in text for w in self.var_search.get().lower().split())

    @staticmethod
    def _id(g: Group) -> str:
        return hashlib.sha1("|".join((g.level, g.kind, g.cause)).encode()).hexdigest()[:12]

    def fill(self):
        chosen, top = self.tree.selection(), self.tree.yview()[0]
        self.tree.delete(*self.tree.get_children())
        self.rows = {self._id(g): g for g in self.found if self.visible(g)}
        for i, g in self.rows.items():
            self.tree.insert("", "end", iid=i, tags=("off",) if g.known or g.says == SAYS[1] else (),
                             values=(tr(g.level), tr(g.kind), g.title, len(g.rows), tr(g.rows[0]["note"]), tr(g.says), g.known))
        self.tree.selection_set([i for i in chosen if i in self.rows])
        self.tree.yview_moveto(top)
        self.show()

    def chosen(self) -> list[Group]:
        return [self.rows[i] for i in self.tree.selection() if i in self.rows]

    def show(self):
        sel = self.chosen()
        new = [g for g in sel if not g.known]
        self.btn_make.configure(state="normal" if new and not self.app._busy else "disabled")
        ask = self.doubtful()
        self.btn_claude.configure(text=f"☁ Von Claude gegenprüfen (Anfragen: {self.requests(len(ask))})" if ask else "☁ Von Claude gegenprüfen", state="normal" if ask and not self.app._busy else "disabled")
        count = {x: sum(g.level == x for g in self.found) for x in (SURE, MAYBE)}
        self.var_count.set(("1 Entwurf wird angelegt." if len(new) == 1 else f"{len(new)} Entwürfe werden angelegt, einer je Zeile.") if new else "Dafür gibt es schon einen Fall." if sel else
                           f"{count[SURE]} sichere Zeilen, {count[MAYBE]} mit Verdacht. Mehrere auswählen: Strg oder Umschalt + Klick.")
        g = sel[0] if len(sel) == 1 else None
        said = g and next((r["claude"] for r in g.rows if r.get("claude")), None)
        self.app._set_text(self.txt, "" if g is None else (f"Claude: {tr(said['says'])}. {said['why']}\n\n" if said else "") + "\n".join(f"{r['key']}  ({r['place']})\n   {tr(r['note'])}" + (f"\n   Zitat: {r['quote']}" if r.get("quote") else "") + (f"\n   {tr('Die lokale KI meldet dasselbe')}: {r['also']}" if r.get("also") else "") for r in g.rows[:40]))

    def make(self):
        app, new = self.app, [g for g in self.chosen() if not g.known]
        if not new or app._busy:
            return
        ids = create(self.area, new, app.CASES, rp.mod_hash(app.version), app.edition)
        app.refresh_cases()
        self.regroup()
        app.cases_page.show_auto(ids)
        app.var_info.set("1 Entwurf angelegt. Er ist in „Meldungen“ markiert." if len(ids) == 1 else f"{len(ids)} Entwürfe angelegt. Sie sind in „Meldungen“ markiert.")


def show(app) -> Window:
    win = getattr(app, "_sweep", None)
    if win and win.winfo_exists():
        win.lift()
        return win
    win = app._sweep = Window(app)
    return win
