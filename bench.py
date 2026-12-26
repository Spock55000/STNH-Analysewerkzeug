"""
Benchmarks: Wie gut arbeiten die lokalen KIs? Fälle mit bekannter Lösung (benchcases.py), Lauf, Bewertung ohne KI. Fenster: benchpage.py.

  Run     ein Modell mit einer Größe. Steht in benchmarks/ergebnisse, gespeichert wird nach jeder Aufgabe
  Engine  arbeitet Läufe nacheinander ab, im Hintergrund. Hört sofort auf, sobald Stellaris startet

Claude wird hier nie gefragt, und keine KI bewertet eine andere.
"""
from __future__ import annotations

import collections
import json
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import benchcases as bc
import bugsearch
import civics
import hardware
import localtools
import osinfo
import report as rp
import sweep
import winhelp

FORMAT = 1
TEMPERATURE = 0.2                                # wie im normalen Betrieb, siehe gui._ollama_turn
PACK = sweep.SIZE
LOCK = threading.Lock()                          # der Lauf schreibt, das Fenster liest dieselben Dateien
NO_TEXT = re.compile(r"embed|\bbge\b|minilm", re.I)
PICTURES = re.compile(r"\bvl\b|vl:|-vl|vision|llava|\bocr\b|moondream|bakllava", re.I)


def suits(name: str, abilities: set[str], vision_model: str = "") -> bool:
    """Schreibt das Modell Texte und ist nicht nur für Bilder da?"""
    return ("completion" in abilities if abilities else not NO_TEXT.search(name)) and name != vision_model and not PICTURES.search(name)


# --------------------------------------------------------------------------
# Ollama
# --------------------------------------------------------------------------

def ask_json(url: str, path: str) -> dict:
    try:
        with urllib.request.urlopen(url.rstrip("/") + path, timeout=5) as r:
            d = json.loads(r.read().decode("utf-8"))
        return d if isinstance(d, dict) else {}
    except (urllib.error.URLError, OSError, ValueError):
        return {}


def models(url: str) -> dict[str, dict]:
    """Name -> Prüfsumme, Größe und Quantisierung, so wie Ollama es nennt."""
    out = {}
    for m in ask_json(url, "/api/tags").get("models") or []:
        d = m.get("details") or {}
        out[m.get("name", "")] = {"digest": str(m.get("digest", ""))[:12], "bytes": int(m.get("size") or 0), "params": str(d.get("parameter_size", "")), "quant": str(d.get("quantization_level", ""))}
    return out


# --------------------------------------------------------------------------
# Ein Lauf
# --------------------------------------------------------------------------

