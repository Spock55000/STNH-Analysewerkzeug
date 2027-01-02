"""Spielstände beim Spielen mitsichern (savekeeper.py, aftergame.py, logkeeper.py, logpanel.py). Start: python -m unittest discover tests"""
import io
import os
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import aftergame as ag  # noqa: E402
import gamelogs as gl  # noqa: E402
import logkeeper  # noqa: E402
import logpanel  # noqa: E402
import newversion  # noqa: E402
import savekeeper as sk  # noqa: E402
from appcase import AppCase  # noqa: E402

AT = time.mktime((2027, 1, 2, 17, 40, 12, 0, 0, -1))


def save(text: str) -> bytes:
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("meta", "x")
        z.writestr("gamestate", text)
    return b.getvalue()


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.saves, self.store = Path(tmp.name) / "save games", sk.Store(Path(tmp.name) / sk.FOLDER)

    def keeper(self, since: float = AT - 60) -> sk.Keeper:
        return sk.Keeper(self.saves, self.store, since)

    def put(self, name: str, data: bytes, at: float = AT, game: str = "borg_1") -> Path:
        f = self.saves / game / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        os.utime(f, (at, at))
        return f

    def names(self) -> list[str]:
        return sorted(p.relative_to(self.store.folder).as_posix() for p in self.store.folder.rglob("*") if p.is_file()) if self.store.folder.exists() else []


class Keep(Case):
    def test_only_when_nobody_writes_any_more_and_both_versions_stay(self):
        k, one, two = self.keeper(), save("a" * 500), save("b" * 500)
        self.put("autosave.sav", one[:200])
        self.assertEqual([k.look(), k.look()], [[], []])                         # zweimal gleich, aber halb
        f = self.put("autosave.sav", one, AT + 1)
        self.assertEqual(k.look(), [])
        self.assertEqual([p.name for p in k.look()], ["2027-01-02_17-40-13__autosave.sav"])
        self.put("autosave.sav", two, AT + 60)
        k.look()
        k.look()
        self.assertEqual(self.names(), ["borg_1/2027-01-02_17-40-13__autosave.sav", "borg_1/2027-01-02_17-41-12__autosave.sav"])
        self.assertEqual((self.store.folder / "borg_1" / "2027-01-02_17-40-13__autosave.sav").read_bytes(), one)
        self.assertEqual((f.read_bytes(), [p.name for p in f.parent.iterdir()]), (two, ["autosave.sav"]))      # dort entsteht nichts

    def test_nothing_twice_after_a_new_start_and_nothing_old(self):
        self.put("neu.sav", save("x"))
        self.put("alt.sav", save("x"), AT - 9000)
        for _ in range(2):
            k = self.keeper()
            for _ in range(3):
                k.look()
        self.assertEqual(len(self.names()), 1)

    def test_changed_while_reading(self):
        f, k = self.put("a.sav", save("x")), self.keeper()
        k.look()

        def read(p):
            data = p.read_bytes()
            self.put("a.sav", save("anders"), AT + 5)
            return data
        with mock.patch.object(sk, "read", read):
            self.assertEqual(k.look(), [])
        self.assertEqual(self.names(), [])
        k.look()
        self.assertEqual(len(k.look()), 1)
        self.assertTrue(f.exists())

    def test_the_other_one_copies_right_now(self):
        k = self.keeper()
        self.put("a.sav", save("x"))
        k.look()
        mark = self.store.folder / "kopie.sperre"
        mark.parent.mkdir(parents=True)
        mark.touch()
        self.assertEqual(k.look(), [])
        os.utime(mark, (1, 1))                                                   # liegengeblieben
        self.assertEqual(len(k.look()), 1)
        self.assertFalse(mark.exists())

    def test_disk_nearly_full_is_told_once(self):
        self.put("a.sav", save("x"))
        k, said = self.keeper(), []

        def sleep(_):
            if len(slept) == 4:
                k.stop()
            slept.append(1)
        slept = []
        with mock.patch.object(sk.shutil, "disk_usage", return_value=SimpleNamespace(free=sk.ROOM)):
            k.run(lambda got, why: said.append((got, why)), sleep)
        self.assertEqual(said, [([], "Auf der Platte sind weniger als 5 GB frei.")])
        self.assertEqual(self.names(), [])

    def test_the_last_save_of_the_game_comes_along(self):
        k, said = self.keeper(), []
        k.stop()
        self.put("Ende.sav", save("x"))
        k.run(lambda got, why: said.append(len(got)), lambda _: None)
        self.assertEqual(said, [1])

    def test_room(self):
        for n in range(3):
            self.store.folder.joinpath("g").mkdir(parents=True, exist_ok=True)
            (self.store.folder / "g" / f"2027-01-0{n + 1}_10-00-00__a.sav").write_bytes(b"x" * 10)
        (self.store.folder / "g" / "fremd.sav").write_bytes(b"x")
        self.assertEqual((self.store.size(), [c.file.name[:10] for c in self.store.oldest(20)], len(self.store.oldest(0))), (30, ["2027-01-01"], 2))

    def test_stays_here(self):
        here = Path(__file__).resolve().parent.parent
        self.assertIn(f"/{sk.FOLDER}/", (here / ".gitignore").read_text(encoding="utf-8").split())
        self.assertIn(sk.FOLDER, newversion.OWN)


