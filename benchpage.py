"""Fenster „Benchmarks“ (bench.py, benchreport.py): Modelle und Größe wählen, laufen lassen, Ergebnisse ansehen und vergleichen."""
from __future__ import annotations

import re
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import bench
import benchcases as bc
import benchreport as br
import places
import report as rp
from lang import tr

AUTO = "automatisch"
HAND = (AUTO, bc.RIGHT, bc.PARTLY, bc.WRONG, bc.GAP)
ABOUT = {bc.SMALL: "20 erfundene Einträge, ohne Mod. Taugt das Modell überhaupt? Auf jedem Rechner gleich.",
         bc.MIDDLE: "Klein, dazu 20 echte Staatselemente und drei Analysen. Der normale Vergleich.",
         bc.BIG: "Mittel, dazu zwei weitere Analysen, alles dreimal. Wie zuverlässig ist das Modell?"}
MINUTES = {bc.SMALL: 1, bc.MIDDLE: 5, bc.BIG: 25}         # geschätzt mit qwen3.8:27b auf einer RTX 4090
SKEWED = br.SKEWED
FINISHED, OPEN = "fertig", "angefangen"
OWN, FOREIGN = "eigener", "eingelesen"
ALL = "alle"
KINDS = {"k": "erfunden", "m": "echt", "a": "Analyse"}


def lasting(secs: float) -> str:
    return f"{secs / 60:.1f} min" if secs >= 60 else f"{secs:.0f} s"


