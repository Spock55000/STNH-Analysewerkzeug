# Runde 41: Was der Test von 2.9.0 ergeben hat

Status: Auftrag, freigegeben von Spock am 01.01.2027.

## 2027-01-01 · Claude (für Spock): Testliste 40 und neue Aufgaben

#402 ist übernommen. Spock hat alle 23 Punkte getestet: 21 gehen, 2 nicht. Er ist zufrieden, der Umbau ist angekommen. Diese Runde räumt auf, was dabei aufgefallen ist.

**Reihenfolge:** Teil A zuerst, dann B, dann C. Das Kontingent ist knapp: Lieber weniger Punkte ganz fertig als alle halb. Bitte je Punkt ein Pull Request oder sinnvoll zusammengefasst, und im letzten steckt wie immer alles.

**Belegt oder vermutet:** Was mit „am Code gesehen“ oder „im Protokoll“ steht, habe ich nachgesehen. Alles andere ist als Vermutung gekennzeichnet.

---

## Teil A: Fehler und Kleines

### G343: „Nach dem Spielen“ verliert Meldungen

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

Spock hat zehn Meldungen zu `LITHOID2` markiert (im Protokoll: „10 markiert“) und auf „→ Entwurf anlegen“ geklickt. Erwartet hat er mehrere Fälle, bekommen hat er einen.

- **Am Code gesehen:** `aftergame.draft` nennt nur die ersten `FEW` Meldungen im Text und schreibt „… (+5)“. Die Kennungen sind alle da, die fünf anderen Schiffsgrößen stehen aber nirgends lesbar. Ein Entwickler bräuchte sie.
- **Gleiche Meldungen zusammenfassen.** Unterscheiden sie sich nur in einem Wert, genügt eine Zeile und darunter alle Werte: „Name list [LITHOID2] …, betroffen: saber, sovereign, steamrunner …“. Dann ist nichts abgeschnitten.
- **Auswahl im Fenster:** „Ein Sammelfall“ oder „Je Ursache ein Fall“. Vorgewählt ist der Sammelfall, wenn alle markierten dasselbe Muster haben, sonst je Ursache einer. Daneben steht, wie viele Fälle entstehen. Der Knopf sagt es auch: „→ 1 Entwurf anlegen“, „→ 3 Entwürfe anlegen“.
- Der Titel eines Sammelfalls nennt das Gemeinsame, nicht die erste Meldung.
- **Bitte nachsehen:** In diesem Fall steht oben die Mod-Version `b834c4ad`, im Bericht aber `1a1a2984`. Vermutung: Die Beta wurde aktualisiert, während A.R.G.U.S. lief, und `app.version` blieb auf dem Stand vom Start. Dann wäre auch die Version bei `keep_logs` falsch. Gelten muss die Fassung, mit der gespielt wurde.

### G344: Rot und alte Namen

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

- **„Mod-Versionen“:** Die Zeile „1 zuerst“ ist noch dunkelrot hinterlegt. Das ist kein Fehler, also bitte eine andere Farbe, die auch für Farbenblinde zu unterscheiden ist.
- **„Abbrechen“ im Kopf:** Um die runden Ecken ist ein dunkles Viereck zu sehen, weil dahinter der Verlauf des Kopfs liegt. Der Knopf selbst bleibt weinrot.
- **Alte Namen:** Im Fenster „Mit anderer Fassung vergleichen“ steht noch „Such in der Fehlersuche“. `LIESMICH.md` beschreibt noch die Reiter. Bitte nach weiteren suchen, auch in Hinweisen und Fehlermeldungen.

### G345: Jedes Fenster malt das ganze Werkzeug neu

**gebaut von Claude für Spock** (02.01.2027, Version 2.12.0). Bitte nicht noch einmal bauen. Gemessen wird jetzt jedes Fenster ab dem Klick, dazu das Ziehen an Fenstern und Trennlinien. Was im Speicher blieb: Jede Tabelle hielt ihr geschlossenes Fenster fest (bind_class, jetzt ownbind.py), MIDAS damit die ganze Mod.

Aus Spocks Protokoll: Die Einstellungen brauchen vom Klick bis „offen“ rund 1,1 Sekunden, andere Fenster 0,2 bis 0,7 Sekunden. Davor steht jedes Mal eine Zeile „KI  Modelle: …“.

