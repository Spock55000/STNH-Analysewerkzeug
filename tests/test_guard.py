"""
Wächter: Jede Stelle, die ein Programm startet, ins Netz geht, etwas löscht, verschiebt oder überschreibt, steht hier mit Begründung.
Kommt eine neue dazu, wird der Test rot. Dann bitte prüfen (Fragen in SICHERHEIT.md) und mit einem Satz eintragen. Fällt eine weg, die Zeile löschen.

Start: python -m unittest discover tests
"""
import ast
import io
import json
import re
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(Path(__file__).resolve().parent)]

import bugsearch  # noqa: E402
import casefiles  # noqa: E402
import guard  # noqa: E402
import pasted  # noqa: E402
import pullcase  # noqa: E402
import testmod  # noqa: E402
import winhelp  # noqa: E402

START, NET, GONE, CODE, OVER = "startet", "Netz", "löscht oder verschiebt", "führt Text aus", "schreibt"

PLACES = {
    # Programme
    "bluescreen.events": (START, "wevtutil von Windows, fester Aufruf, fragt nur ab"),
    "brand.shortcut": (START, "powershell mit festem Text, Pfade gehen als Umgebungsvariablen mit"),
    "guard._told": (START, "claude --help, ohne Anfrage"),
    "gui.stellaris_running": (START, "tasklist von Windows, fester Aufruf"),
    "gui.App._start_ollama": (START, "nur die Ollama-App aus ihrem festen Ordner oder „ollama serve“"),
    "codexcli._run": (START, "codex.exe mit vollem Pfad: Version der Schalter, Stand der Anmeldung und die Probe der Sandbox, nie eine Anfrage"),
    "gui.App._run_codex": (START, "codex.exe mit den Grenzen aus codexcli.args, der Text geht über stdin, nie als Teil des Befehls"),
    "gui.App._run_claude": (START, "Claude Code mit den Grenzen aus guard.claude, der Text geht über stdin, nie als Teil des Befehls"),
    "suggest.Window.to_form": (START, "feste Adresse: das Formular des Berichte-Repos, auf Klick. Der Text liegt nur in der Zwischenablage"),
    "standfolder.Place.open": (START, "öffnet den Ordner mit den gesicherten Stellaris-Ständen"),
    "standfolder.Place.move.end": (GONE, "Papierkorb: eigene Stände im alten Ordner, erst wenn jede Kopie geprüft ist"),
    "standfolder.copy": (GONE, "gibt der geprüften Kopie ihren Namen. Geht etwas schief, verschwinden nur die eben angelegten Kopien"),
    "troublewin.Window.browser": (START, "feste Adresse: ein neues Issue im Repo des Werkzeugs (trouble.ISSUE) mit Titel und einem festen Satz, nach einer Rückfrage. Der Bericht steht nicht in der Adresse"),
    "troublewin.Window._sent": (START, "der eben angelegte Bericht, feste Adresse mit einer Zahl"),
    "vanilla.Stands.save": (GONE, "eigene Zwischendatei im Ordner für gesicherte Stände, erst vollständig geschrieben"),
    "vanilla.Window.drop": (GONE, "Papierkorb, nach Rückfrage, ein eigener gesicherter Stand"),
    "timeline.keep": (GONE, "eigene Zwischendatei mit den Funden aus den Spielständen, erst vollständig geschrieben"),
    "vanillafix.Book.keep": (GONE, "eigene Zwischendatei mit den Funden des Vergleichs, erst vollständig geschrieben"),
    "verdicts.Book.save": (GONE, "eigene Zwischendatei der Urteile zu Funden, erst vollständig geschrieben"),
    "versions._git": (START, "git, nur log, mit den Schaltern aus guard.GIT"),
    "winhelp.clipboard_image": (START, "powershell mit festem Text, der Pfad geht als Umgebungsvariable mit"),
    "pool.Window.new_plan": (START, "feste Adresse: die Seite „Neuer Testplan“ des Berichte-Repos, auf Klick"),
    "winhelp.open_in_discord": (START, "discord://, der Link ist vorher geprüft (cases.DISCORD_LINK, nur Ziffern)"),
    "depspage.DepsPage.export": (START, "öffnet den eigenen Debug-Ordner"),
    "depspage.DepsPage.wiki": (START, "feste Adresse des STNH-Wikis, dahinter die Event-ID"),
    "attach.Cli._run": (START, "GitHub CLI mit vollem Pfad, Aufruf als Liste: nur „issue comment“ im Berichte-Repo mit eigenen Bildern. Der Zugang steht in der Umgebung, nie in der Befehlszeile"),
    "attach.Window.__init__": (START, "feste Seite files.html, auf Klick"),
    "attach.Window.report": (START, "der eigene Bericht im Berichte-Repo, feste Adresse mit einer Zahl, auf Klick"),
    "attach.view": (START, "zeigt ein eigenes Bild (nur .png, .jpg, .gif auf diesem PC), auf Klick"),
    "attach.clean_save": (GONE, "eigene Zwischendateien neben der bereinigten Kopie, das Original wird nur gelesen"),
    "cleansave.copy": (GONE, "eigene Zwischendatei neben der bereinigten Kopie, das Original wird nur gelesen"),
    "cleansave.text": (GONE, "„rename“ heißt hier nur die eigene Funktion: Sie ersetzt Spielernamen im Speicher, keine Datei"),
    "cleansave._nobody": (GONE, "dieselbe Funktion, nur zum Nachsehen"),
    "pages.ReportPage._not_clean": (START, "feste Seite files.html, nach einer Rückfrage"),
    "attach.gather.fits": (GONE, "eigene Kopie im neuen Ordner, die für GitHub zu groß ist"),
    "tellrepo.Window.form": (START, "feste Adresse: das Formular im Berichte-Repo, dahinter nur der Titel, auf Klick"),
    "tellrepo.Window.send.job": (GONE, "eigene Kopien der Bilder im neuen Ordner, wenn sie schon angehängt sind"),
    "followup.Out._gather.done": (START, "der eigene Bericht im Berichte-Repo, feste Adresse mit einer Zahl, nach dem eigenen Kommentar mit Anhängen"),
    "gui.App.open_debug": (START, "öffnet den eigenen Debug-Ordner"),
    "gui.App.copy_prompt": (START, "öffnet den eigenen Ordner mit den Prompts"),
    "logwin.Trace.open_folder": (START, "öffnet den eigenen Debug-Ordner"),
    "postlink.report": (START, "ein Bericht oder Testplan: die Seite des Berichte-Repos oder GitHub, feste Adresse mit einer Zahl, auf Klick"),
    "pages.ReportPage.show_post": (START, "nur Adressen, die DISCORD_LINK oder REPORT_LINK ganz erfüllen"),
    "pages.ReportPage._open": (START, "öffnet den eigenen Paket-Ordner"),
    "editors.run": (START, "der Editor, den der Tester unter ⚙ Einstellungen gewählt hat: nur eine vorhandene .exe auf diesem PC, Aufruf als Liste, Datei nur aus der Testmod"),
    "pages.TestmodPage._open": (START, "Datei der Testmod, aber nur Text und Bilder (guard.is_text), sonst ihr Ordner"),
    "scriptfile.Drafts.drop": (GONE, "eigener Entwurf des Editors, nach dem Speichern oder nach einer Rückfrage"),
    "scriptfile.Drafts.keep": (GONE, "eigener Entwurf des Editors, erst vollständig geschrieben"),
    "scriptfile.write": (GONE, "Datei der Testmod (TestMod.own), erst vollständig geschrieben, davor eine Sicherung"),
    "settings.Settings._cloud": (START, "feste Seiten des Anbieters: Schlüssel, Preise, Bedingungen (cloud.PROVIDERS)"),
    "signwin.Signing.sign_code": (START, "feste Seite von GitHub zum Eingeben des Codes"),
    "tellrepo.Window._sent": (START, "der eben angelegte Bericht, feste Adresse mit einer Zahl"),
    "tellrepo.Window.still": (START, "derselbe Bericht und die feste Seite files.html, je auf Klick"),
    "guide.show.go": (START, "feste Seite: die Anleitung zur Stufe, auf der Webseite dieses Repos oder als Datei in diesem Repo, auf Klick"),
    "wrongtext.Window.browser": (START, "feste Adresse: ein neues Issue im Repo des Werkzeugs (trouble.ISSUE), nur auf Klick. Der Bericht steht nicht in der Adresse, man fügt ihn selbst ein"),
    "newversion._Github": (NET, "Weiterleitung nur zu den festen Adressen, von denen GitHub Dateien ausliefert"),
    "newversion.put": (GONE, "nur Dateien des Werkzeugs im Paket, nie eigene (OWN), erst nach einer Sicherung. Sonst nur der eigene Zwischenordner _neu"),
    "movedwin.keep": (GONE, "nur die eigene, halb fertige Sicherung, die es eben erst angelegt hat"),
    "newversion._back": (GONE, "nur Dateien, die das Einspielen eben erst angelegt hat"),
    "package.tool": (START, "git archive im eigenen Ordner, nur beim Bauen des Pakets von Hand oder auf GitHub"),
    "package.python": (NET, "nur beim Bauen des Pakets: feste Adresse bei python.org mit fester Prüfsumme"),
    "zoom.again": (START, "das Werkzeug selbst: dasselbe Python, dieselbe Datei neben dem Programm, keine weiteren Angaben"),
    # Netz
    "backups.remove": (GONE, "alte Sicherungen mit genau dem Namen, den newversion.put vergibt, nur ausgewählte, nie die neueste, nur in den Papierkorb"),
    "beginner.BeginnerPage.__init__": (START, "feste Einladung zum Discord-Server der Mod (report.INVITE) und ihre feste Seite im Steam-Workshop, je auf Klick"),
    "bench.ask_json": (NET, "Ollama, Adresse aus den eigenen Einstellungen"),
    "cloud.connect": (NET, "KI im Internet, nur die festen Adressen aus cloud.PROVIDERS, verschlüsselt, ohne Weiterleitung. Gefragt wird vorher (costs.py)"),
    "checkup.tags": (NET, "Ollama, nur die Liste der Modelle"),
    "gui.ollama_models": (NET, "Ollama"),
    "gui.ollama_abilities": (NET, "Ollama"),
    "gui.App._ollama_unload": (NET, "Ollama"),
    "gui.App._run_ollama_vision": (NET, "Ollama"),
    "gui.App._ollama_gpu_share": (NET, "Ollama"),
    "gui.App._ollama_turn": (NET, "Ollama"),
    "english.ask": (NET, "Ollama"),
    "online._Stay": (NET, "lässt keine Weiterleitung auf eine fremde Seite zu"),
    "online._StayRaw": (NET, "lässt keine Weiterleitung auf eine fremde Seite zu"),
    "online._StayApi": (NET, "folgt keiner Weiterleitung"),
    "online.issue_code": (NET, "fragt GitHub ohne Anmeldung, ob es einen eigenen Bericht noch gibt. Feste Adresse mit einer Zahl, nur wenn er in der Liste fehlt, vom Inhalt wird nichts benutzt"),
    "online.read": (NET, "liest von der Seite des Berichte-Repos, nur auf Klick, begrenzt"),
    "pullcase._OnlyGithub": (NET, "lässt keine Weiterleitung auf eine fremde Seite zu"),
    "pullcase.measure": (NET, "fragt die Größe eines Anhangs bei GitHub, Adressen vorher geprüft (pullcase.SAFE)"),
    "signin._Never": (NET, "folgt keiner Weiterleitung, sonst ginge der Zugang mit"),
    "signin.send": (NET, "Anmeldung bei GitHub und Anfragen an die beiden Repos von Spock (signin.OURS), nur auf Klick (signin.Account.ask prüft die Adresse). Geändert wird dort nur der eigene Kommentar im Testpool (pool.own)"),
    # Löschen und Verschieben
    "activity.Log._write": (GONE, "alte eigene Protokolle in debug/_laeufe"),
    "bench.Run.save": (GONE, "ersetzt das eigene Ergebnis, erst vollständig geschrieben"),
    "casefiles._share": (GONE, "eigener Eintrag im Fallordner, gleicher Inhalt geprüft"),
    "casefiles.CaseFiles.sync": (GONE, "Kopien entfernter Anhänge im Fallordner, nie die Vorlage"),
    "casefiles.CaseFiles._copy": (GONE, "eigene Zwischendatei im Fallordner"),
    "casefiles.CaseFiles.unpack": (GONE, "eigene, unvollständig entpackte Datei"),
    "casefiles.CaseFiles.tidy": (GONE, "nur *_gamestate.txt im Fallordner"),
    "caseflow.at": (GONE, "ersetzt den eigenen Fall durch seinen gesicherten Stand"),
    "caseflow.write": (GONE, "ersetzt den Fall, erst vollständig geschrieben"),
    "cases.write_fields": (GONE, "ersetzt den Fall, erst vollständig geschrieben"),
    "analyzerview.show": (START, "die eben selbst gebaute Seite in spiellogs/_ansicht im Browser, auf Klick"),
    "gamelogs.Store._alone": (GONE, "nur das eigene Zeichen „verzeichnis.sperre“ in spiellogs"),
    "gamelogs.Store._write": (GONE, "ersetzt das eigene Verzeichnis, erst vollständig geschrieben"),
    "gamelogs.Store.move": (GONE, "eine eigene Kopie in einen anderen Ordner von spiellogs, nie über eine vorhandene"),
    "gamelogs.Store.put": (GONE, "eigene Kopie in spiellogs, erst vollständig gepackt. Die Logs des Spiels werden nur gelesen"),
    "logpanel.Panel.fewer": (GONE, "nur die eigenen Kopien in spielstaende, nach einer Rückfrage in den Papierkorb"),
    "savekeeper.Keeper._alone": (GONE, "nur das eigene Zeichen „kopie.sperre“ in spielstaende"),
    "savekeeper.Keeper._copy": (GONE, "eigene Kopie in spielstaende, erst vollständig geschrieben. Die Spielstände des Spiels werden nur gelesen"),
    "logpanel.Panel.less": (GONE, "nur gesicherte Logs in spiellogs, nach einer Rückfrage in den Papierkorb"),
    "logpanel.Panel.open": (START, "öffnet den eigenen Ordner spiellogs"),
    "logpanel.Panel.replace": (GONE, "alte Verknüpfungen auf logsicherung.ps1 oder save_gamelog.ps1 im Autostart, nach einer Rückfrage in den Papierkorb"),
    "logpanel.Panel.start": (START, "der eigene Helfer logkeeper.py, nur nach einem Ja, Aufruf als Liste"),
    "measure.Book.keep": (GONE, "ersetzt die eigenen Ergebnisse der Messläufe, erst vollständig geschrieben"),
    "practice.Room.close": (GONE, "nur der eigene Übungsordner im Zwischenspeicher von Windows, eben erst angelegt"),
    "crash._running": (GONE, "benennt die eigene Laufdatei kurz um und wieder zurück"),
    "crash.Run.leftovers": (GONE, "eigene Laufdateien in debug"),
    "crash.Run.stop": (GONE, "die eigene Laufdatei"),
    "debugclean.remove": (GONE, "Papierkorb, nach Rückfrage, nur direkt in debug und nie eine Verknüpfung"),
    "gamecrash.pack": (GONE, "eigene Zwischendatei"),
    "gui.App._clear_crash_logs": (GONE, "Papierkorb, nach Rückfrage, eigene Protokolle"),
    "gui.App.open_case_file": (GONE, "Fall aus dem Archiv zurück"),
    "gui.App.to_archive": (GONE, "Fall ins Archiv"),
    "gui.App.delete_cases": (GONE, "Papierkorb, nach Rückfrage mit allen Titeln"),
    "gui.App.discard_case": (GONE, "Papierkorb, nach Rückfrage"),
    "journal.Journal.case_dir": (GONE, "gibt dem eigenen Debug-Ordner seinen Titel"),
    "reposync.Store.save": (GONE, "ersetzt den eigenen Stand, erst vollständig geschrieben"),
    "rulelab.Store.save": (GONE, "ersetzt den eigenen Stand, erst vollständig geschrieben"),
    "setupwin.pull": (NET, "lädt ein Modell über das eingestellte Ollama, nur auf Klick. Der Name stammt aus einer festen Liste"),
    "setupwin.Window._open": (START, "feste Seiten von Ollama und Anthropic (setupwin.OLLAMA, CLAUDE), auf Klick"),
    "suggest.write": (GONE, "ersetzt den Vorschlag, erst vollständig geschrieben"),
    "suggest.move": (GONE, "Vorschlag ins Archiv oder zurück"),
    "sweep.State.save": (GONE, "ersetzt den eigenen Stand, erst vollständig geschrieben"),
    "textdrafts.Store.save": (GONE, "ersetzt die eigenen angefangenen Korrekturen, erst vollständig geschrieben"),
    "testmod.TestMod.remove_file": (GONE, "verschiebt eine Datei der Testmod ins Archiv, bleibt im Ordner (TestMod.place)"),
    "planlists.Panel.open_folder": (START, "der eigene Ordner „testplaene“ im Explorer, auf Klick"),
    "testplan.Plan.__init__": (GONE, "legt einen unlesbaren Testplan zur Seite"),
    "winhelp.recycle": (GONE, "der Papierkorb selbst, nie endgültig, nie eine Verknüpfung"),
}

