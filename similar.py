"""
Ähnliche Fehler suchen (ohne KI, nur lesen). Zurzeit eine Fehlerart: Platzhalter in Texten, deren Ziel nie gespeichert wird.

  „Der Planet [ziel_x.GetName] …“, aber kein Skript in Mod oder Stellaris enthält save_event_target_as = ziel_x.
  Im Spiel bleibt die Stelle dann vermutlich leer.

Das ist ein Verdacht, kein Beweis. Aussortiert wird, was das Grundspiel in seinen Texten selbst benutzt, was sich aus Parametern
zusammensetzt und Texte, die kein Skript mehr nennt. Funde mit derselben Ursache bilden eine Gruppe: derselbe Name, derselbe Text
oder durchnummerierte Namen wie ziel_1 bis ziel_4.
"""
from __future__ import annotations

import difflib
import json
import re
import threading
import time
import tkinter as tk
from dataclasses import dataclass, field
from pathlib import Path
from tkinter import ttk

import cases as cs
import places
import report as rp
from lang import tr

COMMAND = re.compile(r"\[([^\[\]]+)\]")
TARGET = re.compile(r"\s*(?:event_target:)?([A-Za-z_]\w*)\.\s*[A-Za-z]")
SAVE = re.compile(r"\bsave_(?:global_)?event_target_as\s*=\s*\"?([\w.@:$]+)")
PARAM = re.compile(r"\$(\w+)(?:\|[^$]*)?\$")
SCOPE = re.compile(r"(?:from|prev)+|root|this|owner|controller|leader|ruler|heir|overlord|species|planet|star|solar_system|fleet|system|federation|"
                   r"alliance|capital_scope|parameter", re.I)
TOKEN = re.compile(r"[A-Za-z_][\w.\-']*")
EVENT = re.compile(r"^([A-Za-z]\w*\.\d+)(?:\.|_|$)")
FITS = re.compile(r"event_target|\[\w+\.Get|erscheint im Spiel LEER|platzhalter|(?:name|titel)\w*\s[^.\n]{0,60}(?:fehl|leer)|(?:fehl|leer)\w*\s[^.\n]{0,60}(?:name|titel)|"
                  r"missing name|empty name|name is (?:missing|empty)", re.I)
ONLY_CHECKED, IN_COMMENT, AS_FLAG = "Text erscheint vermutlich nie", "Speichern nur im Kommentar", "nur als Flag gesetzt"
NEVER_FIRED = "Event wird nie ausgelöst"
AUTO = "similar"                        # Kennzeichen im gespeicherten Fall


@dataclass
class Place:
    key: str                            # Textschlüssel
    text: str
    loc: str                            # Textdatei : Zeile
    names: list[str]                    # Ziele, die in diesem Text fehlen
    script: str = ""                    # erste Skriptstelle, die den Text benutzt
    line: int = 0


@dataclass
class Group:
    """Funde mit einer gemeinsamen Ursache. Daraus wird höchstens ein Entwurf."""
    names: list[str]
    places: list[Place]
    notes: dict[str, str] = field(default_factory=dict)     # Name -> Hinweis mit Fundstelle
    like: dict[str, str] = field(default_factory=dict)      # Name -> ähnlicher Name, der gespeichert wird
    unfired: bool = False                                   # keines der Events wird irgendwo ausgelöst
    known: str = ""                                         # Titel des Falls, der das schon abdeckt

    @property
    def events(self) -> list[str]:
        return list(dict.fromkeys(m.group(1) for p in self.places if (m := EVENT.match(p.key))))

    @property
    def harmless(self) -> bool:
        return self.unfired or all(self.notes.get(n, "").startswith(ONLY_CHECKED) for n in self.names)

    def ids(self) -> dict[str, str]:
        """Woran ein späterer Lauf und „Schon gemeldet?“ den Fall wiedererkennen."""
        return {f"ziel {n.lower()}": n for n in self.names} | {e.lower(): e for e in self.events}


