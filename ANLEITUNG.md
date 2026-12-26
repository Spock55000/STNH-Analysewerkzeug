# STNH Werkzeug – Anleitung

Version 1.101.0 · Stand 26.12.2026 · Für Beta-Tester und Spieler von Star Trek New Horizons (Stellaris)

Das Werkzeug hilft beim Finden, Testen und Melden von Fehlern in STNH, in der Beta und in der öffentlichen Fassung aus dem
Steam-Workshop. Es ändert die Mod nie, Fork und Steam merken also nichts. Korrekturen werden in einer eigenen kleinen Mod ausprobiert.

**Grundsatz:** Was im Bericht steht, ist entweder im Spiel getestet oder in den Dateien belegt.
Die KI hilft beim Suchen und Erklären, sie entscheidet nichts.

---

## 1. Start

- `Starten.bat` doppelklicken. Oben in der Titelleiste steht die Versionsnummer.
- Knopf nur mit Symbol? Maus kurz darauf stehen lassen, dann steht da, was er tut.
- **⚙ Einstellungen** oben rechts, in jeder Stufe: Sprache, Farbe, Form und Ordner (Mod, Stellaris, Logs, Spielstände). ✓ = gefunden.
- **Farbe und Form** (unter ⚙), beides wirkt sofort und lässt sich frei kombinieren. Farben: Hell, Hellgrau, Grau, Schwarz, Dunkelblau, **Sternentag** und **Sternennacht**. Formen: **Klassisch** (wie früher), **Eckig** und **Rund**, die beiden mit Kopfzeile,
  orangem Knopf für das Wichtigste und dem Status in „Meldungen“ als farbigem Schild.
- **Fassung der Mod** (auch unter ⚙): **Beta** oder **öffentliche Fassung** aus dem Steam-Workshop. Beim Umschalten liest das Werkzeug alles
  neu ein. Der offene Fall behält seine Mod-Version, für die andere Fassung einen neuen beginnen. „Nur neue“ und die Testmod sind je Fassung
  getrennt. Ein Log zählt zu der Fassung, die eingestellt war, als es entstand. Passt die Mod nicht zur Spielversion, steht ein Hinweis da.

  | Bei der öffentlichen Fassung ist anders | |
  |---|---|
  | Forum | `stnh_bugs_forum`, der Knopf **↗ Forum** öffnet es |
  | Bericht | gleich, mit der Zeile „Mod Edition: Public (Steam Workshop)“ |
  | „Mod-Versionen“, „Bitte nachtesten“ | ausgeblendet, es gibt keinen Verlauf der Änderungen |
  | „Spielstand begonnen mit“ | bleibt leer, von Hand eintragen, wenn du es weißt |
  | Testmod | eigene, im Launcher: 1. Star Trek: New Horizons, 2. STNH Testfixes public (lokal) |

  Wo in dieser Anleitung „Beta“ steht, ist sonst die gewählte Fassung gemeint.
- Unter ⚙: Die **Sprachauswahl mit Flagge** (Deutsch, Englisch, Finnisch) schaltet die ganze Oberfläche sofort um (Englisch = britisch). Die KI erklärt danach in
  dieser Sprache, der Forumsbeitrag bleibt Englisch. Debug-Protokoll, Spielstand-Auswertung und CSV bleiben deutsch.
  Übersetzungen verbessern: `sprachen.json` (deutscher Text → `en`, `fi`), danach das Werkzeug neu starten.
- **Stufe** (rechts oben): **Anfänger** = geführter Ablauf ohne KI (Abschnitt 1.1), **Fortgeschritten** = alle Reiter außer der
  Testmod, **Experte** = alles. Umschalten geht jederzeit, der offene Fall bleibt.
- Beim ersten Start sucht das Werkzeug Stellaris, STNH, Logs und Spielstände selbst und beginnt im
  Anfänger-Modus. Nur was es nicht findet, fragt es ab.
- **ℹ Version … – was ist neu?** zeigt alle Versionen mit ihren Änderungen.
- Rechts oben: **Ollama bereit** (lokale KI) und **Claude Code** (Claude-Prüfung). Grün bzw. gelb heißt verfügbar.
- Während **Stellaris läuft**, ist die lokale KI sehr langsam (das Spiel belegt Grafikspeicher). Zum Analysieren
  das Spiel schließen oder Claude nehmen. Die Statuszeile zeigt nach jeder Analyse Token/s und den Anteil im
  Grafikspeicher.
- **⏹ Abbrechen** stoppt eine laufende KI-Anfrage und gibt die Oberfläche wieder frei.

Reiter in der Reihenfolge der Arbeit: **Fehlersuche → Lokalisierung → Log-Fehler → Events & Flags → Texte & Vorschau → Testmod → Bugreport**, dazu
**Meldungen** (Übersicht aller Fälle) und **Mod-Versionen**.

### 1.1 Anfänger-Modus

Vier Schritte, kein Ollama, kein Claude:

1. **Was ist passiert?** Titel und Beschreibung auf **Englisch**, dazu Event-ID oder ein Text aus dem Spiel, letzte Aktion und
   Screenshot. Texte aus dem Spiel in Anführungszeichen dürfen in deiner Sprache bleiben.
2. **Das wurde gefunden:** Das Werkzeug sucht Event, neuesten Spielstand, Versionen und Logs. Passen mehrere Events, eines anklicken.
3. **Bericht prüfen:** Die Ampel zeigt, was fehlt. Mit **◀ Zurück** ändern.
4. **Nach Discord:** Knopf drücken, in Discord Strg + V, wieder Knopf drücken. Zum Schluss den Link zum Beitrag eintragen.

**Mehr Funktionen …** wechselt in die Stufe Fortgeschritten.

---

## 2. Ein Spielfehler – der ganze Ablauf

### 2.1 Fehlersuche (Reiter 🔎)

Im Fenster tragen die fünf Schritte dieselben Ziffern wie hier. Der nächste sinnvolle ist hervorgehoben („← als Nächstes“). Was „optional“ heißt, darfst du
auslassen. Gesperrt wird nichts, du kannst jederzeit in jeden Schritt springen.

1. **＋ Neuer Fall**. Jeder Fehler bekommt einen eigenen Fall – auch wenn er im selben Event steckt
   (Beispiel: fehlender Name und fehlende Technologien in STH_borg.1007 = zwei Fälle, zwei Berichte).
   **Fehlerbeschreibung** auf Deutsch schreiben oder mit Win + H diktieren. Dieser Text wird später das
   „Problem“ im Bericht – einmal gut beschreiben reicht.
2. **Screenshot** (optional): im Spiel Win + Shift + S → **📋 Bild aus Zwischenablage** oder **🖼 Datei …** →
   **👁 Bild lesen**. Den **richtigen** Screenshot nehmen: der, der den Fehler zeigt (z. B. den Tooltip mit den
   Technologien, nicht ein altes Event-Fenster). Im Spiel `debugtooltip` einschalten, dann liest das Bildmodell
   Event-ID und internen Schlüssel (z. B. `tr_might_5`) mit.
   **💾 Spielstände auswerten** (optional, bei Mechanikfehlern sehr zu empfehlen): einen oder zwei Saves wählen.
   Bei **einem** zeigt der Reiter **Spielstände** den Zustand deines Reichs: Ursprung, Staatsprinzipien, Bestand und
   Einnahmen je Rohstoff, Politik, Technologien.
   Bei **zwei** (Strg + Klick, vor und nach dem Fehler, möglichst nah beieinander) zeigt er, was
   sich bei deinem Reich geändert hat (Technologien, Traditionen, Modifikatoren, Flags, Variablen, Ressourcen,
   ausgelöste und offene Events, zerstörte Reiche). Vergibt das gefundene Event etwas, steht dort als gesicherter
   Befund, ob es angekommen ist. Die Auswertung geht mit an die KI, die Saves kommen automatisch in den Bugreport.
   **Planeten nachschlagen:** Steht in Beschreibung, Suchbegriffen oder Auftrag eine ID aus dem Debug-Tooltip
   (`[ID: #8258]`), zeigt das Werkzeug Klasse, Besitzer, Station und Lagerstätten dieses Planeten samt Definitionen. Es
   meldet auch, wenn die passende Station fehlt oder der Rohstoff für dein Reich ausgeblendet ist
   (`visibility_prerequisite`).
   **Technologien nachsehen:** Nennt der Fall eine Technologie (Schlüssel wie `tech_…` oder den Namen aus dem Spiel in
   Anführungszeichen), steht als gesicherter Befund da, ob dein Reich sie erforscht hat. Dafür reicht es, wenn im Bugreport ein
   Spielstand angehängt ist, bei mehreren zählt der letzte.
   **Titel** (ganz oben in Schritt 1, freiwillig): derselbe wie im Bugreport. Leer gilt der Reihe nach: deine erste eigene Zeile, der Titel aus dem Screenshot,
   Event-ID oder Schlüssel, das Datum. Was gerade gilt, steht grau im leeren Feld.
