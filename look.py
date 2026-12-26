"""
Aussehen des Werkzeugs an einer Stelle: Farben, Formen, Schilder und Kopfzeile. Neue Fenster übernehmen alles von selbst.

  THEMES, FORMS   Farbe und Form, frei zu kombinieren. „Klassisch“ sieht aus wie bis 1.99
  Look            stellt die Stile von ttk ein. Runde Ecken sind kleine Bilder, die das Werkzeug selbst malt: Tk dehnt die Mitte und lässt die Ecken stehen.
                  „Eckig“ sind dieselben Bilder mit Radius 0. Beim Umschalten bekommen sie einen neuen Inhalt, es entstehen keine weiteren
  Pills           der Status als farbiges Schild mit Wort in einer Tabelle
  Header          Kopfzeile in Nachtblau mit Sternen

Zum Ändern: RADIUS, PAD, CALL und die Farben in THEMES und PILLS.
"""
from __future__ import annotations

import base64
import struct
import tkinter as tk
import weakref
import zlib
from tkinter import font as tkfont
from tkinter import ttk

import touch
from glance import Dots

# --------------------------------------------------------------------------
# Farben und Formen
# --------------------------------------------------------------------------

# „Schwarz“ ist das frühere Dunkel. DARK: Titelleiste und Zeilenfarben in der dunklen Fassung. Die Sternen-Designs haben die Farben des Berichte-Repos
THEME_NAMES = {"light": "Hell", "lightgray": "Hellgrau", "gray": "Grau", "black": "Schwarz", "blue": "Dunkelblau", "starday": "Sternentag", "starnight": "Sternennacht"}
DARK = ("gray", "black", "blue", "starnight")
THEMES = {
    "light": dict(bg="#f3f3f3", fg="#1b1b1b", field="#ffffff", border="#c8c8c8", sel="#cce4ff",
                  selfg="#000000", head="#e6e6e6", muted="#555555", accent="#1f4e79", hit="#ffe08a",
                  ok="#1e7e34", bad="#a71d2a", warn="#b35900", button="#e4e4e4", active="#d6d6d6"),
    "lightgray": dict(bg="#d2d5d8", fg="#141414", field="#e3e5e8", border="#a5aab0", sel="#a6caf0",
                      selfg="#000000", head="#c4c8cc", muted="#41454a", accent="#123f66", hit="#ffd766",
                      ok="#125220", bad="#8a1220", warn="#713700", button="#c2c6ca", active="#b1b6bb"),
    "gray": dict(bg="#3a3c40", fg="#f1f1f1", field="#46494e", border="#5f636a", sel="#4a6d99",
                 selfg="#ffffff", head="#4c4f55", muted="#c3c6cb", accent="#a3cfff", hit="#776400",
                 ok="#7ee08d", bad="#ffaba6", warn="#f4c377", button="#50545a", active="#5f646c"),
    "black": dict(bg="#1e1f22", fg="#e3e3e3", field="#2b2d31", border="#3b3d44", sel="#3d5a80",
                  selfg="#ffffff", head="#2f3136", muted="#a0a0a0", accent="#79b8ff", hit="#6b5a00",
                  ok="#3fb950", bad="#f85149", warn="#e3a33a", button="#33353b", active="#40434a"),
    "blue": dict(bg="#0b1424", fg="#dfe7f3", field="#121e33", border="#26385a", sel="#27528a",
                 selfg="#ffffff", head="#172642", muted="#93a4bf", accent="#7db7ff", hit="#5c5200",
                 ok="#45c463", bad="#ff7b74", warn="#e8ad4c", button="#1a2b4a", active="#25395f"),
    "starday": dict(bg="#eef1f6", fg="#1a1f29", field="#ffffff", border="#cdd5e1", sel="#cfe2ff",
                    selfg="#000000", head="#dfe5ee", muted="#4f5a6a", accent="#0b4f96", hit="#ffe08a",
                    ok="#176f30", bad="#a71d2a", warn="#8a4300", button="#ffffff", active="#e2e8f2"),
    "starnight": dict(bg="#0b0f18", fg="#e6eaf2", field="#141a26", border="#2c3750", sel="#1f3f75",
                      selfg="#ffffff", head="#1b2333", muted="#9ba7b8", accent="#86bdff", hit="#5c5200",
                      ok="#45c463", bad="#ff7b74", warn="#f0b45a", button="#1b2333", active="#2a3650"),
}
CLASSIC, SQUARE, ROUND = "classic", "square", "round"
FORMS = {CLASSIC: "Klassisch", SQUARE: "Eckig", ROUND: "Rund"}
RADIUS = {SQUARE: 0, ROUND: 8}                   # bei Vergrößerung 1, alles hier wird mit app.scale malgenommen
PAD = 4                                          # Abstand zwischen Rahmen und Inhalt bei Textfeldern und Tabellen
CALL, CALL_LIT, CALL_INK = "#ffb24a", "#ffc879", "#1b1f24"      # Orange für den wichtigsten Knopf je Seite und den nächsten Schritt

