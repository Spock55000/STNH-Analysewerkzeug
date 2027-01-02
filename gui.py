"""
STNH-Werkzeug – Oberfläche.

Zwei Bereiche:
  • Lokalisierung  – fehlende/unübersetzte Texte finden (ohne KI)
  • Fehlersuche    – Fehlerbeschreibung eingeben/diktieren, passende Stellen in der Mod finden,
                     optional von lokaler KI (Ollama) oder Claude Code analysieren lassen

Start:  Doppelklick auf "Starten.bat"  (oder python gui.py)
Nur Python-Standardbibliothek. Der Mod-Ordner wird ausschließlich gelesen.
"""
from __future__ import annotations

import csv
import dataclasses
import http.client
import gc
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import zlib
import tkinter as tk
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from tkinter import ttk, filedialog, font as tkfont, messagebox

import activity
import attach
import aftergame
import areas
import auditpage
import autosync
import bars
import beginner
import benchpage
import brand
import bugsearch
import casefiles
import checkup
import caseflow
import cases
import casespage
import caseview
import chain
import cleaner
import cloud
import codexcli
import cited
import column
import comparewin
import costs
import crash
import digest
import deps
import devtalk
import depspage
import economywin
import errorlog
import faces
import finder
import flow
import followup
import ingame
import journal
import lang
import glance
import guard
import hints
import guide
import langgaps
import level
import localtools
import locate
import modlist
import movedwin
import modnews
import modpanel
import newversion
import panes
import refuse
import savediff
import loclang
import logpage
import lookup
import logwin
import look
import logs
import outlets
import pages
import pace
import pasted as paste_box
import places
import playwin
import postlink
import proof
import proposals
import precheck
import aibutton
import ais
import reposync
import retested
import role
import rulelab
import scanner
import scriptedit
import seenmark
import settings
import setupwin
import spell
import similar
import standfolder
import steps
import suggest
import suggestbox
import stages
import start
import sweep
import tabkey
import tables
import tasks
import tabstrip
import testplan
import textfind
import touch
import triage
import trouble
import troublewin
import typos
import uptodate
import vanilla as stellaris
import textpage
import whichmod
import whose
import widetable
import winhelp
import zoom
from emptyhint import EmptyHint
from lang import tr
from tips import tip

APP_DIR = Path(__file__).resolve().parent
VERSION = "2.14.0"          # Änderungen: versionen.json (Knopf „Version …“ im Werkzeug)
CONFIG_FILE = APP_DIR / "einstellungen.json"
PARADOX = Path.home() / "Documents" / "Paradox Interactive" / "Stellaris"      # Standard, änderbar unter ⚙ Einstellungen

DEFAULTS = {
    "mod_root": str(PARADOX / "mod" / "newhorizons"),
    "game_root": r"C:\Program Files (x86)\Steam\steamapps\common\Stellaris",
    "ollama_url": "http://localhost:11434",
    "ollama_model": "qwen3.8:27b",  # nur für neue Einrichtungen, ein gewähltes Modell bleibt
    "ollama_num_ctx": 32768,
    "look_more": True,           # mehr nachschlagen und nachprüfen, siehe lookup.py
    "local_tools": True,         # lokale KI darf in Mod, Stellaris und Fallordner selbst nachsehen, nur lesend
    "vision_model": "qwen3-vl:8b-instruct",
    "vision_url": "",            # leer = gleicher Ollama wie oben; sonst z. B. http://192.168.1.20:11434
    "ollama_keep_alive": "3m",   # so lange bleibt ein Modell nach Gebrauch im Grafikspeicher
    "log_dir": str(PARADOX / "logs"),
    "save_root": str(PARADOX / "save games"),
    "news_daily": None,          # einmal am Tag nach einer neuen Version sehen, nur im Paket. None = noch nicht gefragt, siehe newversion.started
    "use_discord": True,         # siehe outlets.py
    "repo_too": True,            # nach Discord auch die Vorschau fürs Berichte-Repo öffnen (tellrepo.after_forum)
    "choose_level": False,       # allererster Start: erst die drei Karten (setupwin.Cards)
    "setup_seen": True,          # „Experte einrichten“ ging schon einmal auf. Wer „Experte“ schon benutzt, sieht es nicht von selbst
    "setup_step": "",            # dort geht es weiter
    "setup_skipped": [],
    "moved_told": False,         # der Umzug zu Version 2 ist erklärt (movedwin)
    "levels_told": False,        # schon gesagt, was aus „Fortgeschritten“ nach „Experte“ umgezogen ist (level.moved)
    "mode": "experte",           # anfaenger, fortgeschritten (ohne Testmod), experte; beim ersten Start: anfaenger
    "review": True,              # Gegenprüfung nach jeder Analyse
    "review_engine": "lokal",    # "lokal" oder "Claude"
    "ask_costs": True,           # Rückfrage vor jeder Anfrage an Claude, die Kontingent kostet
    "ask_costs_gemini": True,    # dasselbe für Gemini, beide unabhängig voneinander
    "cloud_models": {},          # gewähltes Modell je KI im Internet, siehe cloud.py. Der Schlüssel steht nie hier
    "review_rounds": 2,          # höchstens so viele Runden Prüfen/Überarbeiten
    "discord_slowmode_s": 6,     # Spamsperre im Beta-Forum (5 s) + Reserve
    "discord_hotkey": "F8",      # nächster Schritt, auch wenn Discord vorne ist; z. B. "Strg+Alt+N"
    "discord_upload_mb": 50,     # Upload-Grenze des Servers (durch Server-Boost höher als 10 MB)
    "review_rounds_claude": 1,   # Claude als Prüfer: eine Runde reicht meist und spart Token
    "zustaendig": {              # laut Grinsel
        "loc": "zoom", "events/code": "russ", "2d/submods": "cutter slade", "3d": "g-man",
        "beta-orga & debug": "orion1988", "discord": "carré"},
    "claude_timeout_s": 600,
    "claude_timeout_complex_s": 1800,   # Haken „Komplexes Thema“
    "safe_colours": False,       # Blau und Orange statt Grün und Rot
    "theme": "black",            # Farbe und Form, siehe look.py
    "form": "classic",
    "zoom": 100,                 # Größe der Oberfläche in Prozent, zusätzlich zu der von Windows, siehe zoom.py
    "icon": "cross",             # Zeichen der Fenster, siehe brand.py
    "editor": "eingebaut",       # Editor für die Testmod, siehe editors.py: leer = Standard von Windows, sonst eine .exe
    "role": "",                  # player, tester oder dev, siehe role.py. Leer = nach der Fassung
    "dev_root": "",              # Ordner der Entwickler, nur lesen
    "release_root": "",
    "stands_dir": "",            # Ordner für gesicherte Stellaris-Stände, leer = grundspiel neben dem Werkzeug
    "archive": "hide",           # archivierte Fälle in „Meldungen“: hide = ausblenden, show = immer anzeigen
    "keep_logs": True,           # game.log und error.log nach dem Spielen sichern, siehe gamelogs.py
    "keep_logs_always": False,   # auch bei geschlossenem Werkzeug, siehe logkeeper.py
    "keep_logs_gb": 5,           # ab dieser Größe sagt das Werkzeug Bescheid, 0 = nie
    "keep_saves": False,         # Spielstände beim Spielen mitsichern, siehe savekeeper.py
    "keep_saves_gb": 20,
    "lang": "de",                # Oberfläche: de, en (britisch), fi
}

# Status: (Kurzname, Farbe hell, Farbe dunkel, Priorität)
STATUS_INFO = {
    "FEHLT_BEIDE":        ("Fehlt EN + DE",      "#f8d7da", "#5a2a2e", 1),
    "DATEI":              ("Datei-Fehler",       "#f5c6cb", "#4d2329", 2),
    "SCHREIBWEISE":       ("Schreibweise",       "#ffe8a1", "#57481c", 3),
    "VERWEIS":            ("Verweis ins Leere",  "#fde2c8", "#553a1f", 3),
    "ROHNAME":            ("Platzhaltertext",    "#fde2c8", "#553a1f", 3),
    "DOPPELT":            ("Doppelt",            "#ffe8a1", "#57481c", 3),
    "FEHLT_BESCHREIBUNG": ("Beschreibung fehlt", "#fff3cd", "#47401f", 4),
    "FEHLT_DE":           ("DE fehlt",           "#d6e9f8", "#1f3a52", 5),
    "UNUEBERSETZT":       ("Unübersetzt",        "#e8f0f7", "#25313d", 6),
}

STATUS_EN = {
    "FEHLT_BEIDE": "Missing in English and German – the raw key (or nothing) is shown in game",
    "DATEI": "Formatting error in localisation file",
    "SCHREIBWEISE": "Key only exists with different upper/lower case",
    "VERWEIS": "Text embeds a $key$ that does not exist – that part stays empty in game",
    "ROHNAME": "Text is an auto-generated modifier name (placeholder), not a real translation",
    "DOPPELT": "Key is defined more than once in the mod with different texts",
    "FEHLT_BESCHREIBUNG": "Description text missing in English and German",
    "FEHLT_DE": "English text exists, German entry missing",
    "UNUEBERSETZT": "German entry is identical to the English text (untranslated)",
}

KAT_EN = {
    "Schiffskomponente": "Ship component", "Trait / Leader-Trait": "Trait / leader trait",
    "Tradition": "Tradition", "Technologie": "Technology", "Aufstiegsvorteil": "Ascension perk",
    "Edikt": "Edict", "Politik": "Policy", "Gebäude": "Building", "Relikt": "Relic",
    "Sternenbasis-Modul": "Starbase module", "Sternenbasis-Gebäude": "Starbase building",
    "Megastruktur": "Megastructure", "Entscheidung": "Decision", "Spezies-Recht": "Species right",
    "Job": "Job", "Traditionskategorie": "Tradition category", "Übersetzung": "Translation", "Datei": "File",
}


# --------------------------------------------------------------------------
# Hilfsfunktionen
# --------------------------------------------------------------------------

MODES = {"anfaenger": "Anfänger", "fortgeschritten": "Fortgeschritten", "experte": "Experte"}


def load_config() -> dict:
    cfg, old = dict(DEFAULTS), None
    try:
        old = saved = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        if "theme" not in saved and "dark" in saved:    # bis 1.23 gab es nur Hell und Dunkel
            saved["theme"] = "black" if saved["dark"] else "light"
        cfg.update(saved)
        cfg.pop("dark", None)
        if "setup_seen" not in saved:
            cfg["setup_seen"] = cfg["mode"] not in ("anfaenger", "fortgeschritten")
    except FileNotFoundError:
        cfg["mode"], cfg["levels_told"] = "anfaenger", True      # erster Start
        cfg["choose_level"], cfg["setup_seen"] = True, False
        cfg["lang"] = lang.system()                          # umstellen geht gleich auf der ersten Seite
        cfg["theme"], cfg["form"] = look.FIRST
        cfg["mod_root"] = ""                                 # auch der übliche Ordner kann ein Entwicklungsstand sein: Es gilt nur, was locate sicher erkennt
    except (OSError, ValueError):
        pass
    if cfg["mode"] not in MODES:
        cfg["mode"] = "experte"
    if cfg["theme"] not in look.THEMES:
        cfg["theme"] = DEFAULTS["theme"]
    if cfg["form"] not in look.FORMS:
        cfg["form"] = look.CLASSIC
    for k in ("mod_root", "game_root"):                  # bis 1.309 wurde aus einem fehlenden Ordner ein Punkt
        if cfg.get(k) == ".":
            cfg[k] = ""
    if isinstance(cfg.get(modlist.MODS), list):
        cfg[modlist.MODS] = [x for x in cfg[modlist.MODS] if not (isinstance(x, dict) and x.get("path") == ".")]
    _trust(cfg)
    try:                                                # Versionen, die das Berichte-Repo beim letzten Abgleich nannte
        known = json.loads((APP_DIR / "staende" / "repo.json").read_text(encoding="utf-8"))
        whichmod.know(*([v for v in known.get(k) or [] if isinstance(v, str)] for k in ("published", "tested")))
    except (OSError, ValueError, AttributeError, TypeError):
        pass
    if "ask_edition" not in cfg and cfg.get("choose_level"):
        cfg["ask_edition"] = len(locate.editions(locate.documents())) > 1      # beide Fassungen da: einmal fragen
    cfg.update(locate.settings(cfg))                    # sucht nur Ordner, die es unter dem eingetragenen Pfad nicht gibt
    if modlist.MODS not in cfg:                         # bis 1.287 gab es je Art nur einen Ordner
        if old and any(old.get(k) for k in ("mod_root", *whichmod.FOLDER.values())) and not (keep := CONFIG_FILE.with_name("einstellungen_vor_fassungen.json")).exists():
            try:
                shutil.copyfile(CONFIG_FILE, keep)
            except OSError:
                pass                                        # dann geht es ohne Kopie weiter, die alten Felder bleiben ja stehen
        cfg[modlist.MODS] = modlist.rows(cfg)
    _trust(cfg)
    return cfg


def _trust(cfg: dict) -> None:
    if isinstance(cfg.get(modlist.MODS), list):
        cfg[modlist.MODS] = modlist.absorb(cfg)
    locate.choose(cfg.get("edition_of"))
    whichmod.keep(cfg)
    guard.trust(APP_DIR, *(cfg.get(k) for k in ("mod_root", "mod_beta", "mod_public", "game_root", "log_dir", "save_root", "stands_dir", "last_save_dir", *role.KEYS)), *(x["path"] for x in modlist.rows(cfg)))
    role.keep(cfg)


def save_config(cfg: dict) -> None:
    _trust(cfg)
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass


def kat_en(kat: str) -> str:
    base, sep, _ = kat.partition(" (Beschreibung)")
    return KAT_EN.get(base, base) + (" (description)" if sep else "")


def read_beta_version(mod_root: Path) -> str:
    try:
        txt = (mod_root / "interface" / "frontend.gui").read_text(encoding="utf-8-sig", errors="replace")
        m = re.search(r'name\s*=\s*"stnh_version".*?text\s*=\s*"([^"]+)"', txt, re.S)
        return m.group(1) if m else ""
    except OSError:
        return ""


def read_snippet(path: Path, line: int, radius: int = 12) -> tuple[str, int]:
    try:
        if not guard.near(path):                             # der Pfad kann aus einer Falldatei stammen
            raise OSError("liegt auf einem anderen Rechner")
        lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    except OSError as exc:
        return f"(Datei nicht lesbar: {exc})", 0
    start = max(0, line - 1 - radius)
    end = min(len(lines), line + radius)
    return "\n".join(f"{n:>6}  {lines[n - 1]}" for n in range(start + 1, end + 1)), line - start


def similar_keys(index: scanner.LocIndex, key: str, limit: int = 12) -> list[str]:
    en = index.entries.get("english", {})
    stem = re.sub(r"(_\d+)?(_desc|_DESC)?$", "", key)
    core = re.sub(r"^(SMALL|MEDIUM|LARGE|EXTRA_LARGE|TITANIC)_", "", stem)
    hits = [k for k in en if k != key and (k.startswith(stem) or (len(core) > 5 and core in k))]
    hits.sort(key=lambda k: (not k.startswith(stem), len(k), k))
    return hits[:limit]


def ollama_models(url: str) -> list[str]:
    try:
        with urllib.request.urlopen(url.rstrip("/") + "/api/tags", timeout=3) as r:
            data = json.loads(r.read().decode("utf-8"))
        return [m["name"] for m in data.get("models", [])]
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        return []


def ollama_abilities(url: str, model: str) -> set[str]:
    """Was ein Modell kann, z. B. „tools“ und „thinking“. Leer, wenn Ollama es nicht verrät (ältere Versionen)."""
    try:
        req = urllib.request.Request(url.rstrip("/") + "/api/show", data=json.dumps({"model": model}).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            return set(json.loads(r.read().decode("utf-8")).get("capabilities") or [])
    except (urllib.error.URLError, OSError, ValueError, TypeError):
        return set()


def find_claude() -> list[str] | None:
    exe = shutil.which("claude")
    if not exe:  # Standardort des nativen Installers, falls PATH noch nicht aktualisiert ist
        for cand in (Path.home() / ".local" / "bin" / "claude.exe", Path.home() / ".local" / "bin" / "claude"):
            if cand.exists():
                exe = str(cand)
                break
    if not exe:
        return None
    if exe.lower().endswith((".cmd", ".bat")):
        return ["cmd", "/c", exe]
    return [exe]


def fmt_tokens(tok_in: int, tok_out: int, cached: int = 0) -> str:
    def n(x):
        return f"{x:,}".replace(",", ".")
    s = f"{n(tok_in)} Token ein / {n(tok_out)} aus"
    if cached:
        s += f" (davon {n(cached)} aus dem Cache)"
    return s


READ_IMAGE = ("Das ist ein Screenshot aus dem Spiel Stellaris mit der Mod Star Trek New Horizons "
              "(Spielsprache meist Deutsch). Lies ihn genau.\n"
              "1. Event-ID: Wenn irgendwo 'Event ID' steht (Debug-Tooltip), gib sie exakt wieder, "
              "z. B. STH_borg.1007. Sonst 'keine'.\n"
              "2. Titel: Überschrift des Fensters wörtlich.\n"
              "3. Text: den sichtbaren Fließtext wörtlich abschreiben, auch unvollständige Sätze.\n"
              "4. Bedienelemente: alle sichtbaren Beschriftungen von Buttons, Reitern und Filtern, durch Komma "
              "getrennt, wörtlich. Sonst 'keine'.\n"
              "5. Auffällig: Was sieht fehlerhaft aus? Text: fehlende Wörter oder Namen, doppelte Leerzeichen, "
              "rohe Schlüssel wie XYZ_desc, leere Felder, falsche Sprache. Oberfläche: abgeschnittene oder "
              "überlappende Elemente, Fenster ragt über den Rand, leere oder fehlende Buttons. Rechtschreibung und "
              "Grammatik NICHT bewerten. Höchstens drei kurze Sätze, jeden Punkt nur einmal, nichts erfinden. "
              "Fällt nichts auf: 'nichts'.\n"
              "6. Schlüssel: Steht im Tooltip 'Key:' oder ein interner Name mit Unterstrichen wie tr_might_5 "
              "oder building_xyz (Debug-Modus), gib ihn exakt wieder. Sonst 'keine'.\n"
              "Antworte nur in diesem Format:\nEVENT-ID: …\nTITEL: …\nTEXT: …\nBEDIENELEMENTE: …\n"
              "SCHLÜSSEL: …\nAUFFÄLLIG: …")


def split_answer(text: str) -> tuple[str, str]:
    m = re.search(r"^#+\s*Discord.*$", text, re.M | re.I)
    if not m:
        return text.strip(), ""
    return text[:m.start()].strip(), text[m.end():].strip()


# --------------------------------------------------------------------------
# Lokalisierung: Kontext, Bugreport, Prompt
# --------------------------------------------------------------------------

def build_context(f: scanner.Finding, index: scanner.LocIndex | None, mod_root: Path, lang2: str = "german") -> dict:
    ctx = {"snippet": "", "snippet_line": 0, "loc": [], "similar": []}
    if f.file:
        radius = 4 if f.file.startswith("localisation") else 12
        ctx["snippet"], ctx["snippet_line"] = read_snippet(mod_root / f.file, f.line, radius)
    if index:
        for lang in ("english", lang2):
            e = index.entries.get(lang, {}).get(f.key)
            ctx["loc"].append(f'[{lang}, {e.source}] {e.file}:{e.line}\n  {e.key}: "{e.text}"' if e
                              else f"[{lang}] – kein Eintrag –")
        for k in similar_keys(index, f.key):
            e = index.entries["english"][k]
            d = index.entries.get(lang2, {}).get(k)
            ctx["similar"].append(f'{k}  ({e.source}: {e.file})\n  EN: "{e.text[:120]}"'
                                  + (f'\n  {loclang.code(lang2)}: "{d.text[:120]}"' if d else f"\n  {loclang.code(lang2)}: – fehlt –"))
    return ctx


def report_de(fs: list[scanner.Finding], version: str, ctx: dict | None, lang2: str = "german") -> str:
    f = fs[0]
    lines = [f"Lokalisierung: {loclang.adapt(STATUS_INFO[f.status][0], lang2)}", ""]
    if len(fs) == 1:
        lines += [f"Schlüssel: {f.key}", f"Kategorie: {f.kategorie}", f"Fundstelle: {f.file}, Zeile {f.line}",
                  f"Befund: {f.hinweis}"]
        if ctx and ctx["similar"]:
            lines += ["", "Verwandte Schlüssel, die existieren:"] + ["  " + s.split("\n")[0] for s in ctx["similar"][:6]]
    else:
        lines += [f"{len(fs)} Schlüssel betroffen:"] + [f"  {x.key}  ({x.file}:{x.line})" for x in fs]
    if f.status in ("FEHLT_BEIDE", "FEHLT_BESCHREIBUNG"):
        lines += ["", "Vermutete Ursache: Der Schlüssel wird im Skript verwendet, ist aber in keiner "
                      "Lokalisierungsdatei (Mod oder Vanilla) definiert. Im Spiel erscheint deshalb der rohe "
                      "Schlüssel oder ein leerer Text.",
                  f"Lösung: Eintrag in localisation/english/… und localisation/{lang2}/… ergänzen."]
    if version:
        lines += ["", f"Version: {version}"]
    return "\n".join(lines)


def report_en(fs: list[scanner.Finding], version: str, ctx: dict | None, lang2: str = "german") -> str:
    f = fs[0]
    out = [f"**[Localisation] {loclang.adapt(STATUS_EN[f.status], lang2)}**"]
    if len(fs) == 1:
        out += [f"**Key:** `{f.key}`", f"**Category:** {kat_en(f.kategorie)}",
                f"**Referenced in:** `{f.file}` line {f.line}"]
        if f.text_en and f.status != "FEHLT_BEIDE":
            out.append(f"**English text:** {f.text_en[:400 if f.status == 'DOPPELT' else 200]}")
        if ctx and ctx["similar"] and f.status in ("FEHLT_BEIDE", "FEHLT_BESCHREIBUNG"):
            out.append("**Related keys that do exist:** " + ", ".join(f"`{s.split()[0]}`" for s in ctx["similar"][:5]))
    else:
        out.append(f"**{len(fs)} keys affected:**")
        out += [f"- `{x.key}` – `{x.file}` line {x.line}" for x in fs]
    if f.status in ("FEHLT_BEIDE", "FEHLT_BESCHREIBUNG"):
        out.append(f"**Suggested fix:** add the missing key(s) to `localisation/english/` (and `localisation/{lang2}/`).")
    elif f.status == "DATEI":
        out.append(f"**Details:** {f.hinweis}")
    elif f.status in ("VERWEIS", "ROHNAME") and len(fs) == 1:
        if f.text_de:
            out.append(f"**{loclang.english(lang2)} text:** {f.text_de[:300]}")
        if f.text_en:
            out.append(f"**English text:** {f.text_en[:300]}")
    elif f.status == "DOPPELT" and len(fs) == 1 and f.text_de:      # Englisch steht schon oben
        out.append(f"**{loclang.english(lang2)} text:** {f.text_de[:400]}")
    if version:
        out.append(f"**Version:** {version}")
    text = "\n".join(out)
    if len(text) > 1900:
        text = text[:1850] + "\n… (list truncated, Discord limit 2000 characters)"
    return text


def build_loc_prompt(f: scanner.Finding, ctx: dict, lang2: str = "german") -> str:
    return f"""Du bist Experte für Stellaris-Modding (Paradox-Skript, Lokalisierung in YAML) und hilfst bei der
Fehleranalyse der Mod "Star Trek New Horizons" (STNH).
{bugsearch.load_rules()}

Ein Scanner hat folgenden Befund gemeldet:
- Status: {f.status} ({loclang.adapt(STATUS_INFO[f.status][0], lang2)})
- Schlüssel: {f.key}
- Kategorie: {f.kategorie}
- Fundstelle: {f.file}, Zeile {f.line}
- Hinweis des Scanners: {f.hinweis}

Skript-Ausschnitt um die Fundstelle:
```
{ctx['snippet'][:4000]}
```

Lokalisierungseinträge für genau diesen Schlüssel:
{chr(10).join(ctx['loc']) or '(keine)'}

Verwandte, vorhandene Schlüssel:
{chr(10).join(ctx['similar']) or '(keine gefunden)'}

Aufgabe:
1. Erkläre die wahrscheinliche Ursache. Bewerte auch, ob es ein Fehlalarm des Scanners sein kann.
2. Schlage eine konkrete Lösung vor, mit fertigen YAML-Zeilen für english und {lang2}
   (Format: ` SCHLÜSSEL:0 "Text"`). Leite den Text aus verwandten Schlüsseln ab, wenn möglich.
3. Schreibe einen kurzen Bugreport auf Englisch für das Discord-Bugforum (höchstens 1500 Zeichen, Discord-Markdown).

Erfinde keine Fakten. Wenn etwas unklar ist, sage es.
Antworte genau mit diesen drei Überschriften:
### Ursache
### Lösung
### Discord (English)
"""


# --------------------------------------------------------------------------
# Oberfläche
# --------------------------------------------------------------------------

class _TextVar:
    """get/set wie bei StringVar, aber für ein Textfeld (dort funktioniert Diktieren wie in der Beschreibung)."""
    def __init__(self, t: tk.Text):
        self.t = t

    def get(self) -> str:
        return self.t.get("1.0", "end").strip()

    def set(self, s: str):
        self.t.delete("1.0", "end")
        self.t.insert("1.0", s)


def stellaris_running() -> bool:
    if sys.platform != "win32":
        return False
    try:
        out = subprocess.run([guard.system("tasklist.exe"), "/FI", "IMAGENAME eq stellaris.exe", "/NH"], capture_output=True,
                             timeout=5, creationflags=subprocess.CREATE_NO_WINDOW).stdout or b""
        return b"stellaris.exe" in out.lower()
    except Exception:  # noqa: BLE001 – nur ein Hinweis, darf nie die Analyse verhindern
        return False


class Cancelled(Exception):
    """Vom Nutzer abgebrochen."""


class NoAnswer(RuntimeError):
    """Das Modell hat nichts geschrieben."""


class App(tk.Tk):
    def __init__(self):
        self.cfg = load_config()
        locate.choose(self.cfg.get("edition_of"))
        lang.install()
        lang.current = self.cfg.get("lang", "de") if self.cfg.get("lang") in lang.LANGS else "de"
        super().__init__()
        cleaner.start(self)                                  # vor dem ersten Hintergrund-Thread
        hints.install(self)
        self.activity = activity.install(self, APP_DIR / "debug" / "_laeufe")     # was wurde bedient? Je Programmlauf
        tabkey.install(self)
        self.bind("<Destroy>", lambda e: e.widget is self and self.activity.close(), add="+")
        self.journal = journal.Journal(APP_DIR, VERSION)        # Debug-Protokoll je Fall (Ordner debug)
        self._case_id = ""
        self.files = casefiles.CaseFiles(APP_DIR / "fallordner")     # Bilder und Spielstände je Fall, für die KI
        self.files.tidy()
        self._ai_case, self._loading = "", False
        self._extra_dirs: list[str] = []                     # Ordner, die Claude zusätzlich lesen darf
        self._ai_of, self._ai_text = "", ""                 # Fall, für den die KI gerade arbeitet, und ihre Antwort bis hierher
        self._last_status = self._ai_note = ""
        self._looks, self._looked, self._no_tools = [], "", False      # was eine KI selbst nachgesehen hat. Auch ohne vorherige Analyse da, zum Beispiel für MIDAS und Nachfragen
        self._unchecked = ""                                 # Meldung, wenn Claude nicht mehr prüfen konnte, weil das Kontingent leer ist
        self._paid: set[str] = set()                         # welchen KIs hat der Tester für die laufende Anfrage zugestimmt? Ein Ja gilt nie für eine andere
        self._ai_verdict = self._ai_session = ""            # Urteil und Sitzung dieser Anfrage; in den Fall kommen sie erst am Ende
        self.title(f"A.R.G.U.S. {VERSION} – Lokalisierung & Fehlersuche")
        brand.dress(self, brand.chosen(self.cfg), every=True)
        self.bind_class("Toplevel", "<Map>", self._new_window, add="+")
        self._front_job, self._cases_stamp = None, frozenset()
        self.bind("<FocusIn>", self._in_front, add="+")
        self.bind("<Map>", lambda e: e.widget is self and brand.sharpen(self, brand.chosen(self.cfg)), add="+")
        self.scale, self.restart = zoom.start(self), False   # vor der ersten Schrift
        widetable.tilt(self, self.scale)
        self.mode = self.cfg["mode"]
        outlets.start(self.cfg)
        self.note_beta: ttk.Frame | None = None              # Streifen „Neue Beta ist da“
        self.note_all: ttk.Frame | None = None               # Streifen „Discord wird nicht mehr benutzt“
        self._busy = False
        self._beside = None                                  # läuft gerade MIDAS? Dann ist nur die KI belegt, nicht der offene Fall
        self.engines_known = self.ollama_runs = self._no_model = False      # siehe aibutton.py
        self.codex_state = self._codex_shown = codexcli.MISSING                                  # leer = ChatGPT ist bereit (codexcli.state)
        self._own_model = self.cfg["ollama_model"]
        self.ai_parts: list[aibutton.Button] = []
        self.ai_menus: list[aibutton.More] = []
        self._worn = self._engines_told = None               # Design, Form und Größe beim letzten Färben; was zuletzt über die KIs im Verlauf stand
        self._held: tuple = ()                               # Knöpfe, die gerade deswegen gesperrt sind
        self.mirrors: dict[str, places.Mirror] = {}         # Texte im eigenen Fenster
        if not places.remember(self, self, "main", (int(1500 * self.scale), int(900 * self.scale)), first=False) and sys.platform == "win32":
            self.state("zoomed")
        elif sys.platform != "win32":
            self.geometry(f"{int(1500 * self.scale)}x{int(900 * self.scale)}")

        self.q: queue.Queue = queue.Queue()
        self.findings: list[scanner.Finding] = []
        self.ingame: dict[str, tuple[str, str]] = {}        # Bauteil ohne Text -> kommt es im Spiel vor? (Antwort, Begründung)
        self.ingame_save: dict[str, str] = {}              # Bauteil -> Spielstand, der es belegt
        self._parts = None                                 # (gelesene Spielstände, Gründe dagegen, Schlüssel) vom letzten Scan
        self.visible: list[scanner.Finding] = []
        self.index: scanner.LocIndex | None = None
        self._index_lock = threading.Lock()
        self.search: bugsearch.ModSearch | None = None
        self.version = ""
        self.analyses: dict[str, tuple[str, str]] = {}
        self.texts: list[tk.Text] = []
        self._ctx: dict | None = None
        self._bug_ctx_text = self._last_bug_analysis = ""
        self._bug_facts: list[str] = []
        self._save_text, self._save_facts, self._save_states = "", [], None   # Spielstände (einer oder zwei)
        self._claude_session = ""                                            # für Rückfragen
        self._triage: dict = {}                                              # Einschätzung beim Vorsortieren (triage.py)
        self._proof = ""                                                     # wer den Fund bestätigt hat (proof.py), nur bei vom Werkzeug angelegten Fällen
        self.var_repo_too = tk.BooleanVar(self, value=bool(self.cfg.get("repo_too", True)))
        self.var_new_game = tk.BooleanVar(self, value=False)                 # Haken „Braucht ein neues Spiel“ (newgame.py)
        self._to_suggestion = ""                                             # Vorschlag, der aus diesem Fall entstanden ist
        self._retested = ""                                                  # Mod-Version des letzten Nachtests
        self.key_owner = None                                                # Beitrag, zu dem die Taste F8 gerade gehört
        self._log_ids: dict[str, str] = {}                                   # Fall aus dem error.log: Kennung -> Meldung
        self._scan_old: dict[str, str] | None = None                         # Scan-Befunde der vorigen Mod-Version
        self._verdict, self._follow = "", False
        self._auto = ""                                                      # vom Werkzeug gefundener Fall (similar.AUTO)
        self._glance = {}                                                    # Ergebnis auf einen Blick (glance.py), gehört zum Fall
        self._result = ""                                                    # Kurzergebnis der Analyse für „Meldungen“ (cases.RESULTS)
        self._names: typos.Names | None = None                               # alle Namen aus Mod und Grundspiel, gehört zur Suche
        self.batch = None                                                    # läuft gerade eine Reihe von Entwürfen? (batch.py)
        self._versions_of: tuple = (None,)               # Mod-Versionen je Fassung, siehe foreign()
        self._abilities: dict[str, set[str]] = {}                            # Modell -> was es kann (Ollama)
        self._run_of: tuple[str, list[str]] = ("", [])                       # Fall und Ordner der laufenden Anfrage. Der offene Fall kann inzwischen ein anderer sein
        self._apart = self._reads = False                                                  # läuft gerade eine Anfrage ohne Fall?
        self._run = None                                                     # Kennung der laufenden KI-Anfrage
        self._looked = ""                                                    # was die lokale KI selbst nachgesehen hat
        self._gaps_shown = (False, False)                                    # stehen „Kommentar übersetzen“ und „Sprachlücken“ gerade da?
        self._ending = self._unfinished = ""                                 # siehe run_ai
        self._last_ask: dict[str, str] = {}                                  # letzte Anfrage an eine KI, für troublewin.py. Nur im Speicher
        self._ai_used: dict[str, int] = {}                                   # welche KI auf welchem Weg, in diesem Lauf
        self._pasted_by = ""                                                 # von welcher KI die zuletzt eingefügte Antwort stammt
        self._answers: list[dict] = []                                       # letzte Antwort je KI, damit sie sich später vergleichen lassen (rulelab.py)
        self._asked_what: tuple = ()                                         # danach wurde in dieser Sitzung schon gefragt (ask_what_it_is)
        self._belongs = ""                                                   # gehört dieser Bericht dem Tester oder jemand anderem? (whose.py)
        self._sent = False                                                   # selbst dorthin gemeldet (tellrepo.py)
        self._nature = False                                                 # „Fehler, Vorschlag oder Frage?“ ist beantwortet (nature.py)
        self._report = ""                                                    # Bericht im Berichte-Repo, aus dem der Fall stammt (pullcase.py)
        self._dialog: list[dict] = []                                        # Rückfragen der Entwickler (devtalk.py)
        self._adds: list[dict] = []                                          # Nachmeldungen nach dem Melden (followup.py)
        self._due: dict = {}                                                 # Dateien, die beim Bericht im Repo noch fehlen (attach.py)
        self._retests: list[dict] = []                                       # Nachtests im Spiel (retested.py)
        self._typos, self._typos_ok, self._found_typos = [], [], []          # „Meintest du …?“ und was der Tester so lassen will (typos.py)
        self._then = None                                                    # was nach der laufenden Suche von selbst weitergeht: (Fall, Aufruf)
        self._stages, self._stage_ctx = {}, ""                               # großer Fall: Stand der Schritte (stages.py)
        self._merged, self._merged_into = [], {}                             # zusammengelegt: was hier aufging, worin dieser Fall aufging (merge.py)
        self._auto_terms = ""                                                # Suchbegriffe, wie sie das Werkzeug zuletzt gebildet hat
        self.bug_hits: list[bugsearch.Hit] = []
        self.ai_target: tk.Text | None = None
        self.ai_done = None

        self.style = ttk.Style(self)
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass
        self.look, self.header = look.Look(self), look.Header(self)
        self.pace = pace.Pace(self)
        self._round, self._gone = 0, False                   # _gone: Der Index war da und ist aus dem Speicher, siehe let_go
        self._build()
        self.apply_theme()
        self._mark_language()
        textfind.install(self)
        self.autosave = caseflow.AutoSave(self)
        self.after(self.autosave.EVERY, self.autosave.run)
        self.after(100, self._poll)
        self.after(1500, self.spell.start)                    # erst, wenn das Fenster steht
        self.set_mode(self.mode)
        self.after(150, self._note_start)
        self.after(200, self._first_version)
        self.after(300, self._show_ai_line)
        self.playing = aftergame.Watch(self)
        self.after(2000, self.playing.run)
        self.after(9000, lambda: aftergame.keep_logs(self, True))      # lief das Spiel, während das Werkzeug zu war?
        self.after(1200, self.check_mod_version)
        if self.mode == "anfaenger" and not self.cfg.get("choose_level") and not self.beginner.has_mod:      # vielleicht ist die Mod inzwischen da
            self.after(900, lambda: modpanel.at_start(self))
        self.after(400, lambda: self.mode != "anfaenger" and logwin.reopen(self))
        self.show_note()
        self.show_offer()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    # ======================================================================
    # Sprache und Versionsgeschichte
    # ======================================================================
    # ---------- Beta oder öffentliche Fassung ----------
    @property
    def edition(self) -> str:
        return locate.edition(self.cfg["mod_root"])

    @property
    def stands(self) -> errorlog.Stands:
        """Fehler je Mod-Version (Log, Scan, Events). Je Fassung ein eigener Ordner, damit „Nur neue“ sie nie mischt."""
        base = APP_DIR / "staende"
        return errorlog.Stands(base / "public" if self.edition == locate.PUBLIC else base, self.foreign)

    def foreign(self, version: str) -> bool:
        """Gehört diese Mod-Version zur anderen Fassung? Entscheidend ist der Git-Verlauf der Beta, sonst die bekannten Versionen."""
        now, last = pages.rp.mod_hash(self.version), {locate.BETA: "last_mod_version", locate.PUBLIC: "last_mod_version_public"}
        key = (self.edition, self.cfg["mod_root"], now)
        if self._versions_of[0] != key:
            paths = self.editions()
            own = {v for v, _ in pages.vs.recent_versions(Path(self.cfg["mod_root"]), 300)}
            other = next(ed for ed in last if ed != self.edition)
            alien = {self.cfg.get(last[other], "")}
            if other in paths:
                alien |= {pages.rp.mod_hash(read_beta_version(Path(paths[other])))} | {v for v, _ in pages.vs.recent_versions(Path(paths[other]), 300)}
            self._versions_of = (key, own | {now}, alien, now in own)
        _, own, alien, sure = self._versions_of
        return version not in own and (sure or version in alien)

    def editions(self) -> dict[str, str]:
        """Vorhandene Fassungen: zuletzt benutzter Ordner, sonst der gefundene."""
        got = {k: str(v) for k, v in locate.editions(locate.documents()).items()}
        used = {ed: self.cfg.get(f"mod_{ed}", "") for ed in (locate.BETA, locate.PUBLIC)} | {self.edition: self.cfg["mod_root"]}
        got.update({ed: p for ed, p in used.items() if settings.folder_ok(p, "localisation") and not whichmod.set_apart(p)})      # Entwicklungsstand und Veröffentlichungsordner sind nie eine Beta
        return got

    PUBLISHED = ("287b59",)                                  # schon bekannt, bevor das Werkzeug zum ersten Mal im Berichte-Repo nachsieht

    def declare(self, ed: str) -> bool:
        """Was im eingestellten Ordner der Mod liegt, legt der Tester fest. Was der Ort schon sagt, wird nicht gemerkt."""
        path, before = self.cfg["mod_root"], self.edition
        if self._busy:
            refuse.why(self, "Ordner lassen sich erst ändern, wenn MIDAS fertig ist." if self._beside else "Ordner lassen sich erst ändern, wenn die laufende Arbeit fertig ist.")
            return False
        rows = {k: v for k, v in (self.cfg.get("edition_of") or {}).items() if k != locate.key(path)}
        self.cfg["edition_of"] = rows | {locate.key(path): ed}
        locate.choose(self.cfg["edition_of"])
        if ed != before:
            if locate.key(self.cfg.get(f"mod_{before}") or "?") == locate.key(path):      # sonst stünde derselbe Ordner für beide Fassungen
                self.cfg[f"mod_{before}"] = ""
            self.cfg[f"mod_{ed}"] = path
            if x := modlist.find(self.cfg.get(modlist.MODS) or [], path):
                x["kind"] = ed
            self.cfg["edition_log"] = (self.cfg.get("edition_log") or [[0, before]]) + [[time.time(), ed]]
        save_config(self.cfg)
        if ed != before:
            r, ver = self.report_page, pages.rp.mod_hash(self.version)
            started = self.case_started()
            self._forget_results()
            if started and r.status in cases.UNSENT and r.edition == before and r.vars["mod_version"].get() == ver:
                r.edition = ed
                self.save_case()
                r.preview()
            now = self.case_id(create=False)
            for c in self.known_cases:                       # Entwürfe mit genau dieser Version. Gemeldete bleiben, wie sie hinausgingen
                if c.id != now and not c.kind and not c.archived and c.status in cases.UNSENT and c.edition == before and c.since == ver:
                    cases.write_report(c.file, edition=ed)
            self.refresh_cases()
            self._show_mod()
            self.header.show(self._header_line())
            self.check_mod_version()
        return True

    def ask_what_it_is(self):
        """Der Ordner gilt nur wegen seines Orts als Beta, die Version ist aber veröffentlicht: einmal fragen, statt „Beta“ in den Bericht zu schreiben."""
        path, ver = self.cfg["mod_root"], pages.rp.mod_hash(self.version)
        if self._busy or self.batch or not ver or self.cfg.get("choose_level") or self.cfg.get("ask_edition") or self._asked_what == (path, ver) or locate.key(path) in locate.chosen or self.edition != locate.BETA:
            return
        shop = next((p for lib in locate.steam_libraries() if (p := lib / locate.WORKSHOP).is_dir()), None)
        if ver not in {*self.PUBLISHED, *self.repo.published} and not (shop and pages.rp.mod_hash(read_beta_version(shop)) == ver):
            return
        self._asked_what = (path, ver)
        self.declare(locate.PUBLIC if messagebox.askyesno("Welche Fassung ist das?", f"In deinem Ordner der Mod liegt die Version {ver}. Sie ist als öffentliche Fassung von STNH bekannt.\n\n{path}\n\nIst das die öffentliche Fassung? Bei „Nein“ gilt der Ordner als Beta. Ändern geht unter ⚙ Einstellungen, „Ordner“.", parent=self) else locate.BETA)

    def set_edition(self, ed: str) -> bool:
        path = self.editions().get(ed, "")
        if not path or not self.set_folder("mod_root", path):
            return False
        self.cfg["ask_edition"] = False
        save_config(self.cfg)
        return True

    def played(self):
        """Funktion: War zu einem Zeitpunkt die jetzige Fassung eingestellt?"""
        history, now = list(self.cfg.get("edition_log", [])), self.edition
        return lambda when: locate.edition_at(history, when, now) == now

    def misfit(self) -> str:
        """Hinweis, wenn die Mod für eine andere Spielversion gemacht ist."""
        have, want = pages.rp.game_version(Path(self.cfg["game_root"])), locate.supported(Path(self.cfg["mod_root"]))
        return "" if locate.fits(have, want) else f"⚠ Dein Spiel hat Version {have}, die Mod ist für {want} gemacht."

    @property
    def save_root(self) -> Path:
        return Path(self.cfg["save_root"])

    @property
    def expert(self) -> bool:
        """Nur hier gibt es KI, Testmod, MIDAS, Benchmarks und Lokalisierung (level.py)."""
        return self.mode == level.EXPERT

    def set_mode(self, mode: str):
        """Stufe wechseln. Es ändert sich nur, was zu sehen ist; der offene Fall bleibt."""
        if self.mode == "anfaenger" != mode:
            self.beginner.keep_typed()
        first = mode == level.EXPERT != self.mode and not self.cfg.get("setup_seen")
        self.mode = self.cfg["mode"] = mode
        save_config(self.cfg)
        full = (self.top_row, self.log_row, self.area_bar, self.second, self.strip, self.case_bar, self.hold)
        for w in (*full, self.beginner):
            w.pack_forget()
        if self.cfg.get("choose_level"):
            self.cards = setupwin.Cards(self, self._first_choice)
            self.cards.pack(fill="both", expand=True)
            self.btn_role.configure(text=self._role_text())
            return
        if mode == "anfaenger":                              # ohne KI: Ollama wird weder gesucht noch gestartet
            self.show_offer()
            self.header.show(self._header_line())
            self.header.hold(self.top_row)
            self.btn_role.configure(text=self._role_text())
            self.area_bar.pack(fill="x", padx=10)
            self.show_easy("case")
            return
        self.show_offer()
        self.header.show(self._header_line())
        self.header.hold(self.top_row)
        self.log_row.pack(side="bottom", fill="x")
        self.area_bar.pack(fill="x", padx=10)
        self.hold.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        for page in (self.page_loc, self.page_audit, self.page_text, self.page_test):
            self.main.tab(page, state="normal" if self.expert else "hidden")
        self._show_tasks_tab()
        self.area_bar.later()
        self.show_inside()
        self.shelf.show(self.expert)
        self._hints[1][0].configure(text=self.HINT_PICTURE if self.expert else self.HINT_PLAIN)
        if self._hints[2][0].winfo_manager():                # der Hinweis zum Auftrag gehört zu einem Feld, das es nur in „Experte“ gibt
            self._hints[-1][0].pack(**self._hints[-1][1]) if self.expert else self._hints[-1][0].pack_forget()
        self._ai_tabs()
        self.report_page.show_level()
        self.cases_page.show_level()
        self._show_edition()
        self.btn_role.configure(text=self._role_text())
        self.start_page.fill()                               # in „Experte“ gibt es mehr Karten
        self.report_page.preview()
        if self.expert and not getattr(self, "_engines_asked", False):      # sonst wird Ollama weder gesucht noch gestartet
            self._engines_asked = True
            self.after(300, self.refresh_engines)
        if first:
            self.after(200, lambda: setupwin.show(self))

    def _first_choice(self, mode: str):
        self.cfg["choose_level"] = False
        self.cards.destroy()
        self.set_mode(mode)
        self.go_to("start")
        modpanel.at_start(self)

    def _ai_tabs(self):
        """„KI-Analyse“ und „Fehleranalyse“: außerhalb von „Experte“ nur, wenn darin schon etwas steht. Eine vorhandene Analyse bleibt immer lesbar."""
        for t in (self.txt_bug_ai, self.txt_bug_de):
            page = t.master if t is self.txt_bug_ai else t.master.master
            want = "normal" if self.expert or bool(self._last_bug_analysis or self.txt_bug_ai.get("1.0", "2.0").strip()) else "hidden"
            if str(self.bug_nb.tab(page, "state")) != want:
                self.bug_nb.tab(page, state=want)

    @property
    def REVIEWERS(self) -> tuple[str, ...]:                  # noqa: N802
        """Wen der Tester benutzt. Gemini nur, wenn es eingerichtet ist. „automatisch“ prüft lokal und gibt Zweifelhaftes an ais.boss."""
        here = ais.used(self, ais.LOCAL)
        rows = (["lokal"] if here else []) + (["automatisch"] if here and ais.boss(self) else [])
        return (*rows, *(a.name for a in ais.table().values() if not ais.local(a.id) and ais.offered(self, a.id))) or ("lokal",)

    def reviewer(self) -> str:
        """Gewählter Prüfer, unabhängig von der Anzeigesprache."""
        i = self.cmb_reviewer.current()
        return self.REVIEWERS[i] if 0 <= i < len(self.REVIEWERS) else self.REVIEWERS[0]

    def cloud_changed(self):
        """Schlüssel eingetragen, gelöscht oder anderes Modell: Knopf und Prüfer ziehen nach."""
        names, now = self.REVIEWERS, self.cfg.get("review_engine", "lokal")
        self.cmb_reviewer.configure(values=[tr(x) for x in names])
        self.cmb_reviewer.current(names.index(now) if now in names else 0)
        for b in list(self.ai_parts):
            b.follow()
            b.show()
        for m in list(self.ai_menus):
            m.show()
        for engine in self.badges:                           # Schlüssel eingetragen oder gelöscht
            if ais.online(engine) and self.engines_known:
                on = ais.there(self, engine)
                self.say_badge(engine, f"● {ais.get(engine).name}: bereit" if on else f"○ {ais.get(engine).name}: nicht verbunden", self.pal["ok" if on else "warn"])
        self.shelf.show(self.expert)
        for engine, b in self.btn_cloud.items():
            shown = any(b in g for g in self.ai_row.groups)
            if self._own_button(engine) != shown:
                if shown:
                    self.ai_row.groups = [g for g in self.ai_row.groups if b not in g]
                    b.place_forget()
                else:
                    self.ai_row.groups.insert(2, (b,))
                self.ai_row.later()
        self.var_ai.set(self.ai_line())

    def ais_changed(self):
        """Andere Auswahl oder Reihenfolge in den Einstellungen."""
        if ais.ranked(self):                                 # der erste Prüfer ist jetzt der eingestellte, ohne einen gibt es keine Gegenprüfung
            rows = ais.chain(self)
            self.cfg["review"] = len(rows) > 1
            self.var_review.set(len(rows) > 1)
            self.cfg["review_engine"] = ais.get(rows[1]).name if len(rows) > 1 else self.cfg.get("review_engine", "lokal")
        save_config(self.cfg)
        self.cloud_changed()
        self.lbl_auto.configure(text=self.AUTO if self.REVIEWERS[:2] == ("lokal", "automatisch") else "")
        if hasattr(self, "cases_page"):
            self.cases_page.ais_changed()
        if ais.used(self, ais.LOCAL) and not self._engines[0]:
            self.refresh_engines()                           # wieder angehakt: nachsehen, ob Ollama da ist

    AUTO = "automatisch = lokal prüfen, Claude nur wenn uneindeutig"

    def _mark_language(self):
        for b in self.gears:
            b.configure(image=self._flags[lang.current])
        self._relabel_settings()

    def set_language(self, code: str):
        if code == lang.current:
            return
        rev = self.reviewer()
        lang.switch(code)
        self.area_bar.later()
        self.strip.later()
        for side in self.case_sides:
            side.relabel()
        self.cfg["lang"] = lang.current
        save_config(self.cfg)
        self._mark_language()
        self.header.show(self._header_line())
        self._on_engines(getattr(self, "_engines", ([], False)), self.engines_known)      # „kein Modell da“
        flow.renew(self)
        self.cmb_reviewer.configure(values=[tr(x) for x in self.REVIEWERS])
        self.cmb_reviewer.current(self.REVIEWERS.index(rev) if rev in self.REVIEWERS else 0)
        tables.relabel()
        # Listen neu füllen: ihre Zeilen enthalten übersetzte Wörter
        self._refresh_loc_langs()
        self._fill_saves(keep=True)
        self._fill_tree()
        for iid in self.bug_tree.table.rows():
            self.bug_tree.set(iid, "art", tr(self.bug_hits[int(iid)].art))
        self.refresh_cases()
        self.testmod_page.refresh()
        self.news_page.fill()
        self.text_page.relabel()
        self.log_page.refresh()
        self.log_page.fill()
        self.audit_page.relabel()
        self.audit_page.fill()
        self.cases_page.relabel()
        self.cases_page.fill()
        self.tasks_page.relabel()
        self.tasks_page.fill()
        self.btn_role.configure(text=self._role_text())
        if self._testplan and self._testplan.winfo_exists():
            self._testplan.fill()
        self.deps_page.fill()
        self.report_page.show_status()
        self.report_page.preview()
        self.beginner.relabel()
        if getattr(self, "_ver_win", None) and self._ver_win.winfo_exists():
            self._ver_win.destroy()
            self.show_versions()

    def show_newer(self, version: str):
        """Hinweis auf eine neue Version, in jeder Stufe oben. Leer = keiner."""
        self.newer = version
        self.btn_version.configure(text=f"⬆ {version}" if version else VERSION, style="SmallNew.TButton" if version else "Small.TButton")
        self.btn_version._tip.text = "Eine neue Version ist da. Ein Klick zeigt, was neu ist. Eingespielt wird erst danach, wenn du willst." if version else "Was ist neu?"
        self.beginner.show_newer(version)

    def show_versions(self):
        """Fenster mit allen Versionen des Werkzeugs und ihren Änderungen (aus versionen.json)."""
        if getattr(self, "_ver_win", None) and self._ver_win.winfo_exists():
            self._ver_win.lift()
            return
        try:
            data = json.loads((APP_DIR / "versionen.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            messagebox.showerror("Versionsgeschichte", f"versionen.json nicht lesbar: {exc}")
            return
        p = self.pal
        win = self._ver_win = tk.Toplevel(self)
        win.title("Versionsgeschichte")
        win.configure(bg=p["bg"])
        places.remember(self, win, "versions", (int(760 * self.scale), int(620 * self.scale)))
        win.transient(self)
        win.bind("<Escape>", lambda e: win.destroy())
        win.minsize(int(420 * self.scale), int(260 * self.scale))
        low = ttk.Frame(win, padding=8)
        low.pack(side="bottom", fill="x")
        ttk.Button(low, text="Schließen", command=win.destroy).pack(side="right")
        t = tk.Text(win, wrap="word", font=("Segoe UI", 10), relief="flat", padx=16, pady=12, borderwidth=0,
                    bg=p["field"], fg=p["fg"], highlightthickness=0)
        bars.upright(t)
        t.tag_configure("head", font=("Segoe UI", 12, "bold"), foreground=p["fg"], spacing1=12, spacing3=4)
        t.tag_configure("item", lmargin1=int(8 * self.scale), lmargin2=int(24 * self.scale), spacing3=3)
        for v in data:
            here = "   ◀ " + tr("installiert") if v["version"] == VERSION else ""
            t.insert("end", f"Version {v['version']}  ·  {v['datum']}{here}\n", "head")
            for item in v.get(lang.current) or v.get("en") or v["de"]:
                t.insert("end", f"•  {item}\n", "item")
        t.configure(state="disabled")

    # ======================================================================
    # Theme
    # ======================================================================
    @property
    def pal(self) -> dict:
        return look.palette(self.cfg["theme"])

    @property
    def dark(self) -> bool:
        return self.cfg["theme"] in look.DARK

    def apply_theme(self):
        """Nach einem Wechsel von Design, Form oder Größe alles. Sonst nur, was seit dem letzten Mal dazukam: Jedes Fenster ruft das beim Öffnen, und alles neu zu färben dauerte auf einem großen Bildschirm länger als das Fenster selbst."""
        now = self.cfg["theme"], self.cfg["form"], bool(self.cfg.get("safe_colours")), self.scale
        if now == self._worn:
            self._dress_new()
            return
        self._worn = now
        self._dress_all()

    def _fresh_ones(self, things) -> list:
        """Was noch nicht die Farben von jetzt trägt. Danach gilt es als gefärbt."""
        out = [w for w in things if getattr(w, "worn", None) != self._worn]
        for w in out:
            w.worn = self._worn
        return out

    def _dress_fields(self):
        p = self.pal
        for lb in self._fresh_ones(self.texts_extra):
            lb.configure(bg=p["field"], fg=p["fg"], selectbackground=p["sel"], selectforeground=p["selfg"])
        for t in self._fresh_ones(self.texts):
            t.configure(bg=p["field"], fg=p["fg"], insertbackground=p["fg"], selectbackground=p["sel"],
                        selectforeground=p["selfg"], highlightthickness=0)
            t.tag_configure("hit", background=p["hit"])
            t.tag_configure("head", foreground=p["fg"])

    def _dress_testplan(self):
        win = self._testplan
        if win and win.winfo_exists() and self._fresh_ones([win.tree]):
            win.panel.paint()
            for tag, colour in (("head", "fg"), (testplan.OK, "ok"), (testplan.BUG, "bad"), (testplan.SKIP, "muted"), (testplan.LATER, "warn")):
                win.tree.tag_configure(tag, foreground=self.pal[colour])

    def _dress_new(self):
        self._dress_fields()
        self._dress_testplan()
        for win in self._fresh_ones(self.windows()):
            self._dark_titlebar(win)
        for b in self._fresh_ones((*self.ai_parts, *self.ai_menus)):
            b.show()

    def _dress_all(self):
        glance.safe = bool(self.cfg.get("safe_colours"))
        p = self.pal
        self.look.apply()
        self.header.show(self._header_line())
        self.minsize(int(1000 * self.scale), int((650 + look.Header.HIGH * self.look.modern) * self.scale))
        zoom.clamp(self, self)
        self._dress_fields()
        trees = [self.tree, self.bug_tree, self.deps_page.tree] + ([self.testmod_page.tree] if hasattr(self, "testmod_page") else []) + \
            ([self.news_page.tree] if hasattr(self, "news_page") else []) + \
            ([self.text_page.tree] if hasattr(self, "text_page") else []) + ([self.log_page.tree] if hasattr(self, "log_page") else []) + \
            ([self.cases_page.tree] if hasattr(self, "cases_page") else []) + ([self.tasks_page.tree] if hasattr(self, "tasks_page") else []) + \
            ([self.audit_page.tree] if hasattr(self, "audit_page") else [])
        if self._devtalk and self._devtalk.winfo_exists():
            self._devtalk.fill()                             # die Nachrichten tragen ihre Farben selbst
        self._dress_testplan()
        tables.paint()                                       # neue Tabellen färben sich beim Entstehen selbst
        for tree in trees:
            for st, (_, light, dark, _) in STATUS_INFO.items():
                tree.tag_configure(st, background=dark if self.dark else light, foreground=p["fg"])
            for kind in ("Text", "Skript", "Event", "Objekt"):      # welche Art es ist, steht in der Spalte
                tree.tag_configure(kind, foreground=p["fg"])
            tree.tag_configure("Log", foreground=p["bad"])
            tree.tag_configure("FIRST", background=look.first(p), foreground=p["fg"])
        self.glance_box.show(self.glance_box.data)
        if hasattr(self, "cases_page"):
            self.cases_page.skin.later()
        self._show_mod()
        flow.renew(self)
        self._relabel_settings()
        for w in self._widgets(self):                        # schon einmal geöffnete Auswahllisten
            if isinstance(w, ttk.Combobox) and self.tk.eval(f"winfo exists {w}.popdown.f.l") == "1":
                self.tk.call(f"{w}.popdown.f.l", "configure", "-background", p["field"], "-foreground", p["fg"],
                             "-selectbackground", p["sel"], "-selectforeground", p["selfg"])
        for win in self._fresh_ones(self.windows()):
            self._dark_titlebar(win)
        self._on_engines(getattr(self, "_engines", ([], False)), self.engines_known)

    def _header_line(self) -> str:
        """Fassung, Mod- und Spielversion und die eigene Rolle für die Kopfzeile. Nur hier im Fenster, in Berichte kommt die Rolle nicht."""
        mod, game = pages.rp.mod_hash(read_beta_version(Path(self.cfg["mod_root"]))), pages.rp.game_version(Path(self.cfg["game_root"]))
        return " · ".join(x for x in (f"{tr('Beta') if self.edition == locate.BETA else tr('Öffentliche Fassung')} {mod}" if mod else "", f"Stellaris {game}" if game else "") if x) or "STNH"      # die Rolle steht rechts daneben

    def role_changed(self):
        self.header.show(self._header_line())
        self._show_mod()
        self.btn_role.configure(text=self._role_text())
        self._show_tasks_tab()
        self.start_page.fill()
        self.show_inside()                                   # Entwickler haben eine andere Reihenfolge und „Aufgaben“

    def _show_tasks_tab(self):
        on = role.of(self.cfg) == role.DEV
        if not on and self.main.select() == str(self.page_tasks):
            self.main.select(self.page_cases)
        self.main.tab(self.page_tasks, state="normal" if on else "hidden")

    @classmethod
    def _widgets(cls, w):
        for c in list(w.children.values()):                  # das Verzeichnis von tkinter: Tk nach jedem einzeln zu fragen kostet ein Vielfaches
            yield c
            yield from cls._widgets(c)

    def windows(self) -> list:
        """Alle Fenster, auch die, die zu einem anderen Fenster gehören."""
        return [self] + [w for w in self._widgets(self) if isinstance(w, tk.Toplevel)]

    def _new_window(self, e):
        """Jedes Fenster, sobald es erscheint. So kann kein neues vergessen werden."""
        if isinstance(e.widget, tk.Toplevel) and not e.widget.wm_overrideredirect():
            self._dark_titlebar(e.widget, False)
            brand.sharpen(e.widget, brand.chosen(self.cfg))
            zoom.clamp(self, e.widget)

    def _dark_titlebar(self, win, settle: bool = True):
        if sys.platform != "win32":
            return
        try:
            import ctypes
            if settle:
                win.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(win.winfo_id())
            val = ctypes.c_int(1 if self.dark else 0)
            for attr in (20, 19):  # DWMWA_USE_IMMERSIVE_DARK_MODE (neu/alt)
                ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(val), ctypes.sizeof(val))
        except (AttributeError, OSError):
            pass

    def reset_look(self):
        """Farbe, Form, Icon, Größe und Fensterplätze wie beim ersten Start. Alles andere bleibt."""
        for key in ("zoom", "testplan_window", "testplan_scale", "testplan_zoomed", "testplan_monitor", "testplan_note", "testplan_list", "testplan_wide", "tab_widths"):
            self.cfg.pop(key, None)
        if isinstance(self.cfg.get("windows"), dict):
            self.cfg["windows"].clear()                      # dasselbe Verzeichnis, offene Fenster schreiben weiter hinein
        self.set_icon(DEFAULTS["icon"])
        self.set_theme(*look.FIRST)

    def set_icon(self, which: str):
        self.cfg["icon"] = which
        save_config(self.cfg)
        brand.dress(self, brand.chosen(self.cfg), every=True)
        for win in self.windows():                           # auch schon offene, sonst zeigte die Taskleiste das alte
            brand.sharpen(win, brand.chosen(self.cfg))
        self.header.draw()
        threading.Thread(target=brand.relink, args=(brand.chosen(self.cfg),), daemon=True).start()

    def set_theme(self, name: str = "", form: str = ""):
        """Farbe, Form oder beides."""
        self.cfg["theme"], self.cfg["form"] = name or self.cfg["theme"], form or self.cfg["form"]
        save_config(self.cfg)
        self._recolour()

    def set_safe_colours(self, on: bool):
        """Für Menschen mit Rot- oder Grünschwäche, unabhängig vom Design."""
        self.cfg["safe_colours"] = on
        save_config(self.cfg)
        self._recolour()

    def _recolour(self):
        self.apply_theme()
        self.area_bar.later()
        self.strip.later()
        self.report_page.preview()                           # Ampel und Hinweise tragen ihre Farbe selbst
        for side in self.case_sides:
            side.relabel()
        self.show_earlier()
        if self.mode == "anfaenger":
            self.beginner.relabel()

    # ======================================================================
    # Layout
    # ======================================================================
    def _build(self):
        # Der Kopf: links Mod und Fassung oder was gerade läuft, rechts Suche, Rolle, Hilfe und Einstellungen. Bei „Eckig“ und „Rund“ liegt er auf dem Nachtblau (look.Header)
        top = self.top_row = ttk.Frame(self, padding=(10, 5, 10, 4), style="Sky.TFrame")
        near = int(4 * self.scale)
        self.var_mod = tk.StringVar(value=self.cfg["mod_root"])
        self.var_game = tk.StringVar(value=self.cfg["game_root"])
        self._flags = {code: lang.flag(self, code, int(14 * self.scale)) for code in lang.LANGS}   # Referenz halten
        self._settings = self._testplan = self._devtalk = None
        self.gears: list[ttk.Button] = []
        self.newer = ""                                      # neuere Version, von der das Paket weiß (newversion.tell)
        self.shelf = level.Shelf()                           # was es nur in „Experte“ gibt
        self.outlets = level.Shelf()                         # was es nur mit Discord gibt
        self.gear(top, style="Sky.TButton").pack(side="right")
        self.help_button(top, style="Sky.TButton").pack(side="right", padx=near)
        self.btn_role = tip(ttk.Menubutton(top, style="Sky.TMenubutton"), "Wer du bist und wie viel du siehst. Die Orte bleiben in jeder Stufe dieselben.")
        self.btn_role.log_name = "Rolle und Stufe"
        self.btn_role.menu = tables.new_menu(self.btn_role)
        self.btn_role.menu.configure(postcommand=self._fill_role)
        self.btn_role.configure(menu=self.btn_role.menu)
        self.btn_role.pack(side="right")
        self.var_find = tk.StringVar()
        self.ent_find = ttk.Entry(top, textvariable=self.var_find, width=20, style="Sky.TEntry")
        self.ent_find.log_name = "Suche oben"
        self.ent_find.pack(side="right", padx=near)
        pages.ReportPage._placeholder(self.ent_find, self.var_find, "🔍 Suchen")
        self.find_box = suggestbox.Box(self, self.ent_find, lambda text: finder.find(self, text), lambda key: finder.go(self, key), least=2)
        self.lbl_mod = ttk.Label(top, cursor="hand2", style="Sky.TLabel")        # Ordner ändern: ⚙ Einstellungen, ein Klick öffnet gleich den Bereich
        self.lbl_mod.bind("<Button-1>", lambda e: self.show_settings("folders"))
        self.tip_mod = tip(self.lbl_mod, "")._tip             # der ganze Pfad
        self.var_mod.trace_add("write", lambda *_: self._show_mod())
        self.var_info = tk.StringVar(value="Bereit.")
        self.btn_cancel = ttk.Button(top, text="⏹ Abbrechen", style="SkyStop.TButton", command=self.cancel, state="disabled")      # beide nur zu sehen, solange etwas läuft
        self.btn_side = ttk.Button(top, text="", style="Sky.TButton", command=self.side_go)      # nur zu sehen, solange etwas nebenher läuft
        for kind in ("TButton", "TMenubutton"):
            self.bind_class(kind, "<Button-1>", self._why_held, add="+")
        self.progress = ttk.Progressbar(top, mode="indeterminate", length=int(20 * self.scale))
        flow.Wrap(top, self.scale)
        self._cancel = False
        self._sock = None        # Verbindung der laufenden Ollama-Anfrage
        self._proc = None        # laufender Claude- oder Codex-Prozess
        self._pictures: list = []                             # Bilder, die Codex mit der nächsten Anfrage bekommt

        # Protokoll und Debug-Verlauf haben eigene Fenster (logwin.py). Beide öffnen sich unten rechts, der Debug-Verlauf auch aus „Problem melden“ und über die Suche oben.
        logf = self.log_row = ttk.Frame(self, padding=(10, 0, 10, 6))
        logf.pack(side="bottom", fill="x")
        self.log_windows: dict[str, logwin.Window] = {}
        self.tool_failed = False                             # Programmfehler in diesem Lauf: der Knopf fällt auf
        self.btn_version = tip(ttk.Button(logf, text=VERSION, style="Small.TButton", command=lambda: newversion.show(self) if self.newer else self.show_versions()), "Was ist neu?")
        self.btn_version.pack(side="right", padx=(6, 0))
        self.btn_trouble = tip(ttk.Button(logf, text="🛠 Problem melden", style="Small.TButton", command=self.show_trouble),
                               "Etwas am Werkzeug selbst stimmt nicht? Nichts wird von selbst verschickt.")
        self.btn_trouble.pack(side="right", padx=(6, 0))
        self.btns_log = []
        for sign, name, hint, what in (("🩺", "Debug-Verlauf", "Debug-Verlauf: was du bedient hast und was im Hintergrund läuft.", "trace"), ("🗒", "Protokoll", "Protokoll: alle Meldungen seit dem Start.", "log")):
            b = tip(ttk.Button(logf, text=sign, width=3, style="Small.TButton", command=lambda what=what: logwin.show(self, what)), hint)
            b.log_name = name                                # im Debug-Verlauf steht der Name, nicht das Zeichen
            b.pack(side="right", padx=(6, 0))
            self.btns_log.append(b)
        self.badges: dict[str, ttk.Label] = {}               # jede KI, die der Tester benutzt, mit ihrem Zustand als Wort und Zeichen
        for a in reversed(list(ais.table().values())):
            self.badges[a.id] = lbl = ttk.Label(logf, text=f"{'Ollama' if ais.local(a.id) else a.name}: ?", style="Badge.TLabel")
            lbl.pack(side="right")
        self.lbl_claude, self.lbl_ollama = self.badges[ais.CLAUDE], self.badges[ais.LOCAL]
        for engine, badge in self.badges.items():
            badge.gate = lambda engine=engine: ais.used(self, engine)
        self.shelf.add(*self.badges.values())
        self.badge_said: dict[str, str] = {}                # der ganze Satz, im schmalen Fenster steht nur das Zeichen und der Name da
        self.badge_tips = {}
        for engine, badge in self.badges.items():
            self.badge_tips[engine] = tip(badge.configure(cursor="hand2") or badge, "")._tip
            badge.bind("<Button-1>", lambda e, engine=engine: setupwin.show(self, engine if engine == ais.CHATGPT else aibutton.lacks(self, engine) or engine))
        for seq in ("<Configure>", "<Map>"):                 # auch, wenn das Fenster erst später zu sehen ist
            logf.bind(seq, lambda e: e.widget is logf and self.fit_badges(), add="+")
        self._wrapped(ttk.Label(logf, textvariable=self.var_info, style="Muted.TLabel")).pack(side="left", fill="x", expand=True)
        self.txt_log = tk.Text(logf, undo=False)             # sammelt nur, zu sehen ist sie im Fenster „Protokoll“
        self.var_info.trace_add("write", lambda *_: self._log_status(self.var_info.get()))

        self.hold = flow.Hold(self)                          # beim Ziehen am Fenster ordnet sich der Inhalt erst, wenn kurz Ruhe ist
        self.main = self.hold.hold(ttk.Notebook(self.hold, style="Bare.TNotebook", takefocus=0))      # die Reiter selbst zeigt tabstrip.Strip
        self.hold.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        page_loc = self.page_loc = flow.Back(self.main, (0, 6, 0, 0))
        page_bug = self.page_bug = flow.Back(self.main, (0, 6, 0, 0))
        self.page_rep = flow.Back(self.main, (0, 6, 0, 0))
        page_test = self.page_test = flow.Back(self.main, (0, 6, 0, 0))
        # Reihenfolge = Arbeitsablauf: finden -> testen -> melden
        self.main.add(page_bug, text="  🔎 Fehlersuche  ")
        self.main.add(page_loc, text="  🌐 Lokalisierung  ")
        page_log = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(page_log, text="  📄 Log-Fehler  ")
        page_audit = self.page_audit = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(page_audit, text="  🧩 Events & Flags  ")
        self.page_text = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(self.page_text, text="  👁 Texte & Vorschau  ")
        self.main.add(page_test, text="  🧪 Testmod  ")
        self.main.add(self.page_rep, text="  📝 Bugreport  ")
        self.page_cases = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(self.page_cases, text="  📋 Meldungen  ")
        self.page_tasks = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(self.page_tasks, text="  ✅ Aufgaben  ")      # nur für Entwickler
        self.page_news = flow.Back(self.main, (0, 6, 0, 0))
        self.main.add(self.page_news, text="  🔄 Mod-Versionen  ")
        self.page_start = flow.Back(self.main)
        self.main.add(self.page_start, text="  🏠 Start  ")      # hinten im Buch, vorn in der Leiste. main() öffnet sie
        self.case_sides = [caseview.Side(self, p) for p in (page_bug, self.page_rep)]      # links auf beiden Seiten des Falls, was er schon hat
        self._build_bug_page(self.case_sides[0].body)
        self._build_loc_page(page_loc)
        self.app_dir = APP_DIR
        self.report_page = pages.ReportPage(self, self.case_sides[1].body)
        self.cases_page = casespage.CasesPage(self, self.page_cases)
        self.tasks_page = tasks.Page(self, self.page_tasks)
        self.audit_page = auditpage.AuditPage(self, page_audit)
        self.page_log, self.log_page = page_log, logpage.LogPage(self, page_log)
        self.testmod_page = pages.TestmodPage(self, page_test)
        self.news_page = pages.NewsPage(self, self.page_news)
        self.text_page = textpage.TextPage(self, self.page_text)
        self.beginner = beginner.BeginnerPage(self)
        self.start_page = start.Page(self, self.page_start)
        self.show_outlets()
        self.spell = spell.Watch(self)
        for t in (self.txt_desc, *self.report_page.txt.values()):
            self.spell.text(t)
        for e in (self.ent_title, *(self.report_page.entries[k] for k in ("title", "title_en", "what_where", "recent_action"))):
            self.spell.entry(e)
        flow.everywhere(self.main, self.scale)
        self.main.bind("<<NotebookTabChanged>>", lambda e: self._tab_changed())
        self.areas = areas.Areas(self, {k: str(p) for k, p in {"bug": page_bug, "loc": page_loc, "log": page_log, "audit": page_audit, "text": self.page_text, "test": page_test, "rep": self.page_rep, "cases": self.page_cases, "tasks": self.page_tasks, "start": self.page_start,
                                                               "news": self.page_news}.items()})
        self.area_bar = tabstrip.Strip(self, self.areas, style="Area.TLabel")
        self.strip = tabstrip.Strip(self, areas.Inside(self.areas))      # was im offenen Bereich liegt
        self.second = ttk.Frame(self)                        # feste Höhe, siehe _second_high
        self.second.pack_propagate(False)
        self.case_bar.bind("<Configure>", lambda e: e.widget is self.case_bar and self._second_high(), add="+")      # im schmalen Fenster bricht sie um
        self.main.bind("<<NotebookTabChanged>>", lambda e: self.show_inside(), add="+")
        self.show_inside()

    def _model_row(self, parent):
        """Modell und Benchmarks dort, wo die lokale KI gebraucht wird. Dazu stehen beide unter ⚙ Einstellungen, „KI“."""
        row = self.model_row = ttk.Frame(parent)
        row.pack(fill="x", pady=(0, 4))
        name = ttk.Label(row, text="Modell:")
        name.pack(side="left")
        self.cmb_model = ttk.Combobox(row, width=20, values=[self.cfg["ollama_model"]])
        self.cmb_model.set(self.cfg["ollama_model"])
        self.cmb_model.pack(side="left", padx=int(4 * self.scale))
        tip(self.cmb_model, "Lokales Modell.")
        self.cmb_model.bind("<Button-1>", self._model_clicked, add="+")
        again = tip(ttk.Button(row, text="↻", width=3, command=self.refresh_engines), "Lokale KI und Claude neu suchen.")
        again.pack(side="left")
        bench_ = tip(ttk.Button(row, text="📊 Benchmarks", command=self.show_bench), "Wie gut arbeiten die lokalen KIs? Fälle mit bekannter Lösung.")
        bench_.pack(side="left", padx=int(4 * self.scale))
        for w in (row, bench_, self.cmb_model, name):
            w.gate = lambda: ais.used(self, ais.LOCAL)
        again.gate = lambda: bool(ais.order(self))
        self.shelf.add(row, bench_, again, self.cmb_model, name)

    def show_moved(self):
        """Wo das Frühere jetzt ist, auch später noch."""
        movedwin.Window(self)

    def show_bench(self):
        return benchpage.show(self)

    def show_log(self):
        return logwin.show(self, "log")

    @property
    def spots(self) -> list[finder.Spot]:
        if not getattr(self, "_spots", None):
            self._spots = finder.spots(self)
        return self._spots

    LATER = "Das gibt es ab der Stufe „Fortgeschritten“. Die Stufe stellst du oben rechts um."

    def easy_at(self) -> str:
        """Wo ist ein Anfänger gerade?"""
        return "start" if self.hold.winfo_manager() else "cases" if self.beginner.listed else "case"

    def show_easy(self, key: str):
        """Die drei Orte für Anfänger: Start, der geführte Bericht und die eigenen Meldungen."""
        b, fresh = self.beginner, not self.beginner.winfo_manager()
        if key == "start":
            if b.winfo_manager():
                b.keep_typed()
                b.pack_forget()
            self.keep_case()
            self.hold.pack(fill="both", expand=True, padx=10, pady=(0, 10))
            if self.start_page.shown():
                self._tab_changed()
            else:
                self.main.select(self.page_start)
        else:
            self.hold.pack_forget()
            if fresh:
                b.pack(fill="both", expand=True)
                b.enter()
            if key == "cases" and not b.listed:
                b.show_list()
            elif key == "case" and b.listed:
                b.go(b.step)
        self.area_bar.later()

    def go_to(self, key: str):
        """Eine Seite oder ein Fenster der Bereiche (areas.py), auch von der Suche und der Startseite aus."""
        if self.mode == "anfaenger":
            if key in ("start", "bug", "rep", "cases"):
                return self.show_easy("case" if key in ("bug", "rep") else key)
            return self.var_info.set(self.LATER)
        item = self.strip.book.items[key]
        return self.open_item(key) if item.window else self.main.select(self.areas.pages[key])

    def show_tasks(self, who: str = tasks.ALL, status: str = ""):
        """„Aufgaben“, gleich gefiltert. status: wie im Berichte-Repo"""
        self.go_to("tasks")
        if self.main.select() == str(self.page_tasks):
            self.tasks_page.only(who, status)

    def show_cases(self, col: str, values: tuple[str, ...]):
        """„Meldungen“, gleich gefiltert. Über der Liste steht, was gefiltert ist."""
        self.go_to("cases")
        if self.mode != "anfaenger":
            t = self.cases_page.tree.table
            t.clear()
            t.pick(col, set(values))

    def _role_text(self) -> str:
        if self.dev_level or self.cfg.get("choose_level"):      # beim ersten Start ist noch keine Stufe gewählt
            return f"👤 {tr(role.ROLES[role.of(self.cfg)])}"
        return f"👤 {tr(role.ROLES[role.of(self.cfg)])} · {tr(MODES[self.mode])}"

    @property
    def dev_level(self) -> bool:
        """Versuch: „Entwickler“ als eigene Stufe. Es ist dieselbe Ansicht wie Rolle Entwickler in „Experte“, nur ein anderer Weg dorthin."""
        return self.cfg.get(role.LEVEL) is True and role.of(self.cfg) == role.DEV and self.expert

    def choose_level(self, key: str):
        """Aus dem Menü oben. role.DEV gibt es dort nur mit dem Versuch."""
        if key == role.DEV:
            if role.of(self.cfg) != role.DEV:
                self.cfg[role.BEFORE] = role.of(self.cfg)
            self.set_role(role.DEV)
            self.set_mode("experte")
            return
        if self.dev_level:                                   # wieder hinaus: Es gilt die Rolle von vorher
            self.set_role(self.cfg.get(role.BEFORE) if self.cfg.get(role.BEFORE) in role.ROLES else role.TESTER)
        self.set_mode(key)

    def _fill_role(self):
        m = self.btn_role.menu
        m.delete(0, "end")
        m.now = tk.StringVar(m, role.DEV if self.dev_level else self.mode), tk.StringVar(m, role.of(self.cfg))
        for key, name in (MODES | ({role.DEV: role.ROLES[role.DEV]} if self.cfg.get(role.LEVEL) is True else {})).items():
            m.add_radiobutton(label=tr(name), value=key, variable=m.now[0], command=lambda key=key: self.choose_level(key))
        m.add_separator()
        for key, name in role.ROLES.items():
            m.add_radiobutton(label=tr(name), value=key, variable=m.now[1], command=lambda key=key: self.set_role(key))

    def set_role(self, key: str):
        self.cfg["role"] = key
        self.save_cfg()
        self.role_changed()

    def show_inside(self):
        """Was in der zweiten Zeile steht: die Einträge des Bereichs, oder im Fall der nächste Schritt."""
        there = self.mode != "anfaenger" and bool(self.area_bar.winfo_manager())
        if there and not self.second.winfo_manager():
            self.second.pack(fill="x", padx=10, pady=(int(4 * self.scale) if self.look.modern else 0, 0), after=self.area_bar)
        elif not there:
            self.second.pack_forget()
        case = there and self.areas.now().key == "case"      # im Fall steht hier der nächste Schritt
        for w, on in ((self.case_bar, case), (self.strip, there and self.strip.book.needed())):
            if on and not w.winfo_manager():
                w.pack(in_=self.second, fill="x")
                w.lift(self.second)
            elif not on:
                w.pack_forget()
        self._second_high()
        self.area_bar.later()
        self.strip.later()

    def _second_high(self):
        """Die Zeile ist überall gleich hoch, auch wo nichts darin steht. Sonst bekäme jede Seite beim Wechsel zweimal eine neue Größe, und auf einem großen Bildschirm kostet das jedes Mal fast eine Sekunde."""
        high = max(*(x.winfo_reqheight() for x in self.strip.labels.values()), self.case_bar.winfo_reqheight() if self.case_bar.winfo_manager() else 0, *(x.winfo_reqheight() for x in self.case_bar.winfo_children()))
        if self.winfo_pixels(self.second.cget("height")) != high:
            self.second.configure(height=high)

    def strip_german(self, page: str) -> str:
        return next((t for nb, child, t in reversed(lang._tabs) if nb is self.main and str(child) == page), "")

    def open_item(self, key: str):
        """Einträge der Bereiche, die ein eigenes Fenster haben."""
        return {"plan": self.show_testplan, "plays": self.show_plays, "midas": lambda: sweep.show(self), "vanilla": lambda: stellaris.show(self)}[key]()

    def more_of_this(self):
        """Der leise Hinweis „Mehr in „Experte““: dieselbe Stelle, nur mit allem."""
        self.set_mode("experte")
        self.var_info.set("Stufe „Experte“. Zurück geht es oben rechts.")

    def _textbox(self, parent, height=20, mono=True) -> tk.Text:
        frame = self.look.frame(parent)
        t = tk.Text(frame, wrap="word", font=("Consolas", 10) if mono else ("Segoe UI", 10), height=height,
                    relief="flat", padx=8, pady=6, undo=True, borderwidth=0)
        bars.upright(t)
        tabkey.field(t)
        t.tag_configure("head", font=("Segoe UI", 10, "bold"))
        self.texts.append(t)
        return t

    SHORT = 180                                              # bis zu dieser Breite stehen Angaben fester Länge mittig: Status, Art, Datum, Zahlen

    def _tree(self, parent, cols, sort: bool = True, wide: bool = True, name: str = "", left: tuple = (), picks: tuple = (), count: bool = False) -> ttk.Treeview:
        """wide=False: ohne waagerechten Rollbalken, die Spalten schrumpfen mit dem Fenster. name: für gemerkte Breiten. left: Spalten, die trotzdem links stehen. picks: Spalten zum Filtern.
        count: Zeile darunter mit der Anzahl."""
        frame = self.look.frame(parent)
        tree = ttk.Treeview(frame, columns=[c[0] for c in cols], show="headings", selectmode="extended")
        for cid, title, width, stretch in cols:
            tree.heading(cid, text=title)
            tree.column(cid, width=int(width * self.scale), minwidth=int(60 * self.scale), stretch=stretch,
                        anchor="w" if stretch or width > self.SHORT or cid in left else "center")
        bars.upright(tree)
        frame.pack(fill="both", expand=True)
        tables.Table(tree, sort, name)
        if wide:
            widetable.Wide(tree, self.scale)
        if picks:
            tree.table.offer(*picks)
        if count:
            tree.table.counted()
        return tree

    @staticmethod
    def _wrapped(label: ttk.Label) -> ttk.Label:
        """Zeilenumbruch passend zur Breite, auch wenn sich das Fenster ändert."""
        label.configure(wraplength=300, justify="left")      # klein anfangen: sonst drückt der Text die Spalte auseinander
        now, before, at = 300, 0, 0.0

        def fit(e):
            """Ein anderer Umbruch kann die Breite ändern und die Breite wieder den Umbruch. Damit das nie im Kreis läuft und das Fenster stillsteht, geht es nicht gleich wieder zurück zur breiteren Fassung."""
            nonlocal now, before, at
            want, t = max(e.width - 4, 200), time.monotonic()
            if want == now or want == before and want > now and t - at < 1:
                return
            now, before, at = want, now, t
            label.configure(wraplength=want)
        label.bind("<Configure>", fit)
        return label

    def _ai_buttons(self, parent, go, cmd_copy, more=lambda row: None):
        """go(KI). cmd_copy: ein Befehl oder {Name: Befehl} für ein Menü. more(Reihe): weitere Knöpfe anfügen. Was nicht nebeneinander passt, kommt in die nächste Reihe."""
        outer = ttk.Frame(parent)
        outer.pack(fill="x", pady=(0, 6))
        badge = ttk.Label(outer, text="", style="Badge.TLabel")
        badge.pack(side="right", anchor="n")
        row = flow.Flow(outer, self.scale)
        row.pack(side="left", fill="x", expand=True)
        pair = aibutton.Pair(row, self, "🖥  Lokal analysieren", "☁  Mit Claude analysieren", go)
        for b in pair.parts:
            row.add(b)
        self.shelf.add(*pair.parts)
        if isinstance(cmd_copy, dict):
            b3 = ttk.Menubutton(row, text="📋 Prompt kopieren")
            b3.menu = tables.new_menu(b3)

            def fill():
                b3.menu.delete(0, "end")
                b3.menu.configure(**{k: self.pal[v] for k, v in (("bg", "field"), ("fg", "fg"), ("activebackground", "sel"), ("activeforeground", "selfg"))})
                for name, command in cmd_copy.items():
                    b3.menu.add_command(label=tr(name), command=command)
            b3.menu.configure(postcommand=fill)
            b3.configure(menu=b3.menu)
        else:
            b3 = ttk.Button(row, text="📋 Prompt kopieren", command=cmd_copy)
        row.add(b3)
        more(row)
        return pair.first, pair.second, badge

    def _more_ai(self, row):
        self.btn_paste = tip(ttk.Button(row, text="📥 KI-Antwort einfügen …", command=self.paste_answer), "Eine Antwort aus dem Browser in diesen Fall holen und ohne KI prüfen.")
        row.add(self.btn_paste)
        self.ai_row = row
        self.btn_cloud = {}
        for p in (a for a in ais.table().values() if a.id not in (ais.LOCAL, ais.CLAUDE)):      # zu sehen erst, wenn sie eingerichtet ist
            b = self.btn_cloud[p.id] = tip(aibutton.Button(row, self, p.id, fixed=True, text=f"☁  Mit {p.name} analysieren", command=lambda e=p.id: self.analyse_bug(e)), "Mit deinem eigenen Schlüssel. Sieht selbst in Mod und Grundspiel nach, liest nur." if ais.online(p.id) else "Über Codex, mit deinem ChatGPT-Konto. Sieht selbst in Mod und Grundspiel nach, liest nur.")
            b.bind("<Configure>", lambda e: row.later(), add="+")
            if self._own_button(p.id):
                row.groups.insert(2, (b,))

    def _own_button(self, engine: str) -> bool:
        """Mit eigener Reihenfolge steht sie im Menü „Andere KI“ oder ist selbst die Hauptkraft."""
        return ais.there(self, engine) and ais.used(self, engine) and not ais.ranked(self)

    def paste_answer(self):
        win = next((w for w in self.winfo_children() if isinstance(w, paste_box.Window)), None)
        if win and win.case == self.case_id(create=False):
            win.lift()
            win.txt.focus_set()
            return win
        if not self.txt_desc.get("1.0", "end").strip():
            self.notice("Fehlersuche", "Bitte zuerst den Fehler beschreiben.")
            return None
        return win or paste_box.Window(self)

    def engine_name(self, engine: str) -> str:
        return self._pasted_by if engine == "paste" and self._pasted_by else a.name if (a := ais.get(engine)) else engine

    def _report_tab(self, nb, title: str = "Bugreport") -> tuple[tk.Text, tk.Text]:
        rep = ttk.Frame(nb, padding=6)
        nb.add(rep, text=title)
        ttk.Label(rep, text="Für dich (Deutsch)", style="Head.TLabel").pack(anchor="w", pady=(0, 2))
        de = self._textbox(rep, height=10)
        de.master.pack(fill="both", expand=True)
        row = ttk.Frame(rep)
        row.pack(fill="x", pady=(8, 2))
        ttk.Label(row, text="Für Discord (English)", style="Head.TLabel").pack(side="left")
        en = self._textbox(rep, height=10)
        ttk.Button(row, text="📋 Kopieren", command=lambda: self.copy_text(en)).pack(side="right")
        en.master.pack(fill="both", expand=True)
        return de, en

    HINT_PICTURE = ("Ablauf: Im Spiel Win + Shift + S → Bereich wählen → hier „Bild aus Zwischenablage“. "
                    "Das lokale Bildmodell liest Event-ID und Text heraus und schreibt sie in die "
                    "Beschreibung. Danach „Im Mod suchen“.")
    HINT_PLAIN = "Ablauf: Im Spiel Win + Shift + S → Bereich wählen → hier „Bild aus Zwischenablage“. Den wichtigsten Text aus dem Bild bitte in die Beschreibung tippen. Danach „Im Mod suchen“."

    # ---------- Seite: Fehlersuche ----------
    def _build_bug_page(self, page):
        pan = ttk.PanedWindow(page, orient="horizontal")
        panes.Panes(pan, self.scale)
        pan.pack(fill="both", expand=True)
        left = flow.Back(pan, (0, 0, 6, 0))
        right = flow.Back(pan, (6, 0, 0, 0))
        pan.add(left, weight=1)
        pan.add(right, weight=1)

        self.column = column.Column(left, self.scale, self.cfg.get("bug_column"), self._column_drawn)
        first, extras, second, third = self.column.parts     # Beschreibung | Bilder und Spielstände | Suche und Auftrag | Treffer
        self.case_bar = caseview.Bar(self, ((lambda: "↗ Vorschlag dazu öffnen" if suggest.find(self.SUGGESTIONS, self._to_suggestion) else "💡 Aus diesem Fall …", lambda: digest.to_suggestion(self)), ("💡 Kein Fehler? Neuer Vorschlag", self.new_suggestion), None,
                                            ("ⓘ Hinweistexte zeigen oder ausblenden", lambda: self._fold("hints")), ("📂 Debug", self.open_debug), None,
                                            ("🗄 Ins Archiv verschieben …", self.archive_case), ("🗑 Verwerfen", self.discard_case)))
        self.cmb_cases = self.case_bar.cmb
        self.cmb_cases.log_value = lambda: self._case_files[i].stem if 0 <= (i := self.cmb_cases.current()) < len(self._case_files) else "keiner"
        self.known = cases.CaseIndex(self.CASES)
        self.repo = reposync.Store(APP_DIR / "staende" / "repo.json")
        self.known_cases: list[cases.Case] = []
        self.refresh_cases()
        self.var_earlier = tk.StringVar()
        self.lbl_earlier = ttk.Label(left, textvariable=self.var_earlier, wraplength=int(600 * self.scale), justify="left")
        self.column.pack(fill="both", expand=True)
        self.column.greedy = (0,)
        left = first
        self.steps = steps.Heads()
        head = self.steps.add(left, 1)
        head.pack(fill="x")
        self.btn_hints = tip(ttk.Button(head, text="ⓘ", width=3, command=lambda: self._fold("hints")), "Hinweistexte zeigen oder ausblenden.")
        self.btn_hints.pack(side="right")
        self._hints: list[tuple[ttk.Label, dict]] = []       # Hinweistext und wo er hinkommt

        def hint(text: str, after, **pack):
            label = ttk.Label(after.master, style="Muted.TLabel", justify="left", text=text)
            self._hints.append((label, {"after": after, "anchor": "w", **pack}))
            self.column.labels.append(label)
        hint("Tipp: Mit Win + H diktieren. Spielbegriffe so schreiben, wie sie im Spiel stehen "
             "(deutsch oder englisch), gern in „Anführungszeichen“.", head, pady=(0, 4))
        row = ttk.Frame(left)
        row.pack(fill="x", pady=(0, 4))
        ttk.Label(row, text="Titel:").pack(side="left")
        self.var_title = tk.StringVar()                      # dasselbe Feld wie im Bugreport
        self.ent_title = ttk.Entry(row, textvariable=self.var_title)
        self.ent_title.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.lbl_title = pages.ReportPage._placeholder(self.ent_title, self.var_title, "")      # grau: was gilt, solange es leer ist
        self.txt_desc = self._textbox(left, height=4, mono=False)
        self.txt_desc.master.pack(fill="both", expand=True, pady=(0, 4))

        left = extras
        self.steps.add(left, 2).pack(fill="x", pady=(4, 0))
        img_row = ttk.Frame(left)
        img_row.pack(fill="x", pady=(2, 0))
        self.btn_clip = ttk.Button(img_row, text="📋 Bild aus Zwischenablage", command=self.image_from_clipboard)
        self.btn_clip.pack(side="left")
        ttk.Button(img_row, text="🖼 Datei …", command=self.pick_image).pack(side="left", padx=6)
        self.btn_read_img = aibutton.Button(img_row, self, aibutton.PICTURE, text="👁 Bild lesen", command=self.read_image)
        self.btn_read_img.pack(side="left")
        self.shelf.add(self.btn_read_img)
        tip(ttk.Button(img_row, text="✕", width=3, command=self.clear_image), "Bild entfernen.").pack(side="left", padx=6)
        self.images: list[Path] = []                         # alle Bilder des Falls, var_image ist das gezeigte
        self.var_image, self.var_image_no = tk.StringVar(value=""), tk.StringVar(value="")
        self.btns_image = [tip(ttk.Button(img_row, text="◀", width=3, command=lambda: self.next_image(-1)), "Bild davor."),
                           tip(ttk.Button(img_row, text="▶", width=3, command=lambda: self.next_image(1)), "Nächstes Bild.")]
        ttk.Label(img_row, textvariable=self.var_image_no, style="Muted.TLabel").pack(side="right")
        self.btn_thumb = tip(ttk.Button(img_row, text="▾ Vorschau", command=lambda: self._fold("thumb")), "Vorschau des Bildes zeigen oder ausblenden.")
        self._img_row, self.box_thumb = img_row, ttk.Frame(left)      # Vorschau, ohne Bild ausgeblendet: spart Platz
        self.lbl_thumb = ttk.Label(self.box_thumb)
        self.lbl_thumb.pack(anchor="w", pady=(4, 0))
        ttk.Label(self.box_thumb, textvariable=self.var_image, style="Muted.TLabel").pack(anchor="w")
        self._thumb_shown = True
        hint(self.HINT_PICTURE, img_row, pady=(2, 0))

        sv = ttk.Frame(left)
        sv.pack(fill="x", pady=(8, 0))
        self.btn_saves = ttk.Button(sv, text="💾 Spielstände auswerten …", command=self.compare_saves)
        self.btn_saves.pack(side="left")
        self.var_saves = tk.StringVar(value=self.SAVES_HINT)
        self._wrapped(ttk.Label(sv, textvariable=self.var_saves, style="Muted.TLabel")).pack(side="left", fill="x", expand=True, padx=8)

        left = second
        self.steps.add(left, 3).pack(fill="x")
        row = ttk.Frame(left)
        row.pack(fill="x", pady=(2, 8))
        ttk.Label(row, text="Suchbegriffe:").pack(side="left")
        self.var_terms = tk.StringVar()
        ttk.Entry(row, textvariable=self.var_terms).pack(side="left", fill="x", expand=True, padx=6)
        self.btn_bugsearch = ttk.Button(row, text="🔎  Im Mod suchen", style="Accent.TButton",
                                        command=self.start_bug_search)
        self.btn_bugsearch.pack(side="left")
        self.typo_panel = typos.Panel(left, self.scale, self.take_name, self.leave_name)
        self._typo_row = row
        hint("Leer lassen = Begriffe werden aus Beschreibung und Auftrag gezogen. Mit Komma trennen.", row)
        self.var_complex = tk.BooleanVar(value=False)
        hard = tip(ttk.Checkbutton(left, text="Komplexes Thema", variable=self.var_complex, command=self._complex_changed), "Direkt mit Claude, ohne lokale KI.")
        hard.pack(side="bottom", anchor="w", pady=(6, 4))
        trow = ttk.Frame(left)
        trow.pack(fill="both", expand=True, pady=(4, 0))
        side = ttk.Frame(trow)
        side.pack(side="left", anchor="n")
        line = ttk.Frame(side)
        line.loose = True                                    # gibt die Breite daneben vor
        line.pack(anchor="w", fill="x")
        ttk.Label(line, text="Auftrag an die KI:").pack(side="left")
        tip(ttk.Button(line, text="ⓘ", width=2, style="Small.TButton", command=self.show_always), "Was bei Textfehlern von selbst geprüft wird.").pack(side="right", padx=(6, 0))
        ttk.Button(side, text="⤢ Großes Fenster", command=self.task_window).pack(anchor="w", pady=(4, 0))
        self.txt_task = self._textbox(trow, height=3, mono=False)
        self.txt_task.configure(width=30)
        self.txt_task.log_name = "Auftrag an die KI"
        self.txt_task.master.pack(side="left", fill="both", expand=True, padx=6)
        self.column.grow.append((self.txt_task, 3, 10))
        self.var_task = _TextVar(self.txt_task)
        hint("Optional, z. B. „Prüfe, ob die Technologien in der Option wirklich vergeben werden“. "
             "Geht an die KI (Analyse und Gegenprüfung) und in die Suche, nicht in den "
             "Bugreport. Alternativ in der Beschreibung eine Zeile mit „Auftrag:“ beginnen.", trow)
        self.shelf.add(hard, trow)

        left = third
        head = ttk.Frame(left)
        head.pack(fill="x", pady=(4, 2))
        ttk.Label(head, text="Treffer", style="Head.TLabel").pack(side="left")
        self.btn_similar = ttk.Button(head, text="🔁 Ähnliche Fehler suchen", style="Small.TButton", command=self.find_similar)
        self.btn_similar.pack(side="right")
        self.bug_tree = self._tree(left, [("art", "Art", 70, False), ("key", "Schlüssel", 260, True),
                                          ("text", "Text / Codezeile", 330, True), ("ort", "Datei : Zeile", 300, True)], name="hits", picks=("art",))
        self.bug_tree.bind("<<TreeviewSelect>>", lambda e: self.show_bug_hit())
        self.bug_tree.bind("<ButtonRelease-1>", lambda e: self.bug_tree.identify_row(e.y) in self.bug_tree.selection() and self.show_bug_hit(), add="+")      # auch ein zweiter Klick auf denselben Treffer
        self.bug_tree.table.extra = lambda m, row: m.add_command(label=tr(self.COMPARE), command=lambda h=self.bug_hits[int(row)]: self.compare_at(h.key, (h.key,), (h.file,)))
        self.bug_tree.configure(height=4)                    # so viele Zeilen sind immer zu sehen, meist sind es mehr
        line = lambda t: tkfont.Font(font=t.cget("font")).metrics("linespace")
        self.column.wish = lambda least: [least[0] + 3 * line(self.txt_desc), *least[1:]]
        self.column.spare = self._spare

        four = self.steps.add(right, 4)
        four.pack(fill="x", pady=(0, 2))
        self.btn_bug_local, self.btn_bug_claude, self.badge_bug = self._ai_buttons(
            right, self.analyse_bug,
            {"für Claude Code": lambda: self.analyse_bug("copy"), "für den Browser (ChatGPT, Gemini und andere)": lambda: self.analyse_bug("browser")}, self._more_ai)
        self.btn_bug_local.why = lambda: self.ONLY_CLAUDE if self.var_complex.get() and ais.local(self.btn_bug_local.needs) else ""
        self.btn_ai_set = tip(ttk.Button(right, style="Small.TButton", command=self._fold_ai), "Modell, Benchmarks und Gegenprüfung zeigen oder ausblenden.")
        self.btn_ai_set.pack(anchor="w", pady=(0, 4))
        box = self.box_ai_set = ttk.Frame(right)             # was man einmal einstellt, steht zugeklappt
        box.pack(fill="x")
        self._model_row(box)
        rev = ttk.Frame(box)
        rev.pack(fill="x", pady=(0, 6))
        self.var_review = tk.BooleanVar(value=bool(self.cfg.get("review", True)))
        ttk.Checkbutton(rev, text="Gegenprüfung durch zweiten Durchgang", variable=self.var_review,
                        command=self._save_review_cfg).pack(side="left")
        ttk.Label(rev, text="  Prüfer:").pack(side="left")
        self.cmb_reviewer = ttk.Combobox(rev, width=11, state="readonly", values=[tr(x) for x in self.REVIEWERS])
        eng = self.cfg.get("review_engine", "lokal")
        self.cmb_reviewer.current(self.REVIEWERS.index(eng) if eng in self.REVIEWERS else 0)
        self.cmb_reviewer.bind("<<ComboboxSelected>>", lambda e: self._save_review_cfg())
        self.cmb_reviewer.pack(side="left", padx=4)
        self.lbl_auto = self._wrapped(ttk.Label(rev, text=self.AUTO if self.REVIEWERS[:2] == ("lokal", "automatisch") else "", style="Muted.TLabel"))
        self.lbl_auto.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.var_ai = tk.StringVar()                         # was beim nächsten Klick an die KI geht
        said = self._wrapped(ttk.Label(right, textvariable=self.var_ai, style="Muted.TLabel"))
        said.pack(fill="x", pady=(0, 6))
        for w in (rev, said, self.btn_ai_set):
            w.gate = lambda: bool(ais.order(self))
        box.gate = lambda: self.cfg.get("ai_set_open") is True and bool(ais.order(self))
        self.shelf.add(four, self.ai_row.master, self.btn_ai_set, box, rev, said)
        self.btns_talk = []                                  # der im Bugreport kommt dazu, siehe pages.py
        # Rückfrage an Claude (unter den Ergebnissen)
        ask = ttk.Frame(right)
        ask.pack(side="bottom", fill="x", pady=(6, 0))
        ask.gate = lambda: bool(ais.order(self))
        self.shelf.add(ask)
        self.lbl_ask = ttk.Label(ask, text="Rückfrage an Claude:")
        self.lbl_ask.pack(side="left", anchor="n")
        side = ttk.Frame(ask)
        side.pack(side="right", anchor="n")                  # vor dem Textfeld packen, sonst wird er verdrängt
        self.btn_ask = aibutton.Button(side, self, "claude", text="☁ Fragen", command=self.ask_claude)
        self.btn_ask.pack(fill="x")
        ttk.Button(side, text="⤢ Großes Fenster", command=self.ask_window).pack(fill="x", pady=(4, 0))
        self.txt_ask = self._textbox(ask, height=4, mono=False)
        self.txt_ask.configure(width=30)                     # wächst mit; breiter verdrängt er in schmalen Fenstern den Bildlauf
        self.txt_ask.bind("<Control-Return>", lambda e: self._ask_key())
        self._big: dict[str, tk.Toplevel] = {}               # dasselbe Feld in groß
        self.txt_ask.master.pack(side="left", fill="x", expand=True, padx=6)
        self.bug_nb = ttk.Notebook(right)
        self.bug_nb.pack(fill="both", expand=True)
        tip(ttk.Button(right, text="⧉", width=3, command=self.own_window), "Diesen Text im eigenen Fenster zeigen, z. B. auf dem zweiten Monitor.").place(
            in_=self.bug_nb, relx=1, y=0, anchor="ne")
        self.btn_gaps = ttk.Button(right, text="🌐 Sprachlücken …", style="Small.TButton", command=lambda: langgaps.Window(self))      # erst zu sehen, wenn es welche gibt
        self.btn_comment = tip(aibutton.Button(right, self, "ollama", other="Kommentar übersetzen", text="💬 Kommentar übersetzen", style="Small.TButton", command=self.translate_comments),
                               "Kommentare der Entwickler aus den Fundstellen lokal übersetzen, das Original bleibt stehen.")      # nur zu sehen, wenn es welche gibt
        self.btn_marked = tip(ttk.Button(right, text="＋ Neuer Fall aus Markierung", style="Small.TButton", command=self.side_case), "Macht aus dem markierten Text einen eigenen Entwurf, ohne KI. Der offene Fall bleibt offen.")      # nur bei „KI-Analyse“
        self.btn_side_open = ttk.Button(right, text="↗ Fall öffnen", style="Small.TButton", command=self.open_side_case)
        self._side_file: Path | None = None
        self._side_shown = None
        self.txt_bug_ctx = self._textbox(self.bug_nb)
        self.btn_counted = tip(ttk.Button(self.txt_bug_ctx.master, style="Small.TButton", command=self.show_counted), "Diese Tabelle hat das Werkzeug ohne KI erstellt, sie ist vollständig.")      # nur zu sehen, wenn es eine gibt
        self._counted_in = ""
        self.btn_all_hits = tip(ttk.Button(self.txt_bug_ctx.master, text="← Alle Fundstellen", command=self.show_all_hits), "Zurück zum ganzen Text der Fundstellen, dorthin, wo du zuletzt gelesen hast. Esc tut dasselbe.")      # nur bei einem einzelnen Treffer
        self._read_at = ""                                   # wo der ganze Text stand, solange ein einzelner Treffer zu sehen ist
        for w in (self.txt_bug_ctx, self.bug_tree):
            w.bind("<Escape>", lambda e: self.show_all_hits())
        self.txt_bug_ai = self._textbox(self.bug_nb, mono=False)
        self.txt_bug_ai.bind("<Button-3>", self._ai_menu)
        self.glance_box = glance.Box(self, self.txt_bug_ai)
        self.bug_nb.add(self.txt_bug_ctx.master, text="Fundstellen")
        self.bug_nb.add(self.txt_bug_ai.master, text="KI-Analyse")
        self.txt_bug_de, self.txt_bug_en = self._report_tab(self.bug_nb, "Fehleranalyse")
        self.txt_saves = self._textbox(self.bug_nb)
        self.bug_nb.add(self.txt_saves.master, text="Spielstände")
        page_deps = ttk.Frame(self.bug_nb, padding=(6, 0))
        self.bug_nb.add(page_deps, text="Abhängigkeiten")       # hinten anhängen: 0 und 1 werden über die Nummer gewählt
        self.deps_page = depspage.DepsPage(self, page_deps)
        self._pan, self._right, self._split = pan, right, .5
        kept = pan.panes_kept
        kept.want, kept.moved, kept.usual = lambda room: [int(room * self._split)] if len(pan.panes()) > 1 else [], self._split_moved, lambda: setattr(self, "_split", .5)
        right.bind("<Configure>", lambda e: e.widget is right and kept.soon(), add="+")      # ttk verteilt nach dem Einhängen noch einmal selbst
        self.bug_step = 0
        self.see_step(caseview.WRITE)

    # ---------- Der Weg durch den Fall, siehe caseview.py ----------
    def _split_moved(self):
        self._split = min(.9, max(.1, self._pan.sashpos(0) / max(1, self._pan.winfo_width())))

    def see_step(self, n: int):
        """Welche Hälfte der Fehlersuche zu sehen ist: Beschreiben oder Suchen. Die Seite wechselt dabei nicht."""
        if n == self.bug_step:
            return
        self.bug_step, there = n, str(self._right) in [str(p) for p in self._pan.panes()]
        if n == caseview.WRITE and there:
            self._pan.forget(self._right)
        elif n == caseview.SEARCH and not there:
            self._pan.add(self._right, weight=1)
            self._pan.panes_kept.soon()
            self.after(20, self._pan.panes_kept.soon)
        self.column.show((0, 1) if n == caseview.WRITE else (2, 3))

    def show_step(self, n: int):
        """1 Beschreiben, 2 Suchen, 3 Bericht"""
        if n == caseview.REPORT:
            self.main.select(self.page_rep)
            return
        self.see_step(n)
        self.main.select(self.page_bug)

    def case_step(self) -> int:
        """Welcher Schritt ist offen?"""
        return caseview.REPORT if self.main.select() == str(self.page_rep) else self.bug_step

    def search_now(self):
        """Vom Hauptknopf oben."""
        self.show_step(caseview.SEARCH)
        self.btn_bugsearch.invoke()

    def _fold_ai(self):
        self.set_option("ai_set_open", self.cfg.get("ai_set_open") is not True)
        self.shelf.look(self.box_ai_set)

    def _tell_ai(self):
        """Auf dem zugeklappten Knopf steht, womit analysiert wird."""
        model = self.cmb_model.get() if ais.used(self, ais.LOCAL) else ""
        text = f"{'▾' if self.cfg.get('ai_set_open') is True else '▸'} {tr('Einstellungen')}: " + " · ".join(x for x in (model, f"{tr('Prüfer:')} {tr(self.reviewer())}" if self.var_review.get() else tr("ohne Gegenprüfung")) if x)
        if text != self.btn_ai_set.cget("text"):
            self.btn_ai_set.configure(text=text)

    # ---------- Linke Spalte: was bei wenig Platz eingeklappt wird ----------
    def _column_drawn(self, heights: list[int]):
        self.cfg["bug_column"] = heights
        self.save_cfg()

    def _hints_here(self) -> list:
        """Hinweise des offenen Schritts."""
        return self._hints[:2] if self.bug_step == caseview.WRITE else self._hints[2:]

    def _hints_shown(self) -> bool:
        return bool(self._hints_here()[0][0].winfo_manager())

    def _spare(self, room):
        """Erst die Hinweise weg, dann die Bildvorschau. Was von Hand gewählt ist (cfg["bug_fold"]), bleibt so."""
        fold = self.cfg.get("bug_fold")
        fold = fold if isinstance(fold, dict) else {}
        hints = sum(lb.winfo_reqheight() for lb, _ in self._hints_here()) + int(10 * self.scale)
        picture = self.box_thumb.winfo_reqheight() if self.images and self.bug_step == caseview.WRITE else 0      # Bilder gehören zum ersten Schritt
        base = (hints if self._hints_shown() else 0) + (picture if self.box_thumb.winfo_manager() else 0)      # steckt schon in der Höhe
        self._folded = {"thumb": room(picture - base), "hints": room(picture + hints - base)}
        thumb, show = (fold.get(k, self._folded[k]) for k in ("thumb", "hints"))
        self._thumb_shown = bool(thumb)
        if bool(self.images and thumb) != bool(self.box_thumb.winfo_manager()):
            if self.images and thumb:
                self.box_thumb.pack(after=self._img_row, fill="x")
            else:
                self.box_thumb.pack_forget()
        self.btn_thumb.configure(text="▾ Vorschau" if thumb else "▸ Vorschau")
        if bool(show) != self._hints_shown():
            for label, where in self._hints_here():
                if show and (self.expert or label is not self._hints[-1][0]):
                    label.pack(**where)
                else:
                    label.pack_forget()

    def _fold(self, what: str):
        """Von Hand ein- oder ausklappen. Entspricht die Wahl dem, was von selbst käme, gilt wieder „von selbst“."""
        fold = self.cfg.get("bug_fold")
        fold = dict(fold) if isinstance(fold, dict) else {}
        now = self._thumb_shown if what == "thumb" else self._hints_shown()
        fold.pop(what, None)
        if (not now) != getattr(self, "_folded", {}).get(what, True):
            fold[what] = not now
        self.cfg["bug_fold"] = fold
        self.save_cfg()
        self.column._last = None
        self.column.follow()

    # ---------- Seite: Lokalisierung ----------
    def _build_loc_page(self, page):
        flt = ttk.Frame(page)
        flt.pack(fill="x", pady=(0, 6))
        self.btn_scan = ttk.Button(flt, text="▶  Scannen", style="Accent.TButton", command=self.start_scan)
        self.btn_scan.pack(side="left", padx=(0, 14))
        ttk.Label(flt, text="Englisch vergleichen mit:").pack(side="left")
        self.loc_langs = loclang.available(Path(self.cfg["mod_root"])) or ["german"]
        self.scan_lang = self.cfg.get("loc_lang", "german") if self.cfg.get("loc_lang") in self.loc_langs else self.loc_langs[0]
        self.cmb_loc = ttk.Combobox(flt, state="readonly", width=22, postcommand=self._refresh_loc_langs)
        self.cmb_loc.pack(side="left", padx=(4, 14))
        self.cmb_loc.bind("<<ComboboxSelected>>", lambda e: self._loc_lang_chosen())
        self.var_loc_stat = tk.StringVar()
        ttk.Label(flt, textvariable=self.var_loc_stat, style="Muted.TLabel").pack(side="left")
        self._refresh_loc_langs()
        checks = ttk.Frame(page)          # eigene Zeile: auf Englisch und Finnisch passt sonst nicht alles auf 1920 px
        checks.pack(fill="x", pady=(0, 6))
        self.status_vars: dict[str, tk.BooleanVar] = {}
        self.status_checks: dict[str, ttk.Checkbutton] = {}
        for st, (label, _, _, _) in sorted(STATUS_INFO.items(), key=lambda kv: kv[1][3]):
            v = tk.BooleanVar(value=st not in ("UNUEBERSETZT", "FEHLT_DE"))
            cb = ttk.Checkbutton(checks, text=label, variable=v, command=self.apply_filter)
            cb.pack(side="left", padx=(0, 10))
            self.status_vars[st], self.status_checks[st] = v, cb
        self.var_scan_new = tk.BooleanVar(value=False)
        self.chk_scan_new = ttk.Checkbutton(checks, text="Nur neue", variable=self.var_scan_new, command=self.apply_filter,
                                            state="disabled")            # erst mit einem Scan der vorigen Mod-Version
        self.chk_scan_new.pack(side="left")
        self._loc_hint = None
        ttk.Button(flt, text="→ Sammelbericht", command=self.loc_to_report).pack(side="right", padx=(6, 0))
        self.var_beleg = tk.BooleanVar(value=False)
        ttk.Checkbutton(flt, text="„Fehlt EN + DE“ nur mit Beleg", variable=self.var_beleg,
                        command=self.apply_filter).pack(side="right", padx=(6, 0))
        ttk.Button(flt, text="CSV-Export", command=self.export_csv).pack(side="right")
        ttk.Button(flt, text="👁 Vorschau", command=self.preview_loc).pack(side="right", padx=6)
        self.var_search = tk.StringVar()
        ttk.Entry(flt, textvariable=self.var_search, width=24).pack(side="right", padx=6)
        ttk.Label(flt, text="Suche:").pack(side="right")
        self.var_search.trace_add("write", lambda *_: self.apply_filter())

        pan = ttk.PanedWindow(page, orient="horizontal")
        panes.Panes(pan, self.scale)
        pan.pack(fill="both", expand=True)
        left = flow.Back(pan, (0, 0, 6, 0))
        right = flow.Back(pan, (6, 0, 0, 0))
        pan.add(left, weight=3)
        pan.add(right, weight=2)
        row = ttk.Frame(left)
        row.pack(fill="x", pady=(0, 4))
        ttk.Label(row, text="„Im Spiel?“ laut Spielstand:").pack(side="left")
        self.cmb_save = ttk.Combobox(row, width=52)
        self.cmb_save.pack(side="left", fill="x", expand=True, padx=6)
        self.cmb_save.bind("<<ComboboxSelected>>", lambda e: self._save_chosen())
        self._fill_saves()
        self.tree = self._tree(left, [("status", "Status", 110, False), ("key", "Schlüssel", 230, True),
                                      ("kat", "Kategorie", 130, True), ("spiel", "Im Spiel?", 165, False), ("save", "Spielstand", 140, False),
                                      ("ort", "Datei : Zeile", 330, True)], name="localisation", picks=("kat", "spiel", "save"), count=True)
        t, self._listed = self.tree.table, []                # _listed: alles, was ohne Filter der Spalten in der Liste stünde. Für den Status gibt es die Haken darüber
        t.own, t.refill, t.every = self.sort_by, self.apply_filter, lambda col: self._listed
        t.parts = lambda f, col: [x for x in ({"kat": f.kategorie, "spiel": self.ingame.get(f.key, ("",))[0], "save": self.ingame_save.get(f.key, "")}[col],) if x]
        t.names, t.total = lambda col, v: tr(v), lambda: len(self.findings)
        t.striped = False                                    # hier hat jede Zeile die Farbe ihres Befunds
        self._loc_hint = EmptyHint(self.tree, self.var_scan_new, self.apply_filter)
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.show_detail())
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.preview_loc())

        self.btn_local, self.btn_claude, self.badge_loc = self._ai_buttons(
            right, self.analyse_loc,
            lambda: self.analyse_loc("copy"))
        self._wrapped(ttk.Label(right, style="Muted.TLabel", text="An die KI geht der markierte Befund mit seinen Texten und der Codestelle. "
                                "Claude darf außerdem Mod und Stellaris lesen.")).pack(fill="x", pady=(0, 6))
        self.nb = ttk.Notebook(right)
        self.nb.pack(fill="both", expand=True)
        self.txt_detail = self._textbox(self.nb)
        self.txt_ai = self._textbox(self.nb, mono=False)
        self.nb.add(self.txt_detail.master, text="Fundstelle")
        self.nb.add(self.txt_ai.master, text="KI-Analyse")
        self.txt_de, self.txt_en = self._report_tab(self.nb)

    # ---------- Einstellungen ----------
    def gear(self, parent, **kw) -> ttk.Button:
        """Knopf zu den Einstellungen. Die Flagge zeigt die Sprache, auch wer kein Deutsch kann, findet sie so."""
        b = ttk.Button(parent, text="⚙ Einstellungen", compound="right", image=self._flags[lang.current], command=self.show_settings, **kw)
        self.gears.append(b)
        return b

    def help_button(self, parent, **kw) -> ttk.Button:
        """Öffnet die Anleitung zur eingestellten Stufe. Auf GitHub, denn dort sind Überschriften und Bilder zu sehen, und nicht jeder PC hat ein Programm für .md."""
        return ttk.Button(parent, text="❓ Anleitung", command=self.show_guide, **kw)

    def show_guide(self):
        guide.show(self, self.mode if self.mode in MODES else "anfaenger")

    def version_button(self, parent) -> ttk.Button:
        return ttk.Button(parent, text=f"ℹ Version {VERSION} – was ist neu?", command=self.show_versions)

    def show_settings(self, page: str = ""):
        """page: Bereich, siehe settings.PAGES. Leer = der zuletzt gezeigte."""
        if self._settings and self._settings.winfo_exists():
            if page:
                self._settings.open(page)
            self._settings.lift()
            return
        self._settings = settings.Settings(self, page)
        self._dark_titlebar(self._settings)

    def _relabel_settings(self):
        if self._settings and self._settings.winfo_exists():
            self._settings.relabel()

    def use_discord(self, on: bool):
        """Einstellung „Discord benutzen“. Links in den Fällen bleiben, wie sie sind."""
        self.set_option(outlets.KEY, on)
        self.set_option(outlets.OWN, True)
        self.away_note()
        self._discord(on)

    TOOL = VERSION

    ALL_OFF = "Discord wird für Fehlerberichte nicht mehr benutzt. Melde ab jetzt im Berichte-Repo. Vorhandene Links bleiben in deinen Fällen. Wieder einschalten kannst du es unter ⚙ Einstellungen, „Meldungen“."

    def discord_for_all(self, on: bool):
        """Der gemeinsame Schalter aus dem Berichte-Repo. Wer den Haken selbst gesetzt hat, behält seine Wahl."""
        if on is self.cfg.get(outlets.ALL):
            return
        self.set_option(outlets.ALL, on)
        if outlets.chosen(self.cfg) or on == outlets.discord():
            return
        self._discord(on)
        self.activity.note("Discord", f"für alle {'an' if on else 'aus'}")
        if on:
            self.away_note()
            self.var_info.set("Discord ist wieder an.")
        else:
            self.set_option("discord_told", False)
            self.show_note()

    def show_note(self):
        """Einmal, bis er weggeklickt ist: ein Streifen ganz oben im Fenster, in jeder Stufe. Er überlebt auch einen Neustart."""
        if self.cfg.get("discord_told") is not False or self.note_all:
            return
        f = self.note_all = ttk.Frame(self, padding=(10, 6))
        ttk.Button(f, text="Verstanden", style="Small.TButton", command=self.away_note).pack(side="right", padx=(10, 0))
        self._wrapped(ttk.Label(f, text=self.ALL_OFF, foreground=self.pal["warn"])).pack(side="left", fill="x", expand=True)
        there = self.pack_slaves()
        f.pack(side="top", fill="x", **({"before": there[0]} if there else {}))

    def away_note(self):
        self.cfg.pop("discord_told", None)
        self.save_cfg()
        if self.note_all:
            self.note_all.destroy()
            self.note_all = None

    OFFER = "check_reports"                                  # Version, zu der die Frage unten noch offen ist

    def show_offer(self):
        """Nach einer neuen Fassung, einmal: ein Streifen oben im Fenster, keine Meldung davor. Anfänger haben mit fremden Berichten nichts zu tun."""
        if self.note_beta:
            self.note_beta.destroy()
            self.note_beta = None
        ver = self.cfg.get(self.OFFER)
        if not ver or ver != pages.rp.mod_hash(self.version) or self.mode == "anfaenger" or not self.repo.links:
            return
        f = self.note_beta = ttk.Frame(self, padding=(10, 6))
        tip(ttk.Button(f, text="Nein, danke", style="Small.TButton", command=self.away_offer), "Schließt den Hinweis. Für diese Fassung fragt das Werkzeug nicht noch einmal.").pack(side="right", padx=(6, 0))
        tip(ttk.Button(f, text="Prüfen …", style="Small.TButton", command=lambda: (self.away_offer(), uptodate.Window(self, newest=True))), "Vergleicht bei allen offenen Berichten die genannten Stellen. Ohne KI, nur lesend.").pack(side="right", padx=(10, 0))
        self._wrapped(ttk.Label(f, text=f"Neue Fassung {ver} ist da. Offene Berichte damit prüfen?" if self.edition == locate.PUBLIC else f"Neue Beta {ver} ist da. Offene Berichte damit prüfen?")).pack(side="left", fill="x", expand=True)
        there = self.pack_slaves()
        f.pack(side="top", fill="x", **({"before": there[0]} if there else {}))

    def away_offer(self):
        self.cfg.pop(self.OFFER, None)
        self.save_cfg()
        self.show_offer()

    def _discord(self, on: bool):
        if not on and self.key_owner:
            self.key_owner.hotkey_off()
        outlets.use(on)
        self.show_outlets()
        tables.relabel()
        self.refresh_cases()
        self.cases_page.relabel()
        self.cases_page.fill()
        self.report_page.preview()
        self.beginner.relabel()
        self._relabel_settings()

    def show_outlets(self):
        self.outlets.show(outlets.discord())
        self.report_page._repo_shown = ()
        self.report_page.show_repo()
        for b, first in ((self.report_page.btn_pack, outlets.discord()), (self.report_page.btn_out, not outlets.discord())):      # ohne Discord ist das Melden der Hauptknopf
            b.configure(style="Accent.TButton" if first else "TButton")
        self.report_page._share_soon()                       # der Teil über dem Beitrag braucht jetzt mehr oder weniger Platz
        self.beginner.show_outlets()

    def set_repo_too(self, on: bool):
        """Haken „Auch ins öffentliche Berichte-Repo melden“, im Anfänger-Modus und im Bugreport derselbe."""
        self.var_repo_too.set(on)
        self.set_option("repo_too", on)

    def set_option(self, key: str, value):
        self.cfg[key] = value
        save_config(self.cfg)
        if key == costs.OPTION and self._settings and self._settings.winfo_exists() and hasattr(self._settings, "var_costs"):
            self._settings.var_costs.set(value)

    def set_folder(self, key: str, path: str) -> bool:
        """Ordner aus den Einstellungen übernehmen. False, solange gerade darin gelesen wird."""
        if path == self.cfg.get(key, ""):
            return True
        if self._busy:
            refuse.why(self, "Ordner lassen sich erst ändern, wenn MIDAS fertig ist." if self._beside else "Ordner lassen sich erst ändern, wenn die laufende Arbeit fertig ist.")
            return False
        if why := role.misfit(key, path, self.cfg):
            refuse.why(self, why)
            return False
        before = self.edition
        self.cfg[key] = path
        if key == "mod_root":
            self.var_mod.set(path)                           # zuerst: Alles Weitere liest den Ordner von dort
        if key == "mod_root" and settings.folder_ok(path, "localisation"):
            self.cfg[f"mod_{self.edition}"] = path
            if self.edition != before:                       # für die Frage, zu welcher Fassung ein Log gehört
                history = self.cfg.get("edition_log") or [[0, before]]
                self.cfg["edition_log"] = history + [[time.time(), self.edition]]
        save_config(self.cfg)
        if key in ("mod_root", "game_root"):
            self.index = self.search = None                  # gelesene Dateien gehören zum alten Ordner
            self.version = ""
            self.header.show(self._header_line())
            self.check_mod_version()
            self._refresh_loc_langs()
            if key == "mod_root":
                self._forget_results()
        elif key not in role.KEYS:
            self.report_page.refresh_logs()
            self.log_page.refresh()
        if self.main.select() == str(self.page_news):
            self.news_page.refresh()
        self._show_mod()
        if self.mode == "anfaenger" and self.beginner.step == 0 and not self.beginner.listed:
            self.beginner.go(0)                              # Hinweis auf fehlende Ordner nachführen
        return True

    def set_mods(self, kinds: dict[str, str], out=(), names: dict[str, str] | None = None) -> bool:
        """„Meine Fassungen der Mod“ ändern. kinds: Ordner -> Art, neu oder schon da. out: aus der Liste nehmen, am Ordner selbst ändert sich nichts. names: Ordner -> eigener Name."""
        cfg, now = self.cfg, self.cfg["mod_root"]
        got, gone = [x for x in modlist.rows(cfg) if not any(locate.key(p) == locate.key(x["path"]) for p in out)], {locate.key(p) for p in out}
        for path, kind in kinds.items():
            modlist.put(got, path, kind)
        for path, name in (names or {}).items():
            if (x := modlist.find(got, path)) and name.strip():
                x["name"] = name.strip()[:60]
        used = modlist.find(got, now)
        want = now if used and used["kind"] in modlist.USED or not now else next((x["path"] for kind in modlist.USED for x in got if x["kind"] == kind and settings.folder_ok(x["path"], "localisation")), "")
        if now and not want and settings.folder_ok(now, "localisation") and (modlist.find(modlist.rows(cfg), now) or {}).get("kind") in modlist.USED and locate.key(now) not in {locate.key(p) for p, k in kinds.items() if k == whichmod.DEV}:
            refuse.why(self, "Dann bliebe kein Ordner der Mod übrig. Bitte stelle zuerst einen anderen auf „Beta“ oder „Veröffentlicht“.")
            return False
        if not now:                                          # noch keiner eingestellt: der erste, der feststeht
            want = next((x["path"] for kind in modlist.USED for x in got if x["kind"] == kind and settings.folder_ok(x["path"], "localisation")), "")
        moved = locate.key(want or "?") != locate.key(now or "?")
        touched = moved or locate.edition(now or "?") != (used or {}).get("kind")
        if self._busy and touched:
            refuse.why(self, "Ordner lassen sich erst ändern, wenn MIDAS fertig ist." if self._beside else "Ordner lassen sich erst ändern, wenn die laufende Arbeit fertig ist.")
            return False
        same = not moved and used and used["kind"] in modlist.USED and locate.edition(now) != used["kind"]
        if same and not self.declare(used["kind"]):          # derselbe Ordner, jetzt als andere Fassung
            return False
        cfg[modlist.OUT] = sorted({k for k in cfg.get(modlist.OUT) or [] if isinstance(k, str) and k not in {locate.key(p) for p in kinds}} | gone)
        cfg.update(modlist.derive({**cfg, "mod_root": want}, got))
        cfg["mod_root"] = want
        cfg["ask_edition"] = False
        save_config(cfg)
        if moved:
            cfg["mod_root"] = now                            # set_folder räumt auf, was zum alten gehört
            if want:
                self.set_folder("mod_root", want)
            else:                                            # was benutzt wurde, war der Entwicklungsstand, und sonst gibt es nichts
                cfg["mod_root"] = ""
                self.var_mod.set("")
                save_config(cfg)
                self._show_mod()
        elif self.main.select() == str(self.page_news):
            self.news_page.refresh()
        return True

    def _show_edition(self):
        """Ohne Verlauf der Änderungen gibt es kein „Bitte nachtesten“."""
        beta = self.edition == locate.BETA
        self.cases_page.show_retest(beta)
        self.testmod_page.show_edition()

    def _forget_results(self):
        """Ergebnisse aus dem alten Mod-Ordner wegräumen. Der offene Fall behält seine Mod-Version."""
        self.findings, self._scan_old, self._parts = [], None, None
        self._fill_saves()
        self._show_parts()
        self.var_loc_stat.set("")
        self.var_scan_new.set(False)
        self.chk_scan_new.configure(state="disabled")
        self.apply_filter()
        self.audit_page.forget()
        self.log_page.forget()
        self.news_page.forget()
        self._show_edition()
        self.testmod_page.refresh()
        self.text_page.refresh()
        r = self.report_page
        if not self.case_started():
            for k in ("mod_version", "save_start_version"):
                r.vars[k].set("")
            r.edition = ""
            r.fill_auto()
        elif r.vars["mod_version"].get() not in ("", pages.rp.mod_hash(self.version)):
            self.var_info.set("Der offene Fall behält seine Mod-Version. Für die neue Fassung bitte einen neuen Fall beginnen.")
        r.preview()

    def _show_mod(self):
        """Links oben."""
        path = self.var_mod.get()
        ok = settings.folder_ok(path, "localisation")
        self.after_idle(self.ask_what_it_is)
        if ok and locate.edition(path) == locate.PUBLIC:     # für Beta-Tester bleibt die Zeile, wie sie war
            hint = self.misfit()
            self.lbl_mod.configure(text="\n".join([tr("Öffentliche Fassung")] + ([tr(hint)] if hint else [])),
                                   foreground=self.header.ink(bool(hint)))
            self.header.place_row()
            return
        self.tip_mod.text = path
        self.lbl_mod.configure(text=f"Mod: {Path(path).name}" if ok else "⚠ Mod-Ordner nicht gefunden. Bitte unter ⚙ Einstellungen wählen.",
                               foreground=self.header.ink(not ok))
        self.header.place_row()

    # ======================================================================
    # Hintergrundarbeit
    # ======================================================================
    def _poll(self):
        fresh = False
        try:
            while True:
                kind, payload = self.q.get_nowait()
                fresh = True
                getattr(self, f"_on_{kind}")(payload)
        except queue.Empty:
            pass
        finally:                                             # auch nach einem Programmfehler: sonst bliebe das Werkzeug stehen
            self._round += 1
            if fresh or self.pace.still() < 2 or not self._round % 5:      # wird es gerade bedient, gleich, sonst zweimal je Sekunde
                if fresh or self.state() != "iconic":        # verkleinert sieht es niemand
                    self._show_step()
            if not self._round % 300:
                self.let_go()
            self.after(100, self._poll)

    def _forget_closed(self):
        """Geschlossene Fenster, auf die hier noch ein Name zeigt. Das von MIDAS hielt damit die ganze eingelesene Mod fest, auch nachdem der Index weg war."""
        for name, w in list(vars(self).items()):
            if isinstance(w, tk.Toplevel) and not w.winfo_exists():
                setattr(self, name, None)
        for d in (self.log_windows, self._big):
            for key in [k for k, w in d.items() if not w.winfo_exists()]:
                del d[key]

    def let_go(self) -> bool:
        """Der Index der Mod belegt ein paar hundert MB. Arbeitet länger niemand damit oder läuft Stellaris, geht er aus dem Speicher. Die nächste Suche liest ihn neu, das dauert ein paar Sekunden.
        Nie, solange etwas läuft oder ein Fenster oder eine Liste ihn noch braucht."""
        self._forget_closed()
        if self.index is None and self.search is None or self.pace.still() < (pace.PLAYING if self.playing.start else pace.REST):
            return False
        if self._busy or self.batch or self._beside or self.findings or self.text_page.working or any(isinstance(w, tk.Toplevel) and not isinstance(w, logwin.Window) for w in self.winfo_children()):
            return False
        if not self._index_lock.acquire(blocking=False):     # gerade liest ihn jemand
            return False
        try:
            self.index = self.search = self._names = None
            self.deps_page.ix = self.text_page.cat = self.text_page.quick = None
            self._gone = True
        finally:
            self._index_lock.release()
        gc.collect()
        self.activity.note("Leistung", f"Index der Mod aus dem Speicher genommen, belegt sind noch {pace.memory():.0f} MB")
        return True

    def _show_step(self):
        """Was von selbst nachzieht: Spalte, Knöpfe, Leiste und der nächste Schritt. Während gearbeitet wird, bleibt der nächste Schritt stehen."""
        self.column.follow()
        if self.bug_step == caseview.SEARCH and self._pan.winfo_ismapped() and self._right.winfo_width() < 100 * self.scale:      # ttk verteilt erst nach dem Einhängen, auf einem langsamen Rechner noch später
            self._pan.panes_kept.soon()
        self._ai_tabs()
        want = self.expert and lang.ANSWER_IN[lang.current] != lang.ANSWER_IN["en"] and bool(precheck.said(self._bug_ctx_text))      # die Kommentare sind englisch, übersetzt werden sie mit KI
        if want != bool(self.btn_comment.winfo_manager()):
            if want:
                self.btn_comment.place(in_=self.bug_nb, relx=1, x=-int(50 * self.scale), y=int(4 * self.scale), anchor="ne")
            else:
                self.btn_comment.place_forget()
        if (want, gaps := self.expert and langgaps.HEAD in self._bug_ctx_text) != self._gaps_shown:
            self._gaps_shown = (want, gaps)
            if gaps:                                         # links neben „Kommentar übersetzen“, sonst an dessen Stelle
                self.btn_gaps.place(in_=self.bug_nb, relx=1, x=-int(50 * self.scale) - (self.btn_comment.winfo_reqwidth() + int(6 * self.scale) if want else 0), y=int(4 * self.scale), anchor="ne")
            else:
                self.btn_gaps.place_forget()
        self._show_side()
        self._show_counted()
        if self.lbl_title.cget("text") != (guess := self.guessed_title()):
            self.lbl_title.configure(text=guess)
        if not self.locked:
            self.steps.now = steps.next_step(bool(self.txt_desc.get("1.0", "end").strip() or self.images), bool(self._bug_ctx_text),
                                             bool(self._last_bug_analysis), self.var_complex.get(), self.reported, self.expert)
        if self.case_bar.winfo_ismapped():
            self.show_way()
        self.report_page.show_after()

    def show_way(self):
        """Leiste und Zeile über dem Fall. Geändert wird nur, was anders ist."""
        at, got = self.case_step(), caseview.rows(self)
        for side in self.case_sides:
            if side.winfo_ismapped():
                side.show(got, at)
        self.case_bar.show(self.steps.now or 1)
        self._tell_ai()
        want = "Accent.TButton" if self.steps.now == 3 else "TButton"      # je Schritt ein Hauptknopf
        if str(self.btn_bugsearch.cget("style")) != want:
            self.btn_bugsearch.configure(style=want)

    # ---------- Absturzbericht ----------
    def watch(self, run: crash.Run, ended_badly: int):
        """Lebenszeichen geben, damit Hänger auffallen, und nach einem Absturz den Bericht anbieten."""
        def slow(secs: float):
            self.q.put(("callback", self.show_failure))
            self.q.put(("info", f"Das Werkzeug hat {secs:.0f} Sekunden nicht reagiert. Unten rechts kannst du das melden."))
        run.on_hang, run.note = slow, self.activity.note
        run.asking = lambda: activity.asking
        run.recent = lambda: trouble.steps(self.activity.since(0)[0], 5)      # ohne Titel und Texte

        def alive():
            run.beat()
            self.after(500, alive)
        alive()
        if ended_badly:
            self.after(1500, self._offer_report)

    def _offer_report(self):
        if messagebox.askyesno("Problem melden", "Das Werkzeug wurde beim letzten Mal nicht normal beendet.\n\nBericht ansehen und weitergeben? Von selbst wird nichts verschickt."):
            self.show_trouble("crash")

    def show_checkup(self):
        """„Läuft alles?“ öffnen oder das offene Fenster nach vorn holen."""
        win = next((w for w in self.winfo_children() if isinstance(w, checkup.Window)), None)
        if win:
            win.lift()
            win.focus_set()
        else:
            win = checkup.Window(self, VERSION, find_claude() is not None)
        return win

    def version_now(self) -> str:
        """Version der Mod aus dem Hauptmenü, leer ohne vollständige Mod."""
        return pages.rp.mod_hash(read_beta_version(Path(self.cfg["mod_root"])))

    def show_trouble(self, kind: str = "") -> troublewin.Window:
        """„Problem mit A.R.G.U.S. melden“"""
        return troublewin.show(self, VERSION, kind)

    def _clear_crash_logs(self, win) -> bool:
        files = crash.old_logs(APP_DIR)
        if not messagebox.askyesno("Alte Einträge löschen", "Diese Dateien in den Papierkorb legen?\n\n"
                                   + "\n".join(f"• debug\\{f.name}" for f in files)
                                   + "\n\nFälle und ihre Debug-Protokolle bleiben.", parent=win, default="no"):
            return False
        ok = winhelp.recycle(files)
        self.var_info.set("Alte Einträge in den Papierkorb gelegt." if ok else "Die Einträge ließen sich nicht löschen.")
        return ok

    # ---------- Was gerade läuft ----------
    @property
    def locked(self) -> bool:
        """Ist der offene Fall gerade in Arbeit? Läuft etwas nebenher (MIDAS, Claude zu einem Fall), dann nicht: Belegt ist nur die KI, und das Ergebnis findet seinen Fall."""
        return self._busy and self._beside is None

    def why_busy(self) -> str:
        return self._beside.why if self._busy and self._beside else "Das geht erst, wenn die laufende Arbeit fertig ist."

    def hindered(self) -> bool:
        """Läuft schon etwas, das KI oder Suche braucht? Dann steht der Grund da, kein Klick bleibt ohne Antwort."""
        if self._busy or self.batch:
            refuse.why(self, self.why_busy())
            return True
        return False

    def _why_held(self, e):
        if self._busy and any(e.widget is b for b in self._held) and e.widget.instate(["disabled"]):
            refuse.why(self, self.why_busy())

    def side_start(self, why: str, msg: str, case: str = "", talk: bool = False):
        """Etwas läuft nebenher. Bis side_end() bleibt der Rest des Werkzeugs benutzbar. case: der Fall, zu dem Claude gefragt wird, leer = MIDAS. talk: Es geht um den Verlauf mit dem Entwickler."""
        self._beside = SimpleNamespace(why=why, case=case, talk=talk)
        self.btn_side.configure(text="☁ Claude arbeitet, zum Fall" if case else "MIDAS läuft")
        self._set_busy(True, msg, side=True)

    def side_go(self):
        """Dorthin, wo gerade gearbeitet wird."""
        b = self._beside
        if not b or not b.case:
            sweep.show(self)
            return
        if self.case_id(create=False) != b.case:
            if not (f := self.CASES / f"{b.case}.json").is_file():
                refuse.why(self, "Der Fall dazu ist gelöscht oder liegt im Archiv.")
                return
            self.open_case_file(f)
        if b.talk:
            self.dev_talk()
        else:
            self.show_step(caseview.SEARCH)
            self.bug_nb.select(1)

    def side_tell(self, text: str):
        if self._beside:
            self.btn_side.configure(text=text)

    def side_end(self) -> bool:
        """Der Lauf ist zu Ende. Ergebnis: Lief überhaupt einer?"""
        ran, self._beside = self._beside is not None, None
        return ran

    def _set_busy(self, busy: bool, msg: str = "", side: bool = False):
        if self._beside and not side:                        # etwas anderes ist fertig oder ging schief, MIDAS läuft weiter
            if msg:
                self.var_info.set(msg)
            return
        self._busy = busy
        state = "disabled" if busy else "normal"
        free = (self.btn_clip, self.cases_page.btn_merge) if side and hasattr(self, "cases_page") else ()
        held = []
        for b in (self.btn_scan, self.btn_local, self.btn_claude, self.btn_bugsearch,
                  self.btn_bug_local, self.btn_bug_claude, self.btn_clip, self.btn_read_img, self.btn_saves,
                  self.btn_ask, self.btn_similar, self.btn_paste, *self.btn_cloud.values(), *([self.cases_page.btn, self.cases_page.btn_many_local, self.cases_page.btn_many_claude, self.cases_page.btn_merge] if hasattr(self, "cases_page") else []),
                  *([self.audit_page.btn, self.audit_page.btn_pics, self.audit_page.btn_case] if hasattr(self, "audit_page") else []),
                  *([self.log_page.btn, self.log_page.btn_case] if hasattr(self, "log_page") else []),
                  *([self.news_page.btn] if hasattr(self, "news_page") else []),
                  *([self.text_page.btn, self.text_page.btn_tr] if hasattr(self, "text_page") else [])):
            if b not in free:
                b.configure(state=state)
                held.append(b)
        self._held = tuple(held)
        if not busy and hasattr(self, "news_page"):
            self.news_page.ready()
        if self.var_complex.get():
            self.btn_bug_local.configure(state="disabled" if ais.local(self.btn_bug_local.needs) else state)
        if hasattr(self, "btn_cancel"):
            self.btn_cancel.configure(state="normal" if busy else "disabled", text="⏹ MIDAS abbrechen" if side and self._beside and not self._beside.case else "⏹ Abbrechen")
        if busy:
            self._cancel = False
            flow.free(self.top_row)
            if hasattr(self, "main"):
                self.header.seat(busy=True)                  # der Platz links gehört dann „Abbrechen“
                self.btn_cancel.pack(side="left")
                if side:
                    self.btn_side.pack(side="left", padx=(int(6 * self.scale), 0))
                self.progress.pack(side="left", fill="x", expand=True, padx=int(10 * self.scale))
            self.progress.configure(mode="indeterminate")
            self.progress.start(12)
        else:
            self.progress.stop()
            self.progress.configure(mode="determinate", value=0)
            flow.free(self.top_row)
            self.btn_cancel.pack_forget()
            self.btn_side.pack_forget()
            self.progress.pack_forget()
            self.header.seat(busy=False)
        if msg:
            self.var_info.set(msg)

    def cancel(self):
        """Laufende KI-Anfrage stoppen; die Oberfläche wird in jedem Fall wieder freigegeben."""
        self._cancel, self._run, self._then = True, None, None
        for closer in (lambda: self._sock and cloud.cut(self._sock), lambda: self._proc and self._proc.kill()):
            try:
                closer()
            except Exception:  # noqa: BLE001
                pass
        self.jlog("Abgebrochen", meta={"Status vorher": self.var_info.get()}, case=self._ai_of or ("_ohne_fall" if self._apart else ""),
                  title="Fall" if self._apart else self._case_title())
        self._stopped()
        self._ai_of, midas = "", self._beside is not None and not self._beside.case
        self.side_end()
        if midas:
            self._set_busy(False, "MIDAS abgebrochen. Fertige Häppchen sind gespeichert.")
            if (win := getattr(self, "_sweep", None)) and win.winfo_exists():
                win.tell_state("Abgebrochen. Ein Klick macht dort weiter.")
            return
        self._set_busy(False, "Abgebrochen. (Eine laufende Suche oder ein Scan endet im Hintergrund von selbst.)")

    def _on_for_case(self, payload):
        """Ergebnis aus dem Hintergrund: Es kommt in den Fall, für den es gestartet wurde."""
        case, kind, data = payload
        with caseflow.at(self, case) as place:
            if place.gone and kind == "ai_said":             # die Analyse läuft noch, ihr Ende sagt es
                return
            if place.gone:
                self._ai_of = ""
                if kind == "translated":
                    self.report_page.btn_tr.configure(state="normal")
                else:
                    self.side_end()
                    self._set_busy(False)
                if kind == "ai_done":                        # gefragt ist gefragt: Die Antwort bleibt wenigstens lesbar
                    self.jlog("Antwort zu einem gelöschten Fall", files={"antwort_ohne_fall.txt": data[1]}, case=case, title="Fall")
                    self.var_info.set(f"Den Fall dazu gibt es nicht mehr. Die Antwort liegt im Debug-Ordner unter „{case}“.")
                    return
                self.var_info.set("Den Fall dazu gibt es nicht mehr. Das Ergebnis ist verworfen.")
                return
            getattr(self, f"_on_{kind}")(data)
        then, self._then = (self._then, None) if kind == "bug_done" else (None, self._then)
        if then and then[0] == case and not place.other and not self._busy:
            self.after_idle(then[1])
        if place.other:
            self.var_info.set(f"{self.var_info.get()} · Gehört zum Fall „{place.other[:60]}“ und ist dort gespeichert." + (" · Er liegt im Archiv." if place.archived else ""))

    def _on_translated(self, data):
        self.report_page._apply_translation(*data)

    def _new_glance(self):
        """Nach einer Analyse. Der Verlauf der KI steht schon im Textfeld."""
        self._glance = {}
        self._glance = glance.build(self.case_data() | {"claims": list(getattr(self, "_claims", []))})
        self.glance_box.show(self._glance)

    def _stopped(self, why: str = ""):
        """Eine Analyse endete ohne Ergebnis. Gab es davor eines, gilt das weiter, sonst zeigt es der Kasten."""
        case = self._ai_of
        if not case or case == "_ohne_fall" or self.batch or getattr(self, "_follow", False):      # in einer Reihe steht der Grund in deren Fenster
            if case and case == self.case_id(create=False):
                self.glance_box.show(self._glance)
            return
        with caseflow.at(self, case) as place:
            if place.gone:
                return
            if not self._glance or self._glance.get("stopped"):
                self._glance = glance.stopped(why)
            else:
                self._glance = self._glance | {"now": "Der letzte Versuch brach ab, das hier ist das Ergebnis davor. " + self._glance.get("now", "").removeprefix("Der letzte Versuch brach ab, das hier ist das Ergebnis davor. ")}
            if not place.other:
                self.save_case()
        self.glance_box.show(self._glance)

    def _on_cancelled(self, msg):
        self._stopped()
        self._ai_of = ""
        self.side_end()
        self._set_busy(False, msg)

    def _on_info(self, msg):
        if self._beside:                                     # Zwischenmeldungen des Laufs überschrieben sonst, was unten steht
            self.activity.note("KI" if self._beside.case else "MIDAS", msg)
            return
        self.var_info.set(msg)

    def _failed(self) -> str:
        """Der Lauf ist zu Ende. In welches Protokoll gehört der Fehler?"""
        midas = self.side_end() and not self._ai_of
        return "_ohne_fall" if midas else self._ai_of or getattr(self, "_case_id", "")

    def _on_error(self, msg):
        self.activity.note("FEHLER", msg)
        self._stopped(msg)
        self.journal.error(self._failed(), msg)
        self._ai_of, self._then = "", None
        self._set_busy(False, msg)
        if self.batch:
            self.batch.fail(msg)
            return
        messagebox.showerror("Fehler", msg)

    def _on_used_up(self, msg):
        """Kontingent leer. Eine getippte Frage bleibt im Feld stehen."""
        self.activity.note("KI", msg)
        self._stopped(msg)
        self.journal.error(self._failed(), msg)
        self._ai_of = ""
        self._set_busy(False, " ".join(msg.splitlines()[:2]))
        if self.batch:
            self.batch.used_up(msg)
        else:
            messagebox.showwarning("Kontingent aufgebraucht", msg)

    def notice(self, title: str, text: str):
        """Hinweisfenster. Läuft eine Reihe von Entwürfen, wartet niemand auf einen Klick."""
        if self.batch:
            self.batch.fail(text)
        else:
            messagebox.showinfo(title, text)

    def engine_ready(self, engine: str) -> bool:
        return self.expert and self._engine_there(engine)

    def _engine_there(self, engine: str) -> bool:
        return ais.there(self, engine)

    def program_there(self, engine: str) -> bool:
        """Ist das eigene Programm dieser KI installiert?"""
        return find_claude() is not None if engine == ais.CLAUDE else engine == ais.CHATGPT and not self.codex_state

    def _paths(self) -> tuple[Path, Path | None]:
        mod, game = self.var_mod.get().strip(), self.var_game.get().strip()
        self.cfg.update(mod_root=mod and str(Path(mod)), game_root=game and str(Path(game)))      # Path("") wäre „.“, der eigene Ordner des Werkzeugs
        save_config(self.cfg)
        return Path(mod or "?"), (Path(game) if settings.folder_ok(game) else None)

    def _ensure_index(self, mod: Path, game: Path | None):
        """Lokalisierungsindex laden (im Hintergrund-Thread aufrufen). Zwei zugleich: Der zweite wartet und liest nicht noch einmal."""
        with self._index_lock:
            if self.index is None:
                self.q.put(("info", "Lese Lokalisierung …"))
                self.index = scanner.build_loc_index(mod, game)
            if self.search is None:
                self.search = bugsearch.ModSearch(mod, self.index, game)
        if not self.version:
            self.version = read_beta_version(mod)

    # ======================================================================
    # Lokalisierung
    # ======================================================================
    @property
    def text_lang(self) -> str:
        """Sprache neben Englisch in „Texte & Vorschau“ und bei den Texten der Testmod."""
        return loclang.pick(self.cfg, self.loc_langs, lang.current)

    def with_texts(self, index):
        """Der Index kennt zuerst nur Englisch und Deutsch, die gewählte Sprache kommt beim ersten Mal dazu. Auch aus dem Hintergrund aufrufbar."""
        if (want := self.text_lang) not in index.entries:
            self.q.put(("info", "Lese Lokalisierung …"))
            game = Path(self.cfg["game_root"]) if settings.folder_ok(self.cfg["game_root"]) else None
            scanner.build_loc_index(Path(self.cfg["mod_root"]), game, (want,), index)
        return index

    def _refresh_loc_langs(self):
        """Auswahl aus den Sprachordnern der Mod, Namen in der Sprache des Werkzeugs."""
        self.loc_langs = loclang.available(Path(self.cfg["mod_root"])) or ["german"]
        if self.scan_lang not in self.loc_langs:
            self.scan_lang = self.loc_langs[0]
        self.cmb_loc.configure(values=[tr(loclang.name(x)) for x in self.loc_langs])
        self.cmb_loc.current(self.loc_langs.index(self.scan_lang))

    def _loc_lang_chosen(self):
        lang2 = self.loc_langs[self.cmb_loc.current()]
        if self._busy:
            self._refresh_loc_langs()                         # während eines Laufs bleibt die Sprache
            return
        if lang2 == self.scan_lang:
            return
        self.scan_lang = self.cfg["loc_lang"] = lang2
        save_config(self.cfg)
        if self.findings:
            self.start_scan()                                 # angezeigt wird immer nur eine Sprache

    def _status_label(self, status: str) -> str:
        return loclang.adapt(STATUS_INFO[status][0], self.scan_lang)

    def start_scan(self):
        if self._beside and self.hindered():
            return
        mod, game = self._paths()
        if not (mod / "localisation").is_dir():
            messagebox.showerror("Mod-Ordner", f"Kein localisation-Ordner gefunden in:\n{mod}")
            return
        self._set_busy(True, "Scanne …")
        lang2, seen_parts = self.scan_lang, self._parts_check(mod, game)

        def work():
            idx: list = []
            try:
                res = scanner.analyse(mod, game, lambda n, t, msg="": self.q.put(("info", f"{msg} {n}/{t}" if t else msg)),
                                      index_out=idx, lang=lang2)
                self.index = idx[0] if idx else None
                self.search = bugsearch.ModSearch(mod, self.index, game) if self.index else None
                try:
                    parts = seen_parts([f for f in res if f.status == "FEHLT_BEIDE" and f.kategorie in ingame.PARTS])
                except Exception as exc:  # noqa: BLE001 – der Scan selbst ist fertig
                    parts = {}
                    self.q.put(("info", f"Spielstände konnten nicht ausgewertet werden: {exc}"))
                self.q.put(("scan_done", (res, read_beta_version(mod), parts or None)))
            except Exception as exc:  # noqa: BLE001
                self.q.put(("error", f"Scan fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _parts_check(self, mod: Path, game: Path | None):
        """Funktion für den Hintergrund: Kommen die Bauteile ohne Text in Spielständen vor? Beta und öffentliche Fassung getrennt."""
        other = next((p for ed, p in self.editions().items() if ed != self.edition), "")
        docs = locate.mods_dir(mod)
        names = lambda p: ingame.mod_names(Path(p), docs) if p else set()
        fits = ingame.belongs(names(mod), names(other), self.played())
        store, saves = self.stands.folder / "bauteile.json", self.save_root

        def check(found: list[scanner.Finding]):
            if not found:
                return None
            seen = ingame.Seen(store)
            seen.update(pages.rp.newest_saves(saves, 10 ** 6), fits, progress=lambda m: self.q.put(("info", m)))
            why = ingame.doubts([(f.key, f.file, f.line) for f in found], mod, game)
            return seen, why, [f.key for f in found]
        return check

    def _show_parts(self):
        """Spalten „Im Spiel?“ und „Spielstand“ füllen: aus allen gelesenen Spielständen oder nur aus dem gewählten."""
        seen, why, keys = self._parts or (None, {}, [])
        recent = seen.recent() if seen else []
        i = self.cmb_save.current()
        only = recent[i - 1][0] if 0 < i <= len(recent) else ""
        self.ingame = {k: ingame.verdict(k, seen, why, only) for k in keys}
        self.ingame_save = {k: seen.where(k, only) for k in keys}

    def _fill_saves(self, keep: bool = False):
        """Auswahl der Spielstände neu füllen, vorn und voreingestellt „Alle“. keep: Auswahl behalten (Sprachwechsel)."""
        i = max(0, self.cmb_save.current()) if keep else 0
        recent = self._parts[0].recent() if self._parts else []
        self.cmb_save.configure(values=[tr("Alle")] + [text for _, text in recent], state="readonly" if recent else "disabled")
        self.cmb_save.current(i)

    def _save_chosen(self):
        self._show_parts()
        self.apply_filter()                                  # sortiert und filtert vielleicht nach „Im Spiel?“
        yes = sum(a == ingame.YES for a, _ in self.ingame.values())
        self.var_info.set(f"{yes} von {len(self.ingame)} Bauteilen ohne Text sind in dieser Auswahl belegt.")

    def _on_scan_done(self, payload):
        self.findings, self.version, self._parts = payload
        self._fill_saves()
        self._show_parts()
        counts = {st: 0 for st in STATUS_INFO}
        for f in self.findings:
            counts[f.status] = counts.get(f.status, 0) + 1
        for st, cb in self.status_checks.items():
            cb.configure(text=f"{self._status_label(st)} ({counts[st]})")
        self._show_loc_stat(counts)
        text = f"{len(self.findings)} {'Befund' if len(self.findings) == 1 else 'Befunde'} · {self.version or 'Version unbekannt'}"
        if note := self._compare_scan():
            text += " · " + note
        self._set_busy(False, text)
        self.apply_filter()

    def _show_loc_stat(self, counts: dict[str, int]):
        """Wie viel ist noch nicht übersetzt? Namen und einzelne Wörter zählen nicht, dort ist Gleichheit normal."""
        total, same = self.index.compared if self.index else 0, counts.get("UNUEBERSETZT", 0)
        self.var_loc_stat.set("" if not total else f"{loclang.name(self.scan_lang)}: {same} von {total} Texten gleich wie Englisch "
                              f"({100 * same / total:.0f} %), {counts.get('FEHLT_DE', 0)} fehlen")

    @staticmethod
    def _scan_id(f: scanner.Finding) -> str:
        return f"{f.status}|{f.key.lower()}|{f.file.lower()}"

    def _compare_scan(self) -> str:
        """Mit dem Scan der vorigen Mod-Version vergleichen und diesen Stand merken."""
        ver, now = pages.rp.mod_hash(self.version), time.time()
        ids = {self._scan_id(f): f"{self._status_label(f.status)}: {f.key}" for f in self.findings}
        kind = "scan" if self.scan_lang == "german" else f"scan-{self.scan_lang}"
        tool = str(zlib.crc32(Path(scanner.__file__).read_bytes()))      # ein geänderter Scanner findet andere Dinge
        base = self.stands.before(kind, ver, now, tool) if ver else {}
        self.stands.put(kind, ver, ids, now, tool=tool)
        self._scan_old = base.get("ids") if base else None
        self.chk_scan_new.configure(state="normal" if base else "disabled")
        if not base:
            self.var_scan_new.set(False)
            return ""
        gone = len(self._scan_old.keys() - ids.keys())
        return f"{len(ids.keys() - self._scan_old.keys())} neu, {gone} behoben seit {base['version']}"

    def apply_filter(self):
        term = self.var_search.get().strip().lower()
        active = {st for st, v in self.status_vars.items() if v.get()}
        beleg = getattr(self, "var_beleg", None) and self.var_beleg.get()
        old = self._scan_old if self.var_scan_new.get() else None
        self.visible = [f for f in self.findings if f.status in active and
                        not (beleg and f.status == "FEHLT_BEIDE" and "Beleg:" not in f.hinweis) and
                        (not term or term in f.key.lower() or term in f.file.lower() or term in f.kategorie.lower()
                         or term in f.hinweis.lower())]
        without = len(self.visible)
        if old is not None:
            self.visible = [f for f in self.visible if self._scan_id(f) not in old]
        self._listed, self.visible = self.visible, [f for f in self.visible if self.tree.table.passes(f)]
        self.visible.sort(key=lambda f: (STATUS_INFO[f.status][3], f.file, f.line))
        for col, down in reversed(self.tree.table.keys):
            self._sort_visible(col, down)
        self._fill_tree()
        if self._loc_hint:
            self._loc_hint.update_for(len(self._listed), without)
        self.tree.table.told()

    def _fill_tree(self):
        self.tree.delete(*self.tree.get_children())
        for i, f in enumerate(self.visible[:20000]):
            self.tree.insert("", "end", iid=str(i), tags=(f.status,),
                             values=(tr(self._status_label(f.status)), f.key, tr(f.kategorie), tr(self.ingame.get(f.key, ("",))[0]), self.ingame_save.get(f.key, ""),
                                     f"{f.file} : {f.line}"))

    def sort_by(self, col, more: bool = False):
        """Aufsteigend, absteigend, dann wieder nach Status und Datei. Die Auswahl bleibt."""
        chosen = {id(f) for f in self.selected()}
        self.tree.table.step(col, more)
        self.apply_filter()
        if again := [str(i) for i, f in enumerate(self.visible[:20000]) if id(f) in chosen]:
            self.tree.selection_set(again)
            self.tree.see(again[0])

    def _sort_visible(self, col: str, down: bool):
        keyf = {"status": lambda f: STATUS_INFO[f.status][3], "key": lambda f: f.key.lower(),
                "kat": lambda f: f.kategorie, "ort": lambda f: (f.file, f.line),
                "spiel": lambda f: (ingame.YES, ingame.OPEN, ingame.NO, "").index(self.ingame.get(f.key, ("",))[0]),
                "save": lambda f: (not self.ingame_save.get(f.key), self.ingame_save.get(f.key, "").lower())}[col]
        self.visible.sort(key=keyf, reverse=down)

    def selected(self) -> list[scanner.Finding]:
        return [self.visible[int(i)] for i in self.tree.selection()]

    def show_detail(self):
        fs = self.selected()
        if not fs:
            return
        f = fs[0]
        ctx = build_context(f, self.index, Path(self.var_mod.get()), self.scan_lang)
        self._ctx = ctx
        t = self.txt_detail
        t.delete("1.0", "end")
        t.insert("end", f"{f.key}\n", "head")
        t.insert("end", f"{tr(self._status_label(f.status))} · {tr(f.kategorie)}\n{tr(f.hinweis)}\n"
                 + ("{} {} ({})\n".format(tr("Im Spiel?"), *map(tr, self.ingame[f.key])) if f.key in self.ingame else "") + "\n")
        t.insert("end", f"{f.file}  (Zeile {f.line})\n", "head")
        start = int(t.index("end-1c").split(".")[0])
        t.insert("end", ctx["snippet"] + "\n\n")
        if ctx["snippet_line"]:
            ln = start + ctx["snippet_line"] - 1
            t.tag_add("hit", f"{ln}.0", f"{ln}.end")
            t.see(f"{ln}.0")
        t.insert("end", tr("Lokalisierung dieses Schlüssels") + "\n", "head")
        t.insert("end", "\n".join(ctx["loc"]) + "\n\n")
        t.insert("end", tr("Verwandte vorhandene Schlüssel") + "\n", "head")
        t.insert("end", ("\n".join(ctx["similar"]) or tr("(keine)")) + "\n")

        de, en = report_de(fs, self.version, ctx, self.scan_lang), report_en(fs, self.version, ctx, self.scan_lang)
        if len(fs) == 1 and f.key in self.analyses:
            ai_full, ai_en = self.analyses[f.key]
            de = de + "\n\n— KI-Analyse —\n" + split_answer(ai_full)[0]
            en = ai_en or en
        self._set_text(self.txt_de, de)
        self._set_text(self.txt_en, en)
        self._set_text(self.txt_ai, self.analyses.get(f.key, ("", ""))[0] if len(fs) == 1 else "")

    def export_csv(self):
        if not self.visible:
            return
        p = filedialog.asksaveasfilename(defaultextension=".csv", initialfile=f"stnh_lokalisierung_{self.scan_lang}.csv",
                                         filetypes=[("CSV", "*.csv")])
        if not p:
            return
        with open(p, "w", newline="", encoding="utf-8-sig") as fh:
            fields = list(self.visible[0].as_dict()) + ["im_spiel", "im_spiel_grund", "spielstand"]
            w = csv.DictWriter(fh, fieldnames=fields, delimiter=";")
            w.writerow({k: f"text_{loclang.code(self.scan_lang).lower()}" if k == "text_de" else k for k in fields})
            for f in self.visible:
                w.writerow(f.as_dict() | dict(zip(("im_spiel", "im_spiel_grund"), self.ingame.get(f.key, ("", ""))))
                           | {"spielstand": self.ingame_save.get(f.key, "")})
        self.var_info.set(f"{len(self.visible)} Zeilen exportiert: {p}")

    def loc_to_report(self):
        """Alle sichtbaren Befunde (Filter beachten) als EINE Meldung mit CSV-Anhang an Zoom (loc)."""
        if not self.visible:
            messagebox.showinfo("Sammelbericht", "Erst scannen und filtern – es werden die sichtbaren Einträge gemeldet.")
            return
        # Eigener Fall, damit der Bugreport eines anderen Falls nicht überschrieben wird
        self.new_case()
        self._set_text(self.txt_desc, f"Lokalisierung – Sammelbericht ({len(self.visible)} Einträge)")
        folder = APP_DIR / "bugreports" / "_anhang"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"localisation_{self.scan_lang}_{time.strftime('%Y-%m-%d_%H%M')}.csv"
        with open(path, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.writer(fh, delimiter=";")
            w.writerow(["status", "key", "category", "file", "line", "english", self.scan_lang, "note"])
            for f in self.visible:
                w.writerow([loclang.adapt(STATUS_EN[f.status], self.scan_lang), f.key, kat_en(f.kategorie), f.file, f.line, f.text_en, f.text_de,
                            f.hinweis])
        counts: dict[str, int] = {}
        files: dict[str, int] = {}
        for f in self.visible:
            counts[f.status] = counts.get(f.status, 0) + 1
            files[f.file.split("/")[-1]] = files.get(f.file.split("/")[-1], 0) + 1
        lines = [f"- {loclang.adapt(STATUS_EN[k], self.scan_lang)}: **{v}**" for k, v in sorted(counts.items(), key=lambda kv: STATUS_INFO[kv[0]][3])]
        top = sorted(files.items(), key=lambda kv: -kv[1])[:6]
        problem = (f"Automated localisation check of the current beta (script references vs. english/{self.scan_lang} "
                   "localisation files).\n" + "\n".join(lines) +
                   "\n\nMost affected files: " + ", ".join(f"`{n}` ({c})" for n, c in top) +
                   "\n\nFull list with file, line, English and " + loclang.english(self.scan_lang) + " text in the attached CSV.")
        rp_ = self.report_page
        rp_.clear()
        rp_.fill_auto()
        rp_.vars["title"].set(f"Localisation: {len(self.visible)} issues (missing / broken keys)")
        rp_.vars["what_where"].set(f"localisation/english, localisation/{self.scan_lang}")
        areas = self.cfg.get("zustaendig", {})
        rp_.vars["area"].set(f"loc ({areas['loc']})" if "loc" in areas else "")
        rp_._set(rp_.txt["problem"], problem)
        rp_.files = [path]
        rp_.var_log.set(False)
        rp_.preview()
        self.main.select(self.page_rep)
        self.var_info.set(f"Sammelbericht mit {len(self.visible)} Einträgen vorbereitet: {path.name}")
        self.jlog("Lokalisierung: Sammelbericht", problem, meta={"CSV": str(path)})
        self.save_case()

    def preview_loc(self):
        """Gewählten Eintrag im Reiter „Texte & Vorschau“ zeigen (auch per Doppelklick)."""
        fs = self.selected()
        if fs:
            self.text_page.open_key(fs[0].key)

    ONLY_CLAUDE = "„Komplexes Thema“ ist angehakt, dann arbeitet nur Claude. Für die lokale KI bitte links den Haken wegnehmen."

    def _complex_changed(self):
        on = self.var_complex.get()
        self.btn_bug_local.configure(state="disabled" if on and ais.local(self.btn_bug_local.needs) or getattr(self, "_busy", False) else "normal")
        if on:
            self.var_info.set("Komplexes Thema: „Mit Claude analysieren“ geht auch ohne vorherige Suche. Es startet "
                              "nichts von selbst – Token kostet erst der Klick.")

    def analyse_loc(self, engine: str):
        fs = self.selected()
        if len(fs) != 1:
            messagebox.showinfo("KI-Analyse", "Bitte genau einen Eintrag auswählen.")
            return
        f = fs[0]
        ctx = self._ctx or build_context(f, self.index, Path(self.var_mod.get()), self.scan_lang)
        if engine == "copy":
            self.copy_prompt(build_loc_prompt(f, ctx, self.scan_lang))
            return

        def done(text: str):
            de, en = split_answer(text)
            self.analyses[f.key] = (text, en)
            cur = self.selected()
            if cur and cur[0].key == f.key:
                self._set_text(self.txt_de, report_de(cur, self.version, ctx, self.scan_lang) + "\n\n— KI-Analyse —\n" + de)
                if en:
                    self._set_text(self.txt_en, en)
        if not self.may_ask(engine):
            return
        self._ai_case, self._extra_dirs = "", []        # gehört zu keinem Fall
        self.nb.select(1)
        self.run_ai(engine, build_loc_prompt(f, ctx, self.scan_lang), self.txt_ai, self.badge_loc, done)

    # ======================================================================
    # Fehlersuche
    # ======================================================================
    # ---------- Screenshots ----------
    def pick_image(self):
        files = [Path(p) for p in filedialog.askopenfilenames(
            title="Screenshots wählen", filetypes=[("Bilder", "*.png *.jpg *.jpeg *.webp *.bmp"), ("Alle", "*.*")])]
        for p in files:
            self.set_image(p, auto_read=False)
        if files:
            self._auto_read(files)

    def clear_image(self):
        """Gezeigtes Bild herausnehmen, danach steht das davor da."""
        cur = Path(self.var_image.get().strip() or "?")
        i = self.images.index(cur) if cur in self.images else -1
        if i >= 0:
            self.images.pop(i)
        self.show_image(self.images[max(i - 1, 0)] if self.images else None)
        self.sync_files()

    def clear_images(self):
        self.images.clear()
        self.show_image(None)

    def next_image(self, step: int):
        cur = Path(self.var_image.get().strip() or "?")
        if cur in self.images:
            self.show_image(self.images[(self.images.index(cur) + step) % len(self.images)])

    def kept(self, path: str) -> Path:
        """Anhang eines gespeicherten Falls: die Vorlage, oder ihre Kopie im Fallordner, wenn es die Vorlage nicht mehr gibt."""
        p = Path(path or "?")
        if guard.there(p):
            return p
        copy = self.files.copies(self._case_id).get(str(path)) if self.case_id(create=False) else None
        return copy or (p if guard.near(p) else Path("?"))

    def merge_saves(self):
        """Doppelte Kopien von Spielständen teilen sich danach eine Datei. Kein Fall verliert etwas."""
        parent = self._settings if self._settings and self._settings.winfo_exists() else self
        double = self.files.doubles()
        if not double:
            messagebox.showinfo("Gleiche Spielstände", "Es gibt keine doppelten Kopien. Neue gleiche Spielstände belegen den Platz von selbst nur einmal.", parent=parent)
            return
        size = lang.num(sum(p.stat().st_size for _, p in double) / 1_048_576)
        if not messagebox.askyesno("Gleiche Spielstände", (("1 Kopie hat" if len(double) == 1 else f"{len(double)} Kopien haben") + " denselben Inhalt wie eine andere.\n\n"
                                   f"Zusammenlegen macht {size} MB frei. Jeder Fall behält seinen Spielstand, gelöscht wird ein Inhalt erst mit dem letzten Fall, der ihn braucht."),
                                   default="no", parent=parent):
            return
        n, free = self.files.merge()
        self.activity.note("Fall", f"gleiche Spielstände zusammengelegt: {n}")
        self.var_info.set(f"{n} von {len(double)} Kopien zusammengelegt, {lang.num(free / 1_048_576)} MB frei."
                          + (" Bei den übrigen ging es auf diesem Laufwerk nicht." if n < len(double) else ""))

    def sync_files(self, again: list[Path] = ()):
        """Fallordner nachführen, wenn ein Bild oder Spielstand dazukommt oder entfernt wird."""
        if self._loading or not hasattr(self, "report_page"):
            return
        r = self.report_page
        wanted = list(dict.fromkeys(self.images + r.shots + r.saves + [Path(p) for x in self._adds for p in x["files"]]))
        if not wanted and not self.case_id(create=False):
            return
        try:
            failed = self.files.sync(self.case_id(), wanted, again)
        except OSError as exc:
            failed = [str(exc)]
        if failed:
            self.var_info.set(f"Nicht in den Fallordner kopiert: {', '.join(failed)}")

    def set_image(self, path: Path, auto_read: bool = True):
        """Bild an den Fall hängen. Es kommt zu den vorhandenen dazu und wird angezeigt."""
        if path not in self.images:
            self.images.append(path)
        self.show_image(path)
        self.sync_files()
        if auto_read:
            self._auto_read([path])

    def show_image(self, path: Path | None):
        self.var_image.set(str(path or ""))
        n = len(self.images)
        self.var_image_no.set(f"Bild {self.images.index(path) + 1} von {n}" if path in self.images and n > 1 else "")
        for b in self.btns_image:
            flow.free(self._img_row)
            b.pack(side="left") if n > 1 else b.pack_forget()
        if path is None:
            self.box_thumb.pack_forget()
            self.btn_thumb.pack_forget()
            self.lbl_thumb.configure(image="")
            self._thumb = None
            return
        self.btn_thumb.pack(side="right", padx=6)
        if self._thumb_shown:
            self.box_thumb.pack(after=self._img_row, fill="x")
        try:  # Vorschaubild (Tk liest PNG/GIF selbst)
            img = tk.PhotoImage(file=str(path))
            factor = max(1, int(max(img.width() / (420 * self.scale), img.height() / (180 * self.scale))) + 1)
            self._thumb = img.subsample(factor, factor)
            self.lbl_thumb.configure(image=self._thumb)
        except tk.TclError:
            self.lbl_thumb.configure(image="")

    def _auto_read(self, paths: list[Path]):
        if not self.expert:
            return
        vision = self.cfg.get("vision_model", "")
        if self.has_vision():
            self.read_image(paths)
        elif (eye := self.eye()):                            # kostet Kontingent, darum nie von selbst
            self.var_info.set(ais.say("Bild angehängt. Ein lokales Bildmodell gibt es nicht: „Bild lesen“ gibt das Bild an Claude, „Mit Claude analysieren“ nimmt es ohnehin mit.", eye))
        elif not ais.used(self, ais.LOCAL):
            self.var_info.set("Bild angehängt.")
        else:
            self.var_info.set(f"Bildmodell fehlt – PowerShell: ollama pull {vision}  (danach ↻ klicken)")

    @staticmethod
    def new_picture() -> Path:
        return APP_DIR / "screenshots" / f"bild_{time.strftime('%Y%m%d_%H%M%S')}.png"

    def image_from_clipboard(self):
        """Bild aus der Windows-Zwischenablage (z. B. nach Win + Shift + S) als PNG speichern."""
        if sys.platform != "win32":
            messagebox.showinfo("Zwischenablage", "Nur unter Windows verfügbar.")
            return
        target = self.new_picture()
        try:
            got = winhelp.clipboard_image(target)
        except (OSError, subprocess.SubprocessError) as exc:
            messagebox.showerror("Zwischenablage", f"Konnte die Zwischenablage nicht lesen:\n{exc}")
            return
        if not got:
            messagebox.showinfo("Zwischenablage", "In der Zwischenablage ist kein Bild.\n"
                                                  "Im Spiel Win + Shift + S drücken und einen Bereich wählen.")
            return
        self.set_image(target)

    def read_image(self, paths: list[Path] | None = None):
        """Bilder vom lokalen Bildmodell vorlesen lassen, ohne Angabe das gezeigte."""
        paths = [p for p in paths or [Path(self.var_image.get().strip() or "?")] if p.is_file()]
        if not paths:
            messagebox.showinfo("Bild lesen", "Bitte zuerst ein Bild anhängen.")
            return
        if self._beside and self.hindered() or not level.asked(self, "👁 Bild lesen"):
            return
        model = self.cfg.get("vision_model", "qwen3-vl:8b-instruct")
        if not self.has_vision() and (eye := self.eye()):
            self._read_with_claude(paths, eye)
            return
        send = [(p, self._shrink_image(p)) for p in paths]
        coder = self.model()
        same_server = self._vision_url() == self.cfg["ollama_url"].rstrip("/")
        self._set_busy(True, f"Lese Screenshot mit {model} …")
        case = self.case_id()

        def work():
            try:
                # Großes Textmodell aus dem Grafikspeicher nehmen, damit das Bildmodell ganz auf die GPU passt
                if same_server and coder and coder != model:
                    self._ollama_unload(coder)
                for path, small in send:
                    t0 = time.time()
                    text, tok = self._run_ollama_vision(small, model)
                    self.q.put(("for_case", (case, "image_read", (path, text, time.time() - t0, tok, path == send[-1][0]))))
            except Exception as exc:  # noqa: BLE001
                self.q.put(("error", f"Bild lesen fehlgeschlagen: {exc}\n\nIst das Bildmodell installiert? "
                                     f"PowerShell: ollama pull {model}"))
        threading.Thread(target=work, daemon=True).start()

    def has_vision(self) -> bool:
        """Gibt es ein lokales Bildmodell? Auf einem anderen Rechner lässt es sich nicht nachsehen, dann gilt es als vorhanden."""
        return ais.used(self, ais.LOCAL) and (self.cfg.get("vision_model", "") in getattr(self, "_engines", ([], False))[0] or self._vision_url() != self.cfg["ollama_url"].rstrip("/"))

    def eye(self) -> str:
        """Welche KI kann Bilder ansehen, wenn es kein Bildmodell gibt? Nur ein eigenes Programm, die mit Schlüssel bekommen keine Bilder. Leer = keine."""
        return next((e for e in ais.order(self) if ais.deep(e) and self.engine_ready(e)), "")

    def _read_with_claude(self, paths: list[Path], engine: str = ais.CLAUDE):
        """Ohne lokales Bildmodell liest Claude oder ein anderes Programm das Bild vor, nur nach Rückfrage."""
        if not self.may_ask(engine, len(paths)):
            return
        self.sync_files()
        case = self.case_id()
        copies = self.files.copies(case)
        send = [(p, copies.get(str(p), p)) for p in paths]
        mod, _ = self._paths()
        self._ai_case, self._extra_dirs, self._hard = "", sorted({str(p.parent) for _, p in send}), False
        self._run_of = ("", self._extra_dirs)
        self.ai_target = self.ai_done = None                 # die Antwort gehört in die Beschreibung, nicht in „KI-Analyse“
        self._usage = {"in": 0, "out": 0, "cached": 0, "turns": 0}
        self._set_busy(True, ais.say("Claude liest das Bild …", engine))
        run = self._run = object()

        def work():
            try:
                for path, shown in send:
                    t0, used = time.time(), dict(self._usage)
                    self._pictures = [shown] if engine == ais.CHATGPT else []
                    text = self._run_program(engine, f"{READ_IMAGE}\n\nBild (mit Read ansehen): {shown}\nÖffne keine anderen Dateien.", mod, None)
                    if self._run is not run:
                        return
                    tok = (self._usage["in"] - used["in"], self._usage["out"] - used["out"])
                    self.q.put(("for_case", (case, "image_read", (path, bugsearch.clean_reading(text, False), time.time() - t0, tok, path == send[-1][0]))))
            except Exception as exc:  # noqa: BLE001
                if self._run is not run:
                    return                                   # abgebrochen
                if isinstance(exc, Cancelled):
                    self.q.put(("cancelled", "KI-Analyse abgebrochen."))
                elif isinstance(exc, costs.UsedUp):
                    self.q.put(("used_up", str(exc)))
                else:
                    self.q.put(("error", f"Bild lesen fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _shrink_image(self, path: Path, max_side: int = 1600) -> Path:
        """Sehr große Screenshots (z. B. 4K) verkleinern – spart beim Bildmodell viel Zeit."""
        try:
            img = tk.PhotoImage(file=str(path))
        except tk.TclError:
            return path
        side = max(img.width(), img.height())
        folder = APP_DIR / "screenshots"
        if side <= 1000:                         # kleiner Ausschnitt: doppelt so groß, sonst verliest sich das Modell
            folder.mkdir(exist_ok=True)
            target = folder / f"_gross_{path.stem}.png"
            try:
                img.zoom(2, 2).write(str(target), format="png")
                return target
            except tk.TclError:
                return path
        if side <= max_side:
            return path
        factor = -(-side // max_side)
        target = APP_DIR / "screenshots" / f"_klein_{path.stem}.png"
        target.parent.mkdir(exist_ok=True)
        try:
            img.subsample(factor, factor).write(str(target), format="png")
            return target
        except tk.TclError:
            return path

    def _vision_url(self) -> str:
        return (self.cfg.get("vision_url") or self.cfg["ollama_url"]).rstrip("/")

    def _ollama_unload(self, model: str, url: str | None = None):
        try:
            body = json.dumps({"model": model, "keep_alive": 0}).encode()
            req = urllib.request.Request((url or self.cfg["ollama_url"]).rstrip("/") + "/api/generate", data=body,
                                         headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=30).read()
        except (urllib.error.URLError, OSError):
            pass

    def _run_ollama_vision(self, path: Path, model: str) -> str:
        import base64
        body = json.dumps({"model": model, "stream": False, "keep_alive": self.cfg.get("ollama_keep_alive", "3m"),
                           "messages": [{"role": "user", "content": READ_IMAGE,
                                         "images": [base64.b64encode(path.read_bytes()).decode()]}],
                           "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 700}}).encode()
        req = urllib.request.Request(self._vision_url() + "/api/chat", data=body,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise RuntimeError(exc.read().decode("utf-8", "replace")[:300]) from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Ollama nicht erreichbar ({exc})") from exc
        if data.get("error"):
            raise RuntimeError(data["error"])
        tok = (data.get("prompt_eval_count", 0), data.get("eval_count", 0))
        text = data.get("message", {}).get("content", "")
        return bugsearch.clean_reading(text, data.get("done_reason") == "length"), tok

    def _on_image_read(self, payload):
        path, text, secs, tok, last = payload
        msg = f"Screenshot gelesen in {secs:.0f} s · {fmt_tokens(*tok)} – Ergebnis steht in der Beschreibung."
        if last:
            self._set_busy(False, msg)
        else:
            self.var_info.set(msg)
        cur = self.txt_desc.get("1.0", "end").strip()
        block = "— Aus Screenshot gelesen —\n" + text
        self.jlog("Screenshot gelesen", text, meta={"Dauer": f"{secs:.0f} s", "Token": fmt_tokens(*tok), "Bild": str(path)}, copy=path)
        self._set_text(self.txt_desc, (cur + "\n\n" + block) if cur else block)
        self.var_terms.set("")   # Suchbegriffe neu aus der Beschreibung ziehen
        self.save_case()

    def start_bug_search(self):
        if self._beside and self.hindered():
            return
        desc = self.txt_desc.get("1.0", "end").strip()
        manual = [t.strip() for t in self.var_terms.get().split(",") if t.strip()]
        named = "\n".join((desc, self.var_terms.get(), self.var_task.get()))    # Schlüssel zählen auch im Auftrag
        event_ids = bugsearch.find_event_ids(named)
        task_text = self.var_task.get()
        case_title = self.report_page.vars["title"].get().strip()
        found = [t for t in bugsearch.extract_terms(desc) if t.lower() not in {e.lower() for e in event_ids}]
        if self.var_terms.get() == self._auto_terms or {t.lower() for t in manual} == {t.lower() for t in found}:
            manual = []                                       # nicht von Hand geändert: neu bilden, der Auftrag kann neu sein
        terms = manual or found
        asked = [] if manual else bugsearch.task_terms("\n".join([task_text] + bugsearch.split_task(desc)[1]), found)
        auto = {t.lower() for t in bugsearch.extract_terms(desc)}
        manual_edit = any(t.lower() not in auto for t in manual)
        # Bildtext, Zitate oder eigene Suchbegriffe: Textsuche behält Gewicht, auch wenn ein Schlüssel genannt ist
        text_search = bool(manual_edit or bugsearch.screen_texts(desc) or re.search(r'[„"“»]', desc))
        if not terms and not asked and not event_ids:
            self.notice("Fehlersuche", "Bitte zuerst eine Fehlerbeschreibung oder Suchbegriffe eingeben.")
            return
        if not manual:
            self._auto_terms = ", ".join(terms + asked)
            self.var_terms.set(self._auto_terms)
        self.check_mod_version()
        self.see_step(caseview.SEARCH)
        mod, game = self._paths()
        self._set_busy(True, "Suche im Mod …")
        case = self.case_id()                                 # dorthin kommt das Ergebnis, auch wenn dann ein anderer Fall offen ist
        states, typos_ok, self._found_typos = self._save_states, list(self._typos_ok), []
        attached = self.report_page.saves[-1:]
        if attached and self.case_id(create=False):           # die Kopie: Das Spiel überschreibt Autosaves
            attached = [self.files.copies(self.case_id()).get(str(attached[0]), attached[0])]

        ask = SimpleNamespace(desc=desc, named=named, terms=terms, asked=asked, event_ids=event_ids, text_search=text_search, task_text=task_text, case_title=case_title,
                              states=states, attached=attached, typos_ok=typos_ok, logs=True, expert=self.expert)

        def work():
            try:
                self._ensure_index(mod, game)
                got, self._found_typos, self._dep_events = self.look_up(ask, game)
                self.q.put(("for_case", (case, "bug_done", got)))
            except Exception as exc:  # noqa: BLE001
                self.q.put(("error", f"Suche fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    @staticmethod
    def plain_ask(desc: str) -> SimpleNamespace:
        """Suchauftrag nur aus einer Beschreibung: ohne Fall, ohne Spiel-Logs und ohne Spielstände, also auf jedem Rechner gleich."""
        ids = bugsearch.find_event_ids(desc)
        found = [t for t in bugsearch.extract_terms(desc) if t.lower() not in {e.lower() for e in ids}]
        return SimpleNamespace(desc=desc, named=desc, terms=found, asked=[], event_ids=ids, text_search=bool(re.search(r'[„"“»]', desc)), task_text="", case_title="",
                               states=None, attached=[], typos_ok=[], logs=False, expert=False)

    def look_up(self, ask: SimpleNamespace, game: Path | None) -> tuple:
        """Suche im Mod, im Hintergrund und nach _ensure_index. Ergibt (Treffer, Skriptstellen, Kontext für die KI, Befunde, Spielstände), unbekannte Namen, Events."""
        desc, named, terms, asked, event_ids = ask.desc, ask.named, ask.terms, ask.asked, ask.event_ids
        text_search, task_text, case_title, states, attached, typos_ok = ask.text_search, ask.task_text, ask.case_title, ask.states, ask.attached, ask.typos_ok
        mod = self.search.mod_root
        s, more = self.search, bool(self.cfg.get("look_more", True))
        ev_hits, ev_part = s.search_events(event_ids, progress=lambda m: self.q.put(("info", m)))
        s._load_files(lambda m: self.q.put(("info", m)))
        dbg = bugsearch.find_debug_keys(named, known=lambda k: k in s.defs)
        keys = chain.resolve_keys(s, named)          # exakt genannte Schlüssel, Schreibweise egal
        known = {k.lower() for k in keys}
        dbg = keys + [k for k in dbg if k.lower() not in known]
        got = precheck.Asked()                       # Namen aus dem Spiel und Varianten; ein Fehler hier darf die Suche nicht verhindern
        try:
            got = precheck.asked(s, self.index, named, case_title)
        except Exception as exc:  # noqa: BLE001
            self.q.put(("info", f"Vorprüfung nicht möglich: {exc}"))
        varied = {k.lower() for k in got.swaps}      # eine Variante ist kein eigenes Objekt
        dbg = list(dict.fromkeys([k for k in dbg if k.lower() not in varied or k in s.defs] + got.objects))[:8]
        self.q.put(("info", "Verfolge Auslösekette …"))
        ch_hits, ch_part, ch_facts, ch_events = chain.search_chain(s, dbg)
        obj_hits, obj_part, obj_facts = s.search_objects(dbg)
        ev_hits += [h for h in ch_hits if h.key not in event_ids] + obj_hits
        if not chain.is_text_issue(desc, task_text):      # Skript-Auffälligkeiten nur bei Mechanikfehlern
            obj_facts = ch_facts + obj_facts
        ev_part = "\n".join(p for p in (ev_part, ch_part, obj_part) if p)
        self.q.put(("info", "Suche Anzeigetexte …"))
        found_by: dict[str, set[str]] = {}
        loc_hits = s.search_loc(terms, found=found_by) if terms else []
        if asked:
            loc_hits = bugsearch.merge_hits(loc_hits, s.search_loc(asked, found=found_by))
        if event_ids or obj_hits:             # Event/Objekt steht im Vordergrund, keine doppelten Texte
            ev_keys = {h.key for h in ev_hits}
            loc_hits = [h for h in loc_hits if h.key not in ev_keys][:8]
            if keys and not text_search:      # sonst findet „Benea“ auch „Beneath the Waves“
                loc_hits = [h for h in loc_hits if any(k in h.key.lower() for k in known)]
        script_hits = s.search_script([h.key for h in loc_hits[:10]],
                                      progress=lambda m: self.q.put(("info", m)), found=found_by) if loc_hits else []
        # Textabgleich Screenshot <-> Lokalisierung (exakt, ohne KI)
        entries = []
        for h in ev_hits + loc_hits:
            if h.art == "Text":
                for lang in scanner.LANGS:
                    e = self.index.entries.get(lang, {}).get(h.key)
                    if e:
                        entries.append((f"{h.key} ({lang})", e.text))
        facts = bugsearch.compare_with_screen(desc, entries) + obj_facts
        pre_part = ""                         # ein Fehler hier darf die Suche nicht verhindern
        try:
            pre_facts, pre_part = precheck.run(s, self.index, dbg, [h.key for h in ev_hits if h.art == "Text"], got,
                                               named, chain.is_text_issue(desc, task_text), game, lambda m: self.q.put(("info", m)), more)
            facts = pre_facts + facts
        except Exception as exc:  # noqa: BLE001
            self.q.put(("info", f"Vorprüfung nicht möglich: {exc}"))
        unknown = []                          # „Meintest du …?“, ein Fehler hier darf die Suche nicht verhindern
        try:
            if self._names is None or self._names.s is not s:
                self._names = typos.Names(s, self.index, game)
            unknown = typos.look(self._names, f"{case_title}\n{named}", typos_ok)
            facts = facts + [typos.finding(t) for t in unknown]
        except Exception as exc:  # noqa: BLE001
            self.q.put(("info", f"Schlüssel nicht prüfbar: {exc}"))
        # Spiel-Logs
        self.q.put(("info", "Durchsuche Logs …"))
        needles = event_ids + ch_events + dbg + [h.key for h in ev_hits + loc_hits[:6] if h.art in ("Text", "Event")]
        log_hits = logs.search_logs(Path(self.cfg.get("log_dir", "")), needles) if ask.logs else []
        log_part = logs.format_log_hits(log_hits)
        # Abhängigkeiten der Events dieses Falls; ein Fehler hier darf die Suche nicht verhindern
        dep_events: list[str] = []
        try:
            ix = self.deps_page.index()
            low = {k.lower(): k for k in ix.event_defs}
            dep_events = list(dict.fromkeys(low[e.lower()] for e in event_ids + ch_events if e.lower() in low))
            ev_part = "\n".join([deps.summary(ix, e) for e in dep_events[:2]] + [ev_part]).strip("\n")
        except Exception as exc:  # noqa: BLE001
            self.q.put(("info", f"Abhängigkeiten nicht lesbar: {exc}"))
        ev_part = "\n\n".join(p for p in (pre_part, ev_part) if p)
        ctx = bugsearch.build_context_text(desc, loc_hits, script_hits, s, event_part=ev_part,
                                           facts=facts, log_part=log_part)
        ctx += lookup.lengths(s, ctx) if more else ""
        log_as_hits = [bugsearch.Hit("Log", h.file, h.text, h.file, h.line, 0) for h in log_hits]
        saves = None                          # Befunde aus den Spielständen auf den neuen Stand des Falls bringen
        try:
            look = states
            if not look and attached and savediff.tech_names(named, mod, game, self.index):
                self.q.put(("info", "Sehe im Spielstand nach …"))
                look = [savediff.load(attached[0])]
            saves = savediff.report(look, named, ctx, mod, game, self.index) if look else None
            if more and ask.expert and (look or attached) and not chain.is_text_issue(desc, task_text):      # für eine KI: Wer spielt da eigentlich?
                self.q.put(("info", "Sehe im Spielstand nach …"))
                own = lookup.player(savediff.in_order(look)[-1] if look else savediff.load(attached[0]), mod, game)
                saves = (saves[0], own + saves[1]) if saves else ("", own)
        except Exception as exc:  # noqa: BLE001
            self.q.put(("info", f"Spielstände konnten nicht ausgewertet werden: {exc}"))
        return (ev_hits + loc_hits, script_hits + log_as_hits, ctx, facts, saves), unknown, dep_events

    def _on_bug_done(self, payload):
        loc_hits, script_hits, ctx, facts, saves = payload
        self.bug_hits = loc_hits + script_hits
        self._bug_ctx_text = ctx
        if saves:
            self._save_text, self._save_facts = saves
            self._show_saves()
        self._bug_facts = facts = facts + self._save_facts
        self.jlog("Suche im Mod", "\n".join(f"- GESICHERTER BEFUND: {f}" for f in facts),
                  meta={"Suchbegriffe": self.var_terms.get(), "Treffer": len(self.bug_hits)},
                  files={"beschreibung.txt": self.txt_desc.get("1.0", "end").strip(), "suchkontext.txt": ctx,
                         "treffer.txt": "\n".join(f"{h.art}\t{h.key}\t{h.file}:{h.line}\t{h.text}"
                                                  for h in self.bug_hits)})
        self.bug_tree.delete(*self.bug_tree.get_children())
        for i, h in enumerate(self.bug_hits):
            self.bug_tree.insert("", "end", iid=str(i), tags=(h.art,),
                                 values=(tr(h.art), h.key, h.text if h.art == "Text" else tr(h.text), f"{h.file} : {h.line}"))
        self._typos, self._found_typos = self._found_typos, []
        self.show_typos()
        events = getattr(self, "_dep_events", [])
        self.deps_page.set_events(events)
        if events:
            self.jlog("Abhängigkeiten", "\n".join(f"- {x}" for x in self.deps_page.save_case_csv(events, self.case_id())))
        self._show_ctx()
        self.bug_nb.select(0)
        desc = self.txt_desc.get("1.0", "end").strip()
        self._set_text(self.txt_bug_de, self._bug_report_de(desc))
        self._set_text(self.txt_bug_en, self._bug_report_en(desc))
        n_ev = sum(1 for h in loc_hits if h.art == "Event")
        n_log = sum(1 for h in script_hits if h.art == "Log")
        self._set_busy(False, (f"{n_ev} Event(s), " if n_ev else "") +
                       f"{len(loc_hits) - n_ev} Texte, {len(script_hits) - n_log} Skriptstellen, "
                       f"{n_log} Log-Einträge" + (f", {len(facts)} gesicherte Befunde" if facts else "") + " gefunden.")
        self.save_case()
        if text := self.show_earlier():
            self.jlog("Schon gemeldet?", text)
        if self.mode == "anfaenger":
            self.beginner.found(loc_hits)

    # ---------- „Meintest du …?“ ----------
    def show_typos(self):
        if self.typo_panel.show(self._typos):
            self.typo_panel.pack(after=self._typo_row, fill="x", pady=(0, 6))
        else:
            self.typo_panel.pack_forget()

    def take_name(self, word: str, name: str, everywhere: bool):
        """Vorschlag in die Suche übernehmen und neu suchen. Beschreibung und Auftrag nur, wenn der Tester es angekreuzt hat."""
        if self.hindered():
            return
        rx = re.compile(rf"(?<![\w.]){re.escape(word)}(?!\w)", re.I)
        if everywhere:
            for t in (self.txt_desc, self.txt_task):
                text = t.get("1.0", "end-1c")
                if (new := rx.sub(name, text)) != text:
                    self._set_text(t, new)
        else:
            self._typos_ok = [w for w in self._typos_ok if w != word] + [word]      # steht weiter in der Beschreibung, gefragt wird dazu nicht noch einmal
        terms = self.var_terms.get()
        self.var_terms.set(rx.sub(name, terms) if rx.search(terms) else ", ".join(x for x in (terms.strip(" ,"), name) if x))
        self.start_bug_search()

    def leave_name(self, word: str):
        self._typos_ok = [w for w in self._typos_ok if w != word] + [word]
        self._typos = [t for t in self._typos if t["word"] != word]
        self.show_typos()
        self.save_case()

    def show_bug_hit(self):
        sel = self.bug_tree.selection()
        if sel:
            self._show_hit(self.bug_hits[int(sel[0])])
        else:
            self.show_all_hits()

    def _show_ctx(self):
        """Der ganze Text der Fundstellen, von vorn."""
        self._read_at = ""
        self.btn_all_hits.pack_forget()
        self._set_text(self.txt_bug_ctx, self._bug_ctx_text)

    def show_all_hits(self):
        """Vom einzelnen Treffer zurück zum ganzen Text, an die Stelle, an der man vorher war."""
        if not (at := self._read_at) or not self._bug_ctx_text:
            return
        held = self.focus_get_safe() is self.btn_all_hits
        self._show_ctx()
        self.txt_bug_ctx.yview(at)
        self.bug_tree.selection_set(())
        if held:                                             # der Knopf ist weg, die Tastatur soll nicht ins Leere gehen
            self.txt_bug_ctx.focus_set()

    COMPARE = "↔ Mit anderer Fassung vergleichen"

    def compare_at(self, title: str, names=(), files=(), **more) -> comparewin.Window:
        """Diese Stellen in einem eigenen Fenster: damals und jetzt."""
        return comparewin.Window(self, title, names, files, **more)

    def show_place(self, file: str, line: int, name: str = ""):
        """Eine Stelle im Skript der Mod in der Fehlersuche zeigen, nur zum Lesen. Der offene Fall ändert sich nicht."""
        self.show_step(caseview.SEARCH)
        self._show_hit(bugsearch.Hit("Skript", name or file.split("/")[-1], "", file, line, 0))

    def add_term(self, name: str):
        """Zu den Suchbegriffen der Fehlersuche dazunehmen, ohne gleich zu suchen."""
        terms = [x.strip() for x in self.var_terms.get().split(",") if x.strip()]
        self.var_terms.set(", ".join(terms + [name] * (name not in terms)))
        self.show_step(caseview.SEARCH)
        self.var_info.set(f"In den Suchbegriffen: {name}")

    def _snippet(self, h, radius: int) -> tuple[str, int]:
        """Zeilen um die Fundstelle, direkt aus der Datei. Sie kann aus der Mod oder aus dem Grundspiel stammen."""
        got = read_snippet(Path(self.var_mod.get()) / h.file, h.line, radius=radius)
        return got if got[1] else read_snippet(Path(self.var_game.get()) / h.file, h.line, radius=radius)

    def show_counted(self):
        """Zur vollständigen Tabelle in den Fundstellen, siehe lookup.table."""
        t = self.txt_bug_ctx
        if not (at := t.search(lookup.HEAD, "1.0")):         # dort steht gerade ein einzelner Treffer
            self.show_all_hits()
            self._show_ctx()
            at = t.search(lookup.HEAD, "1.0")
        if at:
            t.tag_add("head", at, f"{at} lineend")
            t.yview(at)

    def _show_counted(self):
        if self._bug_ctx_text is self._counted_in:
            return
        self._counted_in = self._bug_ctx_text
        if names := re.findall(rf"^{re.escape(lookup.HEAD)} ([^,\n]+)", self._bug_ctx_text, re.M):
            self.btn_counted.configure(text=f"📋 Vollständig ausgezählt: {', '.join(dict.fromkeys(names))}. Zur Tabelle ↓")
            self.btn_counted.pack(fill="x", side="top", before=next(w for w in self.txt_bug_ctx.master.pack_slaves() if w is not self.btn_counted), pady=(0, 4))
        else:
            self.btn_counted.pack_forget()

    def _show_hit(self, h):
        t = self.txt_bug_ctx
        self._read_at = self._read_at or t.index("@0,0")
        if self._bug_ctx_text and not self.btn_all_hits.winfo_manager():
            self.btn_all_hits.pack(side="top", anchor="w", before=t.master.pack_slaves()[0], pady=(0, 4))
        t.delete("1.0", "end")
        t.insert("end", f"{h.key}\n", "head")
        t.insert("end", f"{h.file}  (Zeile {h.line})\n\n", "head")
        if h.art == "Log":
            snippet, rel_line = read_snippet(Path(self.cfg.get("log_dir", "")) / h.file, h.line, radius=6)
            start = int(t.index("end-1c").split(".")[0])
            t.insert("end", snippet + "\n")
            if rel_line:
                t.tag_add("hit", f"{start + rel_line - 1}.0", f"{start + rel_line - 1}.end")
        elif h.art == "Text":
            snippet, rel_line = self._snippet(h, 3)
            start = int(t.index("end-1c").split(".")[0])
            t.insert("end", snippet + "\n")
            if rel_line:
                t.tag_add("hit", f"{start + rel_line - 1}.0", f"{start + rel_line - 1}.end")
        else:  # Skript oder Event
            block = self.search.block_at(h.file, h.line, max_lines=120 if h.art == "Event" else 60) if self.search else ""
            if not self.search and self._gone:
                self._index_back(h)
            if not block:                                    # geladener Fall, noch nicht gesucht, oder eine Datei des Grundspiels
                block = self._snippet(h, 25)[0]
            start = int(t.index("end-1c").split(".")[0])
            t.insert("end", block + "\n")
            for i, line in enumerate(block.splitlines()):
                if line.lstrip().startswith(f"{h.line} "):
                    t.tag_add("hit", f"{start + i}.0", f"{start + i}.end")
                    t.see(f"{start + i}.0")
                    break
        self.bug_nb.select(0)

    def _index_back(self, h):
        """Der Index war schon da und ist nur aus dem Speicher: im Hintergrund neu lesen und die Stelle dann ganz zeigen."""
        self._gone = False
        paths = self._paths()

        def work():
            try:
                self._ensure_index(*paths)
            except Exception:  # noqa: BLE001 – der Ausschnitt steht ja schon da
                return
            self.q.put(("callback", lambda: (sel := self.bug_tree.selection()) and self.bug_hits[int(sel[0])] is h and self._show_hit(h)))
        threading.Thread(target=work, daemon=True).start()

    def _bug_report_de(self, desc: str, ai: str = "") -> str:
        keys = [h.key for h in self.bug_hits if h.art == "Text"][:5]
        files = sorted({f"{h.file}:{h.line}" for h in self.bug_hits if h.art == "Skript"})[:8]
        out = [tr("Fehlerbeschreibung:"), desc or tr("(leer)"), "",
               tr("Wahrscheinlich betroffene Schlüssel:") + " " + ", ".join(keys), tr("Relevante Stellen:")] + [f"  {f}" for f in files]
        if self.version:
            out += ["", f"Version: {self.version}"]
        if ai:
            out += ["", f"— {tr('KI-Analyse')} —", ai]
        return "\n".join(out)

    def _bug_report_en(self, desc: str) -> str:
        keys = [h.key for h in self.bug_hits if h.art == "Text"][:5]
        files = sorted({f"`{h.file}` line {h.line}" for h in self.bug_hits if h.art == "Skript"})[:6]
        return "\n".join([
            "**[Bug] <short title>**",
            "**Description:** <bitte übersetzen oder KI-Analyse nutzen>",
            "**Possibly related keys:** " + ", ".join(f"`{k}`" for k in keys),
            "**Possibly relevant files:**", *[f"- {f}" for f in files],
            f"**Version:** {self.version}" if self.version else "",
        ]).strip()

    def analyse_bug(self, engine: str, review: str | None = None, ready: bool = False, searched: bool = False, steps: dict | None = None, pasted: tuple[str, str] | None = None):
        """engine: „ollama“, „claude“, „copy“ und „browser“ (nur der Prompt), „paste“ (pasted: Name der KI und ihre Antwort, es wird nichts gefragt). Ergebnis: Läuft jetzt etwas?
        steps: Schritte eines großen Falls (stages.py), None = noch nicht gefragt, leer = alles in einer Anfrage.
        review: Prüfer, None = wie eingestellt, leer = ohne Gegenprüfung.
        ready: Die lokale Analyse gibt es schon, nur Claudes Prüfung fehlt noch, weil das Kontingent leer war.
        searched: Gerade wurde neu gesucht. Fehlt die Vorprüfung trotzdem, geht es ohne sie weiter."""
        if self._beside and engine not in ("copy", "browser") and self.hindered():
            return
        if not level.asked(self):
            return
        desc = self.txt_desc.get("1.0", "end").strip()
        if not desc:
            self.notice("Fehlersuche", "Bitte zuerst den Fehler beschreiben.")
            return
        hard = self.var_complex.get()
        here, deep, online = ais.local(engine), ais.deep(engine), ais.online(engine)
        if hard and here:
            self.notice("Fehlersuche", self.ONLY_CLAUDE)
            return
        if not self._bug_ctx_text and not hard and engine != "paste":
            self.notice("Fehlersuche", "Bitte zuerst „Im Mod suchen“ ausführen.")
            return
        # Komplexes Thema: die lokale KI prüft nicht mit; ein zweiter Claude-Durchgang nur bei Prüfer „Claude“
        reviewer = self.reviewer() if review is None else review
        rev_engine = ais.named(reviewer)
        boss = rev_engine if ais.deep(rev_engine) else ais.boss(self, engine)      # wer drankommt, wenn die erste KI nicht weiterkommt
        by_boss, by_me = (lambda text: ais.say(text, boss)), (lambda text: ais.say(text, engine))
        rev_here, rev_deep = ais.local(rev_engine), ais.deep(rev_engine)
        me = self.engine_name(engine) if online else "Die lokale KI"
        review_on = (self.var_review.get() if review is None else bool(review)) and (not hard or not rev_here)
        auto = reviewer == "automatisch"
        rounds = max(1, int(self.cfg.get("review_rounds" if rev_here else "review_rounds_claude", 2)))
        rounds = 1 if ready or engine == "paste" else rounds      # eine eingefügte Antwort kann niemand überarbeiten
        have, origin, headless = "", "", False
        if engine == "paste":
            origin, (have, fine) = pasted[0], paste_box.tidy(pasted[1])
            headless = not fine
        if ready:
            shown = re.sub(r"^═══ Analyse ═══\n", "", self.txt_bug_ai.get("1.0", "end").lstrip()).split("\n═══")[0]
            have = self._last_bug_analysis or bugsearch.missing_evidence(shown) or "### Belege fehlen\n- Es fehlt: ein Beleg für die Ursache."
        no_local = hasattr(self, "_engines") and not self._engines[0]
        if here and no_local:
            if self.batch:
                self.notice("Fehlersuche", "Es ist kein lokales Modell da. Läuft Ollama? Mit Claude geht die Analyse auch ohne.")
            else:
                setupwin.need(self, engine)
            return
        if deep and not self.batch and not setupwin.need(self, engine):
            return
        if online and not cloud.ready(engine):
            if self.batch:
                self.notice("Fehlersuche", f"Für {me} ist kein Schlüssel hinterlegt. Eintragen unter ⚙ Einstellungen, „KI“.")
            else:
                setupwin.need(self, engine)
            return
        if (here or online) and not self.batch and not searched and precheck.HEAD not in self._bug_ctx_text and self.report_page.edition in ("", self.edition):
            self.start_bug_search()                          # Fall aus der Zeit vor der Vorprüfung; ein Suchlauf der Reihe steht in batch.py
            if self._busy:
                self._then = (self.case_id(), lambda: self.analyse_bug(engine, review, ready, searched=True))
                self.var_info.set("Den Fundstellen fehlt die Vorprüfung: Es wird neu gesucht, danach beginnt die Analyse.")
                return
        if here and steps is None and not self.batch and not ready:
            state = stages.fresh(desc, self.var_task.get().strip(), self._stages)
            if len(state["steps"]) > 1:
                stages.Window(self, state, lambda got: self.analyse_bug(engine, review, ready, searched, got or {}))
                return
        no_check = "Ohne Gegenprüfung: Es ist kein lokales Modell da. Soll geprüft werden, wähle als Prüfer Claude." if not here and review_on and rev_here and no_local else ""
        review_on = review_on and not no_check
        if engine not in ("copy", "browser") and not self.batch and not self.may_ask(engine, self.paid_requests(engine, review_on, rev_engine, auto, rounds)):
            if engine != "paste":
                return
            review_on, no_check = False, f"{self.engine_name(rev_engine)} wurde nicht gefragt. Die eingefügte Antwort ist nicht gegengeprüft."
        agreed = set() if self.batch else set(self._paid)    # wozu der Tester gerade Ja gesagt hat
        saves = self._mode_note() + retested.for_ai(self._retests) + self._save_part()
        ctx = self._bug_ctx_text or "(Es wurde vorher nicht gesucht – bitte selbst in den Dateien suchen.)"
        if (deep or engine == "copy") and len(ctx) > 15000:
            ctx = ctx[:15000] + "\n… (gekürzt – bitte bei Bedarf selbst in den Dateien nachsehen)"
        if engine == "browser" and len(ctx) > self.BROWSER:
            ctx = ctx[:self.BROWSER] + "\n… (gekürzt)"
        ctx = saves + ctx
        self.sync_files()
        self._ai_case = case = self.case_id()
        copies = self.files.copies(self._ai_case)
        images = [copies.get(str(p), p) for p in self.case_images()]
        desc, task_lines = bugsearch.split_task(desc)
        task = "\n".join([self.var_task.get().strip()] + task_lines).strip()
        more = bool(self.cfg.get("look_more", True))
        prompt = bugsearch.build_bug_prompt(desc, ctx, with_tools=(deep or engine == "copy"),
                                            images=[str(p) for p in images] if deep and engine != ais.CHATGPT else [], task=task, complex_topic=hard,
                                            look=online or here and self.can_look(), more=more)
        look, self._looked, self._looks = online or here and self.can_look(), "", []
        self._no_tools = False
        lost = {str(p.parent) for p in images if p not in copies.values()}        # ließ sich nicht in den Fallordner kopieren
        self._extra_dirs = sorted(lost) if deep else []
        self._pictures = list(images) if engine == ais.CHATGPT else []      # hängen an der Anfrage selbst
        if deep and getattr(self, "_last_bug_analysis", ""):     # zweite Analyse: Teststand mitgeben
            prompt += self._case_state()
            self._extra_dirs += self._state_dirs()
        if engine == "copy":
            self.copy_prompt(prompt + ("\n(Bilder bitte zusätzlich in das Eingabefeld ziehen.)" if images else ""))
            return
        if engine == "browser":
            note = "\n\nDer Tester zieht noch Bilder zum Fehler ins Eingabefeld. Sieh sie dir zuerst an, Debug-Tooltips zeigen oft Event-ID und Scopes.\n" if images else ""
            self.copy_prompt(cases.private(prompt + note + lang.answer_note()))
            self.var_info.set("Prompt kopiert. Im Browser einfügen" + (", dazu die Bilder ins Eingabefeld ziehen" if images else "") + ". Die Antwort kommt mit „📥 KI-Antwort einfügen …“ hierher.")
            return
        if engine == "paste":
            old = self.txt_bug_ai.get("1.0", "end-1c").strip()
            if old and not any(str(x.get("text") or "").strip() in old for x in self._answers if x.get("text")):      # aus der Zeit, bevor jede KI ihre letzte Antwort behielt
                self._answers = [x for x in self._answers if x.get("by") != "früher"] + [{"by": "früher", "model": "", "date": "", "text": old}]
            self._pasted_by = origin
            way = troublewin.used_name(origin)
            self._ai_used[way] = self._ai_used.get(way, 0) + 1
        if (here or online) and images:
            self.var_info.set(f"Hinweis: {me} sieht den Screenshot nicht, nur die Beschreibung." if online else "Hinweis: Das lokale Modell sieht den Screenshot nicht – nur die Beschreibung.")
        self.bug_nb.select(1)
        title = self._case_title()
        self.journal.name(case, title)
        self._follow = False
        self.journal.start_round(self.case_id(), "Analyse", task)

        self._escalated, self._ai_note, self._unchecked = False, "\n".join(x for x in (f"Eingefügte Antwort von {origin}." if origin else "", paste_box.NO_HEADS if headless else "", no_check) if x), ""
        granted = [boss in (engine, rev_engine) or bool(self.batch)]      # schon gefragt? Sonst erst, wenn Claude wirklich gebraucht wird
        run_stopped = lambda: self._cancel or (run[0] is not None and self._run is not run[0])
        run = [None]
        full_ctx = saves + self._bug_ctx_text if not rev_deep else ctx
        self._ai_verdict = ""
        places = [h.file for h in self.bug_hits if h.art == "Skript" and not bugsearch.name_list(h.file)]
        places = list(dict.fromkeys(places))
        self._claims, self._replaced = [], False
        evidence = "\n".join((ctx, desc, task))
        if here and not chain.has_script_evidence(ctx) and not chain.is_text_issue(desc, task, ctx):
            self.var_info.set("Hinweis: Kein Event und keine Auslösekette gefunden – besser error.log auswerten (Bereich „Mod prüfen“, „Log-Fehler“) "
                              "oder Claude nehmen." if self.report_page.multiplayer else
                              "Hinweis: Kein Event und keine Auslösekette gefunden – besser den Schlüssel aus dem "
                              "Debug-Tooltip ergänzen oder Claude nehmen.")

        current, start, seen = [prompt], [0], [evidence]     # Anfrage, Suchschritte davor und Belege des laufenden Schritts (bei kleinen Fällen: des ganzen Falls)
        if steps:
            rounds = 1                                       # eine Überarbeitung in einer einzigen Anfrage verlöre die Teilergebnisse
        no_place = "error.log und game.log" if self.report_page.multiplayer else "den Schlüssel aus dem Debug-Tooltip im Spiel"

        text_issue = chain.is_text_issue(desc, task, ctx)
        blind = self.blind() if here else ""
        if blind and auto and review_on and not text_issue:  # sein eigenes BESTÄTIGT zählt nicht, siehe unten
            blind += " " + by_boss("Darum geht der Fall danach an Claude.")
        if blind:
            self.jlog("Hinweis", blind)
        vanilla = lookup.Vanilla(self._paths()[1]) if more else None
        shown = text_issue and not self._auto                # einen Verdacht des Werkzeugs soll die KI nicht bloß abnicken

        def claims(analysis: str) -> list[str]:
            searched = [step for name, step in self._looks if name == "suche"] if look else None
            return [why for _, why in refuted(analysis)] + chain.check_claims(self.search, analysis, "\n".join(seen) + self._looked, searched)

        def refuted(analysis: str) -> list[tuple[str, str]]:
            """Schreibweisen, die die Ursache falsch nennt und die das Grundspiel genauso benutzt. Ein Fehler hier darf die Analyse nicht verhindern."""
            if not more or not here and not online:
                return []
            try:
                return lookup.refuted(self.search, vanilla, analysis)
            except Exception as exc:  # noqa: BLE001
                self.q.put(("info", f"Vergleich mit dem Grundspiel nicht möglich: {exc}"))
                return []

        def cleaned(analysis: str) -> str:
            """Widerlegtes steht am Ende nicht mehr als Ursache da."""
            wrong = [] if self._replaced or bugsearch.missing_evidence(analysis) else refuted(analysis)
            if not wrong:
                return analysis
            left = lookup.strip(analysis, wrong)
            self.q.put(("ai_chunk", "\n\n═══ Vergleich mit dem Grundspiel ═══\n" + "\n".join(f"- {why}" for _, why in wrong) + ("" if left else "\nDamit ist die genannte Ursache widerlegt, eine andere nennt die KI nicht.") + "\n"))
            self.jlog("Prüfung ohne KI", "\n".join(f"- {why}" for _, why in wrong), case=case, title=title)
            if left:
                return left
            self._ai_verdict = cases.NO_EVIDENCE
            return guessed("eine Ursache. Die genannte ist widerlegt:\n" + "\n".join(f"  {why}" for _, why in wrong))

        def enough(analysis: str) -> bool:
            """Zählt die Antwort der lokalen KI? Ohne nachzusehen nur bei einem Textfehler, dessen Beleg schon dasteht."""
            return len(self._looks) > start[0] or (shown and not claims(analysis))

        def guessed(why: str) -> str:
            return f"### Belege fehlen\n- Es fehlt: {why}\n- Als Nächstes prüfen: " + (", ".join(places[:4]) or no_place)

        def ask(complete, pr: str, must: bool = True) -> str:
            """must: Eine Ursache ohne einen einzigen Suchschritt gilt nicht. Nach Claudes Einwänden ist schon nachgesehen."""
            if not look:
                return complete(engine, pr)
            answer = complete(engine, pr, look=enough if must else (lambda text: True))
            if must and not bugsearch.missing_evidence(answer) and not enough(answer) and not self._no_tools:
                self.jlog("Prüfung ohne KI", "- Ursache genannt, ohne nachzusehen, auch nach Aufforderung. Zählt nicht.", case=case, title=title)
                return guessed(f"ein Beleg. {me} hat eine Ursache genannt, ohne ein einziges Mal nachzusehen, auch nach Aufforderung.")
            return answer

        def looked(limit: int = 9000) -> str:
            """Was die lokale KI selbst nachgesehen hat, als Beleg für die nächste Runde und für den lokalen Prüfer."""
            text = self._looked if len(self._looked) <= limit else self._looked[:limit] + "\n… (gekürzt)"
            return f"\n\n## Selbst nachgesehen (Ergebnisse der Werkzeuge, verlässlich)\n{text}\n" if text else ""

        def quoted(analysis: str) -> str:
            """Stellen, die die Analyse nennt, für den lokalen Prüfer. Was es davon nicht gibt, steht auch im Verlauf und zählt als nicht belegt."""
            try:
                files = list(getattr(self.search, "lines", None) or ())
                text, wrong = cited.collect(analysis, step_paths[0], step_paths[1], files, min(9000, int(self.cfg.get("ollama_num_ctx", 32768)) // 3))
            except Exception as exc:  # noqa: BLE001 – ohne das Nachlesen geht die Prüfung wie früher
                self.q.put(("info", f"Genannte Stellen nicht lesbar: {exc}"))
                return ""
            if wrong:
                self.q.put(("ai_chunk", "(Nachgelesen, ohne KI: " + " ".join(wrong) + ")\n"))
                told = "\n".join(self._claims)
                self._claims += [w for w in wrong if w not in told and not any(f"Die Datei {f}" in w and f in told for f in re.findall(r"[\w./\-]+\.\w{3,4}\b", w))]
            return text

        def again(complete, analysis: str, objections: str, must: bool = True) -> str:
            return ask(complete, bugsearch.build_revision_prompt(current[0] + looked(), analysis, objections), must)

        def checked(complete, analysis: str) -> str:
            """Antwort der lokalen KI ohne KI prüfen; bei erfundenen Belegen einmal lokal nachbessern lassen."""
            if not here and not online or bugsearch.missing_evidence(analysis):
                return analysis
            self._claims = claims(analysis)
            if not self._claims or online:                   # eine zweite Runde kostete noch einmal, der Einwand steht am Ergebnis
                return analysis
            objections = "Automatische Prüfung (kein KI-Ergebnis):\n" + "\n".join(f"- {c}" for c in self._claims)
            objections += "\nLässt sich die Ursache nicht mit einer gezeigten Zeile belegen, antworte nur mit ### Belege fehlen."
            objections += "\nSieh vorher mit den Werkzeugen suche und lies nach." if look and not self._looked else ""
            self.q.put(("ai_chunk", f"\n\n═══ {objections}\n═══ Überarbeitung (lokal) ═══\n"))
            better = again(complete, analysis, objections)
            if bugsearch.missing_evidence(better):
                self._claims = []
                return better
            left = claims(better)
            if len(left) <= len(self._claims):
                analysis, self._claims = better, left
            if chain.NO_LINE in self._claims and chain.NO_LINE in left and not text_issue:
                self._claims = []                     # auch im zweiten Anlauf ohne Beleg: Das ist geraten
                analysis = guessed("eine Skriptzeile, die die Ursache zeigt. Die lokale KI hat auch auf Nachfrage keine genannt.")
            self.jlog("Prüfung ohne KI", "\n".join(f"- {c}" for c in self._claims) or "- keine Beanstandung mehr", case=case, title=title)
            return analysis

        def in_steps(complete) -> str:
            """Jeden offenen Punkt einzeln bearbeiten und sofort speichern, dann alles zusammenführen."""
            put = lambda s: self.q.put(("ai_chunk", s))
            todo, total = steps["steps"], len(steps["steps"])
            whole = task
            self.q.put(("callback", lambda st=json.loads(json.dumps(steps)): stages.keep(self, case, st)))       # auch geänderte Punkte überleben einen Abbruch
            for n, s in enumerate(todo, 1):
                put(f"\n\n═══ Schritt {n} von {total} ═══\n{s['text']}\n\n")
                if s.get("answer"):
                    put(s["answer"] + "\n")
                    continue
                if self.batch and self.batch.stop:           # angehalten: Was fertig ist, steht im Entwurf
                    self.batch.fail(f"angehalten bei Schritt {n} von {total}, dort geht es beim nächsten Mal weiter")
                    raise Cancelled()
                self.q.put(("info", f"Schritt {n} von {total}: {s['text'][:80]} …"))
                if self.search is None:
                    self._ensure_index(*step_paths)
                part = stages.findings(self.search, saves + self._stage_ctx, s["text"])
                seen[:], start[0] = [evidence, part], len(self._looks)
                current[0] = bugsearch.build_bug_prompt(desc, part, with_tools=False, task=stages.about(s["text"], n, total, whole), look=look, part=True, more=more)
                answer = checked(complete, ask(complete, current[0]))
                gap = bugsearch.missing_evidence(answer)
                s.update(answer=gap or answer, state=stages.UNCLEAR if gap else stages.DONE)
                self.q.put(("callback", lambda st=json.loads(json.dumps(steps)): stages.keep(self, case, st)))
            put("\n\n═══ Zusammenfassung ═══\n")
            self.q.put(("info", "Führe die Ergebnisse zusammen …"))
            final = stages.join(desc, todo, lambda pr: complete(engine, pr))
            put("\n\n═══ Ergebnis ═══\n" + final)
            seen.extend(s["answer"] for s in todo)           # ihre Belege sind schon geprüft
            current[0], self._claims = prompt, [] if bugsearch.missing_evidence(final) else claims(final)
            self.q.put(("callback", lambda st=json.loads(json.dumps(steps)) | {"done": True}: stages.keep(self, case, st)))
            return final

        def claude_may(why: str) -> bool:
            """Darf der Fall jetzt weiter an Claude? Gefragt wird erst hier, weil es vorher niemand weiß."""
            if not granted[0]:
                granted[0] = costs.allowed_from_thread(self, (blind.split(" Darum")[0] + "\n" if blind else "") + by_boss(f"{why}\nSoll Claude den Fall „{title[:60]}“ prüfen? Das kostet Kontingent."), run_stopped, boss)
                self._paid = agreed | ({boss} if granted[0] else set())
                if not granted[0] and not run_stopped():
                    self._ai_note = by_boss("Claude wurde nicht gefragt. Es bleibt beim Ergebnis der lokalen KI." if here else "Claude wurde nicht gefragt. Es bleibt beim Ergebnis von oben.")
                    self.q.put(("ai_chunk", f"\n\n({self._ai_note})\n"))
            return granted[0]

        def by_claude(complete, pr: str) -> str:
            """Claude als Prüfer. Leer, wenn sein Kontingent aufgebraucht ist: Die fertige Analyse soll dann nicht verloren gehen."""
            try:
                if self.batch and self.batch.empty:          # in dieser Reihe schon leer: nicht bei jedem Entwurf wieder fragen
                    raise costs.UsedUp(self.batch.empty)
                return complete(boss, pr)
            except costs.UsedUp as exc:
                self._unchecked = str(exc)
                self._ai_note = f"{exc}\n{by_boss('Die Analyse steht unten, aber ohne Prüfung durch Claude.')}"
                self.q.put(("ai_chunk", f"\n\n({self._ai_note})\n"))
                return ""

        def next_one() -> bool:
            """Der nächste Prüfer nach dem, der gerade ausgefallen ist. Nur mit eigener Reihenfolge, und nur nach einem Ja, wenn er etwas kostet."""
            nonlocal rev_engine, rev_here, rev_deep, boss, by_boss
            rows = ais.chain(self)[1:] if ais.ranked(self) else []
            rows = [e for e in rows[rows.index(rev_engine) + 1:] if e != engine and ais.there(self, e)] if rev_engine in rows else []
            if not rows or run_stopped():
                return False
            new = rows[0]
            if not ais.local(new) and new not in self._paid:
                if self.batch or not costs.allowed_from_thread(self, f"{self._ai_note.splitlines()[0]}\n\n{costs.text(1, '', new)}", run_stopped, new):
                    return False
                self._paid = self._paid | {new}
            rev_engine, rev_here, rev_deep = new, ais.local(new), ais.deep(new)
            boss = new if rev_deep else boss
            by_boss = lambda text: ais.say(text, boss)
            return True

        def by_other(complete, pr: str) -> str:
            """Lokaler Prüfer oder Gemini. Leer, wenn er ausfällt: Claudes fertige und bezahlte Analyse soll dann nicht verloren gehen."""
            try:
                return complete(rev_engine, pr)
            except Exception as exc:  # noqa: BLE001
                if engine == rev_engine and here or run_stopped() or isinstance(exc, Cancelled):
                    raise
                self._ai_note = f"Ohne Gegenprüfung: Die lokale KI antwortet nicht ({str(exc)[:120]})." if rev_here else f"Ohne Gegenprüfung: {' '.join(str(exc).split())[:300]}"
                self.q.put(("ai_chunk", f"\n\n({self._ai_note})\n"))
                return ""

        def claude_fix(review: str) -> str:
            fixed = bugsearch.corrected_analysis(review)
            if fixed:
                self._replaced, self._claims = True, []
                self.q.put(("ai_chunk", by_boss("\n\n═══ Claudes korrigierte Fassung wird übernommen ═══\n")))
            return fixed

        def settle(complete, analysis: str) -> str:
            """Lokale KI ohne Beleg: nicht prüfen lassen, sondern an Claude geben (wenn er prüfen darf) oder so stehen lassen."""
            gap = bugsearch.missing_evidence(analysis)
            if review_on and (auto or rev_deep):
                if ais.there(self, boss) and not claude_may(f"{me} hat keinen Beleg gefunden."):
                    pass
                elif ais.there(self, boss):
                    self.q.put(("ai_chunk", by_boss("\n\n═══ Belege fehlen → Claude sucht selbst ═══\n")))
                    fixed = claude_fix(by_claude(complete, bugsearch.build_review_prompt(desc, ctx, gap, task=task, with_fix=True, gap=True)))
                    self._escalated = not self._ai_note
                    if fixed:
                        self._ai_verdict = "KORRIGIERT"
                        return fixed
                else:
                    self.q.put(("ai_chunk", by_boss("\n\n(Belege fehlen. Claude Code nicht gefunden – nicht weiter geprüft.)\n") if boss else "\n\n(Belege fehlen. Nicht weiter geprüft.)\n"))
            self._ai_verdict = cases.NO_EVIDENCE
            self._claims = [c for c in chain.check_claims(self.search, gap, evidence) if c.endswith("gibt es in der Mod nicht.")]
            return gap

        def job(complete):
            return cleaned(analysed(complete))

        def analysed(complete):
            # Prüfer kann unterwegs wechseln (next_one), darum gelten rev_engine und die übrigen immer so, wie sie gerade sind
            put = lambda s: self.q.put(("ai_chunk", s))
            if blind:
                put(f"({blind})\n\n")
            if review_on:
                put("═══ Analyse ═══\n")
            analysis = have or (in_steps(complete) if steps else checked(complete, ask(complete, prompt)))
            if have:
                put(have)
            if engine == "paste":
                self.jlog(f"Antwort eingefügt ({origin})", files={"eingefuegt_antwort.txt": pasted[1]}, case=case, title=title)
                self.q.put(("for_case", (case, "ai_said", (origin, "eingefügt", have))))
                if gap := bugsearch.missing_evidence(have):
                    self._ai_verdict = cases.NO_EVIDENCE
                    return gap
                if self.search is None and step_paths[0].is_dir():
                    self._ensure_index(*step_paths)
                self._claims = claims(have)
            no_cause = lambda: (here or online) and not self._replaced and bugsearch.missing_evidence(analysis)
            if no_cause():
                return settle(complete, analysis)
            if not review_on:
                return analysis
            verdict = "UNKLAR"
            for r in range(rounds):
                put(f"\n\n═══ Gegenprüfung {r + 1} ({self.engine_name(rev_engine)}) ═══\n")
                ask_for = bugsearch.build_review_prompt(desc, full_ctx + (looked() + quoted(analysis) if not rev_deep else ""), analysis, task=task,
                                                        with_fix=rev_deep, origin=origin)
                review = by_claude(complete, ask_for) if rev_deep else by_other(complete, ask_for)
                while not review and self._ai_note and next_one():      # der Prüfer ist ausgefallen: der nächste aus den Einstellungen
                    put(f"\n\n═══ Gegenprüfung {r + 1} ({self.engine_name(rev_engine)}) ═══\n")
                    ask_for = bugsearch.build_review_prompt(desc, (ctx if rev_deep else saves + self._stage_ctx) + ("" if rev_deep else looked() + quoted(analysis)), analysis, task=task, with_fix=rev_deep, origin=origin)
                    before, self._ai_note, self._unchecked = self._ai_note, "", ""
                    review = by_claude(complete, ask_for) if rev_deep else by_other(complete, ask_for)
                    self._ai_note = self._ai_note or ("" if review else before)
                if not review and self._ai_note:
                    if not rev_deep:        # gar nicht geprüft, also auch kein Urteil
                        self._ai_verdict = ""
                        return analysis
                    break
                verdict = bugsearch.parse_verdict(review)
                if verdict == "BESTÄTIGT":
                    break
                fixed = claude_fix(review) if rev_deep else ""
                if fixed:
                    analysis = fixed
                    break
                if r == rounds - 1:
                    break
                put(f"\n\n═══ Überarbeitung {r + 1} ═══\n")
                try:
                    analysis = again(complete, analysis, review, must=not rev_deep)
                except costs.UsedUp as exc:           # die erste Fassung ist besser als nichts
                    self._ai_note = f"{exc}\nDie Analyse steht unten, die Einwände der Gegenprüfung sind nicht eingearbeitet."
                    put(f"\n\n({self._ai_note})\n")
                    break
                if no_cause():                        # nach den Einwänden gibt sie zu, dass der Beleg fehlt
                    return settle(complete, analysis)
            if verdict == "BESTÄTIGT" and engine == rev_engine and not rev_deep and not self._looks and not (shown and not self._claims):
                verdict = "UNKLAR"                    # dasselbe Modell nickt seine eigene Vermutung ab
                put("\n\n═══ Das eigene BESTÄTIGT zählt nicht: Für die Analyse wurde nichts nachgesehen ═══\n")
            # Automatisch: Claude nur, wenn die lokale Prüfung nicht eindeutig ist oder eine Prüfung ohne KI anschlägt
            if auto and rev_here:
                files = getattr(self.search, "_files", None) or []
                missing = bugsearch.unsaved_event_targets(analysis, files)
                if verdict == "BESTÄTIGT" and self._claims:
                    verdict = "TEILWEISE"             # Prüfer nickt ab, obwohl Belege nachweislich fehlen
                if verdict != "BESTÄTIGT" or missing:
                    why = (f"Urteil {verdict}" if verdict != "BESTÄTIGT" else "") + \
                          (f"{' und ' if verdict != 'BESTÄTIGT' else ''}event_target ohne Speicherung: "
                           f"{', '.join(missing)}" if missing else "")
                    if ais.there(self, boss) and not claude_may(f"Die lokale Prüfung ist nicht eindeutig ({why})."):
                        pass
                    elif ais.there(self, boss):
                        put(by_boss(f"\n\n═══ Lokale Prüfung nicht eindeutig ({why}) → Claude prüft ═══\n"))
                        review = by_claude(complete, bugsearch.build_review_prompt(
                            desc, ctx, analysis, task=task, with_fix=True, origin=origin))
                        verdict = bugsearch.parse_verdict(review) if review else verdict
                        self._escalated = bool(review)
                        fixed = claude_fix(review) if verdict != "BESTÄTIGT" else ""
                        if fixed:
                            analysis = fixed
                        elif verdict != "BESTÄTIGT" and review and engine != "paste":
                            put(by_boss("\n\n═══ Überarbeitung nach Claudes Einwänden ═══\n"))
                            analysis = again(complete, analysis, review, must=False)
                            if no_cause():            # Claude war schon dran
                                self._ai_verdict = cases.NO_EVIDENCE
                                return bugsearch.missing_evidence(analysis)
                    else:
                        put(by_boss(f"\n\n(Lokale Prüfung nicht eindeutig: {why}. Claude Code nicht gefunden – nicht weiter geprüft.)\n") if boss else f"\n\n(Lokale Prüfung nicht eindeutig: {why}. Nicht weiter geprüft.)\n")
            if verdict == "BESTÄTIGT" and self._claims and not rev_deep and not self._escalated:
                verdict = "TEILWEISE"
            self._ai_verdict = "KORRIGIERT" if self._replaced else verdict
            return analysis

        def done(final: str):
            v = self._verdict
            gap = v == cases.NO_EVIDENCE
            self._last_bug_analysis = "" if gap else final      # keine Ursache: nichts für Bugreport und Testmod
            de, en = split_answer(final)
            if gap:
                de = tr(("Belege fehlen: Die KI hat keine Ursache gefunden. " if origin or online else "Belege fehlen: Die lokale KI hat keine Ursache gefunden. ") + "Unten steht, was als Nächstes zu prüfen ist. "
                        "Das kommt nicht in den Bugreport.") + "\n\n" + de
                en = self._bug_report_en(desc)                  # sonst bliebe der Text einer früheren Analyse stehen
                self.var_info.set(self.var_info.get() + " · Belege fehlen")
            elif v:
                head = {"BESTÄTIGT": "Gegenprüfung: BESTÄTIGT",
                        "TEILWEISE": "Gegenprüfung: nur TEILWEISE bestätigt – vor dem Melden im Spiel prüfen!",
                        "KORRIGIERT": "Gegenprüfung: KORRIGIERT – die lokale Analyse war falsch oder unvollständig. Unten "
                                      "steht Claudes Fassung, sie ist nicht noch einmal geprüft. Im Spiel testen!",
                        "WIDERLEGT": "Gegenprüfung: WIDERLEGT – Ergebnis nicht melden, erst klären!"}.get(
                    v, "Gegenprüfung: kein klares Urteil – vor dem Melden prüfen!")
                if getattr(self, "_escalated", False):
                    head += "\n" + by_boss("(Die lokale Prüfung war nicht eindeutig – Claude hat geprüft.)")
                elif rev_engine == engine and not self._replaced:
                    head += "\n(Hinweis: Analyse und Prüfung mit demselben Modell – dieselben Wissenslücken, "\
                            "darum nur eingeschränkt aussagekräftig. Vor dem Melden: Prüfer = Claude.)"
                de_head = by_boss(head) if boss else head.split(" Vor dem Melden")[0]
                de = tr(de_head) + "\n\n" + de
                self.var_info.set(self.var_info.get() + f" · {head.split(' –')[0]}")
            elif hard:
                de = tr("Ohne Gegenprüfung (komplexes Thema). Für einen zweiten Durchgang: Prüfer = Claude oder "
                        "unten eine Rückfrage stellen.") + "\n\n" + de
            if self._claims:
                de = (tr("Automatische Prüfung (ohne KI) – nicht belegt:") + "\n" + "\n".join(f"- {tr(c)}" for c in self._claims)
                      + "\n\n" + de)
            if blind:
                de = tr(blind) + "\n\n" + de
            if self._unfinished:
                de = "⚠ " + tr(self._unfinished) + "\n\n" + de
            if self._ai_note:
                de = tr(self._ai_note) + "\n\n" + de
                self.var_info.set(self._ai_note.splitlines()[0] + " · " + self.var_info.get())
            self._set_text(self.txt_bug_de, self._bug_report_de(desc, de))
            if en:
                self._set_text(self.txt_bug_en, en)
            self._result = cases.SOLO if deep and not v and final.strip() else cases.result_of(final, v)
            if self._auto and v == "BESTÄTIGT" and not self._proof and (rev_deep or getattr(self, "_escalated", False)):
                self._proof = proof.CLAUDE
            self._new_glance()
            self.save_case()
            self.report_page.show_proof()
        self._stage_ctx, step_paths = self._bug_ctx_text, self._paths()
        self._paid = agreed | ({boss} if granted[0] else set())
        beside = (by_me(f"Claude analysiert noch den Fall „{title[:60]}“. Danach geht es wieder."), by_me("Claude arbeitet. Du kannst andere Fälle öffnen und weiterarbeiten."), case) if deep and not self.batch and self.mode != "anfaenger" else None
        self.run_ai(engine, prompt, self.txt_bug_ai, self.badge_bug, done, job=job, beside=beside)
        run[0] = self._run
        return True

    BROWSER = 30000                                      # Zeichen der Fundstellen für eine KI im Browser, sie kann nicht selbst nachsehen

    @staticmethod
    def paid_requests(engine: str, review_on: bool, rev_engine: str, auto: bool, rounds: int) -> dict[str, int]:
        """KI -> wie viele Anfragen es höchstens werden, soweit vor dem Start bekannt. Ob „automatisch“ an Claude weitergibt, zeigt sich erst später."""
        n: dict[str, int] = {}

        def add(who: str, times: int, looks: bool = False):
            if who in costs.PAID and times:                  # sieht Gemini selbst nach, ist jeder Schritt eine eigene Anfrage
                n[who] = n.get(who, 0) + times * (localtools.STEPS + 2 if looks and who in cloud.PROVIDERS else 1)
        add(engine, 1, True)
        if review_on:
            add(rev_engine, rounds)
            add(engine, rounds - 1, True)                    # Überarbeitungen nach Einwänden
            add(engine, 2 if engine == "claude" else 1, True) if auto else None
        return n

    def may_ask(self, engine: str, n: dict[str, int] | int = 1) -> bool:
        """Vor dem Start: Kostet es Kontingent, muss der Tester zustimmen, je KI einzeln, außer er hat die Rückfrage für sie abgeschaltet."""
        if self._beside and self.hindered():                 # sonst gälte das Ja für den laufenden Auftrag
            return False
        if isinstance(n, int):                               # nur an diese KI
            n = {engine: n} if engine in costs.PAID and n else {}
        self._paid = set()
        for who, times in n.items():
            if who == "claude" and not find_claude():        # ohne Claude Code gibt es gleich eine eigene Meldung
                self._paid.add(who)
                continue
            parts = "" if times == 1 else "Sie sieht selbst in den Dateien nach, und jeder Schritt zählt als Anfrage. Oft sind es weniger." if who in cloud.PROVIDERS else \
                "Gezählt sind Analyse, Gegenprüfung und Überarbeitung. Oft sind es weniger."
            if not costs.allowed(self, costs.text(times, parts, who), who):
                self._paid = set()
                self.var_info.set(f"Nicht gestartet, {costs.PAID[who]} wurde nicht gefragt.")
                return False
            self._paid.add(who)
        return True

    def find_similar(self):
        """Weitere Fehler derselben Art in der ganzen Mod, ohne KI. Der offene Fall bleibt."""
        if self.hindered():
            return
        self.report_page.link_entered()
        self.keep_case()                                     # damit „Schon gemeldet?“ ihn kennt
        win = similar.Window(self, "\n".join([self._case_text(), self._last_bug_analysis, *self._bug_facts]))
        win.run()

    def blind(self) -> str:
        """Hinweis, wenn das gewählte lokale Modell nicht selbst nachsehen kann. Leer, wenn es das kann, abgeschaltet oder unbekannt ist."""
        model = self.model()
        known = self._abilities.get(model)
        return f"Das Modell {model} kann nicht selbst in den Dateien nachsehen, es kennt nur die Fundstellen." if self.cfg.get("local_tools", True) and known and "tools" not in known else ""

    def can_look(self) -> bool:
        """Darf und kann das gewählte lokale Modell selbst nachsehen?"""
        return bool(self.cfg.get("local_tools", True)) and "tools" in self._abilities.get(self.model(), ())

    # ---------- Spielstände auswerten ----------
    SAVES_HINT = "einer = Zustand deines Reichs, zwei (vor und nach dem Fehler) = was sich geändert hat"

    def _case_text(self) -> str:
        return "\n".join((self.txt_desc.get("1.0", "end").strip(), self.var_terms.get(), self.var_task.get()))

    def compare_saves(self):
        files = filedialog.askopenfilenames(initialdir=self._save_dir(), filetypes=[("Spielstand", "*.sav")],
                                            title="Einen oder zwei Spielstände wählen (Strg + Klick)")
        if not files:
            return
        if self._beside and self.hindered():
            return
        if len(files) > 2:
            messagebox.showinfo("Spielstände", "Bitte höchstens zwei Spielstände markieren (Strg + Klick).")
            return
        paths = [Path(f) for f in files]
        self.cfg["last_save_dir"] = str(paths[0].parent)
        self._set_busy(True, "Lese Spielstände …")
        case = self.case_id()
        ctx, case_text = self._bug_ctx_text, self._case_text()
        mod, game = self._paths()
        index, more = self.index, bool(self.cfg.get("look_more", True)) and self.expert

        def work():
            try:
                states = savediff.in_order([savediff.load(p) for p in paths])
                text, facts = savediff.report(states, case_text, ctx, mod, game, index)
                self.q.put(("for_case", (case, "saves_done", (states, text, (lookup.player(states[-1], mod, game) if more else []) + facts))))
            except Exception as exc:  # noqa: BLE001
                self.q.put(("error", f"Spielstände konnten nicht ausgewertet werden: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _save_dir(self) -> str:
        last = self.cfg.get("last_save_dir", "")
        if last and Path(last).is_dir():
            return last
        newest = pages.rp.newest_saves(self.save_root, 1)
        return str(newest[0].parent if newest else self.save_root)

    def _on_saves_done(self, payload):
        states, text, facts = payload
        self._bug_facts = [f for f in self._bug_facts if f not in self._save_facts] + facts
        self._save_states, self._save_text, self._save_facts = states, text, facts
        self._show_saves()
        for s in states:
            self.report_page.add_save(s.path)
        self.sync_files(again=[s.path for s in states])       # Kopie = der Stand, der gerade ausgewertet wurde
        a, b = states[0], states[-1]
        self.jlog("Spielstände ausgewertet", "\n".join(f"- GESICHERTER BEFUND: {f}" for f in facts),
                  meta={"Vorher": str(a.path), "Nachher": str(b.path)} if a is not b else {"Spielstand": str(a.path)},
                  files={"spielstand_auswertung.txt": text})
        self.see_step(caseview.SEARCH)
        self.bug_nb.select(self.txt_saves.master)
        if a is b:
            self._set_busy(False, f"Spielstand ausgewertet: {a.path.name} ({a.date}). Geht bei der nächsten Analyse mit an die KI.")
        else:
            self._set_busy(False, f"Spielstände verglichen: {a.path.name} ({a.date}) → {b.path.name} ({b.date}). "
                                  "Geht bei der nächsten Analyse mit an die KI.")
        self.save_case()

    def _show_saves(self):
        t = self._save_text
        if self._save_facts:
            t = "GESICHERTE BEFUNDE\n" + "\n".join(f"- {f}" for f in self._save_facts) + "\n\n" + t
        self._set_text(self.txt_saves, t)
        names = re.findall(r"^(?:Vorher|Nachher|Spielstand):\s+(.+?) – ", self._save_text, re.M)
        self.var_saves.set(" → ".join(names) if names else
                           self.SAVES_HINT)

    def _mode_note(self) -> str:
        return bugsearch.MULTIPLAYER_NOTE if self.report_page.multiplayer else ""

    def _save_part(self) -> str:
        if not self._save_text and not self._save_facts:
            return ""
        facts = ("## GESICHERTER BEFUND aus den Spielständen\n" + "\n".join(f"- {f}" for f in self._save_facts) + "\n\n"
                 if self._save_facts else "")
        return facts + (self._save_text[:9000] + "\n\n" if self._save_text else "")

    # ---------- Stand des Falls für Claude ----------
    def _state_dirs(self) -> list[str]:
        """Ordner, die Claude bei einer Rückfrage zusätzlich lesen darf: Debug-Protokoll des Falls und Testmod."""
        t = self.testmod_page.tm
        dirs = [self.journal.case_dir(self.case_id())] + ([t.root] if t.exists else [])
        return [str(d) for d in dirs if d.is_dir()]

    def _case_state(self, limit: int = 14000) -> str:
        """Was der Tester inzwischen geändert und getestet hat – Claude sieht sonst nur die unveränderte Beta."""
        self.journal.name(self.case_id(), self._case_title())
        label = self.testmod_page.RESULT_LABEL
        t, case = self.testmod_page.tm, self.case_id()
        name = "öffentlichen Fassung" if self.edition == locate.PUBLIC else "Beta"
        out = ["\n\n## AKTUELLER STAND DES FALLS (vom Werkzeug, Zeit " + time.strftime("%d.%m.%Y %H:%M") + ")"]
        if t.exists:
            for s in t.status():
                if s.get("case") not in ("", None, case):
                    continue
                res = t.result("file", s["rel"])
                out.append(f"\n### Testmod-Datei {s['rel']} – {s['state']}, Test im Spiel: {label.get(res, res)}"
                           + (f" (Notiz: {s['note']})" if s.get("note") and res else ""))
                try:
                    diff = t.diff(s["rel"])
                except OSError:
                    diff = ""
                out.append(f"```diff\n{diff}\n```" if diff else f"(noch keine Änderung gegenüber der {name})")
            for key, texts in t.loc_entries().items():
                m = t.meta("loc", key)
                if m.get("case") not in ("", None, case):
                    continue
                res = t.result("loc", key)
                out.append(f"\n### Textkorrektur {key} – Test im Spiel: {label.get(res, res)}"
                           + (f" (Notiz: {m['note']})" if m.get("note") else ""))
                out += [f"{l}: \"{x}\"" for l, x in texts.items()]
            fails = [a for a in t.attempts() if a.get("case") in ("", None, case)]
            if fails:
                out.append("\n### Fehlversuche (im Spiel getestet, hat nicht geholfen)")
                out += [f"- {a['when']} {a['id']}: {a.get('note') or 'ohne Notiz'}" for a in fails[-6:]]
        if len(out) == 1:
            out.append("In der Testmod gibt es zu diesem Fall noch keine Änderungen.")
        text = "\n".join(out)
        if len(text) > limit:
            text = text[:limit] + "\n… (gekürzt – vollständig im Testmod-Ordner)"
        needles = [h.key for h in self.bug_hits if h.art in ("Event", "Objekt")][:8]
        log = logs.format_log_hits(logs.search_logs(Path(self.cfg.get("log_dir", "")), needles)) if needles else ""
        if log:
            text += "\n\n" + log[:3000]
        return (text + "\n\nDiese Ordner darfst du zusätzlich lesen: Debug-Protokoll des Falls "
                f"({self.journal.case_dir(case)}; zuerst uebersicht.md, dann verlauf.md)"
                + (f" und Testmod ({t.root})" if t.exists else "")
                + f". Die Dateien der {name} im aktuellen Ordner enthalten die Änderungen der Testmod NICHT.")

    # ---------- Was geht an die KI? ----------
    def case_images(self) -> list[Path]:
        """Bilder aus Fehlersuche und Bugreport."""
        return [p for p in dict.fromkeys(self.images + self.report_page.shots) if p.is_file()]

    def ai_line(self) -> str:
        """Kurze Aufzählung für die Zeile über den Ergebnissen, schon in der Anzeigesprache."""
        desc, own = bugsearch.split_task(self.txt_desc.get("1.0", "end").strip())
        if not desc:
            return ""
        count = lambda n, one, many: [tr(one if n == 1 else f"{n} {many}")] if n else []
        text = [tr("Beschreibung")] + [tr(x) for x, yes in (("Auftrag", own or self.var_task.get().strip()), ("Fundstellen", self._bug_ctx_text),
                                                            ("Auswertung der Spielstände", self._save_text)) if yes]
        pics = self.case_images()
        files = count(len(pics), "1 Bild", "Bilder") + count(sum(p.is_file() for p in self.report_page.saves), "1 Spielstand", "Spielstände")
        more = [tr("bisherige Analyse"), tr("Stand der Testmod"), tr("Log-Zeilen")] if getattr(self, "_last_bug_analysis", "") else []
        out = []
        for e in (e for e in ais.order(self) if ais.deep(e) and ais.offered(self, e)):
            out.append(ais.say(tr("An Claude gehen: ") + ", ".join(text + files + more) + ". "
               + tr("Lesen darf Claude auch Mod, Stellaris, Testmod und das Debug-Protokoll des Falls." if more else
                    "Lesen darf Claude auch Mod und Stellaris."), e))
        if not self.var_complex.get() and ais.used(self, ais.LOCAL):
            out.append(tr("An die lokale KI gehen: ") + ", ".join(text) + "."
                       + (" " + tr("Lesen darf sie auch Mod, Stellaris und Fallordner.") if self.can_look() else " " + tr(self.blind()) if self.blind() else "")
                       + (" " + tr("Bilder sieht sie nicht, nur den vorgelesenen Text in der Beschreibung.") if pics else ""))
        for p in cloud.PROVIDERS.values():
            if cloud.ready(p.id) and ais.used(self, p.id):
                out.append(tr(f"An {p.name} gehen dieselben Angaben. Lesen darf es auch Mod, Stellaris und Fallordner."))
        return "\n".join(out)

    def _show_ai_line(self):
        if self.expert:
            line = self.ai_line()
            if line != self.var_ai.get():
                self.var_ai.set(line)
        self.after(700, self._show_ai_line)

    # ---------- Rückfrage an Claude ----------
    def _ask_key(self):
        self.activity.note("Taste", "Strg + Enter im Feld „Rückfrage an Claude“")
        if not self.hindered():
            self.ask_claude()
        return "break"                                       # sonst käme noch ein Zeilenumbruch in die Frage

    def ask_window(self):
        def ask() -> bool:
            if self.hindered():
                return False
            self.ask_claude()
            return self._busy                                # nur wenn die Frage wirklich unterwegs ist
        self._big_window("ask", self.txt_ask, ais.say("Rückfrage an Claude", ais.pick(self, ais.CLAUDE)), ask)

    def task_window(self):
        self._big_window("task", self.txt_task, "Auftrag an die KI")

    def show_always(self):
        """Was bei Textfehlern ohne Auftrag geprüft wird. Nur zum Lesen, der Wortlaut kommt aus regeln.md."""
        win = self._big.get("always")
        if win and win.winfo_exists():
            win.destroy()                                    # neu: Regeln und Fall können sich geändert haben
        win = self._big["always"] = tk.Toplevel(self)
        win.title("Von selbst geprüft")
        places.remember(self, win, "always", (int(640 * self.scale), int(430 * self.scale)))
        win.transient(self)
        body = ttk.Frame(win, padding=14)
        body.pack(fill="both", expand=True)
        ttk.Button(body, text="Schließen", command=win.destroy).pack(side="bottom", anchor="e", pady=(10, 0))
        self._wrapped(ttk.Label(body, text="Bei Textfehlern prüft die KI immer mit, auch ohne Auftrag:", style="Head.TLabel")).pack(fill="x")
        rules = bugsearch.always_checked()
        for rule in rules or ["In regeln.md steht dazu gerade nichts."]:
            self._wrapped(ttk.Label(body, text="• " + tr(rule))).pack(fill="x", pady=(5, 0))
        desc, tasks = bugsearch.split_task(self.txt_desc.get("1.0", "end").strip())
        text = chain.is_text_issue(desc, "\n".join([self.var_task.get().strip(), *tasks]), self._bug_ctx_text)
        self._wrapped(ttk.Label(body, style="Muted.TLabel", text="Der offene Fall gilt als Textfehler." if text else
                                "Der offene Fall gilt nicht als Textfehler. Dafür müssen Beschreibung oder Auftrag von einem Text, Namen oder einer Übersetzung sprechen.")).pack(fill="x", pady=(12, 0))
        win.bind("<Escape>", lambda e: win.destroy())
        self.apply_theme()

    def _big_window(self, key: str, field: tk.Text, title: str, ask=None):
        """Dasselbe Feld in groß. Beide zeigen immer denselben Text."""
        win = self._big.get(key)
        if win and win.winfo_exists():
            win.lift()
            return
        win = self._big[key] = tk.Toplevel(self)
        win.title(title)
        places.remember(self, win, key, (int(860 * self.scale), int(560 * self.scale)))
        win.minsize(int(420 * self.scale), int(240 * self.scale))
        win.transient(self)
        body = ttk.Frame(win, padding=12)
        body.pack(fill="both", expand=True)
        row = ttk.Frame(body)
        row.pack(side="bottom", fill="x", pady=(10, 0))
        if ask:
            btn = aibutton.Button(row, self, "claude", text="☁ Fragen", style="Accent.TButton")
            btn.pack(side="right")
        ttk.Button(row, text="Schließen", command=win.destroy).pack(side="right", padx=8)
        ttk.Label(row, text="Strg + Enter = fragen. Schließen behält den Text." if ask else "Schließen behält den Text.", style="Muted.TLabel").pack(side="left")
        t = self._textbox(body, mono=False)
        t.master.pack(fill="both", expand=True)
        win.bind("<Destroy>", lambda e: e.widget is t and t in self.texts and self.texts.remove(t))
        self.apply_theme()
        t.insert("1.0", field.get("1.0", "end-1c"))
        self._mirror(field, t)
        self._mirror(t, field)

        def send(*_):
            if ask():
                win.destroy()
            return "break"
        if ask:
            btn.configure(command=send)
            t.bind("<Control-Return>", send)
        win.bind("<Escape>", lambda e: win.destroy())
        t.focus_set()

    def translate_comments(self):
        """Kommentare der Entwickler mit der lokalen KI übersetzen. Das Ergebnis kommt in den Fall, für den es gestartet wurde."""
        if self.hindered():
            return
        engine = ais.pick(self, ais.LOCAL)
        if not engine or not setupwin.need(self, engine) or not self.may_ask(engine):
            return
        case, raw = self.case_id(), tk.Text(self)
        self._ai_case, self._extra_dirs = "", []

        def done(answer: str):
            raw.destroy()
            with caseflow.at(self, case) as place:
                if place.gone:
                    return
                new = precheck.translated(self._bug_ctx_text, answer)
                found = new != self._bug_ctx_text
                if found:
                    self._bug_ctx_text = new
                    self._show_ctx()
                    self.save_case()
            self.var_info.set("Kommentar übersetzt. Er steht in den Fundstellen unter dem Original." if found else "Die KI hat keine brauchbare Übersetzung geliefert.")
        self.run_ai(engine, precheck.translation_prompt(self._bug_ctx_text, lang.ANSWER_IN[lang.current]), raw, ttk.Label(self), done, apart=True)

    def own_window(self):
        """Den Text des gewählten Reiters (Fundstellen, KI-Analyse …) in ein eigenes Fenster holen."""
        page = self.bug_nb.select()
        t = next((t for t in self.texts if str(t.master) == page), None)
        if t is None:
            refuse.why(self, "Ein eigenes Fenster gibt es für „Fundstellen“, „KI-Analyse“ und die anderen Texte.")
            return
        names = {str(self.txt_bug_ctx): "hits", str(self.txt_bug_ai): "analysis"}
        places.mirror(self, t, "own_" + names.get(str(t), str(self.bug_nb.index(page))), self.bug_nb.tab(page, "text"))

    @staticmethod
    def _mirror(a: tk.Text, b: tk.Text):
        """Änderungen in a nach b übernehmen, egal ob getippt, diktiert oder eingefügt."""
        def changed(_):
            if a.edit_modified():
                a.edit_modified(False)
                if b.winfo_exists() and a.get("1.0", "end-1c") != b.get("1.0", "end-1c"):
                    b.delete("1.0", "end")
                    b.insert("1.0", a.get("1.0", "end-1c"))
        a.bind("<<Modified>>", changed)
        a.edit_modified(False)

    def ask_claude(self):
        """Stellt Claude eine weitere Frage zum Fall. Läuft die alte Sitzung noch, kennt Claude den Verlauf."""
        if not level.asked(self, "Rückfrage an Claude"):
            return
        question = self.txt_ask.get("1.0", "end").strip()
        if not question:
            messagebox.showinfo("Rückfrage", "Bitte zuerst eine Frage eingeben.")
            return
        if not self._bug_ctx_text and not self._claude_session:
            messagebox.showinfo("Rückfrage", "Bitte zuerst „Im Mod suchen“ ausführen.")
            return
        rules = ("\n\nDu darfst dafür die Mod- und Vanilla-Dateien mit Read/Grep/Glob durchsuchen. Ändere keine Dateien. "
                 "Trenne Belegtes von Vermutungen und erfinde nichts. Ändert sich durch deine Antwort die Ursache oder "
                 "die Lösung, gib die vollständige Analyse noch einmal mit den Überschriften ### Ursache, ### Lösung, "
                 "### Textänderungen, ### Dateien, ### Kurzfassung (English) und ### Discord (English) aus. Sonst antworte kurz "
                 + lang.ANSWER_IN[lang.current] + ".")

        def after(final: str) -> str:
            if self.txt_ask.get("1.0", "end").strip() == question:         # inzwischen kann schon die nächste dastehen
                self._set_text(self.txt_ask, "")
            return final
        self.follow_up(question, "Rückfrage des Testers", rules, after)

    def follow_up(self, question: str, who: str, rules: str, after, earlier: str = "", talk: bool = False) -> bool:
        """Weitere Frage zum offenen Fall. after(Antwort) gibt zurück, worin eine neue Analyse stecken könnte. earlier: was früher geschrieben wurde,
        für den Fall, dass es die Sitzung nicht mehr gibt. Ergebnis: Wurde gefragt?"""
        engine = ais.pick(self, ais.CLAUDE)
        if not engine or not setupwin.need(self, engine) or not self.may_ask(engine):
            return False
        deep, look = ais.deep(engine), ais.online(engine) or ais.local(engine) and self.can_look()
        if not deep:                                         # sie sieht mit den Werkzeugen des Programms nach, die heißen anders
            rules = rules.replace("mit Read/Grep/Glob ", "")
        follow = f"{who} zum selben Fall:\n\"\"\"{question}\"\"\"" + rules
        state = self._case_state()
        follow += state
        if self._save_text:
            follow += "\n\nSpielstände zu diesem Fall:\n" + self._save_part()
        desc = bugsearch.split_task(self.txt_desc.get("1.0", "end").strip())[0]
        follow += "\n\n" + self._mode_note() if self._mode_note() else ""
        follow += "\n\n" + retested.for_ai(self._retests) if self._retests else ""
        fresh = bugsearch.build_bug_prompt(desc, self._mode_note() + retested.for_ai(self._retests) + self._save_part() + self._bug_ctx_text[:15000], with_tools=deep, look=look)
        if getattr(self, "_last_bug_analysis", ""):
            fresh += "\n\nBisherige Analyse (kann falsch sein):\n\"\"\"" + self._last_bug_analysis + "\"\"\""
        fresh += state + earlier + f"\n\n{who}:\n\"\"\"{question}\"\"\"" + rules
        session = self._claude_session if engine == ais.CLAUDE else ""      # nur Claude kennt den Verlauf noch
        self._extra_dirs = self._state_dirs()
        self.sync_files()
        self._ai_case = self.case_id()
        self._follow = True
        self._looks, self._looked = [], ""
        self.journal.start_round(self.case_id(), "Rückfrage", question)
        self._verdict_before = getattr(self, "_verdict", "")
        self.bug_nb.select(1)

        def job(complete):
            self.q.put(("ai_chunk", f"\n\n═══ Rückfrage ═══\n{question}\n\n═══ {self.engine_name(engine)} ═══\n"))
            if session:
                try:
                    return complete(engine, follow, resume=session)
                except Cancelled:
                    raise
                except RuntimeError as exc:
                    if self._cancel or not re.search(r"session|conversation|resume", str(exc), re.I):
                        raise
                    self.q.put(("ai_chunk", "(Alte Sitzung nicht mehr vorhanden – ich gebe Claude den Fall neu mit.)\n"))
            return complete(engine, fresh, look=(lambda text: True) if look else None)

        def done(final: str):
            final = after(final)
            if re.search(r"^#+\s*Ursache", final, re.M) and re.search(r"^#+\s*Lösung", final, re.M):
                if self.report_page.status in cases.UNSENT:
                    self._take_analysis(final)
                else:                                        # erst, wenn der offene Fall wieder dasteht
                    case, title = self.case_id(), self._case_title()
                    self.after(50, lambda: self._offer_analysis(case, final, title))
            self.save_case()
        title = self._case_title()[:60]
        said = lambda text: ais.say(text, engine)
        beside = (said(f"Claude prüft noch die Antwort zum Fall „{title}“. Danach geht es wieder." if talk else f"Claude beantwortet noch die Frage zum Fall „{title}“. Danach geht es wieder."),
                  said("Claude prüft. Du kannst andere Fälle öffnen und weiterarbeiten." if talk else "Claude arbeitet. Du kannst andere Fälle öffnen und weiterarbeiten."), self.case_id(), talk)
        self.run_ai(engine, follow, self.txt_bug_ai, self.badge_bug, done, job=job, append=True, beside=beside if deep else None)
        return True

    def _take_analysis(self, final: str):
        old = {"analyse_vorher.md": self._last_bug_analysis, "bericht_vorher.md": self.txt_bug_en.get("1.0", "end").strip(), "erklaerung_vorher.md": self.txt_bug_de.get("1.0", "end").strip()}
        if any(old.values()):
            self.jlog("Analyse durch eine Rückfrage ersetzt", files={k: v for k, v in old.items() if v})
        self._last_bug_analysis, self._verdict, self._result = final, "", cases.SOLO
        de, en = split_answer(final)
        self._set_text(self.txt_bug_de, self._bug_report_de(bugsearch.split_task(self.txt_desc.get("1.0", "end").strip())[0], de))
        if en:
            self._set_text(self.txt_bug_en, en)
        self._new_glance()

    def _offer_analysis(self, case: str, final: str, title: str = ""):
        if not devtalk.replace_question(self, title):
            self.var_info.set("Die bisherige Analyse bleibt. Die neue steht unter „KI-Analyse“ im Verlauf.")
            return
        with caseflow.at(self, case) as place:
            if place.gone:
                return
            self._take_analysis(final)
        if not place.other:
            self.save_case()

    def _show_side(self):
        """Die Knöpfe „Neuer Fall aus Markierung“ und „Fall öffnen“ gehören zum Reiter „KI-Analyse“."""
        on = self.bug_nb.select() == str(self.txt_bug_ai.master) and bool(self.txt_bug_ai.get("1.0", "2.0").strip())
        left = [b for b in (self.btn_comment, self.btn_gaps) if b.winfo_manager()]      # die liegen schon da
        if (now := (on, len(left), bool(self._side_file))) == self._side_shown:
            return
        self._side_shown = now
        x = -int(50 * self.scale) - sum(b.winfo_reqwidth() + int(6 * self.scale) for b in left)
        for b, want in ((self.btn_marked, on), (self.btn_side_open, on and bool(self._side_file))):
            if want:
                b.place(in_=self.bug_nb, relx=1, x=x, y=int(4 * self.scale), anchor="ne")
                x -= b.winfo_reqwidth() + int(6 * self.scale)
            else:
                b.place_forget()

    def side_case(self):
        """Markierter Text der KI-Analyse -> eigener Entwurf."""
        t = self.txt_bug_ai
        text = t.get("sel.first", "sel.last").strip() if t.tag_ranges("sel") else ""
        if not text:
            refuse.why(self, "Bitte zuerst in „KI-Analyse“ den Text markieren, aus dem ein Fall werden soll.")
            return
        f, said = devtalk.side_case(self, text, self.case_id(), self)
        self.var_info.set(said)
        if f:
            self._side_file = f
            self._show_side()

    def open_side_case(self):
        if self._side_file and self._side_file.is_file() and not self.locked:
            f, self._side_file = self._side_file, None
            self.open_case_file(f)
            self.report_page.edit_title()
        self._show_side()

    def _ai_menu(self, e):
        t, m = self.txt_bug_ai, tables.new_menu(self.txt_bug_ai)
        on = "normal" if t.tag_ranges("sel") else "disabled"
        m.add_command(label=tr("Kopieren"), command=lambda: self.copy_str(t.get("sel.first", "sel.last")), state=on)
        m.add_command(label=tr("＋ Neuer Fall aus Markierung"), command=self.side_case, state=on)
        m.add_command(label=tr("Antworten aller KIs zeigen …"), command=lambda: paste_box.Answers(self, list(self._answers), self._case_title()), state="normal" if self._answers else "disabled")
        m.add_command(label=tr("In den Verlauf mit Entwicklern verschieben"), command=self.analysis_to_talk, state="normal" if t.get("1.0", "end-1c").strip() and not self.locked else "disabled")
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()

    # ---------- Unbestätigte Funde ----------
    @property
    def unproven(self) -> bool:
        r = getattr(self, "report_page", None)               # beim Aufbau des Fensters gibt es ihn noch nicht
        return r is not None and proof.unproven(self._auto, r.status, r.link, self._proof)

    @property
    def held(self) -> bool:
        """Darf der offene Fall noch nicht hinaus?"""
        return self.unproven and not self._proof

    def may_send(self) -> bool:
        """Vor jedem Weg nach draußen. Der Grund und die Wege daraus stehen im Bugreport."""
        if self.held:
            self.report_page.show_proof()
            refuse.why(self, proof.WHY)
            return False
        return True

    def prove_case(self, c: cases.Case, by: str):
        """Auch ein Fall, der gerade nicht offen ist."""
        if c.id == self.case_id(create=False):
            self.prove(by)
        elif cases.write_fields(c.file, proof=by):
            self.after_idle(lambda: (self.refresh_cases(), self.cases_page.fill()))

    def prove(self, by: str):
        """by: siehe proof.py, leer nimmt den Nachweis zurück."""
        self._proof = by
        self.save_case()
        self.report_page.show_proof()
        self.report_page.preview()
        self.refresh_cases()
        self.cases_page.fill()

    @property
    def reported(self) -> bool:
        """Steht der offene Fall schon im Forum oder im Berichte-Repo?"""
        r = getattr(self, "report_page", None)
        return r is not None and (bool(r.link) or r.status not in cases.UNSENT)

    def talk_from(self, case: str, who: str, text: str, day: str = "", show: bool = True) -> bool:
        """Eine Nachricht, die anderswo gelandet ist, in den Verlauf mit Entwicklern. show: beim offenen Fall gleich zeigen."""
        x = devtalk.message(text, who, day)
        if self._devtalk and self._devtalk.winfo_exists() and self._devtalk.case == case:
            self._devtalk.keep()
        with caseflow.at(self, case) as place:
            if place.gone:
                self.var_info.set("Den Fall gibt es nicht mehr.")
                return False
            self._dialog = [*devtalk.clean(self._dialog), x]
        if not place.other:
            self.save_case()
            self.refresh_cases()
        if show and not place.other or devtalk.open_window(self, case):
            (devtalk.open_window(self, case) or self.dev_talk()).show_last()
        self.cases_page.fill()
        self.var_info.set("Die Nachricht steht jetzt im Verlauf mit Entwicklern.")
        return True

    def analysis_to_talk(self):
        """„KI-Analyse“ war gar keine: Der Text eines Entwicklers kommt in den Verlauf, die Analyse davor zurück."""
        shown = self.txt_bug_ai.get("1.0", "end-1c").strip()
        if not shown or self.locked:
            return
        last = next((x for x in reversed(self._answers) if str(x.get("text") or "").strip() and str(x["text"]).strip() in shown), None)
        text = str(last["text"]).strip() if last else self._last_bug_analysis.strip() or shown
        if not messagebox.askyesno("In den Verlauf verschieben", "Diesen Text in den Verlauf mit Entwicklern verschieben?\n\n" + text[:300] + (" …" if len(text) > 300 else "")
                                   + "\n\nGibt es eine frühere Analyse, steht sie danach wieder da. Sonst ist das Feld leer.", default="yes"):
            return
        self.jlog("Text in den Verlauf mit Entwicklern verschoben", files={"analyse_vorher.md": shown, "bericht_vorher.md": self.txt_bug_en.get("1.0", "end").strip(), "erklaerung_vorher.md": self.txt_bug_de.get("1.0", "end").strip()})
        self._answers = [x for x in self._answers if x is not last]
        back, final = paste_box.restored(self._answers)
        self._set_text(self.txt_bug_ai, back)
        self._last_bug_analysis = "" if bugsearch.missing_evidence(final) else final
        self._verdict = cases.NO_EVIDENCE if final and not self._last_bug_analysis else ""
        self._result, self._claims = cases.result_of(self._last_bug_analysis, self._verdict), []
        de, en = split_answer(final) if final else ("", "")
        desc = bugsearch.split_task(self.txt_desc.get("1.0", "end").strip())[0]
        self._set_text(self.txt_bug_de, self._bug_report_de(desc, de) if final else "")
        self._set_text(self.txt_bug_en, en)
        self._new_glance()
        self.polish_ai()
        self.badge_bug.configure(text="")
        self.talk_from(self.case_id(), str(last.get("by") or "") if last and str(last.get("by") or "").lower() not in paste_box.OWN else "", text)

    def polish_ai(self):
        """Sternchen und Akzente der KI als Schrift zeigen. Der gespeicherte Text behält sie."""
        devtalk.polish(self.txt_bug_ai)

    def answer_team(self, c: cases.Case):
        """Das Team hat etwas gefragt: den Fall öffnen, die Frage in seinen Verlauf holen und ihn zeigen. Dort steht, wie man antwortet."""
        if self.locked:
            self.hindered()
            return
        if c.id != self.case_id(create=False):
            self.open_case_file(c.file)
        reposync.collect(self, c.id)
        if self.mode == "anfaenger":
            self.show_easy("cases")
        self.dev_talk()

    def dev_talk(self):
        """Rückfragen der Entwickler zum offenen Fall."""
        if self._devtalk and self._devtalk.winfo_exists():
            if self._devtalk.case == self.case_id(create=False):
                self._devtalk.lift()
                return self._devtalk
            self._devtalk.close()
        self._devtalk = devtalk.Window(self)
        return self._devtalk

    # ---------- Ablauf-Protokoll ----------
    def _note_start(self):
        """Womit läuft das Werkzeug? Steht am Anfang jedes Protokolls."""
        note, c = self.activity.note, self.cfg
        note("Start", f"Werkzeug {VERSION}, Python {sys.version.split()[0]}, Tk {self.tk.call('info', 'patchlevel')}, {self.report_page.system_here()}")
        note("Start", f"Mod-Version {pages.rp.mod_hash(self.version) or '?'} ({'öffentliche Fassung' if self.edition == locate.PUBLIC else 'Beta'}), Ordner {c['mod_root']}")
        note("Start", f"Stufe {MODES[self.mode]}, Sprache {lang.current}, Design {c['theme']}, {c['form']}")
        note("Start", f"lokales Modell {c['ollama_model']}, Bildmodell {c.get('vision_model', '')}, Gegenprüfung {'an' if self.var_review.get() else 'aus'}, "
                      f"Prüfer {self.reviewer()}")
        for i, (x, y, right, bottom, main) in enumerate(winhelp.monitors(), 1):
            note("Start", f"Monitor {i}{' (Hauptmonitor)' if main else ''}: {right - x} × {bottom - y} bei {x},{y}")
        note("Start", f"Fenster {self.geometry()}, Vergrößerung {self.scale:.2f}")

    # ---------- Mod-Version ----------
    def _first_version(self):
        """Der erste Fall nach dem Start bekommt seine Mod-Version sofort, nicht erst nach der ersten Suche."""
        self.version = self.version or read_beta_version(Path(self.cfg["mod_root"]))
        self.report_page.fill_auto()
        self.report_page.preview()
        self.after(1500, self.ask_what_it_is)

    def check_mod_version(self):
        """Hat Fork inzwischen eine neue Beta geholt? Dann alte Indizes verwerfen und Bescheid geben."""
        ver = pages.rp.mod_hash(read_beta_version(Path(self.var_mod.get())))
        if not ver or getattr(self, "_busy", False):       # während einer Suche nichts unter den Füßen wegziehen
            return
        if self.version and pages.rp.mod_hash(self.version) != ver:
            self.index = self.search = None                # alte Mod-Dateien nicht weiter benutzen
        if pages.rp.mod_hash(self.version) != ver:
            self.version = read_beta_version(Path(self.var_mod.get()))
        public = self.edition == locate.PUBLIC
        seen = "last_mod_version" + ("_public" if public else "")
        last = self.cfg.get(seen, "")
        if last == ver and self.cfg.get(self.OFFER) == ver and not self.note_beta:      # vom letzten Mal noch offen
            self.show_offer()
        if last != ver:
            self.cfg[seen] = ver
            save_config(self.cfg)
            if last:
                self.set_option(self.OFFER, ver)
                self.show_offer()
            if last and public:
                self.var_info.set(f"Neue Version {ver} der öffentlichen Fassung (vorher {last}).")
            elif last:
                self.var_info.set(f"Neue Beta-Version {ver} (vorher {last}). Was dazu auf dich wartet, steht auf „Start“.")

    # ---------- Fälle speichern / laden ----------
    CASES = APP_DIR / "faelle"
    SUGGESTIONS = APP_DIR / "vorschlaege"

    def show_plays(self):
        """Gesicherte Partien, höchstens ein Fenster."""
        if win := next((w for w in self.winfo_children() if isinstance(w, playwin.Window)), None):
            win.lift()
            return win
        return playwin.Window(self)

    def show_economy(self):
        """Wirtschaft je Reich, höchstens ein Fenster."""
        if win := next((w for w in self.winfo_children() if isinstance(w, economywin.Window)), None):
            win.lift()
            return win
        return economywin.Window(self)

    def show_testplan(self):
        """Eigenes Fenster mit den Punkten, die in diesem Durchgang zu prüfen sind."""
        if self._testplan and self._testplan.winfo_exists():
            if self._testplan.state() == "iconic":
                self._testplan.deiconify()
            self._testplan.lift()
            return
        testplan.Window(self, testplan.Plan(APP_DIR / "testplan.json"))

    def plan_points_to(self, cases_: list[str], main: str) -> int:
        """Verweise im Testplan nach dem Zusammenlegen umstellen, auch wenn sein Fenster zu ist."""
        file, win = APP_DIR / "testplan.json", self._testplan if self._testplan and self._testplan.winfo_exists() else None
        if not win and not (file.is_file() and any(c in testplan.read_text(file) for c in cases_)):
            return 0
        n = (win.plan if win else testplan.Plan(file)).point_to(cases_, main)
        if n and win:
            win.fill()
        return n

    def new_suggestion(self):
        self._show_suggestion(None)

    def open_suggestion(self, f: Path):
        if f.parent.name == "_archiv":                        # wie bei Fällen: zum Bearbeiten zurück in die Liste
            back = suggest.move([f], False)
            if not back:
                return
            f = back[0]
        self._show_suggestion(f)
        self.cases_page.fill()

    def _show_suggestion(self, f: Path | None):
        win = getattr(self, "_suggestion", None)
        if win and win.winfo_exists():
            if f and win.file == f:
                win.lift()
                return
            win.close()                                      # speichert von selbst
        self._suggestion = suggest.Window(self, self.SUGGESTIONS, f)

    def close_suggestion(self, files: list[Path] | None = None):
        """Offenes Vorschlagsfenster speichern und schließen. files: nur, wenn es eine dieser Dateien zeigt."""
        win = getattr(self, "_suggestion", None)
        if win and win.winfo_exists() and (files is None or win.file in files):
            win.close()

    def _in_front(self, e):
        """Das Fenster kommt wieder nach vorn. Vielleicht hat inzwischen eine KI einen Fall angelegt (FAELLE_FUER_KI.md)."""
        if e.widget is self and self._front_job is None:
            self._front_job = self.after(200, self.look_for_cases)

    def look_for_cases(self) -> bool:
        """Nur wenn „Meldungen“ offen ist und sich im Ordner etwas geändert hat. Der offene Fall wird dabei nie neu geladen."""
        self._front_job = None
        if self.mode != "anfaenger" and self.main.select() == str(self.page_test):
            self.testmod_page.look_again()
        if self.mode == "anfaenger" or self.locked or self.batch or self.main.select() != str(self.page_cases) or self.known.stamp() == self._cases_stamp:
            return False
        tree = self.cases_page.tree
        before, top = {c.id for c in self.known_cases}, tree.yview()[0]
        self.refresh_cases()
        self.cases_page.fill()
        tree.yview_moveto(top)
        if new := [c for c in self.known_cases if c.id not in before]:
            self.var_info.set(f"Neuer Fall in „Meldungen“: {new[0].title[:80]}" if len(new) == 1 else f"{len(new)} neue Fälle in „Meldungen“.")
        return True

    def refresh_cases(self):
        self.CASES.mkdir(exist_ok=True)
        self._cases_stamp = self.known.stamp()               # vor dem Lesen: Was danach noch kommt, fällt beim nächsten Mal auf
        self._cases_lang = lang.current
        self.known_cases = self.known.all()
        self.same_title = cases.suffixes(self.known_cases)
        # zuletzt bearbeitete Fälle oben; angezeigt werden Anlage- und Änderungszeit
        old, i = getattr(self, "_case_files", []), self.cmb_cases.current()
        chosen = old[i].stem if 0 <= i < len(old) else ""     # in der Liste gewählt, vielleicht noch nicht geladen
        files = sorted(self.CASES.glob("*.json"), key=lambda f: f.stat().st_mtime, reverse=True)
        self._case_files = files
        vals = []
        cur = getattr(self, "_case_id", "")
        for f in files:
            m = re.match(r"(\d{4})-(\d\d)-(\d\d)_(\d\d)(\d\d)", f.stem)
            made = f"{m.group(3)}.{m.group(2)}. {m.group(4)}:{m.group(5)}" if m else f.stem
            last = time.strftime("%d.%m. %H:%M", time.localtime(f.stat().st_mtime))
            if c := self.known.read(f):
                vals.append((f"[{tr(c.status)}] " if c.status else "") + tr("zuletzt") + f" {last} · " + tr("angelegt")
                            + f" {made} · {self.label(c, 60)}" + (f"  [{c.verdict}]" if c.verdict else "")
                            + ("   ◀ " + tr("aktuell") if f.stem == cur else ""))
            else:
                vals.append(tr("zuletzt") + f" {last} · " + tr("angelegt") + f" {made}")
        self.cmb_cases.configure(values=vals)
        for b in getattr(self, "btns_talk", ()):
            b.configure(text=devtalk.button(len(getattr(self, "_dialog", ()))), style="Accent.TButton" if self.reported and not getattr(self, "_dialog", ()) else "TButton")      # gemeldet und noch keine Antwort: hier geht es weiter
        ids = [f.stem for f in files]
        show = chosen if chosen in ids and chosen != getattr(self, "_case_shown", "") else cur
        self._case_shown = cur
        if show in ids:
            self.cmb_cases.current(ids.index(show))
        else:
            self.cmb_cases.set("")

    def label(self, c: cases.Case, limit: int = 200) -> str:
        """Titel für eine Liste. Heißen zwei Fälle gleich, steht dahinter, worum es geht."""
        return c.title[:limit] + self.same_title.get(c.id, "")

    def show_earlier(self) -> str:
        """Hinweis unter der Fallliste, wenn es zu diesem Event oder Schlüssel schon einen Fall gibt."""
        text = cases.earlier_text(self.report_page._earlier()) if hasattr(self, "report_page") else ""
        self.var_earlier.set(text)
        self.lbl_earlier.configure(foreground=self.pal["warn"])
        if text:
            self.lbl_earlier.pack(before=self.column, anchor="w", pady=(0, 4))
        else:
            self.lbl_earlier.pack_forget()
        return text

    def _case_title(self) -> str:
        """Der eingetragene Titel, sonst einer aus dem Fall."""
        return self.var_title.get().strip()[:120] or self.guessed_title() or "Fall"

    def guessed_title(self) -> str:
        """Was gilt, solange das Feld „Titel“ leer ist."""
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)_(\d\d)(\d\d)", getattr(self, "_case_id", ""))
        return bugsearch.guess_title(self.txt_desc.get("1.0", "end").strip(), self.var_terms.get(), f"{m[3]}.{m[2]}.{m[1]} {m[4]}:{m[5]}" if m else "")

    def case_id(self, create: bool = True) -> str:
        """ID des aktuellen Falls (Zeitstempel); wird beim ersten Arbeitsschritt angelegt."""
        if not getattr(self, "_case_id", "") and create:
            self._case_id = cases.new_id(self.CASES)
        return getattr(self, "_case_id", "")

    def jlog(self, step: str, text: str = "", files: dict | None = None, meta: dict | None = None,
             copy: Path | None = None, case: str = "", title: str = ""):
        """Schritt ins Debug-Protokoll schreiben: in das des offenen Falls, aus dem Hintergrund mit Fall und Titel."""
        case = case or self.case_id()
        try:
            self.journal.name(case, title or self._case_title())
        except (tk.TclError, AttributeError):
            pass
        self.journal.log(case, step, text, files, meta, copy)
        self.activity.note("Schritt", f"{step}  (Fall {case})")

    def show_failure(self):
        """Nach einem Fehler im Werkzeug fällt der Knopf unten rechts auf, dort lässt sich das Problem melden."""
        self.tool_failed = True
        self.btn_trouble.configure(text="⚠ Problem melden", style="SmallBad.TButton")

    def report_callback_exception(self, exc, val, tb):
        self.activity.note("FEHLER", f"{exc.__name__}: {val}  (Einzelheiten in debug/fehler.log)")
        self.journal.error(getattr(self, "_case_id", ""), "".join(traceback.format_exception(exc, val, tb)))
        try:
            self.show_failure()
            self._set_busy(False)            # nie im „läuft …“-Zustand hängen bleiben
            self.var_info.set(f"Programmfehler: {val} – Details in debug\\fehler.log")
        except tk.TclError:
            pass

    def open_debug(self):
        d = self.journal.case_dir(self.case_id(create=False)) if self.case_id(create=False) else self.journal.base
        d.mkdir(parents=True, exist_ok=True)
        if sys.platform == "win32":
            os.startfile(str(d))
        self.var_info.set(f"Debug-Ordner: {d}")

    def save_case(self):
        """Speichert Beschreibung, Fundstellen, KI-Analyse und Bugreport-Entwurf – kein erneuter Token-Verbrauch."""
        self.CASES.mkdir(exist_ok=True)
        caseflow.write(self.CASES / f"{self.case_id()}.json", self.case_data())
        self.autosave.mark()
        self.activity.note("Fall", f"gespeichert: {self._case_id}")
        self.refresh_cases()

    def case_data(self) -> dict:
        """Alles, was zum offenen Fall gehört."""
        return {"when": time.strftime("%Y-%m-%d %H:%M"), "title": self._case_title(),
             "desc": self.txt_desc.get("1.0", "end").strip(), "terms": self.var_terms.get(),
             "task": self.var_task.get(), "complex": self.var_complex.get(),
             "image": self.var_image.get(), "images": [str(p) for p in self.images], "ctx": self._bug_ctx_text,
             "hits": [vars(h) for h in self.bug_hits],
             "ai": self.txt_bug_ai.get("1.0", "end").strip(),
             "save_text": self._save_text, "save_facts": self._save_facts, "facts": self._bug_facts,
             "claude_session": self._claude_session, "mod_version": self.version,
             "analysis": getattr(self, "_last_bug_analysis", ""), "verdict": getattr(self, "_verdict", ""),
             "result": self._result, "glance": self._glance,
             "report_de": self.txt_bug_de.get("1.0", "end").strip(),
             "report_en": self.txt_bug_en.get("1.0", "end").strip(),
             "status": self.report_page.status if hasattr(self, "report_page") else "",
             "log_ids": self._log_ids, "retested": self._retested, "new_game": self.var_new_game.get(), "auto": self._auto, **({"proof": self._proof} if self._auto else {}), "suggestion": self._to_suggestion, "triage": self._triage,
             **{k: v for k, v in (("merged", self._merged), ("merged_into", self._merged_into), ("stages", self._stages), ("typos", self._typos), ("typos_ok", self._typos_ok), ("dialog", self._dialog), ("adds", self._adds), ("retests", self._retests), ("due", self._due), ("answers", self._answers), ("report", self._report), ("sent", self._sent), ("belongs", self._belongs), ("nature", self._nature)) if v},
             "link": self.report_page._saved_link if hasattr(self, "report_page") else "",
             "bugreport": self.report_page.export() if hasattr(self, "report_page") else {}}

    def case_texts(self) -> list[tk.Text]:
        """Textfelder, deren Inhalt zum Fall gehört."""
        return [self.txt_desc, self.txt_task, self.txt_bug_ctx, self.txt_bug_ai, self.txt_bug_de, self.txt_bug_en, *self.report_page.txt.values()]

    def focus_get_safe(self):
        try:
            return self.focus_get()
        except (KeyError, tk.TclError):                       # Aufklappliste einer Auswahl
            return None

    def load_case(self):
        i = self.cmb_cases.current()
        if i < 0:
            return
        f = self._case_files[i]                               # vorher festhalten: Speichern sortiert die Liste neu
        self.report_page.link_entered()
        self.keep_case()
        if f.is_file():
            self._load_case(f)

    def open_case_file(self, f: Path):
        """Fall aus der Übersicht öffnen. Ein archivierter kommt dafür zurück in die Liste, sonst gäbe es ihn nach dem
        Speichern doppelt."""
        self.keep_case()
        back = f.parent.name == "_archiv"
        if back:
            if (self.CASES / f.name).exists():
                refuse.why(self, "Dieser Fall liegt schon in der Liste der gespeicherten Fälle.")
                return
            f = Path(shutil.move(str(f), str(self.CASES / f.name)))
        self._load_case(f)
        self.main.select(self.page_rep)
        if (c := self.known.read(f)) and c.report and not c.sent:      # aus dem Berichte-Repo geholt und jetzt wirklich geöffnet
            self.after(400, lambda: seenmark.opened(self, postlink.number(c.report)))
        if back and self._merged_into:
            self.var_info.set(f"Fall aus dem Archiv zurückgeholt. Sein Inhalt steht auch in „{self._merged_into.get('title', '')}“.")
        elif back:
            self.var_info.set("Fall aus dem Archiv zurückgeholt und geladen.")

    def _load_case(self, f: Path):
        self.report_page.link_entered()                       # gerade eingetippter Link gehört noch zum alten Fall
        self._loading = True                                  # die Kopien liegen schon im Fallordner
        try:
            self._fill_case(f)
        finally:
            self._loading = False
        if self.main.select() == str(self.page_rep):          # der Reiter ist schon offen, er wechselt also nicht mehr
            self.report_page.bring_shots()

    def _fill_case(self, f: Path):
        d = json.loads(f.read_text(encoding="utf-8"))
        self.show_case(d, f.stem)
        self.show_earlier()
        self.see_step(caseview.SEARCH if self._bug_ctx_text else caseview.WRITE)
        self.var_info.set(f"Fall geladen: {d.get('title', f.stem)} (ohne neue KI-Anfrage)")
        self.jlog("Fall geladen")
        self.refresh_cases()
        if f in self._case_files:
            self.cmb_cases.current(self._case_files.index(f))

    def show_case(self, d: dict, case: str):
        """Alle Felder mit diesem Fall füllen."""
        before, self._loading = self._loading, True           # die Kopien liegen schon im Fallordner
        try:
            self._show_fields(d, case)
        finally:
            self._loading = before
        for t in self.case_texts():
            t.edit_reset()                                    # Strg + Z holte sonst den Text des vorigen Falls zurück
        self.autosave.mark()

    def _show_fields(self, d: dict, case: str):
        self._case_id = case
        self.activity.note("Fall", f"geöffnet: {case or 'neuer, noch ohne Kennung'}")
        self._set_text(self.txt_desc, d.get("desc", ""))
        self.var_terms.set(d.get("terms", ""))
        self.var_task.set(d.get("task", ""))
        self.var_complex.set(bool(d.get("complex")))
        self.var_new_game.set(bool(d.get("new_game")))
        self._proof = proof.of(d)
        self._complex_changed()
        self.clear_images()
        shown = self.kept(d.get("image", ""))
        for img in [self.kept(p) for p in d.get("images", [])] + [shown]:       # das zuletzt gezeigte kommt wieder nach vorn
            if img.is_file():
                self.set_image(img, auto_read=False)
        self._bug_ctx_text = d.get("ctx", "")
        self._log_ids, self._retested, self._auto = d.get("log_ids", {}), d.get("retested", ""), d.get("auto", "")
        self._to_suggestion = d.get("suggestion", "")
        self._triage = d["triage"] if isinstance(d.get("triage"), dict) else {}
        self._stages = d["stages"] if isinstance(d.get("stages"), dict) else {}
        self._typos = [t for t in d.get("typos") or [] if isinstance(t, dict) and t.get("word") and isinstance(t.get("like"), list)]
        self._typos_ok = [str(w) for w in d.get("typos_ok") or []]
        self._dialog, self._report = devtalk.clean(d.get("dialog")), str(d.get("report") or "")
        self._sent, self._nature = d.get("sent") is True, d.get("nature") is True
        self._belongs = whose.clean(d.get("belongs"))
        self._adds, self._retests = followup.clean(d.get("adds")), retested.clean(d.get("retests"))
        self._due = attach.clean(d.get("due"))
        self._answers = [x for x in d.get("answers") or [] if isinstance(x, dict)]
        self.show_typos()
        self._merged, self._merged_into = d.get("merged") or [], d["merged_into"] if isinstance(d.get("merged_into"), dict) else {}
        self.bug_hits = [bugsearch.Hit(**h) for h in d.get("hits", [])]
        self.bug_tree.delete(*self.bug_tree.get_children())
        for n, h in enumerate(self.bug_hits):
            self.bug_tree.insert("", "end", iid=str(n), tags=(h.art,),
                                 values=(tr(h.art), h.key, h.text if h.art == "Text" else tr(h.text), f"{h.file} : {h.line}"))
        self._show_ctx()
        self.deps_page.set_events(re.findall(r"^## ABHÄNGIGKEITEN von (\S+)", self._bug_ctx_text, re.M), show=False)
        self._set_text(self.txt_bug_ai, self._ai_text if case and case == self._ai_of else d.get("ai", ""))
        self._side_file = None
        self.polish_ai()
        self._last_bug_analysis = d.get("analysis", "")
        self._verdict = d.get("verdict", "")
        self._result = d.get("result", "")
        self._glance = glance.of(d)
        self._save_states = None
        self._save_text, self._save_facts = d.get("save_text", ""), d.get("save_facts", [])
        self._bug_facts, self._claude_session = d.get("facts", []), d.get("claude_session", "")
        self._show_saves()
        self._set_text(self.txt_bug_de, d.get("report_de", ""))
        self._set_text(self.txt_bug_en, d.get("report_en", ""))
        if d.get("bugreport") and hasattr(self, "report_page"):
            self.report_page.import_(d["bugreport"], d.get("images", []), fixed=bool(d.get("link")) or d.get("status", "") not in cases.UNSENT)
        self.report_page.load_status(d.get("status", ""), d.get("link", ""))
        self.glance_box.show({} if case and case == self._ai_of else self._glance)      # erst jetzt: Der Rat hängt am Status dieses Falls, vorher steht dort noch der vorige

    def archive_case(self):
        """Gewählten Fall (oder auf Wunsch alle anderen) nach faelle/_archiv verschieben – nichts wird gelöscht."""
        i = self.cmb_cases.current()
        files = list(getattr(self, "_case_files", []))
        if not files:
            return
        cur = self.case_id(create=False)
        chosen = files[i] if 0 <= i < len(files) else None
        ans = messagebox.askyesnocancel(
            "Fälle aufräumen",
            (f"Ja = nur den gewählten Fall ins Archiv:\n  {self.cmb_cases.get()[:90]}\n\n" if chosen else "") +
            "Nein = ALLE Fälle außer dem aktuellen ins Archiv\n\nAbbrechen = nichts tun\n\n"
            "(Archiv: Ordner faelle\\_archiv – nichts wird gelöscht, Debug-Protokolle bleiben.)")
        if ans is None:
            return
        targets = [chosen] if ans and chosen else [f for f in files if f.stem != cur] if ans is False else []
        self.to_archive(targets)

    def to_archive(self, targets: list[Path]):
        arch, cur, moved = self.CASES / "_archiv", self.case_id(create=False), []
        arch.mkdir(exist_ok=True)
        if cur and any(f.stem == cur for f in targets):
            self.report_page.link_entered()
            self.save_case()                                  # letzter Stand kommt mit ins Archiv
        for f in targets:
            try:
                shutil.move(str(f), str(arch / f.name))
                moved.append(f.stem)
            except OSError:
                pass
        if cur in moved:
            self.new_case(keep=False)                         # liegt schon im Archiv, nicht noch einmal speichern
        self.activity.note("Fall", f"ins Archiv: {', '.join(moved) or 'keiner'}")
        self.cmb_cases.set("")
        self.refresh_cases()
        hidden = not self.cases_page.archive_shown
        self.var_info.set(("1 Fall ins Archiv verschoben (faelle\\_archiv)." if len(moved) == 1 else f"{len(moved)} Fälle ins Archiv verschoben (faelle\\_archiv).")
                          + (" In „Meldungen“ zeigt ihn der Knopf rechts über der Tabelle." if hidden and len(moved) == 1 else " In „Meldungen“ zeigt sie der Knopf rechts über der Tabelle." if hidden else ""))

    def delete_cases(self, targets: list[cases.Case]) -> list[str]:
        """Fälle samt Fallordner in den Papierkorb legen. Debug-Protokoll und Bugreport-Ordner bleiben. Ergebnis: gelöschte Fall-IDs."""
        gone = [c.id for c in targets if winhelp.recycle([c.file, self.files.dir(c.id)])]
        self.activity.note("Fall", f"in den Papierkorb: {', '.join(gone) or 'keiner'}" + (f"; ging nicht: {', '.join(c.id for c in targets if c.id not in gone)}"
                                                                                          if len(gone) < len(targets) else ""))
        if self.case_id(create=False) in gone:
            self.new_case(keep=False)
        self.refresh_cases()
        self.var_info.set(("1 Fall in den Papierkorb gelegt." if len(gone) == 1 else f"{len(gone)} Fälle in den Papierkorb gelegt.")
                          + (f" {len(targets) - len(gone)} ließen sich nicht löschen." if len(gone) < len(targets) else ""))
        return gone

    def discard_case(self):
        """Offenen Fall verwerfen: nach einer Rückfrage in den Papierkorb, oder nur die Felder leeren, wenn er nie gespeichert war."""
        r, cid = self.report_page, self.case_id(create=False)
        if self.locked:
            refuse.why(self, "Das geht erst, wenn die laufende Arbeit fertig ist.")
            return
        if self.reported:                                    # Löschen geht nur bewusst, in der Liste der Meldungen
            refuse.why(self, "Dieser Fall ist schon gemeldet, er wird hier nicht verworfen. Du kannst jederzeit einen neuen beginnen.")
            return
        saved = self.known.read(self.CASES / f"{cid}.json") if cid else None
        if saved:
            link = r.link if cases.DISCORD_LINK.fullmatch(r.link) else saved.link        # gerade eingetippter Link zählt schon
            title = r.vars["title"].get().strip() or saved.title
            now = dataclasses.replace(saved, title=title, status=r.status or saved.status, link=link)
            if messagebox.askyesno("Fall verwerfen", cases.delete_question([now], more=self.same_title), icon="warning", default="no"):
                self.delete_cases([now])
            return
        if not self.has_content():
            refuse.why(self, "Es ist kein Fall offen, den man verwerfen könnte.")
            return
        title = r.vars["title"].get().strip() or self._case_title()
        if messagebox.askyesno("Fall verwerfen", f"Diesen Entwurf verwerfen?\n\n• {title}\n\n"
                               "Er ist noch nicht gespeichert, die Felder werden geleert.", icon="warning", default="no"):
            cid = self.case_id(create=False)
            if made := self.known.read(self.CASES / f"{cid}.json") if cid else None:
                self.delete_cases([made])                    # inzwischen von selbst gespeichert
                return
            if cid:
                winhelp.recycle([self.files.dir(cid)])       # schon angehängte Bilder und Spielstände
            self.new_case(keep=False)
            self.var_info.set("Entwurf verworfen.")

    def has_content(self) -> bool:
        """Ist etwas getippt, gefunden oder angehängt? Von selbst Vorbelegtes (Versionen, Betriebssystem, Karte …) zählt nicht."""
        r = self.report_page
        return bool(self.bug_hits or self.images or self.txt_desc.get("1.0", "end").strip() or self.var_task.get()
                    or self.var_terms.get().strip() not in ("", self._auto_terms) or r.typed()
                    or any(t.get("1.0", "end").strip() for t in r.txt.values())
                    or (self.case_id(create=False) and self.files.copies(self._case_id)))

    def case_started(self) -> bool:
        """Gibt es einen Fall, zu dem Mod-Version und Fassung schon gehören? Eine Kennung allein zählt nicht (abgebrochener Scan)."""
        if self.mode == "anfaenger":
            self.beginner.keep_typed()                       # dort Getipptes steht sonst noch nicht in den Feldern
        cid = self.case_id(create=False)
        return self.has_content() or bool(cid and (self.CASES / f"{cid}.json").is_file())

    def keep_case(self):
        """Offenen Fall sichern, bevor ein anderer kommt – auch wenn bisher nur etwas getippt oder angehängt ist."""
        if self.has_content() or (self._case_id and self.autosave.dirty and (self.CASES / f"{self._case_id}.json").is_file()):
            self.save_case()

    def new_case(self, keep: bool = True):
        if keep:
            self.report_page.link_entered()                   # ein Klick auf den Knopf nimmt dem Feld den Fokus nicht
            self.keep_case()
        self.activity.note("Fall", f"neu begonnen, vorher offen: {self._case_id or 'keiner'}")
        self._case_id = ""
        self._loading = True
        try:
            self._empty_case()
        finally:
            self._loading = False
        self.see_step(caseview.WRITE)
        for t in self.case_texts():
            t.edit_reset()
        self.autosave.mark()

    def _empty_case(self):
        for t in (self.txt_desc, self.txt_bug_ctx, self.txt_bug_ai, self.txt_bug_de, self.txt_bug_en):
            self._set_text(t, "")
        self.var_terms.set("")
        self.var_task.set("")
        self.var_complex.set(False)
        self.var_new_game.set(False)
        self._proof = ""
        self._complex_changed()
        self.clear_images()
        self.bug_hits, self._bug_ctx_text, self._last_bug_analysis, self._verdict, self._result = [], "", "", "", ""
        self._show_ctx()
        self._glance = {}
        self.glance_box.show({})
        self._save_text, self._save_facts, self._save_states = "", [], None
        self._bug_facts, self._claude_session, self._log_ids, self._retested, self._auto = [], "", {}, "", ""
        self._to_suggestion, self._triage = "", {}
        self._merged, self._merged_into, self._stages = [], {}, {}
        self._due, self._belongs = {}, ""
        self._typos, self._typos_ok, self._dialog, self._adds, self._retests, self._answers, self._report, self._sent, self._nature = [], [], [], [], [], [], "", False, False
        self.show_typos()
        self._show_saves()
        self.deps_page.set_events([])
        self.check_mod_version()
        self.bug_tree.delete(*self.bug_tree.get_children())
        if hasattr(self, "report_page"):
            self.report_page.vars["mod_version"].set("")      # neuer Fall = aktuell installierte Version
            self.report_page.vars["game_version"].set("")
            self.report_page.vars["save_start_version"].set("")
            self.report_page.clear()
            self.report_page.keep_german(None)
            self.report_page.fill_auto()
            self.report_page.load_status(cases.STATUS[0], "")
            self.show_earlier()
        self.cmb_cases.set("")
        self.refresh_cases()                                  # die Liste zeigte sonst weiter den alten Fall als offen
        self.var_info.set("Neuer Fall begonnen.")

    def _save_review_cfg(self):
        self.cfg["review"] = bool(self.var_review.get())
        self.cfg["review_engine"] = self.reviewer()
        save_config(self.cfg)

    # ======================================================================
    # KI (gemeinsam)
    # ======================================================================
    def refresh_engines(self):
        if not self.expert:
            return
        url = self.cfg["ollama_url"]

        def work():
            here = ais.used(self, ais.LOCAL)                 # wer keine lokale KI will, bei dem wird Ollama weder gesucht noch gestartet
            models = ollama_models(url) if here else []
            runs = bool(models) or here and checkup.tags(url)[0] is not None
            if here and not runs and sys.platform == "win32" and ("localhost" in url or "127.0.0.1" in url):
                if self._start_ollama():
                    self.q.put(("info", "Ollama lief nicht – wird gestartet …"))
                    for _ in range(20):
                        time.sleep(1)
                        models = ollama_models(url)
                        runs = bool(models) or checkup.tags(url)[0] is not None
                        if runs:
                            self.q.put(("info", "Ollama gestartet."))
                            break
            self._abilities = {m: ollama_abilities(url, m) for m in models}
            self.ollama_runs = runs
            self.codex_state = codexcli.state() if ais.used(self, ais.CHATGPT) else codexcli.MISSING
            self.q.put(("engines", (models, find_claude() is not None)))
        threading.Thread(target=work, daemon=True).start()

    @staticmethod
    def _start_ollama() -> bool:
        """Startet die Ollama-App (Infobereich) oder notfalls „ollama serve“ unsichtbar."""
        app = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Ollama" / "ollama app.exe"
        try:
            if app.exists():
                subprocess.Popen([str(app)], creationflags=subprocess.CREATE_NO_WINDOW)
                return True
            exe = shutil.which("ollama")
            if exe:
                subprocess.Popen([exe, "serve"], creationflags=subprocess.CREATE_NO_WINDOW)
                return True
        except OSError:
            pass
        return False

    def _on_engines(self, payload, known: bool = True):
        """known: False, solange noch niemand nachgesehen hat. Dann ist nichts grau."""
        self._engines, self.engines_known = payload, known
        models, has_claude = payload
        if known and self._engines_told != payload:          # das hier läuft auch nach einem Wechsel von Farbe oder Sprache
            self._engines_told = payload
            self.activity.note("KI", f"Modelle: {', '.join(models) or 'keine'}; Claude Code: {'da' if has_claude else 'nicht gefunden'}")
        p = self.pal
        name = self.model()
        self._no_model = known and not models
        self.cmb_model.configure(values=models or [], state="disabled" if self._no_model else "normal")
        if models:
            self.cmb_model.set(name if name in models else models[0])
            self.say_badge(ais.LOCAL, "● Ollama bereit", p["ok"])
        elif known:
            self._own_model = name                           # die Einstellung bleibt, nur die Anzeige sagt, was ist
            self.cmb_model.set(tr("kein Modell da"))
            self.say_badge(ais.LOCAL, "○ Ollama ohne Modell" if self.ollama_runs else "○ Ollama aus", p["warn"])
        else:
            self.say_badge(ais.LOCAL, "Ollama: wird geprüft …", p["muted"])
        if hasattr(self, "cases_page"):
            self.cases_page.show_models()
        for engine in self.badges:
            if not ais.local(engine):
                on = has_claude if engine == ais.CLAUDE else ais.there(self, engine)
                self.say_badge(engine, f"● {ais.get(engine).name}: bereit" if on else f"○ {ais.get(engine).name}: nicht verbunden" if known else f"{ais.get(engine).name}: wird geprüft …", p["ok"] if on else p["warn"] if known else p["muted"])
        for b in (*self.ai_parts, *self.ai_menus):
            b.show()
        if self._codex_shown != self.codex_state:            # nur dann: Das hier läuft auch bei jedem neuen Fenster, und cloud_changed setzt den Prüfer neu
            self._codex_shown = self.codex_state
            self.cloud_changed()

    def say_badge(self, engine: str, text: str, colour: str):
        self.badge_said[engine] = text
        self.badges[engine].configure(foreground=colour)
        self.badge_tips[engine].text = "\n".join((tr(text), tr("Klick: „Experte einrichten“ öffnen")))
        self.fit_badges()

    def fit_badges(self):
        """Der ganze Satz, wenn alle nebeneinander passen und für die Meldung links noch Platz bleibt. Sonst Zeichen und Name."""
        shown = [e for e, b in self.badges.items() if e in self.badge_said and b.gate()]
        if not shown or not self.log_row.winfo_ismapped():
            return
        others = sum(w.winfo_reqwidth() + int(6 * self.scale) for w in self.log_row.pack_slaves() if w not in self.badges.values() and isinstance(w, ttk.Button))
        need = sum(faces.wide(self, ("Segoe UI", 10, "bold"), tr(self.badge_said[e])) + int(20 * self.scale) for e in shown)
        short = need + others + int(260 * self.scale) > self.log_row.winfo_width()
        for e in shown:
            text = self.badge_said[e]
            if short:
                text = f"{text[0] if text[0] in '●○' else '…'} {'Ollama' if ais.local(e) else ais.get(e).name}"
            if self.badges[e].cget("text") != tr(text):
                self.badges[e].configure(text=text)

    def model(self) -> str:
        """Eingestelltes lokales Modell. Ist gerade keines da, steht in der Auswahl nur ein Hinweis, das hier ist weiter die Einstellung."""
        return self._own_model if self._no_model else self.cmb_model.get().strip()

    def use_model(self, name: str):
        self._no_model = False
        self.cmb_model.set(name)
        self.set_option("ollama_model", name)

    def _model_clicked(self, _=None):
        if self._no_model:
            aibutton.answer(self, aibutton.lacks(self, "ollama"))

    def run_ai(self, engine: str, prompt: str, target: tk.Text, badge: ttk.Label, done, job=None,
               append: bool = False, apart: bool = False, reads: bool = False, beside: tuple | None = None):
        """beside: was side_start bekommt (Grund für gesperrte Knöpfe, Meldung, Fall, Verlauf?), daneben bleibt der Rest benutzbar. apart: Die Anfrage gehört zu keinem Fall, Claude bekommt keine Werkzeuge, außer mit reads: Dann darf es in Mod und Grundspiel lesen. Startet eine KI-Anfrage im Hintergrund. job(complete) kann mehrere Anfragen verketten
        (z. B. Analyse -> Gegenprüfung -> Überarbeitung) und gibt den Endtext zurück."""
        if self._beside and self.hindered() or not level.asked(self):      # Sicherung: nie zwei Anfragen zugleich, und keine außerhalb von „Experte“
            return
        model = self.model()
        self.cfg["ollama_model"] = model
        save_config(self.cfg)
        p = self.pal
        self._run_of = (self._ai_case, list(self._extra_dirs))      # von jetzt an zählt der offene Fall nicht mehr
        of = self._ai_case
        if ais.local(engine):
            badge.configure(text=f"🖥 lokal · {model}", foreground=p["ok"])
        elif engine == "paste":
            badge.configure(text=f"📥 {self._pasted_by}", foreground=p["muted"])
        elif ais.online(engine):
            badge.configure(text=f"☁ {self.engine_name(engine)} · {cloud.model(cloud.PROVIDERS[engine], self.cfg).id}", foreground=p["muted"])
        else:
            badge.configure(text="☁ Claude Code", foreground=p["muted"])
        self.ai_target, self.ai_done = target, done
        of_case = target is self.txt_bug_ai             # sonst eine Frage ohne Fall, z. B. aus dem Reiter „Lokalisierung“
        self._apart, self._reads = apart, reads
        log_case, log_title = ("_ohne_fall", "Fall") if apart else (self.case_id(), self._case_title())
        self._ai_of, self._ai_session = (log_case, self._claude_session) if of_case else ("", "")
        self._ai_text = target.get("1.0", "end-1c") if append else ""
        self._hard = self.var_complex.get()             # im Thread kein Zugriff auf Tk-Variablen
        if not append:
            self._set_text(target, "")
            if of_case:
                self.glance_box.show({})                     # kommt mit dem Ergebnis wieder
        if beside:
            self.side_start(*beside)
        else:
            self._set_busy(True, "Eingefügte Antwort wird geprüft …" if engine == "paste" else "KI-Analyse läuft …")
        if ais.local(engine) and stellaris_running():
            self.var_info.set("Hinweis: Stellaris läuft und belegt Grafikspeicher – die lokale KI kann dadurch "
                              "sehr langsam werden (Spiel beenden oder Claude nehmen).")
        mod, game = self._paths()
        vision = self.cfg.get("vision_model", "")
        same_server = self._vision_url() == self.cfg["ollama_url"].rstrip("/")
        self._usage, self._shortened = {"in": 0, "out": 0, "cached": 0, "turns": 0}, ""
        self._ending, self._unfinished = "", ""              # endete die letzte Antwort zu früh, und gilt das für die Analyse?
        run = self._run = object()
        self._paid = self._paid | (self.batch.agreed if self.batch else set())      # danach wurde vor der Reihe gefragt
        stopped = lambda: self._cancel or self._run is not run      # auch, wenn inzwischen eine neue Anfrage läuft

        def complete(eng: str, pr: str, resume: str = "", look=None) -> str:
            """look: Die lokale KI bekommt Werkzeuge zum Nachsehen. look(Antwort) sagt, ob die Antwort auch ohne Nachsehen reicht."""
            if stopped():
                raise Cancelled()
            if eng in costs.PAID and eng not in self._paid:    # Sicherung: Kein Weg führt ohne Rückfrage zu einer KI, die Kontingent kostet
                if not costs.allowed_from_thread(self, costs.text(1, who=eng), stopped, eng):
                    raise Cancelled()
                self._paid = self._paid | {eng}
            reader = None
            if ("### Ursache" in pr or "URTEIL:" in pr) and not pr.startswith(digest.MARK):
                pr += lang.answer_note()
            t0, u0, self._ending = time.time(), dict(self._usage), ""
            used = model if ais.local(eng) else cloud.model(cloud.PROVIDERS[eng], self.cfg).id if ais.online(eng) else ""
            if ais.local(eng) or ais.online(eng):
                if look:
                    reader = localtools.Reader({"mod": mod, "stellaris": game, "fall": self.files.dir(of) if of else None},
                                               stopped, bool(self.cfg.get("look_more", True)))
                try:
                    if ais.local(eng):
                        if same_server and vision and vision != model:
                            self._ollama_unload(vision)   # Platz im Grafikspeicher für das große Modell
                        ans = self._run_ollama(pr, model, stopped, reader, look)
                    else:
                        ans = self._run_cloud(cloud.PROVIDERS[eng], used, pr, stopped, reader, look)
                except Exception:
                    if reader and reader.log:              # was sie bis dahin nachgesehen hat, steht wenigstens im Debug-Ordner
                        self.jlog(f"KI nicht fertig geworden ({self.engine_name(eng)})", files={"bis_dahin_nachgesehen.txt": reader.transcript()}, case=log_case, title=log_title)
                    raise
                if reader:                             # Pfade wie überall im Werkzeug, ohne „mod/“ davor
                    ans = re.sub(r"\bmod/(?=(?:common|events|interface|localisation|gfx|map)/)", "", ans)
                if reader:
                    self._looks += reader.looks
                    self._no_tools = reader.refused
                if reader and reader.log:
                    self._looked = (self._looked + "\n\n" + reader.transcript()).strip()
            else:
                if of:                            # Spielstände für Claude lesbar machen, nur für diese Anfrage
                    if self.files.has_saves(of):
                        self.q.put(("info", ais.say("Entpacke Spielstände für Claude …", eng)))
                        self.files.unpack(of)
                        self.q.put(("info", "KI-Analyse läuft …"))
                    if note := self.files.note(of):
                        pr += note
                try:
                    ans = self._run_program(eng, pr, mod, game, resume)
                finally:
                    self.files.tidy()
            if stopped():                                    # Abgebrochen, während die Antwort unterwegs war: Vielleicht läuft schon die nächste, da darf nichts mehr dazwischenschreiben
                raise Cancelled()
            role = ("Änderungsvorschlag" if pr.startswith(proposals.MARK) else "Regelentwurf" if pr.startswith(rulelab.MARK) else "Großprüfung" if pr.startswith(sweep.MARK) else "Sprachlücken" if pr.startswith(langgaps.MARK) else "Zusammenführung" if pr.startswith(stages.MARK) else "Vorsortieren" if pr.startswith(triage.MARK) else "Zusammenfassung" if pr.startswith(digest.MARK) else "Rückfrage" if "Rückfrage des Testers" in pr or devtalk.WHO in pr else "Gegenprüfung" if "strenger, skeptischer Gutachter" in pr else
                    "Überarbeitung" if "Eine erste Analyse lautete" in pr else "Analyse")
            self._last_ask = {"by": self.engine_name(eng), "model": used, "role": role, "prompt": pr, "answer": ans}
            way = f"{self.engine_name(eng)}{f' ({used})' if used else ''}"
            self._ai_used[way] = self._ai_used.get(way, 0) + 1
            if self._ending:                                 # der Text bleibt, aber es muss dabeistehen
                self.q.put(("ai_chunk", f"\n\n({tr(self._ending)})\n"))
            if role == "Gegenprüfung" and self._ending:
                ans = cloud.unclear(ans)
            elif role != "Gegenprüfung":
                self._unfinished = self._ending if role == "Überarbeitung" else self._unfinished or self._ending
            if of_case and role in ("Analyse", "Überarbeitung"):
                self.q.put(("for_case", (log_case, "ai_said", (self.engine_name(eng), used, ans))))
            u = self._usage
            meta = {"Dauer": f"{time.time() - t0:.0f} s",
                    "Token": fmt_tokens(u["in"] - u0.get("in", 0), u["out"] - u0.get("out", 0),
                                        u["cached"] - u0.get("cached", 0))}
            if used:
                meta["Modell"] = used
                if self._shortened:
                    meta["Gekürzt"] = self._shortened
                if self._ending:
                    meta["Zu früh zu Ende"] = self._ending
                if u.get("tps"):
                    meta["Token/s"] = f"{u['tps']:.0f}"
                if reader:
                    meta["Selbst nachgesehen"] = f"{len(reader.log)} Schritte, {reader.chars} Zeichen"
                if u.get("gpu") is not None:
                    meta["Anteil Grafikspeicher"] = f"{u['gpu']:.0f} %"
            self.jlog(f"KI {role} ({self.engine_name(eng)})", meta=meta,
                      files={f"{role.lower()}_prompt.txt": pr, f"{role.lower()}_nachgesehen.txt": (reader.transcript() or None) if reader else None,
                             f"{role.lower()}_antwort.txt": ans}, case=log_case, title=log_title)
            return ans

        def work():
            try:
                t0 = time.time()
                final = job(complete) if job else complete(engine, prompt)
                self._ai_secs = time.time() - t0
                if stopped():
                    raise Cancelled()
                self.q.put(("for_case", (log_case if of_case else "", "ai_done", (engine, final))))
            except Exception as exc:  # noqa: BLE001
                if self._run is not run:
                    return                                  # abgebrochen, die Oberfläche ist schon wieder frei
                if self._cancel or isinstance(exc, Cancelled):
                    self.q.put(("cancelled", "KI-Analyse abgebrochen."))
                elif isinstance(exc, costs.UsedUp):
                    self.q.put(("used_up", str(exc)))
                else:
                    self.q.put(("error", f"KI-Analyse fehlgeschlagen: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _run_ollama(self, prompt: str, model: str, stopped=None, reader: localtools.Reader | None = None,
                    enough=None, extra: dict | None = None) -> str:
        """extra: weitere „options“ für Ollama. Lokale KI fragen. Mit reader darf sie selbst nachsehen, der Gedankengang denkender Modelle kommt nicht in die Antwort."""
        stopped = stopped or (lambda: self._cancel)
        think = ("### Ursache" in prompt or "URTEIL:" in prompt) if "thinking" in self._abilities.get(model, ()) else None
        last = [""]

        def ask(messages, tools, th):
            got = self._ollama_turn(messages, model, tools, th, stopped, extra)
            last[0] = str(got.get("end") or "")
            return got
        answer = localtools.converse(ask, prompt,
                                     int(self.cfg.get("ollama_num_ctx", 32768)), reader, think,
                                     lambda text: stopped() or self.q.put(("ai_chunk", text)), enough or (lambda answer: True), self._cut)
        if stopped():
            raise Cancelled()
        self._ending = cloud.ending("Die lokale KI", last[0], bool(answer))
        if not answer and (reader or think):
            raise NoAnswer(self._ending or "Das Modell hat keine Antwort geschrieben. Bitte noch einmal versuchen oder ein anderes Modell wählen.")
        self._usage["gpu"] = self._ollama_gpu_share(model)
        return answer

    def _run_cloud(self, p: cloud.Provider, name: str, prompt: str, stopped, reader: localtools.Reader | None = None, enough=None, patient=None) -> str:
        """KI im Internet mit eigenem Schlüssel. Sie sieht mit denselben Werkzeugen und Grenzen nach wie die lokale.
        patient(Grenze oder None): nur im Benchmark. Wartet, bis es weitergeht, und sagt, ob noch einmal gefragt werden darf. None = die Anfrage ging durch."""
        level.check(self)
        secret = cloud.key(p)
        if not secret:
            raise cloud.Failed(f"Für {p.name} ist kein Schlüssel hinterlegt. Eintragen unter ⚙ Einstellungen, „KI“.")

        def opened(sock):
            if sock is not None or self._sock is mine[0]:
                self._sock = mine[0] = sock
        mine, last = [None], [""]

        def ask(messages, tools, _think):
            self.q.put(("info", f"{p.name} arbeitet …"))
            while True:
                try:
                    got = cloud.turn(p, secret, name, messages, tools, stopped, lambda text: stopped() or self.q.put(("ai_chunk", text)), opened)
                    break
                except costs.UsedUp as exc:
                    if patient is None or not patient(exc):
                        raise
            if patient:
                patient(None)
            if stopped():
                raise Cancelled()
            for k, v in (("in", got["read"]), ("out", got["wrote"]), ("cached", got["cached"]), ("turns", 1)):
                self._usage[k] += v
            last[0] = str(got.get("end") or "")
            return got
        answer = localtools.converse(ask, prompt, min(cloud.ROOM, cloud.model(p, self.cfg).context), reader, None, lambda text: stopped() or self.q.put(("ai_chunk", text)),
                                     enough or (lambda answer: True), lambda notes: self._cut(notes, p.name), p.name)
        self._ending = cloud.ending(p.name, last[0], bool(answer))
        if not answer:
            raise NoAnswer(self._ending or f"{p.name} hat keine Antwort geschrieben. Bitte noch einmal versuchen oder ein anderes Modell wählen.")
        return answer

    def _cut(self, notes: list[str], who: str = ""):
        """Nicht alles passte in den Kontext. Es steht gleich in der Statuszeile und am Ende noch einmal beim Ergebnis."""
        text = (f"Für {who} gekürzt, weggelassen oder kürzer: " if who else "Für die lokale KI gekürzt, weggelassen oder kürzer: ") + ", ".join(tr(n) for n in notes)
        self._shortened = text
        self.q.put(("info", text + "."))

    LONGEST = 3000                                       # Token je Antwort beim Vorsortieren, Übersetzen und in der Großprüfung

    def _ollama_turn(self, messages: list[dict], model: str, tools: list | None, think: bool | None, stopped, extra: dict | None = None) -> dict:
        """Eine Anfrage an Ollama. Die Antwort erscheint, während sie entsteht, beim Nachdenken nur ein Hinweis in der Statuszeile."""
        level.check(self)
        body = {"model": model, "stream": True, "messages": messages, "keep_alive": self.cfg.get("ollama_keep_alive", "3m"),
                "options": {"num_ctx": int(self.cfg.get("ollama_num_ctx", 32768)), "temperature": 0.2}}
        # Ein Modell, das sich festschreibt, hielte sonst alles Weitere auf. Kurze, feste Antworten brauchen wenig, eine Analyse reichlich
        body["options"]["num_predict"] = self.LONGEST if self._apart else 2 * localtools.ANSWER + (localtools.THINKING if think else 0)
        body["options"] |= extra or {}
        body |= ({"tools": tools} if tools else {}) | ({} if think is None else {"think": think})
        url = urllib.parse.urlsplit(self.cfg["ollama_url"].rstrip("/") + "/api/chat")
        conn = (http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection)(url.netloc, timeout=900)
        got = {"content": "", "thinking": "", "calls": [], "tokens": 0, "read": 0}
        t0, told, shown, sock = time.time(), 0, 0, None
        try:
            conn.connect()
            sock = self._sock = conn.sock                   # damit „Abbrechen“ auch wirkt, während noch nichts kommt
            conn.request("POST", url.path, json.dumps(body).encode("utf-8"), {"Content-Type": "application/json"})
            with conn.getresponse() as r:
                if r.status >= 400:
                    raise RuntimeError(f"Ollama meldet: {r.read().decode('utf-8', 'replace')[:300]}")
                for raw in r:
                    if stopped():
                        raise Cancelled()
                    if not raw.strip():
                        continue
                    part = json.loads(raw.decode("utf-8"))
                    if part.get("error"):
                        raise RuntimeError(part["error"])
                    msg = part.get("message", {})
                    got["thinking"] += msg.get("thinking") or ""
                    got["calls"] += msg.get("tool_calls") or []
                    got["content"] += msg.get("content") or ""
                    text = got["content"]
                    marked = text.lstrip().startswith("<think")         # Gedankengang mitten in der Antwort (ältere Modelle)
                    hidden = marked and "</think>" not in text
                    start = len(text) if hidden else max(shown, text.index("</think>") + 8 if marked else 0)
                    chunk, shown = text[start:], len(text) if not hidden else 0
                    if (msg.get("thinking") or hidden) and time.time() - told > 1:
                        told = time.time()
                        self.q.put(("info", f"Die lokale KI denkt nach … {told - t0:.0f} s"))
                    if chunk and not hidden:
                        if told:
                            told = 0
                            self.q.put(("info", "KI-Analyse läuft …"))
                        self.q.put(("ai_chunk", chunk))
                    if part.get("done"):
                        got["end"] = part.get("done_reason") or ""
                        self._usage["in"] += part.get("prompt_eval_count", 0) or 0
                        self._usage["out"] += part.get("eval_count", 0) or 0
                        got["read"] = part.get("prompt_eval_count", 0) or 0
                        got["tokens"] = (part.get("prompt_eval_count", 0) or 0) + (part.get("eval_count", 0) or 0)
                        dur = (part.get("eval_duration", 0) or 0) / 1e9
                        self._usage["write_s"] = self._usage.get("write_s", 0) + dur
                        self._usage["read_s"] = self._usage.get("read_s", 0) + (part.get("prompt_eval_duration", 0) or 0) / 1e9
                        if dur > 0:
                            self._usage["tps"] = (part.get("eval_count", 0) or 0) / dur
                        break
        except (OSError, http.client.HTTPException, ValueError) as exc:
            if stopped():
                raise Cancelled() from exc
            if isinstance(exc, ValueError):
                raise
            raise RuntimeError(f"Ollama nicht erreichbar ({exc}). Läuft Ollama?") from exc
        finally:
            if self._sock is sock:                          # sonst gehört sie schon einer neuen Anfrage
                self._sock = None
            conn.close()
        if stopped():
            raise Cancelled()
        return got

    def _ollama_gpu_share(self, model: str) -> float | None:
        """Anteil des Modells im Grafikspeicher (Ollama /api/ps). Unter 100 % rechnet der Prozessor mit -> langsam."""
        try:
            with urllib.request.urlopen(self.cfg["ollama_url"].rstrip("/") + "/api/ps", timeout=5) as r:
                for m in json.loads(r.read().decode("utf-8")).get("models", []):
                    if m.get("name") == model or m.get("model") == model:
                        return 100.0 * (m.get("size_vram") or 0) / (m.get("size") or 1)
        except (urllib.error.URLError, OSError, ValueError):
            pass
        return None

    def _run_program(self, engine: str, prompt: str, mod: Path, game: Path | None, resume: str = "") -> str:
        """Eine KI mit eigenem Programm."""
        return self._run_codex(prompt, mod, game) if engine == ais.CHATGPT else self._run_claude(prompt, mod, game, resume)

    def _run_codex(self, prompt: str, mod: Path, game: Path | None) -> str:
        """ChatGPT über Codex, in der Sandbox von Windows und nur lesend (codexcli.py)."""
        level.check(self)
        exe = codexcli.find()
        if not exe or codexcli.state(exe):                   # noch einmal, gleich vor der Anfrage: Ohne die Probe geht nichts hinaus
            raise RuntimeError(ais.missing(ais.CHATGPT))
        of, extra = self._run_of
        images = [str(p) for p in self._pictures if guard.there(p)]
        self._pictures = []
        reads = not self._apart or self._reads
        with tempfile.TemporaryDirectory(prefix="argus_leer_", ignore_cleanup_errors=True) as empty:
            home = str(mod) if reads else empty              # ohne Leserecht arbeitet es in einem leeren Ordner
            folders = [str(game) if game else "", *extra, *([str(self.files.dir(of))] if of and self.files.dir(of).is_dir() else [])] if reads else []
            self.q.put(("ai_chunk", "(ChatGPT arbeitet …)\n"))
            run, seen = self._run, codexcli.Reader(lambda text: self.q.put(("ai_chunk", text)))
            proc = self._proc = subprocess.Popen(codexcli.args(exe, home, [d for d in folders if d], images), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
                                                 cwd=home, creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0)
            late, noise = threading.Event(), []
            clock = threading.Timer(self._claude_timeout(), lambda: (late.set(), proc.kill()))
            clock.daemon = True
            clock.start()
            listener = threading.Thread(target=lambda: noise.extend(proc.stderr), daemon=True)      # sonst läuft die Leitung voll, und beide warten
            listener.start()
            try:
                proc.stdin.write(codexcli.words(prompt))
                proc.stdin.close()
                for line in proc.stdout:
                    seen.line(line)
                rc = proc.wait()
            except (OSError, ValueError):                    # von außen beendet
                rc = proc.wait()
            finally:
                clock.cancel()
                if proc.poll() is None:
                    proc.kill()
                    proc.wait()
                listener.join(2)
                if self._proc is proc:
                    self._proc = None
        if self._cancel or self._run is not run:
            raise Cancelled()
        if late.is_set():
            raise RuntimeError("ChatGPT hat zu lange gebraucht (claude_timeout_s bzw. claude_timeout_complex_s in einstellungen.json).")
        for k, v in seen.usage.items():
            self._usage[k] += v
        self._usage["turns"] += seen.turns
        if seen.error or rc or not seen.answer.strip():
            said = seen.error or "".join(noise).strip()[-800:]
            if empty := costs.used_up(said):
                raise costs.UsedUp(ais.say(empty, ais.CHATGPT))
            raise RuntimeError(cases.private(said) or f"Codex endete ohne Antwort (Code {rc}).")
        return seen.answer

    def _run_claude(self, prompt: str, mod: Path, game: Path | None, resume: str = "") -> str:
        level.check(self)
        cmd = find_claude()
        if not cmd:
            raise RuntimeError("Claude Code wurde nicht gefunden. Unter ⚙ Einstellungen, „KI“ hilft „Experte einrichten“.")
        args = cmd + ["-p", "--output-format", "json", *guard.claude(cmd, not self._apart or self._reads)]
        if resume:
            args += ["--resume", resume]
        of, extra = self._run_of
        dirs = [str(game) if game else "", *extra]
        if of and self.files.dir(of).is_dir():
            dirs.append(str(self.files.dir(of)))
        for d in guard.folders(cmd, dirs):
            args += ["--add-dir", d]
        flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        self.q.put(("ai_chunk", "(Claude arbeitet – die Antwort erscheint am Stück …)\n"))
        self._proc = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                      text=True, encoding="utf-8", errors="replace", cwd=str(mod),
                                      creationflags=flags)
        try:
            out, err = self._proc.communicate(prompt, timeout=self._claude_timeout())
        except subprocess.TimeoutExpired:
            self._proc.kill()
            raise RuntimeError("Claude Code hat zu lange gebraucht (claude_timeout_s bzw. claude_timeout_complex_s "
                               "in einstellungen.json).")
        finally:
            rc = self._proc.returncode
            self._proc = None
        if self._cancel:
            raise Cancelled()
        p = subprocess.CompletedProcess(args, rc, out, err)
        try:
            data = json.loads(p.stdout)
        except ValueError:
            data = None
        if p.returncode != 0 or (data and data.get("is_error")):
            msg = (data or {}).get("result") if data else ""
            if empty := costs.used_up(msg or p.stderr or p.stdout):
                raise costs.UsedUp(empty)
            raise RuntimeError((msg or p.stderr or p.stdout).strip()[:800]
                               or f"Claude Code beendet mit Code {p.returncode}")
        if not data:                      # ältere Version ohne JSON-Ausgabe
            self.q.put(("ai_chunk", p.stdout))
            return p.stdout
        u = data.get("usage", {}) or {}
        cached = u.get("cache_read_input_tokens", 0) or 0
        self._usage["in"] += (u.get("input_tokens", 0) or 0) + cached + (u.get("cache_creation_input_tokens", 0) or 0)
        self._usage["cached"] += cached
        self._usage["out"] += u.get("output_tokens", 0) or 0
        self._usage["turns"] += data.get("num_turns", 0) or 0
        if "Du bist ein strenger, skeptischer Gutachter" not in prompt or not self._ai_session:
            self._ai_session = data.get("session_id", "") or self._ai_session
        result = data.get("result", "")
        self.q.put(("ai_chunk", result))
        return result

    def _claude_timeout(self) -> int:
        return int(self.cfg["claude_timeout_complex_s" if self._hard else "claude_timeout_s"])

    def _on_ai_chunk(self, chunk):
        if self.ai_target is not None and self.ai_target.winfo_exists():      # das Fenster dazu kann schon zu sein
            chunk = tr(chunk) if "═══" in chunk or chunk.startswith(("(Claude", "(Alte", "(Das Modell", "\n\n(")) else chunk
            if self.ai_target is self.txt_bug_ai:
                self._ai_text += chunk
                if self.case_id(create=False) != self._ai_of:
                    return                              # gerade ist ein anderer Fall offen, show_case zeigt es später
            self.ai_target.insert("end", chunk)
            self.ai_target.see("end")

    def _on_ai_said(self, payload):
        """Letzte eigene Analyse jeder KI aufheben, auch wenn später eine andere gilt."""
        by, model, text = payload
        if text.strip():
            self._answers = [x for x in self._answers if x.get("by") != by] + [{"by": by, "model": model, "date": time.strftime("%Y-%m-%d %H:%M"), "text": text}]

    def _on_ai_done(self, payload):
        engine, final = payload
        self._ai_of = ""
        if self.ai_target is self.txt_bug_ai:
            self._claude_session = self._ai_session
            if not self._follow:
                self._verdict = self._ai_verdict
        u = getattr(self, "_usage", {"in": 0, "out": 0, "cached": 0, "turns": 0})
        usage = fmt_tokens(u["in"], u["out"], u["cached"]) + (f", {u['turns']} Schritte" if u["turns"] else "")
        extra = getattr(self, "_ai_status_extra", "")
        self._ai_status_extra = ""
        if self._shortened:
            extra += f" · {self._shortened}"
        if self._unfinished and not self._apart:             # die Großprüfung fragt nach Fehlendem selbst noch einmal
            extra += f" · ⚠ {self._unfinished}"
        if engine == "ollama":
            if u.get("tps"):
                extra += f" · {u['tps']:.0f} Token/s"
            g = u.get("gpu")
            if g is not None:
                extra += f" · Modell zu {g:.0f} % im Grafikspeicher"
                if g < 95:
                    extra += (" – der Rest läuft über den Prozessor, deshalb langsam (belegt Stellaris "
                              "gerade Grafikspeicher?)")
        self.side_end()
        self._set_busy(False, f"Antwort von {self._pasted_by} übernommen" if engine == "paste" else
                       f"KI-Analyse fertig ({self.engine_name(engine)}, {getattr(self, '_ai_secs', 0):.0f} s · {usage}){extra}")
        if self._apart:                                      # gehört zu keinem Fall
            done, self.ai_done = self.ai_done, None
            if done:
                done(final)
            return
        self.jlog("KI fertig", meta={"Ergebnis": self.var_info.get(), "Urteil": getattr(self, "_verdict", "")},
                  files={"endergebnis.txt" if self.ai_target is self.txt_bug_ai else "antwort.txt": final})      # digest.py liest die Endergebnisse
        if self.ai_target is self.txt_bug_ai:
            self.journal.note_round(self.case_id(), self.engine_name(engine)
                                    + (f", Urteil {self._verdict}" if self._verdict and not self._follow else ""))
        if self.ai_done:
            self.ai_done(final)
        self.polish_ai()

    # ======================================================================
    @staticmethod
    def _set_text(t: tk.Text, s: str):
        t.delete("1.0", "end")
        t.insert("1.0", s)

    def _log_status(self, msg: str):
        if not msg or not hasattr(self, "txt_log"):
            return
        t, german = self.txt_log, msg
        msg = tr(msg)                                  # Anzeige in der gewählten Sprache, Debug-Protokoll deutsch
        last = t.get("end-1c linestart", "end-1c").split("  ", 1)[-1] if t.index("end-1c") != "1.0" else ""
        # Fortschrittsmeldungen („Lese … 100/3800“) überschreiben statt anhängen
        if last and "…" in msg and msg.split("…")[0] == last.split("…")[0]:
            t.delete("end-1c linestart", "end-1c")
        elif t.index("end-1c") != "1.0":
            t.insert("end", "\n")
        t.insert("end", time.strftime("%H:%M:%S") + "  " + msg)
        t.see("end")
        if "…" not in german or german.split("…")[0] != self._last_status:           # „200/3069“, „400/3069“ …: einmal reicht
            self.activity.note("Meldung", german)
            self.activity.look_soon(self)                          # Ergebnis einer Suche: Was zeigen die Listen jetzt?
        self._last_status = german.split("…")[0] if "…" in german else ""
        case = getattr(self, "_case_id", "")
        if case and (self.mode == "anfaenger" or self.main.select() in (str(self.page_bug), str(self.page_rep))):     # sonst gehört es nicht zum Fall
            self.journal.name(case, self._case_title())
            self.journal.status(case, german)

    def copy_prompt(self, prompt: str):
        """Für Claude Code in der Desktop-App: Prompt als TXT-Datei speichern und in die Zwischenablage legen."""
        folder = APP_DIR / "prompts"
        folder.mkdir(exist_ok=True)
        path = folder / f"prompt_{time.strftime('%Y%m%d_%H%M%S')}.txt"
        path.write_text(prompt, encoding="utf-8")
        self.clipboard_clear()
        self.clipboard_append(prompt)
        self.var_info.set(f"Prompt gespeichert ({len(prompt):,} Zeichen): {path}".replace(",", "."))
        if messagebox.askyesno(
                "Prompt gespeichert",
                f"Der Prompt wurde gespeichert als\n{path}\nund liegt außerdem in der Zwischenablage.\n\n"
                "In der Claude-App → Code (Ordner „newhorizons“): die TXT-Datei ins Eingabefeld ziehen "
                "oder mit Strg + V einfügen.\n\nOrdner jetzt öffnen?") and sys.platform == "win32":
            os.startfile(str(folder))

    def _on_close(self):
        if self.batch:                                       # der geladene Entwurf ist nicht der, den du offen hattest
            self.batch.halt()
            return
        self.report_page.link_entered()
        self.close_suggestion()
        self.text_page.keep_typed()
        for win in [w for w in self.winfo_children() if isinstance(w, paste_box.Window)]:
            win.keep()
        for win in [w for w in self.winfo_children() if isinstance(w, troublewin.Window)]:
            win.keep()
        for win in [w for w in self.winfo_children() if isinstance(w, followup.Out)]:
            win.leave()
        for win in [w for w in self.winfo_children() if isinstance(w, scriptedit.Window)]:
            win.leave()                                      # Ungespeichertes liegt beim nächsten Öffnen wieder bereit
        if self._testplan and self._testplan.winfo_exists():
            self._testplan.close()
        try:
            if self.mode == "anfaenger":
                self.beginner.keep_typed()
            self.keep_case()
            save_config(self.cfg)
        finally:
            self.report_page.hotkey_off()
            self.pace.end()
            self.destroy()

    @property
    def working(self) -> bool:
        """Läuft eine Anfrage, eine Suche, eine Großprüfung oder eine Reihe? Zwischen zwei Entwürfen einer Reihe ist _busy kurz aus."""
        return bool(self._busy or self.batch)

    def start_again(self):
        """Schließen wie immer, also mit allem Speichern, danach startet main() das Werkzeug neu."""
        if self.working:
            refuse.why(self, "Gerade läuft noch etwas. Neu starten geht danach.")
            return
        self.restart = True
        self._on_close()

    def save_cfg(self):
        save_config(self.cfg)

    def copy_str(self, s: str):
        self.clipboard_clear()
        self.clipboard_append(s)
        if role.told(s):
            refuse.why(self, COPIED)
            return
        self.var_info.set(f"In die Zwischenablage kopiert ({len(s)} Zeichen).")

    def _on_callback(self, fn):
        fn()

    def _tab_changed(self):
        sel = self.main.select()
        self.pace.turn(self.strip_german(sel).strip() or "?")
        if hasattr(self, "news_page") and sel == str(self.page_news):
            self.news_page.refresh()
        if hasattr(self, "start_page") and sel == str(self.page_start):
            self.look_again()
            self.start_page.fill()
            if getattr(self, "clock", None):
                self.clock.visit()
        if hasattr(self, "cases_page") and sel == str(self.page_cases):
            self.look_again()
            self.cases_page.fill(again=True)
            if getattr(self, "clock", None):
                self.clock.visit()
        if hasattr(self, "tasks_page") and sel == str(self.page_tasks):
            self.tasks_page.visit()
        if hasattr(self, "log_page") and sel == str(self.page_log):
            self.log_page.refresh()
        if sel == str(self.page_rep):
            self.check_mod_version()
            self.report_page.fill_auto()
            self.report_page.refresh_logs()
            self.report_page.bring_shots()
            self.report_page.preview()
        if hasattr(self, "testmod_page") and sel == str(self.page_test):      # nur die Seite, die aufgeht
            self.testmod_page.refresh()
        if hasattr(self, "text_page") and sel == str(self.page_text):
            self.text_page.refresh()

    def look_again(self):
        """Die Fälle neu lesen, wenn sich im Ordner oder am offenen Fall etwas geändert hat."""
        if (self.known.stamp(), getattr(self, "_case_id", ""), lang.current) != (self._cases_stamp, getattr(self, "_case_shown", ""), self._cases_lang):
            self.refresh_cases()

    def copy_text(self, t: tk.Text):
        self.clipboard_clear()
        self.clipboard_append(t.get("1.0", "end-1c"))
        if role.told(t.get("1.0", "end-1c")):
            refuse.why(self, COPIED)
            return
        self.var_info.set("Text in die Zwischenablage kopiert.")


COPIED = "Kopiert. Achtung: Im Text steht der Name oder die Adresse des Entwicklungsstands. Er ist nicht öffentlich."


def start_anyway() -> bool:
    """Der Ordner des Werkzeugs lässt sich nicht beschreiben. Lieber jetzt sagen als später Fälle verlieren."""
    lang.install()
    got = load_config().get("lang")
    lang.current = got if got in lang.LANGS else "de"
    root = tk.Tk()
    root.withdraw()
    try:
        return messagebox.askyesno(brand.NAME, f"In diesem Ordner lässt sich nichts speichern:\n{APP_DIR}\n\nFälle und Einstellungen gingen verloren. Bitte den ganzen Ordner an eine andere Stelle legen, zum Beispiel nach Dokumente, nicht nach „Programme“.\n\nTrotzdem starten?", icon="warning", default="no", parent=root)
    finally:
        root.destroy()


def main():
    guard.prepare()
    brand.own_place()
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except (AttributeError, OSError):
            pass
    if not standfolder.writable(APP_DIR) and not start_anyway():
        return
    errors = journal.Journal(APP_DIR, VERSION)
    trace = lambda exc: "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    threading.excepthook = lambda a: a.exc_value and errors.error("", trace(a.exc_value))
    run = crash.Run(APP_DIR / "debug", VERSION)
    ended_badly = run.leftovers()
    run.start()
    restart = False
    try:
        kept = movedwin.keep(APP_DIR, load_config())        # bevor die neue Oberfläche etwas speichert
        app = App()
        threading.excepthook = lambda a: a.exc_value and (errors.error("", trace(a.exc_value)), app.q.put(("callback", app.show_failure)))
        app.watch(run, ended_badly)
        if not app.cfg.get("levels_told"):
            app.after(1500, lambda: level.moved(app))
        if app.mode != "anfaenger":
            app.after(6000, lambda: app._busy or app.news_page.lbl_game.cget("text") and app.var_info.set(app.news_page.lbl_game.cget("text")))
        if not app.cfg.get("choose_level"):
            app.go_to("start")
        app.clock = autosync.Clock(app)
        app.clock.start()
        if app.cfg.get("levels_told") and not ended_badly:    # nicht zwei Fragen beim selben Start
            app.after(1500, lambda: movedwin.started(app, kept) or app.after(1500, lambda: newversion.started(app)))      # nie zwei Fenster beim selben Start
        app.mainloop()
        restart = app.restart
    except Exception as exc:  # noqa: BLE001 – ohne Konsole verschwände das Werkzeug sonst ohne ein Wort
        errors.error("", trace(exc))
        saved = trouble.emergency(APP_DIR, VERSION, trace(exc))
        try:
            messagebox.showerror(brand.NAME, f"Das Werkzeug musste beendet werden: {exc}\n\n" + (f"Ein Bericht zum Weitergeben liegt hier, ohne deinen Namen:\n{saved}" if saved else "Details in debug\\fehler.log"))
        except tk.TclError:
            pass
    finally:
        run.stop()
    if restart:
        zoom.again()


if __name__ == "__main__":
    main()