3. **Auftrag an die KI** (optional): eine gezielte Frage, z. B. „Prüfe, ob diese Technologien einem Reich, das
   nicht Borg ist, gegeben werden können“. Alternativ in der Beschreibung eine Zeile mit „Auftrag:“ beginnen.
   **Textfehler brauchen meist keinen Auftrag:** Geht es um einen Text, prüft die KI von selbst, ob Sprachen gemischt sind, ob der Text auch in anderen Sprachen fehlt, ob ein roher Schlüssel
   dasteht und ob der deutsche Text zum englischen passt, und schlägt eine Übersetzung vor. **ⓘ** neben dem Feld zeigt die ganze Liste. Sie steht in `regeln.md` (Abschnitt „immer mitprüfen“) und lässt sich dort ändern.
   Das Feld wächst beim Schreiben mit, für lange Aufträge gibt es **⤢ Großes Fenster**.
   Namen aus dem Auftrag werden mit gesucht. Nenne also ruhig beide Seiten, z. B. „Warum nicht in Proto Bio-Masse?“.
   **🔎 Im Mod suchen** (ohne KI, wenige Sekunden). Unter **Fundstellen** steht danach, was gefunden wurde:
   Event mit Texten, Auslöser, vergebene Technologien samt `potential`, Log-Zeilen und
   **GESICHERTE BEFUNDE** (Prüfungen ohne KI, z. B. „Platzhalter im Spiel leer“, „$schlüssel$ gibt es nicht“).
   Steht ein **interner Schlüssel** in Beschreibung oder Auftrag (z. B. `PLANET_KILLER_SUPER_BIO_INFEST_0`, Groß- und
   Kleinschreibung egal), verfolgt das Werkzeug die **AUSLÖSEKETTE**: Objekt → On-Action → Event → Effekte. Bei
   Mechanikfehlern meldet es auch Auffälligkeiten im Skript, z. B. leere Zweige in `random_list`. Das sind Hinweise
   auf die Stelle, nicht jeder ist ein Fehler. Fehlt die Auslösekette, rät die lokale KI eher → Schlüssel ergänzen
   oder Claude nehmen.
   **Rechtschreibung:** Unbekannte Wörter in Titel, Beschreibung und Bugreport sind rot unterstrichen, sobald beim Tippen eine Pause ist. **Rechtsklick** zeigt Vorschläge und **Wort merken**. Geändert wird nichts von selbst.
   Schlüssel, Event-IDs, Pfade, Textbefehle, Text in Anführungszeichen und alle Wörter aus den Texten der Mod bleiben ohne Strich. Deutsch prüft das Wörterbuch von Windows, Englisch auch, wenn es eingerichtet ist, sonst der
   Wortschatz des Spiels. Ohne KI, ohne Internet. Abschalten unter ⚙ Einstellungen.
   **„Meintest du …?“** Steht im Fall ein Schlüssel oder eine Event-ID, die es weder in der Mod noch im Grundspiel gibt, erscheinen unter den Suchbegriffen bis zu drei ähnliche Namen. Ein Klick übernimmt einen in die Suche und sucht neu.
   Beschreibung und Auftrag ändern sich nur mit dem Haken darunter. **stimmt so** heißt: richtig geschrieben, der Schlüssel fehlt wirklich.
   **VORPRÜFUNG** (ohne KI, bei jeder Suche): Das Werkzeug schlägt selbst nach, was sich sicher nachschlagen lässt, und gibt es der KI mit. Es kostet keinen ihrer Aufrufe.
   - **Namen aus dem Spiel:** Steht im Titel, in der ersten Zeile oder in Anführungszeichen ein Name wie „Verstand über Materie“, findet das Werkzeug den Schlüssel dazu. Findet es keinen, zeigt die Vorprüfung keine Texte.
   - **Leere Textbefehle:** `[Get…]` in den Texten des Falls, auch über `$SCHLÜSSEL$` hinweg, deren Definition fehlt oder nur in einer Datei des Grundspiels steht, die die Mod ersetzt. Die verlorene Definition steht dabei, und ob es ihre Texte in der Mod noch gibt.
   - **Traditionen und Aufstiegsvorteile:** Varianten (`tradition_swap`) zusammen mit ihrem Objekt, dazu Effekte, die der Spieler nicht sieht, weil ein leerer `custom_tooltip` ihre Liste ersetzt.
   - **Kommentar der Entwickler** (`#` direkt über dem Objekt): zeigt oft, was gemeint war, kann aber veraltet sein. **💬 Kommentar übersetzen** über den Fundstellen übersetzt ihn mit der lokalen KI, das Original bleibt darüber stehen.
   - **Eigene Trigger:** was hinter Bedingungen wie `has_synthetic_drone_authority = yes` steht, bis zur letzten Stufe.
   - **Wo es wirkt:** Für Forschungen, Traditionen, Staatselemente und Aufstiegsvorteile alle Abfragen in `common`, auch über Flags wie `sth_has_tech_…`, mit den Modifikatoren im selben Block.
   - **Nur bei Textfehlern:** die Texte des Falls in allen Sprachen, wo noch der englische steht und wie ein ähnlicher Eintrag schon übersetzt ist; dazu weitere Texte mit demselben Satz und wer sie benutzt.
   - **Sprachübersicht** (bei Textfehlern, ab fünf Texten): alle Texte zu den genannten Events und Schlüsseln, je Sprache gezählt: vorhanden, noch englisch, fehlt. **🌐 Sprachlücken …** über den Fundstellen öffnet ein Fenster dazu:
     Es legt eine Datei mit den Lücken an und hängt sie an den Bugreport. Auf Wunsch übersetzt die lokale KI sie vorher in kleinen Portionen. Stimmen danach Farben, Symbole, `$…$`, `[…]` oder Umbrüche nicht, bleibt der Eintrag leer.
     In der Datei steht, dass die Übersetzungen nicht geprüft sind. Die Mod selbst ändert das Werkzeug nicht.
   **Unterreiter „Abhängigkeiten“** (neben den Fundstellen, ohne KI): Wer löst das Event aus, was braucht es, was setzt es,
   was löst es aus? Mit dem kleinen Pfeil eine Zeile aufklappen, dann stehen dort die Gegenstellen mit Datei und Zeile.
   - Ein Klick auf eine Zeile zeigt darunter die Codestelle.
   - „⚠ keine Stelle gefunden“ ist ein Hinweis, kein Beweis: Manches setzt das Spiel selbst.
   - „auch Nebensächliches“ blendet Reichstypen, Effekte und Ähnliches ein. Oben lässt sich jede Event-ID eintragen.
   - Die vollständige Liste liegt je Fall als `abhaengigkeiten_<Event>.csv` im Debug-Ordner.
   - Gelesen werden die unveränderte Beta und Vanilla, nicht deine Testmod.
   **Mehrere Bilder:** Jedes neue Bild kommt dazu. ◀ ▶ blättert, ✕ nimmt das gezeigte heraus, **👁 Bild lesen** liest das gezeigte vor.
   **Wenig Platz:** Auf kleinen Bildschirmen klappen erst die Hinweistexte und dann die Bildvorschau von selbst ein, danach lässt sich
   die linke Spalte rollen. **ⓘ** und **▾ Vorschau** schalten beides von Hand. Die Linien zwischen Beschreibung, Auftrag und Treffern
   lassen sich ziehen, ein Doppelklick darauf stellt sie zurück.
4. **Analysieren** (optional). Über dem Ergebnis steht ein farbiger Kasten: Was ist es? Was ist die Lösung? Was machst du jetzt? **✓ Grün:** Ursache gefunden und bestätigt. **◐ Gelb:** gefunden, einzelne Punkte sind offen
   (sie stehen dabei), auch jede Analyse ohne Gegenprüfung. **? Orange:** Belege fehlen. **✗ Rot:** widerlegt oder abgebrochen, so nicht melden. Ein Klick auf die farbige Zeile klappt ihn ein. In den Bugreport kommt er nicht.
   Nennt eine Analyse Datei und Zeile, liest das Werkzeug die Stelle ohne KI nach und gibt sie der lokalen Gegenprüfung mit. Was es nicht gibt, steht im Verlauf und zählt als nicht belegt.
   Über den Ergebnissen steht, was dabei an die KI geht. Claude sieht alle Bilder des Falls, auch die nur im Bugreport.
   Die lokale KI sieht keine Bilder, nur den vorgelesenen Text in der Beschreibung.
   - **🖥 Lokal analysieren** – kostenlos, gut zum Erklären der Ursache. Wurde der Fall mit einer älteren Version gesucht, sucht das Werkzeug zuerst von selbst neu.
     **Mehrere Punkte:** Enthält der Auftrag mehrere Fragen oder eine Aufzählung (sonst die Beschreibung), zeigt ein Fenster die Schritte. Du kannst sie ändern, abwählen, ergänzen oder doch alles in einer Anfrage schicken.
     Jeder Punkt wird einzeln mit den passenden Fundstellen bearbeitet und sofort gespeichert, am Ende kommt eine Zusammenfassung. Nach einem Abbruch noch einmal auf „Lokal analysieren“ klicken: Es geht beim nächsten Schritt weiter.
     Bei mehreren Entwürfen nacheinander laufen die gefundenen Punkte ohne Rückfrage einzeln. Vor dem Start steht dabei, wie viele Schritte es sind, der Haken **Punkte einzeln bearbeiten** schaltet es ab. Anhalten geht nach jedem Schritt.
     Passt ein langer Fall nicht in den Kontext des Modells (`ollama_num_ctx` in `einstellungen.json`), fallen erst Auslöser und hintere Fundstellen weg, zuletzt werden lange Texte gekürzt. Was fehlt, steht in der Statuszeile.
   - **☁ Mit Claude analysieren** – Claude sucht selbst in Mod und Vanilla und schlägt eine Lösung vor (kostet Token).
   - **Gegenprüfung**: Prüfer **automatisch** empfohlen – lokal prüfen, Claude nur, wenn die lokale Prüfung nicht
     eindeutig ist (Urteil nicht BESTÄTIGT, Widerspruch in der Prüfliste oder ein `event_target`, das nirgends
     gespeichert wird).
   - **Automatische Prüfung (ohne KI)**: Nennt die lokale KI Dateien, Events oder Befehle, die in den Fundstellen nicht
     stehen, oder keine Zeilennummer, muss sie einmal nachbessern. Was danach noch unbelegt ist, steht über der Analyse.
   - **KORRIGIERT**: Hat Claude als Prüfer die lokale Analyse verworfen, übernimmt das Werkzeug Claudes Fassung. Sie ist
     nicht noch einmal geprüft – im Spiel testen.
   **Rückfrage an Claude** (unten rechts): nachhaken, widersprechen oder ein Testergebnis nennen („Habe ich getestet,
   der Name bleibt leer“). Claude kennt den bisherigen Verlauf des Falls. Ändert sich die Ursache oder Lösung, übernimmt
   das Werkzeug die neue Fassung. Jede Rückfrage kostet Token.
   Für lange Fragen: **⤢ Großes Fenster**. Schließen behält den Text, **Strg + Enter** schickt ab.
   Claude bekommt dabei automatisch den **aktuellen Stand**: deine Änderungen in der Testmod (Unterschied zur Beta),
   die Markierungen ✓ / ✗ mit Notiz, Fehlversuche und Log-Zeilen. Claude darf außerdem das Debug-Protokoll des Falls lesen.
   Es reicht also: „Ich habe etwas geändert, schau noch einmal.“ Datei vorher speichern.