# Schreiben und Überschreiben
WRITES = {
    "activity.Log._write": "hängt an das eigene Protokoll in debug/_laeufe an",
    "attach.clean_save": "bereinigte Kopie eines Spielstands im neuen eigenen Ordner",
    "cleansave.copy": "bereinigte Kopie eines Spielstands im neuen eigenen Ordner",
    "cleansave.several": "Kopien von Bildern unter neutralem Namen im neuen eigenen Ordner",
    "cleansave.text": "in die eben angelegte *_gamestate.txt im Fallordner (casefiles.unpack), ohne Spielernamen",
    "attach.gather": "immer ein neuer eigener Ordner",
    "auditpage.AuditPage.export": "Datei, die man im Speichern-Fenster von Windows selbst wählt",
    "bench.Run.save": "eigene Zwischendatei, ersetzt erst danach das Ergebnis",
    "benchcases.main": "nur von Hand in der Eingabeaufforderung, Prüfsummen in den mitgelieferten Fällen",
    "benchreport.save": "Datei, die man im Speichern-Fenster selbst wählt, daneben dieselbe als .md",
    "benchreport.take": "eigener Ordner, der Name ist eine Prüfsumme, nie ein Name aus der fremden Datei",
    "casefiles.CaseFiles.sync": "Liste der Kopien im Fallordner",
    "casefiles.CaseFiles._copy": "eigene Zwischendatei im Fallordner, die Vorlage wird nur gelesen",
    "casefiles.CaseFiles.unpack": "*_gamestate.txt im Fallordner, mit Obergrenze (guard.LARGE)",
    "caseflow.write": "eigene Zwischendatei. Hält ein anderes Programm den Fall offen, wird er direkt geschrieben",
    "cases.clean_file": "nur Kopien im fertigen Paket, nie das Original",
    "cases.write_fields": "eigene Zwischendatei neben dem Fall",
    "crash._append": "hängt an ein eigenes Absturzprotokoll an",
    "crash.Run.start": "die eigene Laufdatei",
    "codexcli.proof": "zwei Probedateien in einem eigenen, eben angelegten Temp-Ordner, der danach verschwindet",
    "deps.write_csv": "Datei, die man im Speichern-Fenster selbst wählt oder im eigenen Debug-Ordner",
    "errorlog.Stands.put": "eigener Stand der Log-Fehler je Version, Neues kommt zum Alten dazu",
    "gamecrash.pack": "eigene Zwischendatei für das Zip mit dem Absturz",
    "gui.save_config": "die eigenen Einstellungen",
    "gui.App.export_csv": "Datei, die man im Speichern-Fenster selbst wählt",
    "gui.App.loc_to_report": "neue Datei mit Uhrzeit im eigenen Ordner für Anhänge",
    "gui.App.copy_prompt": "neue Datei mit Uhrzeit im eigenen Ordner für Prompts",
    "ingame.Seen.update": "eigener Merkzettel, welche Namen in Spielständen vorkamen",
    "journal.Journal._save_rounds": "eigenes Protokoll des Falls in debug",
    "journal.Journal.log": "eigenes Protokoll des Falls in debug, jede Datei mit neuer Nummer",
    "journal.Journal.status": "hängt an das eigene Protokoll an",
    "journal.Journal.error": "hängt an das eigene Fehlerprotokoll an",
    "langgaps.write": "Datei, die man im Speichern-Fenster selbst wählt, oder ein Anhang im eigenen Ordner",
    "newversion.put": "neue Dateien des Werkzeugs, erst in den Zwischenordner _neu, dazu die Sicherung in einem neuen Ordner",
    "movedwin.keep": "einmalige Sicherung vor Version 2, in einem neuen Ordner _sicherung_…",
    "newversion._back": "legt nach einem Fehler die gesicherten Dateien des Werkzeugs zurück",
    "gui.load_config": "Kopie der eigenen Einstellungen, einmal, bevor aus je einem Ordner die Liste der Fassungen wird",
    "guidesite.Site.build": "nur beim Bauen der Webseite, im genannten Zielordner",
    "package.main": "Text zur Veröffentlichung im selben Zielordner",
    "package.pack": "nur beim Bauen: Paket und Prüfsumme im genannten Zielordner",
    "pages.NewsPage._done": "Vergleich zweier Mod-Versionen im eigenen Debug-Ordner",
    "planlists.bring": "Kopie einer Testliste im eigenen Ordner „testplaene“. Eine andere Datei gleichen Namens bleibt oder kommt vorher nach „_alt“",
    "analyzerview.build": "eigene Seite und Logs in spiellogs/_ansicht, wird jedes Mal ersetzt",
    "gamelogs.Store._alone": "leeres Zeichen im eigenen Ordner, damit Werkzeug und Helfer nicht zugleich schreiben",
    "gamelogs.Store._write": "eigenes Verzeichnis der gesicherten Spiel-Logs",
    "savekeeper.Keeper._alone": "leeres Zeichen im eigenen Ordner, damit Werkzeug und Helfer nicht zugleich kopieren",
    "savekeeper.Keeper._copy": "Kopie eines Spielstands im eigenen Ordner spielstaende, mit seiner Zeit im Namen",
    "measure.Book.keep": "eigene Ergebnisse der Messläufe in spiellogs",
    "practice.build.case": "erfundener Fall im eigenen Übungsordner",
    "pullcase.load": "Anhang im eigenen Ordner, eine andere Datei gleichen Namens bleibt",
    "report.make_package": "immer ein neuer eigener Ordner",
    "reposync.Store.save": "eigene Zwischendatei, ersetzt erst danach den Stand",
    "rulelab.Store.save": "eigene Zwischendatei, ersetzt erst danach den Stand",
    "scanner": "nur von Hand in der Eingabeaufforderung, der Name steht im Aufruf",
    "scriptfile.Drafts.keep": "eigener Entwurf des Editors, Ordner testmod_entwuerfe, der Name ist eine Prüfsumme",
    "scriptfile.backup": "Sicherung im eigenen Ordner testmod_archiv, vor dem ersten Speichern",
    "scriptfile.write": "nur eine Datei der Testmod, geprüft mit TestMod.own bei jedem Speichern",
    "similar.create": "neuer Fall mit eigener Kennung",
    "timeline.keep": "eigene Zwischendatei, ersetzt erst danach die Funde des letzten Laufs",
    "standfolder.copy": "Kopie eines eigenen Stands im gewählten Ordner, eine andere Datei gleichen Namens bleibt",
    "suggest.write": "eigene Zwischendatei neben dem Vorschlag",
    "sweep.State.save": "eigene Zwischendatei, ersetzt erst danach den Stand",
    "sweep.create": "neuer Fall mit eigener Kennung",
    "testplan.Plan.save": "Kopie des Testplans von früher, bevor er zum ersten Mal in Listen aufgeteilt wird",
    "textdrafts.Store.save": "eigene Zwischendatei, ersetzt erst danach die angefangenen Korrekturen",
    "tables.Table.save_csv": "Datei, die man im Speichern-Fenster selbst wählt",
    "testmod.TestMod.setup": "Beschreibung der eigenen Testmod",
    "testmod.TestMod._save": "Liste der eigenen Testmod",
    "testmod.TestMod.add_file": "Kopie in die eigene Testmod, Vorhandenes bleibt, der Pfad liegt sicher in der Mod",
    "testmod.TestMod.set_loc": "Texte der eigenen Testmod",
    "testmod.TestMod.remove_loc": "Texte der eigenen Testmod",
    "textpage.TextPage._write_files": "neue Datei mit Uhrzeit im eigenen Ordner für Anhänge",
    "trouble.emergency": "eigene Datei debug/startfehler.md, wenn das Werkzeug nicht startet",
    "troublewin.Window.save": "Datei, die man im Speichern-Fenster selbst wählt",
    "vanilla.Stands.save": "eigene Zwischendatei im Ordner für gesicherte Stände",
    "vanillafix.Book.keep": "eigene Zwischendatei, ersetzt erst danach die Funde der letzten Vergleiche. Aus dem Grundspiel nur Namen, nie Code",
    "verdicts.Book.save": "Urteile zu Funden, nur im Ordner grosspruefung",
}