class Run:
    def __init__(self, data: dict, file: Path | None = None):
        self.d, self.file = data, file

    @classmethod
    def new(cls, folder: Path, model: str, info: dict, size: str, cases: list[bc.Case], outdated: list[str], batch: str, **about) -> "Run":
        folder.mkdir(parents=True, exist_ok=True)
        base = f"{batch}_{re.sub(r'[^A-Za-z0-9.]+', '-', model).strip('-')}_{bc.SIZES.index(size) + 1}"
        file, n = folder / f"{base}.json", 2
        while file.exists():
            file, n = folder / f"{base}_{n}.json", n + 1
        d = {"format": FORMAT, "id": file.stem, "when": time.strftime("%Y-%m-%d %H:%M"), "size": size, "model": {"name": model, **info}, "cases": {c.id: c.mark for c in cases},
             "outdated": {i: about.get("mod", "") for i in outdated}, "tasks": {}, "stops": 0, "load_s": None, "gpu": None, "done": False, "error": "", **about}
        run = cls(d, file)
        run.save()
        return run

    @classmethod
    def read(cls, file: Path) -> "Run | None":
        try:
            with LOCK:
                d = json.loads(file.read_text(encoding="utf-8"))
            if d["format"] == FORMAT and d["size"] in bc.SIZES and isinstance(d["tasks"], dict) and isinstance(d["cases"], dict) and isinstance(d["model"]["name"], str):
                return cls(d, file)
        except (OSError, ValueError, KeyError, TypeError):
            pass
        return None

    def save(self) -> None:
        with LOCK:
            new = self.file.with_suffix(".tmp")
            new.write_text(json.dumps(self.d, ensure_ascii=False, indent=1), encoding="utf-8")
            for wait in (.05, .2, .5, 1, 2, 0):              # Windows sperrt die Datei, solange sie jemand liest, z. B. ein Virenscanner
                try:
                    new.replace(self.file)
                    return
                except PermissionError:
                    if not wait:
                        raise
                    time.sleep(wait)

    # ---------- Aufgaben ----------
    @property
    def rounds(self) -> int:
        return bc.ROUNDS.get(self.d["size"], 1)

    def plan(self) -> list[tuple[str, int, list[str]]]:
        """[(Kennung, Durchgang, Fälle)]. Ein Durchgang sind Häppchen mit erfundenen Einträgen, dann mit echten, dann die Analysen."""
        ids = list(self.d["cases"])
        out = []
        for r in range(1, self.rounds + 1):
            for kind in "km":
                part = [i for i in ids if i[0] == kind]
                out += [(f"{r}:{part[n]}", r, part[n:n + PACK]) for n in range(0, len(part), PACK)]
            out += [(f"{r}:{i}", r, [i]) for i in ids if i[0] == "a"]
        return out

    def todo(self) -> list[tuple[str, int, list[str]]]:
        return [t for t in self.plan() if t[0] not in self.d["tasks"]]

    def add(self, tid: str, result: dict) -> None:
        self.d["tasks"][tid] = result
        self.d["done"], self.d["error"] = not self.todo(), ""
        self.save()

    def verdicts(self) -> list[tuple[str, int, str, dict, dict]]:
        """[(Kennung, Durchgang, Fall, Bewertung, Aufgabe)] für alles, was fertig ist."""
        return [(tid, r, c, task["got"][c], task) for tid, r, ids in self.plan() if (task := self.d["tasks"].get(tid)) for c in ids if c in task["got"]]

    def by_hand(self, tid: str, case: str, verdict: str) -> None:
        """Urteil von Hand. Leer = wieder das automatische, das immer gespeichert bleibt."""
        got = self.d["tasks"][tid]["got"][case]
        got.pop("hand", None)
        if verdict and verdict != got["auto"]:
            got["hand"] = verdict
        self.save()


def verdict(got: dict) -> str:
    return got.get("hand") or got["auto"]


def summary(run: Run, only: set[str] | None = None) -> dict:
    """Zahlen für die Tabelle, bewusst ohne Gesamtnote. only: nur diese Fälle zählen."""
    done = [(c, verdict(g), g) for _, _, c, g, _ in run.verdicts() if only is None or c in only]
    count, looks, per_case = collections.Counter(), collections.Counter(), collections.Counter()
    for c, v, _ in done:
        (looks if c[0] == "a" else count)[v] += 1
        per_case[c] += v in bc.GOOD
    entries = [g for c, _, g in done if c[0] != "a"]
    tasks = run.d["tasks"].values()
    wrote = sum(t.get("write_s") or 0 for t in tasks)
    return {"found": count[bc.FOUND], "faults": sum(g["fault"] for g in entries), "alarms": count[bc.ALARM], "fine": sum(not g["fault"] for g in entries),
            "silent": count[bc.SILENT] + looks[bc.SILENT], "quotes": sum(g["dropped"].count(sweep.QUOTE) for g in entries),
            "right": looks[bc.RIGHT], "partly": looks[bc.PARTLY], "gaps": looks[bc.GAP], "analyses": sum(looks.values()),
            "secs": sum(t.get("secs") or 0 for t in tasks), "tps": sum(t.get("out") or 0 for t in tasks) / wrote if wrote else 0.0,
            "steady": collections.Counter(per_case.values()) if run.rounds > 1 else {}}


def load_all(folder: Path) -> list[Run]:
    return sorted((r for f in folder.glob("*.json") if (r := Run.read(f))), key=lambda r: (r.d["when"], r.d["id"]))


# --------------------------------------------------------------------------
# Abarbeiten
# --------------------------------------------------------------------------

