"""Reiter „Meldungen“: alle Fälle mit Status, Filter und Link zum Beitrag."""
from __future__ import annotations

import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import batch
import cases as cs
import digest
import glance
import locate
import look
import modnews
import report as rp
import merge
import retest
import suggest
import tables
import tags
import triage
from lang import tr
from tips import CellTip, tip

ALL, NONE, AUTO = "alle", "ohne Status", "automatisch gefunden"
COLUMNS = (("status", "Status", 165), ("kind", "Art", 175), ("title", "Titel", 300), ("plan", "Einschätzung", 190), ("result", "Analyse", 135), ("about", "Event / Schlüssel", 170), ("tags", "Tags", 190), ("day", "Angelegt", 100),
           ("link", "Link", 60), ("where", "Ablage", 80), ("retest", "Nachtesten", 190), ("forum", "Titel im Forum", 260))


class CasesPage:
    def __init__(self, app, page: ttk.Frame):
        self.app = app
        self.shown: dict[str, cs.Case] = {}
        self._presort: triage.Window | None = None
        top = ttk.Frame(page)
        top.pack(fill="x", pady=(0, 6))
        ttk.Label(top, text="Status:").pack(side="left")
        self.filters = (ALL, *cs.STATUS, NONE, AUTO)
        self.cmb = ttk.Combobox(top, state="readonly", width=20)
        self.cmb.pack(side="left", padx=(4, 12))
        self.cmb.bind("<<ComboboxSelected>>", lambda e: self.fill())
        ttk.Label(top, text="Tag:").pack(side="left")
        self.cmb_tag = ttk.Combobox(top, state="readonly", width=20)
        self.cmb_tag.pack(side="left", padx=(4, 12))
        self.cmb_tag.bind("<<ComboboxSelected>>", lambda e: self.fill())
        ttk.Label(top, text="Suche:").pack(side="left")
        self.var_search = tk.StringVar()
        ttk.Entry(top, textvariable=self.var_search, width=28).pack(side="left", padx=4)
        self.var_search.trace_add("write", lambda *_: self.fill())
        self.var_archive = tk.BooleanVar(value=True)
        ttk.Checkbutton(top, text="auch Archiv", variable=self.var_archive, command=self.fill).pack(side="left", padx=10)
        ttk.Button(top, text="💡 Neuer Vorschlag", command=app.new_suggestion).pack(side="left")
        ttk.Button(top, text="↗ Beitrag", command=self.open_link).pack(side="right")
        ttk.Button(top, text="Fall öffnen", style="Accent.TButton", command=self.open_case).pack(side="right", padx=6)
        self.cmb_set = ttk.Combobox(top, state="readonly", width=21, height=len(cs.STATUS))
        self.tip_set = tip(self.cmb_set, "")._tip             # nennt die Namen aus dem Forum
        self.cmb_set.pack(side="right", padx=(4, 16))
        self.cmb_set.bind("<<ComboboxSelected>>", lambda e: self.set_status())
        ttk.Label(top, text="Markierte auf:").pack(side="right")
        tip(ttk.Button(top, text="🏷 Tags …", command=self.pick_tags), "Tags für alle markierten Fälle setzen oder wegnehmen").pack(side="right", padx=(0, 10))
        # Mehrere Entwürfe nacheinander analysieren
        many = ttk.Frame(page)
        many.pack(fill="x", pady=(0, 6))
        ttk.Label(many, text="Markierte Entwürfe:").pack(side="left")
        self.btn_many_local = ttk.Button(many, text="🖥  Lokal analysieren", command=lambda: self.analyse("ollama"))
        self.btn_many_local.pack(side="left", padx=(6, 6))
        ttk.Label(many, text="Modell:").pack(side="left")
        self.model = ""                                     # leer = wie oben rechts eingestellt
        self.cmb_model = ttk.Combobox(many, state="readonly", width=24)
        self.cmb_model.pack(side="left", padx=(4, 8))
        self.cmb_model.bind("<<ComboboxSelected>>", lambda e: self._model_chosen())
        ttk.Label(many, text="Prüfer:").pack(side="left")
        self.cmb_review = ttk.Combobox(many, state="readonly", width=11)
        self.cmb_review.pack(side="left", padx=(4, 16))
        self.btn_many_claude = ttk.Button(many, text="☁  Mit Claude analysieren", command=lambda: self.analyse("claude"))
        self.btn_many_claude.pack(side="left")
        self.btn_triage = ttk.Button(many, text="⚖ Vorsortieren …", command=self.presort)
        self.btn_triage.pack(side="left", padx=(16, 0))
        self.btn_merge = ttk.Button(many, text="⧉ Zusammenlegen …", command=self.join)
        self.btn_merge.pack(side="left", padx=(6, 0))
        ttk.Label(many, text="Ohne Prüfer. Mehrere markieren: Strg oder Umschalt + Klick.", style="Muted.TLabel").pack(side="left", padx=10)
        # Bitte nachtesten: gemeldete Fälle, deren Dateien sich seit der Meldung geändert haben
        self.hints: dict[str, retest.Hint] = {}
        self._top = many
        row = self.row_retest = ttk.Frame(page)
        row.pack(fill="x", pady=(0, 6))
        self.btn = ttk.Button(row, text="🔁 Bitte nachtesten?", command=self.run_retest)
        self.btn.pack(side="left")
        self.var_only = tk.BooleanVar(value=False)
        self.chk_only = ttk.Checkbutton(row, text="nur diese", variable=self.var_only, command=self.fill, state="disabled")
        self.chk_only.pack(side="left", padx=8)
        self.var_retest = tk.StringVar(value="Zeigt gemeldete Fälle, deren Dateien sich seit der Meldung geändert haben. Das ist keine Analyse und braucht keine KI.")
        ttk.Label(row, textvariable=self.var_retest, style="Muted.TLabel").pack(side="left")
        self.btn_still = ttk.Button(row, text="✗ Noch da: Antwort kopieren", command=lambda: self.answer(False), state="disabled")
        self.btn_still.pack(side="right")
        self.btn_fixed = ttk.Button(row, text="✓ Behoben: Antwort kopieren", command=lambda: self.answer(True), state="disabled")
        self.btn_fixed.pack(side="right", padx=6)
        self.var_info = tk.StringVar()
        ttk.Label(page, textvariable=self.var_info, style="Muted.TLabel").pack(anchor="w", pady=(0, 4))
        self.tree = app._tree(page, [(c, t, w, c in ("title", "about")) for c, t, w in COLUMNS])
        self.tree.table.own = self.sort_by
        self.tree.table.home = ("day", True)                 # neueste oben
        self.tree.table.show(self.tree.table.home)
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.open_case())
        self.tree.bind("<Return>", lambda e: self.open_case())
        self.tree.bind("<<TreeviewSelect>>", lambda e: self._show_hint())
        self.tree.bind("<Button-3>", self._menu)
        CellTip(self.tree, "status", lambda i: cs.in_forum(self.shown[i].status) if i in self.shown else "")
        self.dots = glance.Dots(self.tree, "result", int(10 * app.scale), lambda i: glance.COLOURS[self.shown[i].level][int(app.dark)] if i in self.shown and self.shown[i].level else "")
        self.pills = look.Pills(app, self.tree, "status", lambda i: (self.shown[i].status, tr(self.shown[i].status)) if i in self.shown else ("", ""))
        self.var_hint = tk.StringVar()
        ttk.Label(page, textvariable=self.var_hint, wraplength=1500, justify="left").pack(anchor="w", pady=(4, 0))
        self.relabel(0)

    def relabel(self, chosen: int | None = None):
        """Auswahllisten in der Anzeigesprache."""
        i = self.cmb.current() if chosen is None else chosen
        self.cmb.configure(values=[tr(x) for x in self.filters])
        self.cmb.current(max(i, 0))
        self.cmb_set.configure(values=[tr(x) for x in cs.STATUS])
        self.tip_set.text = cs.forum_list()
        self.cmb_set.set("")
        i = self.cmb_review.current()
        self.cmb_review.configure(values=[tr(x) for x in self.REVIEWS])
        self.cmb_review.current(i if i >= 0 else 1)
        self.show_models()

    # ---------- Modell und Prüfer für die Reihe ----------
    REVIEWS = ("ohne", "lokal", "automatisch", "Claude")

    def show_models(self):
        """Vorbelegt ist das oben rechts eingestellte Modell. Eine eigene Wahl hier gilt nur für die markierten Entwürfe."""
        main = self.app.cmb_model
        self.cmb_model.configure(values=main.cget("values"))
        if self.model not in main.cget("values"):
            self.model = ""
        self.cmb_model.set(self.model or main.get())

    def _model_chosen(self):
        got = self.cmb_model.get()
        self.model = "" if got == self.app.cmb_model.get() else got

    # ---------- Liste ----------
    @staticmethod
    def _about(c: cs.Case) -> str:
        names = list(c.names.values())
        return ", ".join(names[:3]) + (f" (+{len(names) - 3})" if len(names) > 3 else "")

    @staticmethod
    def _kind(c: cs.Case) -> str:
        return "💡 " + suggest.KINDS.get(c.edition, "Vorschlag") if c.kind else AUTO if c.auto else "Fehler"

    def fill(self):
        app = self.app
        self.show_models()
        known = app.known_cases + suggest.listed(app.SUGGESTIONS)
        chosen = self.tree.selection()                      # bleibt markiert, z. B. beim Sortieren vor „Mit Claude analysieren“
        self.shown.clear()
        self.tree.delete(*self.tree.get_children())
        only = self.filters[self.cmb.current()]
        rows = cs.select([c for c in known if c.auto] if only == AUTO else known, ALL if only == AUTO else only, self.var_search.get(), self.var_archive.get(), NONE, ALL, self._tag_filter(known))
        key = {"status": lambda c: cs.STATUS.index(c.status) if c.status in cs.STATUS else 99, "title": lambda c: c.title.lower(), "kind": self._kind,
               "about": lambda c: self._about(c).lower(), "day": lambda c: c.id, "link": lambda c: not c.link,
               "plan": lambda c: (cs.SIZES.index(c.size) if c.size in cs.SIZES else 9, cs.WAYS.index(c.way) if c.way in cs.WAYS else 9),
               "result": lambda c: glance.LEVELS.index(c.level) if c.level in glance.LEVELS else 9,
               "where": lambda c: c.archived, "tags": lambda c: (not c.tags, ", ".join(c.tags).lower()), "forum": lambda c: (not c.forum, c.forum.lower()), "retest": lambda c: self._hint_rank(c)}
        self._ask_hints(known)
        if self.var_only.get():
            rows = [c for c in rows if c.id in self.hints]
        for col, down in reversed(self.tree.table.keys):    # erst nach der unwichtigsten Spalte, die Reihenfolge von Gleichem bleibt
            rows = sorted(rows, key=key[col], reverse=down)
        for c in rows:
            mark = "   ◀ " + tr("aktuell") if c.id == app.case_id(create=False) else ""
            self.shown[c.id] = c
            self.tree.insert("", "end", iid=c.id, values=(tr(c.status) if c.status else "–", tr(self._kind(c)), app.label(c) + mark, " · ".join(tr(x) for x in (c.size, c.way, "wartet auf Claude" if c.wait else "") if x), "     " + c.level_word if c.level else "", self._about(c), ", ".join(c.tags), c.day,
                                                          "✓" if c.link else "", (tr("Archiv") if c.archived else "") + (f" → {c.into}" if c.into else ""),
                                                          self._hint_text(c), c.forum))
        self.tree.selection_set([i for i in chosen if i in self.shown])
        self.dots.later()
        self.pills.later()
        count = {s: sum(c.status == s for c in known) for s in cs.STATUS}
        self.var_info.set(f"{len(rows)} von {len(known)} Fällen · " + " · ".join(f"{s} ({n})" for s, n in count.items() if n or s in cs.STATUS[:3]))

    # ---------- Tags ----------
    def _tag_filter(self, known: list[cs.Case]) -> str:
        """Gewählter Tag, leer = alle. Die Auswahl zeigt die Liste aus den Einstellungen und was sonst an Fällen steht."""
        every, now = tr(ALL), self.cmb_tag.get()
        values = [every, *dict.fromkeys([*tags.names(self.app.cfg), *sorted({t for c in known for t in c.tags})])]
        if list(self.cmb_tag.cget("values")) != values:
            self.cmb_tag.configure(values=values)
        if now not in values:
            now = every
            self.cmb_tag.current(0)
        return "" if now == every else now

    def pick_tags(self) -> tags.Picker | None:
        """Alle markierten Fälle auf einmal. Was nur ein Teil hat, zeigt ein Strich."""
        app, sel = self.app, [c for c in self._chosen() if not c.kind]
        if not sel:
            if self.tree.selection():
                app.var_info.set("Vorschläge haben im Forum eigene Tags, hier geht es nur um Fehler.")
            return None
        ids = [c.id for c in sel]
        now = {c.id: list(c.tags) for c in sel}
        order = tags.names(app.cfg)

        def changed(name, on):
            failed = 0
            for c in sel:
                new = sorted([t for t in now[c.id] if t != name] + [name] * on, key=lambda t: order.index(t) if t in order else 99)
                if c.id == app.case_id(create=False):        # offener Fall: sonst überschriebe das nächste Speichern die Wahl
                    app.report_page.tags = new
                    app.report_page.preview()
                    app.save_case()
                elif not cs.write_report(self._file(c), tags=new):
                    failed += 1
                    continue
                now[c.id] = new
            app.refresh_cases()
            self.fill()
            self.tree.selection_set([i for i in ids if i in self.shown])
            app.var_info.set(f"{failed} Fälle ließen sich nicht ändern." if failed else "1 Fall geändert." if len(sel) == 1 else f"{len(sel)} Fälle geändert.")
            return [t for t in dict.fromkeys(t for x in now.values() for t in x) if all(t in x for x in now.values())]
        every = [t for t in dict.fromkeys(t for x in now.values() for t in x) if all(t in x for x in now.values())]
        some = [t for t in dict.fromkeys(t for x in now.values() for t in x) if t not in every]
        return tags.Picker(app, every, some, changed, "Tags für 1 Fall" if len(sel) == 1 else f"Tags für {len(sel)} Fälle")

    def _file(self, c: cs.Case) -> Path:
        """Der Fall kann inzwischen ins Archiv gekommen sein."""
        return next((x.file for x in self.app.known_cases if x.id == c.id), c.file)

    # ---------- Bitte nachtesten ----------
    def show_retest(self, on: bool):
        """Ohne Verlauf der Änderungen (öffentliche Fassung) gibt es nichts zu vergleichen."""
        if on:
            self.row_retest.pack(fill="x", pady=(0, 6), after=self._top)
        else:
            self.hints = {}
            self.var_only.set(False)
            self.row_retest.pack_forget()

    def _ask_hints(self, known: list[cs.Case]):
        """Fälle mit dem Status „bitte nachtesten“ gehören immer dazu, auch ohne Vergleich der Dateien und ohne Klick."""
        if not self.row_retest.winfo_manager():              # öffentliche Fassung
            return
        asked = {c.id: c for c in known if c.status == cs.RETEST and not c.archived and c.edition != locate.PUBLIC}
        for i, h in list(self.hints.items()):
            h.asked = i in asked
            if not (h.asked or h.direct or h.files):         # der Status ist inzwischen ein anderer
                del self.hints[i]
        for i, c in asked.items():
            if i not in self.hints:
                self.hints[i] = retest.Hint(c.since, rp.mod_hash(self.app.version), asked=True)
        if self.hints:
            self.chk_only.configure(state="normal")

    def _hint_rank(self, c: cs.Case) -> int:
        h = self.hints.get(c.id)
        return 3 if h is None else 0 if h.asked else 1 if h.direct else 2

    def _hint_text(self, c: cs.Case) -> str:
        h = self.hints.get(c.id)
        changed = "" if h is None else tr("selbst geändert") if h.direct else tr("nur die Datei geändert") if h.files else ""
        return ", ".join(x for x in (tr("im Forum erbeten") if h and h.asked else "", changed) if x)

    def run_retest(self):
        app = self.app
        mod = Path(app.var_mod.get())
        if not (mod / ".git").is_dir():
            self.var_retest.set("Im Mod-Ordner gibt es keinen Git-Verlauf (.git) – Vergleich nicht möglich.")
            return
        app.refresh_cases()
        known = [c for c in app.known_cases if c.edition != locate.PUBLIC]       # deren Versionen kennt der Verlauf der Beta nicht
        app._set_busy(True, "Prüfe gemeldete Fälle …")

        def work():
            try:
                res = retest.check(modnews.Repo(mod / ".git"), known, lambda m: app.q.put(("info", m)))
                app.q.put(("callback", lambda: self._retest_done(*res)))
            except Exception as exc:  # noqa: BLE001
                app.q.put(("error", f"Git-Verlauf nicht lesbar: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _retest_done(self, hints: dict[str, retest.Hint], now: str, skipped: int):
        self.hints = hints
        self._ask_hints(self.app.known_cases)
        self.chk_only.configure(state="normal")
        self.var_only.set(bool(hints))
        self.var_retest.set(("1 Fall bitte" if len(hints) == 1 else f"{len(hints)} Fälle bitte ") + f" mit Version {now or '?'} nachtesten."
                            + (f" {skipped} übersprungen: Mod-Version der Meldung nicht im Git-Verlauf." if skipped else ""))
        self.app._set_busy(False, "Nachtesten: 1 Fall betroffen." if len(hints) == 1 else f"Nachtesten: {len(hints)} Fälle betroffen.")
        self.fill()

    def _show_hint(self):
        sel = [i for i in self.tree.selection() if i in self.hints]
        h = self.hints[sel[0]] if len(sel) == 1 else None
        for b in (self.btn_fixed, self.btn_still):
            b.configure(state="normal" if h else "disabled")
        self.var_hint.set("" if h is None else "Die Entwickler bitten um einen Nachtest (Pending Beta Testing). Mit „Behoben“ oder „Noch da“ antworten, der Status ändert sich mit." if not h.direct + h.files else f"Geändert seit {h.since}: " + ", ".join((h.direct + h.files)[:8])
                          + (f" (+{len(h.direct + h.files) - 8})" if len(h.direct + h.files) > 8 else ""))

    def answer(self, fixed: bool):
        """Antworttext in die Zwischenablage. Der Tester hat entschieden, das Werkzeug merkt sich die nachgetestete Version."""
        sel = [self.shown[i] for i in self.tree.selection() if i in self.hints]
        if len(sel) != 1:
            return
        app, c = self.app, sel[0]
        h = self.hints[c.id]
        app.copy_str(retest.answer(h, fixed))
        new = "behoben" if fixed else "bestätigt" if c.status == cs.RETEST else ""      # nachgetestet und noch da: Die Bitte ist erledigt, der Fehler nicht
        if c.id == app.case_id(create=False):
            app._retested = h.now
            if new:
                app.report_page.set_status(new)
            else:
                app.save_case()
            ok = True
        else:
            ok = cs.write_fields(c.file, retested=h.now, **({"status": new} if new else {}))
        if ok:
            del self.hints[c.id]
        app.refresh_cases()
        self.fill()
        self._show_hint()
        app.var_info.set("Antwort kopiert. Mit „↗ Beitrag“ den Beitrag öffnen und dort einfügen (Strg + V)." if ok else
                         "Antwort kopiert, der Fall ließ sich aber nicht speichern.")

    def sort_by(self, col: str, more: bool = False):
        self.tree.table.step(col, more)
        self.fill()

    def _chosen(self) -> list[cs.Case]:
        out = [self.shown[i] for i in self.tree.selection() if i in self.shown]
        if not out:
            self.app.var_info.set("Bitte zuerst einen Fall auswählen.")
        return out

    # ---------- Automatisch gefundene (similar.py) ----------
    def show_auto(self, ids: list[str]):
        """Neue Entwürfe zeigen und markieren."""
        self.app.main.select(self.app.page_cases)
        self.var_search.set("")
        self.var_only.set(False)
        self.cmb.current(self.filters.index(AUTO))
        self.fill()
        self.tree.selection_set([i for i in ids if i in self.shown])

    def auto_drafts(self) -> list[cs.Case]:
        """Nur Entwürfe: Was schon gemeldet ist, bleibt."""
        return [c for c in self.app.known_cases if c.auto and c.status == "Entwurf" and not c.archived]

    # ---------- Vorsortieren ----------
    def presort(self) -> triage.Window | None:
        """Markierte Entwürfe erst einschätzen, dann jeden auf seinem Weg analysieren (triage.py)."""
        app = self.app
        if self._presort and self._presort.winfo_exists():
            self._presort.lift()
            return self._presort
        app.report_page.link_entered()
        app.keep_case()                                     # sonst fehlte dem offenen Entwurf das zuletzt Getippte
        app.refresh_cases()
        now = {c.id: c for c in app.known_cases}
        sel = [now.get(c.id, c) for c in self._chosen()]
        if not sel or app._busy:
            return None
        todo, skipped = batch.split(sel, "claude", app.edition)
        if not todo:
            app.var_info.set("Keiner der markierten Fälle lässt sich so analysieren: " + ", ".join(dict.fromkeys(tr(w) for _, w in skipped)) + ".")
            return None
        self._presort = triage.Window(app, self, todo)
        return self._presort

    # ---------- Zusammenlegen ----------
    def join(self) -> merge.Window | None:
        """Markierte Entwürfe mit derselben Ursache zu einem machen, erst mit Vorschau (merge.py)."""
        app = self.app
        if app._busy or app.batch:
            app.var_info.set("Das geht erst, wenn die laufende Arbeit fertig ist.")
            return None
        app.report_page.link_entered()
        app.keep_case()                                     # sonst fehlte dem offenen Entwurf das zuletzt Getippte
        app.refresh_cases()
        now = {c.id: c for c in app.known_cases}
        group, why = merge.fitting([now.get(i, self.shown[i]) for i in self.tree.selection() if i in self.shown])
        if why:
            app.var_info.set(why)
            return None
        return merge.Window(app, group)

    # ---------- Mehrere analysieren ----------
    def analyse(self, engine: str):
        """Markierte Entwürfe nacheinander, bei Claude erst nach einer Rückfrage."""
        app = self.app
        app.report_page.link_entered()
        app.keep_case()                                     # sonst fehlte dem offenen Entwurf das zuletzt Getippte
        app.refresh_cases()
        now = {c.id: c for c in app.known_cases}
        sel = [now.get(c.id, c) for c in self._chosen()]
        if not sel or app._busy:
            return
        todo, skipped = batch.split(sel, engine, app.edition)
        if not todo:
            app.var_info.set("Keiner der markierten Fälle lässt sich so analysieren: " + ", ".join(dict.fromkeys(tr(w) for _, w in skipped)) + ".")
            return
        if not app.engine_ready(engine):
            app.var_info.set("Ollama ist nicht bereit. Rechts oben auf ↻ klicken." if engine == "ollama" else "Claude Code nicht gefunden.")
            return
        review = self.REVIEWS[self.cmb_review.current()] if engine == "ollama" else "ohne"
        paid = review in ("automatisch", "Claude")
        if paid and not app.engine_ready("claude"):
            app.var_info.set("Claude Code nicht gefunden.")
            return
        # „automatisch“ gibt je Fall höchstens einmal weiter
        each = max(1, int(app.cfg.get("review_rounds_claude", 1))) if review == "Claude" else 1
        if (engine == "claude" or paid) and not messagebox.askyesno("Mit Claude analysieren" if engine == "claude" else "Claude als Prüfer",
                                                                    batch.question(todo, skipped, each if paid else 0, app.same_title), default="no"):
            return
        go = lambda steps: batch.Batch(app, todo, skipped, engine, self._analysed, "" if review == "ohne" else review, self.cmb_model.get() if engine == "ollama" else "", steps=steps)
        if engine == "ollama" and (text := batch.steps_text(todo)):
            batch.Ask(app, todo, text, go)
        else:
            go(True)

    def _analysed(self, rest: list[str], unclear: list[str]):
        """Übrige markieren, damit ein Klick weitermacht. Sind alle durch: was unklar blieb, für Claude."""
        self.fill()
        self.tree.selection_set([i for i in rest or unclear if i in self.shown])

    # ---------- Aktionen ----------
    def open_case(self):
        if (sel := self._chosen()) and not self.app._busy:
            if sel[0].kind:
                self.app.open_suggestion(sel[0].file)
            else:
                self.app.open_case_file(sel[0].file)

    def open_link(self):
        if sel := self._chosen():
            self.app.report_page.show_post(sel[0].link)

    def _menu(self, e):
        """Rechtsklick: gilt für alle markierten Fälle, oder für den Fall unter dem Mauszeiger."""
        row = self.tree.identify_row(e.y)
        if not row:
            return
        if row not in self.tree.selection():
            self.tree.selection_set(row)
        self.tree.focus(row)
        m = self.menu()
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()

    def menu(self) -> tk.Menu:
        sel, p = [self.shown[i] for i in self.tree.selection() if i in self.shown], self.app.pal
        m = tk.Menu(self.tree, tearoff=False, bg=p["field"], fg=p["fg"], activebackground=p["sel"], activeforeground=p["selfg"],
                    disabledforeground=p["muted"], relief="flat")
        one, busy = len(sel) == 1, self.app._busy
        m.add_command(label=tr("Fall öffnen"), command=self.open_case, state="normal" if one and not busy else "disabled")
        m.add_command(label=tr("↗ Beitrag"), command=self.open_link, state="normal" if one and sel[0].link else "disabled")
        m.add_command(label="🏷 " + tr("Tags …"), command=self.pick_tags, state="normal" if any(not c.kind for c in sel) else "disabled")
        idea = one and not sel[0].kind and suggest.find(self.app.SUGGESTIONS, self._idea_of(sel[0]))
        m.add_command(label=tr("↗ Vorschlag dazu öffnen" if idea else "💡 Vorschlag daraus machen …"), command=(lambda: self.app.open_suggestion(idea)) if idea else self.to_suggestion,
                      state="normal" if one and not sel[0].kind and not busy else "disabled")
        m.add_separator()
        m.add_command(label="⧉ " + tr("Zusammenlegen …") + (f" ({len(sel)})" if len(sel) > 1 else ""), command=self.join, state="normal" if len(sel) > 1 and not busy else "disabled")
        rest = [c for c in sel if not c.archived]
        m.add_command(label=tr("Ins Archiv") + (f" ({len(rest)})" if len(rest) > 1 else ""), command=lambda: self.archive(rest),
                      state="normal" if rest and not busy else "disabled")
        m.add_command(label="🗑 " + tr("Löschen …") + (f" ({len(sel)})" if len(sel) > 1 else ""), command=lambda: self.delete(sel),
                      state="normal" if sel and not busy else "disabled")
        if auto := self.auto_drafts():
            m.add_separator()
            m.add_command(label="🗑 " + tr("Alle automatisch gefundenen Entwürfe löschen …") + f" ({len(auto)})", command=lambda: self.delete(auto),
                          state="disabled" if busy else "normal")
        return m

    def _idea_of(self, c: cs.Case) -> str:
        """Kennung des Vorschlags zu diesem Fall. Beim offenen Fall zählt, was das Fenster weiß."""
        return self.app._to_suggestion if c.id == self.app.case_id(create=False) else c.suggestion

    def to_suggestion(self) -> digest.ToSuggestion | None:
        """Fall öffnen, dann dieselbe Vorschau wie „💡 Aus diesem Fall …“."""
        app, sel = self.app, self._chosen()
        if len(sel) != 1 or sel[0].kind or app._busy:
            return None
        if sel[0].id != app.case_id(create=False):
            app.open_case_file(sel[0].file)
            if sel[0].id != app.case_id(create=False):       # ging nicht auf, der Grund steht unten im Fenster
                return None
        return digest.to_suggestion(app)

    def archive(self, sel: list[cs.Case]):
        ideas = [c.file for c in sel if c.kind]
        self.app.close_suggestion(ideas)
        moved = suggest.move(ideas, True)
        if len(ideas) < len(sel):
            self.app.to_archive([c.file for c in sel if not c.kind])
        else:
            self.app.var_info.set("1 Vorschlag ins Archiv verschoben." if len(moved) == 1 else f"{len(moved)} Vorschläge ins Archiv verschoben.")
        self.fill()

    def delete(self, sel: list[cs.Case]):
        if not messagebox.askyesno("Fälle löschen", cs.delete_question(sel, more=self.app.same_title), icon="warning", default="no"):
            return
        self.app.close_suggestion([c.file for c in sel])
        for i in self.app.delete_cases(sel):
            self.hints.pop(i, None)
        self.fill()

    def set_status(self):
        status, sel, app = cs.STATUS[self.cmb_set.current()], self._chosen(), self.app
        self.cmb_set.set("")
        keep = self.tree.selection()
        failed = 0
        app.close_suggestion([c.file for c in sel])
        for c in sel:
            if c.id == app.case_id(create=False):
                app.report_page.set_status(status)      # offener Fall: sonst überschriebe das nächste Speichern den Status
            else:
                failed += not cs.write_fields(c.file, status=status)
        if sel:
            app.refresh_cases()
            self.fill()
            self.tree.selection_set([i for i in keep if i in self.shown])
            app.var_info.set((f"1 Fall auf „{tr(status)}“ gestellt." if len(sel) - failed == 1 else f"{len(sel) - failed} Fälle auf „{tr(status)}“ gestellt.") + (f" {failed} nicht beschreibbar." if failed else ""))