def fits(case_text: str) -> bool:
    """Sieht der offene Fall nach dieser Fehlerart aus?"""
    return bool(FITS.search(case_text))


def _targets(text: str) -> list[str]:
    return [m.group(1) for c in COMMAND.findall(text) if (m := TARGET.match(c)) and not SCOPE.fullmatch(m.group(1))]


def _vanilla_names(game_root: Path) -> set[str]:
    """Alles, was das Grundspiel in eigenen Texten vor den Punkt schreibt: Das setzt teils das Spiel selbst."""
    out = set()
    for p in (Path(game_root) / "localisation" / "english").rglob("*.yml"):
        try:
            out |= {n.lower() for n in _targets(p.read_text(encoding="utf-8-sig", errors="replace"))}
        except OSError:
            continue
    return out


def _composed(templates: set[str], names: set[str], lines) -> set[str]:
    """Namen, die aus einem Parameter entstehen: save_event_target_as = $ZIEL$ und irgendwo ZIEL = name."""
    params = {p for t in templates for p in PARAM.findall(t)}
    if not params:
        return set()
    rx, values = re.compile(r"\b(" + "|".join(map(re.escape, params)) + r")\s*=\s*\"?([\w.]+)"), {}
    for code in lines:
        for p, v in rx.findall(code):
            values.setdefault(p, set()).add(v.lower())
    out = set()
    for t in templates:
        t, used = t.split("@")[0], set(PARAM.findall(t))
        if len(used) == 1:
            out |= names & {PARAM.sub(lambda m, v=v: v, t).lower() for v in values.get(next(iter(used)), ())}
        elif used:
            parts = re.split(r"(\$\w+(?:\|[^$]*)?\$)", t)
            any_ = re.compile("".join(r"[\w.]+" if x.startswith("$") else re.escape(x) for x in parts), re.I)
            if len(re.sub(r"\W|_", "", "".join(x for x in parts if not x.startswith("$")))) >= 3:
                out |= {n for n in names if any_.fullmatch(n)}
    return out


def find(ix, english: dict, game_root: Path, progress=lambda m: None) -> list[Group]:
    """ix: Verzeichnis aller Skripte (deps.Index), english: englische Texte (scanner.LocIndex.entries)."""
    progress("Vergleiche Platzhalter mit dem Grundspiel …")
    vanilla = _vanilla_names(game_root)
    texts: dict[str, list[str]] = {}
    for key, e in english.items():
        if e.source != "vanilla" and "[" in e.text and (names := [n for n in dict.fromkeys(_targets(e.text)) if n.lower() not in vanilla]):
            texts[key] = names
    progress("Prüfe, welche Ziele gespeichert werden …")
    saved: dict[str, str] = {}
    templates, comments = set(), {}
    code_lines = []                                         # Zeilen mit „=“, darin stehen die Werte der Parameter
    for rel, lines in ix.lines.items():
        for no, line in enumerate(lines, 1):
            code, mark, comment = line.partition("#")
            if "=" in code:
                code_lines.append(code)
            if "event_target_as" not in line:
                continue
            for n in SAVE.findall(code):
                if "$" in n:
                    templates.add(n)
                else:
                    saved.setdefault(n.split("@")[0].lower(), n.split("@")[0])
            for n in SAVE.findall(comment) if mark else ():
                comments.setdefault(n.split("@")[0].lower(), f"{rel}:{no}")
    names = {n.lower() for ns in texts.values() for n in ns} - saved.keys()
    names -= _composed(templates, names, code_lines)
    texts = {k: left for k, ns in texts.items() if (left := [n for n in ns if n.lower() in names])}
    progress("Suche, wo die Texte benutzt werden …")
    base = lambda k: re.sub(r"_(?:desc|name)$", "", k, flags=re.I).lower()
    wanted = {k.lower() for k in texts} | {base(k) for k in texts}
    used: dict[str, tuple[str, int]] = {}
    for rel, lines in ix.lines.items():
        joined = "\n".join(lines)
        if not wanted & {w.lower() for w in set(TOKEN.findall(joined))}:
            continue
        for no, line in enumerate(lines, 1):
            for w in TOKEN.findall(line.split("#", 1)[0]):
                if w.lower() in wanted:
                    used.setdefault(w.lower(), (rel, no))
    embedded = {r.lower() for e in english.values() if "$" in e.text for r in re.findall(r"\$([\w.\-]+)(?:\|[^$]*)?\$", e.text)}
    places = []
    for key, ns in texts.items():
        at = used.get(key.lower()) or used.get(base(key))
        if at or key.lower() in embedded:                   # sonst zeigt den Text niemand mehr
            e = english[key]
            places.append(Place(key, e.text, f"{e.file}:{e.line}", ns, *(at or ("", 0))))
    groups = _group(places)
    for g in groups:
        g.unfired = all(EVENT.match(p.key) for p in g.places) and all(_unfired(ix, e) for e in g.events)
        for n in g.names:
            g.notes[n] = _note(ix, n, comments)
            near = difflib.get_close_matches(n.lower(), saved, 1, .9)
            if near and not (len(near[0]) == len(n) and re.sub(r"\d+$", "", near[0]) == re.sub(r"\d+$", "", n.lower())):   # …_4 zu …_3 sagt nichts
                g.like[n] = saved[near[0]]
    return sorted(groups, key=lambda g: (g.harmless, -len(g.places), g.names[0].lower()))


