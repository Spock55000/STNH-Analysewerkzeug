"""Waagerechter Rollbalken (widetable.py). Start: python -m unittest discover tests"""
import sys
import tkinter as tk
import unittest
import unittest.mock
from pathlib import Path
from tkinter import ttk
from types import SimpleNamespace

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import widetable  # noqa: E402
from appcase import AppCase  # noqa: E402


class Share(unittest.TestCase):
    def test_everything_fits(self):
        got = widetable.share(1000, [(300, 100, 300), (60, 40, 0), (400, 200, 400)])
        self.assertEqual(got[1], 60)
        self.assertGreater(got[0], 300)
        self.assertLessEqual(sum(got), 1000)
        self.assertGreaterEqual(sum(got), 998)

    def test_last_column_gets_what_it_needs(self):
        self.assertEqual(widetable.share(600, [(300, 900, 300), (60, 40, 0), (400, 1500, 400)]), [300, 60, 1500])
        self.assertEqual(widetable.share(200, [(300, 90, 300), (110, 700, 0)]), [90, 700])

    def test_free_room_goes_to_cut_texts_first(self):
        self.assertEqual(widetable.share(1000, [(300, 500, 300), (100, 900, 0), (200, 100, 200)]), [500, 400, 100])


class InTheTool(AppCase):
    def make(self, width, *rows, **kw):
        w = tk.Toplevel(self.app)
        w.geometry(f"{width}x300")
        t = self.app._tree(w, (("name", "Titel", 200, True), ("n", "Texte", 50, False), ("why", "Grund", 200, True)), **kw)
        for r in rows:
            t.insert("", "end", values=r)
        self.settle(w, t)
        return w, t

    def settle(self, w, t):
        w.update()
        if t.wide._job:
            t.after_cancel(t.wide._job)
        t.wide.layout()
        w.update()

    def left(self, t):
        """So viele Pixel ist die Tabelle nach rechts gerollt."""
        return round(t.xview()[0] * sum(int(t.column(c, "width")) for c in t["columns"]))

    def test_tilting_the_wheel_moves_a_real_step(self):
        w, t = self.make(400, ("a", 1, "Ein sehr langer Grund. " * 40))
        step = round(widetable.TILT * self.app.scale)
        for turns, want in ((1, 1), (2, 3), (-1, 2)):
            t.event_generate("<Shift-MouseWheel>", delta=-120 * turns, x=20, y=60)
            w.update()
            self.assertAlmostEqual(self.left(t), want * step, delta=2)
        t.event_generate("<Shift-MouseWheel>", delta=120 * 50, x=20, y=60)
        w.update()
        self.assertEqual(t.xview()[0], 0)
        t.event_generate("<Shift-MouseWheel>", delta=-120 * 200, x=20, y=60)
        w.update()
        self.assertEqual(t.xview()[1], 1)

    def test_tilting_does_nothing_when_all_fits(self):
        w, t = self.make(700, ("a", 1, "kurz"))
        t.event_generate("<Shift-MouseWheel>", delta=-120, x=20, y=60)
        w.update()
        self.assertEqual(tuple(t.xview()), (0, 1))

    def test_turning_the_wheel_still_goes_down(self):
        w, t = self.make(400, *[("a", n, "Ein sehr langer Grund. " * 40) for n in range(80)])
        t.event_generate("<MouseWheel>", delta=-120, x=20, y=60)
        w.update()
        self.assertGreater(t.yview()[0], 0)
        self.assertEqual(t.xview()[0], 0)

    def test_small_steps_of_a_touchpad_count(self):
        self.assertEqual([widetable.pixels(d) for d in (-120, 120, -1, 1, 0)], [60, -60, 1, -1, 0])
        self.assertEqual(widetable.pixels(-120, 2.25), 135)

    def test_bar_only_when_something_does_not_fit(self):
        long = "Das ist ein sehr langer Grund, der nie und nimmer in ein schmales Fenster passt. " * 3
        w, t = self.make(700, ("a", 1, "kurz"))
        self.assertFalse(t.wide.bar.winfo_manager())
        row = t.insert("", "end", values=("b", 2, long))
        self.settle(w, t)
        self.assertTrue(t.wide.bar.winfo_manager())
        self.assertGreater(int(t.column("why", "width")), 1000)
        self.assertLess(t.xview()[1], 1)                     # es gibt wirklich etwas zu rollen
        t.xview_moveto(1)
        t.item(row, values=("b", 2, "kurz"))
        self.assertIsNotNone(t.wide._job)
        self.settle(w, t)
        self.assertFalse(t.wide.bar.winfo_manager())
        self.assertEqual(t.xview(), (0, 1))

    def test_reading_does_not_measure_again(self):
        _, t = self.make(700, ("a", 1, "kurz"))
        row = t.get_children()[0]
        t.item(row), t.item(row, "values"), t.set(row), t.set(row, "why")
        self.assertIsNone(t.wide._job)
        t.set(row, "why", "neu")
        self.assertIsNotNone(t.wide._job)

    def test_dragged_column_keeps_its_width(self):
        w, t = self.make(900, ("a" * 200, 1, "kurz"))
        with unittest.mock.patch.object(t, "identify_region", lambda x, y: "separator"):
            t.wide._press(SimpleNamespace(x=1, y=1))
        t.column("name", width=123)
        t.wide._release(None)
        self.settle(w, t)
        self.assertEqual(int(t.column("name", "width")), 123)

    def test_typing_still_looks_in_the_main_column(self):
        _, t = self.make(700, ("zebra", 1, "x"), ("apfel", 2, "z"))
        self.assertEqual(t.table.main, "name")
        t.table.jump("z")
        self.assertEqual(t.set(t.selection()[0], "name"), "zebra")

    def test_every_list_but_the_test_plan(self):
        a = self.app
        for t in (a.tree, a.bug_tree, a.cases_page.tree, a.audit_page.tree, a.log_page.tree, a.deps_page.tree):
            self.assertTrue(hasattr(t, "wide"), t)
        self.assertFalse(hasattr(a._tree(ttk.Frame(a), (("x", "X", 50, True),), wide=False), "wide"))


if __name__ == "__main__":
    unittest.main()
