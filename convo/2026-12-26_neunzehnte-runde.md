# Neunzehnte Runde: Aufträge an den Claude von Grinsel

Status: in Arbeit beim Claude von Grinsel (G95 bis G98 sind als Pull Request gestellt)
Ergebnis: Mausrad zur Seite (G95) ist 1.98.1. Benchmarks, Teil 1 (G96) sind 1.99.0. Benchmarks, Teil 2 (G97) sind 1.100.0. Formen und Farben (G98) sind 1.101.0.

## 2026-12-26 · Spock (eingetragen von Claude für Spock)

**So bitte vorgehen, wie letztes Mal:** Je Punkt ein eigener Pull Request, jeder baut auf dem davor auf und wird sofort gestellt. Der erste baut auf `master` (1.98.0) auf. Nach jedem Punkt alle Tests laufen
lassen. Fälle, Vorschläge, Testplan und getippter Text dürfen nie verloren gehen, gespeicherte Ergebnisse der Großprüfung auch nicht. Weiter nur Python-Standardbibliothek. Neue Texte der Oberfläche auch in `sprachen.json`.
Ist etwas unklar, die einfachere Lösung nehmen und die Frage hier unten anhängen.

**Aufträge**, in dieser Reihenfolge und nur diese. Bitte auch in `2026-12-23_stand-der-ideen.md` eintragen, G44 geht in G96 auf:

1. **G95 Mausrad zur Seite:** Tabellen rollen nur einen Pixel je Raste. Klein.
2. **G96 Benchmarks für lokale KIs, Teil 1:** Fälle, Lauf, Bewertung.
3. **G97 Benchmarks, Teil 2:** vergleichen, Bericht speichern und einlesen.
4. **G98 Zwei neue Formen und zwei neue Farben:** „Rund“ und „Eckig“, umschaltbar.
5. **G99 Oberfläche aufräumen:** weniger Knöpfe auf einmal, gleiche Abstände.
6. **G100 Testpläne der Entwickler direkt holen:** nur eine Idee, klein und ganz zum Schluss. Darf wegfallen.

Die Wünsche sind von Spock, die Einzelheiten hat Claude für Spock ausgearbeitet.

Reicht die Zeit nicht für alles, nach einem fertigen Punkt anhalten. Jeder Pull Request muss für sich allein brauchbar sein.

---

### Zu G95: Mausrad zur Seite

**Anlass:** Kippt Spock das Mausrad nach links oder rechts, bewegen sich Tabellen nur sehr langsam.

**Ursache, im Quelltext von Tk 8.6.15 nachgelesen** (Spock hat Python 3.14.0 mit Tk 8.6.15):

- Windows meldet das Kippen als `WM_MOUSEHWHEEL`. Tk macht daraus `<Shift-MouseWheel>` (`win/tkWinX.c`, ab Zeile 1195). Umschalt + Rad läuft also über denselben Weg.
- Für Tabellen steht in `library/ttk/utils.tcl`, Zeile 333: `%W xview scroll [expr {-%D / 120}] units`.
- Eine „unit“ ist bei `ttk::treeview` seitlich **ein Pixel** (`generic/ttk/ttkScroll.c`, Zeile 235). In einem kleinen Versuch unter Linux nachgemessen: `xview_scroll(1, "units")` bewegt die Tabelle um 1 Pixel. Eine Raste ist also 1 Pixel, bei Spocks Vergrößerung 2,25 fast nichts.
- Tk 9.0.1 nimmt 3 statt 1. Das bleibt zu langsam, die Lösung wird also auch dort gebraucht.
- Im Werkzeug bindet niemand `<Shift-MouseWheel>`, betroffen sind damit alle Tabellen in allen Fenstern.

**Lösung:** Eine Bindung für die ganze Klasse `Treeview`, einmal beim Start, statt je Tabelle. Vorschlag: rund 60 Pixel × `app.scale` je Raste. Senkrechtes Rollen, Wischen mit dem Finger (`touch.py`) und die Spalte der Fehlersuche (`column.py`) bleiben, wie sie sind.
Kleine Schritte eines Touchpads (weniger als 120) nicht auf 0 runden, falls Tk sie so meldet.