5. **Bugreport**: oben den Reiter 📝 öffnen, siehe unten.

**Weitere Stellen:** Kommt ein gesuchter Schlüssel in einer gezeigten Datei öfter vor, stehen auch die übrigen Zeilen im Kontext, jeweils mit den Zeilen
daneben („976 from = … | 977 to = …“). Höchstens 2.000 Zeichen je Datei und 4.000 insgesamt. Ein langer Prompt wird dadurch nicht länger.

**Welche KI?** Text- und Tooltip-Fehler: lokal, Prüfer „automatisch“. Mechanik, Abstürze, Performance: gleich Claude.

**Haken „Das ist ein komplexes Thema“** (über den Treffern), z. B. für Rechenfehler:
- Vorher setzen. Die lokale KI ist dann gesperrt, „Mit Claude analysieren“ geht auch ohne „Im Mod suchen“.
- Claude soll den Rechenweg durch die Skripte verfolgen, mit Vanilla vergleichen, Zahlenbeispiele rechnen und nach
  Gegenbelegen suchen. Zeitlimit 30 statt 10 Minuten.
- Es startet nichts von selbst. Der Klick kostet aber deutlich mehr Token als eine normale Analyse.
- Zweiter Durchgang nur, wenn als Prüfer ausdrücklich **Claude** gewählt ist (kostet noch einmal).
- Hilfreich in der Beschreibung: was im Tooltip steht (Soll), was im Spiel passiert (Ist), mit Zahlen.

**Beim Spielen sammeln:** Spielstand, Screenshot mit `debugtooltip`, ein Satz Notiz. Logs vor dem nächsten
Spielstart sichern, Stellaris überschreibt sie. Im Mehrspieler ist die Konsole aus, `debugtooltip` geht dort nicht. Dann zählen
`error.log` und `game.log`.

**Lokale KI sieht selbst nach:** Kann das gewählte Modell Werkzeuge benutzen, darf es in Mod, Stellaris und Fallordner suchen und lesen. Jeder
Schritt erscheint mit 🔍 im Reiter KI-Analyse, das Gelesene liegt im Debug-Protokoll (`…_nachgesehen.txt`).
- **Erst nachsehen, dann behaupten:** Nennt es eine Ursache ohne einen einzigen Suchschritt, wird es einmal zum Nachsehen aufgefordert. Danach heißt es
  „Belege fehlen“. Ausgenommen sind Textfehler, deren Beleg schon in den Fundstellen steht. „Es fehlt …“ gilt nur, wenn es danach gesucht hat.
- Das eigene „BESTÄTIGT“ zählt nur, wenn für die Analyse nachgesehen wurde. Sonst prüft Claude (Prüfer „automatisch“) oder es steht „kein klares Urteil“ da.
- **Empfohlenes Modell:** `qwen3.8:27b`, ab 24 GB Grafikspeicher. In Spocks Prüffall sah es 11-mal nach und fand die Ursache allein. `qwen3-coder:30b`
  sah nicht nach und riet. Dein gewähltes Modell bleibt eingestellt.
- Es kann nur lesen. Pfade außerhalb dieser Ordner werden abgelehnt, auch über `..` oder Verknüpfungen.
- Grenzen je Antwort: 12 Schritte, 8 Minuten, 40.000 Zeichen. **Abbrechen** wirkt sofort.
- Abschalten: ⚙ Einstellungen → „Lokale KI darf selbst … nachsehen“. Modelle ohne Werkzeuge kennen nur die Fundstellen. Das steht dann über den Ergebnissen und in der Analyse.

**Ohne lokale KI** geht alles auch nur mit Claude: Ist als Prüfer „lokal“ eingestellt und kein Modell da, entfällt die Gegenprüfung, und das steht dann über der Analyse. **👁 Bild lesen** gibt das
Bild nach einer Rückfrage an Claude, wenn es kein lokales Bildmodell gibt. Von selbst wird kein Bild verschickt. Ohne beide KIs bleiben Suche, Bugreport und Vorschläge benutzbar.
- **Denkende Modelle** (z. B. `qwen3.8:27b`): Die Statuszeile zeigt „denkt nach …“, der Gedankengang steht nicht in der Antwort. Damit Platz dafür
  bleibt, bekommen sie bei langen Fällen weniger Fundstellen mit. Die weggelassenen stehen als Zeile „weitere Fundstelle“ da.

**Erfahrung aus den ersten Fällen:** Die lokale KI findet die Ursache, wenn die Belege im Kontext stehen. Ihre
Lösungsvorschläge und ihre eigene Gegenprüfung sind **nicht verlässlich**. Vorschläge immer testen.

### 2.2 Testmod (Reiter 🧪)

Einmalig: **Testmod einrichten** und im Paradox-Launcher eine Playlist „STNH Test“ anlegen:
1. New Horizons Beta Testing, 2. STNH Testfixes (lokal) – **Testfixes unten**, unten überschreibt oben.

- **Vorschläge der KI-Analyse** – Textänderungen der Analyse. Markieren → **Markierte als Textkorrektur speichern**
  oder **In die Felder laden** zum Nachbessern. ⚠ vor einem Vorschlag: er benutzt ein `event_target`, das nie
  gespeichert wird – der Text bliebe leer.
- **Lösung laut KI-Analyse** (rechts) – nur zum Lesen. Skriptänderungen trägst du selbst in die Kopie ein.
- **Geänderte Dateien** – **Aus dem Fall** wählt Dateien, die Suche und Analyse genannt haben → **Übernehmen**
  legt eine Kopie an und öffnet sie. **Unterschied zum Original** zeigt deine Änderung, wenn die Datei angeklickt ist.
- **Textkorrektur** – Schlüssel wählen oder eintippen. **Original aus STNH laden** holt immer den Beta-Text.
  Ein Klick in die Liste darunter holt deine gespeicherte Korrektur. Ein neuer Schlüssel wird nur nach Rückfrage
  angelegt; die Rückfrage zeigt, welches Skript ihn benutzt.
- **Ergebnis im Spiel** – nach dem Test Datei oder Textkorrektur anklicken → **✓ funktioniert** /
  **✗ funktioniert nicht** (mit kurzer Notiz, was das Spiel zeigte). Fehlversuche bleiben gespeichert, auch wenn
  du die Korrektur danach **Herausnimmst**.

**Testen:** Nach jeder Änderung Stellaris neu starten (Text-Änderungen evtl. mit der Konsole `reload_text`,
für Stellaris nicht bestätigt). Am besten einen Spielstand kurz **vor** dem Fehler laden. Für den Bericht drei
Spielstände sind ideal: davor, Fehler sichtbar, danach.

**Diagnose-Test:** Manchmal ändert man etwas nur, um eine Ursache zu beweisen (Beispiel: Forschungsbelohnung
statt Technologien → beweist, dass die Option läuft und nur die Technologien blockiert sind). So etwas danach
wieder rückgängig machen und nicht als Lösung melden.

### 2.3 Bugreport (Reiter 📝)

1. **⇦ Aus Fehlersuche übernehmen** – Titel, Event, Problem (dein Text), mögliche Ursache (KI + gesicherte Befunde),
   Spielstand, Screenshot. **Ursache prüfen**: Ist die KI-Erklärung falsch, durch den belegten Text ersetzen.
   **Kurzfassung / Frage an die Entwickler**, ein bis drei Sätze: das Ergebnis und was du wissen willst. Nach einer KI-Analyse
   steht dort ein englischer Vorschlag, bitte prüfen und anpassen. Eigenen Text überschreibt das Werkzeug nicht.
   Das Feld steht immer ungekürzt oben im Beitrag.
   **Art des Fehlers** (freiwillig, ganz oben): Text, Event, Absturz, Balance oder Grafik. Dann stehen nur die nötigen Felder da, **▸ Weitere Felder** zeigt den Rest. Was ausgefüllt ist, bleibt sichtbar.
