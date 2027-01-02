"""
Tasten und Klicks an einer eigenen Marke eines Elements, siehe bindtags bei Tk. Gehen mit dem Element.

bind_class allein meldet sie für die ganze Laufzeit an: Tk hielt damit jede Tabelle fest, die es je gab, und mit ihr das geschlossene Fenster und alles, was es gelesen hatte.
"""
from __future__ import annotations

import tkinter as tk


def bind(w: tk.Misc, tag: str, seq: str, fn) -> None:
    w._bind(("bind", tag), seq, fn, "")                      # wie bind_class, nur am Element gemerkt: tkinter meldet es mit ihm zusammen ab
    w.bind("<Destroy>", lambda e: e.widget is w and w.unbind_class(tag, seq), add="+")
