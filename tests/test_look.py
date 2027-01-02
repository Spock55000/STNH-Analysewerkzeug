"""Formen, Schilder und Kopfzeile (look.py). Start: python -m unittest discover tests"""
import json
import struct
import sys
import time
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
import sample  # noqa: E402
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


class Samples(unittest.TestCase):
    def test_every_sample_shows_its_colours(self):
        for scale in (.8, 1, 1.5, 2):
            seen = set()
            for theme, p in look.THEMES.items():
                for form in look.FORMS:
                    data = sample.draw(theme, form, scale)
                    w, h, dots = pixels(data)
                    self.assertEqual((w, h), (round(sample.WIDE * scale), round(sample.HIGH * scale)))
                    used = {d for row in dots for d in row}
                    self.assertTrue({bytes(look.rgb(p[k])) for k in ("bg", "field", "sel", "fg")} <= used, (theme, form, scale))
                    self.assertEqual(bytes(look.rgb(look.CALL)) in used, form != look.CLASSIC)
                    seen.add(data)
            self.assertEqual(len(seen), len(look.THEMES) * len(look.FORMS))


class InTheTool(AppCase):
    def state(self):
        """Alles, was „Klassisch“ ausmacht."""
        st = self.app.style
        names = ("TButton", "Accent.TButton", "TMenubutton", "TEntry", "TCombobox", "TNotebook", "TNotebook.Tab", "Strip.TLabel", "Treeview", "Treeview.Heading", "NextStep.TLabel", "Touch.TButton", "Small.TButton")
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

    def test_the_next_step_is_round_and_nothing_moves(self):
        app = self.app
        layout = lambda: str(app.style.layout("NextStep.TLabel"))
        app.set_theme("starnight", look.ROUND)
        app.update_idletasks()
        self.assertIn("Look.call", layout())
        for form in look.FORMS:
            app.set_theme("starnight", form)
            high = []
            for n in (1, 3, 4, 5, 1):
                app.steps.show(n)
                app.update_idletasks()
                high.append([head.master.winfo_reqheight() for head, _ in app.steps.labels.values()])
            self.assertEqual(len({tuple(h) for h in high}), 1, (form, high))
            a, b = (ttk.Label(app, text="1. Beschreiben", style=s).winfo_reqheight() for s in ("Step.TLabel", "NextStep.TLabel"))
            self.assertEqual(a, b, form)                                        # auch ohne den Hinweis daneben
        app.set_theme("starnight", look.SQUARE)
        self.assertNotIn("Look.call", layout())

    def test_switching_collects_no_pictures(self):
        app = self.app
        count = lambda: sum(str(n).startswith("pyimage") for n in app.tk.splitlist(app.tk.call("image", "names")))      # nur eigene, Tk 9 bringt selbst welche mit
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
        win.btn_looks["form", look.ROUND].invoke()
        win.btn_looks["theme", "starnight"].invoke()
        app.update()
        self.assertEqual((app.cfg["form"], app.cfg["theme"]), (look.ROUND, "starnight"))
        self.assertEqual(json.loads(gui.CONFIG_FILE.read_text(encoding="utf-8"))["form"], look.ROUND)


class Windows(AppCase):
    def test_every_window_gets_its_title_bar_also_nested_ones(self):
        app, seen = self.app, []
        with mock.patch.object(app, "_dark_titlebar", lambda win, settle=True: seen.append(win)):
            outer = tk.Toplevel(app)
            inner = tk.Toplevel(ttk.Frame(outer))
            app.update()
            self.assertTrue({outer, inner} <= set(seen))                         # gleich beim Öffnen
            seen.clear()
            app.set_theme("light")
            self.assertTrue({app, outer, inner} <= set(seen))                    # und bei jedem Wechsel
            seen.clear()
            hint = tk.Toplevel(app)
            hint.overrideredirect(True)
            app.update()
            self.assertNotIn(hint, seen)                                         # Hinweise haben keine

    def test_chosen_dot_is_filled_and_the_other_is_empty(self):
        app, st = self.app, self.app.style
        for theme in look.THEMES:
            for form in look.FORMS:
                app.set_theme(theme, form)
                p = app.pal
                got = {state: [str(st.lookup("TRadiobutton", o, [state] if state else [])) for o in ("indicatorbackground", "indicatorforeground")] for state in ("", "selected")}
                self.assertEqual(got, {"": [p["field"]] * 2, "selected": [p["accent"]] * 2}, (theme, form))
                self.assertGreater(contrast(p["field"], p["accent"]), 3, theme)
                self.assertEqual(int(str(st.lookup("TRadiobutton", "indicatorsize"))), int(13 * app.scale))


class OnTheHeader(AppCase):
    def test_no_dark_square_around_cancel(self):
        """Hinter den runden Ecken lag die Farbe des Fensters statt das Blau des Kopfs (G344)."""
        app = self.app
        app.cfg["form"] = look.ROUND
        app.apply_theme()
        for name in ("sky_stop", "sky_stop_lit", "sky_stop_focus", "sky_button_off"):
            self.assertEqual("#%02x%02x%02x" % app.look.images[name].get(0, 0), look.SKY[1], name)
        self.assertTrue(all(str(b.cget("style")).startswith("Sky") for b in (app.btn_cancel, app.btn_side)))

    def test_both_logs_open_from_the_lowest_row(self):
        app = self.app
        self.assertEqual([b.log_name for b in app.btns_log], ["Debug-Verlauf", "Protokoll"])
        for b in app.btns_log:
            b.invoke()
        self.assertEqual(sorted(k for k, w in app.log_windows.items() if w.winfo_exists()), ["log", "trace"])


if __name__ == "__main__":
    unittest.main()