- **Am Code gesehen:** Jedes Fenster ruft am Ende `app.apply_theme()`. Das färbt alle Tabellen, Texte und Fenster neu, auch die unsichtbaren, und ruft `_on_engines`. Gefragt wird die KI dabei nicht, die Zeile ist nur Lärm.
- Ein neues Fenster soll nur sich selbst einfärben. Alles neu nur, wenn sich Design, Form oder Größe geändert haben.
- Die Zeile „KI“ nur schreiben, wenn wirklich nachgesehen wurde und sich etwas geändert hat.
- **Messen:** `pace.py` erfasst bisher nur den Wechsel der Seiten. Dazu bitte, wie lange ein Fenster zum Öffnen braucht (ab 150 ms), und Ruckeln beim Ziehen von Fenstern und Trennlinien. Spock ist das in „Partien“ aufgefallen.
- **Speicher:** Nach dem Freigeben des Index waren bei Spock noch 414 MB belegt, in eurer Messung 134. Vorher waren es 905. Bitte nachsehen, was bleibt.
- Die gute Nachricht: In 75 Minuten gab es beim Wechsel der Seiten nur zwei Zeilen über 150 ms (Bericht 200, Start 224).

### G346: Debug-Verlauf wieder unten

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

Er ist nur noch über die Suche und „Problem melden“ zu erreichen. Spock möchte ihn wieder unten in der Leiste haben, ein Symbol genügt. „Protokoll“ daneben ebenfalls als Symbol, beide mit Hinweis.

### G347: Schwere dort setzen, wo man sie sieht

- **„Meldungen“:** eine Spalte „Schwere“. Ein Klick darauf öffnet die Auswahl, genau wie beim Status. Nur für Fälle, die im Berichte-Repo stehen, sonst steht dort, warum nicht.
- **„Aufgaben“:** Ein Klick in die Spalten „Status“ und „Schwere“ öffnet dieselbe Auswahl. Der Knopf rechts bleibt. Spock hat ihn nur schwer gefunden.
- Dieselben Regeln wie heute: nur mit Anmeldung und Rechten, bei schließenden Status mit Rückfrage.

### G348: Englisch im Deutschen, Deutsch im Englischen

- Die Bereiche kommen aus den Tags und stehen überall auf Englisch: „Economy“, „Localization (Text)“. Bitte nur für die Anzeige übersetzen, im Berichte-Repo bleibt das Original.
- Umgekehrt steht in der englischen Oberfläche bei den Treffern „VORPRÜFUNG (ohne KI nachgeschlagen, verlässlich)“, auch auf dem Bild in der Anleitung (`en/bilder/fortgeschritten_1.png`).
- Bitte alle zehn Sprachen prüfen und einen Test dazu, der deutsche Sätze in einer fremden Oberfläche findet.

### G349: „Als Nächstes“ auffälliger

Der Satz oben im Fall geht unter. Bitte farbig hinterlegen, passend zum Design und nicht wie ein Status oder ein Fehler.

### G350: Entwickler ist eine Ansicht, keine Erlaubnis

Spock fragt zu Recht, ob jeder die Rolle missbrauchen kann. Nachgesehen: Status und Schwere setzt nur, wer im Berichte-Repo eingeladen ist, das prüfen Werkzeug und Repo. Es ist also nichts offen, man sieht es nur nicht.

- Bei der Rolle „Entwickler“ steht dabei: „Ansehen darf jeder. Ändern geht nur mit Rechten im Berichte-Repo.“
- Ohne Anmeldung oder ohne Rechte sind alle Knöpfe grau, die öffentlich schreiben, und oben steht eine Zeile „Nur ansehen“ mit dem Grund. Bitte auch testen.
- Die Übersicht der Karten unter „Anpassen …“: bei denen für Entwickler bitte „für Entwickler“ dazuschreiben. Spock hatte „Nächsten Fehler lösen“ als Beta-Tester angehakt und sich danach gewundert.

---

## Teil B: Neues

### G351: Fälle ohne Stelle nachtragen

41 von Spocks 75 Fällen haben keine gespeicherten Fundstellen, weil sie als Datei angelegt wurden. „Noch aktuell?“ sagt dort: „Der Bericht nennt keine Stelle, die sich vergleichen lässt.“ 31 davon haben Suchbegriffe, es fehlt nur die Suche.

- In „Meldungen“: „Stellen nachtragen …“ für alle Fälle ohne Fundstellen. Es sucht ohne KI mit den Begriffen des Falls, im Hintergrund, abbrechbar.
- Danach eine Liste mit dem besten Treffer je Fall. Übernommen wird erst nach Ansehen und Anhaken, denn eine falsche Stelle ist schlimmer als keine. Vorher eine Sicherung.
- Status, Titel und Text des Falls bleiben, ins Berichte-Repo geht nichts.
- Im Fenster „Mit anderer Fassung vergleichen“ ein Knopf „Jetzt im Mod suchen“, wenn die Stelle fehlt.