class Helper(Case):
    def test_only_while_the_game_runs_and_only_if_wanted(self):
        for wanted in (True, False):
            runs, cfgs, did = iter([False, True, True, False]), [], []

            def cfg():
                cfgs.append(1)
                return {gl.ALWAYS: len(cfgs) <= 4, sk.OPTION: wanted, "save_root": str(self.saves)}
            one = mock.Mock(start=lambda: did.append("an") or one, stop=lambda: did.append("aus"))
            with mock.patch.object(sk, "Keeper", return_value=one):
                logkeeper.loop(lambda: next(runs), lambda s: None, cfg, mock.Mock())
            self.assertEqual(did, ["an", "aus"] if wanted else [])


class InTheTool(AppCase):
    def test_follows_the_game_and_the_switch(self):
        app, on, did = self.app, [False], []
        watch = ag.Watch(app, lambda: on[0])
        one = mock.Mock(stop=lambda: did.append("aus"))
        with mock.patch.object(ag, "keep_saves", lambda a, since: did.append("an") or one), mock.patch.object(ag, "keep_logs"), mock.patch.object(watch, "gather"):
            watch.look()
            on[0] = True
            watch.look()
            self.assertEqual(did, [])                                            # ab Werk aus
            app.cfg[sk.OPTION] = True
            watch.look()
            watch.look()
            self.assertEqual(did, ["an"])
            on[0] = False
            watch.look()
            self.assertEqual(did, ["an", "aus"])
        app.cfg[sk.OPTION] = False

    def test_the_page_in_the_settings(self):
        app = self.app
        with tempfile.TemporaryDirectory() as d, mock.patch.object(app, "app_dir", Path(d)), mock.patch.object(gl, "old_starters", return_value=[]):
            for n in (1, 2):
                f = Path(d) / sk.FOLDER / "g" / f"2027-01-0{n}_10-00-00__a.sav"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(b"x")
            app.show_settings("logs")
            p = app._settings.logs
            p.look()
            self.assertIn("2 Spielstände aus 1 Partien", p.lbl_saves.cget("text"))
            self.assertEqual(str(p.btn_fewer.cget("state")), "disabled")
            with mock.patch.object(p.copies, "oldest", return_value=p.copies.copies()[1:]), mock.patch.object(logpanel.messagebox, "askyesno", return_value=True), mock.patch.object(logpanel.winhelp, "recycle") as gone:
                app.cfg[sk.LIMIT] = 1
                p.fewer()
            self.assertEqual([f.name for f in gone.call_args[0][0]], ["2027-01-01_10-00-00__a.sav"])
            app._settings.destroy()


if __name__ == "__main__":
    unittest.main()