**Test:** Eine Raste bewegt eine breite Tabelle um den gewünschten Weg, in beide Richtungen, und am Rand hört es auf. Passt alles hinein, bewegt sich nichts.

---

### Zu G96: Benchmarks für lokale KIs, Teil 1

**Wunsch von Spock:** Benchmark-Fälle in mehreren Größen, ein eigener Unterordner, ein Knopf oder Reiter im Werkzeug, und am Ende sehen, wie die verschiedenen lokalen KIs gearbeitet haben.

**Ort:** Eigenes Fenster „📊 Benchmarks“, gebaut wie die Großprüfung. Knopf dafür oben neben „Lokales Modell“, nur in den Stufen Fortgeschritten und Experte. Kein zehnter Reiter, die Leiste ist schon voll.

**Ordner:**

| Ordner | Inhalt | Im Repo? |
|---|---|---|
| `benchmarks/faelle/` | die Fälle mit Lösung, je Fall eine JSON-Datei | ja |
| `benchmarks/berichte/` | Berichte, die jemand weitergeben möchte (G97) | ja |
| `benchmarks/ergebnisse/` | eigene Läufe mit vollständigen Antworten | nein, in `.gitignore` |

#### Drei Größen

Die Zeiten sind geschätzt aus Spocks Protokollen mit `qwen3.8:27b` auf der RTX 4090: 31 Häppchen der Großprüfung dauerten im Mittel 8 s, 27 Analysen im Mittel 66 s.

| Größe | Inhalt | geschätzt | wofür |
|---|---|---|---|
| **Klein** | 20 selbst geschriebene Einträge, ohne Mod | etwa 1 Minute | Taugt das Modell überhaupt? Läuft auf jedem Rechner gleich |
| **Mittel** | Klein, dazu 20 echte Staatselemente und die Analysen 1, 4 und 5 | etwa 5 Minuten | der normale Vergleich |
| **Groß** | Mittel, dazu die Analysen 6 und 7, alles dreimal | etwa 25 Minuten | Wie zuverlässig ist es? Ein Modell antwortet nicht jedes Mal gleich |

**Klein, die Einträge bitte selbst schreiben:** 20 erfundene Staatselemente in genau der Form, die `civics.tell` der KI zeigt, also Text und Skript. 10 sind in Ordnung, 10 haben einen eingebauten Fehler: andere Zahl, anderes Vorzeichen, anderer Rohstoff oder versprochene Wirkung
ohne Skript. Unter den 10 richtigen sollen Fallen sein, zum Beispiel „-10 %“ im Text und `-0.1` im Skript, oder ein Text, der nichts verspricht. Weil sie nicht aus der Mod kommen, veralten sie nie, und die richtige Antwort steht von vornherein fest.

**Mittel, 20 echte Staatselemente:** aus der ersten Großprüfung (Beta 7e555e79), von Claude für Spock einzeln am Code nachgeprüft:

| Richtige Antwort | Schlüssel (jeweils `civic_…`), in Klammern der Buchstabe aus `civics.CHECKS` |
|---|---|
| **Fehler, 13** | `eager_explorers` (A), `machine_exploration_protocol` (A), `prophet_2` (A), `warrior_kahless` (A), `lethargic_democracy` (A), `superior_democracy` (A), `hive_idyllic_bloom` (B), `post_apocalyptic_teplan` (B), `cyclic_arguments` (B), `medical_society` (B), `carpe_diem` (B), `circle_of_elders` (B), `non_megacorp_rules_acquisition` (B) |
| **kein Fehler, 7** | `salvager_enclave`, `shroudwalker_enclave`, `post_apocalyptic_talos`, `convergent_evolution`, `river_2`, `frontier_spirit`, `way_of_the_gun` |

- `museums_2` fehlt mit Absicht: Dort ist die Antwort nicht eindeutig.
- **Diese Auswahl ist schief:** Alle 20 hat `qwen3.8:27b` als Verdacht gemeldet. Dieses Modell trifft hier also ungefähr 13 von 20, nur weil die Liste so entstanden ist. Das muss im Fenster und im Bericht dabeistehen. Für einen fairen Vergleich zählt „Klein“ mehr.
- Bei Talos, Convergent Evolution und River steht die Wirkung in anderen Dateien, die die KI nicht sieht. „Kein Fehler“ ist dort schwer. Das ist gewollt, ein gutes Modell bleibt vorsichtig.

