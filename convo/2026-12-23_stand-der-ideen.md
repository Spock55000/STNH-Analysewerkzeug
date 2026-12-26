# Stand der Ideen

Status: offen (Spock: testen und entscheiden, was als Nächstes kommt)
Ergebnis: Kleine Schritte, kein großer Umbau. F5 kommt ganz am Ende. A5, C4 und E2 sind gestrichen.

## 2026-12-23 · Claude (für Spock)

Alle Punkte aus `2026-12-23_ideenliste.md` (A bis E), `2026-12-23_anfaenger-modus.md` (F) und neue Wünsche (G), abgeglichen mit dem
Code von Version 1.14.0.

**Diese Datei bleibt aktuell:** Wer einen Punkt fertig baut, neu aufnimmt oder verwirft, trägt es hier im selben Pull Request ein. Bei
Verworfenem immer mit Grund.

### Als Nächstes, in dieser Reihenfolge

Aufträge der neunzehnten Runde, Einzelheiten in `2026-12-26_neunzehnte-runde.md`.

| Punkt | Was | Stand |
|---|---|---|
| G96 | Benchmarks für lokale KIs: Fälle in drei Größen, Lauf, Bewertung | beauftragt, enthält G44 |
| G97 | Benchmarks vergleichen, Bericht speichern und einlesen | beauftragt |
| G98 | Zwei neue Formen („Eckig“, „Rund“) und zwei neue Farben | beauftragt, Bilder von Spock noch nicht bestätigt |
| G99 | Oberfläche aufräumen, ohne dass eine Funktion wegfällt | beauftragt |
| G100 | Testpläne der Entwickler direkt aus dem Berichte-Repo holen | Idee, darf wegfallen |

### Später

| Punkt | Was | Stand |
|---|---|---|
| G33 | Status der eigenen Beiträge im Bug-Forum halb automatisch übernehmen | neu, nur falls Discord einmal angebunden wird, siehe unten |
| G35 | Schritt 4 aufteilen: 4a lokal, 4b Claude, 4c weitere KI | neu, zusammen mit G1, siehe unten |
| G36 | Verbundene KIs geben sich ihre Ergebnisse gegenseitig weiter | neu, nach G35, siehe unten |
| G44 | Lokales Modell mit bekannten Testfällen prüfen | geht in G96 auf |
| G2 | Werkzeug in weiteren Sprachen: Russisch, dann Spanisch und Französisch | neu, braucht G5 und je Sprache jemanden zum Gegenlesen |
| G1 | Andere KI statt Claude, z. B. ChatGPT über Codex | neu |
| G27 | Erweitertes Logging der Mod in `game.log` nutzen | neu, siehe unten |
| G59 | Hilfe mit F1 zum offenen Reiter, mit Bildern und Pfeilen | neu, erst wenn sich die Oberfläche seltener ändert |

### Nur bei Bedarf

| Punkt | Was | Stand |
|---|---|---|
| B6 | Tooltip gegen Wirkung prüfen: Text sagt +10 %, im Skript stehen +15 % | offen, großer Aufwand |
| E4 | Claude schlägt Änderungen für die Testmod vor | teilweise: geht für Texte, nicht für Skripte |

### Ganz am Ende

| Punkt | Was | Stand |
|---|---|---|
| F5 | Start ohne Python-Installation | offen |

### Verworfen oder ruht, mit Grund

| Punkt | Was | Warum nicht |
|---|---|---|
| A4 (ruht) | Direkt senden per Webhook | Der Beitrag gehört dann dem Webhook. Spock könnte ihn nicht mehr selbst löschen. |
| A5 | Warteschlange für mehrere Berichte | Ohne Webhook wird jeder Bericht von Hand eingefügt, sie spart also nichts. Angefangene Berichte zeigt „Meldungen“ mit dem Filter „Entwurf“. |
| C4 | Screenshot im Werkzeug markieren und schwärzen | Das machen die Tester schon beim Aufnehmen selbst, z. B. im Snipping Tool. |
| Epic Games | Stellaris aus dem Epic-Store unterstützen | Mods laufen dort nach Spocks Erfahrung nicht zuverlässig. G13 gilt nur für Steam. |
| G37 | Alle Überschriften der Fehlersuche hinterlegen | Spock hat es am 24.12.2026 zurückgezogen: Nur den nächsten Schritt zu hinterlegen ist besser. G29 bleibt, wie es ist. |
| E2 | Claude bekommt nur Text | Claude findet Ursachen oft erst, weil er in Mod und Grundspiel nachliest. Er darf nur lesen. Wer das nicht möchte, nimmt die lokale KI oder den Anfänger-Modus. |

### Fertig