def _unfired(ix, event: str) -> bool:
    """is_triggered_only = yes, aber keine Stelle nennt das Event."""
    if event not in ix.event_defs or ix.calls.get(event):
        return False
    rel, no = ix.event_defs[event]
    a, b = ix.block(rel, ix.owner(rel, no)[1])
    return any(re.search(r"\bis_triggered_only\s*=\s*yes", l.split("#", 1)[0]) for l in ix.lines[rel][a - 1:b])


def _group(places: list[Place]) -> list[Group]:
    """Zusammen gehört, was denselben Namen, denselben Text oder denselben durchnummerierten Stamm hat."""
    parent: dict[str, str] = {}

    def root(x: str) -> str:
        parent.setdefault(x, x)
        while parent[x] != x:
            x = parent[x]
        return x
    for p in places:
        for n in p.names:
            stem = re.sub(r"_?\d+$", "", n.lower())
            parent[root("n " + n.lower())] = root("t " + p.key.lower())
            if stem != n.lower():
                parent[root("n " + n.lower())] = root("s " + stem)
    out: dict[str, Group] = {}
    for p in places:
        g = out.setdefault(root("t " + p.key.lower()), Group([], []))
        g.places.append(p)
        g.names += [n for n in p.names if n not in g.names]
    return list(out.values())


def _note(ix, name: str, comments: dict[str, str]) -> str:
    """Hinweis aus dem Skript: Was gibt es zu diesem Namen, wenn schon nicht das Speichern?"""
    low = name.lower()
    if low in comments:
        return f"{IN_COMMENT}: {comments[low]}"
    refs = [(kind, r) for (kind, n), rs in ix.refs.items() if n.lower() == low for r in rs]
    flag = next((r for kind, r in refs if kind.startswith("Flag") and not r.reads), None)
    if flag:
        return f"{AS_FLAG}: {flag.rel}:{flag.line}"
    asked = [r for kind, r in refs if kind.startswith("Ziel")
             and re.search(r"exists\s*=\s*\"?event_target:" + re.escape(name), ix.lines[r.rel][r.line - 1], re.I)]
    return f"{ONLY_CHECKED}: {asked[0].rel}:{asked[0].line}" if asked else ""


def mark_known(groups: list[Group], known: list) -> None:
    """„Schon gemeldet?“: eigene Fälle zum selben Ziel, Event oder Text."""
    for g in groups:
        names = g.ids() | {p.key.lower(): p.key for p in g.places}
        own = [c for c in known if not c.kind]
        found = cs.earlier(names, own, "") or [(c, []) for c in sorted(own, key=lambda c: c.status in cs.UNSENT)      # steht nur als Name in der Beschreibung
                                               if any("_" in n and n.lower() in c.words for n in g.names)]
        g.known = f"{found[0][0].title[:60]} ({found[0][0].status or 'ohne Status'})" if found else ""


