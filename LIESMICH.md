# STNH Werkzeug – Lokalisierung & Fehlersuche

> Schritt-für-Schritt-Anleitung mit Versionsliste: **ANLEITUNG.md**. Diese Datei hier ist das ausführliche Nachschlagewerk.

Der Mod-Ordner wird **nur gelesen**, Fork bekommt also keine Änderungen zu sehen.
Start: Doppelklick auf `Starten.bat` (oder `gui.py` in PyCharm ausführen). Nur Python-Standardbibliothek.
**⚙ Einstellungen** oben rechts: Sprache, Farbe (Hell, Hellgrau, Grau, Schwarz, Dunkelblau, Sternentag, Sternennacht), Form (Klassisch, Eckig, Rund) und alle Ordner. Wird sofort gespeichert.

## Reiter „🔎 Fehlersuche“ – Spielfehler aus einer Beschreibung finden

0. Optional Screenshot: im Spiel **Win + Shift + S** → Bereich wählen → im Werkzeug
   **📋 Bild aus Zwischenablage**. Das lokale Bildmodell (`qwen3-vl:8b-instruct`) liest Event-ID,
   Titel, Text und Auffälligkeiten heraus und schreibt sie in die Beschreibung.
   Tipp: Debug-Modus im Spiel an (Konsole: `debugtooltip`), dann steht die Event-ID im Tooltip.
   Steht im Tooltip ein interner Schlüssel (z. B. `tr_might_5`, `building_…`), liest das Bildmodell ihn
   als „SCHLÜSSEL:“ mit. Man kann ihn auch einfach in die Beschreibung schreiben. Die Suche holt dann
   direkt die Definition, alle Texte und die Modifier-Texte dieses Objekts und prüft sie ohne KI.
1. Fehler beschreiben oder mit **Win + H** diktieren. Spielbegriffe so schreiben, wie sie im Spiel stehen
   (deutsch oder englisch), z. B. „Bioformen“, „Bio-Forms“.
2. **🔎 Im Mod suchen** – ohne KI, wenige Sekunden:
   Anzeigetext im Spiel → interner Schlüssel (z. B. *Bioformen* → `sr_crew_psionic_consensus`)
   → Stellen im Skript (z. B. `sr_crew` in `common/strategic_resources/STH_standard_resources.txt`)
   → Verweise darin (z. B. `deficit_modifier = sr_crew_deficit` in `common/static_modifiers`).
   Die Suchbegriffe stehen danach im Feld „Suchbegriffe“ und lassen sich anpassen (Komma-getrennt).
   **Auftrag an die KI** (optional): eine gezielte Frage, z. B. „Prüfe, ob die Technologien in der Option
   wirklich vergeben werden“. Geht in Suche, Analyse und Gegenprüfung, nicht in den Bugreport.
   Beim Diktieren geht auch eine Zeile in der Beschreibung, die mit „Auftrag:“ beginnt.
   **Lokale KI langsam?** Läuft Stellaris, belegt es Grafikspeicher; passt das Modell (≈ 18 GB plus Kontext)
   nicht mehr ganz in die 24 GB der 4090, rechnet der Prozessor mit – dann kommen nur noch wenige Zeichen
   pro Sekunde. Die Statuszeile zeigt nach jeder lokalen Analyse Token/s und den Anteil im Grafikspeicher.
   Abhilfe: Spiel beenden, Claude nehmen, oder in Ollama den Kontextspeicher verkleinern
   (Umgebungsvariablen `OLLAMA_FLASH_ATTENTION=1` und `OLLAMA_KV_CACHE_TYPE=q8_0`, dann Ollama neu starten).
3. **🖥 Lokal analysieren** – die lokale KI bekommt Beschreibung + gefundene Codeblöcke.
   **☁ Mit Claude analysieren** – Claude Code bekommt dasselbe und darf zusätzlich selbst in Mod und
   Vanilla suchen (nur lesend). Kostet Claude-Kontingent, findet aber mehr.
4. Reiter **Bugreport**: deutsche Zusammenfassung + englischer Discord-Text mit Kopierknopf.

Absicherung gegen falsche KI-Aussagen:
- **Gesicherter Befund** (ohne KI): Der gelesene Screenshot-Text wird mit dem Lokalisierungstext verglichen.
  Beispiel: „[LastKilledCountryName] in STH_borg.1007.desc erscheint im Spiel LEER“.
  Bei Objekten (Traditionen, Gebäude …) zusätzlich: `$schlüssel$`-Verweise ins Leere und
  Platzhaltertexte wie „Planet Administrators Unity Produces Mult“.
- **Spiel-Logs**: error.log, game.log und die Sicherungen aus `logs\backup` (Skript `save_gamelog.ps1`)
  werden nach Event-ID und Schlüsseln durchsucht.
