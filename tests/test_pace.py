"""Wechsel der Seiten messen, und nichts doppelt tun (pace.py, G337). Start: python -m unittest discover tests"""
import json
import sys
import time
import unittest
import weakref
from pathlib import Path
from tkinter import ttk
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import flow  # noqa: E402
import look  # noqa: E402
import pace  # noqa: E402
import sweep  # noqa: E402
import tables  # noqa: E402
from appcase import AppCase  # noqa: E402


class Turning(AppCase):
    def settle(self, seconds=.4):
        end = time.time() + seconds
        while time.time() < end:
            self.app.update()
            time.sleep(.01)

    def case(self, n, **more):
        f = self.app.CASES / f"2026-12-0{n}_100000.json"
        f.parent.mkdir(exist_ok=True)
        f.write_text(json.dumps({"title": f"Fall {n}", "desc": "x", "status": "gemeldet"} | more), encoding="utf-8")

    def test_a_slow_one_is_in_the_log(self):
        app, said = self.app, []
        app.deiconify()
        self.settle()
        with mock.patch.object(app.activity, "note", lambda kind, text="": said.append((kind, text))):
            with mock.patch.object(pace, "SLOW", 0):
                app.main.select(app.page_cases)
                self.settle()
            self.assertEqual(len([x for x in said if x[0] == "Wechsel" and x[1].startswith("📋 Meldungen: ")]), 1, said)
            said.clear()
            with mock.patch.object(pace, "SLOW", 10 ** 6):
                app.main.select(app.page_bug)
                self.settle()
            self.assertFalse([x for x in said if x[0] == "Wechsel"])
        self.assertEqual(app.pace.pages["📋 Meldungen"][0], 1)

    def test_a_window_is_measured_from_the_click(self):
        app, said = self.app, []
        app.deiconify()
        self.settle()
        with mock.patch.object(pace, "SLOW", 0), mock.patch.object(app.activity, "note", lambda kind, text="": said.append((kind, text))):
            b = ttk.Button(app, command=lambda: (time.sleep(.2), app.show_settings("care")))
            b.invoke()
            self.settle()
            got, = [x[1] for x in said if x[0] == "Wechsel"]
            self.assertRegex(got, r"^Fenster „Einstellungen“: \d+ ms$")
            self.assertGreaterEqual(int(got.split()[-2]), 200)                # mit allem, was der Klick sonst noch tat
            said.clear()
            win = app._settings
            for n in range(5):
                win.geometry(f"{1100 + 10 * n}x800")
                self.settle(.1)
            self.settle(1.5)
            got, = [x[1] for x in said if x[0] == "Wechsel"]
            self.assertRegex(got, r"^Größe von Fenster „Einstellungen“ gezogen: bis \d+ ms je Schritt, \d Schritte$")
            win.close()
        self.assertEqual(app.pace.pages["Fenster „Einstellungen“"][0], 1)

    def test_names_of_cases_and_files_stay_out(self):
        win = look.tk.Toplevel(self.app)
        for title, want in (("Antwort: Geheimer Fall", "Antwort"), ("geheim.txt – Testmod", "Testmod"), ("Testplan", "Testplan")):
            win.title(title)
            self.assertEqual(self.app.pace.name(win), f"Fenster „{want}“")

    def test_a_new_window_leaves_the_others_alone(self):
        app = self.app
        with mock.patch.object(app.look, "apply") as dressed, mock.patch.object(app, "_on_engines") as asked, mock.patch.object(tables, "paint") as tables_:
            app.show_settings()
            app.update()
            win = app._textbox(app._settings)
            app.apply_theme()
            self.assertEqual(str(win.cget("bg")), app.pal["field"])
            self.assertEqual((dressed.call_count, asked.call_count, tables_.call_count), (0, 0, 0))
        app.set_theme("light")
        self.assertEqual(str(win.cget("bg")), app.pal["field"])
        win.destroy()
        app.texts.remove(win)

    def test_the_log_names_the_ais_only_when_something_changed(self):
        app, said = self.app, []
        with mock.patch.object(app.activity, "note", lambda kind, text="": said.append(text) if kind == "KI" else None):
            for got in ((["m"], True), (["m"], True), ([], True)):
                app._on_engines(got)
            app.set_theme("light")
        self.assertEqual(len(said), 2, said)

    def test_only_the_page_that_opens_is_refreshed(self):
        app = self.app
        app.deiconify()
        self.settle()
        with mock.patch.object(app.testmod_page, "refresh") as test, mock.patch.object(app.text_page, "refresh") as text:
            app.main.select(app.page_news)
            self.settle()
            self.assertEqual((test.call_count, text.call_count), (0, 0))
            app.main.select(app.page_test)
            self.settle()
            self.assertEqual((test.call_count, text.call_count), (1, 0))

    def test_the_list_is_only_built_again_when_something_changed(self):
        app = self.app
        self.case(1)
        app.refresh_cases()
        app.deiconify()
        tree = app.cases_page.tree
        visits = lambda: (app.main.select(app.page_log), self.settle(.2), app.main.select(app.page_cases), self.settle(.2))
        visits()
        self.assertEqual(len(tree.get_children()), 1)
        with mock.patch.object(app.known, "all", wraps=app.known.all) as read, mock.patch.object(app.cases_page, "show_models", wraps=app.cases_page.show_models) as built:
            visits()
            self.assertEqual((read.call_count, built.call_count), (0, 0))
            self.case(2)                                     # von außen dazugekommen
            visits()
            self.assertEqual(len(tree.get_children()), 2)
            self.case(1, status="behoben")
            visits()
            self.assertIn("behoben", tree.set("2026-12-01_100000", "status"))
            app.repo.save()                                  # im Berichte-Repo hat sich etwas geändert
            n = built.call_count
            visits()
            self.assertEqual(built.call_count, n + 1)

    def test_the_start_page_keeps_its_cards(self):
        app = self.app
        app.deiconify()
        app.main.select(app.page_start)
        self.settle()
        cards = list(app.start_page.cards.values())
        app.start_page.fill()
        self.assertEqual(list(app.start_page.cards.values()), cards)
        self.case(1, title="Neuer Entwurf", status="Entwurf")
        app.refresh_cases()
        app.start_page.fill()
        self.assertNotEqual(list(app.start_page.cards.values()), cards)

    def test_big_frames_follow_the_theme(self):
        app = self.app
        for name in ("light", "starnight"):
            app.set_theme(name)
            self.assertEqual({str(w.cget("bg")) for w in flow.Back._all if w.winfo_exists() and w.winfo_toplevel() is app}, {app.pal["bg"]})
        app.set_theme("starnight", look.ROUND)
        self.assertEqual(str(app.style.lookup("Box.TFrame", "background")), app.pal["field"])      # die Mitte malt kein Bild mehr


