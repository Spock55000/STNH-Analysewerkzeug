"""
Ablauf-Protokoll: ein Protokoll je Programmlauf, getrennt von den Fällen.

  debug/_laeufe/<Start>.log   Knöpfe, Haken, Auswahllisten, markierte Zeilen, Tasten, Reiter, Fenster, Rückfragen mit Antwort,
                              Meldungen und nach jeder Bedienung, wie viele Zeilen die sichtbaren Listen zeigen

Eingehängt wird an einer Stelle (install), darum sind neue Knöpfe und Listen von selbst dabei. Getippter Text steht nie darin, nur Feld
und Länge. Geschrieben wird im Hintergrund, und jeder Fehler hier bleibt folgenlos: Das Protokoll darf das Werkzeug nie stören.
"""
from __future__ import annotations

import collections
import functools
import queue
import re
import threading
import time
import tkinter as tk
import weakref
from pathlib import Path
from tkinter import commondialog, ttk

import lang
import winstate
from cases import private

KEEP_RUNS, PART = 20, 1_000_000         # so viele Läufe bleiben liegen; ein Lauf belegt höchstens zwei Teile zu je 1 MB
SHOWN = 5000                            # Zeilen im Fenster „Debug-Verlauf“
LOOK = 400                              # Millisekunden nach einer Bedienung, dann hat sich die Liste meist geändert
CASE = re.compile(r"\d{4}-\d\d-\d\d_\d{6}")
KEYS = re.compile(r"F\d{1,2}|Escape|Return|Delete|Tab")
CHECKS = (ttk.Checkbutton, tk.Checkbutton)
BOXES = CHECKS + (ttk.Radiobutton, tk.Radiobutton)
DIALOGS = {"tk_getOpenFilename": "Dateiauswahl", "tk_getOpenFile": "Dateiauswahl", "tk_getSaveFile": "Speichern unter", "tk_chooseDirectory": "Ordnerauswahl"}

asking: "tuple[str, int] | None" = None      # gerade offenes Fenster von Windows: (Art, so viele eigene Fenster waren vorher zu sehen). crash.py fragt danach
current: "Log | None" = None            # Protokoll des laufenden Programms


class Log:
    def __init__(self, folder: Path):
        self.began = time.strftime("%Y-%m-%d %H:%M:%S")      # wie in debug/fehler.log
        self.file = Path(folder) / f"{time.strftime('%Y-%m-%d_%H%M%S')}.log"
        self._recent: collections.deque = collections.deque(maxlen=SHOWN)      # für das Fenster „Debug-Verlauf“
        self._count, self._lock = 0, threading.Lock()
        self._q: queue.SimpleQueue = queue.SimpleQueue()
        self._thread = threading.Thread(target=self._write, daemon=True)
        self._thread.start()

    def note(self, kind: str, text: str = "") -> None:
        """Aus jedem Thread aufrufbar, kehrt sofort zurück."""
        now = time.time()
        text = re.sub(r"\s*\n\s*", " / ", str(text))[:600]
        line = f"{time.strftime('%H:%M:%S', time.localtime(now))}.{int(now % 1 * 1000):03d}  {kind:<12}{text}\n"
        self._q.put(line)
        with self._lock:
            self._recent.append((kind, line))
            self._count += 1

    def since(self, seen: int) -> tuple[list[tuple[str, str]], int]:
        """(Art, Zeile) nach den ersten seen Zeilen dieses Laufs, dazu die neue Anzahl. Aufgehoben werden die letzten SHOWN."""
        with self._lock:
            new = min(self._count - seen, len(self._recent))
            return (list(self._recent)[-new:] if new > 0 else []), self._count

    def look_soon(self, w) -> None:
        look_soon(w)

    def close(self) -> None:
        self._q.put(None)
        self._thread.join(1)

    def _write(self) -> None:
        try:
            self.file.parent.mkdir(parents=True, exist_ok=True)
            for old in sorted(self.file.parent.glob("*.log"), key=lambda f: f.name[:17])[:-(KEEP_RUNS * 2 - 1)]:
                old.unlink(missing_ok=True)
        except OSError:
            pass
        while True:
            lines, end = [self._q.get()], False
            while not self._q.empty() and len(lines) < 500:
                lines.append(self._q.get())
            if None in lines:
                lines, end = lines[:lines.index(None)], True
            try:
                if self.file.is_file() and self.file.stat().st_size > PART:
                    self.file.replace(self.file.with_name(self.file.stem + "_davor.log"))
                if lines:
                    with self.file.open("a", encoding="utf-8") as fh:
                        fh.write(private("".join(lines)))
            except (OSError, ValueError):
                pass
            if end:
                return


