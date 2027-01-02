# Zweite Ergänzung zu Runde 41 (G363 bis G378)

Status: Nachauftrag, freigegeben von Spock am 01.01.2027, nach einem Gespräch mit Grinsel. **Gebaut wird erst, wenn Grinsel es wieder freischaltet**, er teilt sein Kontingent gerade ein.

## 2027-01-01 · Claude (für Spock)

Grinsel hat 2.9.0 ausprobiert. Die Vorschau gefällt beiden sehr, sie soll mehr können. Dazu kommen zwei Fehler, die Startseite und das, was in seinem Debug-Verlauf vom 01.01.2027 steht.

**Reihenfolge für alle drei Briefe der Runde 41.** Jeder Block ist für sich fertig und darf einzeln übernommen werden. So lässt sich nach jedem aufhören:

| Block | Was | Nummern |
|---|---|---|
| 1 | Fehler und Kleines | G343 bis G350, G359, G363, G364, G365, G369, G370, G371, **G376, G377, G378** |
| 2 | Spieler und Tester | G374, G360, G361, G362, G351, G352 |
| 2b | „▶ Im Spiel testen“, zuerst nur der Versuch | G375 |
| 3 | Ereignisketten in der Vorschau | G366, G372 |
| 4 | Verstehen und Anleitungen | G353, G355, G356, G357, G358 |
| 5 | Auswertung der Logs im Werkzeug | G354 mit der Ergänzung unten |
| 6 | Technologiebaum und Prüfung „Wer kommt nicht dran?“ | G367, G373 |
| 7 | Vorschau an weiteren Stellen | G368 |

Zu den Blöcken 5 und 6 bitte **zuerst ein kurzer Entwurf mit Bild**, dann bauen. Beide sind groß.

---

### G363: Die Einstellungen werden bei jedem Öffnen neu gebaut

**gebaut von Claude für Spock** (02.01.2027, Version 2.12.0). Bitte nicht noch einmal bauen. Abweichung: Das Fenster wird beim Schließen nicht ausgeblendet, sondern schnell neu gebaut, nur mit dem gezeigten Bereich. So stimmen alle Werte immer, und es belegt keinen Speicher.

Spock und Grinsel finden das Fenster beide träge. Am Code gesehen:

- „Schließen“ zerstört das Fenster (`settings.Settings.close`), der nächste Klick baut es von vorn.
- Dabei entstehen **alle acht Bereiche** auf einmal, obwohl nur einer zu sehen ist.
- Danach färbt `app.apply_theme()` das ganze Werkzeug neu, siehe G345.
- Im Verlauf von Spock sind das rund 1,1 Sekunden, jedes Mal. Bei Grinsel dauert das Öffnen **2,1 Sekunden**, das Schließen **1,1 Sekunden** und jeder Wechsel der Sprache rund 1 Sekunde.
- Dieselbe Spur zeigt „Startseite anpassen“ und „Partien“: Bei jedem Fenster steht die Zeile „KI  Modelle: …“ im Verlauf. Sie kommt nicht von einer neuen Abfrage, sondern von `apply_theme()`, das `_on_engines` jedes Mal mit aufruft. Die Zeile bitte nur noch schreiben, wenn sich etwas geändert hat.

Gewünscht:

- Ein Bereich entsteht erst, wenn man ihn anklickt.
- Beim Schließen nur ausblenden. Beim nächsten Öffnen die Werte auffrischen, denn Rolle, Ordner oder Anmeldung können sich inzwischen geändert haben. Was `close` heute nebenbei erledigt (Felder übernehmen), muss weiter passieren.
- Wechselt die Stufe, muss „KI“ dazukommen oder verschwinden.
- Ziel auf Spocks Bildschirm: beim ersten Mal unter 300 ms, danach unter 100 ms. Das Fenster soll fertig erscheinen und sich nicht sichtbar aufbauen.
- Bitte messen, ob andere große Fenster dasselbe Problem haben.

### G364: Andere Sprache, aber „Texte & Vorschau“ bleibt bei der alten

Grinsel hat das Werkzeug im laufenden Betrieb umgestellt. In „Texte & Vorschau“ stand neben Englisch weiter die alte Sprache.

**Die Ursache passt genau zu seinem Verlauf:** Um 15:53 hat er am Feld „Sprache neben Englisch“ zweimal selbst etwas ausgewählt. Um 15:56 stellte er das Werkzeug auf Französisch. Wer am Feld einmal gewählt hat, hat `texts_lang` in den Einstellungen, und das geht in `loclang.pick` der Sprache des Werkzeugs vor. Ein Neustart ändert daran nichts.

Dazu ein zweiter Fall, der ihn nicht betraf: Für Italienisch, Finnisch und Walisisch hat Stellaris keine Texte, dann kommt Deutsch.