class Saving(AppCase):
    """Was niemand sieht, rechnet nicht (G341)."""

    def loaded(self):
        app = self.app
        app._ensure_index(*app._paths())
        app.main.select(app.page_bug)
        app.pace.touched = time.monotonic() - pace.REST - 1
        return app

    def test_the_index_goes_when_nobody_needs_it(self):
        app = self.loaded()
        self.assertTrue(app.let_go())
        self.assertEqual((app.index, app.search, app.deps_page.ix), (None, None, None))
        self.assertFalse(app.let_go())                       # schon weg
        app._ensure_index(*app._paths())                     # die nächste Suche liest ihn neu
        self.assertIsNotNone(app.search)

    def test_it_stays_while_it_is_in_use(self):
        app = self.loaded()
        app.pace.touch()
        self.assertFalse(app.let_go())                       # eben noch bedient
        for name, value in (("_busy", True), ("batch", object()), ("_beside", object()), ("findings", [1])):
            app.pace.touched = time.monotonic() - pace.REST - 1
            with mock.patch.object(app, name, value):
                self.assertFalse(app.let_go(), name)
        with mock.patch.object(app.text_page, "_reading", True):
            self.assertFalse(app.let_go())
        win = look.tk.Toplevel(app)                          # ein offenes Fenster kann ihn noch brauchen
        self.assertFalse(app.let_go())
        win.destroy()
        with app._index_lock:
            self.assertFalse(app.let_go())
        self.assertTrue(app.let_go())

    def test_a_closed_window_and_the_list_of_texts_give_it_back(self):
        """Ein geschlossenes MIDAS hielt ihn fest, und solange „Texte & Vorschau“ offen war, ging er nie (G345)."""
        app = self.app
        (Path(app.cfg["game_root"]) / "common").mkdir(parents=True, exist_ok=True)
        for name in ("english", "german"):
            f = Path(app.cfg["mod_root"]) / "localisation" / name / f"a_l_{name}.yml"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f"\ufeffl_{name}:\n" + "".join(f' ship_{i}:0 "Ship {i}"\n' for i in range(3)), encoding="utf-8")
        page = app.text_page
        app.main.select(app.page_text)
        win = sweep.show(app)
        win.paths = app._paths()
        win._build()
        held = [weakref.ref(x) for x in (app.index, app.search, win.world)]
        win.close()
        del win
        page.search("Ship")
        self.until(lambda: not app._busy and page.cat and page.key)
        self.settle(.5)
        app.pace.touched = time.monotonic() - pace.REST - 1
        self.assertTrue(app.let_go())
        self.assertEqual([r() for r in held], [None, None, None])
        page.tree.selection_set("2")                         # der nächste Klick holt ihn von selbst zurück
        self.until(lambda: page.key == "ship_2")
        self.assertIsNotNone(page.cat)
        self.assertFalse(page.working)

    def until(self, done):
        end = time.time() + 10
        while not done() and time.time() < end:
            self.app.update()
            time.sleep(.01)
        self.assertTrue(done())

    def settle(self, seconds):
        end = time.time() + seconds
        while time.time() < end:
            self.app.update()
            time.sleep(.01)

    def test_sooner_while_the_game_runs(self):
        app = self.loaded()
        app.pace.touched = time.monotonic() - pace.PLAYING - 1
        self.assertFalse(app.let_go())
        app.playing.start = time.time()
        self.assertTrue(app.let_go())

    def test_a_hit_is_shown_whole_again_afterwards(self):
        import bugsearch
        app = self.app
        f = Path(app.var_mod.get()) / "common" / "a.txt"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("thing = {\n" + "\tx = 1\n" * 50 + "}\n", encoding="utf-8")
        self.loaded()
        app.bug_hits = [bugsearch.Hit("Skript", "thing", "", "common/a.txt", 45, 1)]
        app.bug_tree.insert("", "end", iid="0")
        self.assertTrue(app.let_go())
        app.bug_tree.selection_set("0")
        app.show_bug_hit()
        end = time.time() + 10
        while app.search is None and time.time() < end:
            app.update()
            time.sleep(.01)
        for _ in range(30):
            app.update()
            time.sleep(.01)
        self.assertIsNotNone(app.search)
        self.assertIn("thing = {", app.txt_bug_ctx.get("1.0", "end"))

    def test_minimised_or_idle_it_looks_less_often(self):
        app, n = self.app, []
        with mock.patch.object(app, "_show_step", lambda: n.append(1)), mock.patch.object(app, "after", lambda *a: None):
            app.pace.touch()
            [app._poll() for _ in range(20)]
            self.assertEqual(len(n), 20)                     # wird es bedient, zieht alles gleich nach
            n.clear()
            app.pace.touched -= 60
            [app._poll() for _ in range(20)]
            self.assertEqual(len(n), 4)
            n.clear()
            with mock.patch.object(app, "state", lambda: "iconic"):
                app.pace.touch()
                [app._poll() for _ in range(20)]
                self.assertEqual(n, [])
                app.q.put(("info", "fertig"))                # ein Ergebnis kommt trotzdem an
                app._poll()
            self.assertEqual((len(n), app.var_info.get()), (1, "fertig"))


