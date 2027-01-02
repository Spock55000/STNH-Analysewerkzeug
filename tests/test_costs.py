"""Rückfrage vor Claude und Meldung bei leerem Kontingent (costs.py). Start: python -m unittest discover tests"""
import json
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import costs  # noqa: E402
import gui  # noqa: E402
import precheck  # noqa: E402
import setupwin  # noqa: E402
from appcase import AppCase  # noqa: E402

CAUSE = "### Ursache\nZeile 1 in common/a.txt\n### Lösung\nx\n### Discord (English)\nEnglish"
EMPTY = "You've hit your session limit · resets 3:45pm"


class Message(unittest.TestCase):
    def test_used_up_with_time(self):
        for said, want in ((EMPTY, "ab 15:45 Uhr."), ("You’ve hit your weekly limit · resets Mon 12:00am", "ab Montag um 00:00 Uhr."),
                           ("You've hit your Opus limit · resets 12pm (Europe/Berlin)", "ab 12:00 Uhr. (Europe/Berlin)"), ("spend limit reached · resets Dec 1", "ab 1.12."),
                           ("Weekly limit reached ∙ resets Oct 5 at 2pm", "ab 5.10. um 14:00 Uhr.")):
            with self.subTest(said):
                self.assertIn("Weiter geht es " + want, costs.used_up(said))
        stamp = int(time.mktime((2026, 12, 24, 23, 0, 0, 0, 0, -1)))
        self.assertIn("ab 24.12. um 23:00 Uhr.", costs.used_up(f"Claude AI usage limit reached|{stamp}"))

    def test_when_it_goes_on(self):
        at = lambda *t: time.mktime((*t, 0, 0, 0, -1))
        now = at(2026, 12, 25, 2, 30)                                                         # ein Freitag
        for said, want, line in (("resets 5am", at(2026, 12, 25, 5, 0), "weiter ab 05:00 Uhr"), ("resets 1am (Europe/Berlin)", at(2026, 12, 26, 1, 0), "weiter ab 01:00 Uhr"),
                                 ("resets 2:28am", at(2026, 12, 25, 2, 28), "weiter ab 02:28 Uhr"), ("resets Mon 12:00am", at(2026, 12, 28, 0, 0), "weiter ab Montag um 00:00 Uhr"),
                                 ("resets Fri 1am", at(2027, 1, 1, 1, 0), "weiter ab Freitag um 01:00 Uhr"), ("resets Jan 2 at 2pm", at(2027, 1, 2, 14, 0), "weiter ab 2.1. um 14:00 Uhr"),
                                 ("resets Jan 2", None, "weiter ab 2.1."), ("", None, "Wann es weitergeht, sagt Claude Code nicht")):
            with self.subTest(said):
                msg = costs.used_up("You've hit your session limit · " + said)
                self.assertEqual(costs.resume_at(msg, now), want)
                self.assertTrue(costs.waiting(5, msg).endswith(line), costs.waiting(5, msg))
        self.assertTrue(costs.waiting(5, msg).startswith("5 Entwürfe warten auf Claude"))
        self.assertTrue(costs.waiting(1, msg).startswith("1 Entwurf wartet auf Claude"))

    def test_no_time_is_never_guessed(self):
        for said in ("Credit balance is too low", "You've hit your monthly spend limit · raise it at https://claude.ai/settings/usage"):
            with self.subTest(said):
                got = costs.used_up(said)
                self.assertIn("sagt Claude Code nicht", got)
                self.assertNotIn("Weiter geht es", got)
                self.assertIn(said, got)

    def test_other_errors_stay_what_they_are(self):
        for said in ("", "API Error: Server is temporarily limiting requests (not your usage limit)", "API Error: Request rejected (429) · this may be a temporary capacity issue.",
                     "API Error: Repeated 529 Overloaded errors.", "Invalid API key · Please run /login"):
            self.assertEqual(costs.used_up(said), "")


