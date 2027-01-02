"""
Vorschläge beim Tippen, für jedes Eingabefeld zu haben.

  Box(app, entry, find, pick)      least: ab so vielen Zeichen
    find(text)   läuft im Hintergrund und liefert Zeilen (Kennung, Spalte 1, Spalte 2, Spalte 3). Ein Text statt einer Liste ist eine Meldung
    pick(id)     eine Zeile wurde gewählt
    recent()     Zeilen für das leere Feld, im Hauptthread. forget() leert sie

Der Zeiger bleibt im Feld. Pfeiltasten wählen, Enter oder ein Klick öffnet. Enter ohne Auswahl macht, was das Feld sonst tut. Esc schließt nur die Liste.
"""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk

import ownbind
from lang import tr

LEAST, WAIT, MOST = 2, 180, 10                   # Zeichen, Millisekunden nach dem letzten Tastendruck, Zeilen
CLEAR = "\0leeren"


class Box:
    def __init__(self, app, entry: ttk.Entry, find, pick, recent=lambda: [], forget=None, least: int = LEAST):
        self.least = least
        self.app, self.entry, self.find, self.pick, self.recent, self.forget = app, entry, find, pick, recent, forget
        self.win: tk.Toplevel | None = None
        self.tree: ttk.Treeview | None = None
        self._job, self._no, self._running, self._next = None, 0, False, None
        tag = f"Suggest{id(self)}"                           # vor den eigenen Tasten des Felds
        entry.bindtags((tag, *entry.bindtags()))
        for seq, fn in (("<KeyRelease>", self._typed), ("<Down>", lambda e: self._step(1)), ("<Up>", lambda e: self._step(-1)), ("<Return>", self._enter), ("<Escape>", self._escape),
                        ("<ButtonRelease-1>", lambda e: self._empty()), ("<FocusOut>", lambda e: self.app.after(60, self._left))):
            ownbind.bind(entry, tag, seq, fn)
        top = entry.winfo_toplevel()
        self._at = ""                                        # Lage des Fensters, als die Liste aufging
        top.bind("<Configure>", lambda e: e.widget is top and self.win and top.geometry() != self._at and self.close(), add="+")
        top.bind("<Unmap>", lambda e: e.widget is top and self.close(), add="+")

    # ---------- Tasten ----------
    def _typed(self, e):
        if e.keysym in ("Up", "Down", "Return", "Escape", "Tab", "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R", "Left", "Right", "Home", "End"):
            return
        self.later()

    def later(self):
        if self._job:
            self.app.after_cancel(self._job)
        self._job = self.app.after(WAIT, self.ask)

    def _empty(self):
        if not self.entry.get().strip() and not self.win:
            self.ask()

    def _step(self, way: int):
        if not self.win:
            self.ask()
            return "break"
        rows = self.tree.get_children()
        if rows:
            now = self.tree.selection()
            at = rows.index(now[0]) + way if now else (0 if way > 0 else len(rows) - 1)
            if 0 <= at < len(rows):
                self.tree.selection_set(rows[at])
            else:
                self.tree.selection_set(())                  # über das Ende hinaus: wieder nur das Feld
        return "break"

    def _enter(self, _e):
        self._stop()
        if self.win and (sel := self.tree.selection()):
            self._take(sel[0])
            return "break"
        self.close()
        return None

    def _escape(self, _e):
        self._stop()
        if self.win:
            self.close()
            return "break"
        return None

    def _left(self):
        """Der Zeiger ist aus dem Feld. Hat ihn nur die Liste beim Aufgehen bekommen, geht er zurück."""
        if not self.win or not self.entry.winfo_exists():
            return
        now = self.app.focus_get_safe()
        if now is not None and now in (self.win, self.tree):
            self.entry.focus_force()
        elif now is not self.entry:
            self.close()

    # ---------- Suchen ----------
    def _stop(self):
        """Was noch unterwegs ist, zählt nicht mehr."""
        if self._job:
            self.app.after_cancel(self._job)
            self._job = None
        self._no += 1
        self._next = None

    def ask(self):
        self._stop()
        text = self.entry.get().strip()
        if not text:
            rows = self.recent()
            self.show(rows + [(CLEAR, tr("Liste leeren"), "", "")] if rows and self.forget else rows)
        elif len(text) < self.least:
            self.close()
        elif self._running:
            self._next = text                                # nur eine Suche auf einmal, die neueste folgt gleich
        else:
            self._go(text)

    def _go(self, text: str):
        self._running, no = True, self._no

        def work():
            try:
                got = self.find(text)
            except Exception as exc:  # noqa: BLE001 – ohne Vorschläge geht es auch
                got = f"⚠ {exc}"
            self.app.q.put(("callback", lambda: self._found(no, got)))
        threading.Thread(target=work, daemon=True).start()

    def _found(self, no: int, got):
        self._running = False
        if self._next is not None:
            text, self._next = self._next, None
            self._go(text)
        elif no == self._no and self.entry.winfo_exists():
            self.show([("", tr(got), "", "")] if isinstance(got, str) else got)

    # ---------- Liste ----------
    def show(self, rows: list[tuple[str, str, str, str]]):
        if not rows or not self.entry.winfo_viewable():
            self.close()
            return
        app, e, s = self.app, self.entry, self.app.scale
        if not self.win:
            self.win = w = tk.Toplevel(e, bg=app.pal["border"])
            w.withdraw()
            w.overrideredirect(True)
            w.attributes("-topmost", True)
            self.tree = t = ttk.Treeview(w, columns=("a", "b", "c"), show="", selectmode="browse", takefocus=False)
            t.pack(fill="both", expand=True, padx=1, pady=1)
            t.bind("<ButtonPress-1>", lambda ev: (row := t.identify_row(ev.y)) and self._take(row) or "break")
            t.bind("<Motion>", lambda ev: (row := t.identify_row(ev.y)) and t.selection() != (row,) and t.selection_set(row))
        t, wide = self.tree, max(e.winfo_width(), round(560 * s))
        t.delete(*t.get_children())
        for n, row in enumerate(rows[:MOST + 1]):
            t.insert("", "end", iid=str(n), values=row[1:])
        self.ids = [r[0] for r in rows[:MOST + 1]]
        plain = all(not r[2] and not r[3] for r in rows)
        for col, part in (("a", 1.0 if plain else .4), ("b", 0 if plain else .42), ("c", 0 if plain else .18)):
            t.column(col, width=round(wide * part), minwidth=0, stretch=False)
        t.configure(height=len(self.ids))
        self.win.update_idletasks()
        x, y = e.winfo_rootx(), e.winfo_rooty() + e.winfo_height() + 1
        self.win.geometry(f"{wide}x{t.winfo_reqheight() + 2}+{x}+{y}")
        self._at = e.winfo_toplevel().geometry()
        self.win.deiconify()
        self.win.lift()

    def _take(self, row: str):
        what = self.ids[int(row)]
        self.close()
        if what == CLEAR:
            self.forget()
        elif what:
            self.pick(what)
        return "break"

    def close(self):
        self._stop()
        if self.win:
            win, self.win, self.tree = self.win, None, None
            if win.winfo_exists():
                win.destroy()
