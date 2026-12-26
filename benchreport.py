"""
Berichte der Benchmarks: speichern, einlesen, vergleichen.

Ein Bericht kann öffentlich werden. Darum entsteht er aus einer festen Liste von Feldern (FIELDS), alles andere fällt weg: keine Antworten der KI
(sie können lange Stücke der Mod enthalten), kein Benutzer- oder Rechnername, kein Pfad, keine Adresse. Beim Einlesen gilt dieselbe Liste, denn die Datei ist fremd.
"""
from __future__ import annotations

import json
import math
import os
import platform
import re
from pathlib import Path

import bench
import benchcases as bc
import cases as cs
import sweep
from lang import tr

NAME, VERSION = "stnh-benchmark", 1
MOST = 1_000_000                                 # Bytes, ein echter Bericht hat rund 30.000
LONG = 120                                       # Zeichen je Text
OUTSIDE = re.compile(r"\w+://\S*|\\\\[^\s\\]+\S*|\b[A-Za-z]:[\\/]\S*|(?<!\w)/(?:home|Users|root|mnt)/\S*|\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b|\blocalhost\b(?::\d+)?", re.I)
HAND = (bc.RIGHT, bc.PARTLY, bc.WRONG, bc.GAP)
AUTO = (bc.FOUND, bc.MISSED, bc.ALARM, bc.FINE, bc.SILENT, *HAND)


class Broken(ValueError):
    """Kein Bericht, oder er ist beschädigt."""


# --------------------------------------------------------------------------
# Nur bekannte Felder
# --------------------------------------------------------------------------

def _text(v) -> str:
    """Eine Zeile reiner Text ohne Pfade, Adressen und den eigenen Namen."""
    if not isinstance(v, str):
        return ""
    text = OUTSIDE.sub("<…>", cs.private(" ".join("".join(c if c.isprintable() else " " for c in v).split())))
    for own in {os.environ.get("USERNAME", ""), os.environ.get("USER", ""), platform.node()}:
        if len(own) > 2:
            text = re.sub(rf"(?<![^\W_]){re.escape(own)}(?![^\W_])", "<…>", text, flags=re.I)
    return text[:LONG]


def _number(v) -> float | int | None:
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 0 <= v < 1e13 else None


def _texts(v) -> list[str]:
    return [t for x in v[:4] if (t := _text(x))] if isinstance(v, list) else []


FIELDS = {"when": _text, "size": _text, "tool": _text, "mod": _text, "edition": _text, "ollama": _text, "stops": _number, "load_s": _number, "gpu": _number, "run": _text,
          "model": {"name": _text, "digest": _text, "bytes": _number, "params": _text, "quant": _text},
          "options": {"num_ctx": _number, "temperature": _number, "seed": _number, "answers": _text, "local_tools": lambda v: v is True},
          "machine": {"gpu": _texts, "ram": _text, "cpu": _text, "system": _text}}
TASK = {"secs": _number, "read_s": _number, "write_s": _number, "in": _number, "out": _number, "looks": _number}


def _pick(d, fields: dict) -> dict:
    d = d if isinstance(d, dict) else {}
    return {k: _pick(d.get(k), f) if isinstance(f, dict) else f(d.get(k)) for k, f in fields.items()}


def _judged(v) -> dict | None:
    if not isinstance(v, dict) or v.get("auto") not in AUTO:
        return None
    out = {"auto": v["auto"]}
    if v.get("hand") in HAND:
        out["hand"] = v["hand"]
    if "fault" in v:
        out |= {"fault": v["fault"] is True, "dropped": [x for x in v.get("dropped", []) if x in (sweep.QUOTE, sweep.EXCUSED)][:20] if isinstance(v.get("dropped"), list) else []}
    return out


def clean(d: dict) -> dict:
    """Alles, was in einen Bericht darf, und sonst nichts."""
    if not isinstance(d, dict) or d.get("size") not in bc.SIZES or not isinstance(d.get("cases"), dict) or not isinstance(d.get("tasks"), dict):
        raise Broken("Das ist kein Bericht der Benchmarks.")
    out = _pick(d, FIELDS)
    known = re.compile(r"[kma]\d{1,3}")
    out["cases"] = {k: v for k, v in list(d["cases"].items())[:300] if known.fullmatch(k) and isinstance(v, str) and re.fullmatch(r"[0-9a-f]{16}", v)}
    out["outdated"] = {k: _text(v) for k, v in list(d.get("outdated", {}).items())[:300] if known.fullmatch(k)} if isinstance(d.get("outdated"), dict) else {}
    out["tasks"] = {}
    for tid, _, ids in bench.Run(out | {"cases": out["cases"]}).plan():
        task = d["tasks"].get(tid)
        if isinstance(task, dict) and isinstance(task.get("got"), dict):
            got = {c: j for c in ids if (j := _judged(task["got"].get(c))) and (c[0] == "a") != ("fault" in j)}
            out["tasks"][tid] = _pick(task, TASK) | {"got": got}
    if not out["model"]["name"] or not out["tasks"]:
        raise Broken("Dem Bericht fehlen Modell oder Ergebnisse.")
    return out