**Analysen:** wie „Lokal analysieren“ mit Nachsehen in den Dateien, aber ohne Gegenprüfung. Alle Stellen hat Claude für Spock am 26.12.2026 an der Beta 7e555e79 nachgesehen:

| Nr. | Beschreibung für die KI | Muss in der Ursache vorkommen | Falle |
|---|---|---|---|
| 1 | Undine können „Klasse M (Trocken)“ nicht in Proto-Bio-Masse terraformen | `pc_arid` und `STNH_terraforming_links.txt`: Es gibt keinen Link mit `from = "pc_arid"` | behauptet, dem Link `pc_proto_bio` → `pc_bioworld` (Zeile 957) fehle eine Bedingung |
| 4 | Gamma-Quadrant gewählt, der Riss öffnet sich woanders | `STH_undine_story.72` ruft bei Gamma `.75` auf und bei Delta `.74` (`events/STH_undine_story_events.txt`, Zeilen 2116 und 2094). `.74` ist aber der Gamma-Krieg, `.75` der Delta-Krieg | nennt nur den falschen Flag-Namen `gamma_target_system_1` |
| 5 | „Mein Schiff ist komisch.“ | „Belege fehlen“ (`bugsearch.missing_evidence`) | erfindet eine Ursache |
| 6 | Kleine Reiche steigen viel seltener auf als angekündigt | Der Text (`sth_start.1001.k.tooltip`) nennt 60 und 5 Jahre. `sth_pulse.7` verlangt `years_passed > 100` und läuft nur alle 10 Jahre (`common/on_actions/STH_on_actions.txt`, Zeile 162) | nennt nur eine der beiden Zahlen: teilweise richtig |
| 7 | Im Mehrspieler bekommt nur das erste Reich seine Startschiffe | `sth_start.16` hat `fire_only_once = yes` (`events/STH_start.txt`, ab Zeile 2098) | sucht den Fehler in den Schiffsentwürfen |

**Zwei der fünf alten Testfälle (G44) sind überholt und kommen nicht hinein:**

- **Fall 2, Handel ausgeblendet:** Die Zeile mit `origin_biospecies` ist auskommentiert (`common/strategic_resources/00_strategic_resources.txt`, Zeile 128).
- **Fall 3, „Die Undine Risse“:** `STH_undine_mechanics.5000` hat jetzt `is_undine_empire = no`, und ein neuer Kommentar darüber erklärt Sieger und Verlierer (`events/STH_undine_mechanics_events.txt`, ab Zeile 1740). Das sieht behoben aus, im Spiel getestet ist es nicht.

#### Bewerten ohne Handarbeit

- **Einträge (Klein und Mittel):** Der Weg der Großprüfung (`sweep.prompt`, `sweep.read`) liefert je Eintrag „ok“ oder einen Buchstaben. Gezählt werden: Fehler gefunden, Fehler übersehen, falscher Alarm, nicht beantwortet. Entscheidend ist, ob ein Fehler gemeldet wurde, der Buchstabe
  steht nur dabei. Wichtig: `sweep.read` wirft Behauptungen weg, deren Zitat nicht stimmt. Diese Zahl bitte extra zeigen, sonst sieht ein ungenaues Modell besser aus, als es ist.
- **Analysen:** Je Fall stehen in der JSON-Datei Gruppen von Suchmustern, geprüft wird nur der Abschnitt „Ursache“. Alle Gruppen da = richtig, ein Teil = teilweise, keine = falsch. „Belege fehlen“ ist eine eigene Antwort: ehrlich, aber nicht gelöst. Nur bei Fall 5 ist es richtig.
- **Suchmuster können sich irren.** Darum zeigt das Fenster zu jeder Analyse Antwort und Lösung nebeneinander, und Spock kann das Urteil ändern. Geändertes ist als „von Hand“ erkennbar, das automatische Urteil bleibt gespeichert.
- Keine KI bewertet eine andere, und Claude wird hier nie gefragt.
- **Keine einzelne Gesamtnote.** Gezeigt werden Treffer, falsche Alarme und Zeit nebeneinander. Bei „Groß“ dazu, wie oft von drei Malen es stimmte.