def note(kind: str, text: str = "") -> None:
    if current:
        current.note(kind, text)


# --------------------------------------------------------------------------
# Wie heißt das, was angeklickt wurde? Immer deutsch, egal welche Sprache eingestellt ist.
# --------------------------------------------------------------------------

def _text(w) -> str:
    try:
        text = lang._shown.get(w) or str(w.cget("text"))
    except (tk.TclError, TypeError):
        return ""
    if not re.search(r"[^\W\d_]{2}", text) and getattr(w, "_tip", None):       # nur ein Symbol: Erklärung nehmen
        return f"{text} {w._tip.text}".strip()
    return text


def _name(w) -> str:
    """Beschriftung eines Felds: die nächste davor, notfalls eine Ebene höher."""
    if own := getattr(w, "log_name", ""):
        return own
    node = w
    for _ in range(3):
        parent = node.master
        if parent is None or isinstance(node, tk.Toplevel):
            break
        before = parent.winfo_children()
        for x in reversed(before[:before.index(node)] if node in before else []):
            if isinstance(x, (ttk.Label, tk.Label, *BOXES)) and (t := _text(x)) and len(t) <= 90 and (not isinstance(x, BOXES) or t.endswith(":")):
                return t.strip().rstrip(":")
        node = parent
    return "Auswahlliste" if isinstance(w, ttk.Combobox) else "Feld ohne Namen"


def _where(w) -> str:
    """Fenster und Reiter, in denen das Feld liegt."""
    out, node = [], w
    while node is not None and node.master is not None:
        if isinstance(node, tk.Toplevel):
            out.append(f"Fenster „{lang._titles.get(node, '')}“")
            break
        if isinstance(node.master, ttk.Notebook):
            out.append(next((t for nb, child, t in reversed(lang._tabs) if nb is node.master and child is node), "Reiter ?").strip())
        elif own := getattr(node, "part_name", ""):          # aufklappbarer Teil, z. B. im Abgleich
            out.append(own)
        elif type(node).__name__ == "Beginner":
            out.append("Anfänger")
        node = node.master
    return " › ".join(reversed(out))


def _rows(tree: ttk.Treeview, ids) -> str:
    """Markierte Zeilen. Titel von Fällen sind getippter Text, dort steht die Fall-ID. log_ids an der Tabelle: Auch hier nur die Kennung, der Rest stammt von anderen."""
    def row(i):
        if CASE.match(i) or str(tree["columns"][0]) == "title" or getattr(tree, "log_ids", False):
            return i
        return " | ".join(str(v) for v in [tree.item(i, "text"), *tree.item(i, "values")] if v not in ("", None))[:90]
    return f"{len(ids)} markiert" + (": " + "; ".join(row(i) for i in ids[:5]) + (" …" if len(ids) > 5 else "") if ids else "")


def _value(w) -> str:
    if own := getattr(w, "log_value", None):
        return str(own())
    if isinstance(w, CHECKS):
        return "an" if (w.instate(["selected"]) if isinstance(w, ttk.Checkbutton) else w.getvar(str(w.cget("variable"))) in (1, "1", True)) else "aus"
    if isinstance(w, (ttk.Radiobutton, tk.Radiobutton)):
        return "gewählt"
    if isinstance(w, ttk.Combobox):
        return w.get()[:80]
    return f"{len(w.get())} Zeichen"


# --------------------------------------------------------------------------
# Einhängen
# --------------------------------------------------------------------------

def _quiet(fn):
    """Das Protokoll darf nie stören."""
    @functools.wraps(fn)
    def safe(*a, **k):
        try:
            return fn(*a, **k)
        except Exception:  # noqa: BLE001
            return None
    return safe


@_quiet
def _pressed(w, label: str = "") -> None:
    if isinstance(w, BOXES):
        note("Haken" if isinstance(w, CHECKS) else "Auswahl", f"{getattr(w, 'log_name', '') or _text(w) or _name(w)} = {_value(w)}  [{_where(w)}]")      # Schalter in den Einstellungen haben keinen Text
    else:
        note("Knopf", f"{label or getattr(w, 'log_name', '') or _text(w)}  [{_where(w)}]")
    look_soon(w)


born: "weakref.WeakKeyDictionary[tk.Toplevel, float]" = weakref.WeakKeyDictionary()      # Fenster -> wann der Klick kam, der es geöffnet hat, sonst wann es entstand. Für pace.Pace.opened
_since = [0.0]                            # seit wann der Befehl läuft, der gerade läuft. 0 = keiner