- Stellt jemand die Sprache des Werkzeugs um, zieht die Sprache neben Englisch mit, auch wenn früher eine andere gewählt war. Eine Wahl am Feld gilt danach wieder, bis zum nächsten Umstellen.
- Gibt es für die Sprache keine Texte, steht das gleich am Feld und nicht nur in der leeren Vorschau. Dann bleibt die bisherige stehen.
- Die geöffnete Vorschau, die Trefferliste und die Felder links unten ziehen sofort mit. Angefangene Korrekturen bleiben bei ihrer Sprache gemerkt.
- Dasselbe für „Lokalisierung“ und „Testmod“ prüfen.
- **Schneller:** Der Wechsel auf eine noch nicht gelesene Sprache dauerte bei ihm 6,8 Sekunden, der nächste 1,7. Jedes Mal liest das Werkzeug dabei auch das Bildverzeichnis neu, obwohl sich nur die Sprache ändert.
- Bitte als Test: aus jeder Sprache in jede andere, mit und ohne frühere Wahl.

### G365: Jede Seite als Karte auf „Start“

Grinsel hat „Texte & Vorschau“ nicht gefunden. Es steckt unter „Testen“, und eine Karte gibt es dafür nicht. Ohne Karte sind auch Lokalisierung, Events & Flags, Testmod und Stellaris-Fassungen.

- **Jede Seite und jedes Modul hat eine Karte.** Am besten entstehen sie aus derselben Liste wie die Bereiche (`areas.AREAS`), dann fehlt bei einer neuen Seite keine. Ein Test prüft das.
- **„Experte“ zeigt von Anfang an alle**, nach Bereichen geordnet mit kleinen Überschriften. So bleiben auch zwanzig Karten übersichtlich. „Spieler“ und „Anfänger“ bleiben so schlank wie heute.
- **Zusammen mit G359:** Seiten sind für alle da. Zugeklappt unter „Karten anderer Rollen“ stehen nur die Karten für Entwickler, also „Nächsten Fehler lösen“, „Meine Aufgaben“ und „Neu gemeldet“.
- Wer sich „Start“ schon selbst eingerichtet hat, behält seine Auswahl. „Zurücksetzen“ zeigt die neue.
- **„Texte & Vorschau“ gehört besser zu „Mod prüfen“**, neben Lokalisierung. Bitte dorthin umziehen und in „Was ist jetzt wo?“ nachtragen.

### G366: Ereignisketten in der Vorschau durchklicken

Der wichtigste Wunsch von Grinsel: Man sieht ein Event wie im Spiel, klickt eine Antwort an, und es kommt das nächste. So muss man nicht jedes Mal ins Spiel.

