"""
Mehrere Entwürfe nacheinander analysieren: erst lokal vorsortieren, dann die unklaren an Claude.

Jeder Fall läuft durch dieselben Schritte wie von Hand: laden, wenn nötig im Mod suchen, analysieren, speichern. Solange liegt ein
Fenster davor, das die übrige Oberfläche sperrt. Sonst landete Getipptes im falschen Fall. Danach kommt der vorher offene Fall
mit allem zurück, was noch nicht gespeichert war.

Ist das Kontingent leer, laufen die übrigen weiter, so weit es ohne Claude geht. Was auf Claude wartet, steht im Entwurf (Feld „triage“)
und macht auf Klick weiter, oder auf Wunsch von selbst, sobald Claude Code es wieder zulässt.
"""
from __future__ import annotations

import json
import re
import time
import tkinter as tk
from tkinter import messagebox, ttk

import cases as cs
import ais
import costs
import places
import precheck
import stages
import typos
from lang import tr

QUOTA = re.compile(r"\b(?:Kontingent|limit|quota|credit|billing|log ?in|authenticat\w*|401|429|529)|überlastet|nicht gefunden|nicht erreichbar", re.I)


def reported(c: cs.Case) -> bool:
    return not c.kind and not c.archived and c.status not in cs.UNSENT


def split(chosen: list[cs.Case], engine: str, edition: str, again: bool = False) -> tuple[list[cs.Case], list[tuple[cs.Case, str]]]:
    """(die drankommen, übersprungene mit Grund). Älteste zuerst. again: auch schon gemeldete, der Mensch hat zugestimmt."""
    todo, skipped = [], []
    for c in sorted(chosen, key=lambda c: c.id):
        why = ("ist ein Vorschlag" if c.kind else "liegt im Archiv" if c.archived else "schon gemeldet" if reported(c) and not again else "schon bereit zum Melden" if c.status == cs.STATUS[1] else
               "gehört zur anderen Fassung der Mod" if c.edition and c.edition != edition else
               "keine Beschreibung" if not c.described else
               "komplexes Thema, nur mit Claude" if c.hard and ais.local(engine) else "")
        if why:
            skipped.append((c, why))
        else:
            todo.append(c)
    return todo, skipped


def steps_of(c: cs.Case) -> int:
    """Offene Schritte, wenn der Entwurf mehrere Punkte hat (stages.py), sonst 0."""
    try:
        d = json.loads(c.file.read_text(encoding="utf-8"))
        state = stages.fresh(str(d.get("desc", "")).strip(), str(d.get("task", "")).strip(), d.get("stages"), together=True)
    except (OSError, ValueError, AttributeError, TypeError):
        return 0
    return max(1, len(state["steps"]) - stages.next_step(state)) if len(state["steps"]) > 1 else 0


def steps_text(todo: list[cs.Case]) -> str:
    """Leer, wenn kein Entwurf mehrere Punkte hat."""
    found = [n for c in todo if (n := steps_of(c))]
    if not found:
        return ""
    return ("1 Entwurf hat mehrere Punkte" if len(found) == 1 else f"{len(found)} Entwürfe haben mehrere Punkte") + f": zusammen {sum(found)} Schritte, dazu je eine Zusammenfassung."


class Ask(tk.Toplevel):
    """Vor einer lokalen Reihe mit großen Fällen: Punkte einzeln bearbeiten?"""

    def __init__(self, app, todo: list[cs.Case], text: str, go):
        super().__init__(app)
        self.app, self.go = app, go
        self.title("Mehrere Entwürfe analysieren")
        self.transient(app)
        self.resizable(False, False)
        f = ttk.Frame(self, padding=16)
        f.pack(fill="both", expand=True)
        ttk.Label(f, text="1 Entwurf lokal analysieren?" if len(todo) == 1 else f"{len(todo)} Entwürfe lokal analysieren?", style="Head.TLabel").pack(anchor="w")
        ttk.Label(f, text=text, wraplength=int(520 * app.scale), justify="left").pack(anchor="w", pady=(6, 8))
        self.var = tk.BooleanVar(self, bool(app.cfg.get("batch_steps", True)))
        ttk.Checkbutton(f, text="Punkte einzeln bearbeiten (gründlicher, dauert länger)", variable=self.var).pack(anchor="w")
        row = ttk.Frame(f)
        row.pack(fill="x", pady=(14, 0))
        self.btn = ttk.Button(row, text="▶ Starten", style="Accent.TButton", command=self.start)
        self.btn.pack(side="right")
        ttk.Button(row, text="Abbrechen", style="Stop.TButton", command=self.destroy).pack(side="right", padx=8)
        self.bind("<Escape>", lambda e: self.destroy())
        app.apply_theme()
        self.geometry(f"+{app.winfo_rootx() + 80}+{app.winfo_rooty() + 120}")

    def start(self):
        on = keep_choice(self.app, self.var.get())
        self.destroy()
        self.go(on)