class Window(tk.Toplevel):
    MODELS = (("use", "Dabei", 60, False), ("name", "Modell", 280, True), ("size", "Größe", 90, False), ("quant", "Quantisierung", 110, False), ("note", "Hinweis", 330, True))
    RUNS = (("model", "Modell", 200, True), ("size", "Größe", 70, False), ("found", "Fehler gefunden", 125, False), ("alarms", "Falsche Alarme", 120, False), ("quotes", "Zitat falsch", 95, False),
            ("right", "Analysen richtig", 160, False), ("secs", "Minuten", 75, False), ("tps", "Token/s", 70, False), ("gpu", "Im Grafikspeicher", 130, False), ("card", "Grafikkarte", 220, True),
            ("mod", "Mod-Version", 95, False), ("state", "Stand", 80, False), ("when", "Datum", 130, False), ("from", "Herkunft", 95, False))
    BOTH = (("case", "Fall", 270, True), ("kind", "Art", 90, False), ("yes", "Gelöst von", 330, True), ("no", "Nicht gelöst von", 330, True))
    TASKS = (("case", "Fall", 270, True), ("round", "Durchgang", 85, False), ("kind", "Art", 90, False), ("want", "Lösung", 130, False), ("got", "Ergebnis", 250, True), ("secs", "Dauer", 70, False))

    def __init__(self, app):
        super().__init__(app)
        self.app, self.cases, self.runs, self.infos = app, bc.load(), {}, {}
        self._others: list[bench.Run] | None = None
        self.folder = app.app_dir / "benchmarks" / "ergebnisse"
        self.title("Benchmarks")
        s = app.scale
        places.remember(app, self, "bench", (int(1320 * s), int(860 * s)))
        self.minsize(int(900 * s), int(600 * s))
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, style="Muted.TLabel", text="Prüft deine lokalen KIs mit Fällen, deren Lösung feststeht. Bewertet wird ohne KI, Claude wird nie gefragt. "
                               "Es gibt absichtlich keine Gesamtnote: Treffer, falsche Alarme und Zeit stehen nebeneinander.")).pack(fill="x")
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(8, 2))
        ttk.Label(row, text="Größe:").pack(side="left")
        self.cmb_size = ttk.Combobox(row, state="readonly", width=10, values=[tr(x) for x in bc.SIZES])
        self.cmb_size.current(0)
        self.cmb_size.bind("<<ComboboxSelected>>", lambda e: self.estimate())
        self.cmb_size.pack(side="left", padx=(4, 10))
        self.btn_start = ttk.Button(row, text="▶ Start", style="Accent.TButton", command=self.start)
        self.btn_start.pack(side="left")
        self.btn_go = ttk.Button(row, text="⏵ Fortsetzen", command=self.go_on, state="disabled")
        self.btn_go.pack(side="left", padx=6)
        self.btn_stop = ttk.Button(row, text="⏹ Nach dieser Aufgabe anhalten", command=self.halt, state="disabled")
        self.btn_stop.pack(side="left")
        self.var_about, self.var_state = tk.StringVar(self), tk.StringVar(self)
        app._wrapped(ttk.Label(f, textvariable=self.var_about, style="Muted.TLabel")).pack(fill="x", pady=(2, 4))
        self.models = app._tree(f, self.MODELS)
        self.models.configure(height=4, selectmode="browse")
        self.models.master.pack_configure(expand=False, fill="x")
        self.models.bind("<ButtonRelease-1>", self._toggle)
        self.models.bind("<space>", self._toggle)
        app._wrapped(ttk.Label(f, textvariable=self.var_state)).pack(fill="x", pady=(6, 0))
        self.bar = ttk.Progressbar(f, maximum=1)
        self.bar.pack(fill="x", pady=(4, 6))
        pan = ttk.PanedWindow(f, orient="vertical")
        pan.pack(fill="both", expand=True)
        top, low = ttk.Frame(pan), ttk.Frame(pan)
        pan.add(top, weight=2)
        pan.add(low, weight=3)
        find = ttk.Frame(top)
        find.pack(fill="x", pady=(0, 4))
        ttk.Label(find, text="Zeige Größe:").pack(side="left")
        self.cmb_show = ttk.Combobox(find, state="readonly", width=10, values=[tr(x) for x in (ALL, *bc.SIZES)])
        self.cmb_show.current(0)
        self.cmb_show.bind("<<ComboboxSelected>>", lambda e: self.refresh())
        self.cmb_show.pack(side="left", padx=(4, 10))
        ttk.Label(find, text="Mehrere auswählen (Strg oder Umschalt + Klick) vergleicht sie.", style="Muted.TLabel").pack(side="left")
        ttk.Button(find, text="Berichte einlesen …", command=self.load_reports).pack(side="right")
        self.btn_save = ttk.Button(find, text="Bericht speichern …", command=self.save_report, state="disabled")
        self.btn_save.pack(side="right", padx=6)
        self.tree = app._tree(top, self.RUNS)
        self.tree.configure(height=5)
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show_run())
        self.var_sum = tk.StringVar(self)
        self.book = ttk.Notebook(low)
        self.book.pack(fill="both", expand=True)
        low, self.page_both = ttk.Frame(self.book), ttk.Frame(self.book)
        self.book.add(low, text="Aufgaben eines Laufs")
        self.book.add(self.page_both, text="Vergleich")
        self._build_both(self.page_both)
        app._wrapped(ttk.Label(low, textvariable=self.var_sum, style="Muted.TLabel")).pack(fill="x", pady=(6, 4))
        texts = ttk.Frame(low)
        texts.pack(side="bottom", fill="x", pady=(6, 0))
        judge = ttk.Frame(texts)
        judge.pack(fill="x")
        ttk.Label(judge, text="Antwort der KI und Lösung nebeneinander", style="Head.TLabel").pack(side="left")
        self.cmb_hand = ttk.Combobox(judge, state="disabled", width=18, values=[tr(x) for x in HAND])
        self.cmb_hand.bind("<<ComboboxSelected>>", lambda e: self.judge())
        self.cmb_hand.pack(side="right")
        ttk.Label(judge, text="Urteil über die Analyse:").pack(side="right", padx=4)
        both = ttk.Frame(texts)
        both.pack(fill="x", pady=(4, 0))
        both.columnconfigure((0, 1), weight=1, uniform="x")
        self.txt_answer, self.txt_right = app._textbox(both, height=8), app._textbox(both, height=8)
        for n, t in enumerate((self.txt_answer, self.txt_right)):
            t.configure(width=20)
            t.master.grid(row=0, column=n, sticky="nsew", padx=(0, 6) if n == 0 else 0)
            t.bind("<Destroy>", lambda e, t=t: t in app.texts and app.texts.remove(t))
        self.tasks = app._tree(low, self.TASKS)
        self.tasks.configure(height=6, selectmode="browse")
        self.tasks.bind("<<TreeviewSelect>>", lambda e: self.show_task())
        self.protocol("WM_DELETE_WINDOW", self.close)
        app.apply_theme()
        self.paint()
        for t in (self.tree, self.tasks):
            t.tag_configure("good", foreground=app.pal["ok"])
            t.tag_configure("bad", foreground=app.pal["bad"])
            t.tag_configure("open", foreground=app.pal["warn"])
        self.ask_models()
        self.fill()
        self.tree.selection_set([i for i, r in self.runs.items() if not r.d["done"]] or list(self.runs)[-1:])
        self.estimate()
        self._look()

    @property
    def engine(self) -> "bench.Engine | None":
        """Läuft gerade etwas? Der Lauf überlebt das Fenster."""
        e = getattr(self.app, "_bench_engine", None)
        return e if e and not e.over else None

    def close(self):
        """Läuft gerade etwas, hört es nach der Aufgabe auf. Alles Fertige ist gespeichert."""
        self.halt()
        self.destroy()

    def _look(self):
        if not self.winfo_exists():
            return
        busy, e = self.app._busy, self.engine
        self.btn_start.configure(state="disabled" if busy or not self.chosen_models() else "normal")
        self.btn_go.configure(state="normal" if not busy and any(self.own(r) and not r.d["done"] for r in self.selected()) else "disabled")
        self.btn_stop.configure(state="normal" if e and not e.halt else "disabled")
        self.btn_save.configure(state="normal" if (r := self.one()) and self.own(r) and r.d["done"] else "disabled")
        self.after(300, self._look)

    def _build_both(self, page: ttk.Frame):
        app = self.app
        self.var_both = tk.StringVar(self)
        app._wrapped(ttk.Label(page, textvariable=self.var_both, style="Muted.TLabel")).pack(fill="x", pady=(6, 4))
        self.canvas = tk.Canvas(page, height=int(110 * app.scale), highlightthickness=0, borderwidth=0)
        self.canvas.pack(fill="x", pady=(0, 6))
        self.canvas.bind("<Configure>", lambda e: self.paint())
        self.both = app._tree(page, self.BOTH)
        self.both.configure(height=6, selectmode="browse")
        self._bars: list[tuple[str, float, str, float, str]] = []

    # ---------- Modelle ----------
    def ask_models(self):
        """Ollama fragen, im Hintergrund: Es ist vielleicht aus oder langsam."""
        app, url = self.app, self.app.cfg["ollama_url"]

        def work():
            got, version = bench.models(url), bench.ask_json(url, "/api/version").get("version", "")
            app.q.put(("callback", lambda: self.winfo_exists() and self.show_models(got, str(version))))
        threading.Thread(target=work, daemon=True).start()

    def show_models(self, got: dict[str, dict], version: str):
        self.infos, self.ollama = got, version
        app = self.app
        self.models.delete(*self.models.get_children())
        for name, i in sorted(got.items()):
            can = app._abilities.get(name, set())
            fits = bench.suits(name, can, app.cfg.get("vision_model", ""))
            note = "schreibt keine Texte oder ist für Bilder gedacht" if not fits else "kann nicht selbst in den Dateien nachsehen" if can and "tools" not in can else ""
            self.models.insert("", "end", iid=name, values=("☑" if fits else "☐", name, f"{i['bytes'] / 1e9:.1f} GB", i["quant"], tr(note)))
        if not got:
            self.var_state.set("Es ist kein lokales Modell da. Läuft Ollama?")
        self.estimate()

    def _toggle(self, e):
        name = self.models.identify_row(e.y) if e.type == tk.EventType.ButtonRelease else self.models.focus()
        if name:
            self.models.set(name, "use", "☐" if self.models.set(name, "use") == "☑" else "☑")
            self.estimate()

    def chosen_models(self) -> list[str]:
        return [i for i in self.models.get_children() if self.models.set(i, "use") == "☑"]

    @property
    def size(self) -> str:
        return bc.SIZES[self.cmb_size.current()]

    def estimate(self):
        n, about = len(self.chosen_models()), [ABOUT[self.size]]
        about.append(f"Geschätzte Dauer je Modell mit qwen3.8:27b auf einer RTX 4090: {MINUTES[self.size]} min. Gewählte Modelle: {n}.")
        if self.size != bc.SMALL:
            about.append(SKEWED)
        self.var_about.set("\n".join(tr(x) for x in about))

    # ---------- Laufen lassen ----------
    def _free(self) -> bool:
        if self.app._busy:
            return False
        if bench.Engine.playing():
            self.var_state.set("Stellaris läuft. Der Benchmark startet nur ohne das Spiel.")
            return False
        return True

    def _about(self, mod: str) -> dict:
        import gui
        app = self.app
        return {"tool": gui.VERSION, "mod": mod, "edition": app.edition, "ollama": self.ollama, "machine": bench.machine(),
                "options": {"num_ctx": int(app.cfg.get("ollama_num_ctx", 32768)), "temperature": bench.TEMPERATURE, "seed": 1, "answers": "de", "local_tools": bool(app.cfg.get("local_tools", True))}}

    def start(self, models: list[str] | None = None, size: str = ""):
        models, size = models or self.chosen_models(), size or self.size
        if not models or not self._free():
            return
        cases = bc.of_size(self.cases, size)
        if size == bc.SMALL:
            return self._begin(models, size, cases, None)
        app = self.app
        paths = app._paths()
        if paths[1] is None:
            self.var_state.set("Dafür muss unter ⚙ Einstellungen der Stellaris-Ordner stimmen.")
            return
        app._set_busy(True, "Benchmark: Sehe nach, welche Fälle es in dieser Mod-Version noch gibt …")
        token = app._run = object()

        def work():
            try:
                mod = bench.mod_state(app, paths)
                app.q.put(("callback", lambda: ready(mod)))
            except Exception as exc:  # noqa: BLE001
                app.q.put(("error", f"Benchmark: Die Mod ließ sich nicht einlesen: {exc}"))

        def ready(mod):
            if app._run is not token:                        # inzwischen abgebrochen
                return
            app._run = None
            app._set_busy(False)
            if self.winfo_exists():
                self._begin(models, size, cases, mod)
        threading.Thread(target=work, daemon=True).start()

    def _begin(self, models: list[str], size: str, cases: list[bc.Case], mod: "bc.Mod | None"):
        there = [c for c in cases if bc.valid(c, mod)]
        gone = [c.id for c in cases if c not in there]
        about, batch = self._about(mod.version if mod else ""), time.strftime("%Y%m%d-%H%M%S")
        runs = [bench.Run.new(self.folder, m, self.infos.get(m, {}), size, there, gone, batch, **about) for m in models]      # alle gleich anlegen: Nach einem Absturz ist klar, was noch fehlt
        self._launch(runs)

    def _launch(self, runs: list[bench.Run]):
        app = self.app
        at = lambda fn, *a: (win := getattr(app, "_bench", None)) and win.winfo_exists() and getattr(win, fn)(*a)      # vielleicht wurde es inzwischen neu geöffnet
        app._bench_engine = bench.Engine(app, runs, self.cases, lambda text: app.q.put(("callback", lambda: at("tell", text))), lambda: at("refresh"), lambda text: at("ended", text))
        app._bench_engine.start()
        self.fill()
        self.tree.selection_set([r.d["id"] for r in runs])

    def go_on(self):
        runs = [r for r in self.selected() if self.own(r) and not r.d["done"]]
        if not runs or not self._free():
            return
        why = self.changes(runs)
        if why:
            if messagebox.askyesno("Benchmark fortsetzen", "Seit dem Anfang hat sich etwas geändert:\n" + "\n".join(f"- {tr(w)}" for w in why)
                                   + "\n\nEin gemischtes Ergebnis wäre nicht vergleichbar. Neu beginnen? Das Angefangene bleibt gespeichert.", default="no", parent=self):
                self.start([r.d["model"]["name"] for r in runs], runs[0].d["size"])
            return
        self._launch(runs)

    def changes(self, runs: list[bench.Run]) -> list[str]:
        """Was seit dem Anfang anders ist, sodass die Reste nicht mehr dazu passen."""
        import gui
        out = []
        now = self.app._paths()[0]
        for r in runs:
            d = r.d
            info = self.infos.get(d["model"]["name"])
            if info is None or info["digest"] != d["model"].get("digest", info["digest"]):
                out.append(f"Modell {d['model']['name']}")
            if any(i not in self.cases or self.cases[i].mark != m for i, m in d["cases"].items()):
                out.append("Fälle des Benchmarks")
            if d["size"] != bc.SMALL and rp.mod_hash(gui.read_beta_version(now)) != d["mod"]:
                out.append("Mod-Version")
            if d["options"] != self._about("")["options"]:
                out.append("Einstellungen der lokalen KI")
        return list(dict.fromkeys(out))

    def halt(self):
        if e := self.engine:
            e.halt = True
            self.tell("Hält nach der laufenden Aufgabe an …")

    # ---------- Meldungen aus dem Lauf ----------
    def tell(self, text: str):
        self.var_state.set(text)
        if e := self.engine:
            todo = sum(len(r.todo()) for r in e.runs)
            total = sum(len(r.plan()) for r in e.runs)
            self.bar.configure(maximum=max(1, total), value=total - todo)

    def refresh(self):
        self.fill()
        self.show_run()

    def ended(self, text: str):
        self.refresh()
        self.var_state.set("\n".join(tr(x) for x in text.splitlines()))
        self.bar.configure(value=0)

    # ---------- Ergebnisse ----------
    def selected(self) -> list[bench.Run]:
        return [self.runs[i] for i in self.tree.selection() if i in self.runs]

    @staticmethod
    def own(r: bench.Run) -> bool:
        """Selbst gelaufen, nicht eingelesen."""
        return r.file is not None

    def state_of(self, r: bench.Run) -> str:
        return FINISHED if r.d["done"] else f"{len(r.d['tasks'])} von {len(r.plan())}"

    def fill(self):
        chosen = self.tree.selection()
        running = {r.d["id"]: r for r in self.engine.runs} if self.engine else {}
        mine = [running.get(r.d["id"], r) for r in bench.load_all(self.folder)]
        if self._others is None:                             # ändern sich nur durch „Berichte einlesen“
            self._others = br.others([self.folder / "eingelesen", self.app.app_dir / "benchmarks" / "berichte"], [])
        known, size = {br.key(r) for r in mine}, (ALL, *bc.SIZES)[self.cmb_show.current()]
        self.runs = {r.d["id"]: r for r in mine + [r for r in self._others if br.key(r) not in known] if size in (ALL, r.d["size"])}
        self.tree.delete(*self.tree.get_children())
        for i, r in self.runs.items():
            d, z = r.d, bench.summary(r)
            self.tree.insert("", "end", iid=i, tags=() if d["done"] else ("open",), values=(
                d["model"]["name"], tr(d["size"]), tr(f"{z['found']} von {z['faults']}"), tr(f"{z['alarms']} von {z['fine']}"), z["quotes"],
                (tr(f"{z['right']} von {z['analyses']}") + (f" (+{z['partly']} {tr('teilweise')})" if z["partly"] else "")) if z["analyses"] else "–",
                f"{z['secs'] / 60:.1f}", f"{z['tps']:.0f}" if z["tps"] else "", f"{d['gpu']:.0f} %" if d.get("gpu") is not None else "", self.card(d), d["mod"], tr(self.state_of(r)), d["when"], tr(OWN if self.own(r) else FOREIGN)))
        self.tree.selection_set([i for i in chosen if i in self.runs])

    @staticmethod
    def card(d: dict) -> str:
        """Grafikkarte ohne Treiber."""
        return " + ".join(re.sub(r", driver .*", "", g) for g in d.get("machine", {}).get("gpu") or [])

    def one(self) -> "bench.Run | None":
        got = self.selected()
        return got[0] if len(got) == 1 else None

    def show_run(self):
        self.compare()
        r, chosen = self.one(), self.tasks.selection()
        self.tasks.delete(*self.tasks.get_children())
        if r is None:
            self.var_sum.set("Einen Lauf auswählen, um seine Aufgaben zu sehen.")
            self.show_task()
            return
        z, d = bench.summary(r), r.d
        text = [f"Nicht beantwortet: {z['silent']}. Behauptungen mit falschem Zitat: {z['quotes']}, sie zählen nicht als Treffer und nicht als Alarm."]
        if d.get("load_s") is not None:
            text.append(f"Laden des Modells: {lasting(d['load_s'])}, nicht in der Dauer enthalten.")
        if z["steady"]:
            text.append("So oft stimmte die Antwort von drei Malen: " + ", ".join(f"{n}× bei {z['steady'].get(n, 0)} Fällen" for n in (3, 2, 1, 0)) + ".")
        if d["size"] != bc.SMALL:
            text.append(SKEWED)
        if d.get("error"):
            text.append(f"Abgebrochen: {d['error']}")
        self.var_sum.set("\n".join(tr(x) for x in text))
        for tid, n, c, got, task in r.verdicts():
            case, v = self.cases.get(c), bench.verdict(got)
            want = "" if case is None else case.data.get("richtig", "Ursache finden") if c[0] == "a" else "Fehler" if got["fault"] else "in Ordnung"
            self.tasks.insert("", "end", iid=f"{tid}|{c}", tags=("good" if v in bc.GOOD else "bad",), values=(
                tr(case.title) if case else c, n, tr(KINDS[c[0]]), tr(want), tr(v) + (f" ({tr('von Hand')})" if got.get("hand") else ""), lasting(task["secs"] or 0) if c[0] == "a" else ""))
        for c, version in d["outdated"].items():
            self.tasks.insert("", "end", iid=f"-|{c}", tags=("open",), values=(tr(self.cases[c].title) if c in self.cases else c, "", tr(KINDS[c[0]]), "", tr(f"überholt seit {version}"), ""))
        self.tasks.selection_set([i for i in chosen if self.tasks.exists(i)])
        self.show_task()

    def _task(self) -> tuple:
        r, sel = self.one(), self.tasks.selection()
        tid, _, c = sel[0].partition("|") if sel else ("", "", "")
        return (r, tid, c) if r and tid in r.d["tasks"] else (None, "", c)

    @staticmethod
    def own_lines(answer: str, n: int) -> str:
        """Was in der Antwort zu einem ganzen Häppchen über Eintrag n steht."""
        return "\n".join(line for line in answer.splitlines() if re.match(rf"\W*P\s?{n}\b", line))

    def show_task(self):
        r, tid, c = self._task()
        case = self.cases.get(c)
        answer = ""
        if r:
            task = r.d["tasks"][tid]
            ids = next(ids for t, _, ids in r.plan() if t == tid)
            if self.own(r):
                answer = task["answer"] if c[0] == "a" else self.own_lines(task["answer"], ids.index(c) + 1)
                answer = answer.strip() or tr("Dazu hat die KI nichts geschrieben.")
            else:
                answer = tr("Antworten stehen nicht in Berichten.")
            if c[0] == "a":
                answer = tr(f"Selbst nachgesehen: {task.get('looks') or 0} Schritte.") + "\n\n" + answer
            elif task["got"][c]["dropped"]:
                answer += "\n\n" + tr("Zählt nicht") + ": " + ", ".join(tr(x) for x in task["got"][c]["dropped"])
        self.app._set_text(self.txt_answer, answer)
        self.app._set_text(self.txt_right, self.solution(case) if case else "")
        analysis = bool(r) and self.own(r) and c[0] == "a"
        self.cmb_hand.configure(state="readonly" if analysis else "disabled")
        self.cmb_hand.set(tr(r.d["tasks"][tid]["got"][c].get("hand") or AUTO) if analysis else "")

    def solution(self, case: bc.Case) -> str:
        d = case.data
        out = [tr("Aufgabe") + ": " + d["beschreibung"]] if case.analysis else []
        out.append(tr("Lösung") + ": " + d["loesung"])
        if d.get("falle"):
            out.append(tr("Falle") + ": " + d["falle"])
        if case.own:
            w = bc.world([case])
            out.append("\n" + bench.civics.tell(w, w.items[case.key]))
        return "\n".join(out)

    # ---------- Vergleichen ----------
    @staticmethod
    def name_of(r: bench.Run, runs: list[bench.Run]) -> str:
        """Modell, bei Gleichheit mit Datum dahinter."""
        name = r.d["model"]["name"]
        return name if sum(x.d["model"]["name"] == name for x in runs) == 1 else f"{name} ({r.d['when'][5:]})"

    def compare(self):
        runs = [r for r in (self.selected() if len(self.selected()) > 1 else self.runs.values()) if r.d["tasks"]]
        same = br.common(runs)
        self.both.delete(*self.both.get_children())
        self._bars = []
        if len(runs) < 2:
            self.var_both.set("Zum Vergleichen braucht es mindestens zwei Läufe.")
        elif not same:
            self.var_both.set("Diese Läufe haben keinen Fall gemeinsam. Wähle oben weniger aus.")
        else:
            most = max(len({c for _, _, c, _, _ in r.verdicts()}) for r in runs)
            text = [f"Verglichen werden {len(runs)} Läufe an den {len(same)} Fällen, die alle in derselben Fassung haben." + (" Alles andere zählt hier nicht mit." if most > len(same) else "")]
            if len({(r.d["options"].get("num_ctx"), r.d["options"].get("temperature"), r.d["options"].get("local_tools")) for r in runs}) > 1:
                text.append("Achtung: Kontext, Temperatur oder das Nachsehen waren nicht überall gleich eingestellt.")
            if any(c[0] == "m" for c in same):
                text.append(SKEWED)
            self.var_both.set("\n".join(tr(x) for x in text))
            longest = max(br.seconds(r, same) for r in runs) or 1
            for r in runs:
                z, secs = bench.summary(r, same), br.seconds(r, same)
                hit = z["found"] / z["faults"] if z["faults"] else 0
                self._bars.append((self.name_of(r, runs), hit, tr(f"{z['found']} von {z['faults']}"), secs / longest, lasting(secs)))
            for c in sorted(same, key=lambda c: ("kma".index(c[0]), int(c[1:]))):
                yes, no = [], []
                for r in runs:
                    n, of = br.solved(r, c)
                    (yes if n * 2 > of else no).append(self.name_of(r, runs) + (f" {n}/{of}" if of > 1 else ""))
                self.both.insert("", "end", iid=c, values=(tr(self.cases[c].title) if c in self.cases else c, tr(KINDS[c[0]]), ", ".join(yes) or "–", ", ".join(no) or "–"))
        self.paint()

    def paint(self):
        """Zwei Balken je Lauf: gefundene Fehler und Dauer."""
        cv, p, s = self.canvas, self.app.pal, self.app.scale
        cv.delete("all")
        cv.configure(bg=p["bg"], height=int((24 + 20 * min(8, len(self._bars))) * s) if self._bars else 1)
        wide = cv.winfo_width()
        name, half = int(260 * s), max(60, (wide - int(260 * s)) // 2)
        for n, head in enumerate((tr("Fehler gefunden"), tr("Dauer"))):
            if self._bars:
                cv.create_text(name + n * half, int(10 * s), text=head, anchor="w", fill=p["muted"], font=("Segoe UI", 9))
        for k, (who, hit, hits, long, secs) in enumerate(self._bars[:8]):
            y = int((30 + 20 * k) * s)
            cv.create_text(0, y, text=who[:38], anchor="w", fill=p["fg"], font=("Segoe UI", 9))
            for n, (part, text, colour) in enumerate(((hit, hits, "ok"), (long, secs, "accent"))):
                x, room = name + n * half, half - int(100 * s)
                cv.create_rectangle(x, y - int(6 * s), x + room, y + int(6 * s), fill=p["field"], outline="")
                cv.create_rectangle(x, y - int(6 * s), x + int(room * part), y + int(6 * s), fill=p[colour], outline="")
                cv.create_text(x + room + int(6 * s), y, text=text, anchor="w", fill=p["fg"], font=("Segoe UI", 9))

    # ---------- Berichte ----------
    def save_report(self):
        r = self.one()
        if r and self.own(r) and r.d["done"]:
            Preview(self, r)

    def load_reports(self):
        files = [Path(p) for p in filedialog.askopenfilenames(parent=self, title="Berichte einlesen", filetypes=[("JSON", "*.json")])]
        if not files:
            return
        n, bad = br.take(files, self.folder / "eingelesen")
        self._others = None
        self.refresh()
        self.var_state.set("\n".join([tr(f"{n} Berichte eingelesen.")] + [tr("Übersprungen") + ": " + b for b in bad]))

    def judge(self):
        r, tid, c = self._task()
        if r and c[0] == "a":
            pick = HAND[self.cmb_hand.current()]
            r.by_hand(tid, c, "" if pick == AUTO else pick)
            self.refresh()


class Preview(tk.Toplevel):
    """Alles, was in den Bericht kommt, vor dem Speichern. Der Modellname lässt sich ändern."""

    def __init__(self, page: Window, run: bench.Run):
        super().__init__(page)
        self.page, self.run, app = page, run, page.app
        self.title("Bericht speichern")
        s = app.scale
        places.remember(app, self, "bench_report", (int(760 * s), int(680 * s)))
        self.transient(page)
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, text="Genau das kommt in den Bericht, mehr nicht. Antworten der KI bleiben auf deinem Rechner. Gespeichert wird eine JSON-Datei zum Einlesen und daneben derselbe Inhalt als Text. "
                               "Verschickt wird nichts.")).pack(fill="x")
        row = ttk.Frame(f)
        row.pack(fill="x", pady=8)
        ttk.Label(row, text="Modellname im Bericht:").pack(side="left")
        self.var_name = tk.StringVar(self, br.build(run)["model"]["name"])
        ttk.Entry(row, textvariable=self.var_name, width=40).pack(side="left", padx=6)
        self.var_name.trace_add("write", lambda *_: self.show())
        low = ttk.Frame(f)
        low.pack(side="bottom", fill="x", pady=(10, 0))
        self.btn = ttk.Button(low, text="Speichern …", style="Accent.TButton", command=self.save)
        self.btn.pack(side="left")
        ttk.Button(low, text="Schließen", command=self.destroy).pack(side="right")
        self.txt = app._textbox(f, height=20)
        self.txt.master.pack(fill="both", expand=True)
        self.txt.bind("<Destroy>", lambda e: self.txt in app.texts and app.texts.remove(self.txt))
        self.bind("<Escape>", lambda e: self.destroy())
        app.apply_theme()
        app._dark_titlebar(self)
        self.show()

    def report(self) -> dict | None:
        try:
            return br.build(self.run, self.var_name.get().strip() or "?")
        except br.Broken:
            return None

    def show(self):
        d = self.report()
        self.page.app._set_text(self.txt, br.readable(d) if d else "")
        self.btn.configure(state="normal" if d else "disabled")

    def save(self):
        d = self.report()
        file = d and filedialog.asksaveasfilename(parent=self, defaultextension=".json", initialfile=br.file_name(d), filetypes=[("JSON", "*.json")])
        if not file:
            return
        try:
            br.save(d, Path(file))
        except OSError as exc:
            messagebox.showerror("Bericht speichern", f"Speichern ging nicht: {exc}", parent=self)
            return
        self.page.var_state.set(f"Gespeichert: {file}")
        self.destroy()


def show(app) -> Window:
    win = getattr(app, "_bench", None)
    if win and win.winfo_exists():
        win.lift()
        return win
    win = app._bench = Window(app)
    return win
