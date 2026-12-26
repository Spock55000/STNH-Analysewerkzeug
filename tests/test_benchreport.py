"""Berichte der Benchmarks (benchreport.py). Start: python -m unittest discover tests"""
import json
import os
import platform
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import bench  # noqa: E402
import benchcases as bc  # noqa: E402
import benchpage  # noqa: E402
import benchreport as br  # noqa: E402
import sweep  # noqa: E402
from appcase import AppCase  # noqa: E402

CASES = bc.load()
SECRETS = ("Kirkjt", "ENTERPRISE-PC", "192.168.7.23", "11434", "geheim", "Kobayashi", "C:\\", "/home/")


def lauf(folder: Path, model="qwen3.8:27b", size=bc.SMALL, wrong=(), secs=8.0, batch="20261226-120000", ids=None, **more) -> bench.Run:
    """Ein fertiger Lauf, in dessen Rohdaten überall Privates steht."""
    cases = [c for c in bc.of_size(CASES, size) if ids is None or c.id in ids]
    about = {"tool": "2.0.0", "mod": "7e555e79", "edition": "beta", "ollama": "0.9.1", "options": {"num_ctx": 32768, "temperature": .2, "seed": 1, "answers": "de", "local_tools": True, "url": "http://192.168.7.23:11434"},
             "machine": {"gpu": ["NVIDIA GeForce RTX 4090, 24 GB, driver 610.88"], "ram": "64 GB", "cpu": "AMD Ryzen 9", "system": "Windows 11 25H2", "host": "ENTERPRISE-PC", "serial": "geheim"}} | more
    r = bench.Run.new(folder, model, {"digest": "abc123", "bytes": 17_000_000_000, "params": "27B", "quant": "Q4_K_M", "path": "C:\\Users\\Kirkjt\\models"}, size, cases, ["m01"], batch, **about)
    r.d["error"], r.d["url"], r.d["load_s"], r.d["gpu"] = r"C:\Users\Kirkjt\x fehlt auf ENTERPRISE-PC", "http://192.168.7.23:11434", 6.0, 100.0
    for tid, _, got in r.plan():
        judged = {}
        for c in got:
            fault = bool(CASES[c].data.get("fehler"))
            judged[c] = {"auto": bc.RIGHT if c not in wrong else bc.WRONG} if c[0] == "a" else \
                {"auto": (bc.FOUND if fault else bc.FINE) if c not in wrong else (bc.MISSED if fault else bc.ALARM), "fault": fault, "says": ["geheim"], "dropped": [sweep.QUOTE] if c == "k01" else []}
        r.add(tid, {"secs": secs, "read_s": 1.0, "write_s": 4.0, "in": 5000, "out": 200, "answer": "Kobayashi Maru /home/Kirkjt/mod", "looks": 2, "user": "Kirkjt", "got": judged})
    return r


class Reports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for p in (mock.patch.dict(os.environ, {"USERNAME": "Kirkjt"}), mock.patch.object(platform, "node", lambda: "ENTERPRISE-PC")):
            p.start()
            self.addCleanup(p.stop)

    def test_nothing_private_gets_in(self):
        r = lauf(self.dir, model="kirkjt/mein-modell")
        d = br.build(r)
        for text in (json.dumps(d, ensure_ascii=False), br.readable(d), br.file_name(d)):
            for secret in SECRETS:
                self.assertNotIn(secret.lower(), text.lower())
        self.assertIn("RTX 4090", br.readable(d))
        for text in (r"C:\Users\Kirkjt\x", "http://192.168.7.23:11434/api", r"\\ENTERPRISE-PC\modelle", "/home/kirkjt/x", "auf ENTERPRISE-PC", "localhost:11434"):
            for secret in SECRETS:
                self.assertNotIn(secret.lower(), br._text(f"a {text} b").lower(), text)
        self.assertEqual(br._text("hf.co/bartowski/qwen3.8:27b"), "hf.co/bartowski/qwen3.8:27b")
        self.assertEqual(br.build(r, "Modell X")["model"]["name"], "Modell X")

    def test_saved_and_read_again_it_is_the_same(self):
        r = lauf(self.dir, size=bc.BIG, wrong=("k02", "k05", "a7", "m03"))
        r.by_hand("2:a7", "a7", bc.PARTLY)
        file = self.dir / "b.json"
        br.save(br.build(r), file)
        got = br.read(file)
        self.assertEqual(bench.summary(got), bench.summary(r))
        self.assertEqual(br.build(got), br.build(r))
        self.assertEqual({k: got.d[k] for k in ("when", "size", "mod", "tool", "ollama", "cases", "outdated", "done")}, {k: r.d[k] for k in ("when", "size", "mod", "tool", "ollama", "cases", "outdated", "done")})
        text = (self.dir / "b.md").read_text(encoding="utf-8")
        self.assertIn("a7 (2): falsch → teilweise richtig", text)
        self.assertIn("schief ausgewählt", text)

    def test_only_known_fields_of_a_foreign_file(self):
        d = br.build(lauf(self.dir))
        d |= {"extra": "x" * 50, "when": "2026\n<b>" + "y" * 900, "stops": "viele", "load_s": float("inf"), "machine": ["x"]}
        d["cases"]["../../boese"] = "0" * 16
        d["tasks"]["1:k01"]["got"]["k02"]["auto"] = "super"
        d["tasks"]["9:k01"] = {"got": {}}
        file = self.dir / "f.json"
        file.write_text(json.dumps(d), encoding="utf-8")
        r = br.read(file)
        self.assertNotIn("extra", r.d)
        self.assertEqual((len(r.d["when"]), r.d["stops"], r.d["load_s"], r.d["machine"]["cpu"]), (br.LONG, None, None, ""))
        self.assertNotIn("\n", r.d["when"])
        self.assertEqual((set(r.d["tasks"]), "k02" in r.d["tasks"]["1:k01"]["got"], len(r.d["cases"])), ({"1:k01", "1:k11"}, False, 20))
        br.readable(br.clean(r.d))

    def test_broken_and_huge_files_are_skipped(self):
        good = self.dir / "good.json"
        br.save(br.build(lauf(self.dir)), good)
        whole = good.read_text(encoding="utf-8")
        files = [good]
        for n, text in enumerate((whole[:500], "", "[]", "null", "7", '{"report": "stnh-benchmark", "version": 1}', '{"report": "stnh-benchmark", "version": 99}', "[" * 100_000, "x" * (br.MOST + 1),
                                  whole.replace('"tasks": {', '"tasks": 5, "alt": {'), whole.replace('"klein"', '"riesig"'))):
            files.append(self.dir / f"bad{n}.json")
            files[-1].write_text(text, encoding="utf-8")
        folder = self.dir / "in"
        n, bad = br.take(files + files, folder)
        self.assertEqual((n, len(bad), len(list(folder.glob("*")))), (2, 22, 1))               # zweimal derselbe Bericht bleibt einer
        self.assertIn("zu groß", " ".join(bad))
        self.assertIn("anderes Format", " ".join(bad))
        self.assertEqual(len(br.others([folder, self.dir], [])), 1)

    def test_only_the_same_cases_are_compared(self):
        a, b = lauf(self.dir, size=bc.BIG, wrong=("k01",)), lauf(self.dir, model="b", batch="2", wrong=("k02", "k05"), ids=[f"k{n:02}" for n in range(1, 11)])
        b.d["cases"]["k03"] = "0" * 16                                                         # andere Fassung dieses Falls
        same = br.common([a, b])
        self.assertEqual(len(same), 9)
        self.assertEqual((bench.summary(b, same)["found"], bench.summary(b, same)["alarms"], br.solved(a, "k01"), br.solved(b, "k01")), (4, 1, (0, 3), (1, 1)))
        self.assertAlmostEqual(br.seconds(a, same), 7.2)
        self.assertAlmostEqual(br.seconds(b, same), 7.2)
        self.assertEqual(br.common([]), set())