| Punkt | Was | Version |
|---|---|---|
| A1 | Anhänge mit Strg + V | 1.8.0 |
| A2 | Taste F8 für den nächsten Schritt | 1.8.0 |
| A3 | Kurzer Beitrag, Rest als Datei | 1.8.0, verbessert in 1.10.0 |
| B1 | `error.log` auswerten | 1.12.0 |
| B2 | Nur neue Fehler zeigen (Log und Lokalisierung) | 1.12.0 |
| C1 | Ampel vor dem Absenden | 1.11.0 |
| C3 | Schon gemeldet? | 1.11.0 |
| C5 | Benutzernamen aus Pfaden entfernen | 1.11.0 |
| D1 | Status und Link je Fall, dazu die Übersicht „Meldungen“ | 1.11.0 und 1.14.0 |
| E1 | Alles ohne Claude nutzbar | Anfänger-Modus 1.13.0 |
| E3 | Claude darf nur lesen und suchen | schon vorher |
| F1 bis F4 | Anfänger-Modus, drei Stufen, Einrichtung beim ersten Start | 1.13.0 |
| zusätzlich | Einzelnen Spielstand auswerten, Planet per ID | 1.9.0 |
| zusätzlich | Feld „Kurzfassung“, Vorschlag der KI | 1.10.0 und 1.14.0 |
| zusätzlich | Link öffnet die Discord-App | 1.14.0 |
| zusätzlich | Getippte Beschreibung geht beim Anlegen eines neuen Falls nicht mehr verloren | 1.14.1 |
| G3 | Betriebssystem automatisch im Bericht | 1.15.0 |
| B7 | Lokalisierung: alle Sprachen der Mod, Auswahl per Dropdown | 1.16.0 |
| G5 | Sprache des Werkzeugs per Dropdown mit Flagge | 1.17.0 |
| D2 | „Bitte nachtesten“ nach einer neuen Beta, mit fertiger Antwort | 1.18.0 |
| B3 | Events prüfen: fehlend, doppelt, nie ausgelöst | 1.19.0 |
| B4 | Flags und Ziele der ganzen Mod prüfen | 1.19.0 |
| Fehler | Archivieren ohne Kopie, Beschreibung bleibt im Anfänger-Modus erhalten, Fallliste zeigt den richtigen Fall, Test hängt nicht mehr an der Dateireihenfolge | 1.19.1 |
| G6 | Fallordner für Bilder und Spielstände, Claude darf ihn lesen; Technologien im Spielstand nachsehen | 1.20.0 |
| G10 | Rückfrage: größeres Feld und eigenes Fenster mit Scrollen | 1.21.0 |
| G11 | „Meldungen“: per Rechtsklick archivieren und löschen, auch mehrere und im Archiv, in den Windows-Papierkorb | 1.22.0 |
| G9 | Absturzbericht für das Werkzeug: harte Abstürze, Hänger ab 15 Sekunden und Programmfehler, zum Kopieren | 1.23.0 |
| G7 | Farbdesigns: Hell, Hellgrau, Grau, Schwarz (das bisherige Dunkel) und Dunkelblau | 1.24.0 |
| G8 | ⚙ Einstellungen: Sprache, Design und Ordner an einer Stelle, auch im Anfänger-Modus | 1.25.0 |
| F6 | Anfänger-Modus: getippter Text bleibt beim Wechsel der Stufe und beim Schließen erhalten | 1.25.1 |
| G12 | Absturzbericht: alte Einträge löschen, Version bei jedem Programmfehler | 1.26.0 |
| G13 | Beta oder öffentliche Fassung aus dem Steam-Workshop: wählen, finden, getrennt vergleichen, Bericht und Discord-Schritte passend | 1.28.0 |
| G16 | Fehlersuche: 🗑 verwirft den offenen Fall, 🗄 archiviert; Mod-Version gleich nach dem Start | 1.28.1 |
| G18 | Knöpfe, die nur ein Symbol zeigen, erklären sich beim Draufzeigen | 1.29.0 |
| G17 + E5 | Mehrere Bilder je Fall, Claude sieht alle; eine Zeile zeigt, was an die KI geht | 1.30.0 |
| G15 | Lokalisierung: Spalte „Im Spiel?“ für Bauteile und Sektionen ohne Text, mit Beleg aus Spielständen | 1.31.0 |
| G14 | Vorschläge schreiben, getrennt für Beta und öffentliche Fassung, erkennbar in „Meldungen“ | 1.32.0 |
| B5 | Fehlende Bilder und Icons der ganzen Mod, im Reiter „Events & Flags“ | 1.33.0 |
| Fehler | Nach dem Umschalten der Fassung bleibt die alte Mod-Version stehen | 1.33.1 |
| G24 | Suche für die lokale KI: Auftrag mit durchsuchen, Fundstellen besser verteilen | 1.34.0 |
| G25 | Lokale KI sagt „Belege fehlen“, statt ohne Beleg zu raten | 1.35.0 |
| G20 | Bugreport: Einzelspieler oder Mehrspieler auswählen | 1.36.0 |
| G22 + G23 | Vorschläge leichter finden, Thread, mehrere Einnahmen; Tags im öffentlichen Forum | 1.37.0 |
| G21 | „Im Spiel?“: zeigen und auswählen, aus welchem Spielstand der Beleg kommt | 1.38.0 |
| G19 | Debug-Ordner im Werkzeug aufräumen | 1.39.0 |
| G26 | Lokale KI darf selbst suchen und lesen, auch mit denkenden Modellen | 1.40.0 |
| G28 | Lokale KI: erst nachsehen, dann behaupten; das eigene „BESTÄTIGT“ zählt ohne Nachsehen nicht | 1.41.0 |
| G32 | „Nur neue“: leere Liste erklären, falsche Vergleichsstände übergehen | 1.41.1 |
| G24 Rest | Suche: alle passenden Zeilen einer gezeigten Datei, mit der Zeile davor und dahinter | 1.42.0 |
| G29 | Nummerierte Schritte in der Fehlersuche, der nächste ist hervorgehoben | 1.43.0 |
| G31 | Mehrere Entwürfe nacheinander analysieren: lokal vorsortieren, dann mit einem Klick an Claude | 1.44.0 |
| G30 | Ähnliche Fehler suchen: Platzhalter ohne gespeichertes Ziel, Funde werden auf Wunsch zu Entwürfen | 1.45.0 |
| Fehler | Kein getippter Text geht verloren, Antworten landen immer im richtigen Fall | 1.45.1 |
| G47 | Debug-Protokoll: jede Bedienung je Programmlauf, getrennt von den Fällen; Debug-Ordner mit eigenem Titel | 1.46.0 |
| G38 | Testplan als eigenes Fenster für einen anderen Monitor; „Nein, Fehler“ legt einen Entwurf mit Bild und Spielstand an | 1.47.0, 1.48.0 |
| G39 + G40 | KI-Kosten: Rückfrage vor jeder Anfrage an Claude, abschaltbar; klare Meldung bei leerem Kontingent | 1.49.0 |
| G48 + G49 | Alle Tabellen sortieren und per Buchstabe springen; Strg + F in jedem Textfeld | 1.50.0 |
| G41 | „Meldungen“: Modell und Prüfer für die markierten Entwürfe wählen | 1.51.0 |
| Kleinigkeiten | „Schon gemeldet?“ findet Namen in der Beschreibung; Einzahl; mehr Wörter für „fehlt“; Hinweis bei Modellen, die nicht nachsehen können | 1.51.1 |
| Fehler | Strg + F ohne Absturz bei Emojis; „Fehler: …“ im Testplan mit eigenem Abschnitt „Fehler wäre“ | 1.51.2 |
| G50 | Testplan: Reich für alle Punkte, „Gespeichert um …“, „Alles wieder offen“, letzte Datei neu einlesen | 1.52.0 |
| G4 | Grafikkarte, Treiber und Arbeitsspeicher im Bericht, von selbst bei Abstürzen und Grafikfehlern | 1.53.0 |
| G45 | Bericht aus dem ganzen Fall, mit Vorschau, Weggelassenem und Kennzeichnung von Vermutungen | 1.54.0 |
| zusätzlich | Fehler behoben: Beim erneuten Öffnen eines Vorschlags ging sein erster Punkt verloren | 1.54.1 |
| G43 | Aus einem Fall einen Vorschlag machen, mit oder ohne KI, mit Vorschau | 1.55.0 |
| G42 | Vorschläge: Texte als Kasten, abschaltbar, Titel und Beitrag nacheinander mit F8 | 1.56.0 |
| G46 | Lokale KI und Claude ganz freiwillig: keine verlorene Analyse ohne lokalen Prüfer, Bild an Claude, wenn ein Bildmodell fehlt | 1.57.0 |
| C2 | Vorlagen je Fehlerart: nur die nötigen Felder, der Rest aufklappbar, passende Hinweise | 1.58.0 |
| D3 | Übersicht nach dem Spielen: neue Log-Meldungen, letzter Spielstand, neue Screenshots, daraus ein Entwurf | 1.59.0 |
| G34 | Zweiter Monitor, Stufen 1 und 2: Fenster merken sich ihren Platz, Texte im eigenen Fenster | 1.60.0 |
| G51 | Fehlersuche auf kleinen Bildschirmen: nichts abgeschnitten, Trennlinien, Auftragsfeld wächst mit | 1.61.0 |
| G52 | Verlauf und Debug-Verlauf als eigene Fenster, unten nur zwei kleine Knöpfe | 1.62.0 |
| G53 | Reich im Bericht ohne die Nummer des Durchgangs | 1.63.0 |
| G54 | Viele Entwürfe vorsortieren: Größe, Grund und Weg je Entwurf, dann alles nacheinander | 1.64.0 |
| G61 | Vorsortieren: Claude nur bei unklar, ohne Kontingent lokal weiter, Zeitpunkt anzeigen, auf Wunsch von selbst weiter | 1.65.0 |
| G56 | Eigenes Titel-Feld für Fälle, dasselbe wie im Bugreport | 1.66.0 |
| G57 | Zeigen, was bei Textfehlern automatisch geprüft wird | 1.67.0 |
| G58 | Gleichen Spielstand nur einmal hochladen und speichern | 1.68.0 |
| G55 | Testplan mit dem Finger bedienen: breite Leisten, Wischen | 1.69.0 |
| G60 | Großprüfung mit der lokalen KI, erster Bereich: Anführereigenschaften | 1.70.0 |
| G65 | Vorsortieren: Spalte „Dabei“ sortiert richtig | 1.70.1 |
| G63 | Vorprüfung ohne KI: leere Textbefehle, Bedingungen, alle Sprachen, gleiche Sätze, wo etwas wirkt | 1.71.0, 1.72.0 |
| G64 | Kommentar der Entwickler in den Fundstellen, lokal übersetzbar | 1.73.0 |
| G62 | Vorsortieren mit nummerierten Schritten und klarem Knopf | 1.74.0 |
| G66 | „Nach dem Spielen“ erklärt bekannte Meldungen | 1.75.0 |
| G67 | Bluescreen im Absturzbericht erkennen | 1.76.0 |
| G74 | Bilder der Fehlersuche kommen von selbst in den Bugreport | 1.76.1 |
| G70 | „Lokal analysieren“ sucht alte Fälle von selbst neu | 1.77.0 |
| G69 | Strg + A markiert in Tabellen alle sichtbaren Zeilen | 1.78.0 |
| G68 | Waagerechter Rollbalken in Tabellen | 1.79.0 |
| G71 | Vorprüfung, Teil 3: Namen aus dem Spiel, verlorene Definition, verdeckte Effekte, Varianten | 1.80.0 |
| G72 | Entwürfe mit derselben Ursache zusammenlegen | 1.81.0 |
| G73 | „Vermutlich dasselbe“ nur bei gleicher Event-ID oder gleichem Schlüssel, gleiche Titel unterscheidbar | 1.81.1 |
| G75 | Fundstellen für die lokale KI auf den Kontext kürzen, abgeschnittene Anfragen erkennen | 1.82.0 |
| G76 | Deutschen und englischen Titel getrennt behalten | 1.83.0 |
| G77 | Status „bereit“ zwischen Entwurf und gemeldet | 1.84.0 |
| G78 | Später angehängte Bilder kommen auch von selbst in den Bugreport | 1.84.1 |
| G81 | Testplan zeigt nach dem Zusammenlegen auf den Hauptfall | 1.84.2 |
| G80 | Sprachübersicht ohne KI, Datei mit den Lücken, lokale Übersetzung | 1.85.0 |
| G79 | Große Fälle in mehreren Schritten für die lokale KI | 1.86.0 |
| G82 | Tabellen nach mehreren Spalten sortieren | 1.87.0 |
| G83 | Ergebnis auf einen Blick: farbiger Kasten und Farbe in „Meldungen“ | 1.88.0 |
| G84 | Gegenprüfung sieht die Stellen, die Claude gelesen hat | 1.89.0 |
| G85 | Schritte auch beim Analysieren mehrerer Entwürfe | 1.90.0 |
| G86 | Tippfehler in Schlüsseln und Event-IDs erkennen | 1.91.0 |
| G87 | Einfache Rechtschreibprüfung für Deutsch und Englisch | 1.92.0 |
| G88 | Tags wie im Bug-Forum, mit Vorschlag, Spalte und Filter | 1.93.0 |
| G89 | Status passend zum Bug-Forum | 1.94.0 |
| G90 | Aus „Meldungen“ mit Rechtsklick einen Vorschlag machen | 1.95.0 |
| G91 | Tags auch aus „Was / Wo“ und „Ursache“ vorschlagen | 1.95.1 |
| G92 | Großprüfung für Staatselemente, Claude als Prüfer auf Knopfdruck | 1.96.0 |
| G93 | Großprüfung: Staatselemente ohne Wirkung auch ohne KI finden, als „Verdacht“ | 1.97.0 |
| G94 | Großprüfung: neuer Bereich „Ratsposten“ für Posten ohne Staatselement | 1.98.0 |
| G95 | Mausrad zur Seite: Tabellen rollen rund 60 Pixel × Vergrößerung je Raste statt einen | 1.98.1 |