# --------------------------------------------------------------------------
# Entwürfe
# --------------------------------------------------------------------------

def draft(g: Group, version: str, edition: str) -> dict:
    """Inhalt eines Entwurfs. Beschreibung deutsch wie von Hand, der Bericht englisch und als Verdacht formuliert."""
    many, first = len(g.names) > 1, g.places[0]
    names = ", ".join(f"`{n}`" for n in g.names[:6]) + (f" und {len(g.names) - 6} weitere" if len(g.names) > 6 else "")
    desc = [f"Platzhalter ohne Ziel: {g.names[0]}" + (f" (+{len(g.names) - 1})" if many else ""), "",
            f"{'Diese Ziele werden' if many else 'Dieses Ziel wird'} in Texten benutzt, aber nirgends gespeichert (save_event_target_as): {names}. "
            "Gesucht wurde in allen Skripten von Mod und Stellaris. Im Spiel bleibt die Stelle vermutlich leer.", ""]
    shown = [p for i, p in enumerate(g.places) if (m := EVENT.match(p.key)) is None or m.group(1) in g.events[:3]][:6]
    desc += [f"- {p.key} ({p.loc}): {', '.join(p.names[:4])}" for p in shown]
    desc += [f"- dazu {len(g.places) - len(shown)} weitere Texte, siehe Bugreport"] if len(g.places) > len(shown) else []
    desc += [f"Hinweis zu {n}: {g.notes[n]}" for n in g.names[:6] if g.notes.get(n)]
    desc += [f"Ähnlicher Name, der gespeichert wird: {g.like[n]} (statt {n})" for n in g.names[:6] if n in g.like]
    problem = [f"Text placeholder{'s' if many else ''} without a saved event target: " + ", ".join(f"`{n}`" for n in g.names[:12])
               + (f" and {len(g.names) - 12} more" if len(g.names) > 12 else "") + ".",
               "No script in the mod or the base game saves " + ("them" if many else "it") + " with save_event_target_as, so that part of the text is probably empty.",
               "Found by a script check, not yet confirmed in game.", "Texts:"]
    problem += [f"- `{p.key}` ({p.loc})" for p in g.places[:15]] + ([f"- and {len(g.places) - 15} more"] if len(g.places) > 15 else [])
    where = next((f"{p.script}, line {p.line}" for p in g.places if p.script), first.loc)
    return {"when": time.strftime("%Y-%m-%d %H:%M"), "title": desc[0], "desc": "\n".join(desc).strip(), "status": "Entwurf", "auto": AUTO, "log_ids": g.ids(),
            "task": "Prüfe, ob der Platzhalter im Spiel wirklich leer bleibt: Wird das Ziel doch irgendwo gespeichert oder mitgegeben?",
            "bugreport": {"edition": edition, "vars": {
                "title": f"Text placeholder without event target: {g.names[0]}"[:90], "what_where": where, "mod_version": version,
                "recent_event": g.events[0] if g.events else ""}, "txt": {"problem": "\n".join(problem)}}}


def create(groups: list[Group], folder: Path, version: str, edition: str) -> list[str]:
    """Entwürfe anlegen. Ergebnis: ihre Kennungen."""
    out = []
    folder.mkdir(exist_ok=True)
    for g in groups:
        if g.known:
            continue
        cid = cs.new_id(folder)
        (folder / f"{cid}.json").write_text(json.dumps(draft(g, version, edition), ensure_ascii=False, indent=1), encoding="utf-8")
        out.append(cid)
    return out


# --------------------------------------------------------------------------
# Fenster
# --------------------------------------------------------------------------