class InTheTool(AppCase):
    def setUp(self):
        super().setUp()
        app = self.app
        app.app_dir = Path(app.CASES).parent
        self.folder = app.app_dir / "benchmarks" / "ergebnisse"
        for name, value in (("models", lambda url: {}), ("ask_json", lambda *a: {})):
            p = mock.patch.object(bench, name, value)
            p.start()
            self.addCleanup(p.stop)

    def test_compare_save_and_import(self):
        app = self.app
        a, b = lauf(self.folder), lauf(self.folder, model="b:2", batch="20261226-130000", wrong=("k01", "k02"), secs=20)
        given = app.app_dir / "benchmarks" / "berichte"
        given.mkdir(parents=True)
        other = lauf(app.app_dir / "fremd", model="c:3", size=bc.MIDDLE, batch="x")
        br.save(br.build(other), given / "c.json")
        br.save(br.build(a), given / "a.json")                                                 # der eigene noch einmal
        win = benchpage.show(app)
        app.update()
        self.assertEqual([win.tree.set(i, "from") for i in win.tree.get_children()], ["eigener", "eigener", "eingelesen"])
        self.assertEqual((len(win._bars), len(win.both.get_children())), (3, 20))
        self.assertEqual((win.both.set("k01", "no"), win.both.set("k01", "yes")), ("b:2", "qwen3.8:27b, c:3"))
        self.assertIn("Verglichen werden 3 Läufe an den 20 Fällen", win.var_both.get())
        win.cmb_show.current(1)
        win.refresh()
        self.assertEqual(len(win.tree.get_children()), 2)
        win.cmb_show.current(0)
        win.refresh()
        foreign = next(i for i, r in win.runs.items() if not win.own(r))
        win.tree.selection_set([foreign])
        app.update()
        win._look()
        self.assertEqual((str(win.btn_save.cget("state")), str(win.btn_go.cget("state"))), ("disabled", "disabled"))
        win.tasks.selection_set([win.tasks.get_children()[0]])
        app.update()
        self.assertIn("stehen nicht in Berichten", win.txt_answer.get("1.0", "end"))
        win.tree.selection_set([b.d["id"]])
        app.update()
        with mock.patch.object(benchpage.filedialog, "asksaveasfilename", lambda **k: str(app.app_dir / "aus.json")):
            view = benchpage.Preview(win, b)
            view.var_name.set("Mein Modell")
            self.assertIn("**Name:** Mein Modell", view.txt.get("1.0", "end"))
            view.save()
        self.assertEqual(json.loads((app.app_dir / "aus.json").read_text(encoding="utf-8"))["model"]["name"], "Mein Modell")
        before = {f: f.read_bytes() for f in self.folder.glob("*.json")}
        (app.app_dir / "kaputt.json").write_text("{", encoding="utf-8")
        br.save(br.build(lauf(app.app_dir / "fremd", model="d:4", batch="y")), app.app_dir / "neu.json")
        with mock.patch.object(benchpage.filedialog, "askopenfilenames", lambda **k: [str(app.app_dir / f"{n}.json") for n in ("aus", "neu", "kaputt")]):
            win.load_reports()
        self.assertEqual(len(win.tree.get_children()), 4)                                      # „aus“ ist der eigene Lauf und steht schon da
        self.assertIn("kaputt.json", win.var_state.get())
        self.assertEqual(before, {f: f.read_bytes() for f in self.folder.glob("*.json")})


if __name__ == "__main__":
    unittest.main()
