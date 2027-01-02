"""Tests für die Einstellungen. Start: python -m unittest discover tests"""
import sys
import tempfile
import unittest
from pathlib import Path
from tkinter import ttk
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import gui  # noqa: E402
import look  # noqa: E402
import outlets  # noqa: E402
import sample  # noqa: E402
import settings  # noqa: E402
from appcase import AppCase  # noqa: E402


class Folders(unittest.TestCase):
    def test_folder_is_recognised(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(settings.folder_ok(tmp))
            self.assertFalse(settings.folder_ok(tmp, "localisation"))
            (Path(tmp) / "localisation").mkdir()
            self.assertTrue(settings.folder_ok(tmp, "localisation"))
        self.assertFalse(settings.folder_ok(tmp))
        self.assertFalse(settings.folder_ok("  "))              # leer wäre sonst der Ordner des Werkzeugs

    def test_every_folder_has_a_default(self):
        self.assertEqual([key for _, key, _ in settings.FOLDERS if key not in gui.DEFAULTS], [])


class InTheTool(AppCase):
    def window(self, page=""):
        self.app.deiconify()                                                    # zu einem unsichtbaren Hauptfenster gehört auch kein sichtbares
        self.app.show_settings(page)
        w = self.app._settings
        self.app.update()
        return w

    def test_only_one_section_at_a_time_and_the_size_stays(self):
        w = self.window("general")
        size = w.winfo_width(), w.winfo_height()
        for i, key in enumerate(settings.PAGES):
            w.nav.selection_clear(0, "end")
            w.nav.selection_set(i)
            w.nav.event_generate("<<ListboxSelect>>")
            self.app.update()
            self.assertEqual([k for k, p in w.pages.items() if p.winfo_manager()], [key])
            self.assertEqual((w.winfo_width(), w.winfo_height()), size, key)
        w.close()
        self.assertEqual(gui.load_config()["settings_page"], "about")
        self.assertEqual(self.window().now, "about")                            # beim nächsten Mal wieder dort

    def test_only_what_is_looked_at_gets_built(self):
        self.addCleanup(outlets.start, {})
        self.window("general").close()                                          # das erste Mal misst alle Bereiche
        w = self.window("cases")
        self.assertEqual(list(w.pages), ["cases"])
        size = w.winfo_width(), w.winfo_height()
        for key in settings.PAGES:
            w.open(key)
            self.app.update()
            self.assertEqual((w.winfo_width(), w.winfo_height()), size, key)
        self.assertEqual(set(w.pages), set(settings.PAGES))
        w.close()
        w = self.window("general")
        w.var_after.set(True)
        self.app.set_theme("light")                                             # auch was noch nicht gebaut ist, stört dabei nicht
        self.app.use_discord(False)
        self.app.set_option("ask_costs", True)
        w.open("cases")
        self.assertFalse(w.var_discord.get())
        w.close()

    def test_a_typed_folder_counts_when_the_window_closes(self):
        self.window("general").close()
        w = self.window("folders")
        w.rows["log_dir"][0].set(str(Path(self.app.cfg["mod_root"])))
        w.close()
        self.assertEqual(self.app.cfg["log_dir"], self.app.cfg["mod_root"])

    def test_nothing_is_cut_off(self):
        for form, code in ((look.ROUND, "de"), (look.CLASSIC, "fi"), (look.SQUARE, "en")):
            self.app.set_theme(form=form)
            self.app.set_language(code)
            w = self.window()
            for key in settings.PAGES:
                w.open(key)
                self.app.update()
                bad = [str(x) for x in self.app._widgets(w.pages[key]) if x.winfo_viewable() and not isinstance(x, ttk.Entry) and x is not w.mods.tree      # die Tabelle hat ihren eigenen Rollbalken
                       and (x.winfo_width() < x.winfo_reqwidth() - 2 or x.winfo_height() < x.winfo_reqheight() - 2)]
                self.assertEqual(bad, [], (form, code, key))
        self.app.set_language("de")

    def test_every_option_of_before_is_still_there(self):
        w = self.window()
        for name in ("picker", "btn_looks", "btn_icons", "btn_link", "cmb_edition", "var_look", "var_costs", "var_after", "var_spell", "var_tags", "cmb_archive"):
            self.assertTrue(hasattr(w, name), name)
        self.assertEqual(set(w.rows), {key for _, key, _ in settings.FOLDERS})
        texts = [str(x.cget("text")) for x in self.app._widgets(w) if isinstance(x, ttk.Button)]
        for name in ("Problem melden", "Debug-Ordner aufräumen", "Gleiche Spielstände", "was ist neu"):
            self.assertTrue(any(name in t for t in texts), name)
        w.var_after.set(False)
        w.close()

    def test_colours_and_forms_are_pictures_to_click(self):
        w = self.window("look")
        app, buttons = self.app, w.btn_looks
        self.assertEqual(set(buttons), {("theme", t) for t in look.THEMES} | {("form", f) for f in look.FORMS})
        pictures = {k: str(b.cget("image")[0]) for k, b in buttons.items()}
        self.assertEqual((len(set(pictures.values())), all(int(app.tk.call("image", "width", x)) > 100 for x in pictures.values())), (len(buttons), True))
        with mock.patch.object(sample, "draw", wraps=sample.draw) as drawn:
            buttons["form", look.SQUARE].invoke()
            self.assertEqual(drawn.call_count, len(look.THEMES))                # nur die Farben sehen jetzt anders aus
            buttons["theme", "contrast"].focus_force()
            app.update()
            buttons["theme", "contrast"].event_generate("<space>")              # mit Tab und Leertaste
            buttons["theme", "contrast"].event_generate("<KeyRelease-space>")
            app.update()
            self.assertEqual(drawn.call_count, len(look.THEMES) + len(look.FORMS))
            w.relabel()
            self.assertEqual(drawn.call_count, len(look.THEMES) + len(look.FORMS))
        saved = gui.load_config()
        self.assertEqual((saved["theme"], saved["form"]), ("contrast", look.SQUARE))
        self.assertEqual([k for k, b in buttons.items() if str(b.cget("style")) == "Pick.TButton"], [("theme", "contrast"), ("form", look.SQUARE)])
        w.close()
        again = self.window("look")
        self.assertEqual({k: str(b.cget("image")[0]) for k, b in again.btn_looks.items()}, pictures)      # dieselben Bilder, keine neuen
        again.close()

    def test_back_to_the_first_look_and_nothing_else(self):
        app = self.app
        app.cfg |= {"zoom": 80, "windows": {"main": {"geometry": "900x700+10+10"}}, "testplan_window": "600x700+1+1", "tags": ["Meins"], "tables": {"cases": {"width": {"title": 90}}}}
        app.set_theme("contrast", look.SQUARE)
        app.set_icon("ring")
        w, places_ = self.window("look"), app.cfg["windows"]
        before = {k: v for k, v in app.cfg.items() if k not in ("theme", "form", "icon", "zoom", "windows", "testplan_window", settings.Settings.NEED)}
        w.btn_reset.invoke()                                                    # die Rückfrage im Test sagt Nein
        self.assertEqual((app.cfg["theme"], len(self.dialogs)), ("contrast", 1))
        with mock.patch.object(settings.messagebox, "askyesno", return_value=True):
            w.btn_reset.invoke()
        self.assertEqual(((app.cfg["theme"], app.cfg["form"]), app.cfg["icon"]), (look.FIRST, gui.DEFAULTS["icon"]))
        self.assertEqual({k: v for k, v in app.cfg.items() if k in before}, before)
        self.assertEqual((places_, app.cfg["windows"] is places_, "testplan_window" in app.cfg, "zoom" in app.cfg), ({}, True, False, False))
        saved = gui.load_config()
        self.assertEqual((saved["zoom"], saved["tags"]), (100, ["Meins"]))
        w.close()

    def test_missing_folder_shows_in_the_list_and_what_was_typed_counts(self):
        w = self.window("folders")
        self.assertIn("⚠", w.nav.get(list(settings.PAGES).index("folders")))    # die Ordner der Tests gibt es nicht alle
        for var, _, sub in w.rows.values():
            d = self.app.CASES.parent / f"gut_{len(sub)}" / (sub or "x")
            d.mkdir(parents=True, exist_ok=True)
            var.set(str(d.parent))
        w.open("ai")                                                            # Verlassen übernimmt das Getippte
        self.assertNotIn("⚠", w.nav.get(list(settings.PAGES).index("folders")))
        self.assertEqual(self.app.cfg["log_dir"], w.rows["log_dir"][0].get())
        w.close()

    def test_click_on_the_mod_folder_opens_the_right_section(self):
        self.app.lbl_mod.event_generate("<Button-1>")
        self.assertEqual(self.app._settings.now, "folders")
        self.app._settings.close()


if __name__ == "__main__":
    unittest.main()