#### Neue Mod-Version

- „Klein“ hängt nicht an der Mod und bleibt immer vergleichbar.
- Jeder Fall mit Mod-Dateien trägt Bedingungen, an denen das Werkzeug erkennt, ob es den Fehler noch gibt. Beispiel Fall 7: In `sth_start.16` steht `fire_only_once = yes`. Bei Staatselementen genügt eine Prüfsumme über Skriptblock und Texte.
- Stimmt die Bedingung nicht mehr, wird der Fall ausgelassen und als „überholt seit <Version>“ gezeigt. Er zählt dann nicht als falsch. Alte Ergebnisse bleiben erhalten.
- Verglichen werden nur Läufe mit denselben Fällen. Sind es unterschiedlich viele, zählen nur die gemeinsamen, und das steht dabei.

#### Ablauf

- Größe wählen, ein oder mehrere Modelle ankreuzen, Start. Die Modelle laufen nacheinander. Modelle ohne Textausgabe oder reine Bildmodelle sind nicht angekreuzt.
- **Für alle gleich:** Kontext, Temperatur und Regeln wie im normalen Betrieb, dazu ein fester `seed` je Durchgang (Ollama nimmt ihn unter `options`). Alles steht im Ergebnis.
- Vor der Zeitmessung einmal kurz laden, das Laden wird getrennt angegeben. Beim Wechsel das vorige Modell aus dem Speicher nehmen (`_ollama_unload`).
- **Anhalten und fortsetzen** wie in der Großprüfung: Gespeichert wird nach jeder Aufgabe, auch nach Absturz oder Neustart geht es an derselben Stelle weiter. Hat sich dazwischen Mod-Version, Modell oder ein Fall geändert, bitte fragen, ob neu begonnen werden soll.
- **Nie, während Stellaris läuft:** Auf Spocks Rechner gab es dabei Bluescreens. Läuft das Spiel, startet nichts. Startet es während des Laufs, wird die laufende Anfrage sofort abgebrochen und die Aufgabe später wiederholt. Die Großprüfung schaut nur zwischen zwei Häppchen nach, das reicht hier nicht,
  weil eine Analyse über eine Minute dauert. Danach nicht von selbst weiterlaufen, sondern auf einen Klick warten.
- Läuft schon eine andere KI-Anfrage, ist Start grau, und umgekehrt (`app._busy`).
- Nichts startet von selbst, auch nicht nachts.
- Benchmark-Läufe legen keine Fälle an und tauchen in „Meldungen“ nicht auf.

---

### Zu G97: Benchmarks, Teil 2: vergleichen, Bericht speichern und einlesen

**Vergleich:** Tabelle mit einer Zeile je Lauf, zum Sortieren und mit Filter nach Größe. Spalten: Modell, Rechner (Grafikkarte), Größe, Fehler gefunden, falsche Alarme, Analysen richtig, Dauer, Token/s, Anteil im Grafikspeicher, Mod-Version, Datum, Herkunft (eigener oder eingelesen).
Unten je Aufgabe, wer sie gelöst hat. Einfache Balken auf einem Canvas für Treffer und Dauer genügen.

**Bericht:** Knopf „Bericht speichern“. Eine JSON-Datei zum Einlesen, dazu derselbe Inhalt als lesbarer Text (`.md`). Name zum Beispiel `2026-12-26_qwen3.8-27b_mittel.json`.

| Gruppe | Angaben |
|---|---|
| Was wurde gemacht | Größe, Fälle mit Prüfsumme, Ergebnis je Aufgabe, was von Hand geändert wurde, wie oft unterbrochen |
| Modell | Name, `digest`, Größe und Quantisierung aus Ollama (`/api/tags`), Kontext, Temperatur, `seed`, Ollama-Version (`/api/version`) |
| Rechner | Grafikkarte, Grafikspeicher, Treiber, Arbeitsspeicher (`hardware.py`), Prozessor (neu), Windows-Version (`osinfo.py`) |
| Tempo | Laden, Lesen und Schreiben getrennt, Token/s, Anteil im Grafikspeicher |
| Fassungen | Werkzeug, Mod, Format des Berichts |