NEW, SEEN, BUSY, DONE, NO, DRAFT = ("#b34700", "#ffffff"), ("#f2c200", "#1b1f24"), ("#7cc8f5", "#1b1f24"), ("#1a7f37", "#ffffff"), ("#8c1c3a", "#ffffff"), ("#5d6675", "#ffffff")
PILLS = {"Entwurf": DRAFT, "bereit": BUSY, "gemeldet": NEW, "bestätigt": SEEN, "angenommen": BUSY, "in Entwicklung behoben": BUSY, "bitte nachtesten": BUSY,
         "so gewollt": NO, "Bedienfehler": NO, "abgelehnt": NO, "behoben": DONE}
SKY = ("#0a1030", "#24407f")                     # Verlauf der Kopfzeile, in allen Farben gleich


# --------------------------------------------------------------------------
# Malen
# --------------------------------------------------------------------------

def rgb(colour: str) -> tuple[int, int, int]:
    return int(colour[1:3], 16), int(colour[3:5], 16), int(colour[5:7], 16)


def mix(a: tuple, b: tuple, part: float) -> tuple[int, int, int]:
    """part = 0: a, 1: b"""
    return tuple(round(x + (y - x) * part) for x, y in zip(a, b))


def png(rows: list[bytes], width: int, alpha: bool = False) -> bytes:
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, len(rows), 8, 6 if alpha else 2, 0, 0, 0)) + \
        chunk(b"IDAT", zlib.compress(b"".join(b"\0" + r for r in rows), 1)) + chunk(b"IEND", b"")