class Asking(AppCase):
    def setUp(self):
        super().setUp()
        app = self.app
        app._engines, app._abilities = (["m"], True), {}
        app.cfg["ask_costs"] = True
        app.cmb_model.set("m")
        self.claude, self.local, self.windows = [], [], []
        self.says = {"claude": lambda p: CAUSE, "local": lambda p: "URTEIL: UNKLAR" if "strenger, skeptischer Gutachter" in p else CAUSE}
        for target, name, value in ((app, "_run_ollama", lambda p, *a: self.local.append(p) or self.reply("local", p)), (app, "_run_claude", lambda p, *a: self.claude.append(p) or self.reply("claude", p)),
                                    (app, "_ollama_unload", lambda *a: None), (gui, "find_claude", lambda: ["claude"]), (gui, "stellaris_running", lambda: False),
                                    (gui.messagebox, "showwarning", lambda t, m, **k: self.windows.append(m)), (gui.messagebox, "showerror", lambda t, m, **k: self.windows.append(m))):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        app.txt_desc.insert("1.0", "foo_bar_x hat den falschen Namen")
        app._bug_ctx_text = f"{precheck.HEAD}\n## Skript\ncommon/a.txt Zeile 1"
        self.asked = []

    def reply(self, who, prompt):
        got = self.says[who](prompt)
        if isinstance(got, Exception):
            raise got
        return got

    def run_it(self, start, yes=True, never=False):
        """Startet und beantwortet jede Rückfrage."""
        app, end = self.app, time.time() + 20

        def poll():
            for w in app.windows():                          # auch eine, die zu den Einstellungen gehört
                if isinstance(w, costs.Question) and w.winfo_exists():
                    self.asked.append(str(w.winfo_children()[0].winfo_children()[0].cget("text")))
                    w.var_never.set(never)
                    w.answer(yes)
            if started and not app._busy or time.time() > end:
                app.quit()
            else:
                app.after(10, poll)
        started = []
        app.after(10, poll)
        app.after(1, lambda: (start(), started.append(1)))
        app.mainloop()
        self.assertFalse(app._busy, "nicht fertig geworden")

    def choose(self, reviewer, on=True):
        self.app.var_review.set(on)
        self.app.cmb_reviewer.current(self.app.REVIEWERS.index(reviewer))

    def test_claude_only_after_yes(self):
        self.choose("lokal", False)
        self.run_it(lambda: self.app.analyse_bug("claude"), yes=False)
        self.assertEqual((len(self.asked), self.claude, self.app._last_bug_analysis), (1, [], ""))
        self.assertIn("nicht gefragt", self.app.var_info.get())
        self.run_it(lambda: self.app.analyse_bug("claude"))
        self.assertEqual((len(self.asked), len(self.claude), self.app._last_bug_analysis), (2, 1, CAUSE))

    def paste(self, text, review="", yes=True):
        self.run_it(lambda: self.app.analyse_bug("paste", review=review, pasted=("ChatGPT", text)), yes=yes)

    def test_pasted_answer_is_kept_and_checked_without_ai(self):
        app = self.app
        self.choose("Claude")                                                                 # gilt hier nicht: gefragt wird nur auf Wunsch
        app.txt_bug_ai.insert("1.0", "alte Analyse von früher")
        self.paste("Ursache\nfoo_bar_x steht in common/erfunden.txt\nLösung\nx\nDiscord (English)\nHello")
        self.assertEqual((self.claude, self.local, self.asked), ([], [], []))
        self.assertIn("common/erfunden.txt", " ".join(app._claims))
        de = app.txt_bug_de.get("1.0", "end")
        self.assertIn("Eingefügte Antwort von ChatGPT", de)
        self.assertIn("nicht belegt", de)
        self.assertEqual(app.txt_bug_en.get("1.0", "end").strip(), "Hello")
        self.assertEqual([(x["by"], x["model"]) for x in app._answers], [("früher", ""), ("ChatGPT", "eingefügt")])
        self.run_it(lambda: app.analyse_bug("ollama", review=""))
        self.assertEqual([x["by"] for x in app._answers], ["früher", "ChatGPT", "lokal"])     # jede KI behält ihre letzte Antwort
        saved = json.loads((app.CASES / f"{app.case_id()}.json").read_text(encoding="utf-8"))
        self.assertEqual(len(saved["answers"]), 3)

    def test_pasted_answer_without_headings(self):
        self.paste("Das liegt bestimmt an foo_bar_x und sonst nichts.")
        self.assertIn("Überschriften fehlen", self.app.txt_bug_de.get("1.0", "end"))
        self.assertIn("bestimmt an foo_bar_x", self.app.txt_bug_ai.get("1.0", "end"))

    def test_pasted_answer_checked_on_request(self):
        self.says["local"] = lambda p: "URTEIL: TEILWEISE"
        self.paste(CAUSE, "lokal")
        self.assertEqual((len(self.local), self.claude, self.app._verdict), (1, [], "TEILWEISE"))      # niemand überarbeitet eine fremde Antwort
        self.assertIn("ChatGPT", self.local[0])
        self.says["claude"] = lambda p: "URTEIL: BESTÄTIGT"
        self.paste(CAUSE, "Claude", yes=False)
        self.assertEqual((self.claude, len(self.asked)), ([], 1))
        self.assertIn("nicht gegengeprüft", self.app.txt_bug_de.get("1.0", "end"))             # der Text ist trotzdem da
        self.paste(CAUSE, "Claude")
        self.assertEqual((len(self.claude), len(self.asked)), (1, 2))

    def test_window_for_a_pasted_answer(self):
        app = self.app
        win = app.paste_answer()
        self.assertEqual(str(win.btn.cget("state")), "disabled")
        win.txt.insert("1.0", CAUSE)
        win.look()
        self.assertEqual(str(win.btn.cget("state")), "normal")
        win.close()                                                                           # die Rückfrage im Test sagt Nein
        self.assertTrue(win.winfo_exists())
        win.keep()
        win.destroy()
        win = app.paste_answer()
        self.assertEqual(win.text, CAUSE.strip())                                             # auch nach einem Neustart
        win.var_who.set("")
        win.var_name.set("Mistral")
        self.run_it(win.take)
        self.assertFalse(win.winfo_exists())
        self.assertEqual((app._answers[-1]["by"], app.cfg["paste_draft"]), ("Mistral", {}))
        shown = gui.paste_box.Answers(app, app._answers, "x")
        self.assertIn(CAUSE.strip()[:20], shown.txt.get("1.0", "end"))
        shown.destroy()

    def test_prompt_for_the_browser(self):
        app, got = self.app, []
        with mock.patch.object(app, "copy_prompt", got.append):
            app.analyse_bug("copy")
            app.analyse_bug("browser")
        self.assertIn("Read/Grep/Glob", got[0])
        for word in ("Read", "Grep", "Glob"):
            self.assertNotIn(word, got[1])
        self.assertIn("nur die unten gezeigten Ausschnitte", got[1])

    def test_follow_up_question_and_localisation(self):
        app = self.app
        app.txt_ask.insert("1.0", "Warum?")
        self.run_it(app.ask_claude, yes=False)
        self.assertEqual((self.claude, app.txt_ask.get("1.0", "end").strip(), app._follow), ([], "Warum?", False))
        self.run_it(app.ask_claude)
        self.assertEqual((len(self.claude), app.txt_ask.get("1.0", "end").strip()), (1, ""))
        with mock.patch.object(app, "selected", lambda: [mock.Mock(key="k")]), mock.patch.object(gui, "build_loc_prompt", lambda *a: "x"), \
                mock.patch.object(gui, "build_context", lambda *a: {}):
            self.run_it(lambda: app.analyse_loc("claude"), yes=False)
        self.assertEqual((len(self.claude), len(self.asked)), (1, 3))

    def test_local_never_asks(self):
        self.choose("lokal")
        self.run_it(lambda: self.app.analyse_bug("ollama"))
        self.assertEqual((self.asked, self.claude), ([], []))
        self.assertTrue(self.local)

    def test_reviewer_claude_says_how_many(self):
        self.choose("Claude")
        self.says["claude"] = lambda p: "URTEIL: BESTÄTIGT"
        self.run_it(lambda: self.app.analyse_bug("ollama"))
        self.assertEqual((len(self.asked), len(self.claude), self.app._verdict), (1, 1, "BESTÄTIGT"))
        self.run_it(lambda: self.app.analyse_bug("claude"))
        self.assertRegex(self.asked[1], r"höchstens 2 Anfragen")

    def test_local_check_sees_what_claude_read(self):
        app = self.app
        self.choose("lokal")
        (Path(app.var_mod.get()) / "common").mkdir(exist_ok=True)
        (Path(app.var_mod.get()) / "common" / "zz.txt").write_text("nur_hier_x = 1\n", encoding="utf-8")
        self.says["claude"] = lambda p: "### Ursache\nnur_hier_x, common/zz.txt Zeile 1, dazu common/zz.txt Zeile 99\n### Lösung\nx"
        self.says["local"] = lambda p: "URTEIL: BESTÄTIGT"
        self.run_it(lambda: app.analyse_bug("claude"))
        self.assertIn("1 | nur_hier_x = 1", self.local[-1])
        self.assertNotIn("nur_hier_x = 1", self.claude[-1])                                   # Claude liest selbst
        self.assertIn("gibt es Zeile 99 nicht", app.txt_bug_ai.get("1.0", "end"))
        self.assertEqual(app._verdict, "TEILWEISE")          # abgenickt, obwohl eine Stelle nicht stimmt
        self.assertTrue(any("Zeile 99" in x for x in app._glance["open"]))

    def test_automatic_asks_when_it_hands_over(self):
        self.choose("automatisch")
        self.says["claude"] = lambda p: "URTEIL: BESTÄTIGT"
        self.run_it(lambda: self.app.analyse_bug("ollama"), yes=False)
        self.assertEqual((len(self.asked), self.claude, self.app._last_bug_analysis), (1, [], CAUSE))          # das lokale Ergebnis bleibt
        self.assertIn("nicht eindeutig", self.asked[0])
        self.assertIn("Claude wurde nicht gefragt", self.app.txt_bug_de.get("1.0", "end"))
        self.run_it(lambda: self.app.analyse_bug("ollama"))
        self.assertEqual((len(self.asked), len(self.claude), self.app._verdict), (2, 1, "BESTÄTIGT"))

    def test_model_that_cannot_look_says_so(self):
        app = self.app
        app._abilities = {"m": {"completion"}}
        app._set_text(app.txt_desc, "foo_bar_x wird nie ausgelöst")      # kein Textfehler, sonst reichte die lokale Prüfung
        self.choose("automatisch")
        self.says["claude"] = self.says["local"] = lambda p: "URTEIL: BESTÄTIGT" if "strenger, skeptischer Gutachter" in p else CAUSE
        self.run_it(lambda: app.analyse_bug("ollama"))
        self.assertIn("kann nicht selbst in den Dateien nachsehen", self.asked[0])
        for text in (app.txt_bug_ai.get("1.0", "end"), app.txt_bug_de.get("1.0", "end")):
            self.assertIn("Darum geht der Fall danach an Claude", text)
        self.assertIn("Modell m kann nicht selbst", app.ai_line())
        app._abilities = {"m": {"completion", "tools"}}
        self.assertEqual(app.blind(), "")
        app._abilities = {}
        self.assertEqual(app.blind(), "")                    # noch nicht bekannt: nichts behaupten
        self.choose("lokal")
        app._abilities = {"m": {"completion"}}
        self.run_it(lambda: app.analyse_bug("ollama"))
        self.assertIn("kennt nur die Fundstellen", app.txt_bug_de.get("1.0", "end"))
        self.assertNotIn("Darum geht", app.txt_bug_de.get("1.0", "end"))

    def test_never_ask_again(self):
        self.choose("lokal", False)
        self.app.show_settings()
        self.run_it(lambda: self.app.analyse_bug("claude"), never=True)
        self.assertEqual((self.app.cfg["ask_costs"], self.app._settings.var_costs.get()), (False, False))
        self.run_it(lambda: self.app.analyse_bug("claude"))
        self.assertEqual((len(self.asked), len(self.claude)), (1, 2))

    def test_no_with_the_box_ticked_keeps_asking(self):
        self.choose("lokal", False)
        self.run_it(lambda: self.app.analyse_bug("claude"), yes=False, never=True)
        self.assertTrue(self.app.cfg["ask_costs"])

    # ---------- ohne lokale KI ----------
    def test_claude_alone_with_a_local_checker(self):
        """Bis 1.55 ging Claudes fertige, bezahlte Antwort verloren, wenn der eingestellte lokale Prüfer fehlte."""
        app = self.app
        for models in ([], ["m"]):                           # gar kein Modell, oder Ollama fällt mittendrin aus
            with self.subTest(models):
                app._engines, app._last_bug_analysis = (models, True), ""
                self.choose("lokal")
                self.says["local"] = lambda p: OSError("Verbindung verweigert")
                self.run_it(lambda: app.analyse_bug("claude"))
                self.assertEqual((app._last_bug_analysis, app._verdict, app._result, self.windows), (CAUSE, "", "Claude", []))
                self.assertIn("Ohne Gegenprüfung", app.txt_bug_de.get("1.0", "end"))
        self.assertEqual(len(self.claude), 2)

    def test_local_button_without_a_model_explains_itself(self):
        self.app._engines, said = ([], True), []
        with mock.patch.object(setupwin, "show", lambda app, step, why: said.append((step, why))):
            self.app.analyse_bug("ollama")
        self.assertEqual(said[0][0], "ollama")               # die Einrichtung geht beim passenden Schritt auf und sagt, was fehlt
        self.assertIn("fehlt die lokale KI", said[0][1])
        self.assertFalse(self.app._busy)

    def test_picture_goes_to_claude_only_after_yes(self):
        app = self.app
        app._engines, pic = (["m"], True), app.CASES.parent / "bild.png"
        pic.write_bytes(b"png")
        with mock.patch.object(app, "read_image", side_effect=AssertionError):
            app.set_image(pic)                               # nie von selbst
        self.assertIn("gibt das Bild an Claude", app.var_info.get())
        self.says["claude"] = lambda p: "EVENT-ID: STH_x.1\nTITEL: Leer"
        self.run_it(app.read_image, yes=False)
        self.assertEqual(self.claude, [])
        self.run_it(app.read_image)
        self.assertIn("bild.png", self.claude[0])
        self.assertIn("STH_x.1", app.txt_desc.get("1.0", "end"))
        self.assertEqual(app.txt_bug_ai.get("1.0", "end").strip(), "")

    # ---------- Kontingent leer ----------
    def test_question_stays_when_used_up(self):
        app = self.app
        self.says["claude"] = lambda p: costs.UsedUp(costs.used_up(EMPTY))
        app.txt_ask.insert("1.0", "Warum?")
        self.run_it(app.ask_claude)
        self.assertEqual(app.txt_ask.get("1.0", "end").strip(), "Warum?")
        self.assertIn("ab 15:45 Uhr", self.windows[0])
        self.assertIn("ab 15:45 Uhr", app.var_info.get())
        self.assertNotIn("fehlgeschlagen", self.windows[0])

    def test_finished_local_analysis_survives(self):
        for reviewer in ("Claude", "automatisch"):
            with self.subTest(reviewer):
                self.choose(reviewer)
                self.says["claude"] = lambda p: costs.UsedUp(costs.used_up(EMPTY))
                self.run_it(lambda: self.app.analyse_bug("ollama"))
                self.assertEqual((self.app._last_bug_analysis, self.windows), (CAUSE, []))
                self.assertIn("ab 15:45 Uhr", self.app.txt_bug_de.get("1.0", "end"))
                self.assertNotEqual(self.app._verdict, "BESTÄTIGT")

    def test_message_of_claude_code_is_recognised(self):
        app = self.app
        real = type(app)._run_claude

        class Proc:
            returncode = 1
            def __init__(self, *a, **k): pass
            def communicate(self, *a, **k): return json.dumps({"is_error": True, "result": EMPTY}), ""
        with mock.patch.object(gui.subprocess, "Popen", Proc), mock.patch.object(gui.guard, "_told", lambda cmd: ""):
            app._ai_case, app._hard = "", False
            with self.assertRaises(costs.UsedUp):
                real(app, "x", Path("."), None)


if __name__ == "__main__":
    unittest.main()