class Window(tk.Toplevel):
    """Verdachtsfälle ansehen, auswählen und als Entwürfe anlegen. Von selbst entsteht nichts."""

    COLUMNS = (("name", "Ziel", 330, True), ("n", "Texte", 60, False), ("event", "Event", 230, True), ("note", "Hinweis", 330, True), ("known", "Schon gemeldet?", 200, True))

    def __init__(self, app, case_text: str = ""):
        super().__init__(app)
        self.app, self.groups = app, []
        self.title("Ähnliche Fehler suchen")
        places.remember(app, self, "similar", (int(1180 * app.scale), int(660 * app.scale)))
        self.minsize(int(760 * app.scale), int(420 * app.scale))
        self.transient(app)
        f = ttk.Frame(self, padding=14)
        f.pack(fill="both", expand=True)
        app._wrapped(ttk.Label(f, style="Muted.TLabel", text="Sucht Platzhalter in englischen Texten der Mod, deren Ziel kein Skript speichert. Im Spiel bleibt die Stelle dann "
                               "vermutlich leer. Das ist ein Verdacht, kein Beweis: Bitte jeden Entwurf prüfen, bevor du ihn meldest.")).pack(fill="x")
        if case_text.strip() and not fits(case_text):
            app._wrapped(ttk.Label(f, foreground=app.pal["warn"], text="Der offene Fall sieht nach einer anderen Fehlerart aus. Gesucht werden zurzeit nur leere Platzhalter in Texten."
                                   )).pack(fill="x", pady=(4, 0))
        find = ttk.Frame(f)
        find.pack(fill="x", pady=(8, 4))
        ttk.Label(find, text="Suche:").pack(side="left")
        self.var_search = tk.StringVar(self)
        ttk.Entry(find, textvariable=self.var_search, width=34).pack(side="left", padx=4)
        self.var_search.trace_add("write", lambda *_: self.fill())
        row = ttk.Frame(f)
        row.pack(side="bottom", fill="x", pady=(10, 0))
        self.btn = ttk.Button(row, text="Entwürfe anlegen", style="Accent.TButton", command=self.make, state="disabled")
        self.btn.pack(side="left")
        ttk.Button(row, text="Alle auswählen", command=self.pick_all).pack(side="left", padx=8)
        ttk.Button(row, text="Schließen", command=self.destroy).pack(side="right")
        self.var_count = tk.StringVar(self, value="Suche …")
        ttk.Label(f, textvariable=self.var_count, style="Muted.TLabel").pack(side="bottom", anchor="w", pady=(6, 0))
        self.txt = app._textbox(f, height=9)
        self.txt.master.pack(side="bottom", fill="x", pady=(8, 0))
        self.txt.bind("<Destroy>", lambda e: self.txt in app.texts and app.texts.remove(self.txt))
        self.tree = app._tree(f, self.COLUMNS, name="similar", picks=("event", "note", "known"), count=True)
        self.tree.table.total = lambda: len(self.groups)
        self.tree.tag_configure("off", foreground=app.pal["muted"])
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show())
        self.bind("<Escape>", lambda e: self.destroy())
        app.apply_theme()

    def run(self):
        app, (mod, game) = self.app, self.app._paths()
        if game is None:                                     # ohne Grundspiel wäre jedes zweite Ziel verdächtig
            self.var_count.set("Dafür muss unter ⚙ Einstellungen der Stellaris-Ordner stimmen.")
            return
        app._set_busy(True, "Suche ähnliche Fehler …")
        say = lambda m: app.q.put(("info", m))

        def work():
            try:
                app._ensure_index(mod, game)
                found = find(app.deps_page.index(), app.index.entries.get("english", {}), game, say)
                app.q.put(("callback", lambda: self._done(found)))
            except Exception as exc:  # noqa: BLE001
                app.q.put(("error", f"Suche fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _done(self, groups: list[Group]):
        app = self.app
        app._set_busy(False, "Ähnliche Fehler: 1 Verdachtsfall." if len(groups) == 1 else f"Ähnliche Fehler: {len(groups)} Verdachtsfälle.")
        if self.winfo_exists():
            app.refresh_cases()
            mark_known(groups, app.known_cases)
            self.groups = groups
            self.fill()

    @staticmethod
    def hint(g: Group) -> str:
        """Der wichtigste Hinweis in einer Zeile."""
        if g.unfired:
            return tr(NEVER_FIRED)
        note = next((g.notes[n].split(": ")[0] for n in g.names if g.notes.get(n)), "")
        if note:
            return tr(note)
        like = next(iter(g.like.values()), "")
        return tr(f"ähnlich: {like}") if like else ""

    def fits(self, g: Group) -> bool:
        """Kommen alle gesuchten Wörter in Namen, Texten, Events oder Hinweisen vor?"""
        text = " ".join([*g.names, *g.events, *(f"{p.key} {p.loc} {p.script}" for p in g.places), self.hint(g), g.known]).lower()
        return all(w in text for w in self.var_search.get().lower().split())

    def fill(self):
        """Was gerade nicht zu sehen ist, ist auch nicht ausgewählt."""
        chosen = self.tree.selection()
        self.tree.delete(*self.tree.get_children())
        for i, g in enumerate(self.groups):
            if not self.fits(g):
                continue
            more = lambda items: ", ".join(items[:1]) + (f"  (+{len(items) - 1})" if len(items) > 1 else "")
            self.tree.insert("", "end", iid=str(i), tags=("off",) if g.known or g.harmless else (),
                             values=(more(g.names), len(g.places), more(g.events or [p.key for p in g.places]), self.hint(g), g.known))
        self.tree.selection_set([i for i in chosen if self.tree.exists(i)])
        self.show()

    def chosen(self) -> list[Group]:
        return [g for i in self.tree.selection() if not (g := self.groups[int(i)]).known]

    def pick_all(self):
        """Ohne Bekanntes und ohne vermutlich Harmloses."""
        self.tree.selection_set([i for i in self.tree.get_children() if not (g := self.groups[int(i)]).known and not g.harmless])

    def show(self):
        new, sel = self.chosen(), [self.groups[int(i)] for i in self.tree.selection()]
        self.btn.configure(state="normal" if new else "disabled")
        known = sum(bool(g.known) for g in self.groups)
        self.var_count.set(("1 Entwurf wird angelegt." if len(new) == 1 else f"{len(new)} Entwürfe werden angelegt, einer je Ursache." if new else "Dafür gibt es schon einen Fall, es entsteht kein neuer Entwurf." if sel else
                            f"{len(self.groups)} Verdachtsfälle, davon {known} schon gemeldet. Mehrere auswählen: Strg oder Umschalt + Klick.") if self.groups else
                           "Nichts gefunden." if not self.app._busy else "Suche …")
        g = sel[0] if len(sel) == 1 else None
        self.app._set_text(self.txt, "" if g is None else "\n".join(
            [", ".join(g.names)] + [f"{n}: {tr(t.split(': ')[0])}: {t.split(': ', 1)[-1]}" for n in g.names if (t := g.notes.get(n))]
            + [tr(f"ähnlich: {x}") for x in g.like.values()] + [""]
            + [f"{p.key}  ({p.loc})" + (f"  ←  {p.script}:{p.line}" if p.script else "") + f"\n   \"{p.text[:300]}\"" for p in g.places[:12]]))

    def make(self):
        app, new = self.app, self.chosen()
        if not new or app.locked:
            return
        ids = create(new, app.CASES, rp.mod_hash(app.version), app.edition)
        self.destroy()
        app.refresh_cases()
        app.cases_page.show_auto(ids)
        app.var_info.set("1 Entwurf angelegt. Prüfen: unter „Meldungen“ markiert lassen und „Lokal analysieren“ klicken." if len(ids) == 1 else
                         f"{len(ids)} Entwürfe angelegt. Prüfen: unter „Meldungen“ markiert lassen und „Lokal analysieren“ klicken.")