- **Gegenprüfung**: Nach der Analyse prüft ein zweiter Durchgang (Prüfer: lokal oder Claude) die Aussagen
  gegen die Belege. Bei Einwänden wird überarbeitet, höchstens `review_rounds` Runden (Standard 2).
  Das Urteil (BESTÄTIGT / TEILWEISE / WIDERLEGT) steht oben im deutschen Bugreport.
  Für wichtige Meldungen Prüfer = Claude wählen: ein anderes Modell übersieht andere Dinge.

## Reiter „🌐 Lokalisierung“ – fehlende Texte finden

**▶ Scannen** (je nach Rechner etwa 10–40 s, ohne KI). Klick auf einen Eintrag zeigt Skriptzeile, EN/DE-Einträge und verwandte
Schlüssel. Mehrere Einträge markieren (Strg/Shift) ergibt einen Sammelbericht.

| Status | Bedeutung | Für Discord? |
|---|---|---|
| Fehlt EN + DE | Skript benutzt Schlüssel, kein Text vorhanden → roher Schlüssel im Spiel. Auch Modifier ohne Text (`mod_…`) | ja |
| Datei-Fehler | kaputte Zeile, fehlendes BOM, falscher Kopf … | ja |
| Schreibweise | Schlüssel nur mit anderer Groß-/Kleinschreibung vorhanden | prüfen |
| Verweis ins Leere | Text bindet `$schlüssel$` oder `$MOD_…$` ein, den es nicht gibt → Stelle bleibt im Spiel leer | ja |
| Platzhaltertext | Text ist ein automatisch gebildeter Modifier-Name („… Produces Mult“) | ja |
| Doppelt | Schlüssel steht in der Mod mehrfach mit verschiedenem Text | ja |
| Beschreibung fehlt | `_desc` fehlt; manchmal Absicht | im Spiel prüfen |
| DE fehlt | englischer Text vorhanden, deutscher Eintrag fehlt | Übersetzung |
| Unübersetzt | deutscher Eintrag = englischer Satz | Übersetzung |

Die Regeln sind an den Vanilla-Dateien geeicht. Einzelne Fehlalarme bleiben möglich
(z. B. versteckte `required_*`-Komponenten, Test-Events). Vor dem Melden im Spiel gegenprüfen.

## Einmalige Einrichtung

### Lokale KI (Ollama)
1. Ollama von ollama.com installieren. Modelle landen standardmäßig unter `C:\Users\<Name>\.ollama\models`
   (C: = Samsung 980 Pro, passt).
2. PowerShell öffnen: `ollama pull qwen3.8:27b` (empfohlen ab 24 GB Grafikspeicher; mit weniger ein kleineres Modell mit „tools“ wählen)
   und für Screenshots `ollama pull qwen3-vl:8b-instruct` (≈ 6 GB).
3. Test: `ollama run qwen3.8:27b "Sag Hallo"` – beenden mit `/bye`.
4. Im Werkzeug auf **↻** klicken → „● Ollama bereit“.

### Claude Code
Ohne Installation: **📋 Prompt kopieren** → Claude-App → Code → Ordner `newhorizons` → einfügen.
Für den Knopf **☁ Mit Claude analysieren** braucht das Werkzeug den Befehl `claude`
(Test in PowerShell: `claude --version`). Falls der fehlt:
1. PowerShell: `irm https://claude.ai/install.ps1 | iex`
   Meldet der Installer „not in your PATH“:
   `[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$env:USERPROFILE\.local\bin", "User")`
   und danach **alle** PowerShell-Fenster schließen.
2. **Neues** PowerShell-Fenster: `claude --version` → Versionsnummer erscheint.
3. Einmal `claude` starten und im Browser mit deinem Claude-Konto anmelden, dann `/exit`.
4. Im Werkzeug auf **↻** klicken → „● Claude Code“.

## Reiter „📝 Bugreport“ – fertiger Forumsbeitrag

Reihenfolge der Reiter = Ablauf: Fehlersuche/Lokalisierung → Testmod → Bugreport.
- Map: Auswahl 1400+ Map, 1400+ Map with borders, 3K Map – oder selbst eintragen.
- Zuständig: Liste der Entwickler oder „unknown“.
- Leere Felder zeigen einen grauen Hinweis, was hineingehört.
- **game.log-Auszug**: Zeilen aus game.log (und den Sicherungen), die die Event-ID des Falls enthalten, mit
  zwei Zeilen Umfeld, als `game_log_excerpt.txt` im Paket. Dort steht z. B., dass das Event kam und welche
  Option gewählt wurde. Das ganze game.log (oft > 20 MB) wird nicht angehängt.