PROGRAMS = {"subprocess": {"run", "Popen", "call", "check_call", "check_output", "getoutput", "getstatusoutput"}, "os": {"system", "popen", "startfile", "execv", "execve", "execl", "spawnv", "spawnl", "posix_spawn"}, "webbrowser": {"open", "open_new", "open_new_tab", "get"}}
ONLINE = {"urlopen", "urlretrieve", "build_opener", "OpenerDirector", "HTTPConnection", "HTTPSConnection", "create_connection", "socket", "SMTP", "FTP", "HTTPRedirectHandler"}
WINDOWS = {"ShellExecuteW": START, "ShellExecuteExW": START, "CreateProcessW": START, "WinExec": START, "SHFileOperationW": GONE, "DeleteFileW": GONE}


def written(node, name: str) -> bool:
    """Öffnet dieser Aufruf etwas zum Schreiben? Steht der Modus nicht als Text da, zählt es sicherheitshalber mit."""
    at = 1 if name in ("open", "io.open", "os.fdopen", "zipfile.ZipFile", "tarfile.open") else 0
    mode = next((k.value for k in node.keywords if k.arg == "mode"), node.args[at] if len(node.args) > at else None)
    if isinstance(mode, ast.Constant):
        return isinstance(mode.value, str) and re.fullmatch(r"[rwaxbtU+]+", mode.value) is not None and bool(set(mode.value) & set("wax+"))
    return at == 1 and mode is not None


