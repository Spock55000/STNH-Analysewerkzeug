"""
Ergebnis auf einen Blick: Was ist es? Was ist die Lösung? Was machst du jetzt?

  build   Angaben aus Analyse, Urteil und Gegenprüfung, ohne KI. Auch für ältere Fälle
  Box     farbiger Kasten über der Analyse
  Dots    dieselben Farben in einer Spalte einer Tabelle

Vier Stufen: grün = gefunden und bestätigt, gelb = gefunden, etwas ist offen, orange = Belege fehlen, rot = widerlegt oder abgebrochen.
Neben der Farbe steht immer ein Zeichen und ein Wort. Der Kasten gehört zum Fall (Feld „glance“), in den Bugreport kommt er nicht.
"""
from __future__ import annotations

import re
import tkinter as tk
from tkinter import ttk

import bugsearch
import cases as cs
import stages
from lang import tr

GREEN, YELLOW, ORANGE, RED = LEVELS = ("grün", "gelb", "orange", "rot")
SIGN = {GREEN: "✓", YELLOW: "◐", ORANGE: "?", RED: "✗"}
WORD = {GREEN: "bestätigt", YELLOW: "Punkte offen", ORANGE: "Belege fehlen", RED: "widerlegt"}
STOPPED = "abgebrochen"
HEAD = {GREEN: "Ursache gefunden und bestätigt", YELLOW: "Ursache gefunden, einzelne Punkte sind offen", ORANGE: "Belege fehlen, noch keine Ursache", RED: "Widerlegt, so nicht melden"}
COLOURS = {GREEN: ("#1a7f37", "#3fb950"), YELLOW: ("#e0b000", "#f2cc3a"), ORANGE: ("#c2500a", "#f0883e"), RED: ("#b3202c", "#f85149")}      # helle, dunkle Designs
INK = {GREEN: ("#ffffff", "#000000"), YELLOW: ("#000000", "#000000"), ORANGE: ("#ffffff", "#000000"), RED: ("#ffffff", "#000000")}      # Schrift darauf
OPEN = 5                                         # höchstens so viele offene Punkte


# --------------------------------------------------------------------------
# Angaben
# --------------------------------------------------------------------------

def short(text: str, limit: int = 300) -> str:
    """Die ersten ein, zwei Sätze ohne Markdown und Codeblöcke."""
    text = re.sub(r"```.*?(?:```|\Z)", " ", text, flags=re.S)
    text = re.sub(r"\*\*|__|`|^#+\s*", "", text, flags=re.M)
    text = " ".join(re.sub(r"^\s*(?:[-*•]|\d+[.)])\s+", "", line) for line in text.splitlines() if line.strip())
    text = re.sub(r"^(?:\(?(?:gesichert|vermutung|proven|assumed)[^:.]{0,40}[:.)]+)\s*", "", " ".join(text.split()), flags=re.I)
    ends = [m.end() for m in re.finditer(r"(?<![0-9])(?<!z\. B)(?<!d\. h)[.!?](?=\s+[A-ZÄÖÜ„\"])", text)]
    cut = next((e for e in reversed(ends[:2]) if e <= limit), 0) or (len(text) if len(text) <= limit else 0)
    return text[:cut].strip() if cut else text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + " …"


def _review(ai: str) -> str:
    """Text der letzten Gegenprüfung aus dem Verlauf der KI."""
    parts = re.split(r"^═══ (.*?) ═══[ \t]*$", ai, flags=re.M)
    found = [body for head, body in zip(parts[1::2], parts[2::2]) if re.search(r"Gegenprüfung|Claude prüft|Claude sucht", head)]
    return re.split(r"^[#*\s]*KORRIGIERTE ANALYSE", found[-1], maxsplit=1, flags=re.M)[0] if found else ""