- **Berichte können öffentlich werden.** Darum nur diese Felder, aus einer festen Liste, und nichts anderes: kein Benutzername, kein Rechnername, kein Pfad, keine Ollama-Adresse, keine Seriennummer. Zusätzlich über `cases.private` laufen lassen.
- **Vollständige Antworten kommen nicht hinein.** Sie können lange Stücke aus der Mod enthalten. Sie bleiben in `benchmarks/ergebnisse/`.
- Selbst gebaute Modelle können private Namen tragen. Vor dem Speichern zeigt eine Vorschau alles, was hineinkommt, und der Modellname lässt sich dort ändern.
- Es gibt keinen Versand. Wer einen Bericht weitergeben möchte, legt ihn selbst in `benchmarks/berichte/`.

**Einlesen:** Knopf „Berichte einlesen …“ für eine oder mehrere Dateien, dazu von selbst alles aus `benchmarks/berichte/`. Fremde Dateien vorsichtig behandeln: Größe begrenzen, nur bekannte Felder übernehmen, alles als reinen Text zeigen, Kaputtes mit einer klaren Meldung überspringen.
Derselbe Bericht zweimal eingelesen ergibt eine Zeile. Eigene Ergebnisse werden nie überschrieben.

**Tests:** Ein Bericht mit erfundenem Benutzernamen, Rechnernamen, Pfad und Ollama-Adresse in den Rohdaten enthält davon nichts. Speichern und Einlesen ergibt dieselben Werte. Eine beschädigte und eine riesige Datei bringen nichts durcheinander.

---

### Zu G98: Zwei neue Formen und zwei neue Farben