### G352: Einstellungen der Galaxie aus dem Spielstand

**gebaut von Claude für Spock** (02.01.2027, Version 2.11.0). Bitte nicht noch einmal bauen. Lesen: `galaxy.py`, Fenster: `galaxywin.py`.

Spocks Wunsch: Man soll sehen, womit eine Partie gestartet wurde, denn manche Fehler gibt es nur mit bestimmten Einstellungen. **Es steht alles im Spielstand**, ich habe es an zwei Spielständen von Spock nachgesehen (Stellaris 4.6.2):

**1. Vor „Spiel starten“:** Block `galaxy={…}` im `gamestate`. Darin unter anderem `template` (Karte), `shape`, `difficulty`, `aggressiveness`, `scaling`, `crises`, `crisis_type`, `technology`, `traditions`, `growth_scale`, `habitability`, `resource_abundance`, `primitive`, `num_empires`, `num_fallen_empires`, `num_nomad_empires`, `mid_game_start`, `end_game_start`, `victory_year`, `ironman`, `lgate_enabled`, `caravaneers_enabled`, `technology_difficulty_scale`, `difficulty_adjusted_ai_modifiers`. Die zwei Spielstände unterscheiden sich dort in `difficulty` (`grand_admiral` und `ensign`) und `crises` (1 und 0).

**2. Im Startfenster der Mod:** globale Merker im Block `flags={…}`. Gesehen habe ich:

| Merker | Spielstand 1 | Spielstand 2 |
|---|---|---|
| `stnh_challenge_mode_on` | ja | nein |
| `sth_quadrant_contact_isolation_mode` | nein | ja |
| `sth_quadrant_jump_restrictions_enabled` | ja | ja |
| `STH_canon_mode_on` | ja | ja |
| `sth_ufp_force_on` | ja | ja |
| `sth_borg_cooldown_on` | ja | ja |
| `sth_tech_slowdown_off` | ja | ja |
| `sth_survey_slowdown_on` | ja | ja |
| `sth_naval_cap_penalty_on` | ja | ja |
| `galactic_war_YES` | ja | ja |
| `stnh_combat_speed` | ja | ja |
| `sth_pulse.2_ON` oder `_OFF` | ON | OFF |

Im selben Block stehen viele Merker, die keine Einstellung sind (`…_homeworld_spawned`, `…_migration_done`, `…_cache_built`).

- **Nicht raten, was ein Merker heißt.** Die Bedeutung steht in der Mod: im Event mit den Einstellungen beim Start. Bitte von dort lesen, welche Option welchen Merker setzt, samt dem Text aus der Lokalisierung. So passt es auch zu künftigen Fassungen und anderen Karten. Was sich nicht zuordnen lässt, steht unter „weitere“ mit seinem Namen. Ist etwas in der Mod nicht vorgesehen, steht es nicht da.
- Auch den Schwierigkeitsgrad mit dem Namen aus dem Spiel zeigen.
- **Wo:** im Fall beim Spielstand, in „Partien“, und im Bericht als eine kurze Zeile, zum Beispiel „Settings: difficulty …, Challenge Mode on, Quadrant Isolation on“. Nur, was vom Üblichen abweicht, der Rest aufklappbar.
- **Vergleich:** Haben mehrere Fälle zum selben Thema eine Einstellung gemeinsam, das als Hinweis nennen, nie als Ursache.
- Nur lesen. Spielernamen bleiben draußen.

### G353: M.I.D.A.S. mit Punkten

Wie A.R.G.U.S. überall, wo es jemand liest: Oberfläche, Anleitungen, Webseite, zehn Sprachen. Dateinamen und Schlüssel bleiben. Die Suche findet beides, „midas“ und „M.I.D.A.S.“.

### G354: Der Log-Analyzer ins Werkzeug

Spock möchte ihn im Werkzeug statt im Browser, und Grinsel ist mit Verbesserungen einverstanden. `analyzer/index.html` hat über 12 000 Zeilen, das wird also nicht ein einziger Schritt.

1. Zuerst kurz im Brief auflisten, was er kann und was „Partien“ schon hat.
2. Dann die Teile übernehmen, die beim Fehlersuchen am meisten nützen. Mein Vorschlag: Einkommen und Ausgaben je Reich, Ranglisten, Kriege, Zeitleiste der Ereignisse. Zwei Partien nebeneinander geht in „Partien“ schon.
3. Der Weg in den Browser bleibt, bis alles Wichtige im Werkzeug ist.
4. Weiter nur mit der Standardbibliothek.

Passt der Platz in dieser Runde nicht, bitte nur Schritt 1 und ein Entwurf.