def open_points(ai: str) -> list[str]:
    """Was die letzte Gegenprüfung für unbelegt oder falsch hielt."""
    out, review = [], _review(ai)
    for line in review.splitlines():
        m = re.match(r"^\s*(?:[-*•]|\d+[.)])?\s*(.+?)\s*(?:→|->|–|—|:|\||\()\s*\**\s*(teilweise belegt|nicht belegt|unbelegt|falsch|unproven|unsupported|wrong|false)\b", line, re.I)
        if m and not line.lstrip(" *#").upper().startswith(("URTEIL", "PRÜFLISTE:  ")):
            text = short(re.sub(r"^PRÜFLISTE:\s*", "", m[1]), 180)
            out.append(text + (" (falsch)" if m[2].lower() in ("falsch", "wrong", "false") else ""))
    if not out and (m := re.search(r"^[*\s]*KORREKTUR:?[*\s]*(.+?)(?=^[*\s]*[A-ZÄÖÜ]{6,}:|\Z)", review, re.S | re.M)) and len(m[1].strip()) > 15:
        out = [short(m[1], 260)]
    return list(dict.fromkeys(out))


def level(d: dict) -> str:
    """Stufe eines gespeicherten Falls, leer = nie analysiert."""
    kept = d.get("glance")
    if isinstance(kept, dict) and kept.get("level") in LEVELS:
        return kept["level"]
    verdict, analysis = d.get("verdict", ""), str(d.get("analysis", "")).strip()
    if verdict == cs.NO_EVIDENCE:
        return ORANGE
    if not analysis:
        return ""
    unclear = any(s.get("state") == stages.UNCLEAR for s in _steps(d))
    return RED if verdict == "WIDERLEGT" else GREEN if verdict == "BESTÄTIGT" and not unclear else YELLOW


def word(d: dict) -> str:
    """Zeichen und Wort für die Übersicht."""
    at = level(d)
    return f"{SIGN[at]} {tr(STOPPED if (d.get('glance') or {}).get('stopped') else WORD[at])}" if at else ""


def _steps(d: dict) -> list[dict]:
    got = d.get("stages")
    return [s for s in got.get("steps", []) if isinstance(s, dict)] if isinstance(got, dict) and got.get("done") else []


def build(d: dict) -> dict:
    """d: Fall, wie er gespeichert wird. Leer, wenn es keine Analyse gibt."""
    at = level({k: v for k, v in d.items() if k != "glance"})
    if not at:
        return {}
    verdict, ai, part = d.get("verdict", ""), str(d.get("ai", "")), stages.sections(str(d.get("analysis", "")))
    points = [{"text": short(s.get("text", ""), 120), "level": ORANGE if s.get("state") == stages.UNCLEAR else RED if at == RED else GREEN if verdict == "BESTÄTIGT" else YELLOW} for s in _steps(d)]
    out = {"level": at, "what": short(part.get("Ursache") or str(d.get("analysis", ""))), "fix": short(part.get("Lösung", "")) or "In der Analyse steht keine.", "now": "", "open": [], "points": points}
    if at == ORANGE:
        gap = re.sub(r"^[#*\s]*Belege (?:fehlen|reichen nicht)\b[*:.\s]*", "", bugsearch.missing_evidence(ai.split("═══")[-1]) or bugsearch.missing_evidence(ai) or "")
        look = [short(x, 160) for x in re.findall(r"Als Nächstes prüfen:\s*(\S.*)", gap)]
        lacks = [short(x, 220) for x in re.findall(r"Es fehlt:\s*(\S.*)", gap)]
        out |= {"what": "Noch offen. " + (f"Es fehlt: {lacks[0]}" if lacks else "Die KI hat keinen Beleg für eine Ursache gefunden."), "fix": "Ohne Ursache gibt es noch keine.",
                "now": "Noch nicht melden. " + (f"Als Nächstes prüfen: {look[0]}" if look else "Beschreibung oder Schlüssel ergänzen und noch einmal analysieren, oder Claude fragen.")}
    elif at == RED:
        out |= {"now": "Nicht melden. Die Gegenprüfung hält die Ursache für falsch: Einwände unten ansehen und neu analysieren, am besten mit Claude.", "open": open_points(ai)[:OPEN]}
    elif at == YELLOW:
        found = [p["text"] + " (unklar geblieben)" for p in points if p["level"] == ORANGE] + open_points(ai) if verdict != "KORRIGIERT" else [p["text"] + " (unklar geblieben)" for p in points if p["level"] == ORANGE]
        out["open"] = list(dict.fromkeys([short(x, 180) for x in d.get("claims", []) if "gibt es" in x] + found))[:OPEN]
        out["now"] = ("Claudes Fassung hat niemand mehr geprüft: im Spiel testen, dann in den Bugreport übernehmen." if verdict == "KORRIGIERT" else
                      "Es gab keine Gegenprüfung: im Spiel testen oder noch einmal mit Prüfer analysieren, dann melden." if not verdict else
                      "Die offenen Punkte im Spiel oder in den Dateien prüfen. Was stimmt, kann in den Bugreport." if out["open"] else
                      "Die Gegenprüfung war nicht eindeutig: Einwände unten lesen und im Spiel testen, dann melden.")
    else:
        out["now"] = "Kurz im Spiel nachsehen, dann in den Bugreport übernehmen und melden."
    return out


