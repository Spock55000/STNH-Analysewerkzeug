"""
Sprache der Oberfläche.

Im Programm stehen überall die deutschen Texte. Dieses Modul übersetzt sie erst beim Anzeigen:
  sprachen.json         Englisch und Finnisch: {"deutscher Text": {"en": "…", "fi": "…"}}. Beide sind bei jedem neuen Text Pflicht (tests/test_lang.py)
  sprachen/<Kürzel>.json  jede weitere Sprache für sich: {"deutscher Text": "…"}. Sie wird erst gelesen, wenn jemand sie wählt, und darf Lücken haben
{} steht für eingesetzte Werte (Zahlen, Namen). Fehlt ein Text in einer Sprache, erscheint der englische.
Wer eine Übersetzung verbessern will, ändert nur diese Dateien, oder meldet sie im Werkzeug (wrongtext.py).

Neue Sprache: eine Zeile in LANGUAGES und die Datei. Ohne Datei steht sie nicht zur Wahl. Auswahl, Flagge und die Antwortsprache der KI ergeben sich daraus.
"""
from __future__ import annotations

import json
import re
import tkinter as tk
import weakref
from pathlib import Path
from tkinter import ttk

# Kürzel -> (Name in der eigenen Sprache, Anweisung an die KI, Seitenverhältnis der Flagge, Streifen von oben nach unten).
# Flaggen, die nicht nur aus Querstreifen bestehen, zeichnet _flag_colour (Streifen = None).
# Die Reihenfolge ist die der Auswahl.
LANGUAGES = {
    "en": ("English (UK)", "auf Englisch (britische Schreibweise)", 2.0, None),
    "de": ("Deutsch", "auf Deutsch", 5 / 3, ("#000000", "#dd0000", "#ffce00")),
    "fr": ("Français", "auf Französisch", 1.5, None),
    "fi": ("Suomi", "auf Finnisch", 18 / 11, None),
    "es": ("Español", "auf Spanisch", 1.5, ("#aa151b", "#f1bf00", "#f1bf00", "#aa151b")),
    "it": ("Italiano", "auf Italienisch", 1.5, None),
    "pt": ("Português (Brasil)", "auf Portugiesisch (Brasilien)", 10 / 7, None),
    "pl": ("Polski", "auf Polnisch", 1.6, ("#ffffff", "#dc143c")),
    "ru": ("Русский", "auf Russisch", 1.5, ("#ffffff", "#0039a6", "#d52b1e")),
    "cy": ("Cymraeg", "auf Walisisch", 5 / 3, None),
    "tlh": ("tlhIngan Hol", "auf Englisch (britische Schreibweise)", 1.5, None),
}
MUST = ("en", "fi")                              # müssen vollständig sein
EGG = "tlh"                                      # steht abgesetzt am Ende: nur Reiter und Knöpfe, alles Wichtige bleibt Englisch
POINT = ("en", "cy", "tlh")                      # Zahlen mit Punkt, sonst mit Komma
TABLE_FILE = Path(__file__).resolve().parent / "sprachen.json"
FOLDER = TABLE_FILE.with_name("sprachen")
LANGS = {code: entry[0] for code, entry in LANGUAGES.items() if code == "de" or code in MUST or (FOLDER / f"{code}.json").is_file()}
AI_MADE = "Mit KI übersetzt, nicht von Muttersprachlern geprüft."
current = "de"

_table: dict[str, dict[str, str]] = {}
_more: dict[str, dict[str, str]] = {}                    # weitere Sprachen, erst bei Bedarf gelesen
_templates: list[tuple[str, re.Pattern, str]] = []       # (fester Anfang, Muster, deutscher Schlüssel)
_cache: dict[tuple[str, str], str] = {}
_shown: "weakref.WeakKeyDictionary[tk.Misc, str]" = weakref.WeakKeyDictionary()     # Widget -> deutscher Text
_shadows: "weakref.WeakKeyDictionary[tk.Misc, tuple]" = weakref.WeakKeyDictionary()  # Label -> (Variable, Anzeige)
_tabs: list[tuple] = []          # (Notebook, Reiter, deutscher Text)
_heads: list[tuple] = []         # (Treeview, Spalte, deutscher Text)
_titles: "weakref.WeakKeyDictionary[tk.Misc, str]" = weakref.WeakKeyDictionary()