def box(width: int, height: int, radius: int, line: int, fill: str, edge: str, around: str = "") -> bytes:
    """Rechteck mit runden Ecken als PNG. Nur die Ecke wird je Bildpunkt gerechnet. around: Farbe dahinter, leer = durchsichtig."""
    inner, border, outer = rgb(fill), rgb(edge), rgb(around) if around else None
    r = min(radius, width // 2, height // 2)
    put = (lambda c, a=1.0: bytes((*c, round(a * 255)))) if outer is None else (lambda c, a=1.0: bytes(mix(outer, c, a)))
    solid = lambda c: bytes((*c, 255)) if outer is None else bytes(c)
    rows = []
    for y in range((height + 1) // 2):
        left = b""
        for x in range(r):
            if y >= r:
                left += solid(border if x < line else inner)
                continue
            far = ((r - x - .5) ** 2 + (r - y - .5) ** 2) ** .5
            shown, deep = min(1, max(0, r - far + .5)), min(1, max(0, r - line - far + .5))
            left += put(mix(border, inner, deep), shown)
        n = 4 if outer is None else 3
        right = b"".join(left[i:i + n] for i in range(len(left) - n, -1, -n))
        room = width - 2 * r
        if y < line:
            mid = solid(border) * room
        elif r >= line:
            mid = solid(inner) * room
        else:
            mid = solid(border) * line + solid(inner) * (room - 2 * line) + solid(border) * line
        rows.append(left + mid + right)
    return png(rows + rows[:height // 2][::-1], width, outer is None)


# --------------------------------------------------------------------------
# Stile
# --------------------------------------------------------------------------

class Look:
    MIDDLE = 48                                  # so breit ist die gedehnte Mitte: je größer, desto weniger Kacheln muss Tk malen
    THEME = "stnh"                               # eigenes Thema von ttk neben „clam“: So bleibt „Klassisch“ unberührt
    COPIED = (".", "TButton", "TMenubutton", "TCheckbutton", "TRadiobutton", "TEntry", "TCombobox", "TSpinbox", "TNotebook", "TNotebook.Tab", "TLabelframe", "TProgressbar", "TPanedwindow", "Sash", "TScrollbar",
              "Treeview", "Treeview.Heading", "Heading")

    def __init__(self, app):
        self.app, self.style = app, app.style
        self.boxes: "weakref.WeakSet[ttk.Frame]" = weakref.WeakSet()      # Rahmen um Textfelder und Tabellen
        self.images: dict[str, tk.PhotoImage] = {}
        self.pills: dict[tuple, tk.PhotoImage] = {}

    @property
    def form(self) -> str:
        return self.app.cfg["form"]

    @property
    def modern(self) -> bool:
        return self.form != CLASSIC

    @property
    def radius(self) -> int:
        return round(RADIUS.get(self.form, 0) * self.app.scale)

    def frame(self, parent) -> ttk.Frame:
        """Rahmen um ein Textfeld oder eine Tabelle: Beide können selbst nicht rund sein."""
        f = ttk.Frame(parent, style="Box.TFrame", padding=self._inside())
        self.boxes.add(f)
        return f

    def _inside(self) -> int:
        return max(2, round(PAD * self.app.scale)) if self.modern else 0

    # ---------- Bilder ----------
    def _paint(self):
        """Dieselben Bilder mit den Farben und dem Radius von jetzt."""
        p, s = self.app.pal, self.app.scale
        line, border = max(1, round(s)), max(2, round(max(RADIUS.values()) * s))
        soft = "#%02x%02x%02x" % mix(rgb(p["field"]), rgb(p["bg"]), .5)
        looks = {"button": (p["button"], p["border"]), "button_lit": (p["active"], p["border"]), "button_off": (p["bg"], p["border"]), "button_focus": (p["button"], p["accent"]),
                 "call": (CALL, CALL), "call_lit": (CALL_LIT, CALL_LIT), "call_focus": (CALL, p["fg"]), "on": (p["sel"], p["accent"]), "field": (p["field"], p["border"]), "field_focus": (p["field"], p["accent"]),
                 "field_off": (soft, p["border"]), "tab": (p["bg"], p["bg"]), "tab_lit": (p["head"], p["head"]), "tab_on": (p["sel"], p["sel"])}
        wide = 2 * border + self.MIDDLE
        for name, (fill, edge) in looks.items():
            data = base64.b64encode(box(wide, wide, self.radius, line, fill, edge, p["bg"]))
            if name in self.images:
                self.images[name].configure(data=data)
            else:
                self.images[name] = tk.PhotoImage(master=self.app, data=data)

    def _create(self):
        """Eigenes Thema: Grundwerte von „clam“, andere Bilder und Aufbauten."""
        st = self.style
        base = {n: (st.configure(n) or {}, st.map(n) or {}) for n in self.COPIED}
        st.theme_create(self.THEME, parent="clam")
        st.theme_use(self.THEME)
        for name, (options, states) in base.items():
            st.configure(name, **options)
            st.map(name, **states)
        self._paint()
        i, border, line = self.images, max(2, round(max(RADIUS.values()) * self.app.scale)), max(1, round(self.app.scale))
        opts = {"border": border, "padding": line, "sticky": "nswe", "width": 2 * border, "height": 2 * border}      # sonst wäre alles mindestens so groß wie das Bild
        inner = opts | {"padding": (line, 2 * line, max(line, border // 2), 2 * line)}                               # der Pfeil der Auswahlliste bleibt innerhalb der Rundung
        st.element_create("Look.button", "image", i["button"], ("disabled", i["button_off"]), ("active", i["button_lit"]), ("focus", i["button_focus"]), **opts)
        st.element_create("Look.call", "image", i["call"], ("disabled", i["button_off"]), ("active", i["call_lit"]), ("focus", i["call_focus"]), **opts)
        st.element_create("Look.on", "image", i["on"], **opts)
        st.element_create("Look.field", "image", i["field"], ("disabled", i["field_off"]), ("focus", i["field_focus"]), **inner)
        st.element_create("Look.box", "image", i["field"], **opts)
        st.element_create("Look.tab", "image", i["tab"], ("selected", i["tab_on"]), ("active", i["tab_lit"]), **opts)
        self._layouts()

    def _layouts(self):
        st = self.style
        inside = lambda element, pad, child: [(element, {"sticky": "nswe", "children": [(pad, {"sticky": "nswe", "children": [(child, {"sticky": "nswe"})]})]})]
        st.layout("TButton", inside("Look.button", "Button.padding", "Button.label"))
        st.layout("Accent.TButton", inside("Look.call", "Button.padding", "Button.label"))
        st.layout("TouchOn.TButton", inside("Look.on", "Button.padding", "Button.label"))
        st.layout("TMenubutton", [("Look.button", {"sticky": "nswe", "children": [("Menubutton.indicator", {"side": "right", "sticky": ""}),
                                                                                  ("Menubutton.padding", {"sticky": "we", "children": [("Menubutton.label", {"side": "left", "sticky": ""})]})]})])
        st.layout("TEntry", inside("Look.field", "Entry.padding", "Entry.textarea"))
        st.layout("TCombobox", [("Look.field", {"sticky": "nswe", "children": [("Combobox.downarrow", {"side": "right", "sticky": "ns"}),
                                                                               ("Combobox.padding", {"sticky": "nswe", "children": [("Combobox.textarea", {"sticky": "nswe"})]})]})])
        st.layout("TNotebook.Tab", inside("Look.tab", "Notebook.padding", "Notebook.label"))
        st.layout("Box.TFrame", [("Look.box", {"sticky": "nswe"})])

    # ---------- Einstellen ----------
    def apply(self):
        """Nach jedem Wechsel von Farbe oder Form."""
        want = self.THEME if self.modern else "clam"
        if self.modern and self.THEME not in self.style.theme_names():
            self._create()
        elif self.modern:
            self._paint()
        if self.style.theme_use() != want:
            self.style.theme_use(want)
        self._common()
        if self.modern:
            self._modern()
        for f in list(self.boxes):
            try:
                f.configure(padding=self._inside())
            except tk.TclError:                              # Fenster ist schon zu
                self.boxes.discard(f)
        self.pills.clear()

    def _common(self):
        app = self.app
        p, s = app.pal, self.style
        f_ui, f_bold = ("Segoe UI", 10), ("Segoe UI", 10, "bold")
        app.configure(bg=p["bg"])
        s.configure(".", background=p["bg"], foreground=p["fg"], fieldbackground=p["field"], font=f_ui,
                    bordercolor=p["border"], lightcolor=p["bg"], darkcolor=p["bg"], troughcolor=p["field"],
                    selectbackground=p["sel"], selectforeground=p["selfg"], insertcolor=p["fg"])
        s.configure("TFrame", background=p["bg"])
        s.configure("TLabel", background=p["bg"], foreground=p["fg"])
        s.configure("Muted.TLabel", foreground=p["muted"])
        s.configure("Hint.TLabel", foreground=p["muted"], background=p["field"])   # Platzhalter in Eingabefeldern
        s.configure("Head.TLabel", font=f_bold, foreground=p["accent"])
        s.configure("Step.TLabel", font=f_bold, foreground=p["accent"], padding=(0, 1))
        s.configure("NextStep.TLabel", font=f_bold, foreground=p["bg"], background=p["accent"], padding=(6, 1))
        s.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
        s.configure("Badge.TLabel", font=f_bold, padding=(8, 2))
        s.configure("TButton", background=p["button"], foreground=p["fg"], bordercolor=p["border"],
                    lightcolor=p["button"], darkcolor=p["button"], padding=(10, 4), focuscolor=p["button"])
        s.map("TButton", background=[("disabled", p["bg"]), ("active", p["active"])],
              foreground=[("disabled", p["muted"])])
        s.configure("Small.TButton", font=("Segoe UI", 8), padding=(int(8 * app.scale), int(1 * app.scale)))
        s.configure("SmallBad.TButton", font=("Segoe UI", 8, "bold"), padding=(int(8 * app.scale), int(1 * app.scale)), foreground=p["bad"])
        s.configure("Accent.TButton", font=f_bold)
        s.configure("Touch.TButton", font=("Segoe UI", 13, "bold"), padding=(int(12 * app.scale), int(16 * app.scale)))      # auch mit dem Finger zu treffen
        s.configure("TouchOn.TButton", font=("Segoe UI", 13, "bold"), padding=(int(12 * app.scale), int(16 * app.scale)), background=p["sel"], foreground=p["selfg"])
        s.map("TouchOn.TButton", background=[("active", p["sel"])])
        s.configure(touch.BAR, arrowsize=int(30 * app.scale))
        s.configure("Touch.Treeview", rowheight=int(36 * app.scale), font=("Segoe UI", 11))
        s.configure("TMenubutton", background=p["button"], foreground=p["fg"], bordercolor=p["border"], arrowcolor=p["fg"],
                    lightcolor=p["button"], darkcolor=p["button"], padding=(10, 4))
        s.map("TMenubutton", background=[("active", p["active"])])
        s.configure("TCheckbutton", background=p["bg"], foreground=p["fg"], indicatorbackground=p["field"],
                    indicatorforeground=p["fg"], indicatorsize=int(13 * app.scale))
        s.map("TCheckbutton", background=[("active", p["bg"])],
              indicatorbackground=[("selected", p["sel"]), ("active", p["active"])])
        s.configure("TEntry", fieldbackground=p["field"], foreground=p["fg"], insertcolor=p["fg"])
        s.configure("TCombobox", fieldbackground=p["field"], foreground=p["fg"], background=p["button"],
                    arrowcolor=p["fg"])
        s.map("TCombobox", fieldbackground=[("readonly", p["field"])], foreground=[("readonly", p["fg"])])
        app.option_add("*TCombobox*Listbox.background", p["field"])
        app.option_add("*TCombobox*Listbox.foreground", p["fg"])
        app.option_add("*TCombobox*Listbox.selectBackground", p["sel"])
        s.configure("Treeview", background=p["field"], fieldbackground=p["field"], foreground=p["fg"],
                    rowheight=int(24 * app.scale), bordercolor=p["border"])
        s.map("Treeview", background=[("selected", p["sel"])], foreground=[("selected", p["selfg"])])
        s.configure("Treeview.Heading", background=p["head"], foreground=p["fg"], font=f_bold,
                    bordercolor=p["border"], lightcolor=p["head"], darkcolor=p["head"])
        s.map("Treeview.Heading", background=[("active", p["active"])])
        s.configure("TNotebook", background=p["bg"], bordercolor=p["border"], tabmargins=(2, 4, 2, 0))
        s.configure("TNotebook.Tab", background=p["head"], foreground=p["muted"], padding=(14, 5),
                    bordercolor=p["border"], lightcolor=p["head"])
        s.map("TNotebook.Tab", background=[("selected", p["field"])], foreground=[("selected", p["fg"])])
        s.configure("Big.TNotebook.Tab", font=f_bold, padding=(18, 7))
        s.configure("TPanedwindow", background=p["bg"])
        s.configure("Grip.TFrame", background=p["border"])
        app.column.canvas.configure(bg=p["bg"])
        s.configure("Sash", sashthickness=int(6 * app.scale), gripcount=0, background=p["border"])
        for orient in ("Vertical", "Horizontal"):
            s.configure(f"{orient}.TScrollbar", background=p["button"], troughcolor=p["bg"],
                        bordercolor=p["bg"], arrowcolor=p["fg"], lightcolor=p["button"], darkcolor=p["button"])
            s.map(f"{orient}.TScrollbar", background=[("disabled", p["bg"]), ("active", p["active"])],
                  arrowcolor=[("disabled", p["border"])])
        s.configure("TProgressbar", background=p["accent"], troughcolor=p["field"])

    def _modern(self):
        """Was bei „Eckig“ und „Rund“ anders ist als bei „Klassisch“."""
        p, s, k = self.app.pal, self.style, self.app.scale
        px = lambda *v: tuple(round(x * min(k, 1.5)) for x in v)      # bei starker Vergrößerung nicht ganz mit, sonst passen die Reihen nicht mehr ins Fenster
        s.configure("NextStep.TLabel", foreground=CALL_INK, background=CALL)
        s.map("TButton", background=[], foreground=[("disabled", p["muted"])])
        s.configure("TButton", padding=px(8, 3), background=p["bg"])
        s.configure("Small.TButton", padding=px(7, 1))
        s.configure("SmallBad.TButton", padding=px(7, 1))
        s.configure("Accent.TButton", foreground=CALL_INK)
        s.map("Accent.TButton", foreground=[("disabled", p["muted"])])
        s.map("TouchOn.TButton", background=[])
        s.configure("TMenubutton", padding=px(8, 3), background=p["bg"])
        s.map("TMenubutton", background=[])
        s.configure("TEntry", padding=px(4, 2), background=p["bg"])
        flat = {"bordercolor": p["field"], "lightcolor": p["field"], "darkcolor": p["field"]}
        s.configure("TCombobox", padding=px(4, 2), background=p["field"], arrowcolor=p["fg"], **flat)
        s.map("TCombobox", background=[], fieldbackground=[], bordercolor=[], lightcolor=[], darkcolor=[], foreground=[("disabled", p["muted"]), ("readonly", p["fg"])], arrowcolor=[("disabled", p["muted"])])
        s.configure("Treeview", **flat)
        s.map("Treeview", bordercolor=[], lightcolor=[], background=[("selected", p["sel"])], foreground=[("selected", p["selfg"])])
        s.configure("Treeview.Heading", bordercolor=p["head"], relief="flat")
        s.configure("TNotebook", bordercolor=p["bg"], lightcolor=p["bg"], darkcolor=p["bg"], tabmargins=(0, 0, 0, round(4 * k)))
        s.configure("TNotebook.Tab", padding=px(8, 3), background=p["bg"])
        s.map("TNotebook.Tab", background=[], foreground=[("selected", p["selfg"])], expand=[], padding=[], lightcolor=[])
        s.configure("Big.TNotebook.Tab", padding=px(11, 5))

    # ---------- Schilder ----------
    def pill(self, colour: str, width: int, height: int) -> tk.PhotoImage:
        key = (colour, width, height)
        if key not in self.pills:
            self.pills[key] = tk.PhotoImage(master=self.app, data=base64.b64encode(box(width, height, height // 2 if self.form == ROUND else 0, 0, colour, colour)))
        return self.pills[key]


class Pills(Dots):
    """Der Status als farbiges Schild mit Wort, bei „Klassisch“ nichts. Liegt wie die Marken der Ampel über der Tabelle und läuft mit."""

    def __init__(self, app, tree: ttk.Treeview, column: str, status):
        """status(Zeile) -> (Kennwort aus PILLS, Text, wie er in der Tabelle steht)"""
        self.app, self.status = app, status
        super().__init__(tree, column, 1, lambda row: PILLS.get(status(row)[0], ("",))[0] if app.look.modern else "")
        tree.bind("<<TreeviewSelect>>", lambda e: self.later(), add="+")

    def new_mark(self) -> tk.Label:
        m = tk.Label(self.tree, bd=0, padx=0, pady=0, compound="center", highlightthickness=0)
        for seq in ("<ButtonPress-1>", "<B1-Motion>", "<ButtonRelease-1>", "<ButtonPress-3>", "<Motion>", "<MouseWheel>"):
            m.bind(seq, lambda e, seq=seq: self._pass(m, e, seq))
        return m

    def _pass(self, m: tk.Label, e, seq: str):
        """Alles mit der Maus geht an die Tabelle darunter, auch Strg, Umschalt und der Doppelklick."""
        more = {"delta": e.delta} if seq == "<MouseWheel>" else {}
        self.tree.event_generate(seq, x=m.winfo_x() + e.x, y=m.winfo_y() + e.y, rootx=e.x_root, rooty=e.y_root, state=e.state, time=e.time, **more)

    def put(self, m: tk.Label, row: str, box_: tuple, colour: str):
        app, p, s = self.app, self.app.pal, self.app.scale
        word, text = self.status(row)
        face = tkfont.Font(self.tree, ("Segoe UI", 9, "bold"))
        high = min(box_[3] - 2, face.metrics("linespace") + round(4 * s))
        room = box_[2] - round(4 * s)
        wide = min(room, max(face.measure(text) + round(18 * s), 0))
        if face.measure(text) + round(8 * s) > wide:                         # schmale Spalte
            while text and face.measure(text + "…") + round(8 * s) > wide:
                text = text[:-1]
            text += "…"
        m.configure(image=app.look.pill(colour, wide, high), text=text, font=face, fg=PILLS[word][1],
                    bg=p["sel" if row in self.tree.selection() else "field"], width=wide, height=box_[3] - 1)
        m.place(x=box_[0] + round(2 * s), y=box_[1], width=wide, height=box_[3])


# --------------------------------------------------------------------------
# Kopfzeile
# --------------------------------------------------------------------------

STARS = ((.03, .2, 1), (.075, .9, 1), (.197, .22, 1), (.237, .1, 1), (.316, .07, 2), (.354, .47, 1), (.405, .56, 2), (.467, .16, 1), (.489, .1, 1), (.507, .92, 1), (.543, .33, 2), (.557, .08, 1), (.583, .28, 1),
         (.61, .74, 1), (.652, .7, 2), (.71, .12, 1), (.722, .28, 1), (.781, .5, 2), (.828, .67, 1), (.85, .6, 1), (.877, .07, 2), (.935, .1, 1), (.972, .8, 1))


class Header(tk.Canvas):
    """Name, Mod-Version und Spielversion auf Nachtblau. Nur bei „Eckig“ und „Rund“."""

    def __init__(self, app):
        super().__init__(app, highlightthickness=0, borderwidth=0, bg=SKY[0], height=round(46 * app.scale))
        self.app, self.line = app, ""
        self.bind("<Configure>", lambda e: self.draw())

    def show(self, line: str = ""):
        """An die oberste Stelle, oder weg."""
        if line and line != self.line:
            self.line = line
            self.draw()
        on = self.app.look.modern
        if on and not self.winfo_manager():
            others = self.app.pack_slaves()
            self.pack(side="top", fill="x", **({"before": others[0]} if others else {}))
        elif not on:
            self.pack_forget()

    def draw(self):
        s, wide, high = self.app.scale, self.winfo_width(), self.winfo_height()
        self.delete("all")
        a, b, n = rgb(SKY[0]), rgb(SKY[1]), 96
        for k in range(n):
            self.create_rectangle(wide * k // n, 0, wide * (k + 1) // n + 1, high, outline="", fill="#%02x%02x%02x" % mix(a, b, k / (n - 1)))
        for x, y, size in STARS:
            r = max(1, round(size * s * .6))
            self.create_oval(x * wide, y * high, x * wide + r, y * high + r, outline="", fill="#ffffff" if size == 1 else "#ffe9c4")
        self.create_text(round(12 * s), round(15 * s), text="STNH Werkzeug", anchor="w", fill="#ffffff", font=("Segoe UI", 14, "bold"))
        self.create_text(round(12 * s), round(34 * s), text=self.line, anchor="w", fill="#c9d6f5", font=("Segoe UI", 9))