# --------------------------------------------------------------------------
# Speichern
# --------------------------------------------------------------------------

def build(run: bench.Run, name: str = "") -> dict:
    """name: Modellname, falls der echte nicht hinein soll."""
    d = run.d | {"run": key(run)}
    if name:
        d = d | {"model": d["model"] | {"name": name}}
    return {"report": NAME, "version": VERSION} | clean(d)


def key(run: bench.Run) -> str:
    """Kennung eines Laufs, bleibt gleich, egal wie oft er gespeichert oder eingelesen wird."""
    return run.d.get("run") or bc.digest([run.d.get("id"), run.d["when"], run.d["model"].get("digest")])


def file_name(d: dict) -> str:
    return "_".join((d["when"][:10], re.sub(r"[^A-Za-z0-9.]+", "-", d["model"]["name"]).strip("-.") or "modell", d["size"])) + ".json"


def readable(d: dict) -> str:
    """Derselbe Inhalt zum Lesen, als Markdown."""
    run = bench.Run(d)
    z, m, o, pc = bench.summary(run), d["model"], d["options"], d["machine"]
    line = lambda name, *v: f"- **{tr(name)}:** " + ", ".join(str(x) for x in v if x not in ("", None))
    out = [f"# Benchmark: {m['name']}, {tr(d['size'])}", "", line("Datum", d["when"]), line("Fälle", len(d["cases"])),
           line("Fehler gefunden", tr(f"{z['found']} von {z['faults']}")), line("Falsche Alarme", tr(f"{z['alarms']} von {z['fine']}")), line("Zitat falsch", z["quotes"]), line("nicht beantwortet", z["silent"])]
    if z["analyses"]:
        out.append(line("Analysen richtig", tr(f"{z['right']} von {z['analyses']}"), z["partly"] and f"{tr('teilweise richtig')}: {z['partly']}" or ""))
    if z["steady"]:
        out.append(line("Fälle nach richtigen Antworten von drei", *(f"{n}×: {z['steady'].get(n, 0)}" for n in (3, 2, 1, 0))))
    out.append(line("Unterbrochen", d["stops"]))
    hand = [f"{c} ({n}): {g['auto']} → {g['hand']}" for _, n, c, g, _ in run.verdicts() if g.get("hand")]
    if hand:
        out.append(line("Von Hand geändert", *hand))
    if d["outdated"]:
        out.append(line("Überholt und ausgelassen", *d["outdated"]))
    if d["size"] != bc.SMALL:
        out += ["", tr(SKEWED)]
    size = f"{m['bytes'] / 1e9:.1f} GB" if m["bytes"] else ""
    out += ["", f"## {tr('Modell')}", "", line("Name", m["name"]), line("Prüfsumme", m["digest"]), line("Größe", size, m["params"], m["quant"]), line("Kontext", o["num_ctx"]), line("Temperatur", o["temperature"]), line("Seed", o["seed"]),
            line("Ollama", d["ollama"]), "", f"## {tr('Rechner')}", "", line("Grafikkarte", *pc["gpu"]), line("Arbeitsspeicher", pc["ram"]), line("Prozessor", pc["cpu"]), line("Betriebssystem", pc["system"]),
            "", f"## {tr('Tempo')}", "", line("Laden", _secs(d["load_s"])), line("Lesen", _secs(sum(t["read_s"] or 0 for t in d["tasks"].values()))), line("Schreiben", _secs(sum(t["write_s"] or 0 for t in d["tasks"].values()))),
            line("Zusammen", _secs(z["secs"])), line("Token/s", f"{z['tps']:.0f}"), line("Im Grafikspeicher", "" if d["gpu"] is None else f"{d['gpu']:.0f} %"),
            "", f"## {tr('Fassungen')}", "", line("Werkzeug", d["tool"]), line("Mod", d["mod"] or "–", d["edition"] if d["mod"] else ""), line("Format des Berichts", VERSION), "", f"## {tr('Ergebnisse')}", "",
            f"| {tr('Fall')} | {tr('Durchgang')} | {tr('Ergebnis')} | {tr('Prüfsumme')} |", "|---|---|---|---|"]
    out += [f"| {c} | {n} | {tr(bench.verdict(g))}{' (' + tr('von Hand') + ')' if g.get('hand') else ''} | {d['cases'][c]} |" for _, n, c, g, _ in run.verdicts()]
    return "\n".join(out) + "\n"


