"""Wirtschaft je Reich (economy.py, economywin.py). Alle Spielstände sind nachgebaut. Start: python -m unittest discover tests"""
import json
import os
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import economy as e  # noqa: E402
import economywin  # noqa: E402
import savekeeper  # noqa: E402
from appcase import AppCase  # noqa: E402

COST = {"energy": 1.0, "minerals": 1.0, "alloys": 4.0}


def rows(d, tabs):
    t = "\t" * tabs
    return "".join(f"\n{t}{k}={v}" for k, v in d.items())


def realm(i, name, alloys=100, stock=500, fleet=40, loyalty=None, tax=None, got=None):
    posts = lambda d: "".join(f"\n\t\t\t\t\t{k}=\n\t\t\t\t\t{{{rows(v, 6)}\n\t\t\t\t\t}}" for k, v in d.items())
    income = {"planet_metallurgists": {"alloys": alloys, "energy": 100}} | ({"subject_tax": got} if got else {})
    return f"""
	{i}=
	{{
		name=
		{{
			key="{name}"
		}}
		military_power=1234.5
		fleet_size={fleet}
		used_naval_capacity={fleet}{'' if loyalty is None else f'''
		loyalty={loyalty}'''}
		budget=
		{{
			last_month=
			{{
				income=
				{{{posts(income)}
				}}
				expenses=
				{{{posts({"ships": {"energy": 5}} | ({"subject_tax": tax[0], "planet_overlord_traders": tax[1]} if tax else {}))}
				}}
			}}
		}}
		modules=
		{{
			standard_economy_module=
			{{
				resources=
				{{
					alloys={stock}
					physics_research=90000
				}}
			}}
		}}
	}}"""