- **Versionen**: Mod-Version und Savegame-Start-Version kommen aus dem .git-Ordner der Beta (die letzten 6).
  Fork muss dafür nicht offen sein; ein installiertes Git ist nicht nötig.
- **Ampel** über dem Beitrag: zeigt, was noch fehlt, und ob es schon einen Fall zum selben Event oder Schlüssel gibt.
- **Status des Falls** mit Link zum Beitrag: Entwurf, gemeldet, bestätigt, behoben, abgelehnt.
- **Privates**: Benutzernamen in Pfaden (`C:\Users\…`) werden in Text, Logs und CSV-Dateien des Pakets ersetzt.
- **▶ Schritt-Knopf**: kopiert der Reihe nach Suchwörter → Titel → Nachricht 1 → alle Anhänge (Strg + V in Discord)
  → weitere Nachrichten. Mit **⌨ Mit Taste F8** geht das, ohne Discord zu verlassen. Vor jeder weiteren Nachricht wartet er die Sperre des Forums ab.
- **Felder ins Englische**: Code-Blöcke, `Schlüssel` und Spieltexte in „…“ bleiben unverändert
  (deutsche Textkorrekturen bleiben also deutsch). Verändert das Modell diese Teile, bleibt das Feld
  deutsch und der Verlauf nennt es.
- **Speichern**: Der Fall (Beschreibung, Treffer, KI-Antwort, Bugreport) wird automatisch gespeichert nach
  der Suche, nach der Analyse, beim Paket-Ordner und beim Schließen – immer in dieselbe Datei
  `faelle\<Datum_Uhrzeit>.json`, ohne Versionen. Die Testmod ist davon getrennt: Änderungen dort gelten sofort.
1. **⇦ Aus Fehlersuche übernehmen**: Event-ID, Titel, Beschreibung, Ursache, Lösung, Screenshot, neuester
   Spielstand. Versionen werden automatisch eingetragen (Report-Version = Mod-Hash aus dem Hauptmenü,
   Spielversion aus Stellaris, Reich/Jahr aus dem Spielstand). Savegame-Start-Version und Map merkt sich das Werkzeug.
2. **🌐 Felder ins Englische (lokal)**: übersetzt die Freitexte mit Qwen; Code, Schlüssel, Pfade bleiben gleich.
3. Rechts: Forum-Titel `[Hash] - Titel` (max. 100 Zeichen), Suchwörter für die Duplikat-Suche, Beitrag.
   Über 1900 Zeichen wird automatisch in mehrere Nachrichten geteilt (je ein 📋-Knopf).