2. **Kopffelder** auf Deutsch ausfüllen: Titel, Reich, Jahr, Karte (1400+ Map / 1400+ Map with borders / 3K Map),
   Was / Wo, Zuständig, Letzte Aktion, Letztes Event. „Spielstand begonnen mit“ = Mod-Version, mit der die
   Kampagne angefangen wurde (wird aus dem .git-Ordner der Beta gelesen, die letzten 6 Versionen).
   **Gespielt im** steht auf Einzelspieler oder Mehrspieler. Das Werkzeug liest es aus dem Spielstand, du kannst es ändern.
   **Grafikkarte und Arbeitsspeicher** kommen bei Abstürzen und Grafikfehlern von selbst in den Bericht, sonst mit dem Haken „In den Bericht“. Bei mehreren Karten bitte die wählen,
   auf der Stellaris läuft, das Werkzeug merkt sie sich. Seriennummern und Rechnernamen liest es nicht. Unter Linux trägst du die Karte selbst ein.
   **Betriebssystem** trägt das Werkzeug selbst ein, z. B. `Windows 11 25H2`, unter Linux auch Oberfläche und ob Stellaris direkt
   oder über Proton läuft. Auf einem anderen PC gespielt? Dann im Feld ändern. Rechnername und Seriennummern liest es nicht.
3. **Lösung**: im Reiter Testmod **→ Bugreport (getestete Lösung)**. Ohne Markierung kommen alle ✓-Änderungen
   dieses Falls, dazu „Tried without success“ für die Fehlversuche. Neue Text-Schlüssel bekommen den Hinweis,
   wo sie hingehören. Ist keine Lösung getestet, schreibst du eine kurze Frage an den Entwickler und entfernst
   den Haken „Lösung in der Testmod getestet“.
   **Σ Aus dem ganzen Fall …** (neben „Problem“) nimmt alle Runden statt nur die letzte Antwort: lokal oder mit Claude zusammenfassen, in der Vorschau lesen und ändern, ankreuzen, übernehmen.
   Unten steht, was weggelassen wurde. Wo schon etwas steht, ist der Haken aus. Was dort vorher stand, liegt danach im Debug-Protokoll des Falls (`bugreport_vorher.json`).
   **Tags** (oben im Bugreport): Das Werkzeug schlägt passende aus Fehlerart, Event, „Was / Wo“, Ursache und den gefundenen Dateien vor, ohne KI. Mit **🏷 Ändern …** wählst du selbst, deine Wahl bleibt. Discord erlaubt fünf je Beitrag, „Open“ zählt mit.
   In „Meldungen“ gibt es dazu eine Spalte und einen Filter, **🏷 Tags …** ändert alle markierten Fälle auf einmal. Die Liste der Tags steht unter ⚙ Einstellungen.
4. **Anhänge**: Spielstände, Screenshots, error.log, **game.log-Auszug** (Zeilen mit der Event-ID, automatisch).
   Bilder aus der Fehlersuche kommen beim Öffnen des Reiters von selbst dazu, auch später angehängte. Änderst du die Liste hier selbst, bleibt sie so, weitere holst du dann mit „Aus Fehlersuche“. ✕ nimmt ein Bild nur aus dem Bericht, in der Fehlersuche bleibt es.
5. **🌐 Felder ins Englische** – Code, `Schlüssel` und Spieltexte in „…“ bleiben unverändert. Dein Titel bleibt stehen, der englische kommt in das Feld „Titel im Forum (englisch)“. Er gilt im Beitrag, deine Listen zeigen weiter deinen.
   **↶ Deutsch zurück** holt die deutsche Fassung wieder. Die Warnung „Noch deutsch“ zeigt Reste.
6. Problem und Ursache stehen im Forum als Kasten (Haken „Problem und Ursache als Kasten“).
7. **Ampel** (rechts über dem Beitrag): **rot** = es fehlt etwas Nötiges (Titel, Problem, Mod-Version) oder es steht noch
   deutscher Text da. **Gelb** = Spielstand, Screenshot, Schritte zum Nachstellen oder Kurzfassung fehlen, oder es gibt
   schon einen Fall dazu. **Grün** = fertig. Spieltexte in „…“ dürfen deutsch bleiben. Die Ampel sperrt nichts.
8. **Privates**: Steht in Texten, Logs oder CSV-Dateien ein Pfad wie `C:\Users\Name\…`, kommt er als `C:\Users\<user>\…`
   ins Paket. Die Originale bleiben, wie sie sind. Screenshots und Spielstände prüft das Werkzeug nicht.

### 2.4 Discord

1. **▶ Schritt-Knopf** der Reihe nach drücken und jeweils in Discord einfügen (Strg + V):
   Suchwörter (Duplikate prüfen) → Titel → Nachricht 1 → Anhänge → weitere Nachrichten als Antwort.
   Auch die Anhänge kommen mit Strg + V hinein, alle auf einmal (Discord nimmt 10 Dateien je Nachricht). Den
   Paket-Ordner legt der Schritt selbst an. Der Knopf wartet die 5-s-Sperre des Forums ab.
2. **⌨ Mit Taste F8**: Haken setzen, dann in Discord bleiben: **F8** → Strg + V → **F8** → Strg + V … Ein kleines
   Fenster oben rechts zeigt, was gerade kopiert ist, und auch Hinweise, z. B. bei mehr als 10 Dateien. Nach dem letzten Schritt gibt F8 die Taste wieder frei.
   Solange der Haken gesetzt ist, reagiert F8 in keinem anderen Programm, auch nicht in Stellaris. Andere Taste:
   `einstellungen.json`, `discord_hotkey`, z. B. `Strg+Alt+N`.
   **Langer Bericht: kurzer Beitrag, Rest als Datei**: Passt der Bericht nicht in eine Nachricht, kommt eine gekürzte
   Fassung in den Beitrag und der volle Text als `report_details.md` in den Anhang. Die Kurzfassung bleibt immer ganz,
   gekürzt werden nur Problem und Ursache. Eine lange Lösung steht im Anhang, der Beitrag verweist darauf. Ohne Haken
   wird wie früher in mehrere Nachrichten geteilt.
3. Die Tags anklicken, die der letzte Schritt nennt, zum Beispiel „Open“, „Bug“, „Event“.
   **Link zum Beitrag** eintragen (in Discord: Rechtsklick auf den Beitrag → Link kopieren). Der Fall steht damit auf
   **gemeldet**. Später auf bestätigt, behoben oder abgelehnt stellen. **↗** öffnet den Beitrag in der
   Discord-App, ohne App im Browser.
4. Verwandte Fälle mit derselben Ursache (z. B. gleiches Muster in anderen Events) als **Antwort** im
   bestehenden Beitrag melden, nicht als neuen Bericht.

---

## 3. Lokalisierung (Reiter 🌐)

**▶ Scannen** (je nach Rechner etwa 10–40 s, ohne KI). Klick auf einen Eintrag zeigt Fundstelle und Texte.

| Status | Bedeutung |
|---|---|
| Fehlt EN + DE | Skript benutzt einen Schlüssel ohne Text – im Spiel steht der rohe Schlüssel (auch im Schiffsdesigner: Sektionen, `required_…`-Bauteile). Hinweis „Beleg“: ein Gegenstück hat Text. Hinweis „Ähnlicher Schlüssel … Tippfehler/Copy-Paste?“: vermutlich falsch benannt statt fehlend. |
| Datei-Fehler | kaputte Zeile, fehlendes BOM … („nicht eingerückt“ ist harmlos) |
| Schreibweise | Schlüssel nur mit anderer Groß-/Kleinschreibung vorhanden |
| Verweis ins Leere | Text bindet `$schlüssel$` oder `$MOD_…$` ein, den es nicht gibt – Stelle bleibt leer |
| Platzhaltertext | automatisch gebildeter Modifier-Name wie „Planet Administrators Unity Produces Mult“ |
| Doppelt | Schlüssel steht in der Mod mehrfach mit **verschiedenem** Text – einer davon ist überflüssig |
| Beschreibung fehlt | `_desc` fehlt, manchmal Absicht |
| DE fehlt / Unübersetzt | Übersetzungsarbeit – **kein Bugreport**; mit zoom klären, wie er sie haben will |

- **→ Sammelbericht**: alle sichtbaren Einträge als CSV + Bericht an zoom, in einem **eigenen neuen Fall**.
- **CSV-Export**: nur die Datei, z. B. für zoom.
- Erst Englisch vollständig, dann Deutsch.
- **👁 Vorschau** oder Doppelklick zeigt den Eintrag im Reiter „Texte & Vorschau“.

**Englisch vergleichen mit:** Auswahl aller Sprachen, die es in der Mod gibt. Angezeigt wird immer nur eine, Englisch ist der
Maßstab. „DE“ in der Tabelle oben steht dann für die gewählte Sprache. Daneben steht, wie viele Texte noch gleich wie Englisch
sind. Namen und einzelne Wörter zählen dabei nicht, dort ist Gleichheit normal. Ob eine Übersetzung gut oder aktuell ist, sagt
die Zahl nicht.

**Im Spiel?** steht bei Schiffskomponenten und Schiffssektionen ohne Text. Steckt ein Bauteil in keinem Schiff, lohnt sich keine Meldung.
- **ja, im Spielstand gesehen**: Es steckt in einem deiner Spielstände. Rechts steht, in welchem. Der Text fehlt also wirklich im Spiel.
- **vermutlich nicht**: Das Skript sperrt es für alle, oder die Technologie dafür fehlt oder ist gesperrt.
- **unklar**: bisher nicht gesehen. Das beweist nichts, eine Partie enthält nur einen kleinen Teil aller Bauteile.

