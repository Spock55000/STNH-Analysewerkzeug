# A.R.G.U.S. per avanzati

Per tutti quelli che vogliono cercare da sé i bug nella mod Star Trek: New Horizons (STNH) e gestire molte segnalazioni. Ti servono solo Stellaris, la mod e lo strumento. Come scaricarlo, avviarlo e fare la prima segnalazione è spiegato nella [guida per principianti](anfaenger.md). Tutto ciò che riguarda l’IA e i dettagli da consultare sono nella [guida per esperti](experte.md).

Cartelle, impostazioni, casi e file di avvio si chiamano ancora come prima, anche con il nome A.R.G.U.S. Lo strumento non modifica mai la mod. Quindi Fork (un programma con cui si scarica la beta) e Steam non si accorgono di nulla. Principio di base: ciò che sta nella segnalazione è stato provato nel gioco oppure è documentato nei file.

Scrivi subito in inglese: a questo livello non viene tradotto nulla. I testi del gioco tra «…» possono restare nella tua lingua. In grassetto qui ci sono pulsanti, aree, campi e caselle da spuntare.

- [1. La finestra](#1-la-finestra)
- [2. Caccia ai bug](#2-caccia-ai-bug)
- [3. Segnalazione bug](#3-segnalazione-bug)
- [4. Discord](#4-discord)
- [5. Errori di log](#5-errori-di-log)
- [6. Gestire le segnalazioni](#6-gestire-le-segnalazioni)
- [7. Ritest e integrazione](#7-ritest-e-integrazione)
- [8. Risposte degli sviluppatori](#8-risposte-degli-sviluppatori)
- [9. Suggerimenti](#9-suggerimenti)
- [10. Repo delle segnalazioni](#10-repo-delle-segnalazioni)
- [11. Versioni mod](#11-versioni-mod)
- [12. Piano di test](#12-piano-di-test)
- [13. Dopo il gioco](#13-dopo-il-gioco)
- [14. Impostazioni](#14-impostazioni)
- [15. Tabelle e finestre](#15-tabelle-e-finestre)
- [16. Log e problemi con lo strumento](#16-log-e-problemi-con-lo-strumento)
- [17. Limiti noti](#17-limiti-noti)

## 1. La finestra

- In alto a sinistra c’è la mod (passa il mouse: percorso completo), a destra la ricerca, il pulsante con il tuo ruolo e livello, **❓ Guida** e **⚙ Impostazioni**. Il numero di versione è in basso a destra e nella barra del titolo. Con un clic sul numero vedi tutte le versioni con le loro modifiche.
- La ricerca trova punti dello strumento e i tuoi casi. Scrivi una parola, anche una vecchia come «Segnalazione bug», e un clic ti ci porta.
- Un pulsante ha solo un simbolo? Tieni il mouse sopra per un attimo e compare cosa fa.
- Sotto ci sono le aree: **🏠 Inizio**, **🐞 Caso**, **📋 Segnalazioni** (panoramica di tutti i casi), **🔬 Controlla la mod** (a questo livello: Errori di log), **🧪 Prova** (piano di test e partite) e **🔄 Versioni**. Quello che un’area contiene è una riga più in basso.
- Le aree si possono riordinare con il mouse. Se lo spazio è poco, le ultime mostrano solo il simbolo e il nome appare accanto al mouse.
- **🏠 Inizio** mostra schede per ciò che fai spesso, sotto a sinistra i casi iniziati e a destra ciò che ti aspetta: domande, segnalazioni da ritestare, novità dal repo delle segnalazioni. **Adatta …** sceglie le schede.
- Ricordi ancora le nove schede di prima? «Che cosa si trova dove?» nella ricerca mostra dove è finito tutto.
- In fondo c’è scritto cosa sta facendo lo strumento (barra di stato). **⏹ Annullare** compare in alto finché è in corso qualcosa che si può fermare.
- Ruolo e livello li cambi in qualsiasi momento con il pulsante in alto a destra, il caso aperto resta. Il ruolo (giocatore, tester della beta, sviluppatore) decide le schede su «Inizio» e l’ordine delle aree. Se un pulsante porta a qualcosa di «Esperto», lo strumento ti propone di cambiare livello. Un’analisi già fatta resta leggibile a ogni livello.

### Beta o versione pubblica

In **⚙ Impostazioni**, alla voce **Edizione della mod**, scegli la beta o la versione pubblica dello Steam Workshop. Quando cambi, lo strumento rilegge tutto. Il caso aperto mantiene la sua versione mod: per l’altra edizione iniziane uno nuovo. «Solo nuovi» è separato per ogni edizione. Un log conta per l’edizione che era impostata quando è stato creato. Se la mod non è adatta alla versione del gioco, compare un avviso.

| Con la versione pubblica cambia questo | |
|---|---|
| Forum | `stnh_bugs_forum`, lo apre il pulsante **↗ Forum** |
| Segnalazione | uguale, con la riga «Mod Edition: Public (Steam Workshop)» |
| «Ritestare?» | nascosti, non c’è una cronologia delle modifiche |
| «Partita iniziata con» | resta vuoto, compilalo a mano se lo sai |

Dove le guide dicono «Beta», altrimenti si intende l’edizione scelta.

**Le mie versioni della mod** in **⚙ Impostazioni** → **Cartelle** accoglie quante copie della mod vuoi, ognuna con il suo nome e che cosa è. **＋ Cartella …** ne aggiunge una, **＋ Cerca tutte in una cartella …** le trova tutte sotto una cartella. Con **✓ Segnala da questa** scegli da dove nascono le segnalazioni. Una cartella senza indicazione vale come non pubblica. **Togli dall’elenco** toglie solo la voce, mai la cartella. Al primo avvio lo strumento chiede solo se qualcosa non è chiaro. Uno stato di sviluppo non diventa mai la beta da solo. Se escludi quella in uso, lo strumento passa all’altra.

## 2. Caccia ai bug

Area **🐞 Caso**. A sinistra ci sono i tre passi **Descrivere**, **Cercare** e **Segnalazione**, sotto ciò che c’è già (✓) e ciò che manca. Un clic ti porta al punto. Sopra c’è «Prossimo passo» con il pulsante adatto. Niente è bloccato, puoi andare a qualsiasi passo in qualsiasi momento. Questo titolo e il successivo si chiamano ancora come prima: «Caccia ai bug» sono i primi due passi, «Segnalazione bug» è il terzo.

![Area «Caso», passo 2 «Cercare»: a sinistra i tre passi con le spunte, al centro i riscontri, a destra i punti trovati con il codice](../en/bilder/fortgeschritten_1.png)

### Descrivere

- **＋ Nuovo caso**: ogni bug ha il suo caso, anche se si trova nello stesso evento (un avvenimento nel gioco). Esempio: un nome mancante e delle tecnologie mancanti in STH_borg.1007 sono due casi e due segnalazioni.
- Descrivi il bug oppure dettalo con Win + H. Forse non funziona in tutti i campi. Questo testo diventerà il «Problema» nella segnalazione: basta descriverlo bene una volta.
- **Titolo:** è facoltativo ed è lo stesso della segnalazione bug. Se è vuoto vale, in ordine: la tua prima riga, il titolo dallo screenshot, l’ID evento o la chiave, la data. Quello che vale ora è scritto in grigio nel campo vuoto. Una chiave è il nome interno con cui la mod indica qualcosa, per esempio `tr_might_5`.
- Ortografia: le parole sconosciute nel titolo, nella descrizione e nella segnalazione bug sono sottolineate in rosso appena fai una pausa mentre scrivi. Con il clic destro vedi i suggerimenti e **Memorizzare parola**. Niente viene cambiato da solo. Chiavi, ID evento, percorsi, comandi di testo, testo tra virgolette e tutte le parole dei testi della mod non vengono sottolineati. Il tedesco lo controlla il dizionario di Windows, anche l’inglese se è installato, altrimenti il vocabolario del gioco. Tutto senza Internet.
- «Già segnalato?» Dopo la ricerca e al caricamento, sotto l’elenco dei casi compare un avviso se un altro caso (anche dell’archivio) indica lo stesso ID evento o la stessa chiave. Vengono controllati solo i tuoi casi, non il forum.

### Immagini e salvataggi (facoltativo)

- Nel gioco premi Win + Shift + S, poi **📋 Immagine da appunti** o **🖼 File …**. Prendi lo screenshot giusto: quello che mostra il bug, per esempio il tooltip (la finestrella sotto il mouse) con le tecnologie e non una vecchia finestra di evento. Prima, nel gioco, attiva `debugtooltip` nella console: così si vedono anche l’ID evento e la chiave interna. Scrivi nella descrizione le cose importanti dell’immagine.
- Ogni nuova immagine si aggiunge. ◀ ▶ le scorre, ✕ toglie quella mostrata.
- **💾 Valutare salvataggi …** è molto consigliato per i bug nelle meccaniche di gioco.
  - Con un solo salvataggio la scheda **Salvataggi** mostra lo stato del tuo impero: origine, principi di governo, scorte e entrate per ogni risorsa, politica, tecnologie.
  - Con due (Ctrl + clic, prima e dopo il bug, il più possibile vicini) mostra cosa è cambiato nel tuo impero: tecnologie, tradizioni, modificatori, flag (segnaposto nello script), variabili, risorse, eventi attivati e aperti, imperi distrutti. Se l’evento trovato assegna qualcosa, lì c’è come rilevamento certo se è arrivato. I salvataggi entrano da soli nella segnalazione bug.
  - Pianeti: se nella descrizione o nei termini di ricerca c’è un ID del tooltip di debug (`[ID: #8258]`), lo strumento mostra classe, proprietario, stazione e giacimenti di quel pianeta con le definizioni. Segnala anche se manca la stazione adatta o se la risorsa è nascosta per il tuo impero (`visibility_prerequisite`).
  - Tecnologie: se il caso nomina una tecnologia (chiave come `tech_…` o il nome del gioco tra virgolette), c’è come rilevamento certo se il tuo impero l’ha ricercata. Basta un salvataggio nella segnalazione bug, se sono più di uno conta l’ultimo.

Raccogli mentre giochi: salvataggio, screenshot con `debugtooltip`, una frase di appunto. Salva i log prima del prossimo avvio del gioco, Stellaris li sovrascrive. In multigiocatore la console è disattivata e `debugtooltip` non funziona. Allora contano `error.log` e `game.log`.

### Cercare nella mod

**🔎 Cercare nella mod** richiede pochi secondi. Lo strumento ricava i **Termini di ricerca:** dalla descrizione, e tu puoi cambiarli. Sotto **Riscontri** c’è poi ciò che è stato trovato:

- l’evento con testi, attivatore, tecnologie assegnate con `potential` (la condizione per cui esistono) e righe di log;
- «RILEVAMENTI CERTI», per esempio «Segnaposto vuoto nel gioco» o «$chiave$ non esiste»;
- la «CATENA DI ATTIVAZIONE», se nella descrizione c’è una chiave interna (per es. `PLANET_KILLER_SUPER_BIO_INFEST_0`, maiuscole e minuscole non contano): oggetto → On-Action (attivatore nel gioco) → evento → effetti. Per i bug di meccanica segnala anche stranezze nello script, per es. rami vuoti in `random_list`. Sono indicazioni sul punto, non tutte sono bug;
- il «PRE-CONTROLLO»: a ogni ricerca lo strumento controlla da sé tutto ciò che si può controllare con certezza. Cosa esattamente, è spiegato nella [parte di consultazione per esperti](experte.md#il-controllo-preliminare-nel-dettaglio).

«Forse intendevi …?» Se nel caso c’è una chiave o un ID evento che non esiste né nella mod né nel gioco base, sotto i termini di ricerca compaiono fino a tre nomi simili. Con un clic ne usi uno nella ricerca, che riparte. La descrizione cambia solo se spunti la casella sotto. **è corretto** significa: è scritto bene, la chiave manca davvero.

La scheda **Dipendenze**, accanto ai riscontri, mostra: chi attiva l’evento, di cosa ha bisogno, cosa imposta, cosa attiva?

- Apri una riga con la piccola freccia: compaiono i punti collegati con file e riga. Con un clic su una riga vedi sotto il punto nel codice.
- «⚠ nessun punto trovato» è un’indicazione, non una prova: alcune cose le imposta il gioco stesso.
- **anche voci minori** mostra anche tipi di impero, effetti e simili. In alto puoi scrivere qualsiasi ID evento.
- L’elenco completo si trova, per ogni caso, come `abhaengigkeiten_<Event>.csv` nella cartella di debug.
- Vengono letti la mod non modificata e il gioco base (vanilla), non la tua mod di test.

Poco spazio: sugli schermi piccoli si chiudono da soli prima i testi di aiuto e poi l’anteprima dell’immagine, dopo si può scorrere la colonna di sinistra. **ⓘ** e **▾ Anteprima** li attivano a mano. Le linee tra descrizione e risultati si possono trascinare, con un doppio clic tornano al loro posto.

Un clic su un risultato mostra solo quel punto. **← Tutti i riscontri** sopra (o Esc) riporta al testo completo, dove stavi leggendo.

### Continua con la segnalazione

**Continua con la segnalazione** porta al terzo passo. Quando il caso è segnalato, in alto compare **💬 Sviluppatore …**, e accanto se c’è un messaggio in attesa o se devi ritestare ([sezione 8](#8-risposte-degli-sviluppatori)).

### Cercare bug simili

**🔁 Cercare bug simili** (sopra i riscontri) cerca in tutta la mod altri bug dello stesso tipo. Per ora c’è un tipo: segnaposto nei testi il cui obiettivo non viene mai salvato, per es. `[ziel_x.GetName]` senza `save_event_target_as = ziel_x`.

- È un sospetto, non una prova. In grigio c’è ciò che probabilmente è innocuo o che ha già un caso.
- I riscontri con la stessa causa stanno in una riga e diventano un’unica bozza. In basso c’è scritto quante saranno. Per le cose già note non ne viene creata nessuna.
- **Nota** dice cos’altro c’è nello script su quel nome: impostato solo come flag, salvataggio commentato, un nome simile (errore di battitura?).
- Le bozze in «Segnalazioni» si chiamano **trovato automaticamente**. Non viene mai segnalato nulla da solo. Nel menu del clic destro puoi eliminarle tutte insieme, ciò che è già segnalato resta.

## 3. Segnalazione bug

Area **🐞 Caso**, passo **Segnalazione**. Al centro ci sono i campi in quattro blocchi: «Caso», «Dove e quando», «Partita» e «PC». In una finestra stretta ci sono meno colonne. A destra vedi cosa manca ancora e il post finito.

1. **⇦ Prendere dal caso** prende titolo, evento, problema (il tuo testo), salvataggio e screenshot. I rilevamenti certi restano qui sotto **Riscontri**, perché sono in tedesco.
2. Compila i campi in inglese.
   - **Tipo di bug** (facoltativo): testo, evento, crash, bilanciamento o grafica. Così compaiono solo i campi necessari, **▸ Altri campi** mostra il resto. Ciò che è compilato resta visibile.
   - **Impero**: dopo la prima lettera compaiono suggerimenti, prima dai tuoi casi, poi dai tuoi salvataggi, poi gli imperi della mod. Puoi anche scrivere liberamente.
   - Poi anno, mappa (1400+ Map, 1400+ Map with borders o 3K Map), «Cosa / dove», «Responsabile», ultima azione e ultimo evento.
   - **Partita iniziata con** è la versione mod con cui è iniziata la campagna. Viene letta dalla cartella .git della beta (lì c’è la cronologia della mod), le ultime 6 versioni.
   - **Impostazioni della partita**: lo strumento le legge dal salvataggio: difficoltà, aggressività dell’IA e tutto ciò che si scosta dal solito, anche le impostazioni della mod come «Canon Mode». **⚙ Tutte …** mostra il resto. I nomi sono in inglese come nel gioco.
   - **Modalità di gioco** è giocatore singolo o multigiocatore. Lo strumento lo legge dal salvataggio, puoi cambiarlo.
   - **Sistema operativo** lo compila lo strumento da sé, per es. `Windows 11 25H2`, su Linux anche l’ambiente desktop e se Stellaris gira direttamente o tramite Proton. Hai giocato su un altro PC? Allora cambialo nel campo.
   - **Stellaris del** indica il negozio: Steam, GOG, Microsoft Store / Game Pass o other. Se lo strumento non è sicuro, il campo resta vuoto. Nella segnalazione va solo il nome del negozio, mai la cartella.
   - **Scheda grafica** e **RAM** entrano da sole nella segnalazione in caso di crash e bug grafici, altrimenti con la casella **Nella segnalazione**. Se ci sono più schede, scegli quella su cui gira Stellaris, lo strumento se la ricorda. Su Linux la scheda la scrivi tu. Lo strumento non legge numeri di serie né nomi dei computer.
   - «PC» si può richiudere, accanto compare in breve il contenuto. Viene comunque inviato tutto. Se lì manca il sistema operativo, la modalità di gioco o una scheda grafica richiesta, si apre da solo.
   - **Richiede una nuova partita**: spunta se una correzione non ha effetto in un salvataggio in corso, vedi la [sezione 11](#11-versioni-mod).
3. Scrivi i testi.
   - La sintesi o la domanda agli sviluppatori sono da una a tre frasi: il risultato e cosa vuoi sapere. Sta sempre, senza tagli, in cima al post.
   - **Possibile causa** solo se puoi dimostrarla. Se non è stata provata nessuna correzione, scrivi una breve domanda allo sviluppatore e togli la spunta **Correzione provata nella mod di test**.
   - Problema e causa nel forum stanno in un riquadro (casella **Problema e causa in un riquadro**).
4. I **Tag** sono le parole chiave nel forum. Lo strumento propone quelli adatti in base al tipo di bug, all’evento, a «Cosa / dove», alla causa e ai file trovati. Se non riconosce un tema, c’è solo «Bug». Con **🏷 Cambiare …** scegli tu, la tua scelta resta. **Fatto** prende ciò che è spuntato, anche il suggerimento non modificato. Esc chiude soltanto. Discord ne permette cinque per post, «Open» conta.
5. Allega ciò che aiuta: salvataggi, screenshot, `error.log` e l’**Estratto di game.log** (le righe con l’ID evento, automatico). Le immagini di Caccia ai bug arrivano da sole quando apri la scheda, anche quelle allegate dopo. Se cambi tu l’elenco qui, resta così, e le altre le prendi con **Dal caso**. ✕ toglie un’immagine solo dalla segnalazione, in Caccia ai bug resta.
6. Guarda il semaforo a destra sopra il post. Non blocca nulla.
   - Arancione: manca qualcosa di necessario (titolo, problema, versione mod, con «Crash» il rapporto di crash), oppure c’è ancora del testo in tedesco.
   - Grigio: mancano salvataggio, screenshot, passi per riprodurre o sintesi, oppure esiste già un caso su questo.
   - Verde: pronto.

### Crash

**💥 Allegare crash di Stellaris …** compare per crash e bug grafici. Quando va in crash, Stellaris crea una cartella in `crashes`, accanto alla cartella `logs`. Nella finestra è preselezionata la più recente, quelle più vecchie stanno sotto. Viene allegato solo dopo il tuo clic. Se il crash è più vecchio del tuo salvataggio o di un giorno, c’è un avviso.

La cartella entra nella segnalazione come un unico `.zip`, senza nome utente, nome del giocatore e dispositivi audio. Il tuo originale resta com’è. `minidump.dmp` manca sempre: contiene la memoria di lavoro, anche con nomi. Se qualcosa è troppo grande per Discord, resta fuori, e in basso nella barra di stato c’è scritto cosa. Con il tag «Crash» il rapporto di crash ci vuole. Se Stellaris non ne ha creato uno, spunta la casella **Non c’è un rapporto di crash**.

### Bug, suggerimento o domanda?

Se dal tuo testo sembra che qualcosa semplicemente non sia ancora stato inserito («manca ancora», «troppo poco», «not implemented»), sopra il post compare un avviso con tre pulsanti: **È un bug, segnalarlo**, **💡 Come suggerimento** (apre l’anteprima per un suggerimento) e **Come domanda** (mette «Question: » davanti al titolo inglese). Non blocca nulla e, dopo la tua scelta, in questo caso non ricompare. Compare anche nell’anteprima per il repo delle segnalazioni.

### Dati privati

- Se in testi, log o file CSV c’è un percorso come `C:\Users\Name\…`, nel pacchetto diventa `C:\Users\<user>\…`. Vale anche per `/home/Name/…` su Linux e per cartelle con il tuo nome utente in altri posti, per es. `D:\Eigene\Name\…`. Il nome del computer diventa `<pc>`. Gli originali restano come sono.
- Alla fine lo strumento controlla se il tuo nome utente compare ancora da qualche parte nel pacchetto, anche in `.zip` e nei salvataggi, e ti dice il file. Devi modificarlo tu.
- Le immagini nel pacchetto, nelle integrazioni e nel repo delle segnalazioni si chiamano `picture_1.png`, `picture_2.png` e così via. Se nella segnalazione ne nomini una, compare il nome nuovo. I tuoi originali mantengono il loro nome. Lo strumento non controlla cosa si vede negli screenshot.
- I salvataggi nel pacchetto sono copie senza nomi dei giocatori, il tuo originale resta com’è. Se un salvataggio ha una struttura insolita, non entra nel pacchetto. Lo strumento lo dice e propone la pagina che ci prova nel browser. In un salvataggio che colleghi soltanto, i nomi ci sono ancora.
- Se il salvataggio è già allegato a un caso segnalato con un link, sotto i salvataggi compare «Non caricare, solo collegare». Se è spuntato, nel post c’è il link e il file non entra nel pacchetto. Si confronta il contenuto, non il nome.

## 4. Discord

Nel server Discord della mod entri con l’invito [discord.gg/pdg](https://discord.gg/pdg). **↗ Forum** sopra l’anteprima apre il forum dei bug, secondo l’edizione del caso: «stnh-beta-forum» o «stnh_bugs_forum».

1. Premi il pulsante **▶ Passo** un passo dopo l’altro e ogni volta incolla in Discord (Ctrl + V): parole di ricerca (controlla i doppioni) → titolo → messaggio 1 → allegati → altri messaggi come risposta. Anche gli allegati entrano con Ctrl + V, tutti insieme (Discord accetta 10 file per messaggio). La cartella del pacchetto la crea il passo stesso. Il pulsante aspetta il blocco di 5 secondi del forum.
2. Clicca sui tag indicati dall’ultimo passo, per esempio «Open», «Bug», «Event».
3. Inserisci il **Link al post:** (in Discord: clic destro sul post → Copia link). Così il caso passa a «segnalato». Più tardi lo metti su confermato, risolto o respinto. **↗** apre il post nell’app di Discord, senza app nel browser. Con Invio nel campo si apre subito l’anteprima per il [repo delle segnalazioni](#10-repo-delle-segnalazioni), se **Anche al repo segnalazioni** è spuntato.
4. I casi affini con la stessa causa (per es. lo stesso schema in altri eventi) segnalali come risposta nel post esistente, non come nuova segnalazione.

**⌨ Con il tasto F8**: spunta la casella, poi resta in Discord: F8 → Ctrl + V → F8 → Ctrl + V … Una piccola finestra in alto a destra mostra cosa è appena stato copiato e anche avvisi, per es. con più di 10 file. Dopo l’ultimo passo F8 torna libero. Finché la casella è spuntata, F8 non reagisce in nessun altro programma, nemmeno in Stellaris. Un altro tasto: nel file `einstellungen.json` alla voce `discord_hotkey`, per es. `Strg+Alt+N`.

**Segnalazione lunga: post breve, il resto come file**: se la segnalazione non sta in un messaggio, nel post va una versione accorciata e il testo completo va in allegato come `report_details.md`. La sintesi resta sempre intera, vengono accorciati solo problema e causa. Una correzione lunga sta nell’allegato, il post vi rimanda. Senza spunta il testo viene diviso in più messaggi.

**Usa Discord** in **⚙ Impostazioni** → **Segnalazioni** disattiva tutto questo. Si segnala allora solo nel [repo delle segnalazioni](#10-repo-delle-segnalazioni), anche aggiunte e nuove prove. I link già nei tuoi casi restano. Anche gli sviluppatori possono disattivare Discord per tutti; in quel caso compare una volta in alto nella finestra. Se hai impostato la spunta di persona, vale la tua scelta.

Se l’app di Discord non fa nulla quando apri un messaggio, fai clic destro sul pulsante e scegli **↗ Apri nel browser**. Per cambiarlo in modo permanente c’è **Apri i messaggi in** nelle impostazioni.

## 5. Errori di log

Area **🔬 Controlla la mod**, **📄 Errori di log**. **▶ Valutare** legge gli errori che Stellaris scrive da sé in `error.log`. Nell’elenco ci sono anche i backup di `logs\backup`.

- I messaggi dello stesso tipo stanno in una riga con numero, file e riga. Aprendo la riga vedi quelli singoli.
- **Solo nuovi** (rosso): non c’erano con la versione mod precedente. Il confronto funziona solo quando lo strumento conosce i log di due versioni mod. Numeri di riga, numeri e nomi di imperi e flotte non contano. Se l’elenco è vuoto solo per via di questa casella, c’è scritto, con il pulsante **Mostrare tutti**.
- **Solo con punto nello script** nasconde i messaggi senza file.
- «Non più visti» non vuol dire sicuramente risolto: alcuni errori capitano solo in certe partite.
- **→ Creare caso** trasforma la riga scelta in un caso con messaggio, punto nel codice e log in allegato. Lo strumento non crea casi da solo. Se ne esiste già uno, il suo stato è nella colonna **Caso**.
- Con una mod di test nel playset (l’elenco delle mod nel launcher), nel log ci sono anche i suoi errori.

## 6. Gestire le segnalazioni

Il salvataggio è automatico: poco dopo che hai scritto, dopo la ricerca, con il pacchetto, quando carichi un altro caso e alla chiusura. L’elenco dei casi, in alto nell’area «Caso», mostra «ultimo» e «creato», il caso caricato è segnato con «◀ attuale». Puoi cambiare caso mentre la ricerca è in corso: il risultato va nel caso per cui è stata avviata.

### La panoramica

L’area **📋 Segnalazioni** mostra tutti i casi in una tabella. Nel ruolo «Sviluppatore» si chiama **✅ Compiti**, vedi [Compiti per gli sviluppatori](#compiti-per-gli-sviluppatori).

- In alto puoi filtrare per stato o tag o fare una ricerca, e con **▾** su ogni intestazione adatta anche per più valori insieme. Gli elenchi a discesa in alto mostrano la stessa cosa, se non ci sta c’è scritto «diversi». Le domande aperte si filtrano anche da «Titolo». Un clic su un’intestazione ordina.
- Con un doppio clic apri il caso. Un caso archiviato torna così nell’elenco.
- I casi archiviati sono nascosti. Il pulsante a destra sopra la tabella ne indica il numero e li mostra fino al prossimo avvio, anche quelli trovati con la ricerca. In **⚙ Impostazioni** puoi farli comparire con **mostra sempre**.
- Se sono selezionati dei casi (più di uno con Ctrl o Shift + clic), sopra compare una barra con tutto ciò che si può fare: **Impostare stato:**, **🏷 Tag …** e **⧉ Unire …**. Più veloce con il clic destro → **🏷 Cambia stato**: un clic cambia il caso. Se è nel repo segnalazioni e lì hai i diritti, lo stato va subito in pubblico, l’ultima riga del menu lo dice prima. **↩ Annulla modifica** resta poi un momento in alto nella finestra.

### Stato

Tra parentesi c’è il nome nel forum, compare anche passando il mouse:

- bozza, pronto, segnalato (Open), confermato, accettato (To be Fixed)
- risolto in sviluppo (Fixed in Dev), da ritestare (Pending Beta Testing)
- risolto in parte (viola, nel forum non esiste), il tester dice: risolto (verde chiaro, nel forum sempre Pending Beta Testing)
- voluto così (Working as Intended), errore utente (User Error), risolto e respinto (Closed)

«pronto» significa: la segnalazione è finita e va solo incollata. L’unione non la cambia, con il link diventa «segnalato». «risolto» serve per la chiusura da parte del team e si può ancora scegliere a mano. I casi più vecchi non hanno uno stato finché non ne scegli uno nel passo «Segnalazione».

### Compiti per gli sviluppatori

Lavori alla mod? Scegli in alto a destra il ruolo «Sviluppatore»: allora **✅ Compiti** mostra in ordine le segnalazioni aperte del repo delle segnalazioni: le più gravi in alto, poi i crash. In alto filtri per ambito e in base a chi ci sta lavorando.

![«Compiti» nel ruolo di sviluppatore: a sinistra le segnalazioni aperte con stato e gravità, a destra quella scelta con il punto nel codice e i pulsanti](../en/bilder/fortgeschritten_2.png)

- A destra c’è la segnalazione scelta: punto nel codice, come riprodurre, salvataggio e problema. **Prossimo ▶** passa alla successiva.
- **🙋 Me ne occupo io** dice a tutti che ci stai lavorando. Se qualcuno è stato più veloce, non parte nulla e compare chi. **↩ Rilascia di nuovo** annulla la presa in carico.
- **❓ Domanda …**, **✔ Risolto in sviluppo** e **Voluto** impostano lo stato corrispondente. La scelta **Gravità** dice quanto è grave il bug. **↩ Annulla modifica** compare poi per poco in alto nella finestra.
- Tutto questo è un commento pubblico con il tuo nome GitHub. Per farlo devi avere effettuato l’accesso e avere i diritti nel repo delle segnalazioni. Per guardare non serve.
- **🌐 Recupera come caso …** ne ricava un caso tuo, **↔ Confronta il punto** mostra il punto in due edizioni della mod.

### Tag per molti casi

**🏷 Tag …** cambia tutti i casi selezionati insieme. **Usare suggerimento** dà a ogni caso senza tag il suo suggerimento, i tag esistenti restano. Nella tabella ci sono una colonna e un filtro apposta. L’elenco dei tag è in **⚙ Impostazioni**.

### Unire

Se più bozze hanno la stessa causa, selezionale e clicca su **⧉ Unire …** (anche con il clic destro). L’anteprima mostra il risultato, un + precede i nuovi allegati. In alto scegli il **Caso principale**, che mantiene titolo e segnalazione. Si aggiungono le descrizioni, i compiti, le immagini, i salvataggi e i file degli altri, le cose uguali una sola volta. Gli altri restano poi invariati nell’archivio, sotto «Posizione» c’è in quale caso sono confluiti. Un clic su «Aprire caso» li recupera. Le voci del piano di test puntano poi al caso principale. Una vecchia analisi resta leggibile. **⚙ Confronta impostazioni …**, con clic destro su più casi selezionati, mostra se sono stati giocati con le stesse impostazioni. È un indizio, non una causa.

### Archivio ed eliminazione

- Clic destro in «Segnalazioni»: sposta i casi nell’archivio o eliminali, anche più di uno insieme. I casi eliminati finiscono, con la loro cartella, nel cestino di Windows. Prima ti viene chiesta conferma con tutti i titoli, per i casi segnalati con un avvertimento. Il log di debug e la cartella della segnalazione bug restano.
- **Altro**, **🗄 Sposta nell’archivio …** in Caccia ai bug sposta i casi nell’archivio (`faelle\_archiv`): Sì = caso scelto, No = tutti tranne quello attuale.
- **🗑** in Caccia ai bug scarta il caso aperto: dopo una conferma nel cestino, per i casi segnalati con un avvertimento. Se non è mai stato salvato, vengono solo svuotati i campi.

### Dove sono i casi

Per ogni caso c’è un file `faelle\<Anlagezeit>.json` e una cartella `fallordner\<Fall-ID>`. Immagini e salvataggi vengono copiati lì appena li alleghi. Così lo stato resta conservato, anche se il gioco sovrascrive un salvataggio automatico. Se togli un allegato, sparisce anche la copia. Lo stesso salvataggio in molti casi occupa spazio una volta sola, le cartelle dei casi condividono il file. Sparisce solo con l’ultimo caso che ne ha bisogno. Le copie delle versioni precedenti le riunisce, dopo una conferma, **💾 Unire salvataggi identici** (in **⚙ Impostazioni**).

## 7. Ritest e integrazione

### Cosa devo ritestare?

**🔁 Ritestare?** (area Segnalazioni, solo beta, dopo ogni nuova versione) mostra i casi segnalati e confermati i cui file sono cambiati dalla segnalazione. «modificato esso stesso» significa: proprio questo evento, oggetto o testo. «è cambiato solo il file» significa: qualcos’altro nello stesso file. I casi con lo stato «da ritestare» compaiono sotto da soli: se il bug è sparito, «Ritestato» li fa diventare «il tester dice: risolto», altrimenti di nuovo «confermato». Un caso ricompare solo se, dopo il ritest, qualcosa cambia ancora.

### Registrare il risultato

**🔁 Ritestato …** c’è per i casi segnalati nella segnalazione bug e in «Segnalazioni», lì anche con il clic destro.

- Controlla la versione mod, scegli la mappa (vuota se non conta), se serve spunta **in una nuova partita** e scegli **✓ È risolto** o **✗ Il problema c’è ancora**. **＋ Un’altra mappa** aggiunge una seconda riga con il suo risultato.
- Sotto, ciò che è nuovo o diverso, se vuoi con immagine o salvataggio. L’integrazione in inglese si compone da sola.
- **✓ Registrare**, **📋 Copiare** e **🌐 Al repo segnalazioni** fissano il risultato nel caso. Accanto a «Registrare» c’è prima quale stato ne risulta: se è tutto risolto, «il tester dice: risolto». Se funziona su una mappa e non su un’altra, «risolto in parte», seguito da «2 su 3 risolti». Se il caso era già più avanti e il problema c’è ancora ovunque, torna «confermato».
- Per ogni mappa conta l’ultimo ritest con la stessa versione mod, anche su più giorni. Quando arriva l’ultima mappa mancante, il caso diventa verde chiaro. In «Segnalazioni» vedi le mappe se passi il mouse sullo stato.
- In alto ci sono tutti i ritest e quale mappa manca ancora con questa beta.

### Integrazione

**➕ Integrazione …** (negli stessi posti, solo per i casi segnalati): hai notato qualcosa in più dopo? Scrivilo sotto **Novità**, se vuoi con un punto, un’immagine o un salvataggio. La segnalazione e lo stato restano come sono.

- Sotto c’è il testo inglese, puoi cambiarlo. A questo livello il tuo testo compare non tradotto.
- **📋 Copiare** serve per il forum. Copiato non vuol dire ancora inviato: dopo spunta **è nel forum**. **🌐 Al repo segnalazioni** c’è se il caso ha lì una segnalazione. Dopo una conferma il testo compare lì come commento, e lo strumento mette la spunta da sé. Ciò che è già da tempo nel forum puoi registrarlo qui e spuntarlo subito.
- I salvataggi escono solo come copia senza nomi dei giocatori, che tu li copi per Discord o li metta nel repo delle segnalazioni. Se i nomi non si possono togliere in modo sicuro, il salvataggio non viene inviato, e la finestra lo indica.
- In «Segnalazioni» la colonna **Integrazioni** mostra cosa si è aggiunto: «➕ 1» è un’integrazione, «🔁 1» un ritest. Ciò che non è ancora stato trasmesso è segnato «aperto». Si può filtrare anche così, anche in alto sotto «Stato». Nella finestra la stessa cosa è nella colonna **Tipo**.

## 8. Risposte degli sviluppatori

Se uno sviluppatore scrive nel forum sotto il tuo post, incolla il suo testo in **💬 Sviluppatore …**. Il pulsante c’è in alto nell’area «Caso» appena il caso è segnalato, nel passo «Segnalazione» accanto a «Stato del caso» e in «Segnalazioni» per il caso selezionato, lì anche con il clic destro. Se il team fa una domanda nel repo delle segnalazioni, su «Inizio» compare «1 domanda»: un clic porta la domanda nella cronologia. Tra parentesi c’è il numero di messaggi. Il caso ottiene così una cronologia: a sinistra tutti i messaggi, a destra quello scelto.

- **Questo è:** scegli che tipo di messaggio è: Domanda, Bug confermato, Soluzione confermata, È integrata, Rimosso, Da provare, Voluto, Non è un bug, è un suggerimento o Solo per informazione. Sotto c’è come si va avanti. Se il messaggio nomina solo una parte delle chiavi del caso, anche questo è scritto lì, prima che tu cambi lo stato.
- Se è adatto un altro stato, è indicato sotto, con **Usare questo stato** lo cambi. Da solo non cambia mai. Lo vedi e lo cambi anche in alto nella finestra, è lo stesso della segnalazione bug. Accanto c’è come si chiama nel forum, per esempio «da ritestare · Pending Beta Testing».
- Scrivi tu la risposta. **📋 Copiare risposta** la mette negli appunti, dopo il messaggio risulta risposto. Nulla viene inviato da solo.
- «Non è un bug, è un suggerimento»: allora compaiono due pulsanti. **💡 Continuare come suggerimento** mette il caso su «voluto così» e apre l’anteprima del suggerimento, o il suggerimento che esiste già. **Creare solo suggerimento** lascia lo stato, se riguarda solo una parte. Il caso resta con link e cronologia. In «Segnalazioni» accanto allo stato c’è «→ Suggerimento», nel suggerimento **↗ Il suo caso** riporta indietro. Non viene inviato nulla. Se il caso è nel repo delle segnalazioni e lì hai i diritti, compare anche **🌐 Segnare anche nel repo come suggerimento …**: dopo un’anteprima lì arriva il commento «Kind: Suggestion», e la segnalazione diventa un suggerimento.
- **🗑 Eliminare** sopra il messaggio (o Canc sulla sua scheda) rimuove proprio quello, dopo una conferma. **↶ Ripristinare** lo recupera finché la finestra è aperta.
- In «Segnalazioni» c’è 💬 davanti a ogni caso con messaggi, un clic apre la cronologia. 💬❓ significa: una domanda aspetta risposta. Il filtro **domanda aperta** mostra solo queste. Gli altri messaggi non aspettano risposta.
- Il nome dello sviluppatore resta sul tuo PC, non entra in nessun pacchetto né in nessuna richiesta.

## 9. Suggerimenti

**💡 Nuovo suggerimento** (in «Segnalazioni», in modalità principiante e in Caccia ai bug come **💡 Non è un bug? Nuovo suggerimento**) serve quando qualcosa non è un bug, per es. un mantenimento troppo alto.

- Tre campi per ogni punto: com’è adesso? Cosa propongo? Perché? In inglese, per favore. **＋ Punto** ne raccoglie altri, anche in più giorni. Il salvataggio è automatico, con un doppio clic in «Segnalazioni» riapri il suggerimento.
- Fatto? Togli la spunta a **nel post** o elimina il punto con ✕.
- **📊 Entrate da salvataggio …** inserisce una riga per ogni risorsa, anche più di una insieme. I nomi sono quelli del tuo impero, per es. `sr_crew` per gli Undine si chiama «Bio-Forms».
- Il pulsante **▶ Passo** copia prima il titolo, poi il post. Con la casella **⌨ Con il tasto F8** funziona senza lasciare Discord. **Testi in riquadro** si può disattivare. Dopo aver copiato c’è scritto come si va avanti: invia, se vuoi crea un thread, inserisci il link.
- In alto c’è in quale canale va: beta in `stnh_beta_suggestions`, versione pubblica in `stnh_suggestions`. Resta così anche se dopo cambi edizione.

**💡 Da questo caso …** (Caccia ai bug) trasforma il caso aperto in un suggerimento. **Riprendere i testi dal caso** copia descrizione e segnalazione nei tre campi. Prima leggi e modifica l’anteprima, poi conferma. Il caso resta, poi lo stesso pulsante apre il suggerimento collegato. Lo stesso si può fare in «Segnalazioni» con il clic destro su un caso: **💡 Trasformare in suggerimento …**. Se il caso è ancora una bozza, lo strumento poi ti chiede una volta se spostarlo nell’archivio.

## 10. Repo delle segnalazioni

Il [repo delle segnalazioni](https://spock55000.github.io/stnh-reports/) è la raccolta pubblica delle segnalazioni su GitHub. La strada per Discord resta accanto.

### Segnalare un caso

La casella **Anche al repo segnalazioni** sta accanto a «Richiede una nuova partita». Se è spuntata, l’anteprima si apre appena hai inserito il link al post e premuto Invio. Altrimenti sotto il link c’è «È nel forum. Anche al repo segnalazioni?» con **🌐 Anteprima e segnalare …**. La stessa finestra la apre **🌐 Segnalare al repo segnalazioni …** sotto la cartella del pacchetto. Accesso e invio funzionano come nella [guida per principianti](anfaenger.md#per-finire-il-repo-delle-segnalazioni). In più:

- Non inserire mai un codice che ti ha mandato qualcun altro. L’accesso è nell’archivio credenziali di Windows, **Esci da GitHub** lo cancella.
- Prima di creare, lo strumento controlla su GitHub se quel post ha già una segnalazione. In tal caso non ne crea una seconda e si ricorda solo il link. Se il controllo non riesce, non viene segnalato nulla. Poi nel caso c’è «✓ Nel forum e nel repo» con entrambi i link.
- Se la segnalazione dietro il tuo link l’ha scritta un’altra persona, lo strumento chiede: sei tu? Un «Sì» ricorda il nome se la segnalazione viene da Discord, e non lo chiede mai più. Se è solo lo stesso errore, il caso resta collegato. Se il link era sbagliato, il caso torna a essere una bozza. Finché non rispondi, lì non va nessuno stato. I tuoi nomi sono in **⚙ Impostazioni** → **Segnalazioni**, alla voce **Il tuo nome nelle vecchie segnalazioni**.
- Se il caso è già oltre «segnalato» e hai i diritti nel repo, lo stato può andare subito come commento, se vuoi. Scheda grafica e RAM vengono inviate se sono nella segnalazione bug.
- Dopo l’invio la finestra indica quali file devi ancora allegare, con i pulsanti per cartella e segnalazione. Trascinali in un commento nel browser e spunta **allegato**.
- I salvataggi nella cartella sono già copie senza nomi dei giocatori, compresse in .zip, perché GitHub non accetta .sav. Se un salvataggio ha una struttura insolita, lo strumento non ne fa una copia ripulita e rimanda alla pagina [files.html](https://spock55000.github.io/stnh-reports/files.html). I log passano sempre da questa pagina. Un’immagine della memoria di lavoro (`minidump.dmp`) non viene mai inviata.
- Le immagini le allega lo strumento stesso, se il programma GitHub CLI (`gh`) è presente in una versione recente e puoi scrivere nel repo. Ogni immagine si può prima guardare e deselezionare. Altrimenti stanno anch’esse nell’elenco.
- **📎 Allegare file dopo …** (in «🔄 Confrontare» sotto «Solo da te») mostra tutte le segnalazioni a cui mancano ancora dei file.

### Confrontare

**🔄 Confrontare** (in alto in «Segnalazioni») confronta i tuoi casi con il repo delle segnalazioni, in sola lettura. L’abbinamento avviene tramite il link al post.

- **Nuove segnalazioni nel repo**: scarica quelli selezionati, anche più di uno insieme. Se dietro c’è «Forse uguale a», riguarda lo stesso evento o la stessa chiave.
- **Stati più recenti nel repo**: lì è cambiato qualcosa, da te no. **Accetta tutti** li imposta da te, **↩ Annulla modifica** torna indietro. In **Diverso su entrambi i lati** c’è ciò che è cambiato su entrambi i lati, solo allora devi decidere. Viene proposto il più avanzato dei due.
  - **Quello del repo** prende lo stato da lì. **Tenere solo qui** non cambia nulla nel repo, lo strumento lo richiede solo quando una delle parti cambia. **Più tardi** lo rimanda al prossimo confronto. Con la casella **Mostrare anche i decisi** una riga torna.
  - **🌐 Mandare il mio al repo …** vale anche per più casi selezionati: una finestra mostra tutte le righe con il vecchio e il nuovo stato. Solo il clic lì scrive i commenti, uno dopo l’altro con una breve pausa. **Fermare** si può in qualsiasi momento. In caso di errore si ferma da sé e dice cosa è già stato inviato. Per questo devi aver fatto l’accesso a GitHub e avere i diritti nel repo delle segnalazioni, altrimenti c’è scritto il motivo.
  - La stessa cosa c’è nel caso: se nel repo lo stato è diverso, nella segnalazione bug compare **🌐 Dare lo stato anche al repo …**.
- **Risposte del team**: commenti che il team ha scritto nel repo sotto i tuoi casi. **💬 Mettere nella cronologia** inserisce quelli selezionati nella cronologia con lo sviluppatore, con nome, data e una scelta preimpostata per «Questo è:». **Non serve** li nasconde. Ogni commento arriva una sola volta. I tuoi, quelli del bot e le semplici righe come «Status: Fixed» qui non ci sono, e nello stato nulla cambia da solo. Vale anche per i tuoi suggerimenti, lì le trovi poi sotto **💬 Risposte**.
- **Solo da te**: casi segnalati che lì mancano. **🌐 Segnalare …** apre il caso con l’anteprima. **🌐 Segnalare tutti i mancanti …** mostra un elenco di tutti i casi con un post in Discord, oppure solo quelli selezionati se ne hai selezionati più di uno e clicchi su «Segnalare …». Un clic su una riga mostra esattamente il testo che diventerà pubblico. Dove si nota qualcosa (resti in tedesco, il tuo nome utente, forse già presente), la spunta non è messa. Solo **🌐 Segnalare 12 pubblicamente** (il numero è quello degli spuntati) li invia, uno dopo l’altro con una breve pausa. **Fermare** si può in qualsiasi momento, il giro successivo continua con il resto. Anche qui lo strumento controlla prima di ogni segnalazione se esiste già.
- **Cancellato dal repo** appare quando una delle tue segnalazioni lì non esiste più. Per ogni caso scegli **Scollegare dalla segnalazione**, **Segnala di nuovo …**, **Lasciare così** o **🗑 Caso nel cestino …**. Nulla cambia da solo, e alle segnalazioni cancellate non si invia più nulla. Dopo il distacco lo strumento chiede se anche il caso deve finire nel cestino.
- Poi in «Segnalazioni» le colonne **N. repo** e **Da** mostrano cosa c’è lì. Il nome resta in questo elenco, non entra in nessun caso, pacchetto o richiesta a un’IA. Se il repo conosce già un evento, c’è scritto nella segnalazione bug sotto il semaforo.
- All’avvio e poi ogni 30 minuti lo strumento guarda da solo, in sola lettura. Sul pulsante appare allora un numero. In **⚙ Impostazioni** → **Segnalazioni** lo disattivi (**Cercare nuove segnalazioni all’avvio**) o cambi l’intervallo (**Poi ricontrollare, ogni**). Nei tuoi casi non entra nulla finché non clicchi. Se qualcun altro ha cambiato lo stato lì, in questo elenco compare con 🌐 davanti. Lo strumento guarda anche quando apri l’elenco, al massimo ogni cinque minuti.
- Per gli sviluppatori: se apri una segnalazione ancora in stato «Aperto», nel repo segnalazioni può passare da sola a «Visto», visibile a tutti. La prima volta lo strumento lo chiede. Dopo compare ogni volta **↩ Annulla modifica**, e in **⚙ Impostazioni** → **Segnalazioni** c’è un interruttore. 👀 mostra in «Segnalazioni» e durante il confronto cosa qualcuno del team ha già visto.

### Una segnalazione è ancora attuale?

**Ancora attuale? …** mostra in una finestra grande se sono cambiati i punti citati da una segnalazione: a sinistra i punti, a destra «Allora» e «Adesso» affiancati, con le modifiche a colori e con simboli. Il pulsante c’è nel confronto, nel pool di test e con un clic destro sui casi con segnalazione. Nei casi senza segnalazione e nei riscontri la stessa strada si chiama **↔ Confronta con un’altra versione**. È solo un confronto, senza IA, e il risultato resta sul tuo PC. Cambiato non vuol dire risolto: se un bug è davvero sparito lo mostra solo il gioco, per questo c’è **✅ Nel piano di test**. Se l’edizione segnalata non è sul tuo PC, ne scegli un’altra in alto. Quando arriva una nuova beta, una striscia in alto nella finestra propone di controllare in una volta tutte le segnalazioni aperte. A mano si fa nel confronto con **Quali segnalazioni riguarda la nuova beta? …**, anche per le segnalazioni non prese.

### Prendere un caso

**🌐 Prendere caso …** (in alto in «Segnalazioni») apre una segnalazione del repo come tuo caso: inserisci numero o link, guarda, **Creare caso**. Titolo, testi, tag, versione, mappa, impero, stato e link vengono con sé.

- Lo strumento scarica allegati e immagini solo se sei d’accordo. Prima vedi nome e dimensione. Si scarica solo da GitHub e solo ciò che è riconosciuto come immagine, testo, archivio o salvataggio.
- Se per questa segnalazione c’è già un caso, se vuoi viene completato: riceve solo ciò che gli manca, i tuoi testi restano.
- Il testo è di altri, anche questo è scritto nel caso. Si legge soltanto, non viene inviato nulla.

## 11. Versioni mod

L’area **🔄 Versioni** mostra cosa è diverso tra due edizioni della mod. Per **A** e per **B** c’è una scelta ciascuno, che apre un elenco: tutte le edizioni delle tue impostazioni e, sotto ognuna, le sue versioni con numero e data. In alto scrivi una parte del nome, della versione o della data per cercare. **▶ Confronta A con B** mostra cosa è diverso in B rispetto ad A, in sola lettura. **⇄ Scambia** inverte i due, **🕘 Recenti** richiama una coppia precedente. Per questo non serve una beta.

- Se una cartella ha una cronologia Git, nell’elenco ci sono le sue ultime cinque versioni, **Mostrare le più vecchie …** ne mostra di più. Se è arrivata una nuova beta, si trova da sola contro quella che già conosci. Se hai cambiato tu qualcosa nella cartella, compare come «con modifiche tue». Senza Git c’è solo la cartella, e lo strumento confronta file per file.
- Se A è più recente di B, lo strumento te lo dice ma non ti ferma. Se sono uguali, il pulsante è grigio. Se non c’è nulla da scegliere, **⚙ Indica cartelle …** porta all’elenco.
- **📋 Riassunto …** copia una versione breve in inglese, per esempio per Discord: che cosa è nuovo, che cosa è risolto secondo lo stato e che cosa esiste per ora solo in sviluppo. Se un lato non è pubblico, lo strumento chiede prima.
- Le segnalazioni del repository che nominano un punto cambiato compaiono con il loro numero. Cambiato non vuol dire risolto, lo dice solo lo stato.
- Il confronto è per eventi, oggetti di script e chiavi di testo, non per righe. Un clic mostra vecchio e nuovo.
- Che cosa provare prima? Eventi, mappe e tutto ciò che aveva già segnalazioni sono in alto. **✅ Aggiungi al piano di test …** ne fa punti per il piano di test, e prima scegli. Dallo stato di sviluppo non si può, di proposito.
- **Testo mancante** mostra i nuovi oggetti senza testo inglese o tedesco. Se la fonte ha una cronologia Git, un clic sulla riga mostra anche quando il file è stato modificato l’ultima volta.
- **Riguarda** mostra in alto ciò che tocca i tuoi casi (anche archiviati): forse un bug è risolto. Se nel repo c’è una segnalazione in merito, lì compaiono numero e titolo, e un doppio clic la apre. Per guardare si apre ovunque il sito web, con un clic destro anche GitHub.
- Nuova partita? Alcune modifiche non hanno effetto in un salvataggio in corso. Per le mappe c’è «Serve una nuova partita», per imperi predefiniti, sistemi di partenza, origini ed eventi che partono solo all’inizio del gioco «Probabilmente serve una nuova partita». La seconda è una supposizione. Se non c’è scritto nulla, lo strumento non lo sa. Nel caso c’è per questo la casella **Richiede una nuova partita** (segnalazione bug e «💬 Sviluppatore …»). In «Segnalazioni» davanti allo stato compare allora 🆕.
- Quando Fork scarica una nuova beta, lo strumento lo segnala nel log e rilegge i file della mod.

## 12. Piano di test

**✅ Piano di test** nell’area **🧪 Prova** apre una finestra a parte con le voci che vuoi controllare in questo giro. Può stare su un altro monitor, anche quando lo strumento è ridotto a icona.

### Prendere le voci

- **🌐 Piani degli sviluppatori …** scarica i piani di test aperti dalla pagina del repo delle segnalazioni: scegli, guarda, importa. Stato e note restano se più tardi scarichi di nuovo un piano. Un piano non cambia mai le tue voci, anche se hanno lo stesso nome. Nella voce c’è da quale piano viene. Va su Internet solo dopo il tuo clic, in sola lettura e solo a quella pagina, senza accesso e senza dati su di te o sul tuo PC.
- **🧪 Pool di test …** mostra chi sta provando quale punto di questi piani. **✋ Lo provo io** prende un punto e lo porta nel tuo piano di test, **↩ Restituisci** lo libera. **Risultati dal mio piano di test** raccoglie ciò che lì hai spuntato. In basso vedi esattamente che cosa esce, solo **🌐 Invia pubblicamente** lo invia come tuo commento sotto il piano. Per questo devi aver fatto l’accesso a GitHub. Nessuno è escluso, e dopo 14 giorni di silenzio un punto è di nuovo libero. Se l’elenco è vuoto, lì c’è scritto perché. Se un punto viene da una segnalazione, un doppio clic la apre. Sotto la tabella, **↗ Vedi segnalazione**, **↗ Vedi piano** e **Apri il mio caso** aprono ciò che appartiene al punto selezionato. Gli sviluppatori creano un punto con **🌐 Punto per altri tester …**, in un piano nuovo o esistente. Prima si vede tutto il testo. Se più persone provano lo stesso punto, ci sono tutti i nomi, e accanto ogni risultato con versione e nota. Se i risultati non coincidono, è un’informazione importante e non un errore. **Non ancora provato da me** nasconde quello che hai già controllato.
- **Da file …** legge una lista di testo: per ogni voce una riga `[ ] 1.2 Handel`, sotto la descrizione rientrata. Per saperne di più: [Formato della lista di testo](experte.md#formato-della-lista-di-testo).
- **📋 2 di 6 elenchi** in alto apre i tuoi elenchi: da un file, da un piano degli sviluppatori, da «Versioni mod» o i tuoi punti. Un tocco sulla riga mette la spunta, nella tabella ci sono solo i punti degli elenchi spuntati. Togliere la spunta non elimina nulla. **Tutti** e **Nessuno** le mettono o le tolgono tutte in una volta, da otto elenchi in su c’è un campo di ricerca. Per rinominare e rimuovere usa il clic destro o **Elenco**. I file nella cartella `testplaene` compaiono lì da soli, **📂 Aprire cartella** ti ci porta. Se su un elenco c’è «nuova versione», un tocco lì legge il file modificato. Stato e note restano.
- **＋ Punto mio** e **✎ Modificare** per scrivere a mano. L’ordine è per impero, poi per titolo.
- **Impero …** inserisce l’impero in tutte le voci che non ne hanno uno, anche per una lista già importata. Durante l’importazione la domanda arriva da sola, con un suggerimento preso dal testo.

### Spuntare

- **✓ Sì, a posto**, **– Non testabile** e **⏳ Più tardi** passano alla voce aperta successiva. Con **✗ No, un bug** la voce resta, così puoi scrivere una nota.
- **✗ No, un bug** crea anche una bozza, con ora, immagine e salvataggio più recente. Quindi: nel gioco Win + Shift + S, seleziona un’area, poi tocca «No, un bug». Il caso aperto resta com’è, non viene analizzato nulla. **↗ Aprire bozza** ti ci porta. Un’immagine viene usata una sola volta. Se negli appunti ce n’è ancora una vecchia, toglila nella bozza con ✕.
- Con il dito: scorrendo muovi elenco, testo e nota, con un tocco scegli una voce. Per questo le barre di scorrimento sono più larghe. Tenendo premuto vedi che cosa fa un pulsante, senza attivarlo.
- I divisori tra elenco, descrizione e nota si possono trascinare, un doppio clic li ripristina. In una finestra larga la tabella è a sinistra. In una piccola cedono prima i quattro pulsanti grandi, infine scorre la parte con descrizione e nota.
- La finestra si vede sopra il gioco solo in modalità finestra o senza bordi, non a schermo intero vero.
- **Riaprire tutto** inizia un nuovo giro: stato e note degli elenchi spuntati vengono svuotati. Prima viene salvato tutto in `testplan_<Datum>_<Uhrzeit>.json`. Le bozze restano come sono.
- Dopo ogni modifica il salvataggio è automatico in `testplan.json` accanto allo strumento. A destra sopra la nota c’è quando è stato fatto l’ultimo.

### Voci per casi segnalati

**🔗 Collegare caso …** serve per le voci che ricontrollano un caso già segnalato. In una lista di testo si può fare anche con la riga `Fall: 2026-12-25_232901` (l’identificativo è il nome del file del caso).

- **✓ Sì, a posto** registra lì un ritest, il caso diventa «il tester dice: risolto». Se più voci appartengono allo stesso caso, solo quando sono tutte a posto. La risposta poi è pronta (**➕ Risposta …**), la invii solo tu.
- **✗ No, un bug** apre «Ritestato» con «Il problema c’è ancora» e la tua nota, invece di creare un secondo caso. **Questo è un altro bug** crea comunque una bozza.
- Se cambi la risposta, il caso riprende lo stato precedente, se nel frattempo nessuno l’ha cambiato.
- Se non è collegato nulla ma la voce sembra un caso segnalato, lo strumento chiede prima di creare la nuova bozza. Non collega mai da solo.

## 13. Dopo il gioco

Se lo strumento è acceso mentre giochi, dopo la chiusura di Stellaris mostra un breve riepilogo:

- Nuovi messaggi in `error.log`: quelli che non c’erano in nessun log precedente. Quelli selezionati vanno nella bozza, i primi cinque tipi sono già selezionati. La primissima volta non c’è ancora un confronto.
- L’ultimo salvataggio e i nuovi screenshot dall’avvio, dal gioco (F11) e da Windows. Togli ciò che non c’entra.
- Se Stellaris è andato in crash, è scritto in alto, con data e ora. Con la casella spuntata, il rapporto di crash va nella bozza.
- Vale la pena una bozza? Lo strumento spiega in parole semplici i messaggi noti, se clicchi sulla riga. Dice solo ciò che dice il messaggio stesso. Quelli sconosciuti restano senza spiegazione.
- **→ Creare bozza** ne fa un caso in «Segnalazioni». Il caso aperto resta com’è. I messaggi che differiscono solo per un valore stanno in una sola riga della bozza, con tutti i valori. Sotto scegli **Un caso collettivo** o **Un caso per causa**. Il pulsante dice quante bozze verranno create.

Per disattivare: la casella **Mostrare dopo il gioco** nella finestra o **Riepilogo dopo il gioco** in **⚙ Impostazioni**. In modalità principiante non compare. Lo strumento non cambia nulla nel gioco, controlla solo se è in esecuzione.

### Log di gioco e partite

Stellaris svuota `game.log` e `error.log` a ogni avvio. Dopo il gioco, lo strumento li salva entrambi compressi nella cartella `spiellogs`, una cartella per partita. Se non era in esecuzione, recupera all’avvio successivo. In **⚙ Impostazioni** → **Log di gioco** puoi disattivarlo, oppure con **Salvare i log anche in background** attivarlo anche a strumento chiuso. Lì importi anche i backup dei vecchi script. I log restano sul tuo PC, perché contengono nomi di altri giocatori. **🎮 Partite …** nella scheda Errori di log mostra per ogni partita quali anni hai giocato e quando. Se hai caricato un salvataggio più vecchio, gli anni scartati sono tratteggiati e non contano da nessuna parte. Se era solo una rapida occhiata a un vecchio stato, lo strumento chiede quale vale.

**Copiare i salvataggi durante il gioco**, nelle stesse impostazioni, è disattivato di serie. Se è attivo, lo strumento copia ogni nuovo salvataggio nella cartella `spielstaende` mentre giochi, con data e ora nel nome. Così restano anche quelli automatici che Stellaris altrimenti sovrascriverebbe. Le copie occupano spazio: un salvataggio è di solito di 5–15 MB.

**📈 Economia …** nella finestra delle partite mostra come si sviluppano gli imperi dei giocatori: flotte, entrate, scorte, accordi commerciali e soggetti con i loro tributi. Scegli una partita a sinistra, poi **▶ Valutare**. Ogni salvataggio è un punto: più ce ne sono, più è preciso. **Scegliere salvataggi …** prende anche file da un’altra cartella, per esempio quelli dell’host. «Cosa salta all’occhio» dà numeri, non verdetti: clicca una riga e sotto leggi come può succedere in modo innocuo. Si valuta solo a Stellaris chiuso.

Sotto vedi quanti secondi ha richiesto un anno di gioco e da quando ci vuole di più. È un indizio, non una causa: le pause e una velocità diversa non sono nel log. Due partite si possono affiancare. I punti sulla linea del tempo sono casi che hai creato mentre giocavi, e per i messaggi di `error.log` è indicata la data di gioco. **📊 Aprire nell’analizzatore di log** apre la partita nel browser, con economia, guerre, classifiche e mappa. Questa parte è di Grinsel e non ha bisogno di Internet. Popolazione e imperi ci sono solo se la registrazione è attivata nel gioco: Contacts → Adv Diplomacy → Advanced country data logging options. Sopra ci sono le impostazioni della partita dal suo salvataggio più recente, **⚙ Impostazioni …** le mostra tutte.

## 14. Impostazioni

**⚙ Impostazioni** in alto a destra c’è a ogni livello. A sinistra scegli l’area, tutto ha effetto subito.

- **Generale**: edizione della mod, ortografia (**Sottolineare parole sconosciute**), riepilogo dopo il gioco e **Lingua**. La scelta con la bandiera (tedesco, inglese, finlandese) cambia subito tutta l’interfaccia (inglese = britannico), il post per il forum resta in inglese. Log di debug, valutazione dei salvataggi e CSV restano in tedesco. Per migliorare le traduzioni: `sprachen.json` (testo tedesco → `en`, `fi`), poi riavvia lo strumento.
- **Io sono** (in «Generale»): giocatore, tester della beta o sviluppatore. Gli sviluppatori hanno due righe in più in «Cartelle», per lo stato di sviluppo e per la cartella di pubblicazione. Nessuno dei due è pubblico, nulla da lì finisce in una segnalazione. La stessa scelta la fai con il pulsante in alto a destra. La vedi solo tu.
- **Aspetto**: colore, forma, dimensione, daltonismo, icona e aggiunta alla barra delle applicazioni. Cosa c’è, è spiegato in [Aspetto nel dettaglio](experte.md#aspetto-nel-dettaglio).
- **Cartelle**: mod, Stellaris, log, salvataggi e versioni di Stellaris salvate. ✓ significa trovato. Se dopo «Cartelle» c’è ⚠, una non è stata trovata. Un clic sulla mod in alto a sinistra nella finestra principale apre subito quest’area.
- **Segnalazioni**: archivio, tag, **Usa Discord** e ogni quanto lo strumento guarda nel repo delle segnalazioni.
- **Manutenzione**: **🔎 Controllare configurazione** mostra con ✓ e ✗ se tutto funziona e dice cosa manca. **🧹 Riordinare cartella debug** elenca tutte le cartelle con titolo, data e dimensione. «⚠ il caso non esiste più» significa che il caso corrispondente non c’è più. Quelle scelte finiscono nel cestino dopo una conferma. Il caso aperto e `fehler.log` restano sempre.
  **⬆ Cercare nuova versione …** c’è solo nel pacchetto senza installazione di Python, altrimenti la nuova versione la scarica Fork. Prima di installare, lo strumento salva lo stato precedente con casi, suggerimenti, piano di test e impostazioni in una cartella `_sicherung_…`. Non tocca immagini e salvataggi. Prima del clic su **⬆ Installare e riavviare** la finestra mostra le novità.
  **Cercare una nuova versione una volta al giorno**: il pacchetto lo chiede una volta al secondo avvio. Senza un sì non va nulla su Internet. Se c’è una nuova versione, al posto del numero di versione c’è una freccia con quella nuova, un clic apre la stessa finestra.
  **🧹 Pulire i vecchi backup** mostra le cartelle `_sicherung_…` con data e dimensione. Quelle scelte finiscono nel cestino dopo una conferma, la più recente resta sempre.
- **Info su A.R.G.U.S.**: versione e segnalazione di un problema.

### Lingua

**Lingua** si trova in ⚙ Impostazioni, area Generale. Tedesco, inglese e finlandese sono completi. Se in un’altra lingua manca un testo, compare in inglese. Ciò che ha tradotto un’IA è indicato come tale. **✏ Segnalare testo errato …** lì accanto aiuta a migliorarlo: cerca il testo, scrivi quello corretto, copialo e invialo tu su GitHub.

## 15. Tabelle e finestre

- Tabelle: un clic su un’intestazione ordina, il piccolo **▾** accanto filtra. Con il clic destro su un’intestazione trovi colonne e larghezze, con il clic destro su una riga la copia. Tutto il resto è in [Tabelle nel dettaglio](experte.md#tabelle-nel-dettaglio).
- Ricerca nei testi: Ctrl + F in ogni campo di testo, per es. nei riscontri. Invio passa al successivo, Shift + Invio torna indietro, Esc chiude. Una parola selezionata viene usata subito.
- Secondo monitor: tutte le finestre si riaprono dove le avevi lasciate. **⧉** (a destra delle schede «Riscontri» … e sopra l’anteprima della segnalazione bug) mostra il testo in una finestra propria. Lì si aggiorna insieme, e la finestra resta anche quando lo strumento è ridotto a icona. Lì il testo non si può modificare.

### Che cosa significano i colori

La stessa regola ovunque. C’è sempre una parola o un segno.

- Rosso: rotto, oppure non si può annullare. I pulsanti per annullare, scartare ed eliminare sono bordeaux.
- Arancione: qui devi fare qualcosa. Anche il pulsante più importante è arancione.
- Verde: pronto.
- Blu: cliccabile o selezionato.
- Grigio: solo informazione.

## 16. Log e problemi con lo strumento

In basso a destra ci sono **🗒** (log), **🩺** (log di debug), **🛠 Segnalare problema** e il numero di versione. Passa il mouse su un simbolo per vederne il nome:

- **Log**: tutti i messaggi di stato dall’avvio.
- **Log di debug**: cosa hai usato nello strumento e cosa succede in background, in diretta e solo da leggere. «Mostrare» sceglie un tipo, per es. Caso, gli errori ci sono sempre. Ctrl + F cerca, **📂 Aprire cartella** porta ai file. Se scorri verso l’alto, puoi leggere con calma. Entrambe le finestre ricordano la posizione e si riaprono al prossimo avvio se erano aperte alla chiusura. La scelta «Errore» mostra solo ciò che è andato storto nello strumento, con i dettagli. Dopo un errore il pulsante rosso porta subito lì.
- **🛠 Segnalare problema** è per errori dello strumento stesso, non della mod. Il vecchio rapporto di crash è qui dentro. Il pulsante c’è anche in **⚙ Impostazioni** e nel log di debug. Dopo un errore dello strumento sul pulsante c’è «⚠». Se passi dal browser, la finestra chiede poi se ha funzionato e svuota i campi solo dopo il tuo sì.
  - Bastano un titolo e tre brevi campi. In più lo strumento raccoglie da sé: versione, crash ed errori del programma, il risultato di «Controllare configurazione», alcune impostazioni e gli ultimi pulsanti premuti. Il caso aperto e un’immagine vengono inclusi solo se lo vuoi.
  - Chiavi, accessi, il tuo nome, il nome del tuo computer, percorsi completi e indirizzi della tua rete vengono tolti dallo strumento. In basso c’è tutto ciò che esce, puoi modificarlo.
  - **📋 Copiare** e **💾 Salvare …** servono per passarlo ad altri, **🌐 Segnalare su GitHub …** crea la segnalazione pubblicamente nel repo dello strumento. Con un accesso a GitHub funziona direttamente, prima vedi titolo e testo. Senza accesso si apre il browser: il titolo c’è già, la segnalazione la incolli con Ctrl + A e Ctrl + V. Nulla viene inviato da solo.
  - **🤖 Copia lo stato per un’IA …** descrive come testo che cosa mostra ora lo strumento, per un’IA che ti aiuta. Lo vedi prima. Casi, testo digitato, chiavi e percorsi non ci sono.
  - Dopo un crash, al prossimo avvio lo strumento ti chiede se vuoi segnalarlo. Succede anche se Windows lo chiude durante lo spegnimento. Se non si avvia affatto, il rapporto è in `debug/startfehler.md`.

**📂 Debug** sotto «Altro», nell’area «Caso», apre la cartella con tutti i passi del caso attuale. Cosa c’è in questa cartella e cosa annota lo strumento in caso di blocchi e crash è spiegato nella [parte di consultazione per esperti](experte.md#la-cartella-di-debug).

## 17. Limiti noti

La valutazione dei salvataggi considera solo il tuo impero e i pianeti di cui indichi l’ID, non flotte o imperi dell’IA nel dettaglio. Non può controllare condizioni con trigger (interrogazioni) propri della mod, per es. `has_ancrel`, e lo dice.