def full(n) -> str:
    return n.id if isinstance(n, ast.Name) else f"{full(n.value)}.{n.attr}" if isinstance(n, ast.Attribute) else "?"


def kinds(node) -> set[str]:
    """Was dieser eine Knoten tut."""
    out = set()
    if isinstance(node, ast.Attribute):                      # schon der Name zählt, auch ohne direkten Aufruf
        base, last = full(node).split(".")[0], node.attr
        if last in PROGRAMS.get(base, ()):
            out.add(START)
        if last in ONLINE and base in ("urllib", "http", "socket", "smtplib", "ftplib"):
            out.add(NET)
        if last in WINDOWS:
            out.add(WINDOWS[last])
    if isinstance(node, ast.ImportFrom) and node.module in (*PROGRAMS, "urllib.request", "http.client", "socket", "shutil", "pickle", "marshal"):
        out.add(CODE)                                        # so eingebunden sähe der Wächter die Aufrufe nicht
    if isinstance(node, ast.Import) and any(a.name in ("pickle", "marshal", "shelve") or a.asname and a.name.split(".")[0] in PROGRAMS for a in node.names):
        out.add(CODE)
    if isinstance(node, ast.Call):
        name = full(node.func)
        base, last = name.split(".")[0], name.split(".")[-1]
        if name in ("eval", "exec", "__import__", "compile"):
            out.add(CODE)
        if any(k.arg == "shell" for k in node.keywords):
            out.add(CODE)
        if last in ("unlink", "rmdir", "rmtree", "removedirs", "rename", "renames", "recycle") or name in ("os.remove", "os.replace", "shutil.move") or last == "replace" and len(node.args) == 1 and not node.keywords and base != "dataclasses":
            out.add(GONE)
        if last in ("write_text", "write_bytes", "copy", "copy2", "copyfile", "copytree", "copyfileobj", "touch") and (base == "shutil" or last in ("write_text", "write_bytes", "touch")) or last in ("open", "ZipFile", "fdopen") and written(node, name) or name == "os.open":
            out.add(OVER)
    return out