Daneben steht der Spielstand, der es belegt. Über der Liste kannst du einen der letzten 10 gelesenen Spielstände auswählen, dann zählt nur dieser.
Voreingestellt ist „Alle“.

Ein Klick auf die Spalte sortiert. Je Scan liest das Werkzeug den neuesten Spielstand von bis zu 12 Partien und merkt sich alles Gesehene. Der erste
Scan dauert dadurch ein paar Sekunden länger, jeder weitere liest die nächsten Partien.

**Nur neue**: Sobald es einen Scan der vorigen Mod-Version gibt, zeigt der Haken nur, was seitdem dazugekommen ist. Unten
steht, wie viele Befunde neu und wie viele behoben sind. Nach jeder neuen Beta also einmal scannen.

### 3.1 Texte & Vorschau (Reiter 👁)

Für Texte, die dir beim Spielen auffallen, z. B. „Trace Fleet Deployments“ im Spionagemenü. Suche und Vorschau
laufen ohne KI und ohne Spiel. Die erste Suche nach dem Start dauert länger, weil die Mod eingelesen wird.

1. **Suchen**: Text so eingeben, wie er im Spiel steht, oder einen Schlüssel. Findet das Werkzeug nichts, zwei, drei
   Wörter ohne Zahlen und Namen nehmen – die setzt das Spiel erst ein.
2. **Vorschau** (rechts): was es ist, Icon oder Eventbild, wo es zu sehen ist, bei Bauteilen Slotgröße, Schiffsklassen und
   nötige Technologie, dazu alle zugehörigen Texte in Spielfarben und die Fundstellen. ⚠ beim Bild heißt: Das angegebene
   Icon ist nicht definiert oder die Datei fehlt.
3. **Korrigieren** (links): Deutsch oder Englisch ändern, die Vorschau läuft mit. **🖥 Lokal übersetzen** macht einen
   Vorschlag mit den Begriffen, die STNH schon benutzt – immer lesen. Fehlt ein Spielbefehl (`[…]`, `$…$`, `£…£`, `§`),
   warnt das Werkzeug.
4. **＋ In die Sammlung**: Die Korrektur liegt damit in der Testmod. Neue Schlüssel nur nach Rückfrage.
5. Spiel neu starten, ansehen, Texte in der Sammlung markieren, **✓ im Spiel geprüft**.
6. **→ Bugreport**: macht aus den markierten (oder allen) Texten **einen** Bericht an zoom, in einem eigenen Fall. Lange
   Listen kommen als fertige `.yml`-Dateien in den Anhang. Danach ist die Sammlung für die nächsten Texte leer; die
   Korrekturen bleiben in der Testmod.

---

## 4. Log-Fehler und Mod-Versionen

### 4.1 Log-Fehler (Reiter 📄)

**▶ Auswerten** liest die Fehler, die Stellaris selbst ins `error.log` schreibt, ohne KI. In der Liste stehen auch die
Sicherungen aus `logs\backup`.

- Gleichartige Meldungen stehen in **einer** Zeile mit Anzahl, Datei und Zeile. Aufklappen zeigt die einzelnen.
- **Nur neue** (rot): gab es mit der vorigen Mod-Version noch nicht. Der Vergleich geht erst, wenn das Werkzeug Logs aus zwei
  Mod-Versionen kennt. Zeilennummern, Zahlen und Namen von Reichen und Flotten zählen dabei nicht.
- **Nur mit Skriptstelle**: blendet Meldungen ohne Datei aus.
- **Nicht mehr aufgetreten** heißt nicht sicher behoben: Manche Fehler kommen nur in bestimmten Partien vor.
- **→ Fall anlegen** macht aus der gewählten Zeile **einen** Fall mit Meldung, Codestelle und Log im Anhang. Von selbst legt
  das Werkzeug keine Fälle an. Gibt es schon einen, steht sein Status in der Spalte „Fall“.
- Mit einer Testmod im Playset stehen auch deren Fehler im Log.

### 4.2 Events & Flags (Reiter 🧩)

**▶ Prüfen** liest alle Skripte der Mod und des Grundspiels, ohne KI und ohne Spiel (etwa 10–20 s).

| Befund | Bedeutung | Sicherheit |
|---|---|---|
| Event fehlt | ein Effekt oder eine On-Action startet ein Event, das es nicht gibt | sicher |
| Event doppelt | dieselbe Event-ID steht mehrfach in der Mod | sicher |
| Nie ausgelöst | `is_triggered_only = yes`, aber keine Stelle startet es | bitte prüfen |
| Flag nie gesetzt | wird abgefragt, aber nie gesetzt, oder in einem anderen Bereich (z. B. Schiff statt Flotte) | bitte prüfen |
| Ziel nie gespeichert | `event_target:x` wird benutzt, aber nie gespeichert | bitte prüfen |

- **„bitte prüfen“ ist kein Beweis.** Manches setzt das Spiel selbst, anderes startet jemand mit der Konsole (z. B. in `STH_fixes.txt`).
  Kann ein Name im Spiel zusammengesetzt werden oder als Parameter hereinkommen, erscheint kein Befund.
- **🖼 Bilder prüfen** (eigener Knopf, einige Sekunden): Welche Bilder und Icons nennt das Skript, die es weder in der Mod noch im Grundspiel gibt?
  „sicher“ heißt: Die Datei oder der GFX-Name fehlt. „bitte prüfen“: Bauteilgruppen und Dinge ohne eigenes Bild, die man vielleicht nie sieht.
  Namen, die erst im Spiel zusammengesetzt werden, bleiben außen vor. Der Ordner von Stellaris muss eingestellt sein.
- **auch Reste aus Vanilla** zeigt zusätzlich, was STNH beim Ersetzen von Vanilla-Dateien abgeschaltet hat. Meist Absicht.
- **Nur neue**: geht ab der zweiten geprüften Mod-Version. Nach jeder neuen Beta also einmal prüfen.
  Ist eine Liste nur wegen dieses Hakens leer, steht das dort, mit dem Knopf **Alle zeigen**. Das gilt auch für Lokalisierung und Log-Fehler.
- **→ Fall anlegen** macht aus der gewählten Zeile einen Fall mit Codestelle, **CSV-Export** speichert die sichtbaren Zeilen.
- **🔬 Großprüfung …** sieht einen ganzen Bereich durch: alle **Anführereigenschaften** (rund 1.080), alle **Staatselemente** ohne Ursprünge (rund 300) oder die **Ratsposten**, die zu keinem Staatselement gehören (rund 40). Abgeschaltete werden nur gezählt.
  - **▶ Prüfen, ohne KI** (wenige Sekunden) findet, was sicher ist: Text fehlt, ist auf Deutsch noch Englisch oder zeigt einen Schlüssel; eine Eigenschaft hat keine Wirkung; das Grundgewicht ist
    mindestens dreimal so groß oder klein wie im Grundspiel. Höhere Stufen ohne eigenen Text zählen nicht, sie benutzen den der ersten.
    Bei Staatselementen: Texte, Namen der Modifikatoren im Tooltip, Texte des Ratspostens und Gebäude, die der Text nennt, die es aber nicht gibt oder die abgeschaltet sind.
    Staatselemente ganz ohne Wirkung stehen als **Verdacht** da, denn die Wirkung kann in einem Event oder einer Technologie stecken. Dabei steht, ob es einen Tooltip gibt und ob das Grundspiel eine Wirkung hat.
    Bei Ratsposten dasselbe für Texte, Modifikatoren und Gebäude. Die Posten der Herrscher zählen mit. Posten mit Staatselement stehen bei den Staatselementen.
  - **🖥 Mit der lokalen KI prüfen** fragt in etwa 100 Häppchen: Passt der Text zur Wirkung? Passt die Wirkung zur Klasse? Widerspricht sich etwas? Lohnt sich die hohe Stufe? Bei Staatselementen etwa 30 Häppchen: Passt der Text zur Wirkung? Gibt es überhaupt eine? Ist es ein Überbleibsel aus Vanilla? Bei Ratsposten 4 Häppchen. Es gilt das Modell von oben rechts.
    Solange ist das Werkzeug beschäftigt, am besten also über Nacht. Der PC geht dabei nicht von selbst in den Standby. Läuft Stellaris, wartet die Prüfung.
  - Jedes Häppchen wird sofort gespeichert. **⏹ Nach diesem Häppchen anhalten** oder das Fenster schließen, später noch einmal klicken: Es geht beim Rest weiter, auch nach einem Neustart.
    Nach einer neuen Mod-Version wird nur geprüft, was sich geändert hat.
  - **sicher** steht so in den Dateien, kann aber Absicht sein. **Verdacht** kommt meist von der lokalen KI und ist oft falsch, je kleiner das Modell, desto öfter. Behauptungen ohne wörtliches Zitat fallen von selbst weg.
  - **☁ Von Claude gegenprüfen**: Zeilen mit „Verdacht“ markieren und klicken. Vorher steht da, wie viele Anfragen das werden (bis zu fünf Zeilen je Anfrage). Claude sieht selbst in den Dateien nach, das Urteil steht
    in der Spalte „Claude“, der Grund unten. Widerlegtes wird grau. Ist das Kontingent leer, bleibt der Rest markiert und lässt sich später fortsetzen. Von selbst fragt die Großprüfung Claude nie.
  - Eine Zeile ist eine Ursache. Zeilen markieren und **Entwürfe anlegen**: ein Entwurf je Zeile. Wofür es schon einen Fall gibt, steht grau da.

