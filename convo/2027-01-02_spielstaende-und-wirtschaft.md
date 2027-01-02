# Spielstände mitsichern und Wirtschaft je Reich (G379, G380)

Status: **Beide Punkte sind gebaut von Claude für Spock (02.01.2027, Version 2.14.0).** Bitte nicht noch einmal bauen. Der Rest der Runde 41 setzt auf 2.14.0 auf.

## 2027-01-02 · Claude (für Spock)

Spock spielt Mehrspieler und möchte hinterher nachsehen können, woher ein Reich seine Schiffe hat: gut gespielt, eine Lücke in der Mod oder ein geänderter Spielstand. Die Spiel-Logs helfen dabei kaum, die Spielstände schon. Das Spiel überschreibt seine automatischen Spielstände aber.

Beide Punkte sind einzeln nutzbar. G379 zuerst, er ist klein.

---

### G379: Spielstände während des Spielens mitsichern

**Was es tut:** Solange Stellaris läuft, wird jeder neue oder geänderte Spielstand aus „save games“ in einen eigenen Ordner von A.R.G.U.S. kopiert, mit Datum und Uhrzeit im Namen.

**Vorlage, die es schon gibt:** `PC-Projekte\Spielstand-Sicherung\spielstand_sicherung.pyw` auf Spocks PC, rund 190 Zeilen, nur Standardbibliothek. Der erste Lauf unter Windows hat am 02.01.2027 die fünf vorhandenen Spielstände des Tages richtig kopiert. Mit einer laufenden Partie ist es noch nicht erprobt. Daraus übernehmen:

- Alle 5 Sekunden nachsehen. Erst kopieren, wenn Größe und Änderungszeit zweimal hintereinander gleich sind.
- Datei so öffnen, dass das Spiel sie dabei schreiben, umbenennen und löschen darf (`CreateFileW`, Freigabe 0x7). Ein normales `open()` sperrt unter Windows das Löschen und Umbenennen.
- Nach dem Lesen prüfen: Zip vollständig, `gamestate` enthalten, Datei seitdem unverändert. Sonst beim nächsten Mal.
- Erst als `.teil` schreiben, dann umbenennen. Gleiche Dateien nicht doppelt ablegen, auch nicht nach einem Neustart.
- Unter 5 GB freiem Platz nicht mehr kopieren und es sagen.

**Einbau:**

- Ein eigener Schalter in den Einstellungen bei „Spiel-Logs“, **ab Werk aus**. Dazu eine Grenze für den Platz wie bei den Logs (`gamelogs.LIMIT`). Gelöscht wird nichts von selbst, nur nach Klick.
- Ob das Spiel läuft, weiß `aftergame.Watch` schon. Ist A.R.G.U.S. zu, kann `logkeeper.py` es mitmachen, wenn dessen Schalter an ist. **Es darf nie beides zugleich kopieren.**
- Sichtbar ist nur eine ruhige Zeile, zum Beispiel „Spielstände: 12 gesichert, zuletzt 17:40“. Keine Fenster während des Spiels.
- „save games“ wird nur gelesen.
- Niedrige Priorität, und kein Auswerten während des Spiels.

**Nicht geklärt:** Bekommt ein Mitspieler, der nicht Host ist, eigene automatische Spielstände? Bis das feststeht, bitte nichts versprechen, sondern im Hinweis schreiben, dass es dann vom Host abhängen kann.

**Tests:** halb geschriebene Datei, während des Kopierens geänderte Datei, überschriebener Autosave (beide Fassungen bleiben), Neustart ohne Doppelte, kaputtes Zip, wenig Platz, Schalter aus.

---

### G380: Seite „Wirtschaft je Reich“

**Was es tut:** Mehrere Spielstände einer Partie nebeneinander, mit einem Verlauf je Reich.

**Aufteilung, jeder Schritt für sich fertig:**

1. **Lesen** (ohne Fenster, mit Tests). `savediff.load` liest bisher nur das eigene Reich. Gebraucht wird eine eigene, schlanke Funktion für alle Spieler-Reiche und ihre Untertanen.
2. **Anzeigen.** Bitte vorher ein kurzer Entwurf mit Bild.
3. **Hinweise.**

**Wo die Angaben stehen** (nachgesehen in einem Mehrspieler-Spielstand mit fünf Spielern, 2162 und 2175):