def _wrap(w, fn, label: str = ""):
    def run(*args):
        before, _since[0] = _since[0], time.perf_counter()
        try:
            _pressed(w, label)
            return fn(*args)
        finally:
            _since[0] = time.perf_counter() if before else 0.0      # dazwischen hat vielleicht jemand eine Rückfrage gelesen, die Zeit zählt nicht
    run._logged = True
    return run


def _patch() -> None:
    """Einmal je Programm: jeder Knopf, jeder Spaltenkopf und jedes Meldungsfenster läuft hier durch."""
    if getattr(tk.Misc, "_stnh_activity", False):
        return
    tk.Misc._stnh_activity = True
    options, heading, show = tk.Misc._options, ttk.Treeview.heading, commondialog.Dialog.show

    def new_options(self, cnf, kw=None):
        if isinstance(self, tk.Toplevel) and not hasattr(self, "tk_born"):      # läuft beim Entstehen jedes Fensters als Erstes
            self.tk_born = True
            born[self] = _since[0] or time.perf_counter()
        cnf = tk._cnfmerge((cnf, kw)) if kw else tk._cnfmerge(cnf)
        if isinstance(cnf, dict) and callable(cnf.get("command")) and not hasattr(cnf["command"], "_logged") \
                and not isinstance(self, (ttk.Scrollbar, tk.Scrollbar, tk.Scale)):
            cnf = dict(cnf)
            cnf["command"] = _wrap(self, cnf["command"], str(cnf.get("label", "")))
        return options(self, cnf)

    def new_heading(self, column, option=None, **kw):
        if callable(kw.get("command")):
            kw["command"] = _wrap(self, kw["command"], f"Spaltenkopf „{column}“")
        return heading(self, column, option, **kw)

    def new_show(self, **opts):
        o = {**self.options, **opts}
        kind = DIALOGS.get(self.command, "Rückfrage" if "yes" in str(o.get("type", "")) or "cancel" in str(o.get("type", "")) else "Hinweis")
        line = next((x for x in str(o.get("message", "")).splitlines() if x.strip()), "")
        note("Fenster", f"{kind} „{o.get('title', '')}“ {line[:200]}")
        global asking
        before, now = asking, winstate.look(threading.get_native_id())
        asking = kind, now.windows if now else 0
        try:
            got = show(self, **opts)
        finally:
            asking = before
            _since[0] = time.perf_counter() if _since[0] else 0.0      # die Zeit zum Lesen zählt nicht
        if kind in DIALOGS.values():
            files = [got] if isinstance(got, str) else list(got or ())
            got_text = ", ".join(Path(str(f)).name for f in files[:5] if f) + (f" … ({len(files)})" if len(files) > 5 else "") or "abgebrochen"
        else:
            got_text = str(got)
        note("Antwort", got_text)
        return got

    tk.Misc._options, ttk.Treeview.heading, commondialog.Dialog.show = new_options, new_heading, new_show


_watch = {"trees": weakref.WeakSet(), "seen": weakref.WeakKeyDictionary(), "fields": weakref.WeakKeyDictionary(), "job": None}