### 4.3 Mod-Versionen (Reiter 🔄, nur Beta)

**▶ Was ist neu?** vergleicht zwei Beta-Versionen aus dem Git-Verlauf (nur lesen, Fork muss nicht offen sein).
Voreingestellt ist deine zuletzt installierte Version gegen die aktuelle.

- Verglichen wird nach Events, Skriptobjekten und Textschlüsseln, nicht nach Zeilen. Klick zeigt alt und neu.
- **Betrifft** zeigt oben, was zu deinen Fällen gehört (auch archivierten): vielleicht ist ein Fehler behoben.
- „Testmod-Datei – Kopie ist veraltet“: Datei in der Testmod herausnehmen, neu übernehmen, Änderung neu eintragen.
  Sonst überschreibt deine alte Kopie die neue Version.
- Holt Fork eine neue Beta, meldet das Werkzeug das im Verlauf und liest die Mod-Dateien neu ein.

---

**Kosten:** Die lokale KI kostet nichts. Vor jeder Anfrage an Claude fragt das Werkzeug und nennt, wie viele es höchstens werden. „Automatisch“ fragt erst, wenn die lokale KI unsicher ist; bei
„Nein“ bleibt ihr Ergebnis stehen. **Nicht mehr fragen** schaltet das ab, unter ⚙ Einstellungen lässt es sich wieder einschalten. Ist das Kontingent aufgebraucht, steht da, ab wann es weitergeht,
wenn Claude Code es nennt. Geschätzt wird nichts.

**Tabellen:** Passt etwas nicht hinein, erscheint unten ein Rollbalken (oder das Mausrad zur Seite kippen, oder Umschalt + Mausrad). Eine von Hand gezogene Spalte behält ihre Breite. **Strg + A** markiert alle sichtbaren Zeilen, wo man mehrere markieren kann. Ein Klick auf eine Überschrift sortiert aufsteigend (▲), der zweite absteigend (▼), der dritte stellt die alte Ordnung wieder her. **Umschalt + Klick** nimmt eine weitere Spalte dazu, z. B. erst nach „Analyse“ (▲1) und darin nach „Status“ (▲2), höchstens drei. Buchstaben tippen springt zum ersten passenden Eintrag,
zuerst in der sortierten Spalte. Bei den Abhängigkeiten bleibt die Reihenfolge, sie zeigt die Verschachtelung.
**Suche in Texten:** **Strg + F** in jedem Textfeld, z. B. in den Fundstellen. Eingabe springt weiter, Umschalt + Eingabe zurück, Esc schließt. Ein markiertes Wort wird gleich übernommen.

**Zweiter Monitor:** Alle Fenster öffnen sich dort wieder, wo du sie zuletzt hattest. **⧉** (rechts neben den Reitern „Fundstellen“, „KI-Analyse“ … und über der Vorschau des Bugreports) zeigt den Text
im eigenen Fenster. Er läuft dort mit, auch während eine KI schreibt, und das Fenster bleibt stehen, wenn das Werkzeug verkleinert ist. Ändern lässt er sich dort nicht.

## 4b. Testplan

**✅ Testplan** oben rechts öffnet ein eigenes Fenster mit den Punkten, die du in diesem Durchgang prüfen willst. Es kann auf einem anderen Monitor liegen, auch wenn das Werkzeug verkleinert ist.

- **Aus Datei …** liest eine Textliste: je Punkt eine Zeile `[ ] 1.2 Handel` (`[x]` = schon in Ordnung), darunter eingerückt die Beschreibung. Zeilen mit `Richtig: …`, `Fehler: …`, `Reich: …` und `Notiz: …`
  kommen an ihren Platz. Nicht eingerückte Zeilen davor sind die Überschrift. Was sich nicht zuordnen lässt, zeigt ein Klick auf die Überschrift.
- **Reich …** trägt das Reich für alle Punkte ohne eigenes ein, auch für eine schon eingelesene Liste. Beim Einlesen kommt die Frage von selbst, mit einem Vorschlag aus dem Text.
- **Letzte Datei neu einlesen** oder dieselbe Datei noch einmal wählen: Geänderte Texte kommen herein, Stand und Notizen bleiben, gelöscht wird nichts.
- **＋ Punkt** und **✎ Ändern** zum Eintippen. Sortiert wird nach Reich, darin nach Überschrift.
- **Ja, passt**, **Nicht prüfbar** und **Später** springen zum nächsten offenen Punkt. Bei **Nein, Fehler** bleibt der Punkt stehen, damit du eine Notiz schreiben kannst.
- **Nein, Fehler** legt außerdem einen Entwurf an, mit Uhrzeit, Bild und neuestem Spielstand. Also: im Spiel Win + Shift + S, Bereich wählen, dann auf „Nein, Fehler“ tippen. Der offene Fall
  bleibt, wie er ist, analysiert wird nichts. **↗ Entwurf öffnen** führt hin. Ein Bild wird nur einmal benutzt. Liegt noch ein altes in der Zwischenablage, bitte im Entwurf mit ✕ entfernen.
- **Mit dem Finger:** Wischen rollt Liste, Text und Notiz, Tippen wählt einen Punkt aus. Die Bildlaufleisten sind dafür breiter.
- Über dem Spiel ist das Fenster nur im Fenstermodus oder randlos zu sehen, nicht im echten Vollbild.
- **Alles wieder offen** beginnt einen neuen Durchgang: Stand und Notizen werden geleert. Vorher wird alles in `testplan_<Datum>_<Uhrzeit>.json` gesichert. Entwürfe bleiben, wie sie sind.
- Gespeichert wird nach jeder Änderung von selbst in `testplan.json` neben dem Werkzeug. Rechts über der Notiz steht, wann zuletzt.

## 4c. Nach dem Spielen

Läuft das Werkzeug beim Spielen nebenher, zeigt es nach dem Beenden von Stellaris eine kurze Übersicht:

- **Neue Meldungen im error.log**: solche, die in keinem früheren Log standen. Markierte kommen in den Entwurf, die ersten fünf sind schon markiert. Beim allerersten Mal gibt es noch keinen Vergleich.
- **Letzter Spielstand** und **neue Screenshots** seit dem Start, aus dem Spiel (F11) und von Windows. Was nicht dazugehört, bitte abwählen.
- **Lohnt sich ein Entwurf?** Bekannte Meldungen erklärt das Werkzeug in einfachen Worten, wenn du die Zeile anklickst. Es sagt nur, was die Meldung selbst sagt. Unbekannte bleiben ohne Erklärung.
- **→ Entwurf anlegen** macht daraus einen Fall in „Meldungen“. Der offene Fall bleibt, wie er ist.
- Abschalten: Haken im Fenster oder unter **⚙ Einstellungen**. Im Anfänger-Modus erscheint sie nicht. Am Spiel ändert das Werkzeug nichts, es sieht nur nach, ob es läuft.

## 4d. Benchmarks: Wie gut ist welche lokale KI?

**📊 Benchmarks** oben neben „Lokales Modell“ (Stufen Fortgeschritten und Experte) prüft deine lokalen Modelle mit Fällen, deren Lösung feststeht.

- **Größe** wählen, Modelle ankreuzen, **▶ Start**. Die Modelle laufen nacheinander.
    - **klein:** 20 erfundene Einträge, ohne Mod. Auf jedem Rechner gleich, darum am besten zum Vergleichen.
    - **mittel:** dazu 20 echte Staatselemente und drei Analysen.
    - **groß:** dazu zwei weitere Analysen, alles dreimal. Zeigt, wie zuverlässig ein Modell ist.
- **Bewertet wird ohne KI**, Claude wird nie gefragt. Eine Gesamtnote gibt es nicht: Gefundene Fehler, falsche Alarme und Zeit stehen nebeneinander. „Zitat falsch“ zählt Behauptungen, die sich nicht belegen ließen.
- Eine Aufgabe anklicken zeigt unten Antwort und Lösung. Bei einer Analyse kannst du das **Urteil ändern**, denn Suchmuster können sich irren. Es steht dann „von Hand“ dabei.
- **Anhalten und fortsetzen** geht jederzeit, auch nach einem Neustart. Gespeichert wird nach jeder Aufgabe, in `benchmarks/ergebnisse`.
- **Nie neben Stellaris:** Läuft das Spiel, startet nichts. Startest du es währenddessen, bricht die Aufgabe sofort ab. Danach geht es erst auf einen Klick weiter.
- Ist ein Fehler in einer neuen Mod-Version behoben, steht dort „überholt seit …“, und der Fall zählt nicht.
- **Vergleichen:** Mehrere Läufe markieren (Strg oder Umschalt + Klick), dann zeigt der Reiter **Vergleich** Balken für Treffer und Dauer und je Fall, wer ihn gelöst hat. Es zählen nur Fälle, die alle Läufe gemeinsam haben.
- **Bericht speichern …** zeigt erst alles, was hineinkommt: Ergebnisse, Modell, Bauteile des Rechners, Tempo und Versionen. Antworten der KI, Namen und Pfade stehen nie darin. Den Modellnamen kannst du ändern. Gespeichert wird eine JSON-Datei
  und daneben ein lesbarer Text. Verschickt wird nichts: Wer einen Bericht weitergeben möchte, legt ihn in `benchmarks/berichte`.
- **Berichte einlesen …** nimmt Berichte von anderen dazu. Was in `benchmarks/berichte` liegt, erscheint von selbst.