def stopped(why: str = "") -> dict:
    return {"level": RED, "stopped": True, "what": f"Die Analyse ist fehlgeschlagen: {short(why, 200)}" if why else "Die Analyse wurde abgebrochen, es gibt kein Ergebnis.",
            "fix": "Noch keine.", "now": "Nicht melden, noch einmal analysieren.", "open": [], "points": []}


# --------------------------------------------------------------------------
# Anzeige
# --------------------------------------------------------------------------

class Box(tk.Frame):
    """Kasten über dem Text der Analyse. Ein Klick auf die farbige Zeile klappt die Angaben ein und aus."""

    def __init__(self, app, text: tk.Text):
        super().__init__(text.master, highlightthickness=2, bd=0)
        self.app, self.text, self.data, self.unfolded = app, text, {}, True
        self.head = tk.Label(self, anchor="w", font=("Segoe UI", 10, "bold"), padx=8, pady=3, cursor="hand2")
        self.head.pack(fill="x")
        self.head.bind("<Button-1>", lambda e: self.fold())
        self.body = tk.Frame(self, padx=8, pady=4)
        self.body.bind("<Configure>", lambda e: self._wrap(e.width))

    def fold(self):
        self.unfolded = not self.unfolded
        self.show(self.data)

    def show(self, data: dict):
        self.data = data if isinstance(data, dict) and data.get("level") in LEVELS else {}
        for w in self.body.winfo_children():
            w.destroy()
        if not self.data:
            self.pack_forget()
            return
        app, p, d, at, dark = self.app, self.app.pal, self.data, self.data["level"], int(self.app.dark)
        colour = COLOURS[at][dark]
        self.configure(highlightbackground=colour, highlightcolor=colour, bg=p["bg"])
        self.body.configure(bg=p["bg"])
        head = ("Abgebrochen" if d.get("stopped") else HEAD[at])
        self.head.configure(bg=colour, fg=INK[at][dark], text=f"{'▾' if self.unfolded else '▸'}  {SIGN[at]}  {tr(at.capitalize())}: {tr(head)}")
        rows = [("Was ist es?", d.get("what", "")), ("Was ist die Lösung?", d.get("fix", "")), ("Was machst du jetzt?", d.get("now", ""))]
        for label, value in rows:
            self._row(tr(label), tr(value) or "–")
        if d.get("open"):
            self._row(tr("Noch offen:"), "\n".join(f"• {tr(x)}" for x in d["open"][:OPEN]))
        for n, x in enumerate(d.get("points") or [], 1):
            self._row(tr(f"Punkt {n}:"), f"{SIGN[x['level']]} {tr(WORD[x['level']])} · {x['text']}", COLOURS[x["level"]][dark])
        if self.unfolded:
            self.body.pack(fill="x")
        else:
            self.body.pack_forget()
        self.pack(side="top", fill="x", pady=(0, 4), before=self.master.pack_slaves()[0] if self.master.pack_slaves()[0] is not self else self.text)
        self._wrap(self.body.winfo_width())

    def _row(self, label: str, value: str, mark: str = ""):
        p, n = self.app.pal, self.body.grid_size()[1]
        tk.Label(self.body, text=label, bg=p["bg"], fg=p["fg"], font=("Segoe UI", 9, "bold"), anchor="nw").grid(row=n, column=0, sticky="nw", padx=(0, 8), pady=1)
        w = tk.Label(self.body, text=value, bg=p["bg"], fg=p["fg"], font=("Segoe UI", 9), anchor="nw", justify="left")
        w.grid(row=n, column=2, sticky="nw", pady=1)
        if mark:
            tk.Frame(self.body, bg=mark, width=6).grid(row=n, column=1, sticky="ns", padx=(0, 6), pady=2)
        self.body.columnconfigure(2, weight=1)

    def _wrap(self, width: int):
        first = max([w.winfo_reqwidth() for w in self.body.grid_slaves(column=0)] or [0])
        for w in self.body.grid_slaves(column=2):
            w.configure(wraplength=max(200, width - first - 40))