def found(source: str, module: str) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}

    def walk(node, where):
        for c in ast.iter_child_nodes(node):
            for k in kinds(c):
                out.setdefault(".".join([module, *where]), set()).add(k)
            walk(c, [*where, c.name] if isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) else where)
    walk(ast.parse(source), [])
    return out


class Watch(unittest.TestCase):
    maxDiff = None

    def test_every_place_is_listed_with_a_reason(self):
        real = {}
        for f in (*ROOT.glob("*.py"), *ROOT.glob("*.pyw")):
            real |= found(f.read_text(encoding="utf-8"), f.stem)
        help_ = "Neue oder weggefallene Stelle: bitte prüfen und in %s nachtragen, siehe SICHERHEIT.md"
        self.assertEqual({k: sorted(v - {OVER}) for k, v in real.items() if v - {OVER}}, {k: [kind] for k, (kind, _) in PLACES.items()}, help_ % "PLACES")
        self.assertEqual(sorted(k for k, v in real.items() if OVER in v), sorted(WRITES), help_ % "WRITES")
        self.assertTrue(all(len(why) > 5 for why in (*(why for _, why in PLACES.values()), *WRITES.values())))

    def test_it_really_sees_them(self):
        for line, want in (("subprocess.run(x)", START), ("go = os.startfile", START), ("urllib.request.urlopen(x)", NET), ("(http.client.HTTPSConnection if a else b)(c)", NET), ("p.unlink()", GONE), ("shutil.rmtree(x)", GONE),
                           ("new.replace(old)", GONE), ("eval(x)", CODE), ("import pickle", CODE), ("from subprocess import run", CODE), ("f(x, shell=True)", CODE), ("dll.ShellExecuteW(1)", START), ("import subprocess as s", CODE),
                           ("p.write_text('x')", OVER), ("p.write_bytes(b'x')", OVER), ("open(p, 'w', encoding='utf-8')", OVER), ("p.open('ab')", OVER), ("open(p, mode='r+')", OVER), ("open(p, how)", OVER), ("shutil.copy2(a, b)", OVER), ("zipfile.ZipFile(p, 'w')", OVER)):
            self.assertEqual(found(f"def a():\n    {line}", "m"), {"m.a": {want}}, line)
        for line in ("text.replace('a', 'b')", "items.remove(3)", "open(p)", "p.open('rb')", "z.open('gamestate')", "items.copy()", "zipfile.ZipFile(p)", "dataclasses.replace(p)", "self.eval('x')"):
            self.assertEqual(found(line, "m"), {}, line)