## 5. Debug-Protokoll

Jeder Schritt wird mit Zeitstempel im Ordner `debug` festgehalten: Screenshot, gelesener Text, Suchkontext,
jeder KI-Aufruf mit Prompt und Antwort (Dauer, Token, Token/s, Anteil Grafikspeicher), Testmod-Änderungen,
Testergebnisse, Bugreport, Programmfehler (`debug\fehler.log`).

- Der Ordner heißt wie der Fall: `<Fall-ID>_<Titel>`. Jede Analyse und jede Rückfrage ist eine **Runde**; Dateien tragen
  ihre Nummer (`17_R2_rückfrage_prompt.txt`).
- `uebersicht.md` im Fall-Ordner – Tabelle aller Runden mit Frage, Urteil und Testergebnissen.
- `debug\_laeufe\<Startzeit>.log` – **was du im Werkzeug bedient hast**, je Programmlauf und getrennt von den Fällen: Knöpfe, Haken, Filter, markierte Zeilen, Tasten,
  Fenster und Rückfragen mit deiner Antwort, dazu nach jeder Bedienung, wie viele Zeilen eine Liste zeigt. Getippter Text steht nicht darin, nur Feld und Länge. Titel von Fällen
  können in Meldungen vorkommen. Die letzten 20 Läufe bleiben liegen, je höchstens 2 MB. Stimmt etwas nicht: Uhrzeit merken und die neueste Datei zeigen.
- `debug\letzte.txt` – zuletzt bearbeiteter Fall. Für Claude im Chat reicht: „Schau in debug\letzte.txt“.
- **📂 Debug** in der Fehlersuche öffnet den Ordner des aktuellen Falls.
- **🧹 Debug-Ordner aufräumen** (unter ⚙ Einstellungen): Liste aller Ordner mit Titel, Datum und Größe. „⚠ kein Fall mehr“ heißt, dass es den
  Fall dazu nicht mehr gibt. Ausgewählte kommen nach einer Rückfrage in den Papierkorb. Der offene Fall und `fehler.log` bleiben immer.
- **Debug-Verlauf** (kleiner Knopf unten rechts): dasselbe Protokoll live in einem eigenen Fenster, nur zum Lesen. „Zeigen“ wählt eine Art, z. B.
  Fall oder KI, Fehler stehen immer dabei. Strg + F sucht, „📂 Ordner öffnen“ führt zu den Dateien. Wer hochrollt, liest in Ruhe weiter.
- **Verlauf** (daneben): alle Statusmeldungen seit dem Start. Beide Fenster merken sich ihren Platz und gehen beim nächsten Start wieder auf,
  wenn sie beim Beenden offen waren.
- **🩺 Absturzbericht** (im Debug-Verlauf, nach einem Fehler im Werkzeug steht „⚠“ am Knopf): für Fehler im Werkzeug selbst. Er zeigt die letzten harten Abstürze
  (`debug\absturz.log`), Hänger ab 15 Sekunden (`debug\haenger.log`), Programmfehler und den Verlauf. Durchsehen, dazuschreiben, was
  du gerade gemacht hast, kopieren oder speichern und weitergeben. Benutzernamen in Pfaden sind entfernt, versendet wird nichts.
  **🗑 Alte Einträge löschen** legt die drei Protokolle in den Papierkorb, was du oben dazugeschrieben hast, bleibt stehen.
  Ist Windows selbst abgestürzt (Bluescreen) oder ging der PC ohne Herunterfahren aus, steht das mit Code und Uhrzeit dabei. Dafür liest das Werkzeug beim nächsten Start das Ereignisprotokoll von Windows, ohne Adminrechte.
  Nach einem Absturz fragt das Werkzeug beim nächsten Start danach. Das passiert auch, wenn Windows es beim Herunterfahren beendet.

## 6. Fälle

- Du kannst den Fall wechseln, während die KI, die Suche oder die Übersetzung läuft: Das Ergebnis kommt in den Fall, für den es gestartet wurde.
- Gespeichert wird automatisch: kurz nach dem Tippen, nach der Suche, nach der Analyse, nach der Übersetzung, beim Paket, beim Laden eines anderen Falls und beim Schließen
  (`faelle\<Anlagezeit>.json`). Die Liste zeigt „zuletzt“ und „angelegt“, der geladene Fall ist **◀ aktuell**.
- Vorn in der Liste steht der **Status**: Entwurf, bereit, gemeldet (Open), bestätigt, angenommen (To be Fixed), in Entwicklung behoben (Fixed in Dev), bitte nachtesten (Pending Beta Testing), so gewollt (Working as Intended),
  Bedienfehler (User Error), behoben und abgelehnt (Closed). In Klammern steht der Name im Forum, er erscheint auch beim Draufzeigen. **bitte nachtesten** steht von selbst unter „Bitte nachtesten?“: „Behoben“ stellt den Fall auf behoben,
  „Noch da“ zurück auf bestätigt. **bereit** heißt: Der Bericht ist fertig und muss nur noch
  eingefügt werden. Vorsortieren, mehrere analysieren und Zusammenlegen lassen ihn in Ruhe, mit dem Link wird er „gemeldet“. Ältere Fälle haben keinen, bis du
  im Reiter Bugreport einen wählst.
- **Reiter 📋 Meldungen**: alle Fälle samt Archiv in einer Tabelle. Oben nach Status filtern oder suchen, Klick auf eine
  Überschrift sortiert. Doppelklick öffnet den Fall (ein archivierter kommt dabei zurück in die Liste). **Markierte auf …**
  ändert den Status mehrerer Fälle auf einmal.
- **Entwürfe zusammenlegen** (Reiter Meldungen): Haben mehrere Entwürfe dieselbe Ursache, markieren und **⧉ Zusammenlegen …** klicken (auch mit Rechtsklick). Die Vorschau zeigt, was herauskommt, ein + steht vor
  neuen Anhängen. Oben wählst du den Hauptfall, er behält Titel und Bericht. Beschreibungen, Aufträge, Bilder, Spielstände und Dateien der anderen kommen dazu, Gleiches nur einmal. Die anderen liegen danach
  unverändert im Archiv, unter „Ablage“ steht, worin sie aufgegangen sind. Ein Klick auf „Fall öffnen“ holt sie zurück. Punkte im Testplan zeigen danach auf den Hauptfall. Die alte Analyse bleibt lesbar, neu suchen und analysieren macht „Lokal analysieren“ in einem.
- **Mehrere Entwürfe nacheinander analysieren** (Reiter Meldungen): Entwürfe markieren, dann **🖥 Lokal analysieren**. Die lokale KI prüft auch selbst gegen,
  Claude wird dabei nie gefragt. In der Spalte **Analyse** steht danach:
  - **belegt**: Ursache gefunden, Gegenprüfung bestätigt. **unklar**: nicht eindeutig. **Belege fehlen**: keine Ursache gefunden.
    **Claude**: von Claude analysiert, ohne Gegenprüfung. Ein Klick auf die Überschrift sortiert.
  - Was nicht belegt ist, ist am Ende gleich markiert. **☁ Mit Claude analysieren** fragt vorher und nennt die Anzahl. Je Entwurf geht eine Anfrage raus.
  - Solange das Fenster läuft, ist der Rest gesperrt, sonst landete Getipptes im falschen Fall. Dein offener Fall kommt danach unverändert zurück.
  - **Modell** und **Prüfer** daneben gelten nur für „Lokal analysieren“ und nur für diese Reihe. Vorbelegt sind das Modell von oben rechts und der Prüfer „lokal“. Bei „automatisch“ und „Claude“
    kommt vorher eine Rückfrage, wie viele Anfragen es höchstens werden. Claude analysiert ohne Prüfer.
  - **⏹ Nach diesem Fall anhalten** lässt den laufenden fertig werden. Scheitern zwei nacheinander, hält es von selbst an. Die
    fertigen sind gespeichert, die übrigen markiert: Ein Klick macht dort weiter.
  - **Kontingent leer:** Was ohne Claude geht, läuft weiter. Die übrigen warten, und am Ende steht da, wie viele es sind und ab wann es weitergeht. Nennt Claude Code keine Uhrzeit, steht das da.
    **▶ Weitermachen** setzt sie fort. Mit dem Haken **von selbst weitermachen** geschieht das nach der genannten Uhrzeit, wenn das Fenster offen ist und zwei Minuten lang niemand Maus oder Tastatur benutzt.
    Was lokal schon analysiert ist, bleibt stehen, Claude holt nur die Prüfung nach. In der Spalte „Einschätzung“ steht so lange „wartet auf Claude“. Später geht es auch über **⚖ Vorsortieren …**.
  - Übersprungen werden gemeldete Fälle, Vorschläge, das Archiv, Fälle ohne Beschreibung und Fälle der anderen Fassung.
