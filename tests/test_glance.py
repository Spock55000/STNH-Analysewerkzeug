"""Ergebnis auf einen Blick (glance.py). Start: python -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import cases  # noqa: E402
import glance  # noqa: E402
import gui  # noqa: E402
import look  # noqa: E402
import precheck  # noqa: E402
from appcase import AppCase  # noqa: E402

ANALYSIS = "### Ursache\n**Gesichert:** Der Text `ap_x_desc` ruft einen Befehl auf, den es nicht gibt (common/a.txt, Zeile 5). Die Mod ersetzt die Datei. Das ist der dritte Satz.\n### Lösung\n1. Den Block übernehmen.\n```\ncode = 1. Test\n```\n### Dateien\nkeine"
REVIEW = """═══ Analyse ═══
x

═══ Gegenprüfung 1 (lokal) ═══
PRÜFLISTE:
- Der Befehl fehlt in der Mod – belegt
- Die drei _delayed-Texte sind leer – unbelegt
2. **Der Wert steht in Zeile 9** → falsch
- noch eine – nicht belegt
URTEIL: TEILWEISE
BEGRÜNDUNG: siehe oben
KORREKTUR: Es fehlt ein Blick in die Datei a.txt."""


class Levels(unittest.TestCase):
    def test_four_levels(self):
        for verdict, analysis, want in (("BESTÄTIGT", "x", glance.GREEN), ("TEILWEISE", "x", glance.YELLOW), ("UNKLAR", "x", glance.YELLOW), ("KORRIGIERT", "x", glance.YELLOW), ("", "x", glance.YELLOW),
                                        (cases.NO_EVIDENCE, "", glance.ORANGE), ("WIDERLEGT", "x", glance.RED), ("", "", "")):
            d = {"verdict": verdict, "analysis": analysis}
            self.assertEqual((glance.level(d), glance.build(d).get("level", "")), (want, want), verdict)
        self.assertEqual(glance.word({"glance": glance.stopped()}), "✗ abgebrochen")
        self.assertEqual(len({glance.SIGN[x] for x in glance.LEVELS} | {glance.WORD[x] for x in glance.LEVELS}), 8)        # auch ohne Farbe zu unterscheiden

    def test_short_answers(self):
        got = glance.build({"verdict": "TEILWEISE", "analysis": ANALYSIS, "ai": REVIEW})
        self.assertEqual(got["what"], "Der Text ap_x_desc ruft einen Befehl auf, den es nicht gibt (common/a.txt, Zeile 5). Die Mod ersetzt die Datei.")
        self.assertEqual(got["fix"], "Den Block übernehmen.")
        self.assertEqual(got["open"], ["Die drei _delayed-Texte sind leer", "Der Wert steht in Zeile 9 (falsch)", "noch eine"])
        self.assertLess(len(glance.short("Wort " * 500)), 310)

    def test_open_points_are_few_and_never_only_a_word(self):
        many = "═══ Gegenprüfung 1 (Claude) ═══\n" + "\n".join(f"- Aussage {n}: unbelegt" for n in range(9)) + "\nURTEIL: TEILWEISE\nKORRIGIERTE ANALYSE\n- alles: falsch"
        self.assertEqual(glance.build({"verdict": "TEILWEISE", "analysis": "x", "ai": many})["open"], [f"Aussage {n}" for n in range(5)])
        only = glance.build({"verdict": "UNKLAR", "analysis": "x", "ai": "═══ Gegenprüfung 1 (lokal) ═══\nKORREKTUR: Wahrscheinlich liegt es am Auslöser des Events."})
        self.assertEqual(only["open"], ["Wahrscheinlich liegt es am Auslöser des Events."])
        self.assertIn("nicht eindeutig", glance.build({"verdict": "UNKLAR", "analysis": "x"})["now"])

    def test_no_evidence_says_what_to_check(self):
        got = glance.build({"verdict": cases.NO_EVIDENCE, "ai": "### Belege fehlen\n- Es fehlt: die Zeile mit dem Auslöser\n- Als Nächstes prüfen: events/x.txt"})
        self.assertIn("die Zeile mit dem Auslöser", got["what"])
        self.assertIn("events/x.txt", got["now"])

    def test_each_point_has_its_own_colour(self):
        steps = {"done": True, "steps": [{"text": "Knopf", "state": "fertig"}, {"text": "Text", "state": "unklar"}]}
        got = glance.build({"verdict": "BESTÄTIGT", "analysis": ANALYSIS, "stages": steps})
        self.assertEqual((got["level"], [p["level"] for p in got["points"]], got["open"]), (glance.YELLOW, [glance.GREEN, glance.ORANGE], ["Text (unklar geblieben)"]))
        self.assertEqual(glance.build({"verdict": "BESTÄTIGT", "analysis": ANALYSIS, "stages": steps | {"done": False}})["points"], [])


class InTheTool(AppCase):
    def case(self, **fields):
        app = self.app
        app.new_case()
        app.txt_desc.insert("1.0", "Fehler")
        app.save_case()
        f = app.CASES / f"{app.case_id()}.json"
        d = json.loads(f.read_text(encoding="utf-8")) | fields
        d.pop("glance", None)
        f.write_text(json.dumps(d), encoding="utf-8")
        app.new_case(keep=False)
        return f

    def test_older_case_gets_the_box_and_it_is_kept(self):
        app = self.app
        f = self.case(verdict="TEILWEISE", analysis=ANALYSIS, ai=REVIEW)                      # Prüffall: war nur „unklar“
        self.assertEqual(app.glance_box.winfo_manager(), "")
        app._load_case(f)
        box = app.glance_box
        self.assertEqual((box.data["level"], box.winfo_manager()), (glance.YELLOW, "pack"))
        self.assertIn("◐  Gelb: Ursache gefunden, einzelne Punkte sind offen", box.head.cget("text"))
        said = "\n".join(str(w.cget("text")) for w in box.body.winfo_children() if isinstance(w, gui.tk.Label))
        for x in ("Was ist es?", "Was ist die Lösung?", "Was machst du jetzt?", "• Die drei _delayed-Texte sind leer"):
            self.assertIn(x, said)
        app.save_case()
        self.assertEqual(json.loads(f.read_text(encoding="utf-8"))["glance"]["level"], glance.YELLOW)
        with mock.patch.object(app.report_page, "add_newest_save"):
            app.report_page.from_bugsearch()
        self.assertNotIn("Was machst du jetzt", app.report_page.build().body())
        box.fold()
        self.assertEqual(box.body.winfo_manager(), "")
        for theme in look.THEMES:
            app.cfg["theme"] = theme
            app.apply_theme()
            self.assertEqual(box.head.cget("bg"), glance.COLOURS[glance.YELLOW][int(app.dark)])
        app.new_case()
        self.assertEqual(box.winfo_manager(), "")

    def test_same_level_in_the_list(self):
        app, page = self.app, self.app.cases_page
        ids = [self.case(verdict=v, analysis=a).stem for v, a in (("WIDERLEGT", "x"), ("BESTÄTIGT", "x"), ("", ""), (cases.NO_EVIDENCE, ""))]
        app.refresh_cases()
        page.sort_by("result")
        self.assertEqual(list(page.tree.get_children()), [ids[1], ids[3], ids[0], ids[2]])
        self.assertEqual([page.tree.set(i, "result").strip() for i in ids], ["✗ widerlegt", "✓ bestätigt", "", "? Belege fehlen"])
        self.assertEqual([page.dots.colour(i) for i in ids], [glance.COLOURS[x][int(app.dark)] if x else "" for x in (glance.RED, glance.GREEN, "", glance.ORANGE)])

    def run_ai(self, stop):
        app = self.app
        app._engines, app._abilities = (["m"], False), {}
        app.cmb_model.set("m")
        app.var_review.set(False)
        app._bug_ctx_text = precheck.HEAD
        with mock.patch.object(app, "_run_ollama", lambda *a: stop() or ANALYSIS), mock.patch.object(gui, "stellaris_running", lambda: False), mock.patch.object(app, "_ollama_unload", lambda *a: None), \
                mock.patch.object(gui.messagebox, "showerror"):
            app.analyse_bug("ollama")

            def poll():
                app.after(10, poll) if app._busy else app.quit()
            app.after(10, poll)
            app.mainloop()
            app.update()

    def test_result_error_and_earlier_result(self):
        app = self.app
        app.txt_desc.insert("1.0", "Der Text fehlt")

        def broken():
            raise RuntimeError("Ollama ist weg")
        self.run_ai(broken)
        self.assertEqual((app._glance["level"], app._glance["stopped"]), (glance.RED, True))
        self.assertIn("Ollama ist weg", app.glance_box.data["what"])
        self.run_ai(lambda: None)
        self.assertEqual(app._glance["level"], glance.YELLOW)                                 # ohne Gegenprüfung
        self.assertIn("keine Gegenprüfung", app._glance["now"])
        self.run_ai(broken)
        self.run_ai(broken)
        self.assertEqual((app._glance["level"], app._glance["now"].count("Der letzte Versuch brach ab")), (glance.YELLOW, 1))      # das Ergebnis davor gilt weiter


if __name__ == "__main__":
    unittest.main()