def keep_choice(app, on: bool) -> bool:
    if app.cfg.get("batch_steps", True) != on:
        app.cfg["batch_steps"] = on
        app.save_cfg()
    return on


def again_question(app, known: list[cs.Case]) -> bool:
    """Bei gemeldeten Fällen nie ungefragt. Status und Bericht bleiben, nur die Analyse ist neu."""
    had = sum(bool(c.result) for c in known)
    lines = ["1 markierter Fall ist schon gemeldet:" if len(known) == 1 else f"{len(known)} markierte Fälle sind schon gemeldet:", ""] + [f"• {c.day} – {c.title[:70]} ({tr(c.status)})" for c in known[:10]]
    lines += [cs.more_cases(len(known) - 10)] if len(known) > 10 else []
    lines += ["", "Trotzdem analysieren? Status und Bericht bleiben, wie sie sind. Die Analyse kommt nur in den Fall."]
    if had:
        lines += ["", "Bei 1 davon ersetzt sie die bisherige Analyse, die alte bleibt im Debug-Protokoll des Falls." if had == 1 else f"Bei {had} davon ersetzt sie die bisherige Analyse, die alte bleibt im Debug-Protokoll des Falls."]
    return messagebox.askyesno("Schon gemeldete Fälle", "\n".join(tr(x) for x in lines), default="no", parent=app)


KEEP = ("status", "link", "report", "sent", "belongs", "bugreport", "report_en", "title", "due")      # das bleibt bei einem gemeldeten Fall, wie es war


def question(todo: list[cs.Case], skipped: list, check: int = 0, more: dict[str, str] | None = None, engine: str = ais.CLAUDE, checker: str = "") -> str:
    """Rückfrage vor Claude oder einer anderen KI im Internet: Anzahl und Titel. check: So oft prüft checker höchstens je Entwurf. Arbeiten zwei solche KIs, werden beide genannt."""
    if check and not checker:                                # lokal analysieren, Claude prüft
        engine, checker = ais.LOCAL, ais.CLAUDE
    one, far = len(todo) == 1, not ais.local(engine)
    said = lambda text: ais.say(text, engine if far else checker or ais.CLAUDE)
    lines = [said(("1 Entwurf lokal analysieren und Claude prüfen lassen?" if one else f"{len(todo)} Entwürfe lokal analysieren und Claude prüfen lassen?") if check and not (far and checker) else
             "1 Entwurf von Claude analysieren lassen?" if one else f"{len(todo)} Entwürfe nacheinander von Claude analysieren lassen?"), ""] + [f"• {c.day} – {c.title[:70]}{(more or {}).get(c.id, '')}" for c in todo[:10]]
    lines += [cs.more_cases(len(todo) - 10)] if len(todo) > 10 else []
    if far and not checker:
        lines += ["", said("Je Entwurf geht eine Anfrage an Claude, ohne Gegenprüfung. Das kostet Kontingent.")]
    else:
        lines += [x for who, n in ((engine if far else "", len(todo)), (checker, check * len(todo))) if who for x in ("", costs.text(n, "", who))]
    return "\n".join(lines + (["Übersprungen wird 1 markierter Fall." if len(skipped) == 1 else f"Übersprungen werden {len(skipped)} markierte Fälle."] if skipped else []))


