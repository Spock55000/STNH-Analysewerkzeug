"""Tests für die Farbdesigns: Ist alles lesbar? Start: python -m unittest discover tests"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gui  # noqa: E402
import look  # noqa: E402


def light(colour: str) -> float:
    parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in parts)
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + .05) / (lo + .05)


class Themes(unittest.TestCase):
    def test_all_text_is_readable(self):
        bad = []
        for name, p in look.THEMES.items():
            need = 4 if name in ("light", "black") else 4.5         # die beiden alten Designs bleiben, wie sie waren
            tints = [i[2 if name in look.DARK else 1] for i in gui.STATUS_INFO.values()]
            pairs = [("fg", p["fg"], [p[k] for k in ("bg", "field", "head", "button", "active", "hit")] + tints), ("selfg", p["selfg"], [p["sel"]])]
            pairs += [(k, p[k], [p["bg"], p["field"]]) for k in ("muted", "accent", "ok", "bad", "warn")]
            bad += [(name, k, b, round(contrast(c, b), 1)) for k, c, backs in pairs for b in backs if contrast(c, b) < need]
        self.assertEqual(bad, [])

    def test_themes_are_complete(self):
        self.assertEqual(set(look.THEMES), set(look.THEME_NAMES))
        self.assertEqual({frozenset(p) for p in look.THEMES.values()}, {frozenset(look.THEMES["black"])})

    def test_old_setting_is_kept(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(gui, "CONFIG_FILE", Path(tmp) / "e.json"), \
                mock.patch.object(gui.locate, "settings", lambda cfg: {}):
            for saved, want in (({"dark": True}, "black"), ({"dark": False}, "light"), ({"theme": "blue"}, "blue"), ({"theme": "x"}, "black")):
                gui.CONFIG_FILE.write_text(json.dumps(saved), encoding="utf-8")
                self.assertEqual(gui.load_config()["theme"], want)


if __name__ == "__main__":
    unittest.main()