**Das Vorbild ist Grinsels eigenes Wiki:** [Events](https://www.stnewhorizons.org/events.html) zeigt links schon eine „Event Chain“, rechts Bild, Text und Bedingungen, diese wahlweise als Code oder in Worten. So ähnlich soll es aussehen, dann findet sich jeder zurecht. Das Werkzeug kann drei Dinge mehr: Es liest die **eigene Fassung der Mod**, auch eine Testmod oder die Beta, man kann die Kette **durchspielen**, und es zeigt **Fehler**.

**Was es im Werkzeug schon gibt:** `deps.Index` kennt alle Events mit ihren Aufrufen, auch „Option 2“ als Ort. `chain.py` verfolgt die Auslösekette, `preview.py` zeigt Bild und Texte. Es fehlt vor allem, das zusammenzubringen.

- **In der Vorschau:** Die Antworten sind anklickbar. Danach steht das Folge-Event da, mit „◀ Zurück“ und dem Weg bis hierher.
- **Links der ganze Baum:** was das Event auslöst, darunter jede Antwort mit ihren Folgen. Ein Klick springt dorthin, die Stelle in der Vorschau ist markiert. Auf- und zuklappen, und ab einer gewissen Tiefe erst auf Wunsch.
- **An jedem Ast**, was man wissen muss:
  - Wartezeit („nach 30 bis 60 Tagen“)
  - Zufall mit den Gewichten, wenn sie fest sind
  - die Bedingung im Klartext oder als Code
  - versteckte Events ohne Fenster, grau, denn durch sie läuft die Kette oft weiter
  - was die Antwort bewirkt, so weit es sich sicher lesen lässt
- **Auch Umwege:** über `scripted_effects`, `on_actions`, Anomalien, Ausgrabungen und Situationen. Wo es nicht weitergeht, steht „ab hier nicht verfolgt“ mit der Stelle, kein erfundenes Ende.
- **Kreise** erkennen und als „zurück zu …“ zeigen.
- **Ehrlich bleiben:** Ob eine Bedingung im Spiel erfüllt ist, weiß das Werkzeug nicht. Es zeigt alle Wege, nicht den einen.
- **Nutzen beim Suchen von Fehlern:** Im Baum markieren, was auffällt: fehlender Text, fehlendes Bild, ein Folge-Event, das es nicht gibt, eine Antwort ohne Wirkung. Nur als Hinweis.
- **Wege dorthin:** Knopf „Kette ansehen“ bei Fundstellen im Fall, in „Events & Flags“ und bei „Aufgaben“.
- Export als Text, damit man eine Kette in einen Bericht legen kann.
- Ohne KI und ohne Zusatzpakete. Auch bei großen Ketten darf das Fenster nicht hängen.

### G354, Ergänzung: Die Auswertung der Logs als eigene Seite

Spock und Grinsel möchten den Log-Analyzer fest im Werkzeug, als eigene Seite unter „Testen“ neben „Partien“, und er soll wachsen können.

- „Partien“ sagt, was wann gespielt wurde. Die neue Seite zeigt, was in einer Partie passiert ist. Ein Klick führt hin und zurück.
- **Diagramme**, mit Tk gezeichnet: Linien je Reich über die Jahre, Ranglisten, Kriege als Balken auf der Zeitleiste. Reiche ein- und ausblenden, Zeitraum wählen, mit der Maus den Wert ablesen.
- Zwei Partien oder zwei Fassungen der Mod übereinanderlegen. So sieht man, ob eine Änderung am Gleichgewicht etwas bewirkt.
- **Erweiterbar:** Jede Auswertung ist ein kleiner Baustein mit Name, gelesenen Zeilen und Zeichnung. Ein neuer braucht keine Änderung an der Seite selbst. In `AUFBAU.md` als Beispiel zeigen, Spock möchte so etwas vielleicht selbst einmal probieren.
- Ein Diagramm lässt sich als Bild speichern und an einen Fall hängen.

### G367: Technologiebaum, direkt aus der Mod

Das Vorbild ist der Technologiebaum in Grinsels Wiki: [stnewhorizons.org/tech.html](https://www.stnewhorizons.org/tech.html). Er kann schon viel, und das soll hier nicht schlechter sein:

- Filter nach Reich, Gebiet, Kategorie, Stufe und danach, was freigeschaltet wird
- einen Ast ansehen, Weg von einer Technologie zur anderen, alle Voraussetzungen
- mehrere Anordnungen, vor und zurück, Ansicht als Link teilen

Die Seite selbst weist auf eine Schwäche hin: Je allgemeiner der Filter, desto langsamer. Es sind laut Wiki 1998 Technologien.

**Worin das Werkzeug besser sein kann:**

- **Immer die richtige Fassung.** Das Wiki hat einen festen Stand, die Textseiten zum Beispiel den vom 07.10.2026. Das Werkzeug liest direkt aus dem gewählten Ordner, auch Beta und Testmod.
- **Nie alles auf einmal.** Anfangen mit Suche oder einem Reich, dann nur den passenden Ast zeichnen. Feste Spalten nach Stufe statt frei schwebender Punkte, so springt nichts.
- **Fehler, Spielstand und Vergleich**, siehe unten.

Grinsel hat selbst vorgeschlagen, auf seinem Wiki aufzubauen. Ob dort alles stimmt, ist aber nicht sicher. **Maßgeblich ist deshalb immer der Code**, und wo beide sich unterscheiden, ist das ein Fund, siehe G373.

- **Baum zum Schieben und Vergrößern**, nach Gebiet und Stufe, mit Bild, Name und Kosten. Nur zeichnen, was zu sehen ist.
- **Eine Technologie anklicken:** Der Weg dorthin und alles, was sie freischaltet, leuchtet auf. Rechts die Vorschau mit Text, Wirkung, Voraussetzungen und Bedingungen.
- **Suchen und filtern:** Name, Schlüssel, Gebiet, Stufe, selten, gefährlich, „nur für dieses Reich“.
- **Für welches Reich?** In STNH hängt viel am Reich. Was sich aus den Bedingungen sicher lesen lässt, filtern. Den Rest als „hängt ab von …“ zeigen.
- **Fehler sichtbar machen**, das kann eine Webseite nicht:
  - Voraussetzung, die es nicht gibt
  - Kreise
  - Technologie, die nichts freischaltet und nichts bewirkt
  - Text oder Bild fehlt
  - anscheinend nicht erreichbar, nur als Verdacht, denn vieles wird über Events vergeben
- **Aus einem Spielstand:** Was ist erforscht, was wird gerade angeboten, was fehlt noch bis zu einem Ziel?
- **Zwei Fassungen vergleichen:** neue, entfernte und verschobene Technologien farbig, auch für Farbenblinde.

Erster Schritt: Lesen, Baum, Suche, Vorschau. Der Rest danach.

### G368: Die Vorschau dort, wo man sie braucht

- Überall, wo ein Schlüssel steht, per Rechtsklick „Vorschau“, soweit es noch fehlt: Fundstellen im Fall, Log-Fehler, Lokalisierung, Funde von M.I.D.A.S., Vergleich zweier Fassungen, „Aufgaben“.
- Im Vergleich zweier Fassungen „vorher“ und „nachher“ nebeneinander, so wie man es im Spiel sieht.
- Weitere Ideen bitte nur aufschreiben, nicht bauen.

### G369: Ein alter Hänger sieht im Bericht aus wie ein neuer

Grinsel hat gemeldet: „beim report hat das tool 17s gehangen“. Nachgesehen:

- Der Eintrag ist vom **29.12.2026, aus Version 1.230.0**. Offen war das Fenster von Windows zum Auswählen eines Spielstands. Seit G238 zählt das nicht mehr als Hänger.
- In dem Lauf, aus dem er gemeldet hat (2.9.0), steht kein Hänger. Der Bericht zeigt einfach die letzten drei Einträge, egal wie alt.
- Auch oben steht „Vermutliche Ursache: von außen beendet“, vom 01.01. um 13:34 Uhr. Mit der Meldung um 15:58 Uhr hat das vermutlich nichts zu tun.

Gewünscht:

- Im Bericht trennen: **„In diesem Lauf“** und darunter **„Früher“**, mit Version und „vor 3 Tagen“. Die vermutliche Ursache nur nennen, wenn sie zu diesem oder dem letzten Lauf gehört.
- Einträge älterer Versionen nur noch als eine Zeile, zum Aufklappen.
- Im Fenster „Problem melden“ steht dabei, wenn in diesem Lauf nichts abgestürzt ist und nichts hing. Dann als Art nicht „Absturz“ vorschlagen.
- **Bei „von außen beendet“ fehlt, was vorher war.** Der Lauf um 13:33 Uhr endete nach spätestens 42 Sekunden, mehr weiß man nicht. Die letzten Schritte dieses Laufs stehen in seinem Protokoll, bitte dazulegen. Beim nächsten Start darf eine kurze Frage kommen: „War das Absicht?“, abschaltbar.

### G370: Alter Text bleibt in „Problem melden“ stehen

Die Beschreibung in Grinsels Bericht („17s gehangen“, der Wunsch mit Tab) war laut Spock schon sehr alt. Tab geht längst. Am Code gesehen: Das Fenster merkt sich Angefangenes ohne Datum und ohne Grenze. Wer nur speichert oder kopiert, findet den Text Wochen später wieder vor und schickt ihn mit einem neuen Verlauf ab.

- Der Entwurf merkt sich Tag und Version. Ist er älter als ein Tag oder aus einer anderen Version, steht oben deutlich: „Diesen Text hast du am 29.12. in Version 1.230.0 begonnen“ mit **[Weiterschreiben]** und **[Neu anfangen]**. Nichts verschwindet von selbst.
- Nach „💾 Speichern …“ und „📋 Kopieren“ dieselbe Frage wie nach dem Browser: Ist er abgeschickt?
- Im Bericht steht, wann der Text geschrieben wurde, wenn es nicht derselbe Lauf war.
- Bei einem Entwurf von vor dieser Änderung fehlt das Datum. Dann „Dieser Text ist von früher“.

### G371: Karten auf „Start“ mit der Maus ziehen

Grinsel hat in „Startseite anpassen“ **33-mal auf ▼ geklickt**, eine halbe Minute lang, und später jede fehlende Karte einzeln angehakt.

- Karten an einem Griff ziehen, so wie bei den Reitern (G257). Die Pfeile bleiben für die Tastatur.
- „Ganz nach oben“ und „Ganz nach unten“ per Rechtsklick.
- Nach einem Klick auf ▼ bleibt der Mauszeiger auf derselben Karte. Heute baut `Adjust.fill` alle Zeilen neu, und unter der Maus liegt die nächste.
- „Alle“ und „Keine“ neben „Zurücksetzen“.

### G372: Werkzeug und Wiki verbinden

Das Wiki hat mehr als Events: Gebäude, Schiffe, Reiche, Eigenschaften, Jobs und einiges mehr. Der Knopf „🌐 Wiki“ kennt bisher nur Events.

- In der Vorschau und im Technologiebaum „🌐 Im Wiki ansehen“ für alles, was es dort gibt. Nur anbieten, wenn die Adresse sicher stimmt.
- Dazu den Hinweis, dass das Wiki einen anderen Stand haben kann.
- Das Wiki hat Textseiten, die für KIs gedacht sind: [stnewhorizons.org/ai](https://www.stnewhorizons.org/ai/index.html). Auf Wunsch kann dieser Link in den Text für eine Cloud-KI. Was dort steht, ist ein Hinweis, **Beweis bleibt der Code der geladenen Mod**.
- Das Werkzeug ruft die Seite nicht von selbst ab, nur nach einem Klick.

### G373: Wer kommt nicht dran? Technologien mit abgerissener Kette

Idee von Spock, aus einem echten Fehler. **Undine konnten den Kampfjägerhangar nie bauen, obwohl er im Technologiebaum stand:**

- `building_fighter_hangar_1` braucht `tech_engineering_02925`. Beide schließen Undine nicht aus.
- `tech_engineering_02925` braucht `tech_engineering_12885`, und dort stand `is_undine_empire = no`.
- Also sah alles erlaubt aus, aber die Kette war eine Stufe davor gerissen. Dahinter hingen noch acht weitere Technologien. In der Beta ist es inzwischen behoben.

Jede Technologie für sich sieht richtig aus. Man findet so etwas nur, wenn man die ganze Kette für ein bestimmtes Reich durchgeht. Genau das kann das Werkzeug:

- **Für jedes Reich die Ketten durchrechnen**, ohne KI. Ein Fund ist: Die Technologie schließt das Reich nicht aus, eine Voraussetzung davor aber schon.
- **Was daran hängt**, gehört dazu: Gebäude, Schiffsteile, Schiffe, Edikte und weitere Technologien. Gezeigt wird ein Fund je gerissener Stelle, nicht einer je Folge. Bei den Undine wären das zwei gesperrte Technologien gewesen und nicht zehn Einzelmeldungen.
- **Andere Wege mitprüfen**, bevor etwas gemeldet wird: Start des Reichs, Events, `give_technology`, `add_research_option`, eigener Ersatz für dieses Reich. Gibt es so einen Weg, steht er dabei. Lässt sich eine Bedingung nicht sicher auswerten, heißt es „unklar“.
- **Drei Quellen nebeneinander:**
  1. der Code der geladenen Mod, er entscheidet
  2. ein Spielstand, falls vorhanden: Hat das Reich die Technologie doch? Dann gibt es einen Weg, den die Prüfung nicht kennt
  3. das Wiki, nur auf Klick: Zeigt es für dieses Reich etwas anderes? Dann ist entweder die Mod falsch, das Wiki falsch oder der Stand ein anderer. Bitte mit Grinsel klären, in welcher Form er die Daten bereitstellen kann. Ohne eine saubere Quelle diesen dritten Teil weglassen
- **Im Technologiebaum** ist die gerissene Stelle markiert, mit dem Satz: „Undine kommen hier nicht weiter, weil …“.
- **In M.I.D.A.S.** ein eigener Bereich „Technologien“. Ergebnis ist ein Verdacht, nie ein Fehler. Manches ist Absicht, zum Beispiel wenn ein Reich etwas nicht haben soll. Die Frage an die Entwickler lautet dann: Soll es die Technologie haben, oder soll sie im Baum verschwinden?
- **Gegenprobe:** Den Undine-Fall als kleine erfundene Mod nachstellen. Mit der Sperre muss die Prüfung ihn finden, ohne die Sperre darf sie nichts melden.

Diese Prüfung braucht den gezeichneten Baum nicht. Sie darf deshalb **vor G367** kommen, denn sie findet sofort echte Fehler.

### G374: Ungeprüftes von der KI ist im Bericht gekennzeichnet

Rückmeldung an Spock: Wer „Experte“ einschaltet, ohne sich auszukennen, könnte die Entwickler mit Berichten überschütten, in denen nur steht, was eine KI behauptet. KI ist ein Werkzeug. Wer meldet, soll selbst nachgesehen haben oder ehrlich dazuschreiben, dass er es nicht hat.

**Was es schon gibt:** `proof.py` sperrt Unbestätigtes aus M.I.D.A.S., und der Bericht beginnt dann mit „Unconfirmed suspicion: …“. `casereport.guessed` setzt vor die Ursache „Assumption by an AI, not verified:“.

**Die Lücke, am Code von 2.9.0 gesehen:** `guessed` verlangt das Ergebnis „unklar“. Hat Claude oder eine andere KI allein untersucht und niemand gegengeprüft, steht dort aber `cases.SOLO`. Dann geht die Ursache **ohne Hinweis** hinaus. Bitte auch ansehen: eingefügte Antworten und Text, den jemand nur leicht umgeschrieben hat.

**Was die Webseite ab 1.22 kann** (Spock lädt sie gerade hoch): Sie fragt in „New report“ mit „Found by“, wie der Fehler gefunden wurde. Aus der Antwort oder aus den beiden Sätzen oben macht sie das Label `ai: unchecked` oder `ai: cause`. Das Team nimmt es mit `AI: checked` in einem Kommentar weg.

Gewünscht im Werkzeug:

- **Eine Frage vor dem Melden**, im Schritt „Bericht“ und auch für Anfänger: „Wie hast du den Fehler gefunden?“ Ohne Antwort geht nichts hinaus, vorausgewählt ist nichts. Die Antwort gehört zum Fall und wird nur einmal gefragt.
- **Sie geht mit**, als Feld `### Found by` mit genau einem dieser drei Texte, sonst erkennt die Webseite sie nicht:
  - `I saw it in the game`
  - `I found it in the files or in a log`
  - `An AI or a tool told me. I have not checked it`
- **In Discord** steht beim dritten Fall oben eine Zeile dazu.
- **Der Hinweis vor der Ursache** kommt bei jeder Ursache von einer KI, die kein Mensch geprüft hat, auch bei `SOLO`. Eine Gegenprüfung durch eine zweite KI ist gut, ersetzt den Menschen aber nicht: Dann „Assumption by an AI, checked by a second AI, not by a person:“. Achtung, die Webseite erkennt bisher nur den Anfang „Assumption by an AI, not verified“. Die neue Form lernt sie, sobald das gebaut ist, darum kümmert sich Claude für Spock.
- **Neben der Ursache ein Haken** „Ich habe das selbst geprüft“. Dann fällt der Hinweis weg. Ist die Antwort „Eine KI oder ein Werkzeug sagt das“, passt der Haken nicht dazu, dann kurz nachfragen.
- **Beim ersten Wechsel zu „Experte“** einmal ein kurzer Kasten: „KI ist ein Werkzeug und liegt oft falsch. Sieh im Spiel nach, bevor du meldest. Ungeprüftes wird im Bericht gekennzeichnet.“
- **In „Aufgaben“ und „Meldungen“** ist das Label zu sehen und zu filtern. Entwickler nehmen es mit einem Klick weg, das schreibt `AI: checked` als Kommentar.
- Fälle, die schon gemeldet sind, bleiben, wie sie sind. Es wird niemand gesperrt und nichts versteckt.
- Tests: jede Herkunft der Ursache (lokal, Claude allein, gegengeprüft, eingefügt, selbst geschrieben) mit dem richtigen Hinweis, und die drei Texte Zeichen für Zeichen.
- Anleitungen in allen Sprachen gleich mit, dort mit dem Satz, dass KI ein Werkzeug ist und kein Beweis.

### G375: „▶ Im Spiel testen“

Idee von Grinsel, freigegeben von Spock am 01.01.2027. Heute heißt Nachtesten: Steam öffnen, Stellaris starten, auf den Launcher warten, Playset wählen, wieder warten, Spielstand suchen, laden. Das soll ein Klick am Fall werden.

**Ausnahme von „nur lesen“, nur für diesen Knopf.** Spock erlaubt, dass A.R.G.U.S. im Stellaris-Ordner unter „Dokumente“ genau dies schreibt, und nur nach einem Klick:

1. `dlc_load.json` (welche Mod an ist)
2. `continue_game.json` (welcher Spielstand geladen wird)
3. eine **Kopie** des Spielstands in einen eigenen Ordner unter `save games`, am Namen als Kopie von A.R.G.U.S. zu erkennen

Mod, Workshop, Spielordner, vorhandene Spielstände und die Datenbank des Launchers bleiben tabu, die Datenbank darf nur gelesen werden.

**Was bekannt ist.** Nicht selbst ausprobiert, gelesen im offenen Quelltext von [Pdx-Unlimiter](https://github.com/crschnick/pdx_unlimiter) (`GameInstallType.java`, Teil Stellaris):

- Start mit `-gdpr-compliant --continuelastsave`
- `continue_game.json` enthält `title` (Name des Spielstands ohne Endung), `desc` und `date`
- `dlc_load.json` enthält `enabled_mods` und `disabled_dlcs`

**Nur die Idee übernehmen, keinen Code von dort.**

**Schritt 1: der Versuch.** Erst ein kleines Skript, noch kein Knopf. Auf einem PC mit Stellaris, mit Grinsel oder Spock, klären und hier aufschreiben:

- Was schreibt das Spiel selbst in `continue_game.json`, wenn man speichert? Diese Form gilt, nicht die oben. Offen ist vor allem, wie der Ordner der Partie gemeint ist, wenn zwei Partien gleichnamige Spielstände haben.
- Lädt es wirklich die Kopie und die gewählte Fassung? Beweis ist das Log oder das Spiel, nicht nur, dass es startet.
- Läuft `stellaris.exe` direkt, wenn Steam schon offen ist? Was geschieht, wenn Steam zu ist? Kommt doch der Launcher, den Weg über Steam probieren.
- Setzt der Launcher beim nächsten normalen Start das eigene Playset wieder ein?

Klappt das nicht zuverlässig, **hier aufhören** und das Ergebnis aufschreiben. Dann gibt es als kleine Lösung nur die Startbedingung und den Nachtest von unten.

**Schritt 2: der Knopf**, am Fall, in „Meldungen“ und im Testplan, für „Fortgeschritten“ und „Experte“:

- **Welche Fassung?** Release, Beta oder Entwicklung. Nur was auf dem PC liegt und dem Launcher bekannt ist. Die letzte Wahl ist vorausgewählt.
- **Andere Mods:** Lassen sich die Playsets lesen, eines zur Wahl anbieten. Sonst bleibt alles, was an ist, samt Reihenfolge, und nur STNH wird getauscht. Dazu ein Haken „nur STNH“. Nie zwei Fassungen von STNH zugleich.
- **Spielstand:** der aus dem Fall, sonst einen wählen. Begann er mit einer anderen Version oder braucht der Fehler ein neues Spiel (`newgame.advice`), steht das vor dem Start da. Fehlen in der Fassung oder auf dem PC nötige Erweiterungen, auch.
- **Startbedingung**, ein Feld am Fall: was zu tun ist („Event sth_borg.1007 auslösen“, „bis 2210 warten“) und auf Wunsch ein Konsolenbefehl. Er wird beim Start kopiert, einfügen muss man ihn selbst. Das Werkzeug tippt nichts ins Spiel.
- **Neues Spiel nötig?** Dann ohne Spielstand starten und die Einstellungen der Galaxie aus dem Fall anzeigen.
- **Danach:** Endet das Spiel, fragt das Werkzeug „Geht es jetzt, oder ist der Fehler noch da?“ und füllt damit den Nachtest vor, mit der getesteten Fassung und Version. Abgeschickt wird nichts von selbst.

**Schritt 3: wenn etwas schiefgeht**

- Läuft Stellaris schon, startet nichts, und es wird nichts geschrieben.
- Vor dem Schreiben beide Dateien sichern. Nach dem Spiel kommen sie zurück, auch nach einem Absturz des Spiels. Wurde das Werkzeug vorher beendet, holt es das beim nächsten Start nach.
- Nur zurückschreiben, wenn dort noch steht, was wir geschrieben haben. Hat der Launcher oder der Spieler inzwischen etwas geändert, gilt das Neue.
- Erst die neue Datei fertig schreiben, dann tauschen. Es darf nie eine halbe zurückbleiben.
- Ist das Spiel nach einer Minute nicht da, alles zurücksetzen und sagen: „Hat nicht geklappt, bitte wie gewohnt über den Launcher starten.“
- Spielt jemand in der Kopie weiter und speichert, bleibt sie. Eine unveränderte Kopie darf das Werkzeug wieder wegräumen, in den Papierkorb und nur im eigenen Ordner.
- Ein Spielstand aus einem fremden Bericht wird nie von selbst geladen oder entpackt. Erst holt ihn der Nutzer, dann gelten die üblichen Prüfungen aus `guard`.
- Gestartet wird nur die gefundene `stellaris.exe`, mit fester Liste von Angaben und ohne Shell. Nichts aus einem Bericht kommt in den Aufruf.
- Mehrspieler: nicht anbieten.

**Abschalten:** Unter **⚙ Einstellungen** ein Haken „Im Spiel testen“. Ist er aus, ist der Knopf überall weg, und es wird nichts geschrieben außer einer noch offenen Rückstellung. Beim allerersten Klick steht einmal da, was geschrieben wird. Gilt erst einmal als „Versuch“.

**Tests** mit erfundenem Ordner und einem Ersatz für das Spiel: normaler Lauf, Absturz, Werkzeug mittendrin beendet, Launcher hat inzwischen geändert, Spiel startet nicht, Datei fehlt oder ist kaputt, Haken aus. Nach jedem davon müssen die eigenen Spielstände Byte für Byte gleich sein.

**Anleitungen** in allen Sprachen. Überall, wo steht, dass das Werkzeug am Spiel nichts ändert, muss diese eine Ausnahme ehrlich dabeistehen.

### G376: Der Ergebnis-Kasten verdeckt die ganze KI-Analyse

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

Gefunden von Spock am 01.01.2027 in 2.9.0, hoher Bildschirm mit großer Vergrößerung. Ein Fall mit sechs Punkten: Der gelbe Kasten füllt das ganze Feld „KI-Analyse“. Punkt 5 und 6 sind abgeschnitten, und vom Text der Analyse (9.659 Zeichen, sie ist da) ist **keine Zeile zu sehen**. Nichts verrät, dass darunter noch etwas steht.

Ursache am Code: `glance.Box` wird über das Textfeld gepackt und hat keine Höchsthöhe. Je Punkt kommt eine Zeile dazu (`for n, x in enumerate(d.get("points") …)`), mit Umbruch sind es zwei. Was nicht passt, schneidet `pack` weg.

- Der Kasten nimmt höchstens etwa 40 % der Höhe. Darunter sind immer mehrere Zeilen der Analyse zu sehen.
- Was mehr ist, lässt sich im Kasten scrollen, oder besser: Die drei Antworten bleiben stehen, und die Punkte stehen zusammengeklappt darunter: „▸ 6 Punkte: 6 noch zu klären“. Bei gemischtem Ergebnis zählt die Zeile jede Stufe.
- Ein Klick auf einen Punkt springt zu seiner Stelle in der Analyse, wenn es sie gibt.
- Dass ein Klick auf die farbige Zeile den Kasten einklappt, ist kaum zu erkennen. Rechts in die Zeile ein Wort dazu: „einklappen“ und „ausklappen“. Die Wahl bleibt, auch beim nächsten Fall.
- Auch prüfen: kleines Fenster, großes Fenster („⤢ Großes Fenster“), Vergrößerung 100 %, 150 % und 250 %, 12 Punkte. Als Test: Das Textfeld hat danach immer eine Mindesthöhe.

### G377: Gleiche Fehler aus dem Log werden zu einzelnen Punkten, und „(+5)“ auch

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

Derselbe Fall, angelegt nach dem Spielen aus dem `error.log`. Es waren **zehn** Meldungen, die sich nur in der Schiffsgröße unterscheiden: `Name list [LITHOID2] failed to generate a ship class name for ship size […]`. Daraus wurden sechs Schritte:

- Fünf einzelne, obwohl alle dieselbe Ursache haben. Die lokale KI hat fünfmal fast dasselbe untersucht.
- Der sechste heißt wörtlich **„… (+5)“**. `aftergame.draft` schreibt nur fünf Meldungen aus (`FEW`) und hängt diese Zeile an, `stages.points` hält sie für einen Punkt. `logpage` macht es genauso. Die übrigen fünf Schiffsgrößen stehen nicht in der Beschreibung.
- Zusammen 722 Sekunden und 626.074 Token.

Gewünscht:

- **Gleichartige Meldungen sind eine Zeile**, mit allen Werten dahinter: „`Name list [LITHOID2] failed to generate a ship class name for ship size […]`, 10 ×: saber, sovereign, steamrunner, …“. Die „Bedeutung“ steht dann einmal da und nicht fünfmal. Die Gruppen gibt es in der Auswertung der Logs schon.
- **Nichts fehlt mehr still.** Ist die Liste wirklich lang, bekommt die KI sie trotzdem vollständig.
- **Eine Zeile „… (+5)“ ist nie ein Punkt**, auch nicht in Fällen von früher.
- Im Fenster „In mehreren Schritten analysieren“: Sind sich Punkte sehr ähnlich, schlägt es vor: „Diese 5 Punkte sehen gleich aus. Zusammen untersuchen?“ Vorausgewählt ist Ja.
- Kommen nach dem Spielen verschiedene Arten von Fehlern zusammen, bleiben es verschiedene Punkte.
- Im selben Log stand dieselbe Meldung auch für `AVI3`. Gleiche Meldung, andere Namensliste: beides in einem Fall anbieten, denn die Ursache ist wahrscheinlich dieselbe.

### G378: Drei Programmfehler beim Öffnen von „In mehreren Schritten analysieren“, und ein falscher Rat

**gebaut von Claude für Spock** (02.01.2027, Version 2.10.0). Bitte hier nicht bauen.

**1. `TypeError: 'dict' object is not callable`**, dreimal in derselben Sekunde (`zoom.clamp`, `places.fit`, `places.settled`). `stages.Window` legt den Stand in `self.state` ab und überdeckt damit `state()` des Fensters. Folge: Größe und Platz des Fensters werden weder begrenzt noch gemerkt. Die Analyse lief danach normal.

- Umbenennen, zum Beispiel in `self.plan`.
- Dasselbe Muster gibt es in `settings.Settings` (`self.keys`) und `merge.Window` (`self.group`). Ein Fehler ist daraus noch nicht bekannt, bitte gleich mit umbenennen.
- Ein Test, der alle Fensterklassen durchgeht: Kein Attribut darf eine Methode von `tk.Toplevel` überdecken. Eigene Methoden wie `destroy`, die das mit Absicht tun, stehen auf einer kurzen Liste.

**2. „Der Fall ist schon gemeldet“ bei einem Entwurf.** Der Fall hatte den Status „Entwurf“ und keinen Link. Ursache: `gui._show_fields` zeigt den Kasten, **bevor** `report_page.load_status` den Status des neuen Falls lädt. Der Kasten sieht deshalb noch den vorigen Fall, und der war gemeldet. Umgekehrt ist es schlimmer: Ein gemeldeter Fall kann so den Rat „melden“ bekommen.

- Erst den Status laden, dann den Kasten zeigen.
- Test: einen gemeldeten Fall öffnen, dann einen Entwurf, dann wieder den gemeldeten. Der Rat muss jedes Mal passen.
- Bitte nachsehen, ob in `_show_fields` noch etwas anderes den vorigen Fall liest.

### Noch ein Blick: Speicher

Nach dem ersten Suchen in „Texte & Vorschau“ stieg der Speicher bei Grinsel von 96 auf 755 MB. Bitte prüfen, ob er nach einer Weile wieder frei wird, so wie beim Index der Fehlersuche. Gehört zu G345. Bei Spock waren es am 01.01.2027 mit 2.9.0 nach einer Viertelstunde 981 MB.

---

Für alles gilt wie immer: nur lesen in Mod, Spiel und Spielständen (einzige Ausnahme: G375), nur die Standardbibliothek, Tests dazu, Anleitungen gleich mit, und was nicht sicher ist, steht als Vermutung da.

Nächste freie Nummer: G379.