4. **📦 Paket-Ordner**: `bugreports\<Datum>_<Titel>\` mit bugreport.txt, Spielständen, Screenshots, error.log.
   Den Inhalt mit dem Schritt-Knopf einfügen oder ins Discord-Fenster ziehen. Kein Bot, kein fremder Dienst.

## Reiter „🧪 Testmod“ – Korrekturen ausprobieren, ohne Fork zu stören
- **Vorschläge der KI-Analyse**: Die Analyse schreibt Textänderungen in einem festen Format
  (`DE SCHLÜSSEL: "Text"`). Sie erscheinen hier als Liste. Markieren (Strg/Umschalt für mehrere) →
  „Markierte als Textkorrektur speichern“, oder „In die Felder laden“ zum Nachbessern.
- **Aus dem Fall**: Auswahl der Skriptdateien, die Analyse und Suche genannt haben → „Übernehmen“.
- **Schlüssel**: Auswahl aus Vorschlägen, Treffern und vorhandenen Korrekturen (auch frei eintippen).
- **Ergebnis im Spiel**: Datei oder Textkorrektur markieren → ✓ funktioniert / ✗ funktioniert nicht
  (kurze Notiz, was das Spiel zeigte) / ↺ ungetestet. Eine geänderte Korrektur gilt wieder als ungetestet.
- **Testmod einrichten** (einmalig): legt `mod\stnh_testfixes\` + `stnh_testfixes.mod` an
  (Abhängigkeit „New Horizons Beta Testing“). Im Paradox-Launcher eine Playlist „STNH Test“:
  1. New Horizons Beta Testing, 2. STNH Testfixes (lokal).
- **Datei aus STNH übernehmen**: kopiert z. B. `events\STH_borg_mechanics_events.txt` in die Testmod und öffnet sie.
  Die Kopie ersetzt im Spiel das Original. Status „Original geändert (Update!)“ = Russ hat die Datei
  inzwischen geändert → Kopie neu übernehmen.
- **Textkorrektur**: einzelne Schlüssel über `localisation\replace\…` ersetzen (DE/EN).
  „Original aus STNH laden“ holt immer den Beta-Text (ohne Testmod). Ein Klick in die Liste darunter holt
  deine gespeicherte Korrektur. Rechts neben den Knöpfen steht, was gerade in den Feldern ist.
- **→ Bugreport (getestete Lösung)**: übernimmt die markierten Dateien (als diff) und markierten
  Textkorrekturen (als YAML mit Fundstelle und altem Text). Ist nichts markiert, kommen alle Änderungen
  dieses Falls mit ✓ hinein. „Fehlversuche kurz erwähnen“: je ✗-Versuch eine Zeile „Tried without success“.
  Klick auf eine Textkorrektur lädt sie zum Nachbessern in die Felder.
- **Nach Änderungen**: Stellaris liest Mod-Dateien beim Start. Texte: in der Konsole `reload_text`
  probieren (nicht für Stellaris bestätigt). Skript-Änderungen (Events, Traditionen): Spiel neu starten.
- **Herausnehmen**: verschiebt die Datei ins Archiv des Werkzeugs (nichts geht verloren).

## Debug-Protokoll (Ordner `debug`)
Jeder Schritt eines Falls wird mit Zeitstempel festgehalten – Screenshot, gelesener Text, Suchkontext,
jeder KI-Aufruf mit vollständigem Prompt und Antwort (Dauer, Token, Token/s, Anteil Grafikspeicher),
Übernahme in den Bugreport, Übersetzung, Testmod-Änderungen, Testergebnisse, Paket, Programmfehler.
- `debug\_laeufe\<Startzeit>.log` – was bedient wurde, je Programmlauf
- `debug\letzte.txt` – zuletzt bearbeiteter Fall, `debug\index.md` – alle Schritte aller Fälle
- `debug\<Fall>\verlauf.md` – der Fall in Reihenfolge, große Inhalte als nummerierte Dateien daneben
- `debug\fehler.log` – Programmfehler mit Traceback
Für Claude reicht dann: „Schau in debug\letzte.txt“ oder „Fall 2026-12-21_212540“.
Knopf „📂 Debug“ in der Fehlersuche öffnet den Ordner des aktuellen Falls. Der Ordner darf jederzeit
gelöscht werden.

## Was läuft automatisch?
- **Claude Code**: wird vom Werkzeug bei Bedarf selbst gestartet (kein Hintergrunddienst, kein Terminal nötig).
- **Ollama**: startet normalerweise mit Windows (Lama-Symbol im Infobereich). Läuft es nicht, startet ↻ es.
- **Log-Sicherung** (`logsicherung.ps1`, sichert game.log + error.log, behält je 30): einmalig in den Autostart legen:
  ```
  $s = (New-Object -ComObject WScript.Shell).CreateShortcut("$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\Stellaris Logsicherung.lnk")
  $s.TargetPath = "powershell.exe"
  $s.Arguments = "-WindowStyle Hidden -ExecutionPolicy Bypass -File `"$env:USERPROFILE\Documents\Claude\PC-Projekte\stnh_loc_scanner\logsicherung.ps1`""
  $s.Save()
  ```

## Weitere Hinweise
- **Verlauf** und **Debug-Verlauf** (kleine Knöpfe unten rechts): Statusmeldungen und Programmablauf in eigenen Fenstern, 📋 kopiert alles.
- **Prompt kopieren** speichert den Prompt zusätzlich als TXT in `prompts\` (zum Hineinziehen in die Claude-App).
- **Oberflächen-Screenshots** (Menüs, Buttons): Das Bildmodell listet alle Beschriftungen unter BEDIENELEMENTE;
  gesucht wird damit auch in `interface\*.gui` der Mod. Fenster, die STNH nicht ändert, liegen nur in Vanilla –
  dafür Claude nehmen (sieht das Bild und durchsucht Vanilla selbst).

## Einstellungen (`einstellungen.json`, wird automatisch angelegt)
`ollama_num_ctx` (Kontextlänge, Standard 32768), `claude_timeout_s` (Standard 600), Pfade, Modell, `theme`,
`vision_model` (Bildmodell), `vision_url` (leer = dieser PC; sonst z. B. `http://192.168.1.20:11434` für einen
zweiten Rechner mit eigenem Ollama), `ollama_keep_alive` (wie lange ein Modell nach Gebrauch im Grafikspeicher
bleibt, Standard `3m`). Nach Änderungen das Werkzeug neu starten.

Die Statuszeile zeigt nach jeder KI-Anfrage Dauer und Token (lokal: Ollama-Zählung; Claude: inkl. Cache und Schritte).

## Dateien
- `gui.py` – Oberfläche · `scanner.py` – Lokalisierungsprüfung · `bugsearch.py` – Fehlersuche
- Tests (ohne Mod und Spiel): `python -m unittest discover tests`
- Kommandozeile: `python scanner.py <mod> --game <stellaris> --csv out.csv`