def install(root: tk.Tk, folder: Path) -> Log:
    """Vor dem Aufbau der Oberfläche aufrufen."""
    global current
    _patch()
    log = current = Log(folder)
    _watch.update(trees=weakref.WeakSet(), seen=weakref.WeakKeyDictionary(), fields=weakref.WeakKeyDictionary(), job=None)

    def on(seq, fn, cls=""):
        fn = _quiet(fn)
        root.bind_class(cls, seq, fn, add="+") if cls else root.bind_all(seq, fn, add="+")

    def chosen(e):
        note("Auswahl", f"{_name(e.widget)} = {_value(e.widget)}  [{_where(e.widget)}]")
        look_soon(e.widget)

    def rows(e):
        w = e.widget
        picked = _rows(w, w.selection()) if isinstance(w, ttk.Treeview) else f"{len(w.curselection())} markiert, Zeile {[i + 1 for i in w.curselection()][:5]}"
        if _watch["seen"].get(w, ("", ""))[1] != picked:              # Tk meldet auch, wenn das Werkzeug dieselbe Zeile neu setzt
            _watch["seen"][w] = (_watch["seen"].get(w, ("", ""))[0], picked)
            note("Zeilen", f"{picked}  [{_where(w)}]")

    def tab(e):
        nb = e.widget
        child = nb.nametowidget(nb.select())
        note("Reiter", _where(child))
        look_soon(nb)

    def key(e):
        combo = bool(e.state & 0x4) and e.keysym.lower() not in ("control_l", "control_r") and not e.state & 0x20000      # AltGr tippt Zeichen
        if KEYS.fullmatch(e.keysym) or combo:
            note("Taste", ("Strg + " if combo else "") + e.keysym + f"  [{_where(e.widget)}]")

    def field_in(e):
        if isinstance(e.widget, (tk.Text, tk.Entry, ttk.Entry)):
            _watch["fields"][e.widget] = _content(e.widget)

    def field_out(e):
        w = e.widget
        if isinstance(w, (tk.Text, tk.Entry, ttk.Entry)) and w in _watch["fields"] and (now := _content(w)) != _watch["fields"].pop(w):
            note("Eingabe", f"{_name(w)}: {now[0]} Zeichen  [{_where(w)}]")
            look_soon(w)

    def bare_box(e):
        """Haken ohne eigenen Befehl laufen nicht durch _wrap."""
        w = e.widget
        if isinstance(w, BOXES) and not str(w.cget("command")):
            root.after_idle(lambda: _pressed(w))

    def window(e, what):
        if not getattr(e.widget, "wm_overrideredirect", lambda: False)():       # Erklärungen beim Draufzeigen
            note("Fenster", f"{what}: „{lang._titles.get(e.widget, '')}“")

    for cls in ("Treeview", "Listbox"):
        on("<Map>", lambda e: _watch["trees"].add(e.widget), cls)
    on("<<ComboboxSelected>>", chosen)
    on("<<TreeviewSelect>>", rows)
    on("<<ListboxSelect>>", rows)
    on("<<NotebookTabChanged>>", tab)
    on("<KeyPress>", key)
    on("<FocusIn>", field_in)
    on("<FocusOut>", field_out)
    on("<ButtonRelease-1>", bare_box)
    on("<Map>", lambda e: window(e, "offen"), "Toplevel")
    on("<Destroy>", lambda e: window(e, "zu"), "Toplevel")
    return log


def _content(w) -> tuple[int, int]:
    text = w.get("1.0", "end-1c") if isinstance(w, tk.Text) else w.get()
    return len(text), hash(text)


@_quiet
def look_soon(w) -> None:
    """Gleich nachsehen, was die sichtbaren Listen jetzt zeigen. Mehrere Bedienungen kurz nacheinander zählen als eine."""
    root = w.nametowidget(".")
    if _watch["job"]:
        root.after_cancel(_watch["job"])
    _watch["job"] = root.after(LOOK, look)


@_quiet
def look() -> None:
    """Zeilenzahl, Filter und Hinweise der sichtbaren Listen festhalten, wenn sich etwas geändert hat."""
    _watch["job"] = None
    for w in list(_watch["trees"]):
        if not isinstance(w, ttk.Treeview) or not w.winfo_exists() or not w.winfo_viewable():
            continue
        top = w.get_children()
        below = sum(len(w.get_children(i)) for i in top)
        text = f"{len(top)} Zeilen" + (f" und {below} darunter" if below else "")
        hints = [_text(b) for h in w.winfo_children() if h.winfo_manager() for b in h.winfo_children() if isinstance(b, ttk.Button)]
        text += f", Hinweis mit Knopf „{hints[0]}“ zu sehen" if hints else ""
        if f := filters(w):
            text += ", Filter: " + f
        text += f"  [{_where(w)}]"
        old = _watch["seen"].get(w, ("", ""))
        if old[0] != text:
            _watch["seen"][w] = (text, old[1])
            note("Liste", text)


def filters(tree) -> str:
    """Haken, Auswahllisten und Suchfelder auf derselben Seite, auch die nicht gesetzten."""
    page = tree
    while page.master is not None and not isinstance(page, tk.Toplevel) and not isinstance(page.master, ttk.Notebook):
        page = page.master
    out, todo = [], list(page.winfo_children())
    while todo:
        w = todo.pop(0)
        if isinstance(w, (ttk.Notebook, tk.Toplevel)):
            continue
        todo[:0] = w.winfo_children()
        if isinstance(w, CHECKS) and w.winfo_viewable():
            out.append(f"{_text(w)}={_value(w)}")
        elif isinstance(w, (ttk.Combobox, ttk.Entry)) and w.winfo_viewable():
            out.append(f"{_name(w)}={_value(w)}")
    return ", ".join(out)[:400]