def save(path, date, realms, star=5, deal=True, at=None):
    text = f"""version="Test"
date="{date}"
player=
{{
	{{
		name="Geheimer Spielername"
		country=0
	}}
	{{
		name="Noch einer"
		country=3
	}}
}}
galactic_object=
{{
	1=
	{{
		coordinate=
		{{
			x={star}
			y=2
		}}
	}}
}}
country=
{{{''.join(realms)}
}}
agreements=
{{
	agreements=
	{{
		0=
		{{
			owner=3
			target=7
			date_added="2150.01.01"
			term_data=
			{{
				agreement_preset="preset_vassal"
			}}
		}}
		1=
		{{
			owner=8
			target=9
			term_data=
			{{
				agreement_preset="preset_vassal"
			}}
		}}
	}}
}}
trade_deal=
{{{'''
	0=
	{
		first=
		{
			country=0
			recipient=3
			monthly_resources=
			{
				energy=10
			}
		}
		second=
		{
			country=3
			recipient=0
			monthly_resources=
			{
				alloys=50
			}
		}
		length=30
		date="2155.01.01"
	}''' if deal else ''}
}}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("gamestate", text)
    if at:
        os.utime(path, (at, at))
    return path


def world(stock=500, fleet=40, loyalty=-100):
    return [realm(0, "United_Earth", stock=stock, fleet=fleet), realm(3, "EMPIRE_DESIGN_CardassianUnion", got={"energy": 30}), realm(7, "Bajor", loyalty=loyalty, tax=({"energy": 20}, {"energy": 10})), realm(8, "Fremd"), realm(9, "Egal")]


class Case(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = Path(d.name)

    def line(self, *worlds):
        return [e.read(save(self.dir / f"{n}.sav", date, w, at=1_700_000_000 + 1000 * n)) for n, (date, w) in enumerate(worlds)]


class Reading(Case):
    def test_only_players_and_their_subjects(self):
        p, = self.line(("2160.07.01", world()))
        self.assertEqual({i: (r.name, r.player) for i, r in p.realms.items()}, {"0": ("United_Earth", True), "3": ("Cardassian Union", True), "7": ("Bajor", False)})
        self.assertEqual(p.bonds, [e.Bond("3", "7", "vassal", "2150.01.01")])
        self.assertEqual(p.deals, [e.Deal("0", "3", (("energy", 10.0),), (("alloys", 50.0),), "2155.01.01", "30")])
        r = p.realms
        self.assertEqual((r["0"].fleet, r["0"].military, r["0"].income("alloys"), r["0"].stock["alloys"]), (40, 1234.5, 100, 500))
        self.assertEqual((r["3"].gets, r["7"].pays, r["7"].loyalty, r["7"].share), ({"energy": 30}, {"energy": 30}, -100, (.3, "energy")))
        self.assertNotIn("Geheimer", repr(p))

    def test_broken_files(self):
        bad = self.dir / "x.sav"
        bad.write_bytes(b"kein zip")
        for f in (bad, self.dir / "fehlt.sav", save(self.dir / "leer.sav", "2160.01.01", [])):
            with self.assertRaises(ValueError):
                e.read(f)

    def test_reloading_an_old_save_starts_a_new_branch(self):
        line = self.line(*((d, world()) for d in ("2150.01.01", "2155.01.01", "2152.01.01", "2153.01.01", "2154.01.01")))
        got, other, foreign = e.branch(line)
        self.assertEqual(([p.date for p in got], other, foreign), (["2150.01.01", "2152.01.01", "2153.01.01", "2154.01.01"], 1, 0))
        line.append(e.read(save(self.dir / "fremd.sav", "2149.01.01", world(), star=99, at=1_600_000_000)))
        self.assertEqual(e.branch(line)[1:], (1, 1))
        self.assertEqual(e.branch([]), ([], 0, 0))

    def test_prices_the_mod_wins(self):
        for root, price in (("spiel", 100), ("mod", 50)):
            f = self.dir / root / "common" / "strategic_resources" / "a.txt"
            f.parent.mkdir(parents=True)
            f.write_text(f"energy = {{ market_amount = 10 market_price = {price} }} # alt\nsr_x = {{ tradable = no }}", encoding="utf-8")
        self.assertEqual(e.prices(self.dir / "spiel", self.dir / "mod", "", None), {"energy": 5})

    def test_a_copy_and_its_original_count_once(self):
        store = savekeeper.Store(self.dir / "kopien")
        at = time.mktime((2027, 1, 2, 13, 3, 25, 0, 0, -1))
        a = save(self.dir / "saves" / "partie_1" / "autosave.sav", "2160.01.01", world(), at=at)
        copy = store.folder / "partie_1" / "2027-01-02_13-03-25__autosave.sav"
        copy.parent.mkdir(parents=True)
        copy.write_bytes(a.read_bytes())
        old = copy.with_name("2027-01-02_12-00-00__autosave.sav")
        old.write_bytes(a.read_bytes())
        self.assertEqual(e.plays(self.dir / "saves", store), {"partie_1": [old, a]})
        self.assertEqual(e.stamp(copy), at)


class Hints(Case):
    def found(self, *worlds):
        return [(h.kind, h.realm, h.since, h.until) for h in e.hints(self.line(*worlds), COST)]

    def test_a_jump_in_the_stock(self):
        calm = self.found(("2160.01.01", world(loyalty=0)), ("2160.07.01", world(stock=1100, loyalty=0)))
        self.assertEqual([h[0] for h in calm], [e.DEAL])                                       # 600 in sechs Monaten bei 100 im Monat
        self.assertIn((e.STOCK, "0", "2160.01.01", "2160.07.01"), self.found(("2160.01.01", world()), ("2160.07.01", world(stock=5000))))
        self.assertIn((e.STOCK, "0", "2160.01.01", "2160.01.01"), self.found(("2160.01.01", world()), ("2160.01.01", world(stock=1100))))
        self.assertNotIn(e.STOCK, [h[0] for h in self.found(("2160.01.01", world()), ("2170.01.01", world(stock=90000)))])     # zu lange dazwischen

    def test_a_fleet_that_doubles(self):
        self.assertIn((e.FLEET, "0", "2160.01.01", "2161.01.01"), self.found(("2160.01.01", world()), ("2161.01.01", world(fleet=120))))
        self.assertNotIn(e.FLEET, [h[0] for h in self.found(("2160.01.01", world()), ("2161.01.01", world(fleet=80)))])

    def test_deal_and_taxes_once_with_their_span(self):
        line = self.line(("2160.01.01", world()), ("2161.01.01", world()))
        deal, tax = e.hints(line, COST)
        self.assertEqual(deal, e.Hint(e.DEAL, "0", "2160.01.01", "2161.01.01", "Bekommt im Monat 50 Legierungen und gibt 10 Energie. Nach Marktpreisen 200 gegen 10."))
        self.assertEqual(tax, e.Hint(e.TAXED, "3", "2160.01.01", "2161.01.01", "Bajor gibt 30 % seiner Einnahmen an Energie ab, Loyalität -100."))
        self.assertEqual([h.kind for h in e.hints(line, {"energy": 1})], [e.TAXED])            # ohne Preis kein Hinweis
        self.assertEqual(set(e.HARMLESS), {e.STOCK, e.FLEET, e.DEAL, e.TAXED})

    def test_every_word_has_a_translation(self):
        table = json.loads((Path(e.__file__).parent / "sprachen.json").read_text(encoding="utf-8"))
        self.assertEqual([w for w in (*e.NAMES.values(), *e.CURVES, *e.HARMLESS, *e.HARMLESS.values()) if w not in table], [])


class InTheTool(AppCase):
    def setUp(self):
        super().setUp()
        self.app.app_dir = self.dir = Path(self.app.CASES).parent
        self.app.cfg["save_root"] = str(self.dir / "saves")
        for n, (date, w) in enumerate((("2160.01.01", world()), ("2160.07.01", world(stock=5000)), ("2161.01.01", world(fleet=200)))):
            save(self.dir / "saves" / "partie_1" / f"{date}.sav", date, w, at=1_700_000_000 + 1000 * n)
        self.playing = False
        p = mock.patch.object(economywin.winhelp, "running", lambda name: self.playing)
        p.start()
        self.addCleanup(p.stop)
        p = mock.patch.object(economywin.eco, "prices", lambda *roots: COST)
        p.start()
        self.addCleanup(p.stop)
        self.w = self.app.show_economy()
        self.app.update()

    def go(self):
        self.w.btn.invoke()
        end = time.time() + 20
        while self.w.busy and time.time() < end:
            self.app.update()
            time.sleep(.01)
        self.app.update()
        self.assertFalse(self.w.busy)

    def test_curves_hints_and_tables(self):
        w = self.w
        self.assertIs(self.app.show_economy(), w)
        self.go()
        self.assertIn("3 Spielstände, 2160.01.01 bis 2161.01.01.", w.lbl.cget("text"))
        self.assertEqual([r[1] for r in w.chart.rows], ["United_Earth", "Cardassian Union"])
        self.assertEqual([v for _, v in w.chart.rows[0][2]], [40, 40, 200])
        w.shown["0"].set(False)
        w.draw()
        self.assertEqual([r[:2] for r in w.chart.rows], [(1, "Cardassian Union")])             # die Farbe bleibt beim Reich
        kinds = {w.hints.set(i, "kind") for i in w.hints.get_children()}
        self.assertEqual(kinds, {e.STOCK, e.FLEET, e.DEAL, e.TAXED})
        w.hints.selection_set(w.hints.get_children()[0])
        self.app.update()
        self.assertIn("Harmlos wäre", w.lbl_hint.cget("text"))
        self.assertEqual([len(t.get_children()) for t in (w.realms, w.bonds, w.deals)], [2, 1, 1])
        self.assertEqual(w.deals.set(w.deals.get_children()[0], "worth"), "10 : 200")
        w.date.current(0)
        w.moment()
        self.assertEqual(w.realms.set("0", "fleet"), "40")
        w.chart._over(mock.Mock(x=w.chart.at[2] + 1, y=50))
        self.assertTrue(w.chart.find_withtag("hover"))

    def test_not_next_to_the_game_and_own_files(self):
        w = self.w
        self.playing = True
        w.run()
        self.assertTrue(not w.busy and "Stellaris läuft" in w.lbl.cget("text"))
        self.playing = False
        bad = self.dir / "kaputt.sav"
        bad.write_bytes(b"x")
        w.choose([bad])
        end = time.time() + 20
        while w.busy and time.time() < end:
            self.app.update()
        self.assertIn("ließ sich nichts lesen", w.lbl.cget("text"))
        self.assertEqual(w.tree.set("0", "name"), economywin.CHOSEN)


if __name__ == "__main__":
    unittest.main()