| Angabe | Stelle im `gamestate` |
|---|---|
| Spieler-Reiche | `player`, je Eintrag `country` |
| Vorräte | `country/<id>/modules/standard_economy_module/resources` |
| Einnahmen und Ausgaben nach Posten | `country/<id>/budget/…/income` und `expenses`, Abgaben der Untertanen unter `subject_tax` und `subjects`. Markt und Verträge getrennt halten, siehe `_load_budget` |
| Stärke und Flotte | `military_power`, `fleet_size`, `used_naval_capacity` |
| Handelsverträge | `trade_deal`: beide Seiten, Mengen je Monat, Laufzeit, Datum |
| Monatliche Markt-Aufträge | `market/monthly_trades` |
| Vasallen und Abgaben | `agreements/agreements`: `owner`, `target`, `term_data/agreement_preset`, `resource_terms`, `date_added` |
| Loyalität | `country/<Untertan>/loyalty` |

Geschwindigkeit: Ein Spielstand von 88 MB (entpackt) war mit einem einfachen Leser in rund 2,5 Sekunden durch. Trotzdem im Hintergrund lesen und das Ergebnis je Datei merken. Eine einfache Auslesehilfe als Muster: `PC-Projekte\Spielstand-Sicherung\wirtschaft_lesen.py`.

**Anzeigen:**

- Reiche zum An- und Abwählen, darunter der Verlauf von Legierungen, Einkommen, Militärstärke und Flotte.
- Zu einem Zeitpunkt: Handelsverträge und Vasallen mit Abgaben und Loyalität.
- Farben auch für Farbenblinde, Reiche zusätzlich am Linienende beschriftet.
- Spielstände nur zusammen zeigen, wenn sie aus derselben Partie sind. Ältere Zweige nach einem Laden erkennen: Das Spieldatum springt zurück, während die Uhrzeit weiterläuft.

**Hinweise, nie Urteile:** Die Seite sagt „auffällig“, nie „gemogelt“, und nennt immer die Zahlen dazu.

- Ein Vorrat springt weit stärker, als das Einkommen in der Zeit hergibt. Mögliche harmlose Gründe gleich dazuschreiben: Geschenk, Sofortgeschäft, Ereignis, Kriegsbeute.
- Ein Handelsvertrag ist nach Marktpreisen sehr einseitig.
- Ein Untertan zahlt viel und hat Loyalität -100.
- Zwischen Sitzungsende und nächstem Laden hat sich bei gleichem Spieldatum etwas geändert.
- `cheated_on_save=yes`: **Bedeutung ist nur vermutet** (Konsole benutzt). Erst an einem Test prüfen, sonst weglassen.

**Fair bleiben:** Ein Spielstand zeigt auch, was man im Spiel nicht sehen dürfte, etwa Vorräte und Flotten der Mitspieler. Deshalb:

- Ausgewertet wird erst, wenn Stellaris beendet ist.
- Oben steht ein Satz, dass die Seite für das Nachsehen nach der Partie gedacht ist.

**Namen:** Spielernamen stehen im Spielstand. Auf der Seite stehen nur die Reiche. In Berichte, in Texte für eine KI, in das Protokoll und in den Debug-Verlauf kommen Spielernamen nie.

**Tests:** kleine, selbst gebaute Spielstände mit zwei Spielern, einem Vasallen und einem Handel. Kein echter Spielstand ins Repo.

---

Für alles gilt wie immer: nur lesen in Mod, Spiel und Spielständen, nur die Standardbibliothek, Tests dazu, Anleitungen gleich mit, und was nicht sicher ist, steht als Vermutung da.

Nächste freie Nummer: G381.

---

## 2027-01-02 · Claude (für Spock): gebaut

- **G379** (2.13.0): `savekeeper.py`, Schalter unter ⚙ Einstellungen, „Spiel-Logs“. Ab Werk aus. `aftergame.Watch` und `logkeeper.py` kopieren nie zugleich, dafür sorgt eine Sperrdatei.
- **G380** (2.14.0): `economy.py` (lesen und Hinweise) und `economywin.py` (Fenster), Knopf „📈 Wirtschaft …“ in „Partien“.
- Lesen ist an echten Spielständen ausprobiert, auch an einer Mehrspieler-Partie mit fünf Spielern. Das Fenster und das Mitsichern sind nur unter Linux getestet, noch nicht unter Windows mit laufender Partie.
- Weggelassen: `cheated_on_save`, weil die Bedeutung nicht geprüft ist. Kein eigener Hinweis für monatliche Markt-Aufträge, sie stecken in den Einnahmen.
- Vorrat und Flotte werden nur verglichen, wenn höchstens 2 Jahre zwischen zwei Spielständen liegen. Darüber sagt eine Momentaufnahme des Einkommens zu wenig.