def keep_wait(app, c: cs.Case, wait: str, way: str) -> None:
    """Im Entwurf festhalten, was Claude noch tun muss. Leer = nichts mehr."""
    here = c.id == app.case_id(create=False)
    try:
        old = app._triage if here else json.loads(c.file.read_text(encoding="utf-8")).get("triage")
    except (OSError, ValueError, AttributeError):
        return
    old = old if isinstance(old, dict) else {}
    new = {k: v for k, v in old.items() if k != "wait"} | ({"wait": wait, "way": cs.triage_of(old)["way"] or way} if wait else {})
    if new == old:
        return
    if here:
        app._triage = new
        app.save_case()
    else:
        cs.write_fields(c.file, triage=new)


class Batch(tk.Toplevel):
    """Fortschrittsfenster und Ablauf. Startet sofort."""

    def __init__(self, app, todo: list[cs.Case], skipped: list, engine: str, finished=lambda rest, unclear: None, review: str = "", model: str = "",
                 how: dict[str, tuple] | None = None, alone: bool = False, steps: bool = True):
        """steps: Hat ein Entwurf mehrere Punkte, bearbeitet die lokale KI jeden einzeln (stages.py). Fertige Schritte stehen im Entwurf.
        how: je Fall ein eigener Weg (KI, Prüfer, nur noch prüfen), siehe triage.py. Sonst gilt für alle engine und review.
        alone: Haken „von selbst weitermachen“, wenn diese Reihe selbst schon eine Fortsetzung ist.
        review: Prüfer, leer = ohne. model: lokales Modell nur für diese Reihe, leer = das eingestellte."""
        super().__init__(app)
        self.steps = steps                                  # große Fälle Punkt für Punkt, ohne Rückfrage
        self.how = how or {}
        self.review, self.model, self.model_before = review, model, app.model()
        self.app, self.engine, self.finished = app, engine, finished
        self.agreed = self._asked()                          # an diese KIs darf die Reihe Anfragen schicken, danach wurde vorher gefragt
        self.todo, self.pos, self.stop, self.step, self.over = todo, -1, False, "next", False
        self.done: dict[str, str] = {}                      # Fall -> Ergebnis
        self.failed: list[str] = []
        self.empty, self.waiting = "", {}                   # Meldung bei leerem Kontingent; Fall -> was Claude noch tun muss
        self.error, self.row = "", 0                        # Meldung des laufenden Falls, Fehler in Folge
        self.title("Mehrere Entwürfe analysieren")
        places.remember(app, self, "batch", (int(760 * app.scale), int(420 * app.scale)))
        self.minsize(int(560 * app.scale), int(300 * app.scale))
        self.transient(app)
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        self.var_head, self.var_now = tk.StringVar(self), tk.StringVar(self)
        ttk.Label(f, textvariable=self.var_head, style="Head.TLabel").pack(anchor="w")
        self.var_wait = tk.StringVar(self)
        self.lbl_wait = ttk.Label(f, textvariable=self.var_wait)
        self.lbl_info = app._wrapped(ttk.Label(f, textvariable=app.var_info, style="Muted.TLabel"))
        self.lbl_info.pack(fill="x", pady=(2, 4))
        self.bar = ttk.Progressbar(f, maximum=max(1, len(todo)))
        self.bar.pack(fill="x", pady=(0, 8))
        row = ttk.Frame(f)
        row.pack(side="bottom", fill="x", pady=(10, 0))
        self.btn = ttk.Button(row, text="⏹ Nach diesem Fall anhalten", style="Stop.TButton", command=self.halt)
        self.btn.pack(side="right")
        self.btn_go = ttk.Button(row, text="▶ Weitermachen", style="Accent.TButton", command=self.go_on)      # erst zu sehen, wenn Entwürfe warten
        self.var_alone = tk.BooleanVar(self, alone)
        self.chk_alone = ttk.Checkbutton(f, text="von selbst weitermachen, sobald das Kontingent wieder da ist", variable=self.var_alone)
        self.lbl_now = ttk.Label(row, textvariable=self.var_now, style="Muted.TLabel")
        self.lbl_now.pack(side="left")
        self.list = app._tree(f, (("title", "Titel", 460, True), ("result", "Ergebnis", 230, True)), sort=False)
        for c in todo:
            self.list.insert("", "end", iid=c.id, values=(app.label(c), ""))
        for c, why in skipped:
            self.list.insert("", "end", values=(app.label(c), tr("übersprungen") + ": " + tr(why)))
        app.apply_theme()
        self.protocol("WM_DELETE_WINDOW", self.halt)
        self._keep()
        app.batch = self
        if model:
            app.cmb_model.set(model)
        try:
            self.grab_set()
        except tk.TclError:                                  # Fenster noch nicht zu sehen
            self.after(100, lambda: self.winfo_exists() and not self.over and self.grab_set())
        self._tick()

    def _asked(self) -> set[str]:
        """Alle KIs dieser Reihe, die nicht auf diesem PC laufen."""
        ways = [(self.engine, self.review), *(h[:2] for h in self.how.values())]
        who = {e for e, _ in ways} | {ais.boss(self.app) if r == "automatisch" else ais.named(r) for _, r in ways if r not in ("", "ohne", "lokal")}
        return {e for e in who if e and not ais.local(e)}

    # ---------- offener Fall ----------
    def _keep(self):
        """Offenen Fall sichern, dazu alles, was nicht im Fall gespeichert wird."""
        app = self.app
        app.report_page.link_entered()
        app.keep_case()
        self.kept = {"case": app.case_id(create=False), "ask": app.txt_ask.get("1.0", "end-1c"), "terms": app.var_terms.get(),
                     "task": app.var_task.get(), "auto": app._auto_terms, "complex": app.var_complex.get(), "states": app._save_states,
                     "link": app.report_page.var_link.get(), "tab": app.bug_nb.index("current"), "step": app.bug_step}

    def _give_back(self):
        app, k = self.app, self.kept
        f = app.CASES / f"{k['case']}.json"
        if k["case"] and f.is_file():
            app._load_case(f)
        else:                                                # war leer oder hatte nur eine Kennung
            app.new_case(keep=False)
            app._case_id = k["case"]
        app.var_terms.set(k["terms"])
        app.var_task.set(k["task"])
        app.var_complex.set(k["complex"])
        app._complex_changed()
        app._auto_terms, app._save_states = k["auto"], k["states"]
        app._set_text(app.txt_ask, k["ask"])
        app.report_page.var_link.set(k["link"])
        app.bug_nb.select(k["tab"])
        app.see_step(k["step"])

    # ---------- Ablauf ----------
    def halt(self):
        """Abbrechen: Der laufende Fall wird noch fertig. Am Ende schließt derselbe Knopf das Fenster."""
        if self.over:
            self.destroy()
            return
        self.stop = True
        self.btn.configure(state="disabled")
        self.var_now.set("Hält nach dem laufenden Fall oder Schritt an …")

    def fail(self, msg: str):
        """Statt einer Fehlermeldung, die auf einen Klick wartet."""
        self.error = msg or "Fehler"

    def used_up(self, msg: str):
        """Das Kontingent ist leer. Die Reihe läuft weiter, so weit es ohne Claude geht."""
        self.empty = self.error = msg or "Das Kontingent bei Claude ist aufgebraucht."

    def _way(self, c: cs.Case) -> tuple[str, str, bool]:
        engine, review, ready = (*self.how.get(c.id, (self.engine, self.review)), False)[:3]
        return engine, review, ready

    def _wait(self, c: cs.Case, what: str):
        self.waiting[c.id] = what
        keep_wait(self.app, c, what, cs.WAYS[2] if not ais.local(self._way(c)[0]) else cs.WAYS[1])
        self.list.set(c.id, "result", tr("analysiert, wartet auf Claude") if what == cs.WAITS[0] else tr("wartet auf Claude"))

    def _tick(self):
        if not self.app._busy:
            try:
                getattr(self, "_" + self.step)()
            except Exception as exc:  # noqa: BLE001 – ein kaputter Fall darf die übrigen nicht aufhalten
                self.app.journal.error(self.app.case_id(create=False), f"Mehrere Entwürfe: {type(exc).__name__}: {exc}")
                self.error = f"{type(exc).__name__}: {exc}"
                self.step = "result"
        if not self.over:
            self.after(60, self._tick)

    def _next(self):
        self.pos += 1
        if self.stop or self.pos >= len(self.todo):
            self._finish()
            return
        c = self.todo[self.pos]
        self.error = ""
        engine, _, ready = self._way(c)
        if self.empty and (not ais.local(engine) or ready):
            self._wait(c, cs.WAITS[0] if ready else cs.WAITS[1])
            self.bar.configure(value=self.pos + 1)
            return
        self.var_head.set(f"Entwurf {self.pos + 1} von {len(self.todo)}: {self.app.label(c, 80)}")
        self.list.set(c.id, "result", tr("läuft …"))
        self.list.see(c.id)
        self.app._load_case(c.file)
        self.before = json.loads(c.file.read_text(encoding="utf-8")) if reported(c) else None
        self.step = "search"

    def _search(self):
        self.step = "analyse"
        ctx, ready = self.app._bug_ctx_text, self._way(self.todo[self.pos])[2]
        if not ctx or (precheck.HEAD not in ctx and not ready):      # auch Fälle, die vor der Vorprüfung gesucht wurden
            self.app.start_bug_search()

    def _analyse(self):
        self.step = "result"
        if not self.error:
            self.app._result = self.app._unchecked = ""
            engine, review, ready = self._way(self.todo[self.pos])
            app, state = self.app, None
            if self.steps and ais.local(engine) and not ready:
                state = stages.fresh(app.txt_desc.get("1.0", "end").strip(), app.var_task.get().strip(), app._stages, together=True)
                state = state if len(state["steps"]) > 1 else None
            app.analyse_bug(engine, review=review, ready=ready, **({"steps": state} if state else {}))

    def _result(self):
        c, got = self.todo[self.pos], self.app._result
        if self.before is not None:
            self._as_before(c)
        if self.error and self.error == self.empty:          # Claude war dran und hat nichts geliefert
            self._wait(c, cs.WAITS[0] if self._way(c)[2] else cs.WAITS[1])
        elif got and self.app._unchecked:                    # die lokale Analyse ist gespeichert, nur die Prüfung fehlt
            self.empty, self.row = self.app._unchecked, 0
            self._wait(c, cs.WAITS[0])
        elif self.error or not got:                          # nichts gespeichert, der Entwurf ist wie vorher
            self.failed.append(c.id)
            self.row += 1
            self.list.set(c.id, "result", "✗ " + tr(self.error or "keine Antwort").splitlines()[0][:160])
            if QUOTA.search(self.error) or self.row >= 2:
                self.stop = True                             # bei den übrigen ginge es genauso schief
        else:
            self.done[c.id], self.row = got, 0
            keep_wait(self.app, c, "", "")
            self.list.set(c.id, "result", tr(got) + typos.note(self.app._typos))
        self.bar.configure(value=self.pos + 1)
        self.step = "next"

    def _as_before(self, c: cs.Case):
        """Gemeldeter Fall: Die Analyse bleibt, Status und Bericht stehen wieder wie vorher da."""
        app, old, self.before = self.app, self.before, None
        kept = {"analyse_vorher.md": old.get("analysis"), "erklaerung_vorher.md": old.get("report_de")}
        if app._result and any(kept.values()):
            app.jlog("Analyse ersetzt, der Fall war schon gemeldet", files={k: str(v) for k, v in kept.items() if v})
        got, unchecked = app._result, app._unchecked
        app.save_case()
        now = json.loads(c.file.read_text(encoding="utf-8"))
        cs.write_fields(c.file, **{k: old[k] for k in KEEP if k in old and old[k] != now.get(k)})
        app._load_case(c.file)                               # sonst schriebe das nächste Speichern den anderen Stand zurück
        app._result, app._unchecked = got, unchecked

    def _finish(self):
        self.over = True
        self.app.batch = None
        if self.model and self.model != self.model_before:   # oben rechts steht wieder das eigene
            self.app.use_model(self.model_before)
            self.app.cfg["ollama_model"] = self.model_before
            self.app.save_cfg()
        self.grab_release()
        self._give_back()
        rest = [c.id for c in self.todo if c.id not in self.done]
        for i in rest:
            if i not in self.failed and i not in self.waiting:
                self.list.set(i, "result", tr("noch offen"))
        self.var_head.set(f"Fertig: {len(self.done)} von {len(self.todo)} analysiert." + (f" {len(rest)} sind noch übrig." if rest else ""))
        self.var_now.set("Die übrigen sind in „Meldungen“ markiert. Zum Weitermachen dort auf „Vorsortieren …“ klicken, die Wege sind gespeichert." if rest and self.how else
                         "Die übrigen sind in „Meldungen“ markiert. Zum Weitermachen dort noch einmal klicken." if rest else
                         "Was nicht belegt ist, ist in „Meldungen“ markiert." if ais.local(self.engine) else "")
        self.btn.configure(text="Schließen", state="normal")
        if self.waiting:
            self._offer()
        self.app.refresh_cases()
        self.app.var_info.set(self.var_head.get())
        if self.waiting:                                     # auch noch zu sehen, wenn dieses Fenster hinten liegt
            self.app.var_info.set(costs.waiting(len(self.waiting), self.empty) + ".")
        self.finished(rest, [i for i, r in self.done.items() if r in ("unklar", "Belege fehlen")])

    # ---------- Warten auf Claude ----------
    IDLE = 120                                               # Sekunden ohne Maus und Tastatur, bevor es von selbst losgeht

    def _offer(self):
        n = len(self.waiting)
        self.var_head.set(f"Fertig: {len(self.done)} von {len(self.todo)} analysiert.")
        self.var_wait.set(costs.waiting(n, self.empty) + ".")
        self.lbl_now.pack_forget()                           # hier unten steht nur ein Knopf neben dem anderen
        self.lbl_wait.pack(anchor="w", before=self.lbl_info)
        self.btn_go.configure(text="▶ Weitermachen (höchstens 1 Anfrage)" if n == 1 else f"▶ Weitermachen (höchstens {n} Anfragen)")
        self.btn_go.pack(side="right", padx=8)
        self.at = costs.resume_at(self.empty)
        if self.at is None:                                  # ohne Uhrzeit weiß niemand, wann es sich lohnt
            self.var_alone.set(False)
            self.chk_alone.configure(state="disabled")
        self.chk_alone.pack(side="bottom", anchor="e", pady=(8, 0), before=self.list.master)
        self._watch()

    def _idle(self) -> bool:
        """Niemand arbeitet gerade am PC: Beim Weitermachen ist das Werkzeug gesperrt, das darf niemanden beim Tippen treffen."""
        try:
            away = int(self.tk.call("tk", "inactive"))       # Millisekunden, -1 = unbekannt
        except (tk.TclError, ValueError):
            away = -1
        return away >= self.IDLE * 1000 or (away < 0 and not self.app.autosave.dirty)

    def _watch(self):
        if not self.winfo_exists() or not self.waiting:
            return
        if self.var_alone.get() and self.at and time.time() > self.at + 60 and not self.app._busy and not self.app.batch and self._idle() and self.go_on():
            return
        self.after(5000, self._watch)

    def go_on(self) -> bool:
        """Die wartenden Entwürfe fortsetzen. Zugestimmt ist mit dem Klick oder dem Haken, die Zahl steht auf dem Knopf."""
        app = self.app
        if app._busy or app.batch:
            self.var_wait.set("Das geht erst, wenn die laufende Arbeit fertig ist.")
            return False
        app.report_page.link_entered()
        app.keep_case()
        app.refresh_cases()
        now = {c.id: c for c in app.known_cases}
        todo, skipped = split([now[i] for i in self.waiting if i in now], ais.CLAUDE, app.edition)
        far = ais.strong(app) or ais.CLAUDE
        how = {c.id: (ais.LOCAL if ais.used(app, ais.LOCAL) else far, ais.get(far).name, True) if self.waiting[c.id] == cs.WAITS[0] else (far, "") for c in todo}
        if not todo:
            self.var_wait.set("Die wartenden Entwürfe gibt es nicht mehr, oder sie sind schon gemeldet.")
            return False
        if not all(app.engine_ready(h[0]) for h in how.values()) or not app.engine_ready(far):
            self.var_wait.set(ais.say("Claude Code oder Ollama ist gerade nicht bereit. Im Werkzeug rechts oben auf ↻ klicken.", far))
            return False
        alone, engine, finished, model, steps = self.var_alone.get(), self.engine, self.finished, self.model, self.steps
        self.waiting = {}
        self.destroy()
        Batch(app, todo, skipped, engine, finished, model=model, how=how, alone=alone, steps=steps)
        return True