### G355: „Partien“ verständlicher

Spock schreibt: „Weiß net wonach ich hier Ausschau halten soll.“

- Die Partien heißen wie ihr Ordner und sind abgeschnitten: „empirestarnavysizeaundinevorh…“. Bitte den Namen des Reichs zeigen, er steht im Spielstand, dazu Zeitraum und Jahr. Der Ordner kommt in den Hinweis.
- Oben zwei Sätze, was die Seite sagt: „Diese Partie lief bis 2208 gleichmäßig. Ab 2209 dauerte ein Jahr doppelt so lange.“
- **Lücken nicht verbinden:** Zwischen 2223 und 2268 fehlen die Logs, die Kurve zieht dort eine gerade Linie. Das sieht aus wie gemessen.
- Die Zeitleiste beginnt auf Spocks Bild bei 2265, die Kurve bei 2150. Bitte nachsehen, ob das gewollt ist.

### G356: Hilfen leichter finden

- „Was ist jetzt wo?“ auch aus den Einstellungen öffnen.
- Die Übung zum Abgleichen anfangs neben „Anleitung“ anbieten, in den Einstellungen abschaltbar. Nach dem ersten Durchgang verschwindet sie von selbst.

---

## Teil C: Verstehen und Anleitungen

### G357: Anleitungen

- **Bilder schließen:** Auf der Webseite der Anleitungen ersetzt ein großes Bild die Seite, zurück geht es nur über den Browser. Bitte auf derselben Seite öffnen und mit Escape, Kreuz oder Klick schließen. Im Berichte-Repo habe ich es so gebaut (`ZOOM` in `tools/build.py`), ihr könnt es übernehmen. Die Seite erlaubt nur eigene Skripte (`POLICY`), es gehört also in `seite.js`.
- **Was macht das Werkzeug von selbst?** Ein kurzer Abschnitt, auch für Anfänger: Es sichert nach dem Spielen die Logs, also auch das `game.log`. Wo sie liegen, wie viel Platz sie brauchen, wie man es abschaltet, und dass nichts hochgeladen wird. Dazu: Es liest beim Start und alle 30 Minuten die öffentliche Liste der Berichte. In „Fortgeschritten“ steht es unter „Spiel-Logs und Partien“, in „Anfänger“ fehlt es. Ein Satz gehört auch in die Einrichtung.
- **Mehr Bilder:** in „Fortgeschritten“ und „Experte“, dort sind es bisher wenige. Weiter per Skript und mit erfundenen Fällen.
- Beim Durchlesen bitte darauf achten, wo ein Neuling hängen bliebe.

### G358: Damit Menschen den Code verstehen

Spock möchte verstehen, was gebaut wurde, auch wenn er einmal keine KI zur Hand hat, und dabei etwas lernen. Der Stand: Alle 210 Dateien haben oben eine Erklärung, von rund 5200 Funktionen und Klassen gut 2300.

- **`AUFBAU.md`** auf Deutsch, für jemanden, der wenig programmiert:
  - Was passiert vom Doppelklick bis zum Fenster, und was, wenn man „Im Mod suchen“ klickt? Mit den Namen der Dateien.
  - Ein Bild aus Text: welche Teile gibt es, wer ruft wen auf?
  - Eine Tabelle aller Dateien, nach Aufgabe geordnet, je ein Satz.
  - Wo liegen welche Daten (Fälle, Einstellungen, Logs, Sicherungen), und was darf man löschen?
  - Welche Teile von Python werden wofür benutzt, zum Beispiel `tkinter` und `threading`?
  - Wie man es startet, testet und ein Paket baut.
  - „Wenn X nicht geht, sieh in Y nach“: die zehn häufigsten Fälle.
  - Drei kleine Änderungen zum Üben, vom Text bis zu einer eigenen Regel.
- **Ein Test**, der verlangt, dass jede Datei in der Tabelle steht. Sonst veraltet sie.
- **Kommentare** dort, wo man ohne sie nicht versteht, **warum** etwas so ist. Zuerst `gui.py`, `pages.py` und die Suche. Bitte nicht jede Zeile nacherzählen, das macht es unlesbar.
- Sehr lange Zeilen mit mehreren Schritten beim Vorbeikommen aufteilen, aber nur, wo ihr ohnehin arbeitet.

Für das Berichte-Repo habe ich so eine Datei geschrieben, sie heißt dort auch `AUFBAU.md`.

---

## Noch nicht freigegeben

Die elf Vorschläge aus G339 warten auf Spocks Wahl. Bitte noch nichts davon bauen.

Nächste freie Nummer: G359.
