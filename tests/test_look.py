"""Formen, Schilder und Kopfzeile (look.py). Start: python -m unittest discover tests"""
import json
import struct
import sys
import tempfile
import tkinter as tk
import unittest
import zlib
from pathlib import Path
from tkinter import ttk
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import cases  # noqa: E402
import gui  # noqa: E402
import look  # noqa: E402
from appcase import AppCase  # noqa: E402
from test_themes import contrast  # noqa: E402


def pixels(data: bytes) -> tuple[int, int, list[list[bytes]]]:
    w, h, _, kind = struct.unpack(">IIBB", data[16:26])
    n, raw = 4 if kind == 6 else 3, zlib.decompress(data[data.index(b"IDAT") + 4:data.index(b"IEND") - 8])
    rows = [raw[y * (w * n + 1) + 1:(y + 1) * (w * n + 1)] for y in range(h)]
    return w, h, [[r[x * n:x * n + n] for x in range(w)] for r in rows]


class Painting(unittest.TestCase):
    def test_round_and_square_boxes(self):
        for radius in (0, 8, 18):
            for line in (1, 2):
                w, h, p = pixels(look.box(60, 47, radius, line, "#102030", "#ff0000", "#00ff00"))
                self.assertEqual((w, h, {len(r) for r in p}), (60, 47, {60}))
                self.assertEqual(p[0][0], b"\0\xff\0" if radius else b"\xff\0\0")              # Ecke: Hintergrund oder Rahmen
                self.assertEqual((p[23][30], p[23][0], p[0][30], p[46][30], p[23][59]), (b"\x10\x20\x30", *[b"\xff\0\0"] * 4))
                self.assertEqual(p, [r[::-1] for r in p])
                self.assertEqual(p, p[::-1])
        self.assertEqual(pixels(look.box(20, 20, 10, 0, "#ffffff", "#ffffff"))[2][0][0][3], 0)  # ohne Hintergrund durchsichtig

    def test_colours_on_orange_and_on_every_label_are_readable(self):
        self.assertEqual(set(look.PILLS), set(cases.STATUS))
        self.assertGreaterEqual(min(contrast(a, b) for a, b in look.PILLS.values()), 4.5)
        for back in (look.CALL, look.CALL_LIT):
            self.assertGreaterEqual(contrast(back, look.CALL_INK), 4.5)
        for back in look.SKY:
            self.assertGreaterEqual(min(contrast(back, "#ffffff"), contrast(back, "#c9d6f5")), 4.5)
        for name, p in look.THEMES.items():
            self.assertGreaterEqual(contrast(p["bg"], p["muted"]), 4, name)                    # abgeschaltete Knöpfe

    def test_who_has_the_tool_keeps_the_look(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(gui, "CONFIG_FILE", Path(tmp) / "e.json"), mock.patch.object(gui.locate, "settings", lambda cfg: {}), \
                mock.patch.object(gui.locate, "editions", lambda d: {}):
            c = gui.load_config()
            self.assertEqual((c["theme"], c["form"]), ("starnight", look.ROUND))               # neu dabei
            for saved, want in (({"theme": "blue"}, ("blue", look.CLASSIC)), ({}, ("black", look.CLASSIC)), ({"theme": "starday", "form": "square"}, ("starday", look.SQUARE)), ({"form": "x"}, ("black", look.CLASSIC))):
                gui.CONFIG_FILE.write_text(json.dumps(saved), encoding="utf-8")
                c = gui.load_config()
                self.assertEqual((c["theme"], c["form"]), want)


class InTheTool(AppCase):
    def state(self):
        """Alles, was „Klassisch“ ausmacht."""
        st = self.app.style
        names = ("TButton", "Accent.TButton", "TMenubutton", "TEntry", "TCombobox", "TNotebook", "TNotebook.Tab", "Big.TNotebook.Tab", "Treeview", "Treeview.Heading", "NextStep.TLabel", "Touch.TButton", "Small.TButton")
        opts = ("background", "foreground", "bordercolor", "lightcolor", "darkcolor", "padding", "relief", "fieldbackground", "arrowcolor", "tabmargins")
        return st.theme_use(), {n: ([str(st.lookup(n, o)) for o in opts], str(st.layout(n)), str(st.map(n))) for n in names}

    def test_classic_is_as_before_after_a_round_trip(self):
        app = self.app
        app.set_theme("black", look.CLASSIC)
        before, high = self.state(), app.btn_local.winfo_reqheight()
        self.assertEqual((before[0], app.header.winfo_manager()), ("clam", ""))
        for form in (look.ROUND, look.SQUARE):
            app.set_theme("starnight", form)
            self.assertEqual((app.style.theme_use(), app.header.winfo_manager()), (look.Look.THEME, "pack"))
            self.assertIs(app.nametowidget(app.pack_slaves()[0]), app.header)
        app.set_theme("black", look.CLASSIC)
        app.update_idletasks()
        self.assertEqual((self.state(), app.btn_local.winfo_reqheight(), app.header.winfo_manager()), (before, high, ""))

    def test_switching_collects_no_pictures(self):
        app = self.app
        count = lambda: len(app.tk.splitlist(app.tk.call("image", "names")))
        app.set_theme("starnight", look.ROUND)
        app.update()
        first = count()
        for theme in look.THEMES:
            for form in (look.SQUARE, look.ROUND):
                app.set_theme(theme, form)
                app.update()
        self.assertEqual(count(), first)

    def test_every_form_with_every_colour_and_new_windows(self):
        app = self.app
        for form in look.FORMS:
            for theme in look.THEMES:
                app.set_theme(theme, form)
        app.set_theme("starday", look.ROUND)
        w = tk.Toplevel(app)
        t = app._textbox(w)
        self.assertGreater(int(str(t.master.cget("padding")[0])), 0)
        app.set_theme(form=look.CLASSIC)
        self.assertEqual(int(str(t.master.cget("padding")[0])), 0)
        app.texts.remove(t)
        w.destroy()
        app.update()
        app.set_theme(form=look.ROUND)                                                         # ein geschlossenes Fenster stört nicht

    def test_settings_have_both_choices(self):
        app = self.app
        app.show_settings()
        win = app._settings
        self.assertEqual((len(win.cmb.cget("values")), len(win.cmb_form.cget("values"))), (7, 3))
        win.cmb_form.current(2)
        win.cmb_form.event_generate("<<ComboboxSelected>>")
        win.cmb.current(6)
        win.cmb.event_generate("<<ComboboxSelected>>")
        app.update()
        self.assertEqual((app.cfg["form"], app.cfg["theme"]), (look.ROUND, "starnight"))
        self.assertEqual(json.loads(gui.CONFIG_FILE.read_text(encoding="utf-8"))["form"], look.ROUND)

    def test_labels_follow_the_table(self):
        app, page = self.app, self.app.cases_page
        app.CASES.mkdir(exist_ok=True)
        for n, status in enumerate(cases.STATUS):
            (app.CASES / f"2026-12-{n + 10}_120000.json").write_text(json.dumps({"when": f"2026-12-{n + 10} 12:00", "title": status, "desc": "x", "status": status}), encoding="utf-8")
        app.set_theme("starnight", look.ROUND)
        app.deiconify()
        app.main.select(app.page_cases)
        app.refresh_cases()
        page.fill()
        app.update()
        page.pills.place()
        app.update_idletasks()
        shown = [m for m in page.pills.marks if m.winfo_manager()]
        self.assertTrue(shown)
        for m in shown:
            self.assertEqual(m.cget("text"), page.tree.set(m.row, "status"))                  # immer auch ein Wort
            self.assertEqual(m.winfo_y(), page.tree.bbox(m.row, "status")[1])
        m = shown[-1]
        m.event_generate("<Button-1>", x=5, y=5)
        self.assertEqual(page.tree.selection(), (m.row,))
        menus = []
        with mock.patch.object(page, "_menu", menus.append):
            page.tree.bind("<Button-3>", page._menu)
            m.event_generate("<Button-3>", x=5, y=5)
        self.assertEqual(len(menus), 1)
        first = shown[0].row
        page.sort_by("status")
        app.update()
        page.pills.place()
        app.update_idletasks()
        for m in (m for m in page.pills.marks if m.winfo_manager()):
            self.assertEqual(m.cget("text"), page.tree.set(m.row, "status"))
        self.assertNotEqual(page.pills.marks[0].row, first)
        page.tree.column("status", width=70)
        page.pills.place()
        app.update_idletasks()
        self.assertTrue(all(m.winfo_reqwidth() <= 70 for m in page.pills.marks if m.winfo_manager()))
        app.set_theme(form=look.CLASSIC)
        page.pills.place()
        app.update_idletasks()
        self.assertFalse(any(m.winfo_manager() for m in page.pills.marks))


if __name__ == "__main__":
    unittest.main()