class Limits(unittest.TestCase):
    def test_claude_only_reads(self):
        new = "--restricted x\n--strict-mcp-config\n--tools <tools...>\n--allowedTools\n--setting-sources"
        got = guard.claude(["claude"], True, new)
        self.assertEqual(got, ["--restricted", "--strict-mcp-config", "--tools", guard.READ, "--disallowedTools", guard.NEVER])
        self.assertEqual(guard.claude(["claude"], False, new)[-4:], ["--tools", "", "--disallowedTools", f"{guard.READ},{guard.NEVER}"])
        old = guard.claude(["claude"], True, "--allowedTools\n--disallowedTools")      # ältere Fassung: ohne unbekannte Schalter, Schreiben bleibt verboten
        self.assertEqual(old, ["--allowedTools", guard.READ, "--disallowedTools", guard.NEVER])
        self.assertEqual(guard.claude(["claude"], False, ""), ["--disallowedTools", f"{guard.READ},{guard.NEVER}"])
        for word in ("Bash", "Edit", "Write", "WebFetch"):
            self.assertIn(word, guard.NEVER.split(","))

    def test_help_is_asked_once(self):
        guard._help.clear()
        with mock.patch.object(guard.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "--restricted", "")) as run:
            guard.claude(["x"], True)
            guard.claude(["x"], True)
        self.assertEqual(run.call_count, 1)
        guard._help.clear()
        with mock.patch.object(guard.subprocess, "run", side_effect=OSError):
            self.assertIn("--disallowedTools", guard.claude(["x"], True))
        guard._help.clear()

    def test_folder_names_are_no_commands(self):
        dirs = ["C:/Spiele/Stellaris", "C:/A & B", ""]
        self.assertEqual(guard.folders(["cmd", "/c", "claude.cmd"], dirs), dirs[:1])
        self.assertEqual(guard.folders(["claude.exe"], dirs), dirs[:2])

    def test_never_looks_at_a_foreign_computer(self):
        far = (r"\\fremd\freigabe\bild.png", "//fremd/freigabe/bild.png", r"\\?\UNC\fremd\freigabe\x", r"\\.\pipe\x", r"\\fremd")
        real = Path.stat

        def stat(p, *a, **k):
            self.assertFalse(str(p).replace("/", "\\").startswith("\\\\"), f"nachgesehen: {p}")
            return real(p, *a, **k)
        with mock.patch.object(guard, "_shares", set()), mock.patch.object(Path, "is_file", lambda p: stat(p) and False), mock.patch.object(Path, "stat", stat), \
                tempfile.TemporaryDirectory() as d:
            for p in far:
                self.assertFalse(guard.near(p) or guard.there(p), p)
                self.assertFalse(casefiles.same(Path(p), Path("a")))
            self.assertEqual(casefiles.CaseFiles(Path(d)).sync("2026-01-01_000000", [Path(p) for p in far]), [])
        for p in ("C:/a/b.png", r"\\?\C:\a", "a/b", ""):
            self.assertTrue(guard.near(p), p)
        with mock.patch.object(guard, "_shares", set()):
            guard.trust(r"\\NAS\Spiele\Stellaris\save games", "C:/x", "", None)
            self.assertTrue(guard.near("//nas/spiele/anderes/x.sav"))
            self.assertFalse(guard.near("//nas/privat/x.sav"))

    def test_answers_of_an_ai_name_only_files_of_the_mod(self):
        said = "\n".join(f"DATEI: {f}" for f in ("common/a.txt", r"\\fremd\freigabe\b.txt", "//fremd/x/c.txt", "/etc/d.txt", "common/../../e.txt"))
        self.assertEqual(bugsearch.parse_suggestions(said)[1], ["common/a.txt"])

    def test_odd_pasted_text_never_stops_the_tool(self):
        began = time.monotonic()
        for text in (" " * 60000, "\n".join([" " * 300] * 200), "#" * 60000, "*" * 60000, "Ursache" + " " * 59000 + "x"):
            pasted.tidy(text + "x")
        self.assertLess(time.monotonic() - began, 5)

    @unittest.skipUnless(sys.platform == "win32", "nur Windows")
    def test_programs_of_windows_by_their_full_path(self):
        for name in ("tasklist.exe", "wevtutil.exe", "powershell.exe"):
            self.assertTrue(Path(guard.system(name)).is_file(), name)

    def test_no_endless_zip(self):
        raw = io.BytesIO()
        with zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("meta", b"0" * 5000)
        with zipfile.ZipFile(raw) as z:
            self.assertEqual(len(guard.member(z, "meta", 5000)), 5000)
            with self.assertRaises(KeyError):
                guard.member(z, "meta", 4999)

    def test_unpacked_save_has_a_limit(self):
        with tempfile.TemporaryDirectory() as d:
            save = Path(d) / "a.sav"
            with zipfile.ZipFile(save, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("gamestate", b"0" * 5000)
            files = casefiles.CaseFiles(Path(d) / "faelle")
            files.sync("2026-01-01_000000", [save])
            with mock.patch.object(guard, "LARGE", 100):
                self.assertEqual(files.unpack("2026-01-01_000000"), [])
            self.assertEqual(len(files.unpack("2026-01-01_000000")), 1)

    def test_testmod_stays_in_its_folder(self):
        tm = testmod.TestMod.__new__(testmod.TestMod)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(tm.place(Path(d), "common/a.txt"), (Path(d) / "common" / "a.txt").resolve())
            for bad in ("../a.txt", "common/../../a.txt", str(Path(d).parent / "x.txt")):
                with self.assertRaises(ValueError):
                    tm.place(Path(d), bad)

    def test_only_text_and_pictures_are_opened(self):
        self.assertEqual([guard.is_text(Path(x)) for x in ("a.txt", "b.GUI", "c.dds", "d.exe", "e.bat", "f.lnk", "g", "h.txt.cmd")], [True] * 3 + [False] * 5)

    def test_attachment_never_replaces_another_file(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.txt").write_bytes(b"meins")
            with mock.patch.object(pullcase.online, "read", lambda *a: b"neu"):
                part = pullcase.Part("a.txt", "https://x", False)
                self.assertEqual(pullcase.load([part], Path(d))[0], [Path(d) / "a_2.txt"])
                self.assertEqual(pullcase.load([part], Path(d))[0], [Path(d) / "a_2.txt"])      # dieselbe noch einmal: nichts Neues
            self.assertEqual((Path(d) / "a.txt").read_bytes(), b"meins")

    @unittest.skipUnless(sys.platform == "win32", "nur Windows")
    def test_links_are_never_recycled(self):
        with tempfile.TemporaryDirectory() as d:
            real, link = Path(d) / "echt", Path(d) / "verweis"
            real.mkdir()
            (real / "x.txt").write_text(json.dumps(1), encoding="utf-8")
            import _winapi
            _winapi.CreateJunction(str(real), str(link))
            self.assertFalse(winhelp.recycle([link]))
            self.assertTrue(link.is_junction() and (real / "x.txt").is_file())


if __name__ == "__main__":
    unittest.main()
