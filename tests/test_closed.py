"""Geschlossene Fenster gehen aus dem Speicher, und mit ihnen, was sie gelesen haben (G345). Start: python -m unittest discover tests"""
import gc
import sys
import time
import tkinter as tk
import unittest
import weakref
from pathlib import Path
from tkinter import ttk

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import debugclean  # noqa: E402
import logwin  # noqa: E402
import ownbind  # noqa: E402
import sweep  # noqa: E402
import uptodate  # noqa: E402
import wrongtext  # noqa: E402
from appcase import AppCase  # noqa: E402


class Closed(AppCase):
    def rest(self, seconds=.5):
        end = time.time() + seconds
        while time.time() < end:
            self.app.update()
            time.sleep(.01)

    def test_nothing_holds_a_closed_window(self):
        app = self.app
        app.deiconify()
        for name, make in (("MIDAS", lambda: sweep.show(app)), ("Einstellungen", app.show_settings), ("Partien", app.show_plays), ("Debug-Verlauf", lambda: logwin.trace(app)), ("Testplan", app.show_testplan),
                           ("Falscher Text", lambda: wrongtext.show(app)), ("Debug-Ordner", lambda: debugclean.Window(app)), ("Prüfen", lambda: uptodate.Window(app))):
            before = {w for w in app.winfo_children() if isinstance(w, tk.Toplevel)}
            make()
            self.rest(.2)
            new = [w for w in app.winfo_children() if isinstance(w, tk.Toplevel) and w not in before]
            self.assertTrue(new, name)
            refs = [weakref.ref(w) for w in new]
            for w in new:
                w.close() if hasattr(w, "close") else w.destroy()
            del new, before, w
            self.rest()
            app._forget_closed()
            gc.collect()
            with self.subTest(name):
                self.assertEqual([str(r()) for r in refs if r()], [])

    def test_keys_of_an_own_tag_go_with_the_element(self):
        app, said = self.app, []
        app.deiconify()
        e = ttk.Entry(app)
        e.bindtags(("Eigen", *e.bindtags()))
        ownbind.bind(e, "Eigen", "<<Probe>>", lambda _: said.append(1))
        e.event_generate("<<Probe>>")
        self.assertEqual(said, [1])
        e.destroy()
        self.assertEqual(app.tk.call("bind", "Eigen", "<<Probe>>"), "")


if __name__ == "__main__":
    unittest.main()
