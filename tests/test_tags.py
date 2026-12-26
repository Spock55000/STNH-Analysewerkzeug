"""Tags wie im Bug-Forum (tags.py). Start: python -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import bugsearch  # noqa: E402
import cases  # noqa: E402
import settings  # noqa: E402
import tags  # noqa: E402
from appcase import AppCase  # noqa: E402

LINK = "https://discord.com/channels/1/2/3"


class Suggesting(unittest.TestCase):
    def test_only_from_what_is_in_the_case(self):
        ask = lambda *a, **k: tags.suggest(list(tags.DEFAULT), *a, **k)
        for got, want in ((ask(), ["Bug", "To be Categorized"]), (ask("crash"), ["Bug", "Crash"]), (ask("text", ["events/a.txt"]), ["Bug", "Localization (Text)", "Event"]), (ask(event="STH_x.1"), ["Bug", "Event"]),
                          (ask(files=["interface/a.gui"]), ["Bug", "UI (Interface)"]), (ask(files=["common/pop_jobs/a.txt"]), ["Bug", "Economy"]), (ask(files=["common\\solar_system_initializers\\a.txt"]), ["Bug", "Generation (Map)"]),
                          (ask(files=["gfx/models/a.mesh"]), ["Bug", "3D (Models)"]), (ask(files=["gfx/interface/icons/a.dds"]), ["Bug", "2D (Icons)"]), (ask(what="localisation/german/x.yml"), ["Bug", "Localization (Text)"])):
            self.assertEqual(got, want)
        everything = ask("text", ["events/a", "interface/a.gui", "common/buildings/a", "map/a", "a.mesh", "a.dds"], "x")
        self.assertEqual((len(everything), tags.warning(everything)), (4, ""))                # mit „Open“ genau fünf

    def test_files_named_in_the_report(self):
        ask = lambda *a, **k: tags.suggest(list(tags.DEFAULT), *a, **k)[1:]
        for what, want in (("events/a.txt, line 3", "Event"), ("map/setup_scenarios/a.txt", "Generation (Map)"), ("siehe common\\buildings\\a.txt.", "Economy"), ("interface/a.gui, line 9", "UI (Interface)"),
                           ("gfx/interface/icons/a.dds", "2D (Icons)"), ("gfx/models/a.mesh", "3D (Models)"), ("Borg-Ende", "To be Categorized"), ("mein_events/a.txt", "To be Categorized")):
            self.assertEqual((ask(what=what), ask(cause=what)), ([want], [want]), what)
        self.assertEqual(ask(what="map/a.txt", cause="In events/b.txt, line 4 fehlt der Aufruf."), ["Generation (Map)", "Event"])
        full = ask(what="map/a.txt", cause="localisation/german/a.yml, events/b.txt, interface/c.gui, common/buildings/d.txt")
        self.assertEqual((full[0], len(full)), ("Generation (Map)", 3))                       # „Was / Wo“ fällt nie der Ursache zum Opfer

    def test_renamed_tags(self):
        self.assertEqual(tags.suggest(["Bug", "Localization & Text", "Neu"], "text"), ["Bug", "Localization & Text"])
        self.assertEqual(tags.suggest(["Ganz anders"], "text"), [])
        self.assertEqual(tags.names({}), list(tags.DEFAULT))
        self.assertEqual(tags.names({"tags": ["A", " ", "A", "B"]}), ["A", "B"])
        self.assertEqual(tags.parse(" Bug,  UI (Interface) ,, Open, Bug"), ["Bug", "UI (Interface)"])

    def test_discord_allows_five(self):
        self.assertEqual(tags.warning(["a"] * 4), "")
        self.assertIn("2 weniger", tags.warning(["a"] * 6))


class InTheTool(AppCase):
    def case(self, text="x", chosen=None):
        app = self.app
        app.new_case()
        app.txt_desc.insert("1.0", text)
        app.report_page.tags = chosen
        app.save_case()
        app.refresh_cases()
        return app.case_id()

    def saved(self, i):
        return json.loads((self.app.CASES / f"{i}.json").read_text(encoding="utf-8"))["bugreport"]

    def test_proposal_until_the_tester_decides(self):
        app, r = self.app, self.app.report_page
        self.case()
        app.bug_hits = [bugsearch.Hit("Event", "x.1", "", "events/a.txt", 1, 1)]
        r._set(r.txt["cause"], "interface/a.gui, line 3")
        r.preview()
        self.assertEqual(r.chosen_tags(), ["Bug", "Event", "UI (Interface)"])
        r._set(r.txt["cause"], "")
        r.preview()
        self.assertEqual((r.chosen_tags(), "(Vorschlag)" in r.lbl_tags.cget("text")), (["Bug", "Event"], True))
        app.save_case()
        self.assertNotIn("tags", self.saved(app.case_id()))                                   # ein Vorschlag steht nicht im Fall
        w = r.pick_tags()
        w.vars["Economy"].set(True)
        w.toggle("Economy", True)
        w.vars["Bug"].set(False)
        w.toggle("Bug", False)
        r.set_kind("crash")                                  # der Vorschlag wäre jetzt ein anderer
        self.assertEqual((r.chosen_tags(), self.saved(app.case_id())["tags"]), (["Event", "Economy"], ["Event", "Economy"]))
        self.assertNotIn("Vorschlag", r.lbl_tags.cget("text"))
        f = app.CASES / f"{app.case_id()}.json"
        app.new_case()
        self.assertIsNone(r.tags)
        app._load_case(f)
        self.assertEqual(r.tags, ["Event", "Economy"])

    def test_last_step_names_them(self):
        app, r = self.app, self.app.report_page
        self.case(chosen=["Bug", "UI (Interface)"])
        r.preview()
        r._step = 99
        r._update_step_label()
        self.assertIn("„Open“, „Bug“, „UI (Interface)“", r.btn_step.cget("text"))
        self.assertIn("„Open“, „Bug“, „UI (Interface)“", r.LAST)
        self.assertNotIn("UI (Interface)", r.build().body())
        app.set_language("en")
        w = r.pick_tags()
        self.assertEqual(w.vars["Event"].get(), False)
        self.assertIn("Event ", [str(b.cget("text")) for b in w.winfo_children()[0].winfo_children() if b.winfo_class() == "TCheckbutton"])      # Tags bleiben, wie sie heißen

    def test_reported_with_the_proposal(self):
        app, r = self.app, self.app.report_page
        i = self.case()
        r.var_link.set(LINK)
        r.link_entered()
        self.assertEqual((self.saved(i)["tags"], r.status), (["Bug", "To be Categorized"], "gemeldet"))
        old = self.case()
        r.set_status("gemeldet")                             # ein älterer Fall ohne Tags bleibt, wie er ist
        r.var_link.set(LINK)
        r.link_entered()
        self.assertNotIn("tags", self.saved(old))

    def test_column_filter_and_several_at_once(self):
        app, page = self.app, self.app.cases_page
        ids = [self.case("a", ["Bug", "Event"]), self.case("b", ["Bug"]), self.case("c")]
        page.fill()
        self.assertEqual([page.tree.set(i, "tags") for i in ids], ["Bug, Event", "Bug", ""])
        page.sort_by("tags")
        self.assertEqual(list(page.tree.get_children()), [ids[1], ids[0], ids[2]])            # ohne Tags am Ende
        page.cmb_tag.set("Event")
        page.fill()
        self.assertEqual(page.tree.get_children(), (ids[0],))
        page.cmb_tag.set("alle")
        page.fill()
        page.tree.selection_set(ids)                         # der letzte ist offen
        w = page.pick_tags()
        self.assertTrue(w.vars["Bug"].get() is False and w.vars["Event"].get() is False)
        w.toggle("Crash", True)
        self.assertEqual([self.saved(i)["tags"] for i in ids], [["Bug", "Crash", "Event"], ["Bug", "Crash"], ["Crash"]])
        self.assertTrue(w.vars["Crash"].get())
        w.toggle("Bug", False)
        self.assertEqual([self.saved(i)["tags"] for i in ids], [["Crash", "Event"], ["Crash"], ["Crash"]])
        app.save_case()
        self.assertEqual((self.saved(ids[2])["tags"], page.tree.selection()), (["Crash"], tuple(i for i in page.tree.get_children() if i in ids)))
        page.var_search.set("event")
        self.assertEqual(page.tree.get_children(), (ids[0],))

    def test_list_in_the_settings(self):
        app = self.app
        i = self.case(chosen=["Event"])
        w = settings.Settings(app)
        w.var_tags.set("Bug, Neuer Tag")
        w._tags()
        self.assertEqual(tags.names(app.cfg), ["Bug", "Neuer Tag"])
        self.assertIn("Event", app.report_page.pick_tags().vars)                              # vergebene bleiben sichtbar
        w.var_tags.set("")
        w._tags()
        self.assertEqual((tags.names(app.cfg), self.saved(i)["tags"]), (list(tags.DEFAULT), ["Event"]))


class Old(unittest.TestCase):
    def test_cases_without_tags(self):
        for rep, want in (({}, None), ({"tags": None}, None), ({"tags": "x"}, None), ({"tags": []}, []), ({"tags": ["a", "a", " "]}, ["a"])):
            self.assertEqual(cases.tags_of(rep), want)


if __name__ == "__main__":
    unittest.main()
