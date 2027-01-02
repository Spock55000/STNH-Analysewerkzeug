"""Kurze Erklärung, wenn die Maus auf einem Knopf stehen bleibt, der nur ein Symbol zeigt."""
from __future__ import annotations

import tkinter as tk

import ownbind
from lang import tr

DELAY = 500                 # Millisekunden
SIZE, STYLE = "tip_size", "tip_style"            # Einstellungen
SIZES = {"small": "klein", "normal": "normal", "large": "groß", "off": "aus"}
STYLES = {"strong": "kontrastreich", "window": "wie das Fenster"}
POINTS = {"small": 9, "normal": 10, "large": 13}      # in Punkt: Sie wachsen mit der Größe der Oberfläche von selbst mit


def dress(pal: dict, cfg: dict) -> tuple[str, str, int]:
    """(Fläche, Schrift, Größe in Punkt), Größe 0 = keine Hinweise. „kontrastreich“ dreht die Farben des Fensters um."""
    size = POINTS.get(cfg.get(SIZE, "normal"), 0 if cfg.get(SIZE) == "off" else POINTS["normal"])
    return (pal["field"], pal["fg"], size) if cfg.get(STYLE) == "window" else (pal["fg"], pal["bg"], size)


class Tip:
    def __init__(self, widget: tk.Misc, text: str):
        self.widget, self.text = widget, text
        self.win: tk.Toplevel | None = None
        self._job = None
        widget.bind("<Enter>", self._wait, add="+")
        for ev in ("<Leave>", "<ButtonPress>", "<Destroy>", "<Unmap>"):
            widget.bind(ev, self.hide, add="+")

    def _wait(self, _=None):
        self.hide()
        self._job = self.widget.after(DELAY, self.show)

    def show(self):
        self._job = None
        w = self.widget
        import hints                                         # erst hier: hints braucht dieses Modul
        text = (w.told() if hasattr(w, "told") else "") or hints.text_for(w) or self.text      # aibutton.Button: Was fehlt, geht vor
        root = w.nametowidget(".")
        p, scale = root.pal, getattr(root, "scale", 1)       # Farben des gewählten Designs
        back, ink, size = dress(p, getattr(root, "cfg", {}))
        if not text or not size:
            return
        win = self.win = tk.Toplevel(w)
        win.withdraw()
        win.overrideredirect(True)
        win.configure(bg=p["border"])
        tk.Label(win, text=tr(text), bg=back, fg=ink, font=("Segoe UI", size), padx=round(12 * scale), pady=round(8 * scale), justify="left",
                 wraplength=round(420 * scale)).pack(padx=1, pady=1)
        win.update_idletasks()
        left, y, top = self._place(w)
        x = min(left, w.winfo_screenwidth() - win.winfo_reqwidth() - 4)
        if y + win.winfo_reqheight() > w.winfo_screenheight():      # unten kein Platz: darüber
            y = top - win.winfo_reqheight() - 4
        # rechts oder links des Hauptbildschirms (zweiter Monitor) bleibt die Lage unter dem Knopf
        win.geometry(f"+{x if 0 <= left < w.winfo_screenwidth() else left}+{y}")
        win.attributes("-topmost", True)
        win.deiconify()

    def _place(self, w) -> tuple[int, int, int]:
        """(links, unter dem Knopf, sein oberer Rand)"""
        return w.winfo_rootx(), w.winfo_rooty() + w.winfo_height() + 4, w.winfo_rooty()

    def hide(self, _=None):
        if self._job:
            try:
                self.widget.after_cancel(self._job)
            except tk.TclError:
                pass
            self._job = None
        if self.win:
            self.win.destroy()
            self.win = None


class HeadTip(Tip):
    """Erklärung für die Überschriften einer Tabelle. Sie erscheint unter dem Mauszeiger, nur über der Kopfzeile."""

    def __init__(self, tree, tag: str, text: str):
        self.widget, self.text, self.win, self._job = tree, text, None, None
        ownbind.bind(tree, tag, "<Motion>", self._moved)
        for ev in ("<Leave>", "<ButtonPress>", "<Destroy>", "<Unmap>"):
            ownbind.bind(tree, tag, ev, self.hide)

    def _moved(self, e):
        if self.widget.identify_region(e.x, e.y) != "heading":
            self.hide()
        elif not self.win and not self._job:
            self._wait()

    def _place(self, w) -> tuple[int, int, int]:
        return w.winfo_pointerx() + 12, w.winfo_pointery() + 20, w.winfo_pointery() - 8


class CellTip(HeadTip):
    """Erklärung zu den Zellen einer Spalte. text(Zeile) -> Hinweis oder leer"""

    def __init__(self, tree, column: str, text):
        self.column, self.of, self.row = column, text, ""
        tag = f"Cell{id(self)}"
        tree.bindtags((*tree.bindtags(), tag))
        super().__init__(tree, tag, "")

    def _moved(self, e):
        t = self.widget
        n = int(t.identify_column(e.x)[1:] or 0) if t.identify_region(e.x, e.y) == "cell" else 0
        row = t.identify_row(e.y) if n and str(t.column(f"#{n}", "id")) == self.column else ""
        if row != self.row:
            self.hide()
            self.row, self.text = row, self.of(row) if row else ""
        if self.text and not self.win and not self._job:
            self._wait()


class ItemTip(HeadTip):
    """Erklärung zu etwas Gezeichnetem auf einer Zeichenfläche. text() -> Hinweis oder leer"""

    def __init__(self, canvas: tk.Canvas, tag: str, text):
        self.widget, self.of, self.text, self.win, self._job = canvas, text, "", None, None
        canvas.tag_bind(tag, "<Enter>", self._over, add="+")
        for ev in ("<Leave>", "<ButtonPress>"):
            canvas.tag_bind(tag, ev, self.hide, add="+")
        for ev in ("<Leave>", "<Destroy>", "<Unmap>"):
            canvas.bind(ev, self.hide, add="+")

    def _over(self, _=None):
        self.text = self.of()
        if self.text:
            self._wait()


def tip(widget, text: str):
    """Erklärung anhängen. Gibt den Knopf zurück, damit .pack() oder .grid() gleich folgen kann."""
    if isinstance(getattr(widget, "_tip", None), Tip):
        widget._tip.text = text
    else:
        widget._tip = Tip(widget, text)
    return widget