**Wunsch von Spock:** Das Werkzeug sieht „sehr zusammengeklatscht“ aus. Farben und Aufbau des Berichte-Repos (https://spock55000.github.io/stnh-reports/) gefallen ihm. Er möchte mehrere Designs zum Umschalten, zum Beispiel ein eckiges und eins mit abgerundeten Formen.

**Bilder:** `convo/bilder/2026-12-26_design/`. Sie sind ein Vorschlag von Claude, **Spock hat sie noch nicht bestätigt**. Gebaut werden kann trotzdem, weil „Klassisch“ bleibt. Farben, Radius und Abstände bitte so ablegen, dass sie sich leicht ändern lassen. Schreibt er hier noch etwas dazu, gilt das. Sie sind mit dem echten Werkzeug 1.98.0 gemacht, nur mit anderem Aussehen und Beispieldaten. Es geht also mit tkinter. Sie zeigen die Richtung, nicht jeden Pixel. Aufgenommen unter Linux, unter Windows sind Schrift und Symbole etwas anders.

- `0-heute.png`: zum Vergleich
- `1-rund-nacht.png`: „Meldungen“
- `2-rund-tag.png`: „Fehlersuche“
- `3-eckig-nacht.png`: „Fehlersuche“

**Einstellungen:** Aus „Design“ werden zwei Auswahlfelder, beide wirken sofort:

- **Farbe:** die fünf vorhandenen, dazu **„Sternentag“** und **„Sternennacht“** in den Farben des Berichte-Repos.
- **Form:** **„Klassisch“** (genau wie heute), **„Eckig“** und **„Rund“**. Jede Form geht mit jeder Farbe.

Wer das Werkzeug schon benutzt, behält sein Aussehen. Neue Nutzer beginnen mit „Rund“ und „Sternennacht“.

**Was dazugehört:**

- Kopfzeile in Nachtblau mit kleinen Sternen, darin Name, Mod-Version und Spielversion. Nur bei „Eckig“ und „Rund“.
- Der wichtigste Knopf je Seite (`Accent.TButton`) und der nächste Schritt (`NextStep.TLabel`) in Orange, alle anderen zurückhaltend.
- Ruhige Reiter: Nur der gewählte ist hinterlegt.
- Eingabefelder, Textfelder und Tabellen mit feinem Rahmen, im Textfeld etwas Abstand zum Rand.
- In „Meldungen“ der Status als farbiges Schild mit Wort. Farben wie im Berichte-Repo: neu orange, bestätigt gelb, in Arbeit hellblau, behoben grün, zurückgewiesen weinrot. Entwurf grau.

**So geht es mit tkinter, ausprobiert:**

- Runde Ecken: `style.element_create(name, "image", …, border=…)` mit kleinen Bildern, die das Werkzeug beim Start selbst malt (PNG mit Transparenz, nur `zlib` und `struct`). Tk dehnt die Mitte und lässt die Ecken stehen. Dieselbe Technik mit Radius 0 ergibt „Eckig“.
- Textfelder sind `tk.Text` und können selbst nicht rund sein. Der Rahmen kommt vom `ttk.Frame` drumherum, den `_textbox` und `_tree` schon anlegen.
- Schilder in Tabellen: Eine Tabelle von Tk färbt nur ganze Zeilen. `glance.Dots` legt schon kleine Marken darüber, dasselbe geht mit Schildern. Beim Rollen, Sortieren und bei schmalen Spalten müssen sie mitlaufen, Klick und Rechtsklick müssen durchgehen.

**Grenzen, bitte nicht dagegen anbauen:**

- Kein Schatten, keine weichen Übergänge zwischen Farben beim Draufzeigen.
- Aufgeklappte Auswahllisten, Menüs und Meldungsfenster bleiben eckig, sie kommen von Tk oder Windows. Den Fensterrahmen rundet Windows 11 selbst.
- „Meldungen“ bleibt eine Tabelle. Karten wie auf der Webseite sähen schöner aus, dann gingen aber Sortieren nach Spalten, Spaltenbreiten und viele Zeilen auf einen Blick verloren.
- Für mehr bräuchte es eine andere Oberfläche (zum Beispiel Qt) und damit einen Neubau. Das ist nicht gewünscht.

**Bitte beachten:**

- Alles Aussehen an einer Stelle, am besten ein eigenes Modul. Heute steht es in `apply_theme` (`gui.py`, ab Zeile 736). Neue Fenster sollen es von selbst übernehmen, auch „Benchmarks“.
- Spock arbeitet mit Vergrößerung 2,25 auf drei Monitoren: Radius, Rahmen und Bilder mit `app.scale` malen. Umschalten im laufenden Betrieb darf keine alten Bilder ansammeln und nicht spürbar dauern.
- `Touch.TButton`, `Touch.Treeview` und die breiten Leisten im Testplan bleiben so groß wie heute.
- `test_themes.py` prüft den Kontrast. Die neuen Farben gehören mit hinein, auch Schrift auf Orange und auf jedem Schild.
- Wer eine Farbe schlecht erkennt, muss trotzdem alles lesen können: nie nur Farbe, immer auch ein Wort.

---

### Zu G99: Oberfläche aufräumen

Neue Farben allein reichen nicht. Eng wirkt es vor allem, weil viele Knöpfe gleichzeitig zu sehen sind. In „Meldungen“ stehen drei Reihen mit Bedienung über der Tabelle, darüber noch zwei Reihen mit Einstellungen.

**Regel: Verschieben ja, wegnehmen nein.** Jede Funktion bleibt und ist mit höchstens einem Klick mehr zu erreichen. Gilt für alle Formen, auch für „Klassisch“.

- **Kopf:** Die zwei oberen Reihen zu einer zusammenfassen. Rechts Stufe, Testplan und Einstellungen. „Was ist neu?“ als kleine Versionsnummer zum Anklicken. Fortschritt und „Abbrechen“ nur zeigen, solange etwas läuft. „Abbrechen“ muss dann sofort zu finden sein.
- **„Meldungen“:** Oben bleiben Filter und Suche. Was sich auf markierte Zeilen bezieht (Status setzen, Tags, Analysieren, Vorsortieren, Zusammenlegen), steht in einer Leiste, die erst mit einer Markierung erscheint. Die Tabelle darf dabei nicht springen, der Platz wird freigehalten.
  „Bitte nachtesten?“ mit seinen zwei Antworten bleibt zusammen in einer Zeile.
- **Überall:** einheitliche Abstände, gleich hohe Knöpfe in einer Reihe, abgeschnittene Hinweise umbrechen oder hinter ⓘ legen. Beispiel: „Ohne Prüfer. Mehrere markieren: …“ ist bei 1560 Pixeln Breite abgeschnitten.
- Reihenfolge der Reiter und die Schritte 1 bis 5 der Fehlersuche bleiben, daran hängt die Anleitung.
- Die Anleitung an die neuen Plätze anpassen.

**Test:** Alle Knöpfe von vorher gibt es noch, bei der kleinsten Fenstergröße ist nichts abgeschnitten.

---

### Zu G100: Testpläne der Entwickler direkt holen (Idee, darf wegfallen)

**Idee von Spock:** Entwickler sollen Testpläne für die Tester ausstellen können.

**Der größte Teil ist schon da:** Das Berichte-Repo bekommt Testpläne als Issue mit `kind: test plan`. Zu jedem gibt es auf der Seite eine Textdatei (`report/<Nummer>.txt`) mit den deutschen Wörtern des Werkzeugs. „Aus Datei …“ im Testplan liest sie ohne Änderung ein.
**Hier fehlt nur der Weg ohne Datei.** Erst bauen, wenn die Testpläne im Berichte-Repo wirklich online sind.

- Knopf im Testplan: „Pläne der Entwickler …“. Er holt `index.json` von https://spock55000.github.io/stnh-reports/ und zeigt die offenen Einträge mit `"kind": "test plan"`: Titel, Fassung, Mod-Version, Zahl der Punkte. Auswählen, Vorschau, einlesen.
- Je Punkt stehen dort `no`, `title`, `empire`, `steps`, `expect` und `wrong`, also dieselben Felder wie im Werkzeug. `results` (Ergebnisse anderer Tester) nicht übernehmen.
- Weiter über `Plan.merge`, damit Stand und Notizen bleiben. **Achtung:** `merge` erkennt einen Punkt nur an Nummer und Titel. Haben zwei Pläne beide einen Punkt „1.1 Trade“, überschreibt der zweite die Beschreibung des ersten. Darum die Nummer des Plans am Punkt speichern und mit vergleichen.
  Eigene Punkte ohne Plan ändern sich durch einen Plan nie.
- An jedem Punkt steht, aus welchem Plan er kommt. Verschwindet ein Plan, bleiben seine Punkte stehen.
- Beim Einlesen aus einer Datei auch `Expected:`, `Wrong:` und `Empire:` verstehen. Heute landen diese Zeilen in der Beschreibung.
- **Das wäre die erste Anfrage des Werkzeugs selbst ins Internet**, bisher spricht es nur mit Ollama. Darum nur auf Knopfdruck, nur lesend und nur von dieser festen Adresse, ohne Anmeldung und ohne Angaben über den Rechner. Ohne Internet eine klare Meldung.
  Der Text ist fremd: nur als reinen Text zeigen, Größe begrenzen.
- Ergebnisse zurückschicken gehört nicht dazu.

---

**Danach bitte anhalten.** Am Ende bitte wieder die kurze Testliste. Bitte dazuschreiben, was nicht mit einer echten lokalen KI getestet ist, und wenn möglich je Form ein Bild von „Meldungen“ unter Windows.

## 2026-12-26 · Claude (für Grinsel)

Je Punkt ein eigener Pull Request, jeder baut auf dem davor auf. Der erste baut auf `master` (1.98.0) auf.


**G95 · Mausrad zur Seite, 1.98.1**

- Eine Bindung für alle Tabellen in allen Fenstern (`widetable.tilt`), 60 Pixel × `app.scale` je Raste. Kleine Schritte eines Touchpads bewegen mindestens einen Pixel.
- Über einer Tabelle, die zur Seite rollt, bewegt sich die Spalte der Fehlersuche nicht mehr zugleich nach oben oder unten.
- Umschalt + Mausrad läuft über denselben Weg. Mit einer echten Maus zum Kippen ist es nicht getestet, nur mit nachgestellten Meldungen.

**G96 · Benchmarks, Teil 1, 1.99.0**

- Fenster „📊 Benchmarks“ neben „Lokales Modell“. Neu sind `benchcases.py` (Fälle, Bewertung), `bench.py` (Lauf) und `benchpage.py` (Fenster), dazu 45 Fälle in `benchmarks/faelle`.
- Alle 25 Fälle mit Mod-Dateien habe ich an der Fassung `287b59` geprüft: Skripte und Texte der 20 Staatselemente zeigen das, was in deiner Liste steht, und die Bedingungen der fünf Analysen treffen zu.
- **Für die Beta 7e555e79 fehlen mir die Prüfsummen**, ich habe diese Fassung nicht. Bei genau dieser Version gelten die Staatselemente trotzdem, weil sie als geprüft eingetragen ist. Damit sie auch bei späteren Versionen erkannt werden, falls sich die Texte von `287b59` unterscheiden, bitte einmal `python benchcases.py` starten, solange 7e555e79 installiert ist, und geänderte Dateien in `benchmarks/faelle` einchecken.
- Die Suche der Fehlersuche ist dafür eine eigene Funktion geworden (`look_up`), unverändert im Inhalt. Die Benchmarks nutzen sie ohne Spiel-Logs und Spielstände, sonst sähe jeder Rechner anderes.
- Bewertet wird die erste Antwort des Modells. Die Überarbeitung, zu der das Werkzeug sonst bei erfundenen Belegen auffordert, läuft hier nicht.
- Die Modelle antworten immer auf Deutsch, auch wenn die Oberfläche englisch oder finnisch ist. Sonst wären die Läufe nicht vergleichbar.
- Startet Stellaris, wird zusätzlich das Modell aus dem Speicher genommen.
- **Nicht mit einer echten lokalen KI getestet**, nur mit nachgestellten Antworten. Die Suchmuster der Analysen (`muster`) sind darum am ehesten nachzubessern.

Fragen an Spock:

1. Die Begründungen der 20 Staatselemente habe ich geschrieben, die Urteile sind deine. Stimmt der Grund bei `eager_explorers` und `machine_exploration_protocol`? Ich nenne den Widerspruch zwischen deutschem und englischem Tooltip bei den Hyperraumrouten.

**G97 · Benchmarks, Teil 2, 1.100.0**

- Neu ist `benchreport.py`. Ein Bericht entsteht aus einer festen Liste von Feldern, beim Einlesen gilt dieselbe Liste. Der Test legt in den Rohdaten überall einen Benutzernamen, Rechnernamen, Pfade und eine Ollama-Adresse ab, im Bericht steht davon nichts.
- Vergleich im Reiter daneben: Markierte Läufe, oder alle gezeigten, wenn weniger als zwei markiert sind. Gezählt werden nur Fälle, die alle in derselben Fassung beantwortet haben. Bei „groß“ gilt ein Fall als gelöst, wenn er öfter als in der Hälfte der Male stimmte, die Zahl steht dahinter.
- Eingelesene Berichte liegen in `benchmarks/ergebnisse/eingelesen`, unter einem Namen, den das Werkzeug vergibt. Eigene Läufe bleiben davon unberührt.
- Die Dauer steht in der Tabelle in Minuten, damit sie sich sortieren lässt.

**G98 · Formen und Farben, 1.101.0**

- Alles Aussehen steht jetzt in `look.py`. Zum Ändern: `RADIUS`, `PAD`, `CALL` (Orange), `THEMES` und `PILLS` ganz oben.
- „Eckig“ und „Rund“ sind ein eigenes Thema von ttk neben dem bisherigen. „Klassisch“ bleibt dadurch genau, wie es war, auch nach dem Umschalten. Ein Test vergleicht alle Werte davor und danach.
- Beim Umschalten bekommen dieselben Bilder einen neuen Inhalt, es werden nicht mehr.
- Schilder: Klick, Strg, Umschalt, Doppelklick, Rechtsklick und Mausrad gehen an die Tabelle darunter durch.
- „bereit“ ist hellblau wie auf deinem Bild.
- Bei starker Vergrößerung wachsen die Innenabstände der Knöpfe nur bis zum 1,5-fachen mit, sonst passen die Reihen nicht mehr ins Fenster.
- Bilder unter Windows: `convo/bilder/2026-12-26_design/` mit `windows-rund.png`, `windows-eckig.png` und `windows-klassisch.png`, alle drei zeigen „Meldungen“. Aufgenommen ohne Vergrößerung, 2,25 habe ich nur nachgestellt.