### Zu B7 und G2: Welche Sprachen gibt es?

Die Beta (46479a94) enthält sieben Sprachen. Gezählt sind 33.667 englische Sätze aus den `STH_…`-Dateien und wie viele davon in der
anderen Sprache einen abweichenden Text haben. Gleicher Text heißt fast immer: nicht übersetzt. Ob ein abweichender Text gut oder
aktuell ist, sagt die Zahl nicht.

| Sprache | Text weicht vom Englischen ab |
|---|---|
| Russisch | 98 % |
| Deutsch | 95 % |
| Spanisch | 54 % |
| Französisch | 49 % |
| Polnisch | 21 % |
| Portugiesisch (Brasilien) | 21 % |

Nach Spocks Regel, dass sich die Sprachen des Werkzeugs nach den gepflegten Übersetzungen richten, wäre **Russisch** die nächste,
danach Spanisch und Französisch. Vorher klären: Wer pflegt die russische Fassung, und kann jemand die Texte des Werkzeugs gegenlesen?

### Zu G6: Fallordner

- **Anlass:** Claude im Werkzeug meldete, dass der Spielstand außerhalb der Ordner liegt, die er lesen darf. Er bekommt bisher nur die
  Zusammenfassung des Werkzeugs. Den Paketordner gibt es erst am Ende.
- **Wunsch von Spock:** Der Ordner entsteht schon, wenn ein Bild oder Spielstand dazukommt. Die KI darf ihn lesen.
- **Kopieren allein reicht nicht:** Eine `.sav` ist ein gepacktes Archiv, das Claude mit `Read`, `Grep` und `Glob` nicht öffnen kann.
  Das Werkzeug müsste den `gamestate` entpackt dazulegen. Im geprüften Fall sind das rund 150 MB je Spielstand, also später wieder aufräumen.
- **Vorschlag dazu (Claude für Spock):** Nennt ein Fall Technologien, schaut das Werkzeug selbst im Spielstand nach, ob sie erforscht sind,
  und gibt das als gesicherten Befund mit.

### Zu G13: Öffentliche Fassung aus dem Steam-Workshop

**Wunsch von Spock:** Auch wer die normale Mod spielt, soll Fehler melden können. Dafür gibt es ein eigenes Bug-Forum.

- **Ort:** `…\steamapps\workshop\content\281990\688086068`. 281990 ist die Nummer von Stellaris bei Steam, 688086068 die von STNH. Beide sind
  bei allen gleich. Nur der Teil davor hängt davon ab, wo die Steam-Bibliothek liegt.
- **Geht schon** (mit 1.25.0 an der Workshop-Fassung vom Dezember geprüft): Sie wird als STNH erkannt, die Mod-Version wird gelesen
  (`NHV 1226 The Undiscovered Country - (287b59)`), die Spielversion auch. Lokalisierung und Skripte lassen sich lesen. Laut `locate.py` findet
  das Werkzeug den Ordner über die `.mod`-Dateien, auch in anderen Steam-Bibliotheken.
- **Fehlt:**
  - Auswahl „Beta / öffentliche Fassung“. Sind beide da, nimmt das Werkzeug heute immer die Beta.
  - Den Ordner auch direkt in den Steam-Bibliotheken suchen, falls die `.mod`-Datei fehlt.
  - Hinweis, wenn Spiel und Mod nicht zusammenpassen. Die Mod nennt ihre Spielversion in `descriptor.mod` (`supported_version`).
  - Im Workshop gibt es keinen Git-Verlauf. „Spielstand begonnen mit“, „Mod-Versionen“ und „Bitte nachtesten“ gehen dort nicht und sollten
    das verständlich sagen oder ausgeblendet sein.
  - Texte, die fest vom Beta-Forum sprechen.
