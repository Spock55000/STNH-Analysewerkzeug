"""
Fälle für die Benchmarks (bench.py): laden, prüfen, ob es den Fehler in der Mod noch gibt, und Antworten bewerten. Alles ohne KI.

Jeder Fall ist eine Datei in benchmarks/faelle:
  k01–k20   erfundene Staatselemente, brauchen keine Mod und veralten nie
  m01–m20   echte Staatselemente. „marken“ sind Prüfsummen über Skript und Texte, bei denen die Lösung stimmt, „geprueft“ die Mod-Versionen dazu
  a1 …      Analysen. „muster“ sind Gruppen von Suchmustern für die Ursache, „bedingungen“ sagen, woran man den Fehler in der Mod erkennt

Neue Prüfsummen für eine von Hand nachgeprüfte Mod-Version trägt „python benchcases.py“ in die Fälle ein.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import bugsearch
import civics
import scanner
import sweepbase

FOLDER = Path(__file__).resolve().parent / "benchmarks" / "faelle"
SMALL, MIDDLE, BIG = "klein", "mittel", "groß"
SIZES = (SMALL, MIDDLE, BIG)
ROUNDS = {BIG: 3}                                # sonst einmal
FIRST = ("a1", "a4", "a5")                       # diese Analysen gehören schon zu „mittel“

FOUND, MISSED, ALARM, FINE, SILENT = "Fehler gefunden", "Fehler übersehen", "falscher Alarm", "richtig als in Ordnung erkannt", "nicht beantwortet"
RIGHT, PARTLY, WRONG, GAP = "richtig", "teilweise richtig", "falsch", "Belege fehlen"
GOOD = {FOUND, FINE, RIGHT}


@dataclass
class Case:
    id: str
    data: dict

    @property
    def analysis(self) -> bool:
        return self.data["art"] == "analyse"

    @property
    def own(self) -> bool:
        """Erfunden, hängt nicht an der Mod."""
        return "skript" in self.data

    @property
    def key(self) -> str:
        return self.data.get("schluessel", "")

    @property
    def title(self) -> str:
        return self.data.get("titel") or self.data.get("texte", {}).get("german", {}).get(self.key) or self.key

    @property
    def mark(self) -> str:
        """Prüfsumme des Falls selbst. Nur Läufe mit denselben Fällen lassen sich vergleichen."""
        return digest({k: v for k, v in self.data.items() if k not in ("marken", "geprueft")})


def digest(x) -> str:
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def load(folder: Path = FOLDER) -> dict[str, Case]:
    """Kaputte Dateien fehlen einfach."""
    out = {}
    for f in sorted(folder.glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            if d["art"] in ("eintrag", "analyse"):
                out[d["id"]] = Case(d["id"], d)
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return out


def of_size(cases: dict[str, Case], size: str) -> list[Case]:
    return [c for c in cases.values() if c.own or size != SMALL and (not c.analysis or size == BIG or c.id in FIRST)]


# --------------------------------------------------------------------------
# Die Einträge, wie die Großprüfung sie sieht
# --------------------------------------------------------------------------

def world(cases: list[Case]) -> civics.World:
    """Kleine Welt nur aus den erfundenen Einträgen."""
    texts: dict[str, dict] = {"english": {}, "german": {}}
    scripts, seats, used = [], [], {}
    for c in cases:
        d = c.data
        scripts += d["skript"]
        seats += d.get("posten", [])
        used[c.key] = list(d.get("fragt", []))
        for lang, entries in d["texte"].items():
            texts[lang] |= {k: scanner.LocEntry(k, v, "bench.yml", 1, "mod") for k, v in entries.items()}
    lines = {civics.FOLDER + "bench.txt": scripts, civics.SEATS + "bench.txt": seats}
    w = civics.World(civics.collect(lines), texts, lines, {})
    w.seats, w.used = civics.seats_of(lines), used
    return w


def civic_mark(w: civics.World, c: sweepbase.Item) -> str:
    """Prüfsumme über alles, worauf sich die Lösung stützt: Skript, Texte, Ratsposten und die Dateien, die danach fragen."""
    keys = [c.key, c.key + "_desc", *civics.tooltips(c)]
    return digest([sweepbase.short(c.body), [[sweepbase.said(w, lang, k) for k in keys] for lang in ("english", "german")],
                   [[s.key, sweepbase.short(s.body)] for s in w.seats.get(c.key, [])], sorted(w.used.get(c.key, []))])


# --------------------------------------------------------------------------
# Gibt es den Fehler noch?
# --------------------------------------------------------------------------

@dataclass
class Mod:
    """Was die Bedingungen nachschlagen."""
    version: str
    world: civics.World
    lines: dict[str, list[str]]
    texts: dict[str, dict]
    blocks: dict[str, list] = field(default_factory=dict)

    def block(self, file: str, name: str = "", event: str = "") -> str:
        """Eine Datei, ein benannter Block oder ein Event daraus, ohne Kommentare und in einer Zeile."""
        if file not in self.blocks:
            self.blocks[file] = sweepbase.parse("\n".join(self.lines.get(file, [])))
        got = [(k, v) for k, v, *_ in self.blocks[file] if (not name or k == name) and (not event or isinstance(v, list) and ("id", event) in v)]
        return " ".join(sweepbase.short(got).split())


def holds(cond: dict, mod: Mod) -> bool:
    if "text" in cond:
        entry = mod.texts.get("english", {}).get(cond["text"])
        text = entry.text if entry else ""
    else:
        text = mod.block(cond["datei"], cond.get("block", ""), cond.get("event", ""))
    return bool(text) and all(re.search(p, text) for p in cond.get("da", [])) and not any(re.search(p, text) for p in cond.get("nicht", []))


def valid(c: Case, mod: Mod | None) -> bool:
    """Stimmt die Lösung bei dieser Mod-Version noch?"""
    if c.own:
        return True
    if mod is None:
        return False
    if c.analysis:
        return all(holds(x, mod) for x in c.data["bedingungen"])
    item = mod.world.items.get(c.key)
    return item is not None and (mod.version in c.data.get("geprueft", []) or civic_mark(mod.world, item) in c.data.get("marken", []))


# --------------------------------------------------------------------------
# Bewerten
# --------------------------------------------------------------------------

def judge_entry(c: Case, found: list[dict] | None) -> str:
    """found: was sweep.read zu diesem Eintrag übrig ließ, None ohne Antwort. Es zählt nur, ob ein Fehler gemeldet wurde."""
    if found is None:
        return SILENT
    return (FOUND if found else MISSED) if c.data["fehler"] else (ALARM if found else FINE)


def cause(answer: str) -> str:
    """Abschnitt „Ursache“, sonst leer."""
    m = re.search(r"^#+[ \t]*\**Ursache\b[^\n]*\n(.*?)(?=^#+[ \t]*\S|\Z)", answer, re.S | re.M)
    return m.group(1).strip() if m else ""


def judge_analysis(c: Case, answer: str) -> str:
    if not answer.strip():
        return SILENT
    gap = bool(bugsearch.missing_evidence(answer))
    if c.data.get("richtig") == GAP:
        return RIGHT if gap else WRONG
    if gap:
        return GAP
    text = cause(answer)
    hits = [any(re.search(p, text, re.I | re.S) for p in group) for group in c.data["muster"]]
    return RIGHT if all(hits) else PARTLY if any(hits) else WRONG


def main() -> int:
    """Prüfsummen der installierten Mod eintragen, aber nur für Versionen, die als geprüft im Fall stehen."""
    import deps
    import gui
    import report
    cfg = gui.load_config()
    root, game = Path(cfg["mod_root"]), Path(cfg["game_root"])
    version = report.mod_hash(gui.read_beta_version(root))
    index = scanner.build_loc_index(root, game)
    w = civics.build(deps.Index(bugsearch.ModSearch(root, index, game), game), index, game)
    n = 0
    for c in load().values():
        if version in c.data.get("geprueft", []) and c.key in w.items and (mark := civic_mark(w, w.items[c.key])) not in c.data["marken"]:
            c.data["marken"].append(mark)
            (FOLDER / f"{c.id}.json").write_text(json.dumps(c.data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
            n += 1
    print(f"Mod-Version {version}: {n} neue Prüfsummen eingetragen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
