"""
Eine neue Version einspielen, nur im Paket ohne Python-Installation (package.py). Wer das Werkzeug über Fork holt, braucht das nicht.

  latest    die neueste veröffentlichte Version auf GitHub, feste Adresse
  notes     was in den neuen Versionen anders ist, aus versionen.json dieser Veröffentlichung. Es bleibt reiner Text
  started   beim Start: einmal fragen, ob täglich nachgesehen werden soll (beim zweiten Start), und nur mit einem Ja höchstens einmal am Tag nachsehen
  load      lädt das Zip und vergleicht es mit der Prüfsumme, die GitHub dazu nennt. Passt sie nicht, bleibt alles, wie es ist
  look      sieht in das Zip: Es darf nur Dateien des Werkzeugs enthalten, keinen Weg nach außen und nichts, was dem Tester gehört
  put       erst alles auspacken und prüfen, dann sichern, dann tauschen. Geht etwas schief, kommt der alte Stand zurück
  Window    der Knopf unter ⚙ Einstellungen, Wartung

Fälle, Bilder, Vorschläge, Testplan, Einstellungen und Protokolle fasst das nie an (OWN), sie werden nur vorher mitgesichert.
Die Prüfsumme zeigt, dass das Zip so bei GitHub liegt. Wer dort veröffentlichen darf, entscheidet das Repo.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import shutil
import sys
import threading
import time
import tkinter as tk
import urllib.request
import zipfile
from fnmatch import fnmatch
from pathlib import Path
from tkinter import messagebox, ttk

import guard
import lang
import online
import ourrepo
from lang import num, tr

HERE = Path(__file__).resolve().parent
LIST, TOP, START, STAGE, KEPT = "paket.json", "ARGUS/", "ARGUS.bat", "_neu", "_sicherung_"
API = ourrepo.API + "/releases/latest"
NOTES = ourrepo.RAW + "/v{}/versionen.json"      # dieselbe Datei wie im Paket, an der Marke der Veröffentlichung
FILES = ourrepo.HOME + "/releases/download/"
HOSTS = (FILES, "https://release-assets.githubusercontent.com/", "https://objects.githubusercontent.com/")      # dorthin leitet GitHub beim Laden weiter
BIGGEST, UNPACKED = 80 << 20, 400 << 20
LINES, LONG = 60, 600                             # so viele Zeilen zeigt „Was ist neu?“ höchstens, und so lang darf eine sein
# Gehört dem Tester. Steht so etwas in einem Zip, wird es ganz abgelehnt
OWN = ("faelle", "fallordner", "vorschlaege", "testplan*.json", "testplaene", "einstellungen.json", "einstellungen_vor_fassungen.json", "bugreports", "screenshots", "staende", "grosspruefung", "prompts", "debug", "grundspiel", "testmod_archiv", "spiellogs", "spielstaende", KEPT + "*", STAGE, ".git", "*.sav", "*.log")
SAVED = ("faelle", "vorschlaege", "testplan*.json", "testplaene", "einstellungen.json")      # klein und nicht zu ersetzen. Bilder und Spielstände bleiben ohnehin liegen


ASK = ("Soll A.R.G.U.S. einmal am Tag nachsehen, ob es eine neue Version gibt?\n\nDabei fragt es nur die Seite dieses Werkzeugs bei GitHub und schickt nichts über dich oder deine Fälle. Eingespielt wird nie von selbst. "
       "Ändern geht unter ⚙ Einstellungen, „Wartung“.")


class Refused(ValueError):
    """Mit einer Meldung, die man dem Tester zeigen kann. Geändert wurde nichts."""


class _Github(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith(HOSTS):
            raise online.NotThere("Die Seite leitet an eine fremde Adresse weiter. Das Werkzeug folgt ihr nicht.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def packed(folder: Path = HERE) -> dict | None:
    """Liste des Pakets. None: Das Werkzeug kam über Git oder als Quelltext."""
    try:
        d = json.loads((folder / LIST).read_text(encoding="utf-8"))
        return d if isinstance(d.get("files"), dict) and not (folder / ".git").exists() else None
    except (OSError, ValueError, AttributeError):
        return None


# Diese Versionen hießen kurz anders: Ab der Startseite ist es Version 2 (G336). Wer noch so eine hat, bekommt das Richtige als neu angeboten
RENAMED = {"1.318.0": "2.0.0", "1.319.0": "2.1.0", "1.319.1": "2.1.1", "1.319.2": "2.1.2", "1.320.0": "2.2.0", "1.321.0": "2.3.0", "1.322.0": "2.4.0", "1.323.0": "2.5.0"}


def order(version: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", RENAMED.get(version, version))[:4])


def latest(read=online.read) -> dict | None:
    """{version, url, size, sha256} oder None, wenn es noch nichts gibt"""
    try:
        d = json.loads(read(API, 2 << 20, _Github))
    except online.NotThere as exc:
        if "(404)" in str(exc):
            return None
        raise
    except ValueError as exc:
        raise online.NotThere("Die Seite hat etwas geschickt, das sich nicht lesen lässt.") from exc
    for a in d.get("assets") or [] if isinstance(d, dict) else []:
        name, url, digest, size = (a.get(k) for k in ("name", "browser_download_url", "digest", "size")) if isinstance(a, dict) else ("",) * 4
        if (m := re.fullmatch(r"ARGUS_(\d+\.\d+\.\d+)\.zip", str(name))) and str(url).startswith(FILES) and (s := re.fullmatch(r"sha256:([0-9a-f]{64})", str(digest))) and isinstance(size, int):
            return {"version": m[1], "url": url, "size": size, "sha256": s[1]}
    return None


def changes(raw: bytes, old: str, new: str, code: str) -> list[tuple[str, list[str]]]:
    """[(Version, Zeilen)] nach old bis new, die neueste zuerst. In der eingestellten Sprache, sonst auf Englisch."""
    try:
        rows = json.loads(raw.decode("utf-8"))
    except ValueError as exc:
        raise online.NotThere("Die Seite hat etwas geschickt, das sich nicht lesen lässt.") from exc
    out, room = [], LINES
    for r in rows if isinstance(rows, list) else []:
        v = r.get("version") if isinstance(r, dict) else None
        if not isinstance(v, str) or not re.fullmatch(r"\d+\.\d+\.\d+", v) or not order(old) < order(v) <= order(new):
            continue
        said = next((r[k] for k in (code, "en", "de") if isinstance(r.get(k), list) and r[k]), [])
        lines = [t for x in said if (t := " ".join(online.text(x, LONG).split()))][:room]
        room -= len(lines)
        if lines:
            out.append((v, lines))
    return sorted(out, key=lambda x: order(x[0]), reverse=True)


def notes(new: dict, old: str, code: str, read=online.read) -> list[tuple[str, list[str]]]:
    """Leer, wenn es sich nicht laden ließ. Einspielen geht trotzdem."""
    try:
        return changes(read(NOTES.format(new["version"]), 8 << 20, _Github), old, new["version"], code)
    except online.NotThere:
        return []


def load(new: dict, read=online.read) -> bytes:
    raw = read(new["url"], BIGGEST, _Github)
    if hashlib.sha256(raw).hexdigest() != new["sha256"]:
        raise Refused("Die Prüfsumme passt nicht. Die Datei wurde verworfen, geändert ist nichts.")
    return raw


def fine(name: str) -> bool:
    """Ein Name, der im Ordner des Werkzeugs bleibt und dem Tester nicht gehört. ~1 ist die kurze Schreibweise von Windows: FALLOR~1 wäre der Fallordner."""
    parts = name.split("/")
    return bool(name) and not re.search(r'[\\:*?"<>|\x00-\x1f]|~\d', name) and all(p and p.strip(". ") and p == p.rstrip(". ") for p in parts) and not any(fnmatch(parts[0].lower(), o) for o in OWN)


def look(raw: bytes) -> tuple[dict, dict[str, bytes]]:
    """(Liste des Pakets, Name -> Inhalt)"""
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            infos = [i for i in z.infolist() if not i.is_dir()]
            if sum(i.file_size for i in infos) > UNPACKED:
                raise Refused("Das Zip ist größer als erwartet.")
            files = {i.filename: guard.member(z, i.filename, guard.SMALL * 2) for i in infos}
        plan = json.loads(files.pop(TOP + LIST))
        sums = plan["files"]
    except (zipfile.BadZipFile, KeyError, TypeError, ValueError) as exc:
        raise exc if isinstance(exc, Refused) else Refused("Das ist kein Paket von A.R.G.U.S.") from exc
    out = {n[len(TOP):]: b for n, b in files.items() if n.startswith(TOP)}
    if len(out) != len(files) or not isinstance(sums, dict) or not {"gui.py", START} <= out.keys() or len({n.lower() for n in out}) != len(out) or not all(map(fine, out)):
        raise Refused("Das ist kein Paket von A.R.G.U.S.")
    if out.keys() != sums.keys() or any(hashlib.sha256(b).hexdigest() != sums[n] for n, b in out.items()):
        raise Refused("Das Paket ist beschädigt.")
    return plan, out


def _same(file: Path, content: bytes) -> bool:
    try:
        return file.stat().st_size == len(content) and file.read_bytes() == content
    except OSError:
        return False


def put(folder: Path, plan: dict, files: dict[str, bytes], say=lambda text: None) -> Path:
    """Tauscht die Dateien des Werkzeugs. Ergebnis: Ordner der Sicherung."""
    old = packed(folder)
    if old is None:
        raise Refused("Dieser Ordner kam nicht als Paket.")
    here = folder.resolve()
    change = {n: b for n, b in files.items() if not _same(folder / n, b)}
    # Ein altes Python bleibt: Es läuft vielleicht gerade, und Verknüpfungen zeigen noch darauf
    gone = [n for n in old["files"] if isinstance(n, str) and fine(n) and n not in files and not n.startswith("python_") and (folder / n).is_file()]
    if any(not (folder / n).resolve().is_relative_to(here) for n in (*change, *gone, *SAVED[:2], STAGE)):
        raise Refused("Im Ordner liegt eine Verknüpfung nach außen. Geändert ist nichts.")
    say("Sichere den alten Stand …")
    kept = folder / f"{KEPT}{re.sub(r'[^0-9.]', '', str(old.get('version')))}_{time.strftime('%Y-%m-%d_%H%M%S')}"
    stage = folder / STAGE
    shutil.rmtree(stage, ignore_errors=True)
    done: list[str] = []
    try:
        for n in [*change, *gone, LIST]:
            if (folder / n).is_file():
                (kept / n).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(folder / n, kept / n)
        for own in (p for pattern in SAVED for p in folder.glob(pattern)):
            shutil.copytree(own, kept / own.name) if own.is_dir() else shutil.copy2(own, kept / own.name)
        say("Packe die neue Version aus …")
        for n, b in change.items():
            (stage / n).parent.mkdir(parents=True, exist_ok=True)
            (stage / n).write_bytes(b)
        say("Spiele die neue Version ein …")
        for n in change:
            (folder / n).parent.mkdir(parents=True, exist_ok=True)
            done.append(n)
            (stage / n).replace(folder / n)
        for n in gone:
            done.append(n)
            (folder / n).unlink()
        done.append(LIST)
        (stage / LIST).parent.mkdir(exist_ok=True)
        (stage / LIST).write_text(json.dumps(plan, indent=0), encoding="utf-8")
        (stage / LIST).replace(folder / LIST)
    except OSError as exc:
        _back(folder, kept, done)
        raise Refused(f"Das ging nicht, der alte Stand ist wieder da: {exc}") from exc
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    return kept


def _back(folder: Path, kept: Path, done: list[str]) -> None:
    for n in done:
        if (kept / n).is_file():
            shutil.copy2(kept / n, folder / n)
        elif (folder / n).is_file():
            (folder / n).unlink()                            # gab es vorher nicht


def runner() -> Path | None:
    """pythonw.exe des Pakets, wenn das Werkzeug gerade damit läuft."""
    exe = Path(sys.executable)
    return exe.with_name("pythonw.exe") if exe.parent.name.startswith("python_") and exe.parent.parent == HERE else None


class Window(tk.Toplevel):
    def __init__(self, app, read=online.read, folder: Path = HERE):
        super().__init__(app)
        self.app, self.read, self.folder, self.new, self.busy = app, read, folder, None, False
        self.title("Neue Version")
        self.transient(app)
        s = app.scale
        f = ttk.Frame(self, padding=16)
        f.pack(fill="both", expand=True)
        self.lbl = ttk.Label(f, text="Sehe nach …", wraplength=int(520 * s), justify="left")
        self.lbl.pack(anchor="w")
        self.box = app._textbox(f, height=12, mono=False)    # was ist neu? Zu sehen erst, wenn es etwas gibt
        self.box.configure(width=70, state="disabled")
        self.box.bind("<Destroy>", lambda e: self.box in app.texts and app.texts.remove(self.box))
        self.under = ttk.Label(f, text="Deine Fälle, Bilder, Vorschläge und Einstellungen bleiben, wie sie sind. Vorher wird der alte Stand gesichert.", style="Muted.TLabel", wraplength=int(520 * s), justify="left")
        self.under.pack(anchor="w", pady=(8, 12))
        row = ttk.Frame(f)
        row.pack(fill="x")
        self.btn = ttk.Button(row, text="⬆ Einspielen und neu starten", style="Accent.TButton", command=self.go, state="disabled")
        self.btn.pack(side="right")
        ttk.Button(row, text="Schließen", command=self.close).pack(side="right", padx=8)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.close())
        app.apply_theme()
        import gui
        code = lang.current

        def job():
            new = latest(self.read)
            return new, notes(new, gui.VERSION, code, self.read) if new and order(new["version"]) > order(gui.VERSION) else []
        self._work(job, self._found)

    def close(self):
        if not self.busy:                                    # mitten im Tausch bleibt das Fenster stehen
            self.destroy()

    def _work(self, job, done):
        self.busy = True

        def run():
            try:
                got, why = job(), ""
            except (online.NotThere, Refused, OSError) as exc:
                got, why = None, str(exc)

            def end():
                self.busy = False
                if self.winfo_exists():
                    self.lbl.configure(text=why) if why else done(got)
            self.app.q.put(("callback", end))
        threading.Thread(target=run, daemon=True).start()

    def _found(self, got: tuple):
        import gui
        new, said = got
        if not new or order(new["version"]) <= order(gui.VERSION):
            tell(self.app, "")
            self.lbl.configure(text=f"Version {gui.VERSION} ist die neueste." if new else "Es ist noch keine Version als Paket veröffentlicht.")
            return
        self.new = new
        self.lbl.configure(text=f"Version {new['version']} ist da, du hast {gui.VERSION}. Zu laden sind {num(new['size'] / 1_048_576, 0)} MB.")
        self.btn.configure(state="normal")
        tell(self.app, new["version"])
        if said:
            self.box.configure(state="normal")
            self.app._set_text(self.box, "\n\n".join(f"{v}\n" + "\n".join("•  " + x for x in lines) for v, lines in said))
            self.box.configure(state="disabled")
            self.box.master.pack(fill="both", expand=True, pady=(8, 0), before=self.under)
        else:
            self.lbl.configure(text=self.lbl.cget("text") + " " + tr("Was neu ist, ließ sich nicht laden."))

    def go(self):
        if self.busy or not self.new:
            return
        if self.app.working:
            self.lbl.configure(text="Gerade läuft noch etwas. Einspielen geht danach.")
            return
        self.btn.configure(state="disabled")
        self.lbl.configure(text="Lade die neue Version …")
        self.app.keep_case()
        self.app.save_cfg()
        say = lambda text: self.app.q.put(("callback", lambda: self.winfo_exists() and self.lbl.configure(text=text)))

        def job():
            plan, files = look(load(self.new, self.read))
            if plan.get("version") != self.new["version"]:
                raise Refused("Das ist kein Paket von A.R.G.U.S.")
            return put(self.folder, plan, files, say)
        self._work(job, self._done)

    def _done(self, kept: Path):
        self.destroy()
        self.app.var_info.set(tr(f"Neue Version eingespielt. Der alte Stand liegt in {kept.name}."))
        self.app.start_again()


# --------------------------------------------------------------------------
# Einmal am Tag nachsehen, nur mit einem Ja
# --------------------------------------------------------------------------

def tell(app, version: str) -> None:
    """Kleiner Hinweis oben im Fenster. Leer = es gibt keine neuere."""
    if app.cfg.get("news_found", "") != version:
        app.set_option("news_found", version)
    app.show_newer(version)


def started(app, read=online.read, folder: Path = HERE, today: str = "") -> None:
    """Nach dem Start aufrufen. Ohne Paket und ohne Ja geht hier nichts ins Netz."""
    import gui
    if packed(folder) is None:
        return
    cfg = app.cfg
    if cfg.get("news_daily") not in (True, False):
        starts = cfg.get("news_starts") if isinstance(cfg.get("news_starts"), int) else 0
        if cfg.get("choose_level"):                          # die drei Karten stehen da, das zählt noch nicht als Start
            return
        app.set_option("news_starts", starts + 1)
        if starts < 1:
            return
        app.set_option("news_daily", messagebox.askyesno("Neue Versionen", ASK, parent=app))
    found = cfg.get("news_found")
    if isinstance(found, str) and found and order(found) > order(gui.VERSION):
        app.show_newer(found)                                # schon gefunden: auch ohne neue Anfrage zeigen
    today = today or time.strftime("%Y-%m-%d")
    if cfg.get("news_daily") is not True or cfg.get("news_day") == today:
        return
    app.set_option("news_day", today)                        # vorher gemerkt: auch eine misslungene Anfrage zählt

    def work():
        try:
            new = latest(read)
        except online.NotThere:                              # ohne Internet: morgen wieder, ohne ein Wort
            return
        if new and order(new["version"]) > order(gui.VERSION):
            app.q.put(("callback", lambda: tell(app, new["version"])))
    threading.Thread(target=work, name="news", daemon=True).start()


def show(app) -> Window:
    win = getattr(app, "_newversion", None)
    if win and win.winfo_exists():
        win.lift()
        return win
    win = app._newversion = Window(app)
    return win