def system() -> str:
    """Sprache von Windows, wenn es sie hier gibt, sonst Englisch: Für den ersten Start, solange niemand gewählt hat."""
    import locale
    import sys
    try:
        if sys.platform == "win32":
            import ctypes
            name = locale.windows_locale.get(ctypes.WinDLL("kernel32").GetUserDefaultUILanguage(), "")
        else:
            name = locale.getlocale()[0] or ""
    except (OSError, ValueError, AttributeError):
        name = ""
    code = name.replace("-", "_").split("_")[0].lower()
    return code if code in LANGS and code != EGG else "en"


def load() -> None:
    global _table
    try:
        _table = json.loads(TABLE_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _table = {}
    _more.clear()
    _templates.clear()
    _cache.clear()
    for de in _table:
        if "{}" in de:
            rx = re.compile("(.*?)".join(re.escape(p) for p in de.split("{}")), re.S)
            _templates.append((de.split("{}")[0], rx, de))
    _templates.sort(key=lambda t: -len(t[2].replace("{}", "")))      # genauestes Muster zuerst


def more(code: str) -> dict[str, str]:
    """Texte einer weiteren Sprache."""
    if code not in _more:
        try:
            got = json.loads((FOLDER / f"{code}.json").read_text(encoding="utf-8"))
            _more[code] = {k: v for k, v in got.items() if isinstance(v, str)}
        except (OSError, ValueError, AttributeError):
            _more[code] = {}
    return _more[code]


def word(de: str) -> str | None:
    """Übersetzung genau dieses Textes, sonst die englische. None: Er steht gar nicht in der Tabelle."""
    both = _table.get(de, {})
    return both.get(current) or current not in MUST and more(current).get(de) or both.get("en")


def gaps(code: str) -> int:
    """So viele Texte erscheinen in dieser Sprache auf Englisch."""
    return 0 if code == "de" else sum(not t.get(code) for t in _table.values()) if code in MUST else len(_table.keys() - more(code).keys())


def outline(text: str, depth: int = 0) -> str:
    """Eine Meldung ohne das, was eingesetzt wurde: „Fall geladen: …“. Zahlen bleiben. Leer, wenn es dazu keine feste Vorlage gibt."""
    core = text.strip()
    if not core or core in _table or re.fullmatch(r"[\d.,:%/ +\-]{1,12}", core):
        return core
    if core[:-1] in _table and core.endswith(":"):
        return core
    if depth < 4:
        for start, rx, de in _templates:
            if core.startswith(start) and (m := rx.fullmatch(core)) and re.search(r"[^\W\d_]{3}", de.replace("{}", "")):
                values = iter([outline(g, depth + 1) or ("…" if g.strip() else "") for g in m.groups()])
                return re.sub(r"\{\}", lambda _: next(values), de)
        for sep in (" · ", " / ", "\n", ", "):
            if sep in core:
                parts = [outline(p, depth + 1) for p in core.split(sep)]
                if any(re.search(r"[^\W\d_]{3}", p) for p in parts):
                    return sep.join(p or "…" for p in parts)
    return ""


def note(code: str) -> str:
    """Hinweis zur gewählten Sprache. Welche Antworten die lokale KI gibt, ist nur in Deutsch, Englisch und Finnisch ausprobiert."""
    if code in ("de", "en"):
        return ""
    if code == EGG:
        return "Nur Reiter und wichtige Knöpfe, alles andere bleibt Englisch. Qapla'!"
    return AI_MADE if code in MUST else AI_MADE + " Wie gut die lokale KI in dieser Sprache antwortet, ist nicht gemessen."


def num(value: float, digits: int | None = 1) -> str:
    """Zahl zum Anzeigen: mit Komma, nur in den Sprachen aus POINT mit Punkt. digits=None: nur so viele Stellen wie nötig. Nicht für Dateien und nicht fürs Bug-Forum."""
    text = f"{value:g}" if digits is None else f"{value:.{digits}f}"
    return text if current in POINT else text.replace(".", ",")


def _fill(target: str, values: list[str]) -> str:
    """{} der Reihe nach, {0} {1} … für andere Reihenfolge."""
    it = iter(values)
    return re.sub(r"\{(\d?)\}", lambda m: values[int(m.group(1))] if m.group(1) else next(it, ""), target)


_swaps: dict[str, str] = {}                              # deutscher Text -> anderer deutscher Text, siehe outlets.py
_swap_rules: list[tuple[re.Pattern, str]] = []


def swap(words: dict[str, str]) -> None:
    """Diese Texte erscheinen ab jetzt anders, in jeder Sprache. {} steht für beliebigen Text. Alles Sichtbare wird neu beschriftet."""
    if words == _swaps:
        return
    _swaps.clear()
    _swaps.update(words)
    _swap_rules[:] = [(re.compile("(.*?)".join(re.escape(p) for p in de.split("{}")), re.S), new) for de, new in words.items() if "{}" in de]
    _cache.clear()
    if _shown:
        switch(current)


def _other(text: str) -> str:
    core = text.strip()
    if core in _swaps:
        return text.replace(core, _swaps[core], 1)
    for rx, new in _swap_rules:
        if m := rx.fullmatch(core):
            return text.replace(core, _fill(new, list(m.groups())), 1)
    for sep in ("\n", " · "):
        if sep in core and (parts := [_other(p) for p in core.split(sep)]) != core.split(sep):
            return text.replace(core, sep.join(parts), 1)
    return text


def tr(text, depth: int = 0) -> str:
    """Deutscher Text -> gewählte Sprache."""
    if _swaps and depth == 0 and isinstance(text, str) and len(text) <= 6000:
        text = _other(text)
    if current == "de" or not isinstance(text, str) or not re.search(r"[^\W\d_]{2}", text) or len(text) > 6000:
        return text
    key = (current, text)
    if key in _cache:
        return _cache[key]
    out = _translate(text, depth)
    if len(_cache) > 5000:
        _cache.clear()
    _cache[key] = out
    return out


def _translate(text: str, depth: int) -> str:
    core = text.strip()
    a = text.index(core)
    pre, post = text[:a], text[a + len(core):]
    hit = word(core)
    if hit:
        return pre + hit + post
    if core.endswith(":") and (hit := word(core[:-1])):
        return pre + hit + ":" + post
    m = re.fullmatch(r"(.+?)( \(\d+\))", core, re.S)               # Zähler, z. B. „DE fehlt (4487)“
    if m and (hit := word(m.group(1))):
        return pre + hit + m.group(2) + post
    if depth > 4:
        return text
    for start, rx, de in _templates:
        if core.startswith(start) and (m := rx.fullmatch(core)) and (hit := word(de)):
            return pre + _fill(hit, [tr(g, depth + 1) for g in m.groups()]) + post
    for sep in (" · ", "\n"):                                       # zusammengesetzte Meldungen
        if sep in core:
            return pre + sep.join(tr(p, depth + 1) for p in core.split(sep)) + post
    return text


# --------------------------------------------------------------------------
# Anbindung an Tk: jeder text= / title= / message= läuft durch tr()
# --------------------------------------------------------------------------

def install() -> None:
    """Einmal vor dem Aufbau der Oberfläche aufrufen."""
    if getattr(tk.Misc, "_stnh_lang", False):
        return
    tk.Misc._stnh_lang = True
    load()
    options, heading, add, wm_title, destroy = tk.Misc._options, ttk.Treeview.heading, ttk.Notebook.add, tk.Wm.wm_title, tk.Misc.destroy

    def new_options(self, cnf, kw=None):
        cnf = tk._cnfmerge((cnf, kw)) if kw else tk._cnfmerge(cnf)
        if isinstance(cnf, dict):
            cnf = dict(cnf)
            if isinstance(cnf.get("text"), str) and isinstance(self, (ttk.Widget, tk.Label, tk.Button)):
                _shown[self] = cnf["text"]
                cnf["text"] = tr(cnf["text"])
            for k in ("title", "message", "detail"):               # Meldungsfenster und Dateidialoge
                if isinstance(cnf.get(k), str):
                    cnf[k] = tr(cnf[k])
            if isinstance(self, ttk.Label) and isinstance(cnf.get("textvariable"), tk.StringVar):
                cnf["textvariable"] = _shadow(self, cnf["textvariable"])
        return options(self, cnf)

    def new_heading(self, column, option=None, **kw):
        if isinstance(kw.get("text"), str):
            _heads.append((self, column, kw["text"]))
            kw["text"] = tr(kw["text"])
        return heading(self, column, option, **kw)

    def new_add(self, child, **kw):
        if isinstance(kw.get("text"), str):
            _tabs.append((self, child, kw["text"]))
            kw["text"] = tr(kw["text"])
        return add(self, child, **kw)

    def new_title(self, string=None):
        if isinstance(string, str):
            _titles[self] = string
            string = tr(string)
        return wm_title(self, string)

    def new_destroy(self):                                          # Tk ruft das für jedes Element eines Fensters, das zugeht
        destroy(self)
        _forget(self)
        for var, mode, name in self.__dict__.pop("_traces", ()):
            var.trace_remove(mode, name)

    def new_var(self, master=None, *a, **kw):
        new(self, master, *a, **kw)
        self._home = None if master is None or master is self._root else master

    def new_trace(self, mode, callback):
        """Beobachter hält Tk fest und mit ihnen das Fenster, in dem sie entstanden. Darum gehen sie mit dem Element, dem die Variable gehört."""
        name = trace(self, mode, callback)
        if (home := getattr(self, "_home", None)) is not None:
            home.__dict__.setdefault("_traces", []).append((self, mode, name))
        return name

    new, trace = tk.Variable.__init__, tk.Variable.trace_add
    tk.Variable.__init__, tk.Variable.trace_add = new_var, new_trace
    tk.Misc._options = new_options
    tk.Misc.destroy = new_destroy
    ttk.Treeview.heading = new_heading
    ttk.Notebook.add = new_add
    tk.Wm.wm_title = tk.Wm.title = new_title


def _forget(w) -> None:
    """Geschlossen: nicht mehr merken. Sonst blieben das Fenster und alles, was daran hängt, bis zum Beenden im Speicher."""
    for d in (_shown, _shadows, _titles):
        d.pop(w, None)
    if isinstance(w, ttk.Treeview):
        _heads[:] = [x for x in _heads if x[0] is not w]
    elif isinstance(w, ttk.Notebook):
        _tabs[:] = [x for x in _tabs if x[0] is not w]


def _shadow(widget, var: tk.StringVar) -> tk.StringVar:
    """Label zeigt eine übersetzte Kopie; die eigentliche Variable bleibt deutsch (Protokoll, Programmlogik)."""
    view = tk.StringVar(widget, value=tr(var.get()))
    var.trace_add("write", lambda *_: view.set(tr(var.get())))
    _shadows[widget] = (var, view)
    return view


def switch(code: str) -> None:
    """Sprache wechseln und alles Sichtbare neu beschriften."""
    global current
    current = code if code in LANGS else "de"
    for w, de in list(_shown.items()):
        try:
            w.tk.call(w._w, "configure", "-text", tr(de))
        except tk.TclError:
            pass
    for var, view in list(_shadows.values()):
        try:
            view.set(tr(var.get()))
        except tk.TclError:
            pass
    for tree, col, de in list(_heads):
        try:
            tree.tk.call(tree._w, "heading", col, "-text", tr(de))
        except tk.TclError:
            pass
    for nb, child, de in list(_tabs):
        try:
            nb.tk.call(nb._w, "tab", child._w, "-text", tr(de))
        except tk.TclError:
            pass
    for w, de in list(_titles.items()):
        try:
            w.tk.call("wm", "title", w._w, tr(de))
        except tk.TclError:
            pass


# --------------------------------------------------------------------------
# Antwortsprache der KI
# --------------------------------------------------------------------------

ANSWER_IN = {code: entry[1] for code, entry in LANGUAGES.items()}


def answer_note() -> str:
    """Zusatz für KI-Aufträge. Überschriften bleiben deutsch, weil das Werkzeug daran die Abschnitte erkennt."""
    if current == "de":
        return ""
    return (f"\n\nSPRACHE: Schreibe alle Erklärungen {ANSWER_IN[current]}. Unverändert deutsch bleiben nur die "
            "vorgegebenen Überschriften und Kennwörter (### Belege fehlen, ### Ursache, ### Lösung, ### Textänderungen, ### Dateien, "
            "PRÜFLISTE:, URTEIL: BESTÄTIGT/TEILWEISE/WIDERLEGT, BEGRÜNDUNG:, KORREKTUR:, KORRIGIERTE ANALYSE, DATEI:). "
            "Die Abschnitte ### Kurzfassung (English) und ### Discord (English) bleiben Englisch.")


# --------------------------------------------------------------------------
# Flaggen (gezeichnet – Windows zeigt Flaggen-Emojis nur als Buchstaben)
# --------------------------------------------------------------------------

DRAGON = ("                         ",         # der rote Drache von Wales, so grob, wie eine kleine Flagge es zeigt
          "      ##       ###       ",
          "    ####     #####    #  ",
          "   ## ##   #######   ### ",
          "      ### ########    #  ",
          "   #   #############  #  ",
          "    ################ ##  ",
          "       ###########  ##   ",
          "   ##  ####   #######    ",
          "    ####  ##   ### ##    ",
          "     #    ###  ##   ##   ",
          "         ## # ###  ###   ",
          "                         ")


def _flag_colour(code: str, x: float, y: float) -> tuple[int, int, int]:
    """Farbe an der Stelle x, y (0…1)."""
    stripes = LANGUAGES[code][3]
    if stripes:
        c = stripes[min(int(y * len(stripes)), len(stripes) - 1)]
        return int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    if code == "fi":                                                 # 18 : 11, Kreuz 5-3-10 / 4-3-4
        return (0, 47, 108) if 5 / 18 <= x < 8 / 18 or 4 / 11 <= y < 7 / 11 else (255, 255, 255)
    if code in ("fr", "it"):                                         # drei Streifen nebeneinander
        return (((0, 38, 84), (255, 255, 255), (206, 17, 38)) if code == "fr" else ((0, 146, 70), (255, 255, 255), (206, 43, 55)))[min(int(x * 3), 2)]
    if code == "pt":                                                 # Brasilien: Raute und Kreis im Raster 30 x 20
        u, v = x * 30 - 15, y * 20 - 10
        if u * u + v * v < 4.7 ** 2:
            return (255, 255, 255) if abs(v + .4 - u * .12) < .5 else (1, 33, 105)
        return (254, 221, 0) if abs(u) / 12.4 + abs(v) / 7.6 < 1 else (0, 151, 57)
    if code == "cy":
        if DRAGON[min(int(y * len(DRAGON)), len(DRAGON) - 1)][min(int(x * len(DRAGON[0])), len(DRAGON[0]) - 1)] == "#":
            return 210, 16, 52
        return (255, 255, 255) if y < .5 else (0, 171, 57)
    if code == "tlh":
        u, v = x * 3, y * 2
        if .55 < u < 2.45 and .55 + 1.1 * (1 - ((u - 1.5) / .95) ** 2) * .5 < v < .55 + 1.1 * (1 - ((u - 1.5) / .95) ** 2):
            return 232, 179, 58
        return (17, 17, 17) if u < 1.1 + v / 2 else (139, 15, 20)
    blue, white, red = (1, 33, 105), (255, 255, 255), (200, 16, 46)
    u, v = x * 60 - 30, y * 30 - 15                                  # Union Jack im Raster 60 x 30
    if abs(u) < 3 or abs(v) < 3:
        return red
    if abs(u) < 5 or abs(v) < 5:
        return white
    d1, d2 = (u - 2 * v) / 5 ** 0.5, (u + 2 * v) / 5 ** 0.5          # Abstand zu den Diagonalen
    # Rote Diagonalen sind windmühlenartig versetzt
    if (u < 0 and 0 < -d1 * 1 < 2 or u > 0 and 0 < d1 < 2) and u * v > 0:
        return red
    if (u < 0 and 0 < d2 < 2 or u > 0 and 0 < -d2 < 2) and u * v < 0:
        return red
    return white if min(abs(d1), abs(d2)) < 3 else blue


def flag(master, code: str, height: int) -> tk.PhotoImage:
    ratio = LANGUAGES[code][2]
    w, h, n = round(height * ratio), height, 4
    img = tk.PhotoImage(master=master, width=w, height=h)
    rows = []
    for j in range(h):
        row = []
        for i in range(w):
            if i in (0, w - 1) or j in (0, h - 1):
                row.append("#8a8a8a")
                continue
            px = [_flag_colour(code, (i + (a + .5) / n) / w, (j + (b + .5) / n) / h) for a in range(n) for b in range(n)]
            row.append("#%02x%02x%02x" % tuple(sum(p[k] for p in px) // len(px) for k in range(3)))
        rows.append("{" + " ".join(row) + "}")
    img.put(" ".join(rows))
    return img


class Picker(ttk.Menubutton):
    """Aufklappbare Sprachauswahl mit Flaggen."""

    def __init__(self, parent, flags: dict[str, tk.PhotoImage], choose, colours):
        """flags: Kürzel -> Bild; choose(Kürzel) wechselt die Sprache; colours() liefert die Farben des Themas."""
        super().__init__(parent, compound="left", width=max(map(len, LANGS.values())))
        self._flags, self._colours = flags, colours
        self.menu = tk.Menu(self, tearoff=False, postcommand=self._paint)
        for code, name in LANGS.items():
            if code == EGG:
                self.menu.add_separator()
            self.menu.add_command(label="  " + name, image=flags[code], compound="left", command=lambda c=code: choose(c))
        self.configure(menu=self.menu)
        self.show()

    def _paint(self):
        p = self._colours()
        self.menu.configure(bg=p["field"], fg=p["fg"], activebackground=p["sel"], activeforeground=p["selfg"], borderwidth=1)

    def show(self):
        """Aktuelle Sprache auf dem Knopf."""
        self.configure(text="  " + LANGS[current], image=self._flags[current])