def _secs(v) -> str:
    return "" if v is None else f"{v:.1f} s"


def save(d: dict, file: Path) -> None:
    file.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    file.with_suffix(".md").write_text(readable(d), encoding="utf-8", newline="\n")


SKEWED = ("Die 20 echten Staatselemente sind schief ausgewählt: Alle hat qwen3.8:27b in der Großprüfung als Verdacht gemeldet. Für einen fairen Vergleich zählen die erfundenen Einträge mehr.")


# --------------------------------------------------------------------------
# Einlesen
# --------------------------------------------------------------------------

def read(file: Path) -> bench.Run:
    """Fremde Datei. Was nicht bekannt ist, bleibt draußen."""
    try:
        if file.stat().st_size > MOST:
            raise Broken("Die Datei ist zu groß für einen Bericht.")
        raw = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError) as exc:
        raise exc if isinstance(exc, Broken) else Broken("Die Datei ist nicht lesbar oder beschädigt.") from exc
    if not isinstance(raw, dict) or raw.get("report") != NAME:
        raise Broken("Das ist kein Bericht der Benchmarks.")
    if raw.get("version") != VERSION:
        raise Broken("Der Bericht hat ein anderes Format, vermutlich aus einer neueren Fassung des Werkzeugs.")
    try:
        d = clean(raw)
        run = bench.Run(d | {"id": "r-" + (d["run"] or bc.digest(d)), "error": ""})
        run.d["done"] = not run.todo()
        bench.summary(run)
        return run
    except (KeyError, TypeError, AttributeError, OverflowError) as exc:
        raise Broken("Die Datei ist nicht lesbar oder beschädigt.") from exc


def take(files: list[Path], folder: Path) -> tuple[int, list[str]]:
    """Berichte übernehmen, bereinigt und in einen eigenen Ordner. Ergibt (Zahl, Meldungen zu Dateien, die nicht gingen)."""
    n, bad = 0, []
    for f in files:
        try:
            run = read(f)
            folder.mkdir(parents=True, exist_ok=True)
            name = bc.digest(run.d["id"])                    # nie ein Name aus der fremden Datei
            (folder / f"{name}.json").write_text(json.dumps({"report": NAME, "version": VERSION} | clean(run.d), ensure_ascii=False, indent=1), encoding="utf-8")
            n += 1
        except (Broken, OSError) as exc:
            bad.append(f"{f.name}: {tr(str(exc)) if isinstance(exc, Broken) else tr('Die Datei ist nicht lesbar oder beschädigt.')}")
    return n, bad


def others(folders: list[Path], own: list[bench.Run]) -> list[bench.Run]:
    """Alle Berichte aus diesen Ordnern, jeden nur einmal. Eigene Läufe gehen vor."""
    seen, out = {key(r) for r in own}, []
    for f in (f for folder in folders for f in sorted(folder.glob("*.json"))):
        try:
            run = read(f)
        except Broken:
            continue
        if key(run) not in seen:
            seen.add(key(run))
            out.append(run)
    return out


# --------------------------------------------------------------------------
# Vergleichen
# --------------------------------------------------------------------------

def common(runs: list[bench.Run]) -> set[str]:
    """Fälle, die alle Läufe in genau derselben Fassung beantwortet haben."""
    sets = []
    for r in runs:
        done = {c for _, _, c, _, _ in r.verdicts()}
        sets.append({(c, r.d["cases"][c]) for c in done})
    return {c for c, _ in set.intersection(*sets)} if sets else set()


def seconds(run: bench.Run, only: set[str]) -> float:
    """Zeit für diese Fälle, je Durchgang. Ein Häppchen zählt anteilig."""
    total = sum((run.d["tasks"][tid]["secs"] or 0) * len(only & set(ids)) / len(ids) for tid, _, ids in run.plan() if tid in run.d["tasks"])
    return total / max(1, len({n for _, n, _, _, _ in run.verdicts()}))


def solved(run: bench.Run, case: str) -> tuple[int, int]:
    got = [bench.verdict(g) in bc.GOOD for _, _, c, g, _ in run.verdicts() if c == case]
    return sum(got), len(got)