class Engine:
    """Läufe nacheinander, im Hintergrund. changed() kommt nach jeder Aufgabe, finished(Text) am Ende, beide im Fenster-Faden."""
    WATCH = .5                                   # Sekunden zwischen zwei Blicken, ob Stellaris gestartet wurde

    def __init__(self, app, runs: list[Run], cases: dict[str, bc.Case], say, changed, finished):
        self.app, self.runs, self.cases, self.say, self.changed, self.finished = app, runs, cases, say, changed, finished
        self.halt = self.game = False                        # nach dieser Aufgabe anhalten? Läuft das Spiel?
        self.over = False
        self.token = None
        self.contexts: dict[str, str] = {}                   # Analyse -> Fundstellen, für alle Modelle dieselben
        self.small = bc.world([c for c in cases.values() if c.own])
        self.real = None

    @staticmethod
    def playing() -> bool:
        return winhelp.running("stellaris.exe")

    def stopped(self) -> bool:
        return self.game or self.app._cancel or self.app._run is not self.token

    def start(self) -> None:
        app = self.app
        self.paths = app._paths()
        app._set_busy(True, "Benchmark läuft …")
        self.token = app._run = object()
        app.ai_target, app.ai_done, app._ai_of, app._apart, app._then = None, None, "", True, None      # gehört zu keinem Fall
        threading.Thread(target=self._watch, daemon=True).start()
        threading.Thread(target=self._work, daemon=True).start()

    def _tell(self, fn, *a) -> None:
        self.app.q.put(("callback", lambda: fn(*a)))

    def _watch(self) -> None:
        """Startet das Spiel, wird die laufende Anfrage sofort abgebrochen: Auf manchen Rechnern gab es dabei Bluescreens."""
        while not self.over:
            if not self.game and self.playing():
                self.game = True
            if self.game:
                try:
                    if sock := self.app._sock:
                        sock.shutdown(2)
                except OSError:
                    pass
            time.sleep(self.WATCH)

    def _work(self) -> None:
        winhelp.stay_awake()
        app, failed, before = self.app, [], ""
        try:
            for run in self.runs:
                if self.halt or self.stopped():
                    break
                model = run.d["model"]["name"]
                if before and before != model:
                    app._ollama_unload(before)
                before = model
                try:
                    self._one(run, model)
                except Exception as exc:  # noqa: BLE001 – das nächste Modell kann trotzdem gehen
                    if self.stopped():
                        break
                    run.d["error"] = str(exc)[:300]
                    failed.append(f"{model}: {str(exc)[:160]}")
                    self._keep(run)
                self._tell(self.changed)
        finally:
            self.over = True
            open_ = [r for r in self.runs if not r.d["done"]]
            for r in open_ if self.halt or self.stopped() else []:
                r.d["stops"] += 1
                self._keep(r)
            if self.game and before:
                app._ollama_unload(before)                   # Platz für das Spiel
            self._tell(self._end, failed, len(open_))

    @staticmethod
    def _keep(run: Run) -> None:
        """Speichern, ohne dass ein voller Datenträger den Rest aufhält."""
        try:
            run.save()
        except OSError:
            pass

    def _end(self, failed: list[str], left: int) -> None:
        text = ("Stellaris wurde gestartet, die laufende Aufgabe ist abgebrochen. Sie wird beim Fortsetzen wiederholt." if self.game else
                "Nicht alles ging:\n" + "\n".join(failed) if failed else "Angehalten. Ein Klick auf „Fortsetzen“ macht an derselben Stelle weiter." if left else "Fertig.")
        if self.app._run is self.token:                      # sonst hat „Abbrechen“ schon aufgeräumt
            self.app._run = None
            self.app._set_busy(False, "Benchmark: " + text.splitlines()[0])
        self.finished(text)

    def _one(self, run: Run, model: str) -> None:
        app, options = self.app, run.d["options"]
        todo = run.todo()
        fixed = {"num_ctx": options["num_ctx"], "temperature": options["temperature"]}
        self.say(f"{model}: wird geladen …")
        t0 = time.time()
        app._usage = {"in": 0, "out": 0, "cached": 0, "turns": 0}
        app._ollama_turn([], model, None, None, self.stopped, fixed)       # ohne Nachricht lädt Ollama nur
        run.d["load_s"] = round(time.time() - t0, 1)
        run.save()
        spent = []
        for n, (tid, r, ids) in enumerate(todo, 1):
            if self.halt or self.stopped():
                return
            rest = f", noch etwa {max(1, round(sum(spent) / len(spent) * (len(todo) - n + 1) / 60))} Minuten" if spent else ""
            self.say(f"{model}: Aufgabe {n} von {len(todo)}{rest}. Gespeichert wird nach jeder.")
            extra = fixed | {"seed": options["seed"] + r - 1}
            result = self._analyse(self.cases[ids[0]], model, extra) if ids[0][0] == "a" else self._entries([self.cases[i] for i in ids], model, extra)
            if self.stopped():
                return
            spent.append(result["secs"])
            run.d["gpu"] = app._usage.get("gpu")
            run.add(tid, result)
            self._tell(self.changed)

    def _ask(self, prompt: str, model: str, extra: dict, reader=None, enough=None) -> dict:
        app = self.app
        app._usage = {"in": 0, "out": 0, "cached": 0, "turns": 0}
        t0 = time.time()
        try:
            answer = app._run_ollama(prompt, model, self.stopped, reader, enough, extra)
        except RuntimeError as exc:
            if type(exc).__name__ != "NoAnswer":             # nur das eine ist ein Ergebnis, alles andere eine Störung
                raise
            answer = ""
        u = app._usage
        return {"secs": round(time.time() - t0, 1), "read_s": round(u.get("read_s", 0), 2), "write_s": round(u.get("write_s", 0), 2), "in": u["in"], "out": u["out"], "answer": answer}

    def _mod(self) -> civics.World:
        """Die Mod einlesen, erst wenn eine Aufgabe sie braucht."""
        if self.real is None:
            self.app._ensure_index(*self.paths)
            self.real = civics.build(self.app.deps_page.index(), self.app.index, self.paths[1])
        return self.real

    def _entries(self, pack: list[bc.Case], model: str, extra: dict) -> dict:
        w = self.small if pack[0].own else self._mod()
        items = [w.items[c.key] for c in pack]
        out = self._ask(sweep.prompt(civics, w, items, "de"), model, extra)
        dropped: list = []
        got = sweep.read(civics, w, items, out["answer"], dropped)
        out["got"] = {c.id: {"auto": bc.judge_entry(c, got.get(c.key)), "fault": bool(c.data["fehler"]), "says": [f"{f['check']}: {f['why']}" for f in got.get(c.key, [])],
                             "dropped": [why for key, why in dropped if key == c.key]} for c in pack}
        return out

    def _analyse(self, c: bc.Case, model: str, extra: dict) -> dict:
        app, (mod, game) = self.app, self.paths
        desc = c.data["beschreibung"]
        if c.id not in self.contexts:
            app._ensure_index(mod, game)
            self.contexts[c.id] = app.look_up(app.plain_ask(desc), game)[0][2]
        can = app._abilities.get(model, set())
        look = bool(app.cfg.get("local_tools", True)) and "tools" in can
        reader = localtools.Reader({"mod": mod, "stellaris": game}, self.stopped) if look else None
        prompt = bugsearch.build_bug_prompt(desc, self.contexts[c.id], with_tools=False, look=look)
        extra = extra | {"num_predict": 2 * localtools.ANSWER + (localtools.THINKING if "thinking" in can else 0)}
        out = self._ask(prompt, model, extra, reader, (lambda answer: bool(reader.looks)) if reader else None)
        out["looks"] = len(reader.looks) if reader else 0
        out["got"] = {c.id: {"auto": bc.judge_analysis(c, out["answer"])}}
        return out


def mod_state(app, paths) -> bc.Mod:
    """Mod einlesen, um zu sehen, welche Fälle es noch gibt. Im Hintergrund aufrufen."""
    app._ensure_index(*paths)
    ix = app.deps_page.index()
    return bc.Mod(rp.mod_hash(app.version), civics.build(ix, app.index, paths[1]), ix.lines, app.index.entries)


def machine() -> dict:
    """Nur Namen und Größen der Bauteile, nichts, woran man jemanden erkennt."""
    return {"gpu": hardware.cards(), "ram": hardware.memory(), "cpu": hardware.cpu(), "system": osinfo.detect()}