- **⚖ Vorsortieren …** (Reiter Meldungen), wenn viele Entwürfe ohne Analyse daliegen: Entwürfe markieren, klicken, dann **Lokal** oder **Mit Claude einschätzen**.
  - Die KI bekommt nur Titel, Beschreibung, Auftrag und die Zahl der Bilder. Mehrere Entwürfe gehen in eine Anfrage: lokal bis zu 8, bei Claude bis zu 20. Claude wird nur nach einer Rückfrage gefragt.
  - Ergebnis: **klein, mittel, groß** oder **unklar** (die Beschreibung reicht nicht), ein kurzer Grund und ein Weg: **nur lokal**, **lokal, Claude bei unklar** oder **gleich Claude**. Das ist eine Empfehlung, keine Ursache.
  - ☑ wählt einen Entwurf ab oder an. Weg ändern: Zeilen markieren (Strg + A: alle), oben rechts wählen. Unten steht, wie viele Anfragen an Claude es höchstens werden.
  - Die drei Schritte sind nummeriert, der nächste ist hervorgehoben: einschätzen lassen, Weg ansehen und ändern, analysieren.
  - **▶ … Entwürfe jetzt analysieren** arbeitet alles nacheinander ab, jeden Entwurf auf seinem Weg. Nach dem Anhalten sind die übrigen markiert: noch einmal **⚖ Vorsortieren …** und Schritt 3, die Wege sind gespeichert.
  - „⚠ vermutlich dasselbe wie“ steht da, wenn zwei Entwürfe dieselbe Event-ID oder denselben Schlüssel nennen. Zusammengelegt wird nichts von selbst, das geht in „Meldungen“ mit „⧉ Zusammenlegen …“. „Komplexe Themen“ gehen immer an Claude.
- **🔁 Ähnliche Fehler suchen** (Fehlersuche, unten rechts bei Schritt 5, ohne KI): sucht in der ganzen Mod nach weiteren Fehlern derselben Art. Zurzeit gibt es
  eine Art: **Platzhalter in Texten, deren Ziel nie gespeichert wird**, z. B. `[ziel_x.GetName]` ohne `save_event_target_as = ziel_x`.
  - Das ist ein **Verdacht, kein Beweis**. Grau steht, was vermutlich harmlos ist oder wozu es schon einen Fall gibt.
  - Funde mit derselben Ursache sind eine Zeile und werden **ein** Entwurf. Unten steht, wie viele es werden. Für Bekanntes entsteht keiner.
  - **Hinweis** nennt, was sonst zu dem Namen im Skript steht: nur als Flag gesetzt, Speichern auskommentiert, ein ähnlicher Name (Tippfehler?).
  - Die Entwürfe heißen in „Meldungen“ **automatisch gefunden** und sind gleich markiert: **🖥 Lokal analysieren** prüft sie der Reihe nach. Dabei muss die lokale KI immer selbst nachsehen. Gemeldet wird nie
    von selbst. Im Rechtsklick-Menü lassen sich alle zusammen löschen, Gemeldetes bleibt dabei.
- **💡 Neuer Vorschlag** (in „Meldungen“, in der Fehlersuche und im Anfänger-Modus), wenn etwas kein Fehler ist, z. B. zu hoher Unterhalt:
  - Drei Felder je Punkt: Wie ist es jetzt? Was schlage ich vor? Warum? Bitte auf Englisch. **＋ Punkt** sammelt weitere, auch über Tage.
    Gespeichert wird von selbst, ein Doppelklick in „Meldungen“ öffnet den Vorschlag wieder.
  - Erledigt? Haken bei **im Beitrag** wegnehmen oder den Punkt mit ✕ löschen.
  - **📊 Einnahmen aus Spielstand** fügt je Rohstoff eine Zeile ein, auch mehrere auf einmal. Die Namen sind die deines Reichs, z. B. heißt
    `sr_crew` bei den Undine „Bio-Forms“.
  - Nach dem Kopieren steht da, wie es weitergeht: senden, wenn du magst einen Thread anlegen, Link eintragen.
  - Oben steht, in welchen Kanal er gehört: Beta nach `stnh_beta_suggestions`, öffentliche Fassung nach `stnh_suggestions`. Das bleibt so,
    auch wenn du danach umschaltest.
- Im Vorschlag kopiert **▶ Schritt …** erst den Titel, dann den Beitrag. Mit dem Haken **⌨ Mit Taste F8** geht das, ohne Discord zu verlassen. **Texte als Kasten** lässt sich abschalten.
- **💡 Aus diesem Fall …** (Fehlersuche) macht aus dem offenen Fall einen Vorschlag: Eine KI (lokal oder Claude) verteilt Beschreibung, Analyse und Rückfragen auf die drei Felder, auf Englisch.
  **Ohne KI: Texte übernehmen** kopiert sie nur. Erst die Vorschau lesen und ändern, dann übernehmen. Der Fall bleibt erhalten, danach öffnet derselbe Knopf den Vorschlag dazu.
  Dasselbe geht in „Meldungen“ mit Rechtsklick auf einen Fall: **💡 Vorschlag daraus machen …**. Ist der Fall noch ein Entwurf, fragt das Werkzeug danach einmal, ob er ins Archiv soll.
- **Rechtsklick** in „Meldungen“: Fälle **ins Archiv** verschieben oder **löschen**, auch mehrere auf einmal (Strg oder Umschalt
  + Klick). Gelöschte Fälle liegen samt Fallordner im Windows-Papierkorb. Vorher kommt eine Rückfrage mit allen Titeln, bei
  gemeldeten Fällen mit Warnung. Debug-Protokoll und Bugreport-Ordner bleiben.
- **🔁 Bitte nachtesten?** (Reiter Meldungen, nur Beta, nach jeder neuen Version): zeigt gemeldete und bestätigte Fälle, deren Dateien sich
  seit der Meldung geändert haben. „selbst geändert“ heißt: genau dieses Event, Objekt oder dieser Text. „nur die Datei geändert“
  heißt: etwas anderes in derselben Datei. Im Spiel nachtesten, dann **✓ Behoben** oder **✗ Noch da** klicken: Die englische Antwort
  liegt in der Zwischenablage, mit **↗ Beitrag** öffnen und einfügen. „Behoben“ stellt auch den Status um. Der Fall erscheint erst
  wieder, wenn sich danach noch einmal etwas ändert.
- **Schon gemeldet?** Nach der Suche und beim Laden erscheint unter der Liste ein Hinweis, wenn ein anderer Fall (auch
  aus dem Archiv) dieselbe Event-ID oder denselben Schlüssel nennt. Geprüft werden nur deine eigenen Fälle, nicht das Forum.
- **Fallordner** (`fallordner\<Fall-ID>`): Bilder und Spielstände werden kopiert, sobald du sie anhängst. So bleibt der Stand
  erhalten, auch wenn das Spiel einen Autosave überschreibt, und Claude darf sie lesen. Für die Dauer einer Anfrage liegt der
  Spielstand dort entpackt (rund 150 MB), danach wird er gelöscht. In den Bugreport kommt daraus nichts. Nimmst du einen
  Anhang heraus, verschwindet auch die Kopie.
- **Derselbe Spielstand in vielen Fällen:** Er belegt den Platz nur einmal, die Fallordner teilen sich die Datei. Sie verschwindet erst mit dem letzten Fall, der sie braucht.
  Kopien aus älteren Versionen legt **💾 Gleiche Spielstände zusammenlegen** (⚙ Einstellungen) nach einer Rückfrage zusammen.
  Hängt der Spielstand schon an einem **gemeldeten** Fall mit Link, erscheint im Bugreport unter den Spielständen **Nicht hochladen, nur verlinken**. Angehakt steht im Beitrag der Link, und die Datei
  kommt nicht ins Paket. Verglichen wird der Inhalt, nicht der Name.
- **🗄** in der Fehlersuche verschiebt Fälle ins Archiv (`faelle\_archiv`): Ja = gewählter Fall, Nein = alle außer dem aktuellen.
- **🗑** in der Fehlersuche verwirft den **offenen** Fall: nach einer Rückfrage in den Papierkorb, bei gemeldeten Fällen mit Warnung. War er noch
  nie gespeichert, werden nur die Felder geleert.
- Ein Testergebnis (✓/✗) gehört zu dem Fall, in dem du es markierst. Einträge aus anderen Fällen bietet
  „→ Bugreport“ zur Übernahme an.

## 7. Bekannte Grenzen

- Die Vorschau ist eine Nachbildung. Schriftart, Zeilenumbruch und Platz im Fenster siehst du nur im Spiel.
- Die Spielstand-Auswertung betrachtet nur dein eigenes Reich und Planeten, deren ID du angibst, nicht Flotten oder
  KI-Reiche im Einzelnen. Bedingungen mit eigenen Triggern der Mod (z. B. `has_ancrel`) kann sie nicht prüfen und sagt das.
- Lokale KI: keine verlässlichen Lösungen, Gegenprüfung nickt gern ab → Prüfer „automatisch“ oder „Claude“.
- Neue Erkenntnisse über Stellaris (z. B. was funktioniert und was nicht) stehen in `regeln.md` und gehen in jeden
  KI-Prompt ein. Nur Beobachtetes eintragen, keine Vermutungen. Erkenntnisse zu Namen und Texten gehören unter
  „## Nur bei Textfehlern“, sonst sucht die lokale KI auch bei Mechanikfehlern danach.
- Spracheingabe (Win + H) funktioniert eventuell nicht in allen Feldern des Werkzeugs.

---

## Versionen

Die Versionsgeschichte steht im Werkzeug hinter dem Knopf **ℹ Version …** (Datei `versionen.json`).
Ältere Programmstände liegen in `_sicherung_1.2` bis `_sicherung_1.5`, ab 1.6 im Git-Verlauf.

Aufbau der Nummer, z. B. 1.7.2:
- **letzte Stelle** – nur Fehler behoben oder Texte verbessert (1.7.0 → 1.7.1)
- **mittlere Stelle** – neue Funktion (1.7.1 → 1.8.0)
- **erste Stelle** – großer Umbau, alte Fälle oder Einstellungen passen nicht mehr (1.8.0 → 2.0.0)