class Telling(AppCase):
    def said(self, do) -> list[str]:
        out = []
        with mock.patch.object(self.app.activity, "note", lambda kind, text="": out.append(text) if kind == "Leistung" else None):
            do()
        return out

    def test_memory_and_time_now_and_then(self):
        line, = self.said(self.app.pace.tell)
        self.assertRegex(line, r"^Speicher \d+ MB \(höchstens \d+\), Prozessorzeit [\d.,]+ s in \d+ Minuten \([\d.,]+ %\)$")
        if sys.platform == "win32":
            self.assertGreater(pace.memory(), 20)

    def test_a_summary_at_the_end_and_in_the_report(self):
        app = self.app
        app.pace.pages = {"📋 Meldungen": (3, 240, 300), "🏠 Start": (2, 90, 120)}
        first, slow, fast = self.said(app.pace.end)
        self.assertIn("Speicher höchstens", first)
        self.assertEqual((slow, fast), ("📋 Meldungen: höchstens 240 ms, im Mittel 100 ms, 3-mal geöffnet", "🏠 Start: höchstens 90 ms, im Mittel 60 ms, 2-mal geöffnet"))
        import trouble
        import troublewin
        self.assertLessEqual({"Leistung", "Wechsel"}, trouble.STEPS)
        w = troublewin.show(app, "2.0.0")
        parts = w.parts()
        self.assertIn("Vergrößerung", parts["Version"])
        self.assertIn("240 ms", parts["Settings"])
        w.destroy()

    def test_another_screen_is_noted_once(self):
        app = self.app
        two = [(0, 0, 1920, 1040, True), (1920, 0, 5760, 2100, False)]
        with mock.patch.object(pace.winhelp, "monitors", lambda: two):
            app.pace._where = ""
            self.assertEqual(self.said(app.pace.moved), [])
            with mock.patch.object(app, "winfo_rootx", lambda: 2000), mock.patch.object(app, "winfo_width", lambda: 1500), mock.patch.object(app, "winfo_height", lambda: 900):
                line, = self.said(app.pace.moved)
                self.assertIn("auf Monitor 2 (3840 × 2100)", line)
                self.assertEqual(self.said(app.pace.moved), [])


if __name__ == "__main__":
    unittest.main()