class Dots:
    """Kleine farbige Marken links in einer Spalte. Eine Tabelle von Tk kann nur ganze Zeilen färben, darum liegen sie darüber."""

    def __init__(self, tree: ttk.Treeview, column: str, size: int, colour):
        """colour(Zeile) -> Farbe oder leer"""
        self.tree, self.column, self.size, self.colour, self._job = tree, column, size, colour, None
        self.marks: list[tk.Frame] = []
        for name in ("yscrollcommand", "xscrollcommand"):
            old = tree.cget(name)

            def moved(*a, old=old):
                if old:
                    tree.tk.call(*tree.tk.splitlist(old), *a)
                self.later()
            tree.configure(**{name: moved})
        tag = f"Dots{id(self)}"
        tree.bindtags((*tree.bindtags(), tag))
        for seq in ("<Configure>", "<ButtonRelease-1>", "<Map>"):
            tree.bind_class(tag, seq, lambda e: self.later())

    def later(self):
        if self._job is None:
            self._job = self.tree.after(30, self.place)

    def place(self):
        self._job = None
        tree, used = self.tree, 0
        try:
            top, bottom = tree.identify_row(tree.winfo_height() - 2), None
        except tk.TclError:                                  # Fenster ist schon zu
            return
        for row in tree.get_children():
            box = tree.bbox(row, self.column)
            if not box:
                if used and bottom:                          # hinter der letzten sichtbaren Zeile
                    break
                continue
            bottom = row
            if not (colour := self.colour(row)) or box[2] < self.size * 2:
                continue
            if used == len(self.marks):
                m = self.new_mark()
                self.marks.append(m)
            m = self.marks[used]
            m.row = row
            self.put(m, row, box, colour)
            used += 1
            if row == top:
                break
        for m in self.marks[used:]:
            m.place_forget()

    def new_mark(self) -> tk.Widget:
        m = tk.Frame(self.tree, width=self.size, height=self.size)
        m.bind("<Button-1>", lambda e: self._through(m))
        return m

    def put(self, m: tk.Widget, row: str, box: tuple, colour: str):
        m.configure(bg=colour)
        m.place(x=box[0] + 4, y=box[1] + (box[3] - self.size) // 2)

    def _through(self, m: tk.Widget):
        self.tree.selection_set(m.row)
        self.tree.focus(m.row)