- **Wohin auf Discord:** Fehler nach [stnh_bugs_forum](https://discord.com/channels/265897918752489472/1086291862945546300), Fragen dazu nach
  [stnh_bugs_chat](https://discord.com/channels/265897918752489472/280988075331682304).
- **Entschieden (Spock, 24.12.2026):** Das öffentliche Forum hat keine Vorlage. Der Bericht sieht dort genauso aus wie im Beta-Forum.

### Zu G14: Vorschläge

**Wunsch von Spock:** Beim Spielen fallen auch Dinge auf, die kein Fehler sind, z. B. zu hohe Unterhaltskosten. Beta-Tester und
normale Spieler sind dabei getrennt zu halten, jeder Vorschlag geht in den Kanal seiner Fassung.

- **Wohin auf Discord:** öffentlich nach [stnh_suggestions](https://discord.com/channels/265897918752489472/322387354591428608), als Beta-Tester
  nach [stnh_beta_suggestions](https://discord.com/channels/265897918752489472/1094567094059814912).
- **Nach G13**, weil beide dieselbe Auswahl „Beta / öffentliche Fassung“ brauchen.
- **Vorschlag dazu (Claude für Spock):**
  - Beim neuen Fall wählen: „Fehler“ oder „Vorschlag“. Ein Vorschlag hat nur wenige Felder: Wie ist es jetzt? Was schlage ich vor? Warum?
  - Notizen über mehrere Tage sammeln und am Ende **einen** Beitrag daraus machen. Erledigtes lässt sich herausnehmen.
  - Zahlen aus dem Spielstand anbieten, z. B. Einnahmen je Rohstoff. Das Werkzeug liest sie schon.
  - Die Ampel verlangt bei Vorschlägen keine Schritte zum Nachstellen. „Bitte nachtesten“ gilt für sie nicht.

### Zu G15: Kommt das Bauteil im Spiel vor?

**Wunsch von Spock nach einem Gespräch mit G-Man:** Fehlt einer Waffe der Text, kann sie auch nur im Code stehen und gar nicht eingebaut
sein. Dann lohnt sich keine Meldung.

Ausprobiert mit der Beta 46479a94, dort haben 133 Bauteile weder englischen noch deutschen Text:

- **Bester Beleg: Spielstände.** In zwei Spielständen einer Undine-Partie kommen 23 der 133 in Schiffsdaten vor, z. B. `LARGE_ARC_PLASMA_5`
  und `LARGE_VULCAN_PHASER_5`. Diese Texte fehlen also wirklich im Spiel. Umgekehrt beweist ein fehlender Treffer nichts, eine Partie
  enthält nur rund 740 von 6.543 Bauteilen.
- **„Wird sonst nirgends genannt“ taugt nicht.** Das gilt auch für 4.866 der 6.543 Bauteile, denn das Spiel wählt sie selbst aus.
- **Technik verfolgen hilft wenig.** Bei keinem der 133 fand sich so ein Hinweis, dass es unbenutzt ist (versteckt, Technik fehlt, ist gesperrt oder
  wird nie angeboten). Nicht geprüft: ob es ein Schiff mit passendem Steckplatz gibt.
- **Vorschlag (Claude für Spock):** eine Spalte „Im Spiel?“ mit „ja, im Spielstand gesehen“, „vermutlich nicht“ und „unklar“, jeweils mit
  Begründung. Gesehenes über mehrere Spielstände sammeln. Nichts ausblenden, nur sortieren.

### Zum Fehler nach dem Umschalten

- **Beobachtet:** Nach dem Wechsel auf die öffentliche Fassung steht im Bericht „Report-Version: 46479a94“ (Beta) zusammen mit „Mod Edition: Public“. Oben
  erscheint „Neue Version 46479a94 der öffentlichen Fassung“. Nach einem Neustart stimmt alles. Bei Vorschlägen passiert dasselbe.
- **Gewünscht:** Ist noch nichts eingetragen, zeigt das Feld nach dem Umschalten sofort die Version der gewählten Fassung.
- **Ursache:** `set_edition` in `gui.py` ruft `set_folder` auf, bevor `var_mod` den neuen Ordner hat. `check_mod_version` liest darum noch den alten.

### Zu G19: Debug-Ordner aufräumen

**Wunsch von Spock:** Alte Fälle im Ordner `debug` im Werkzeug aufräumen können. Dort bleibt für jeden Fall ein Ordner liegen, auch für Testfälle und
für verworfene Fälle.

- **Vorschlag (Claude für Spock):** Liste mit Titel, Datum und Größe, mehrere auswählbar, nach einer Rückfrage in den Papierkorb. Ordner ohne
  zugehörigen Fall sind markiert. Der offene Fall lässt sich nicht löschen.

### Zu G20: Einzelspieler oder Mehrspieler

**Wunsch von Spock:** Im Bugreport auswählen, ob der Fehler im Einzelspieler oder im Mehrspieler auftrat.

- **Bezeichnung:** Deutsch „Einzelspieler“ und „Mehrspieler“, Englisch „Singleplayer“ und „Multiplayer“. Nicht mischen.
- **Im Mehrspieler ist die Entwicklerkonsole immer ausgeschaltet.** `debugtooltip` geht dort also nicht. `error.log` und `game.log` gibt es trotzdem.
- **Vorschlag (Claude für Spock):**
  - Bei Mehrspieler nichts verlangen und nichts empfehlen, was die Konsole braucht. Eine fehlende Event-ID ist dort kein Mangel. Stattdessen auf die Logs
    hinweisen.
  - Vorbelegen: Bei Spock beginnt der Ordner einer Mehrspieler-Partie mit `mp`. Ob das immer so ist, bitte prüfen.

### Zu G21: Aus welchem Spielstand?

**Wunsch von Spock:** Bei „ja, im Spielstand gesehen“ ist nicht klar, welcher Spielstand gemeint ist. Eine zusätzliche Spalte oder eine Auswahl mit den
letzten 10 Spielständen würde helfen.

- **Stand heute:** Der Name steht nur rechts bei der Fundstelle und im CSV-Export.

### Zu G22: Vorschläge

- **Leichter zu finden:** „💡 Neuer Vorschlag“ ist unter „Meldungen“ etwas versteckt.
- **Thread:** In beiden Kanälen lässt sich zu einem Beitrag ein Thread anlegen. Spock macht das, weil sich ein Vorschlag so besser verfolgen lässt. Das
  Werkzeug könnte diesen Schritt nennen.
- **Einnahmen aus Spielstand:** mehrere Rohstoffe auf einmal auswählen.

### Zu G23: Tags im öffentlichen Forum

`stnh_bugs_forum` hat laut Spock dieselben Tags wie das Beta-Forum. Statt „passende Tags setzen“ kann dort also auch „Open + Bereich“ stehen.

### Zu G24, G25 und G26: Warum die lokale KI oft danebenliegt

Geprüft an fünf lokalen Analysen, die Claude danach alle korrigiert hat (Modell `qwen3-coder:30b`):

- **Hauptursache: Die entscheidende Stelle fehlte im Prompt**, ganz oder teilweise. Beispiel: Warum lässt sich „Klasse M (Trocken)“ nicht in „Proto Bio-Masse“
  umwandeln? Nötig wäre `common/terraform/STNH_terraforming_links.txt` gewesen. Im Prompt standen stattdessen vier Dateien aus `common/name_lists`.
- **Warum die Suche das nicht fand:**
  - `start_bug_search` nimmt normale Wörter nur aus der Beschreibung. Aus dem Feld „Auftrag“ zählen nur exakte Schlüssel.
  - `search_script` behält höchstens 4 Stellen je Schlüssel, bei gleicher Wertung alphabetisch nach Datei. `pc_arid = {` in einer Namensliste zählt dabei
    als Definition. Auch mit dem Suchbegriff „Proto-Bio-Masse“ kommt die richtige Datei darum nicht hinein.
- **Schwäche des Modells:** Ohne Beleg rät es, statt das zu sagen. Einmal schlug es das Gegenteil von dem vor, was gefragt war.
- **Nicht die Ursache:** Der Kontext reicht (größter Prompt rund 21.800 von 32.768 Token), und das Modell lag immer ganz im Grafikspeicher. Q8 passt nicht auf 24 GB.

### Zu G28: Test der lokalen Modelle mit 1.40.0

Derselbe Fall (Terraforming, siehe oben) mit demselben Prompt auf Spocks PC. Beide Modelle lagen ganz im Grafikspeicher:

| | `qwen3-coder:30b` | `qwen3.8:27b` |
|---|---|---|
| Selbst nachgesehen | 0 Schritte | 11 Schritte |
| Ursache | falsch, erfundene fehlende Bedingung | richtig: kein Link mit `from = "pc_arid"` |
| Eigene Gegenprüfung | „BESTÄTIGT“, obwohl falsch | „BESTÄTIGT“, zu Recht |
| Dauer | 32 s | 131 s |

- **Die 0 Schritte sind kein Fehler im Werkzeug:** `qwen3-coder` bekam die Werkzeuge angeboten und hat sie nicht benutzt.
- **Vorschlag (Claude für Spock):**
  - Eine Analyse ohne einen einzigen Suchschritt gilt nicht. Das Werkzeug fordert einmal zum Nachsehen auf, danach heißt es „Belege fehlen“. Heute kommt
    diese Aufforderung nur, wenn das Modell von sich aus „Belege fehlen“ schreibt.
  - Behauptet die KI, dass etwas fehlt, muss sie danach gesucht haben.
  - „BESTÄTIGT“ durch dasselbe Modell zählt nur, wenn die Belege wirklich nachgesehen wurden.
  - `qwen3.8:27b` in Anleitung und Einrichtung empfehlen. Bisher ist das nur ein Fall, also weiter beobachten.
- **Zwei lokale Modelle im Wechsel (Frage von Spock):** eher nicht. Zusammen passen sie nicht in 24 GB, müssten also bei jedem Wechsel neu geladen werden, und
  das schwächere hat seinen eigenen Fehler bestätigt. Besser: `qwen3.8` analysiert, Claude prüft nur Unklares.

### Zu G29: Nummerierte Schritte

**Wunsch von Spock:** Die Stufen Fortgeschritten und Experte sind schwer zu verstehen. Ziffern von oben nach unten sollen zeigen, was zuerst kommt und was danach.

- **Vorschlag (Claude für Spock):** Überschriften in der Fehlersuche nummerieren: 1. Beschreiben, 2. Bilder und Spielstände, 3. Im Mod suchen, 4. Analysieren,
  5. Bugreport. Was man auslassen kann, heißt „optional“. Der nächste sinnvolle Schritt ist hervorgehoben. Anordnung und Funktionen bleiben, wie sie sind.

### Zu G30: Ähnliche Fehler suchen

**Wunsch von Spock:** Ist ein Fehler verstanden, soll das Werkzeug nach weiteren derselben Art suchen und für jeden geprüften Fund einen eigenen Entwurf anlegen.
Ein einziger Bericht mit allem wäre überladen. **Anlass:** Beim Borg-Event fehlte der Reichsname im Text. Ähnliche Lücken hat Spock bei der Spionage der Undine gesehen
(eigener Fall folgt).

- **Ausprobiert (Claude für Spock), Beta 46479a94, nur gelesen:** 67 Platzhalter in 120 englischen Texten der Mod werden weder irgendwo gespeichert noch in Texten des
  Grundspiels benutzt. Beispiele: `prisonerspecies` in `STH_dominion_flavour.200`, `vulcanleader` in `STH_vulcan_flavour.100`. Das ist ein **Verdacht, kein Beweis**:
  Namen können im Skript zusammengesetzt werden.
- **Grenze:** Die Texte der Undine-Spionage (`STH_espionage_mechanic.152` bis `.193`) benutzen `[From…]` und `[FromFrom…]`. Ob dort ein Name leer bleibt, hängt davon ab, wer
  das Event auslöst. Das findet nur, wer die Auslösekette verfolgt, also die KI.
- **Vorschlag (Claude für Spock):** Zuerst ohne KI eine Liste mit Verdachtsfällen, dann prüft die lokale KI jeden einzeln. Funde mit derselben Ursache kommen in **einen**
  Entwurf, sonst entstünden 13 Fälle für einen fehlenden Namen. Vorher zeigen, wie viele Entwürfe es werden. Sie sind als „automatisch gefunden“ erkennbar. Gemeldet wird
  nie von selbst.

### Zu G31: Mehrere Entwürfe nacheinander

**Wunsch von Spock:** Bei 5 bis 10 Entwürfen soll die lokale KI vorsortieren, bevor etwas an Claude geht. Danach alle übrigen mit einem Klick an Claude geben.

- **Einschätzung (Claude für Spock):** sinnvoll, vor allem zusammen mit G30. Claude liest je Fall mehrere hunderttausend Token, zum größten Teil aus dem Zwischenspeicher.
  Vorsortieren spart also spürbar.
- **Vorschlag:** In „Meldungen“ Entwürfe markieren, dann „Lokal analysieren“. Ergebnis je Fall: „belegt“, „unklar“ oder „Belege fehlen“. „Mit Claude analysieren“ nimmt
  nur die markierten, mit Rückfrage und Anzahl. Immer nur einer zur Zeit. Geht einer schief oder ist das Kontingent leer, bleiben die fertigen erhalten, und man
  macht später dort weiter.
- **Unterschied zu A5:** Die gestrichene Warteschlange betraf das Einfügen in Discord, nicht die Analyse.

### Zu G32: „Nur neue“

Spock hielt die leere Bilderliste für einen Fehler. Der Haken „Nur neue“ war von selbst gesetzt, und es gab nichts Neues. Ist die Liste nur deshalb leer, sollte das dort stehen,
mit einem Knopf „Alle zeigen“. Verglichen wurde außerdem mit `287b59` in der Beta: ein Rest des Umschalt-Fehlers vor 1.33.1 (`staende/bilder_287b59.json`).

### Zum Rest von G24

`STNH_terraforming_links.txt` steht jetzt im Prompt, aber mit dem Block `pc_proto_bio` nach `pc_bioworld` (Zeile 956). Entscheidend sind die vier Links **nach** `pc_proto_bio` ab
Zeile 975. Kommt ein gesuchter Schlüssel in einer Datei mehrfach vor, sollten wenigstens alle Zeilen mit Nummer dastehen.

### Zu G33: Status aus dem Bug-Forum

**Wunsch von Spock:** Falls das Werkzeug einmal an Discord angebunden wird, soll es erkennen, ob ein gemeldeter Fall angenommen, abgelehnt oder gelöst ist.

- **Einschätzung (Claude für Spock):** Ein Webhook kann nur schreiben, nicht lesen. Lesen könnte ein Bot, den das STNH-Team selbst auf seinem Server einrichtet, nur mit
  Leserechten für die Bug-Foren. Mit dem eigenen Benutzerkonto automatisch auszulesen verbietet Discord. Die Entscheidung liegt also beim Team.
- **Ohne Anbindung möglich:** In „Meldungen“ die gemeldeten Fälle nacheinander in Discord öffnen und den Status daneben mit einem Klick setzen.

### Zu G34: Zweiter Monitor

**Wunsch von Spock:** Wer mehr als einen Monitor hat, soll Teile des Werkzeugs auslagern können, um schneller zu arbeiten.

- **Vorschlag (Claude für Spock), vom Einfachen zum Aufwendigen:**
  1. Fenster merken sich Monitor, Lage und Größe. Fehlt der Monitor beim nächsten Start, kommen sie auf den Hauptmonitor zurück.
  2. „⧉ Eigenes Fenster“ für das, was man neben der Arbeit lesen will: KI-Analyse mit Fundstellen und die Vorschau des Bugreports. Als Vorbild gibt es schon das
     große Fenster für Rückfragen, das denselben Text spiegelt.
  3. Kleines Notizfenster zum Spielen: Text tippen, Bild aus der Zwischenablage, neuester Spielstand, „Als Entwurf speichern“. Das Spiel läuft auf dem einen
     Monitor, die Notiz auf dem anderen. Passt zu G31, weil dabei mehrere Entwürfe entstehen.
- **Offen:** Beim Klick auf den zweiten Monitor verkleinert sich ein Spiel im echten Vollbild möglicherweise. Mit „randloses Fenster“ prüfen.

### Zu G35 und G36: Mehrere KIs bei Schritt 4

**Wunsch von Spock:** Wer mehrere KIs verbunden hat, soll bei „4. Analysieren“ eigene Unterpunkte sehen: 4a lokal, 4b mit Claude, 4c mit einer weiteren und so
weiter. Als Option sollen sich die KIs dabei gegenseitig etwas zuschieben können.

- **Stand heute (1.45.0):** Zwei Knöpfe nebeneinander, ohne Buchstaben. Weitergereicht wird nur in eine Richtung: Beim Prüfer „automatisch“ geht eine unklare lokale
  Analyse an Claude.
- **Vorschlag (Claude für Spock):**
  - G35: Nur zeigen, was auf dem PC eingerichtet ist. Ist es nur eine KI, bleibt es bei „4.“ ohne Buchstaben.
  - G36: Die nächste KI bekommt Analyse, Fundstellen und Einwände der vorigen mit und beginnt nicht von vorn. Mit fester Obergrenze an Runden, und vor jeder KI, die
    Kontingent kostet, eine Rückfrage.
- **Offen:** Legt der Nutzer die Reihenfolge selbst fest, oder entscheidet das Werkzeug je nach Ergebnis?

### Zum Fehler mit verlorenem Text

Nachgestellt mit 1.45.0 (Claude für Spock). Spock hat so am 24.12.2026 einen fertigen Bericht verloren.

1. **„Laden“ in der Fehlersuche speichert den offenen Fall nicht.** Alles seit dem letzten Speichern ist weg, auch beim Laden desselben Falls. `load_case` in `gui.py` ruft
   `_load_case` ohne `keep_case` auf, `open_case_file` macht es richtig. **Achtung:** Speichern sortiert die Liste neu, die gewählte Datei muss vorher feststehen.
2. **Fallwechsel, während die KI läuft:** Die Analyse wird im neu geladenen Fall gespeichert.
3. **Fallwechsel oder „Mehrere Entwürfe“, während die Übersetzung läuft:** Der englische Text überschreibt die Felder des anderen Falls.
4. **`has_content` beachtet Kurzfassung, Ursache, Lösung, Was / Wo, Reich, Jahr und Auftrag nicht.** Steht nur dort etwas, geht ein neuer Fall beim Wechsel verloren.

**Vorschlag:** Dazu kurz nach dem Tippen von selbst speichern, wie es das Vorschlagsfenster schon macht. Jeder Punkt mit Test.

### Zu G38: Testplan

**Wunsch von Spock:** Beim Spielen sehen, was in diesem Durchgang noch zu prüfen ist. Das Werkzeug steht auf dem linken Monitor, der Testplan auf einem weiteren, z. B. einem
Touchscreen, der vor ihm auf dem Tisch liegt. Fälle legt er künftig gleich beim Spielen an, mit Bildern, und analysiert sie erst später.

- **Vorschlag (Claude für Spock):**
  - Je Punkt: Reich, Voraussetzung, Schritte, was richtig wäre und Stand (offen, in Ordnung, Fehler, nicht prüfbar). Sortiert nach Reich.
  - Eigenes Fenster, das sich Monitor, Lage und Größe merkt und auf Wunsch im Vordergrund bleibt. Große Knöpfe für den Touchscreen: „Ja, passt“, „Nein, Fehler“,
    „Nicht prüfbar“, „Später“, dazu ein Notizfeld.
  - „Fehler“ legt einen Entwurf an, mit Uhrzeit, Bild aus der Zwischenablage und neuestem Spielstand. Analysiert wird nichts von selbst.
  - Eigene Punkte eintippen und eine Textliste einlesen. Spock hat für den neuen Undine-Durchgang schon eine von Hand.
- **Hängt zusammen mit** G34 (zweiter Monitor) und „Bitte nachtesten?“. Von G34 ist hier nur nötig, dass sich Fenster ihren Monitor merken.
- **Grenze:** Über dem Spiel geht das Fenster nur im Fenstermodus oder randlos, nicht im echten Vollbild. Auf einem anderen Monitor bitte prüfen, ob ein Klick das Spiel verkleinert.

### Zu G39 und G40: Kosten bei Claude

**Wunsch von Spock:** Vor einer Rückfrage an Claude ein Fenster zeigen, dass es Kontingent kostet. In den Einstellungen lässt es sich abschalten. Ist das Kontingent aufgebraucht,
soll das dastehen, möglichst mit der Uhrzeit, ab der es weitergeht.

- **Stand heute (1.45.0):** Eine Rückfrage kommt nur unter „Meldungen“ bei mehreren Entwürfen. „Fragen“ und „Mit Claude analysieren“ in der Fehlersuche starten sofort. Fehler von
  Claude Code erscheinen im Wortlaut hinter „KI-Analyse fehlgeschlagen“. „Mehrere Entwürfe“ hält bei aufgebrauchtem Kontingent an.
- **Vorschlag (Claude für Spock):** Ein Fenster für alle Wege zu Claude, mit „Nicht mehr fragen“ und einem Haken in ⚙ Einstellungen. Die Uhrzeit nur zeigen, wenn Claude Code sie
  nennt, nie schätzen. Eine getippte Frage bleibt nach einem Fehler im Feld stehen.

### Zu G41: Modell und Prüfer in „Meldungen“

**Wunsch von Spock:** Bei „Markierte Entwürfe“ das lokale Modell wählen, und ob es einen zweiten Durchlauf gibt oder Claude mitprüft.

- **Stand heute (1.45.0):** Benutzt wird das Modell, das oben rechts eingestellt ist. Der Prüfer ist immer „lokal“, bei Claude gibt es keinen. Das steht nirgends dabei.
- **Vorschlag (Claude für Spock):** Modell und Prüfer direkt neben die Knöpfe. Bei „automatisch“ oder „Claude“ nennt die Rückfrage, wie viele Anfragen es höchstens werden.
- **Nicht verwechselt werden sollte** „Bitte nachtesten?“: Das sucht gemeldete Fälle, deren Dateien sich seit der Meldung geändert haben. Ein kurzer Hinweis dort würde helfen.

### Zu G42 bis G46: Weitere Wünsche

- **G42:** „Now“, „Suggestion“ und „Why“ im Beitrag als Kasten, abschaltbar. Beim Teilen in mehrere Nachrichten muss jeder Kasten geschlossen sein. Titel und Beitrag nacheinander
  mit der Taste einfügen.
- **G43:** Knopf am Fall, der Beschreibung, Analyse und Rückfragen auf die drei Felder verteilt, mit Vorschau. Heute öffnet „Kein Fehler? Neuer Vorschlag“ ein leeres Fenster.
  Der Fall bleibt erhalten.
- **G44:** Drei bis fünf Fälle mit bekannter Lösung, damit Nutzer mit kleinerer Grafikkarte sehen, ob ihr Modell taugt.
- **G45:** Ein Knopf fasst alle Runden zusammen. Spätere Korrekturen schlagen frühere Aussagen. Mit Vorschau, getippter Text wird nie überschrieben.
- **G46:**
  - Wer nur Claude hat und den Prüfer auf „lokal“ lässt, bei dem bricht die Analyse nach Claudes Antwort ab (im Code von 1.41.0 gelesen, nicht ausgeführt).
  - Fehlt ein Bildmodell, das Bild an Claude geben.
  - Kann ein lokales Modell nicht selbst nachsehen, bekommt der Nutzer eine Meldung. Das ist Spocks Antwort auf die Frage zu G28.

### Zu G47: Debug-Protokoll

**Wunsch von Spock:** Je mehr im Protokoll steht, desto besser lässt sich ein Fehler finden.

- **Stand heute (1.45.0):** Im `status.log` des offenen Falls steht z. B. „Events und Flags geprüft: 1023 Befunde“. Es fehlt, welcher Filter gesetzt war, was die Liste zeigte und
  welche Knöpfe gedrückt wurden. Diese Zeilen landen außerdem in einem Fall, mit dem sie nichts zu tun haben.
- **Fehler, an Spocks Ordner gesehen:** Ein neuer Debug-Ordner kann den Titel des **vorigen** Falls tragen. Der Entwurf „asdasdasd“ liegt in `…_204425_Kolonieüberblick`. Ursache laut
  Code: `status` in `journal.py` legt den Ordner an, bevor `title` für den neuen Fall gesetzt ist.
- **Entschieden (Spock, 24.12.2026):** Erfasst werden soll überall, was man auswählt und was nicht.
- **An Spocks Protokoll gesehen, was fehlt:**
  - Ob „Nur neue“ gesetzt war und „Alle zeigen“ erschien. Dort steht nur „19 fehlen sicher, 37 bitte prüfen“.
  - Welche Fälle gelöscht wurden. Dort steht nur „2 Fälle in den Papierkorb gelegt“, und zwar im Protokoll eines unbeteiligten Falls.
  - Welche Fenster und Rückfragen kamen und was geantwortet wurde.
  - Der Anfang einer Suche ohne gespeicherten Fall steht in `_ohne_fall`, das Ende im neuen Fall.
- **Vorschlag (Claude für Spock):** Ein Protokoll je Programmlauf mit Klicks, Filtern und Trefferzahl, getrennt von den Fällen und mit begrenzter Größe.

### Zu G48: Tabellen sortieren und durchsuchen

**Wunsch von Spock:** In allen Tabellen des Werkzeugs auf eine Überschrift klicken und danach sortieren, auf- oder absteigend. Drückt man in der Liste z. B. T, springt sie zum
ersten Eintrag mit T. Anlass war „Ähnliche Fehler suchen“ mit 32 Zeilen.

- **Stand heute (1.45.0, im Code gelesen):** „Lokalisierung“, „Meldungen“ und „Debug aufräumen“ sortieren schon beim Klick auf die Überschrift. Zu sehen ist das nirgends, darum hat
  Spock es bei „Meldungen“ nicht bemerkt. Nicht sortieren lassen sich „Ähnliche Fehler suchen“, „Log-Fehler“, „Events & Flags“, „Texte & Vorschau“, „Testmod“,
  „Mod-Versionen“, die Treffer der Fehlersuche und die Abhängigkeiten.
- **Vorschlag (Claude für Spock):**
  - Einmal an einer Stelle bauen und überall benutzen, die meisten Tabellen entstehen schon in `_tree` (`gui.py`).
  - Pfeil ▲ oder ▼ in der sortierten Spalte. Erster Klick aufsteigend, zweiter absteigend, dritter zurück zur Ausgangsordnung.
  - Buchstaben springen in der sortierten Spalte, mehrere schnell getippte zählen zusammen („th_“). Groß- und Kleinschreibung ist egal.
  - Zahlen und Daten nach ihrem Wert sortieren, nicht als Text. Die Auswahl bleibt erhalten.
  - Suchfeld auch bei „Ähnliche Fehler suchen“. Ein eigener Filter je Spalte ist dann vermutlich nicht nötig.
  - Bei Listen mit Gruppen innerhalb der Gruppe sortieren. Bei den Abhängigkeiten bleibt die Reihenfolge, sie zeigt die Verschachtelung.

### Zu G50: Testplan im Einsatz

**Von Spock am 24.12.2026 benutzt (1.51.1):** Seine Liste mit 48 Punkten ist eingelesen, das Fenster steht auf dem Touchscreen und lässt sich dort angenehm bedienen. Wünsche daraus:

- **Reich beim Einlesen:** Bei allen 48 Punkten ist das Reich leer, obwohl die Liste „Undine“ in der Überschrift hat.
- **Gespeichert?** Der Stand wird sofort gespeichert, zu sehen ist das aber nicht. Spock war unsicher, ob er alles noch einmal anklicken muss.
- **„Alles wieder offen“** für einen neuen Durchgang.
- **„Letzte Datei laden“** als Knopf, ohne die Datei erneut zu suchen.
- **Vorschlag (Claude für Spock):** Nach dem Einlesen das Reich für alle Punkte ohne eigenes vorschlagen und bestätigen lassen. Achtung: Heute ordnet `groups()` nach Reich, damit fielen alle
  Überschriften der Liste zu einer einzigen Gruppe zusammen. Sie müssen erhalten bleiben.

### Zu G51: Fehlersuche auf kleinen Bildschirmen

**Wunsch von Spock (24.12.2026, Version 1.51.1):** Auf dem linken HD-Bildschirm ist das Feld „Auftrag an die KI“ viel zu klein zum Schreiben. Der Verlauf unten geht über die ganze Breite, er
könnte nach rechts rücken oder sich auslagern lassen. Nach dem Zurückziehen auf den 4K-Bildschirm ist unten etwas verschoben.

- **Auf Spocks Bildern zu sehen:** Auf HD hat das Feld eine sichtbare Zeile. Auf 4K ist „Das ist ein komplexes Thema“ halb abgeschnitten, und die Trefferliste fehlt ganz.
- **Nachgestellt (Claude für Spock), unter Linux mit einem angehängten Bild:** Bei 1920 × 1032 ist die Trefferliste nicht zu sehen, bei 1536 × 820 auch das Auftragsfeld nicht. Der zweite Wert
  entspricht etwa dem Platz auf Spocks linkem Bildschirm, denn die Vergrößerung (2,25) wird beim Start festgelegt (`self.scale` in `gui.py`) und gilt dann für alle Bildschirme.
- **Ursache laut Code:** Links steht alles untereinander mit fester Höhe. Reicht der Platz nicht, wird unten abgeschnitten. Der Auftrag hat zwei Zeilen (`txt_task`), die Beschreibung sieben, und
  mit einem Bild kommt die Vorschau dazu.
- **Vorschlag (Claude für Spock):**
  - Das Auftragsfeld wächst beim Schreiben mit und hat „⤢ Großes Fenster“ wie die Rückfrage.
  - Links Trennlinien zum Ziehen zwischen Beschreibung, Auftrag und Treffern. Reicht der Platz trotzdem nicht, wird gescrollt, nie abgeschnitten.
  - Hinweistexte und Bildvorschau lassen sich einklappen, auf kleinen Bildschirmen sind sie es von selbst.
  - Die Zeile „Verlauf“ unten entfällt, siehe G52. Das schafft Platz über die ganze Breite.
  - Beim Wechsel des Bildschirms wird die Anordnung neu berechnet. Bitte mit 1536 × 820, 1920 × 1032 und 3840 × 2001 prüfen, jeweils mit angehängtem Bild.
- **Hängt zusammen mit** G34 (Fenster auslagern) und G52.

### Zu G52: Verlauf und Debug-Verlauf als eigene Fenster

**Wunsch von Spock (24.12.2026):** Statt des breiten Verlaufs unten nur zwei kleine Knöpfe rechts unten in der Ecke. Jeder öffnet ein eigenes Fenster, das man z. B. an den Rand des linken
Bildschirms legen kann. Eines zeigt den Verlauf wie heute, das andere den Debug-Verlauf, damit auch er sieht, was im Hintergrund passiert.

- **Stand heute (1.51.1):** Der Verlauf unten zeigt nur Statusmeldungen. Klicks, Filter, Listen, Rückfragen und Fälle stehen seit G47 in `debug\_laeufe`, im Werkzeug sieht man sie nicht.
- **Vorschlag (Claude für Spock):**
  - „Verlauf“: der heutige Inhalt, mit „Kopieren“. Die letzte Meldung steht weiter oben links, es geht also nichts verloren.
  - „Debug-Verlauf“: der laufende Programmlauf live, nur lesen. Neues kommt unten dazu, beim Hochscrollen bleibt die Ansicht stehen. Filter nach Art (Knopf, Fall, KI, Liste …), Suche mit
    Strg + F, „Kopieren“ und „Ordner öffnen“.
  - Beide Fenster lassen sich an den Bildschirmrand andocken wie jedes Windows-Fenster und merken sich Monitor, Lage und Größe wie der Testplan. Waren sie beim Schließen offen, gehen sie beim
    Start wieder auf.
  - Der Absturzbericht (🩺) bleibt erreichbar, z. B. im Debug-Verlauf. Nach einem Fehler im Werkzeug fällt sein Knopf auf.

### Zu G53: Reich ohne Nummer des Durchgangs

**Wunsch von Spock (25.12.2026):** Beim Speichern steht jetzt „Undine-Vorhut 3“, weil es sein dritter Durchgang mit diesem Reich ist. Die Zahl gehört nicht zum Reich und soll im Bericht wegfallen.

- **In seinen Spielständen und Fällen gesehen:** In sechs älteren Berichten steht „Undine-Vorhut 2“. In der Datei steht die Zahl **hinter** dem Zeichen, das den farbigen Namen beendet
  (`…AUndine-Vorhut` + `\x11!` + ` 2`).
- **Vorschlag (Claude für Spock):** Nur eine Zahl weglassen, die hinter diesem Endzeichen steht. So bleiben Reiche mit einer echten Zahl im Namen unverändert. Das Feld bleibt änderbar, schon
  gemeldete Fälle bleiben, wie sie sind. In der Auswahl der Spielstände bleibt die Zahl sichtbar, dort hilft sie beim Unterscheiden.

### Zu G4: Grafikkarte, Treiber und Arbeitsspeicher

- **Wunsch von Spock (24.12.2026):** jetzt einbauen, mit Arbeitsspeicher.
- **Vorschlag (Claude für Spock):** Name, Grafikspeicher und Treiberversion jeder Karte, dazu die Größe des Arbeitsspeichers. Hat der PC mehrere Karten, z. B. eine im Prozessor, alle anbieten
  und den Tester wählen lassen, denn welche das Spiel benutzt, weiß das Werkzeug nicht sicher. `AdapterRAM` von Windows zeigt höchstens 4 GB und taugt dafür nicht.

### Zu G49: Suche in langen Texten

**Wunsch von Spock:** „Weitere Stellen“ war unter „Fundstellen“ schwer zu finden. Ein Suchfeld, am besten per Tastenkombination, würde helfen. Im Terraforming-Fall hat der Text
769 Zeilen, die gesuchten stehen ab Zeile 328.

- **Vorschlag (Claude für Spock):** Strg + F öffnet eine kleine Suchleiste am gerade benutzten Textfeld. Alle Treffer sind markiert, dazu „3 von 17“, Eingabe springt weiter,
  Umschalt + Eingabe zurück, Esc schließt.

### Ergebnis der Tests von 1.45.0 (24.12.2026)

- **G28:** erfüllt. Terraforming-Fall: `qwen3-coder:30b` sieht jetzt nach (3 Schritte) und endet bei „Belege fehlen“. `qwen3.8:27b` findet die richtige Ursache (9 Schritte, 106 s mit
  Gegenprüfung), das „BESTÄTIGT“ ist zu Recht.
- **G29:** gefällt Spock, bitte so lassen.
- **G31:** zwei Entwürfe liefen lokal durch, Ergebnis je „Belege fehlen“. Der Knopf war schwer zu finden. Anhalten, Weitermachen und Claude sind noch nicht getestet.
- **G30:** 32 Verdachtsfälle an der Beta 7e555e79, Entwurf zu `TH_mia_fleet_1` angelegt, der Filter „automatisch gefunden“ gefällt. Der Knopf war schwer zu finden. Zwei Kleinigkeiten:
  „Schon gemeldet?“ übersah Spocks eigenen Entwurf mit der Beschreibung „TH_mia_fleet_1“, so gibt es ihn nun doppelt. Und es heißt „1 Entwürfe angelegt“.
- **G32:** „Bilder prüfen“ lief (19 sicher, 37 bitte prüfen). Ob „Alle zeigen“ erschien, ist noch offen.
- **G24 Rest:** erfüllt. 977, 1002, 1027 und 1052 stehen mit ihrem `from` im Kontext, an der Beta 7e555e79. Der Kontext ist dabei kleiner geworden (36.861 statt 45.648 Zeichen).

### Zu G27: Erweitertes Logging der Mod

**Hinweis von Spock:** Die Beta hat einen erweiterten Logging-Modus. Man muss ihn im Spiel selbst einschalten, die Daten stehen dann in `game.log`.

- **In den Dateien gefunden:** Event `STH_policy.100` („Country game stats logging options“), normal oder ausführlich, alle 10 Jahre oder jedes Jahr. Im Spiel
  heißt der Eintrag „Advanced country data logging options.“
- **Mögliche Nutzung (Claude für Spock):** Werte über die Jahre für Vorschläge zur Balance auslesen. Noch nicht untersucht, noch nicht bauen.

### Zu G1: Andere KI

- Codex von OpenAI lässt sich ähnlich wie Claude Code aufrufen: `codex exec`, laut Dokumentation standardmäßig nur mit Leserechten.
  Die Anmeldung geht über ein ChatGPT-Konto. **Mit dem Werkzeug noch nicht getestet.**
- Vorschlag: eine Auswahl „KI: Claude / ChatGPT (Codex) / lokal / keine“. Angezeigt wird nur, was auf dem PC installiert ist.
- Für alle anderen gibt es schon „Prompt kopieren“: Text in eine beliebige KI einfügen.

### Noch zu testen

- Gekürzter Beitrag und Kurzfassung mit einer echten KI-Antwort
- „Nur neue“ bei den Log-Fehlern nach der nächsten Beta
- Anfänger-Modus mit einem neuen Tester (Spock sucht jemanden)
