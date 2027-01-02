# A.R.G.U.S. edistyneille

Kaikille, jotka etsivät itse vikoja modista Star Trek: New Horizons (STNH) ja hallitsevat monta ilmoitusta. Tarvitset vain Stellariksen, modin ja työkalun. Lataaminen, käynnistäminen ja ensimmäinen raportti neuvotaan [aloittelijan ohjeessa](anfaenger.md). Kaikki tekoälyyn liittyvä ja tarkistettavat yksityiskohdat ovat [asiantuntijan ohjeessa](experte.md).

Kansiot, asetukset, tapaukset ja käynnistystiedosto ovat A.R.G.U.S.-nimenkin alla entisellään. Työkalu ei koskaan muuta modia. Fork (ohjelma, jolla beta haetaan) ja Steam eivät siis huomaa mitään. Periaate: kaikki, mitä raportissa sanotaan, on joko testattu pelissä tai todennettu tiedostoista.

Kirjoita heti englanniksi, sillä tällä tasolla mitään ei käännetä. Pelistä ”…”-merkkeihin kopioidut tekstit saavat olla omalla kielelläsi. Lihavoidut sanat ovat tässä painikkeita, osioita, kenttiä ja valintaruutuja.

- [1. Ikkuna](#1-ikkuna)
- [2. Vianetsintä](#2-vianetsintä)
- [3. Vikaraportti](#3-vikaraportti)
- [4. Discord](#4-discord)
- [5. Lokivirheet](#5-lokivirheet)
- [6. Ilmoitusten hallinta](#6-ilmoitusten-hallinta)
- [7. Uudelleentestaus ja lisäilmoitus](#7-uudelleentestaus-ja-lisäilmoitus)
- [8. Kehittäjien vastaukset](#8-kehittäjien-vastaukset)
- [9. Ehdotukset](#9-ehdotukset)
- [10. Raporttivarasto](#10-raporttivarasto)
- [11. Modin versiot](#11-modin-versiot)
- [12. Testaussuunnitelma](#12-testaussuunnitelma)
- [13. Pelaamisen jälkeen](#13-pelaamisen-jälkeen)
- [14. Asetukset](#14-asetukset)
- [15. Taulukot ja ikkunat](#15-taulukot-ja-ikkunat)
- [16. Loki ja työkalun ongelmat](#16-loki-ja-työkalun-ongelmat)
- [17. Tunnetut rajoitukset](#17-tunnetut-rajoitukset)

## 1. Ikkuna

- Ylhäällä vasemmalla on modi (vie hiiri päälle, niin näet koko polun), oikealla haku, painike, jossa ovat roolisi ja tasosi, **❓ Opas** ja **⚙ Asetukset**. Versionumero on aivan alhaalla oikealla ja otsikkopalkissa. Numeron napsautus näyttää kaikki versiot ja niiden muutokset.
- Haku löytää työkalun kohtia ja tapauksesi. Kirjoita sana, vaikka vanha, kuten ”Vikaraportti”, ja napsautus vie perille.
- Onko painikkeessa pelkkä kuvake? Pidä hiirtä hetki sen päällä, niin näet, mitä se tekee.
- Niiden alla ovat osiot: **🏠 Alku**, **🐞 Tapaus**, **📋 Ilmoitukset** (yleiskuva kaikista tapauksista), **🔬 Tarkista modi** (tällä tasolla: Lokivirheet), **🧪 Testaa** (testaussuunnitelma ja pelikerrat) ja **🔄 Versiot**. Osion sisältö näkyy riviä alempana.
- Osiot voi järjestää uudelleen hiirellä. Kun tila käy vähiin, viimeiset näyttävät vain symbolinsa, ja nimi näkyy hiiren kohdalla.
- **🏠 Alku** näyttää kortteja asioille, joita teet usein, ja niiden alla vasemmalla aloitetut tapaukset ja oikealla sen, mikä odottaa sinua: kysymykset, uudelleen testattavat raportit ja uutiset raporttirepositoriosta. **Muokkaa …** valitsee kortit.
- Muistatko vielä aiemmat yhdeksän välilehteä? ”Mikä on nyt missä?” haussa näyttää, minne kaikki on siirtynyt.
- Aivan alhaalla näkyy, mitä työkalu juuri tekee (tilarivi). **⏹ Keskeytä** näkyy ylhäällä niin kauan kuin käynnissä on jotain pysäytettävää.
- Roolin ja tason voit vaihtaa milloin tahansa oikean yläkulman painikkeella, ja avoin tapaus säilyy. Rooli (pelaaja, betatestaaja, kehittäjä) määrää ”Alku”-näkymän kortit ja osioiden järjestyksen. Jos painike vie johonkin ”Asiantuntija”-tason toimintoon, työkalu tarjoaa tason vaihtoa. Valmis analyysi on luettavissa joka tasolla.

### Beta vai julkinen versio

Kohdassa **⚙ Asetukset** valitset asetuksesta **Modin versio** joko betan tai julkisen version Steam Workshopista. Kun vaihdat, työkalu lukee kaiken uudelleen. Avoin tapaus pitää modiversionsa, joten aloita toista versiota varten uusi. ”Vain uudet” lasketaan kummallekin versiolle erikseen. Loki kuuluu sille versiolle, joka oli valittuna lokin syntyessä. Jos modi ei sovi pelin versioon, työkalu huomauttaa siitä.

| Julkisessa versiossa on toisin | |
|---|---|
| Foorumi | `stnh_bugs_forum`, painike **↗ Foorumi** avaa sen |
| Raportti | sama, lisänä rivi ”Mod Edition: Public (Steam Workshop)” |
| ”Testaa uudelleen?” | piilotettu, muutoshistoriaa ei ole |
| ”Tallennus aloitettu versiolla” | jää tyhjäksi, täytä itse, jos tiedät |

Kun ohjeissa lukee ”beta”, muuten tarkoitetaan valittua versiota.

**Omat versioni modista** kohdassa **⚙ Asetukset** → **Kansiot** ottaa niin monta modin kopiota kuin haluat, jokaisen omalla nimellä ja tiedolla siitä, mikä se on. **＋ Kansio …** lisää yhden, **＋ Etsi kaikki kansiosta …** löytää kaikki kansion alta. Painikkeella **✓ Raportoi tästä** valitset, mistä raportit syntyvät. Kansio ilman valintaa ei ole julkinen. **Poista listalta** poistaa vain merkinnän, ei koskaan kansiota. Ensimmäisellä käynnistyksellä työkalu kysyy vain, jos jokin on epäselvää. Kehitysversiosta ei koskaan tule betaa itsestään. Jos asetat käytössä olevan kohtaan ”Älä käytä”, työkalu vaihtaa toiseen.

## 2. Vianetsintä

Osio **🐞 Tapaus**. Vasemmalla ovat kolme vaihetta **Kuvaile**, **Hae** ja **Raportti**, niiden alla se, mitä on jo (✓) ja mitä puuttuu. Napsautus vie kyseiseen kohtaan. Niiden yläpuolella on ”Seuraavaksi” ja sopiva painike. Mitään ei lukita, voit hypätä mihin vaiheeseen tahansa milloin tahansa. Tämä ja seuraava otsikko ovat vielä entisillä nimillään: ”Vianetsintä” tarkoittaa kahta ensimmäistä vaihetta ja ”Vikaraportti” kolmatta.

![Osio ”Tapaus”, vaihe 2 ”Hae”: vasemmalla kolme vaihetta väkäsineen, keskellä osumat, oikealla löydöt ja koodi](../en/bilder/fortgeschritten_1.png)

### Kuvaile

- **＋ Uusi tapaus**: jokainen vika saa oman tapauksensa, vaikka se olisi samassa tapahtumassa (event) kuin toinen. Esimerkki: puuttuva nimi ja puuttuvat teknologiat tapahtumassa STH_borg.1007 ovat kaksi tapausta ja kaksi raporttia.
- Kuvaile vika tai sanele se painamalla Win + H. Sanelu ei ehkä toimi kaikissa kentissä. Tästä tekstistä tulee myöhemmin raportin ”Ongelma”, joten yksi hyvä kuvaus riittää.
- **Otsikko:** on vapaaehtoinen ja sama kuin vikaraportissa. Jos se on tyhjä, käytetään järjestyksessä: ensimmäistä itse kirjoittamaasi riviä, kuvakaappauksen otsikkoa, tapahtumatunnusta tai avainta, päivämäärää. Voimassa oleva näkyy harmaana tyhjässä kentässä. Avain on sisäinen nimi, jolla modi tuntee jonkin asian, esimerkiksi `tr_might_5`.
- Oikeinkirjoitus: tuntemattomat sanat otsikossa, kuvauksessa ja vikaraportissa alleviivataan punaisella, kun kirjoittamiseen tulee tauko. Napsautus hiiren oikealla näyttää ehdotukset ja kohdan **Muista sana**. Mitään ei muuteta itsestään. Avaimia, tapahtumatunnuksia, polkuja, tekstikomentoja, lainausmerkeissä olevaa tekstiä ja modin teksteissä esiintyviä sanoja ei alleviivata. Saksan tarkistaa Windowsin sanakirja, samoin englannin, jos sanakirja on asennettu, muuten pelin sanasto. Kaikki toimii ilman nettiä.
- ”Onko jo ilmoitettu?” Haun jälkeen ja latauksen yhteydessä tapausluettelon alle tulee huomautus, jos jokin toinen tapaus (myös arkistosta) mainitsee saman tapahtumatunnuksen tai avaimen. Vain omat tapauksesi tarkistetaan, ei foorumia.

### Kuvat ja tallennukset (valinnainen)

- Paina pelissä Win + Shift + S ja sitten **📋 Kuva leikepöydältä** tai **🖼 Tiedosto …**. Ota oikea kuvakaappaus: sellainen, jossa vika näkyy, siis esimerkiksi työkaluvihje (pieni ikkuna hiiren alla) teknologioineen eikä vanha tapahtumaikkuna. Kytke pelin konsolista ensin `debugtooltip` päälle, niin kuvaan tulevat myös tapahtumatunnus ja sisäinen avain. Kirjoita kuvan tärkeimmät asiat kuvaukseen.
- Jokainen uusi kuva lisätään muiden joukkoon. ◀ ▶ selaa, ✕ poistaa näkyvissä olevan.
- **💾 Arvioi tallennuksia …** kannattaa ehdottomasti, kun vika on pelin mekaniikassa.
  - Yhdestä tallennuksesta välilehti **Tallennukset** näyttää imperiumisi tilan: alkuperän (origin), valtioperiaatteet, resurssien varastot ja tulot, politiikat ja teknologiat.
  - Kahdesta (Ctrl + napsautus, ennen ja jälkeen vian, mahdollisimman läheltä toisiaan) se näyttää, mikä imperiumissasi muuttui: teknologiat, perinteet, muuntimet (modifiers), liput (skriptin merkit), muuttujat, resurssit, lauenneet ja avoimet tapahtumat ja tuhotut imperiumit. Jos löydetty tapahtuma antaa jotain, varmistettuna havaintona lukee, menikö se perille. Tallennukset liitetään vikaraporttiin itsestään.
  - Planeetat: jos kuvauksessa tai hakusanoissa on tunnus debug-työkaluvihjeestä (`[ID: #8258]`), työkalu näyttää planeetan luokan, omistajan, aseman ja esiintymät määrittelyineen. Se ilmoittaa myös, jos sopiva asema puuttuu tai resurssi on piilotettu imperiumiltasi (`visibility_prerequisite`).
  - Teknologiat: jos tapauksessa mainitaan teknologia (avain kuten `tech_…` tai pelin nimi lainausmerkeissä), varmistettuna havaintona lukee, onko imperiumisi tutkinut sen. Tähän riittää yksi vikaraporttiin liitetty tallennus, ja jos niitä on useita, viimeinen ratkaisee.

Kerää pelatessasi: tallennus, kuvakaappaus `debugtooltip` päällä ja yhden lauseen muistiinpano. Ota lokit talteen ennen pelin seuraavaa käynnistystä, sillä Stellaris kirjoittaa niiden päälle. Moninpelissä konsoli on pois päältä, joten `debugtooltip` ei toimi siellä. Silloin ratkaisevat `error.log` ja `game.log`.

### Hae modista

**🔎 Hae modista** kestää muutaman sekunnin. Työkalu poimii **Hakusanat:** kuvauksesta, ja voit muuttaa niitä. Sen jälkeen kohdassa **Löydöt** näkyy, mitä löytyi:

- tapahtuma teksteineen, laukaisimineen, annettuine teknologioineen ja niiden `potential`-ehtoineen (ehto, jolla teknologia on tarjolla) sekä lokiriveineen;
- ”GESICHERTE BEFUNDE” (varmistetut havainnot), esimerkiksi paikkamerkki jää pelissä tyhjäksi tai $avain$ ei ole olemassa;
- ”AUSLÖSEKETTE” (laukaisuketju), jos kuvauksessa on sisäinen avain (esim. `PLANET_KILLER_SUPER_BIO_INFEST_0`, isoilla ja pienillä kirjaimilla ei ole väliä): kohde → On-Action (pelin laukaisin) → tapahtuma → vaikutukset. Mekaniikkavioissa se ilmoittaa myös skriptin erikoisuuksista, esimerkiksi tyhjistä haaroista `random_list`-rakenteessa. Ne ovat vihjeitä oikeaan kohtaan, eivät kaikki ole vikoja;
- ”VORPRÜFUNG” (esitarkistus): työkalu tarkistaa jokaisella haulla itse sen, minkä voi varmasti tarkistaa. Mitä tarkalleen, kerrotaan [asiantuntijan hakuosassa](experte.md#esitarkistus-yksityiskohtaisesti).

”Tarkoititko …?” Jos tapauksessa on avain tai tapahtumatunnus, jota ei ole modissa eikä peruspelissä, hakusanojen alle tulee enintään kolme samankaltaista nimeä. Napsautus ottaa nimen hakuun ja hakee uudelleen. Kuvaus muuttuu vain, jos alla oleva valintaruutu on rastitettu. **on oikein** tarkoittaa: kirjoitettu oikein, avain todella puuttuu.

Löytöjen viereinen välilehti **Riippuvuudet** näyttää: kuka laukaisee tapahtuman, mitä se tarvitsee, mitä se asettaa ja mitä se laukaisee?

- Avaa rivi pienellä nuolella, niin näet vastakohdat tiedostoineen ja rivinumeroineen. Rivin napsautus näyttää koodikohdan sen alla.
- ”⚠ kohtaa ei löytynyt” on vihje, ei todiste: osan asettaa peli itse.
- **myös vähäpätöiset** tuo näkyviin imperiumityypit, vaikutukset ja vastaavat. Ylhäälle voi kirjoittaa minkä tahansa tapahtumatunnuksen.
- Koko luettelo on tapauskohtaisesti debug-kansiossa nimellä `abhaengigkeiten_<Event>.csv`.
- Työkalu lukee muuttamattoman modin ja peruspelin (vanilla), ei testimodiasi.

Vähän tilaa: pienillä näytöillä ensin ohjetekstit ja sitten kuvan esikatselu taittuvat itsestään piiloon, ja sen jälkeen vasenta saraketta voi vierittää. **ⓘ** ja **▾ Esikatselu** vaihtavat ne käsin. Kuvauksen ja osumien välisiä viivoja voi vetää, ja kaksoisnapsautus viivaan palauttaa ne.

Osuman napsautus näyttää vain sen kohdan. Sen yläpuolella oleva **← Kaikki löydöt** (tai Esc) vie takaisin koko tekstiin, siihen kohtaan, jota luit.

### Jatka raporttiin

**Jatka raporttiin** vie kolmanteen vaiheeseen. Kun tapaus on ilmoitettu, ylhäällä näkyy **💬 Kehittäjä …** ja sen perässä, odottaako viesti tai pitäisikö sinun testata uudelleen ([kohta 8](#8-kehittäjien-vastaukset)).

### Etsi samanlaisia vikoja

**🔁 Etsi samanlaisia vikoja** (osumien yläpuolella) etsii koko modista lisää samanlaisia vikoja. Tällä hetkellä lajeja on yksi: tekstien paikkamerkit, joiden kohdetta ei koskaan tallenneta, esimerkiksi `[ziel_x.GetName]` ilman riviä `save_event_target_as = ziel_x`.

- Tämä on epäily, ei todiste. Harmaalla näkyy se, mikä on luultavasti harmitonta tai mistä on jo tapaus.
- Löydöt, joilla on sama syy, ovat yksi rivi, ja niistä tulee yksi luonnos. Alhaalla näkyy, montako luonnosta syntyy. Jo tunnetuista ei synny yhtään.
- **Huom.** kertoo, mitä muuta nimestä skriptissä on: asetettu vain lipuksi, tallennus kommentoitu pois, samankaltainen nimi (kirjoitusvirhe?).
- Ilmoituksissa luonnosten nimi on **löydetty automaattisesti**. Mitään ei koskaan ilmoiteta itsestään. Oikean painikkeen valikosta ne voi poistaa kaikki kerralla, ja jo ilmoitetut säilyvät.

## 3. Vikaraportti

Osio **🐞 Tapaus**, vaihe **Raportti**. Keskellä kentät ovat neljässä ryhmässä: ”Tapaus”, ”Missä ja milloin”, ”Peli” ja ”Tietokone”. Kapeassa ikkunassa sarakkeita on vähemmän. Oikealla näet, mitä vielä puuttuu, sekä valmiin viestin.

1. **⇦ Tuo tapauksesta** hakee otsikon, tapahtuman, ongelman (tekstisi), tallennuksen ja kuvakaappauksen. Varmistetut havainnot jäävät täällä kohtaan **Löydöt**, sillä ne ovat saksaksi.
2. Täytä kentät englanniksi.
   - **Vian laji** (vapaaehtoinen): teksti, tapahtuma, kaatuminen, tasapaino tai grafiikka. Silloin näkyvät vain tarvittavat kentät, ja **▸ Lisää kenttiä** näyttää loput. Täytetyt kentät pysyvät näkyvissä.
   - **Imperiumi**: ensimmäisen kirjaimen jälkeen tulee ehdotuksia, ensin tapauksistasi, sitten tallennuksistasi ja sitten modin imperiumeista. Voit myös kirjoittaa vapaasti.
   - Lisäksi vuosi, kartta (1400+ Map, 1400+ Map with borders tai 3K Map), ”Mitä / missä”, ”Vastuuhenkilö”, viimeisin toiminto ja viimeisin tapahtuma.
   - **Tallennus aloitettu versiolla** on modin versio, jolla kampanja aloitettiin. Se luetaan betan .git-kansiosta (siellä on modin historia), 6 viimeisintä versiota.
   - **Pelin asetukset** työkalu lukee tallennuksesta: vaikeustaso, tekoälyn aggressiivisuus ja kaikki tavallisesta poikkeava, myös modin asetukset kuten ”Canon Mode”. **⚙ Kaikki …** näyttää loput. Nimet ovat englanniksi kuten pelissä.
   - **Pelimuoto** on yksinpeli tai moninpeli. Työkalu lukee sen tallennuksesta, ja voit muuttaa sitä.
   - **Käyttöjärjestelmä** täyttyy itsestään, esim. `Windows 11 25H2`. Linuxissa mukaan tulee myös työpöytäympäristö ja se, pyöriikö Stellaris suoraan vai Protonin kautta. Pelasitko toisella koneella? Muuta silloin kenttää.
   - **Stellaris-kauppa** kertoo, mistä peli on: Steam, GOG, Microsoft Store / Game Pass tai other. Jos työkalu ei ole varma, kenttä jää tyhjäksi. Raporttiin tulee vain kaupan nimi, ei koskaan kansiota.
   - **Näytönohjain** ja **Muisti** tulevat raporttiin itsestään kaatumisissa ja grafiikkavioissa, muuten kun rastitat kohdan **Raporttiin**. Jos ohjaimia on useita, valitse se, jolla Stellaris pyörii, ja työkalu muistaa sen. Linuxissa kirjoitat ohjaimen itse. Sarjanumeroita ja tietokoneen nimiä työkalu ei lue.
   - ”Tietokone”-ryhmän voi taittaa kiinni, ja viereen jää lyhyt tieto sisällöstä. Mukaan tulee silti kaikki. Jos sieltä puuttuu käyttöjärjestelmä, pelimuoto tai haluttu näytönohjain, ryhmä avautuu itsestään.
   - **Vaatii uuden pelin**: rastita, jos korjaus ei vaikuta jo käynnissä olevassa tallennuksessa, katso [kohta 11](#11-modin-versiot).
3. Kirjoita tekstit.
   - Tiivistelmä tai kysymys kehittäjille on yhdestä kolmeen lausetta: lopputulos ja mitä haluat tietää. Se on aina lyhentämättömänä viestin alussa.
   - **Mahdollinen syy** vain, jos voit osoittaa sen todeksi. Jos yhtään korjausta ei ole testattu, kirjoita kehittäjälle lyhyt kysymys ja poista rasti kohdasta **Korjaus testattu testimodissa**.
   - Ongelma ja syy näkyvät foorumilla laatikossa (valintaruutu **Ongelma ja syy laatikossa**).
4. **Tunnisteet** ovat foorumin tagit. Työkalu ehdottaa sopivia vian lajin, tapahtuman, kentän ”Mitä / missä”, syyn ja löydettyjen tiedostojen perusteella. Jos se ei tunnista aihetta, siellä lukee vain ”Bug”. Painikkeella **🏷 Muuta …** valitset itse, ja valintasi säilyy. **Valmis** ottaa käyttöön sen, mikä on rastitettu, myös muuttamattoman ehdotuksen. Esc vain sulkee. Discord sallii viisi tagia viestiä kohti, ja ”Open” lasketaan mukaan.
5. Liitä mukaan se, mistä on apua: tallennukset, kuvakaappaukset, `error.log` ja **game.log-ote** (rivit, joilla on tapahtumatunnus, automaattisesti). Vianetsinnän kuvat tulevat mukaan itsestään, kun avaat välilehden, myös myöhemmin liitetyt. Jos muutat luetteloa täällä itse, se pysyy sellaisena, ja lisää kuvia haet sitten painikkeella **Tapauksesta**. ✕ poistaa kuvan vain raportista, vianetsinnässä se säilyy.
6. Katso liikennevaloa oikealla viestin yläpuolella. Se ei estä mitään.
   - Oranssi: jotain tarpeellista puuttuu (otsikko, ongelma, modin versio, ”Crash”-tagilla kaatumisraportti), tai mukana on vielä saksankielistä tekstiä.
   - Harmaa: tallennus, kuvakaappaus, toistamisohjeet tai tiivistelmä puuttuu, tai asiasta on jo tapaus.
   - Vihreä: valmis.

### Kaatuminen

**💥 Liitä Stellariksen kaatuminen …** näkyy kaatumisissa ja grafiikkavioissa. Kun Stellaris kaatuu, se luo kansion kansioon `crashes`, joka on kansion `logs` vieressä. Ikkunassa uusin on valmiiksi valittu, ja vanhemmat ovat sen alla. Mitään ei liitetä ennen kuin napsautat. Jos kaatuminen on vanhempi kuin tallennuksesi tai yli päivän vanha, siitä huomautetaan.

Kansio tulee raporttiin yhtenä `.zip`-tiedostona ilman käyttäjänimeä, pelaajanimeä ja äänilaitteita. Alkuperäinen kansio pysyy ennallaan. `minidump.dmp` jää aina pois: siinä on työmuistin sisältö, myös nimiä. Jos jokin on Discordille liian suuri, se jää pois, ja alhaalla tilarivillä kerrotaan, mikä. ”Crash”-tagiin kuuluu kaatumisraportti. Jos Stellaris ei tehnyt sellaista, rastita **Kaatumisraporttia ei ole**.

### Virhe, ehdotus vai kysymys?

Jos tekstisi kuulostaa siltä, että jotain ei vain ole vielä toteutettu (”fehlt noch”, ”zu wenig”, ”not implemented”), viestin yläpuolelle tulee huomautus, jossa on kolme painiketta: **Virhe, ilmoita näin**, **💡 Ehdotuksena** (avaa ehdotuksen esikatselun) ja **Kysymyksenä** (lisää ”Question: ” englanninkielisen otsikon alkuun). Huomautus ei estä mitään, eikä se valintasi jälkeen palaa tässä tapauksessa. Se näkyy myös raporttivaraston esikatselussa.

### Yksityiset tiedot

- Jos teksteissä, lokeissa tai CSV-tiedostoissa on polku kuten `C:\Users\Name\…`, se menee pakettiin muodossa `C:\Users\<user>\…`. Sama koskee Linuxin polkua `/home/Name/…` ja muualla olevia kansioita, joissa on käyttäjänimesi, esim. `D:\Eigene\Name\…`. Tietokoneen nimestä tulee `<pc>`. Alkuperäiset tiedostot pysyvät ennallaan.
- Lopuksi työkalu tarkistaa, onko käyttäjänimesi vielä jossain paketissa, myös `.zip`-tiedostoissa ja tallennuksissa, ja nimeää tiedoston. Muuta se itse.
- Kuvien nimet paketissa, lisäilmoituksissa ja raporttivarastossa ovat `picture_1.png`, `picture_2.png` ja niin edelleen. Jos mainitset kuvan raportissa nimeltä, tilalle tulee uusi nimi. Alkuperäiset tiedostosi pitävät nimensä. Sitä, mitä kuvakaappauksissa näkyy, työkalu ei tarkista.
- Paketin tallennukset ovat kopioita ilman pelaajanimiä, ja alkuperäinen pysyy ennallaan. Jos tallennus on rakenteeltaan epätavallinen, se ei tule pakettiin. Työkalu kertoo sen ja tarjoaa sivun, joka yrittää samaa selaimessa. Tallennuksessa, johon vain linkität, nimet ovat yhä mukana.
- Jos tallennus on jo liitetty ilmoitettuun tapaukseen, jolla on linkki, tallennusten alle tulee ”Älä lähetä, vain linkitä”. Kun se on rastitettu, viestiin tulee linkki, eikä tiedostoa lisätä pakettiin. Vertailu tehdään sisällön eikä nimen perusteella.

## 4. Discord

Modin Discord-palvelimelle pääset kutsulla [discord.gg/pdg](https://discord.gg/pdg). **↗ Foorumi** esikatselun yläpuolella avaa tapauksen version mukaisen vikafoorumin: ”stnh-beta-forum” tai ”stnh_bugs_forum”.

1. Paina painiketta **▶ Vaihe** aina uudelleen ja liitä joka kerta Discordiin (Ctrl + V): hakusanat (etsi vastaavat) → otsikko → viesti 1 → liitteet → muut viestit vastauksina. Myös liitteet liitetään näppäimillä Ctrl + V, kaikki kerralla (Discord ottaa 10 tiedostoa viestiä kohti). Vaihe luo pakettikansion itse. Painike odottaa foorumin 5 sekunnin eston ajan.
2. Napsauta tagit, jotka viimeinen vaihe nimeää, esimerkiksi ”Open”, ”Bug”, ”Event”.
3. Kirjoita **Linkki viestiin:** -kenttään viestin linkki (Discordissa: napsauta viestiä hiiren oikealla → Kopioi linkki). Tapauksen tilaksi tulee näin ”ilmoitettu”. Myöhemmin vaihdat tilaksi vahvistettu, korjattu tai hylätty. **↗** avaa viestin Discord-sovelluksessa, ilman sovellusta selaimessa. Kun painat kentässä Enter, [raporttivaraston](#10-raporttivarasto) esikatselu avautuu heti, jos **Myös raporttivarastoon** on rastitettu.
4. Ilmoita saman syyn aiheuttamat sukulaistapaukset (esim. sama kaava muissa tapahtumissa) vastauksena olemassa olevaan viestiin, älä uutena raporttina.

**⌨ Näppäimellä F8**: rastita ja pysy sitten Discordissa: F8 → Ctrl + V → F8 → Ctrl + V … Pieni ikkuna oikeassa yläkulmassa näyttää, mitä juuri nyt on kopioitu, ja myös huomautukset, esim. jos tiedostoja on yli 10. Viimeisen vaiheen jälkeen F8 vapautuu taas. Niin kauan kuin rasti on päällä, F8 ei toimi missään muussa ohjelmassa, ei Stellariksessakaan. Muu näppäin: tiedostossa `einstellungen.json` kohdassa `discord_hotkey`, esim. `Strg+Alt+N`.

**Pitkä raportti: lyhyt viesti, loput tiedostona**: jos raportti ei mahdu yhteen viestiin, viestiin tulee lyhennetty versio ja liitteeksi koko teksti nimellä `report_details.md`. Tiivistelmä säilyy aina kokonaisena, vain ongelmaa ja syytä lyhennetään. Pitkä ratkaisu on liitteessä, ja viesti viittaa siihen. Ilman rastia raportti jaetaan useaan viestiin.

**Käytä Discordia** kohdassa **⚙ Asetukset** → **Viestit** poistaa kaiken tämän käytöstä. Raportit menevät silloin vain [raporttirepoon](#10-raporttivarasto), myös lisäilmoitukset ja uusintatestit. Tapauksissasi jo olevat linkit säilyvät. Myös kehittäjät voivat poistaa Discordin käytöstä kaikilta; siitä kerrotaan silloin kerran ikkunan yläreunassa. Jos olet itse asettanut valinnan, se pätee.

Jos Discord-sovellus ei tee mitään viestiä avattaessa, napsauta painiketta hiiren oikealla ja valitse **↗ Avaa selaimessa**. Pysyvästi sen voi muuttaa asetusten kohdassa **Avaa viestit kohteessa**.

## 5. Lokivirheet

Osio **🔬 Tarkista modi**, **📄 Lokivirheet**. **▶ Arvioi** lukee virheet, jotka Stellaris itse kirjoittaa tiedostoon `error.log`. Luettelossa ovat myös varmuuskopiot kansiosta `logs\backup`.

- Samanlaiset viestit ovat yhdellä rivillä: lukumäärä, tiedosto ja rivi. Avaamalla rivin näet ne yksitellen.
- **Vain uudet** (punainen): näitä ei ollut vielä modin edellisessä versiossa. Vertailu toimii vasta, kun työkalu tuntee lokeja kahdesta modiversiosta. Rivinumeroita, lukuja sekä imperiumien ja laivastojen nimiä ei oteta huomioon. Jos luettelo on tyhjä vain tämän rastin takia, siellä kerrotaan se ja näkyy painike **Näytä kaikki**.
- **Vain skriptikohdan kanssa** piilottaa viestit, joissa ei ole tiedostoa.
- ”Ei enää esiintynyt” ei tarkoita varmasti korjattua: jotkin virheet tulevat vain tietyissä peleissä.
- **→ Luo tapaus** tekee valitusta rivistä tapauksen, jossa on viesti, koodikohta ja loki liitteenä. Työkalu ei luo tapauksia itsestään. Jos tapaus on jo olemassa, sen tila näkyy sarakkeessa **Tapaus**.
- Jos playsetissä (käynnistimen modiluettelo) on testimodi, myös sen virheet ovat lokissa.

## 6. Ilmoitusten hallinta

Kaikki tallentuu itsestään: hetki kirjoittamisen jälkeen, haun jälkeen, pakettia tehtäessä, toista tapausta ladattaessa ja suljettaessa. Tapausluettelo ”Tapaus”-osion yläosassa näyttää ”viimeksi” ja ”luotu”, ja ladattu tapaus on merkitty ”◀ nykyinen”. Voit vaihtaa tapausta, vaikka haku on kesken: tulos menee siihen tapaukseen, jota varten haku aloitettiin.

### Yleiskuva

Osio **📋 Ilmoitukset** näyttää kaikki tapaukset taulukossa. Roolissa ”Kehittäjä” sen nimi on **✅ Tehtävät**, katso [Tehtävät kehittäjille](#tehtävät-kehittäjille).

- Suodata ylhäällä tilan tai tagin mukaan tai hae. Jokaisesta sopivasta sarakeotsikosta **▾** suodattaa myös usealla arvolla kerralla. Ylhäällä olevat valintaluettelot näyttävät saman, ja jos arvot eivät mahdu, niissä lukee ”useita”. Avoimet kysymykset voi suodattaa myös sarakkeesta ”Otsikko”. Otsikon napsautus lajittelee.
- Kaksoisnapsautus avaa tapauksen. Arkistoitu tapaus palaa samalla luetteloon.
- Arkistoidut ovat piilossa. Taulukon yläpuolella oikealla oleva painike kertoo niiden määrän ja näyttää ne seuraavaan käynnistykseen asti, myös haun osumat. Kohdassa **⚙ Asetukset** ne voi tuoda näkyviin valinnalla **näytä aina**.
- Kun tapauksia on valittu (useita näppäimellä Ctrl tai Shift + napsautus), yläpuolelle tulee palkki, jossa on kaikki niille sopivat toiminnot: **Aseta tila:**, **🏷 Tunnisteet …** ja **⧉ Yhdistä …**. Nopeammin käy oikealla painikkeella → **🏷 Muuta tila**: yksi napsautus muuttaa tapauksen. Jos se on raporttirepossa ja sinulla on siellä oikeudet, tila menee sinne heti julkisesti, valikon viimeinen rivi kertoo sen etukäteen. **↩ Kumoa** näkyy sen jälkeen hetken ikkunan yläosassa.

### Tila

Suluissa on tilan nimi foorumilla, ja se näkyy myös, kun viet hiiren päälle:

- luonnos, valmis, ilmoitettu (Open), vahvistettu, hyväksytty (To be Fixed)
- korjattu kehityksessä (Fixed in Dev), testaa uudelleen (Pending Beta Testing)
- osittain korjattu (violetti, foorumilla ei ole tätä), testaaja: korjattu (vaaleanvihreä, foorumilla myös Pending Beta Testing)
- toimii tarkoitetusti (Working as Intended), käyttövirhe (User Error), korjattu ja hylätty (Closed)

”Valmis” tarkoittaa: raportti on valmis ja se pitää enää liittää Discordiin. Yhdistäminen ei muuta sitä, ja linkin myötä siitä tulee ”ilmoitettu”. ”Korjattu” on tiimin lopullista päätöstä varten, ja sen voi yhä valita käsin. Vanhemmilla tapauksilla ei ole tilaa ennen kuin valitset sen ”Raportti”-vaiheessa.

### Tehtävät kehittäjille

Työskenteletkö modin parissa? Valitse oikeasta yläkulmasta rooli ”Kehittäjä”, niin **✅ Tehtävät** näyttää raporttirepositorion avoimet raportit järjestyksessä: pahin ylimpänä, sitten kaatumiset. Ylhäällä voit suodattaa alueen mukaan ja sen mukaan, kuka työstää raporttia.

![”Tehtävät” kehittäjän roolissa: vasemmalla avoimet raportit tiloineen ja vakavuuksineen, oikealla valittu raportti, sen kohta koodissa ja painikkeet](../en/bilder/fortgeschritten_2.png)

- Oikealla on valittu raportti: kohta koodissa, toistamisohje, tallennus ja ongelma. **Seuraava ▶** siirtyy eteenpäin.
- **🙋 Otan tämän** kertoo kaikille, että työstät sitä. Jos joku oli nopeampi, mitään ei lähetetä, ja näkyviin tulee, kuka. **↩ Vapauta taas** peruu varauksen.
- **❓ Kysymys …**, **✔ Korjattu kehitysversiossa** ja **Tarkoituksellista** asettavat vastaavan tilan. Valinta **Vakavuus** kertoo, kuinka paha vika on. **↩ Kumoa** näkyy sen jälkeen hetken ikkunan yläosassa.
- Kaikki tämä on julkinen kommentti GitHub-nimelläsi. Sitä varten sinun pitää olla kirjautunut ja sinulla pitää olla oikeudet raporttirepositorioon. Katselu onnistuu ilmankin.
- **🌐 Hae tapaukseksi …** luo siitä oman tapauksen, **↔ Vertaa kohtaa** näyttää kohdan kahdessa modin versiossa.

### Tagit monelle tapaukselle

**🏷 Tunnisteet …** muuttaa kaikki valitut tapaukset kerralla. **Käytä ehdotusta** antaa jokaiselle tagittomalle tapaukselle sen oman ehdotuksen, ja olemassa olevat tagit säilyvät. Taulukossa on tageille sarake ja suodatin. Tagiluettelo on kohdassa **⚙ Asetukset**.

### Yhdistäminen

Jos usealla luonnoksella on sama syy, valitse ne ja napsauta **⧉ Yhdistä …** (myös hiiren oikealla). Esikatselu näyttää lopputuloksen, ja uusien liitteiden edessä on +. Ylhäällä valitset **Päätapaus**-kohdan, ja se pitää otsikkonsa ja raporttinsa. Muiden kuvaukset, tehtävät, kuvat, tallennukset ja tiedostot lisätään siihen, samanlaiset vain kerran. Muut jäävät sen jälkeen muuttumattomina arkistoon, ja kohdassa ”Sijainti” lukee, mihin ne yhdistettiin. Napsautus ”Avaa tapaus” hakee ne takaisin. Testaussuunnitelman kohdat osoittavat sen jälkeen päätapaukseen. Vanha analyysi on yhä luettavissa. Pelattiinko tapaukset samoilla asetuksilla, sen näyttää **⚙ Vertaa asetuksia …**, kun napsautat useaa valittua tapausta hiiren oikealla. Se on vihje, ei syy.

### Arkisto ja poistaminen

- Napsautus hiiren oikealla Ilmoitukset-välilehdellä: siirrä tapauksia arkistoon tai poista ne, myös useita kerralla. Poistetut tapaukset menevät tapauskansioineen Windowsin roskakoriin. Ensin kysytään vahvistus, jossa näkyvät kaikki otsikot, ja ilmoitettujen kohdalla varoitus. Debug-loki ja vikaraporttikansiot säilyvät.
- **Lisää**, **🗄 Siirrä arkistoon …** vianetsinnässä siirtää tapauksia arkistoon (`faelle\_archiv`): Kyllä = valittu tapaus, Ei = kaikki paitsi nykyinen.
- **🗑** vianetsinnässä hylkää avoimen tapauksen: vahvistuksen jälkeen roskakoriin, ilmoitetuissa tapauksissa varoituksen kanssa. Jos sitä ei ole koskaan tallennettu, vain kentät tyhjennetään.

### Missä tapaukset ovat

Jokaisella tapauksella on tiedosto `faelle\<Anlagezeit>.json` ja kansio `fallordner\<Fall-ID>`. Kuvat ja tallennukset kopioidaan sinne heti, kun liität ne. Näin tilanne säilyy, vaikka peli kirjoittaisi automaattitallennuksen päälle. Jos poistat liitteen, myös kopio häviää. Sama tallennus monessa tapauksessa vie tilaa vain kerran, sillä tapauskansiot jakavat tiedoston. Se häviää vasta viimeisen sitä tarvitsevan tapauksen mukana. Vanhempien versioiden kopiot yhdistää **💾 Yhdistä samanlaiset tallennukset** (kohdassa **⚙ Asetukset**) vahvistuksen jälkeen.

## 7. Uudelleentestaus ja lisäilmoitus

### Mitä minun pitäisi testata uudelleen?

**🔁 Testaa uudelleen?** (Ilmoitukset-osio, vain beta, jokaisen uuden version jälkeen) näyttää ilmoitetut ja vahvistetut tapaukset, joiden tiedostot ovat muuttuneet ilmoittamisen jälkeen. ”Itse muuttunut” tarkoittaa: juuri tämä tapahtuma, kohde tai teksti. ”Vain tiedosto muuttui” tarkoittaa: jokin muu samassa tiedostossa. Tilassa ”testaa uudelleen” olevat tapaukset ovat itsestään alla: jos vika on poissa, ”Testattu uudelleen” muuttaa tilaksi ”testaaja: korjattu”, muuten taas ”vahvistettu”. Tapaus näkyy uudelleen vasta, kun jokin muuttuu vielä uudelleentestin jälkeen.

### Kirjaa tulos

**🔁 Testattu uudelleen …** on ilmoitetuille tapauksille vikaraportissa ja Ilmoitukset-välilehdellä, siellä myös oikealla painikkeella.

- Tarkista modin versio, valitse kartta (tyhjä, jos sillä ei ole väliä), rastita tarvittaessa **uudessa pelissä** ja valitse **✓ On korjattu** tai **✗ Ongelma on yhä olemassa**. **＋ Vielä yksi kartta** lisää toisen rivin, jolla on oma tuloksensa.
- Alle kirjoitat, mikä on uutta tai muuttunut, halutessasi kuvan tai tallennuksen kanssa. Englanninkielinen lisäys koostuu itsestään.
- **✓ Kirjaa**, **📋 Kopioi** ja **🌐 Raporttirepoon** tallentavat tuloksen tapaukseen. ”✓ Kirjaa” -painikkeen vieressä näkyy etukäteen, mikä tila siitä tulee: jos kaikki on korjattu, ”testaaja: korjattu”. Jos yhdellä kartalla toimii ja toisella ei, ”osittain korjattu”, ja sen perässä lukee esimerkiksi ”2/3 korjattu”. Jos tapaus oli jo pidemmällä ja ongelma on yhä kaikkialla, taas ”vahvistettu”.
- Jokaiselta kartalta lasketaan viimeisin saman modiversion uudelleentesti, myös usean päivän ajalta. Kun viimeinen puuttuva kartta tulee mukaan, tapaus muuttuu vaaleanvihreäksi. Ilmoitukset-välilehdellä näet kartat viemällä hiiren tilan päälle.
- Ylhäällä näkyvät kaikki uudelleentestit ja se, mikä kartta tällä betalla vielä puuttuu.

### Lisäilmoitus

**➕ Lisäilmoitus …** (samoissa paikoissa, vain ilmoitetuille tapauksille): huomasitko myöhemmin vielä jotain? Kirjoita se kohtaan **Mitä uutta?**, halutessasi kohdan, kuvan tai tallennuksen kanssa. Raportti ja tila pysyvät ennallaan.

- Alla on englanninkielinen teksti, ja voit muuttaa sitä. Tällä tasolla tekstisi on siinä kääntämättömänä.
- **📋 Kopioi** on foorumia varten. Kopioitu ei vielä tarkoita lähetettyä: rastita sen jälkeen **on foorumilla**. **🌐 Raporttirepoon** on käytettävissä, kun tapauksella on siellä raportti. Vahvistuksen jälkeen teksti näkyy siellä kommenttina, ja työkalu rastittaa itse. Jo kauan sitten foorumille kirjoitetun voit merkitä tänne ja rastittaa saman tien.
- Tallennukset lähtevät tällöin vain kopioina ilman pelaajanimiä, kopioit ne sitten Discordia varten tai viet raporttivarastoon. Jos nimiä ei saada varmasti pois, tallennus ei lähde mukaan, ja ikkuna nimeää sen.
- Ilmoitukset-välilehdellä sarake **Lisäykset** näyttää, mitä on tullut lisää: ”➕ 1” on lisäilmoitus, ”🔁 1” uudelleentesti. Vielä välittämätön on merkitty sanalla ”avoin”. Sen mukaan voi suodattaa, myös ylhäällä kohdassa ”Tila”. Ikkunassa sama näkyy sarakkeessa **Tyyppi**.

## 8. Kehittäjien vastaukset

Jos kehittäjä kirjoittaa foorumilla viestisi alle, liitä hänen tekstinsä kohtaan **💬 Kehittäjä …**. Painike on ”Tapaus”-osion yläosassa heti, kun tapaus on ilmoitettu, ”Raportti”-vaiheessa kohdan ”Tapauksen tila” vieressä ja Ilmoitukset-osiossa valitulle tapaukselle, siellä myös oikealla painikkeella. Jos tiimi kysyy jotain raporttirepositoriossa, ”Alku”-näkymässä lukee ”1 kysymys”: napsautus tuo kysymyksen historiaan. Suluissa on viestien määrä. Tapaus saa näin historian: vasemmalla kaikki viestit, oikealla valittu.

- **Tämä on:** valitse, millainen viesti on: Kysymys, Virhe vahvistettu, Korjaus vahvistettu, On lisätty, Poistettu, Testaa, Tarkoituksellista, Ei virhe vaan ehdotus tai Vain tiedoksi. Alla lukee, miten jatketaan. Jos viesti mainitsee vain osan tapauksen avaimista, sekin näkyy siinä, ennen kuin vaihdat tilaa.
- Jos viestiin sopii toinen tila, se näkyy alla, ja **Käytä tätä tilaa** vaihtaa sen. Tila ei koskaan muutu itsestään. Voit nähdä ja muuttaa tilaa myös ikkunan yläosassa, se on sama kuin vikaraportissa. Perässä lukee tilan nimi foorumilla, esimerkiksi ”testaa uudelleen · Pending Beta Testing”.
- Kirjoita vastauksesi itse. **📋 Kopioi vastaus** vie sen leikepöydälle, ja sen jälkeen viesti katsotaan vastatuksi. Mitään ei lähetetä itsestään.
- ”Ei virhe vaan ehdotus”: silloin näkyy kaksi painiketta. **💡 Jatka ehdotuksena** asettaa tapauksen tilaan ”toimii tarkoitetusti” ja avaa ehdotuksen esikatselun tai jo olemassa olevan ehdotuksen. **Luo vain ehdotus** jättää tilan ennalleen, kun tarkoitetaan vain osaa. Tapaus säilyy linkkeineen ja historioineen. Ilmoitukset-välilehdellä tilan kohdalla lukee ”→ ehdotus”, ja ehdotuksesta **↗ Tapaus** vie takaisin. Mitään ei lähetetä. Jos tapaus on raporttivarastossa ja sinulla on siellä oikeudet, näkyy lisäksi **🌐 Merkitse ehdotukseksi myös raporttivarastossa …**: esikatselun jälkeen sinne menee kommentti ”Kind: Suggestion”, ja raportista tulee ehdotus.
- **🗑 Poista** viestin yläpuolella (tai Delete sen kortilla) poistaa juuri sen yhden viestin vahvistuksen jälkeen. **↶ Kumoa** tuo sen takaisin niin kauan kuin ikkuna on auki.
- Ilmoitukset-välilehdellä 💬 näkyy jokaisen viestejä sisältävän tapauksen edessä, ja sen napsautus avaa historian. 💬❓ tarkoittaa: kysymys odottaa vastausta. Suodatin **avoin kysymys** näyttää vain nämä. Muut viestit eivät odota vastausta.
- Kehittäjän nimi pysyy omalla koneellasi, eikä se mene mihinkään pakettiin tai kyselyyn.

## 9. Ehdotukset

**💡 Uusi ehdotus** (Ilmoitukset-välilehdellä, aloittelijan tilassa ja vianetsinnässä nimellä **💡 Ei virhe? Uusi ehdotus**) on tarkoitettu asioille, jotka eivät ole virheitä, esim. liian korkea ylläpitokustannus.

- Kolme kenttää jokaisessa kohdassa: miten asia on nyt, mitä ehdotan, miksi? Kirjoita englanniksi. **＋ Kohta** kerää lisää kohtia, myös usean päivän aikana. Tallennus tapahtuu itsestään, ja kaksoisnapsautus Ilmoitukset-välilehdellä avaa ehdotuksen uudelleen.
- Hoidettu? Poista rasti kohdasta **viestissä** tai poista kohta painikkeella ✕.
- **📊 Tulot tallennuksesta …** lisää rivin jokaista resurssia kohti, myös useita kerralla. Nimet ovat imperiumisi mukaisia, esim. `sr_crew` on Undine-lajilla ”Bio-Forms”.
- Painike **▶ Vaihe** kopioi ensin otsikon ja sitten viestin. Kun **⌨ Näppäimellä F8** on rastitettu, tämä onnistuu poistumatta Discordista. **Tekstit laatikoina** -valinnan voi kytkeä pois. Kopioinnin jälkeen kerrotaan, miten jatketaan: lähetä, tee halutessasi ketju ja kirjaa linkki.
- Ylhäällä lukee, mihin kanavaan ehdotus kuuluu: beta kanavalle `stnh_beta_suggestions`, julkinen versio kanavalle `stnh_suggestions`. Se ei muutu, vaikka vaihtaisit versiota myöhemmin.

**💡 Tästä tapauksesta …** (vianetsinnässä) tekee avoimesta tapauksesta ehdotuksen. **Ota tekstit tapauksesta** kopioi kuvauksen ja raportin kolmeen kenttään. Lue ja muokkaa esikatselu ensin ja ota tekstit sitten käyttöön. Tapaus säilyy, ja sen jälkeen sama painike avaa siihen liittyvän ehdotuksen. Sama onnistuu Ilmoitukset-välilehdellä napsauttamalla tapausta hiiren oikealla: **💡 Tee tästä ehdotus …**. Jos tapaus on vielä luonnos, työkalu kysyy sen jälkeen kerran, siirretäänkö se arkistoon.

## 10. Raporttivarasto

[Raporttivarasto](https://spock55000.github.io/stnh-reports/) on julkinen raporttikokoelma GitHubissa. Discord-reitti pysyy sen rinnalla.

### Tapauksen ilmoittaminen

Valintaruutu **Myös raporttivarastoon** on kohdan ”Vaatii uuden pelin” vieressä. Kun se on rastitettu, esikatselu avautuu heti, kun olet kirjannut viestin linkin ja painanut Enter. Muuten linkin alla lukee ”Se on foorumilla. Myös raporttirepoon?” ja sen vieressä **🌐 Esikatsele ja ilmoita …**. Saman ikkunan avaa **🌐 Ilmoita raporttirepoon …** pakettikansion alla. Kirjautuminen ja lähetys toimivat kuten [aloittelijan ohjeessa](anfaenger.md#lopuksi-raporttivarasto). Lisäksi:

- Älä koskaan syötä koodia, jonka joku muu on lähettänyt sinulle. Kirjautumistieto on Windowsin tunnistetietojen säilössä, ja **Kirjaudu ulos GitHubista** poistaa sen.
- Ennen raportin luomista työkalu katsoo GitHubista, onko tälle viestille jo raportti. Silloin se ei luo toista, vaan vain muistaa linkin. Jos tarkistus epäonnistuu, mitään ei ilmoiteta. Sen jälkeen tapauksessa lukee ”✓ Foorumilla ja repossa” ja molemmat linkit.
- Jos linkkisi takana olevan raportin on kirjoittanut joku muu, työkalu kysyy: Oletko se sinä? ”Kyllä” muistaa nimen, jos raportti on tuotu Discordista, eikä kysy enää koskaan. Jos kyse on vain samasta virheestä, tapaus pysyy siihen yhdistettynä. Jos linkki oli väärä, tapaus on sen jälkeen taas luonnos. Ennen vastaustasi sinne ei mene tilaa. Nimesi ovat kohdassa **⚙ Asetukset** → **Viestit** → **Nimesi vanhemmissa raporteissa**.
- Jos tapaus on jo pidemmällä kuin ”ilmoitettu” ja sinulla on repossa oikeudet, tila menee halutessasi heti mukaan kommenttina. Näytönohjain ja muisti menevät mukaan, jos ne ovat vikaraportissa.
- Ilmoittamisen jälkeen ikkunassa lukee, mitkä tiedostot sinun pitää vielä liittää, ja siinä on painikkeet kansiolle ja raportille. Vedä tiedostot selaimessa kommenttiin ja rastita **liitetty**.
- Tallennukset ovat kansiossa valmiina kopioina ilman pelaajanimiä, pakattuina .zip-tiedostoiksi, koska GitHub ei hyväksy .sav-tiedostoja. Jos tallennus on rakenteeltaan epätavallinen, työkalu ei tee siivottua kopiota vaan ohjaa sivulle [files.html](https://spock55000.github.io/stnh-reports/files.html). Lokit menevät aina tämän sivun kautta. Työmuistin vedos (`minidump.dmp`) ei lähde koskaan mukaan.
- Kuvat työkalu liittää itse, jos ohjelma GitHub CLI (`gh`) on asennettuna uutena versiona ja saat kirjoittaa repoon. Jokaisen kuvan voi katsoa etukäteen ja jättää pois. Muuten ne ovat mukana luettelossa.
- **📎 Lisää tiedostoja jälkikäteen …** (ikkunassa ”🔄 Vertaa” kohdassa ”Vain sinulla”) näyttää kaikki raportit, joista puuttuu vielä tiedostoja.

### Vertailu

**🔄 Vertaa** (Ilmoitukset-välilehden yläosassa) vertaa tapauksiasi raporttivarastoon, vain lukien. Tapaukset yhdistetään viestin linkin perusteella.

- **Uudet raportit repossa**: hae valitut, myös useita kerralla. Jos perässä lukee ”Ehkä sama kuin”, kyse on samasta tapahtumasta tai avaimesta.
- **Tilat, jotka ovat repossa uudempia**: siellä on muuttunut jotain, sinulla ei. **Ota kaikki** asettaa ne sinulle, **↩ Kumoa** peruu sen. Kohdassa **Erilainen molemmilla puolilla** on se, mikä on muuttunut molemmilla puolilla, vain silloin sinun pitää päättää. Pidemmällä olevaa ehdotetaan.
  - **Repon tila** ottaa tilan sieltä. **Pidä vain täällä** ei muuta repossa mitään, ja työkalu kysyy uudelleen vasta, kun jompikumpi puoli muuttuu. **Myöhemmin** siirtää asian seuraavaan vertailuun. Valintaruutu **Näytä jo päätetyt** tuo rivin takaisin.
  - **🌐 Lähetä omani repoon …** toimii myös usealle valitulle: ikkuna näyttää kaikki rivit vanhoine ja uusine tiloineen. Vasta napsautus siellä kirjoittaa kommentit, yksi kerrallaan pienin tauoin. **Pysäytä** onnistuu milloin tahansa. Jos tulee virhe, työkalu pysähtyy itse ja kertoo, mitä on jo lähtenyt. Tätä varten sinun pitää olla kirjautunut GitHubiin ja sinulla pitää olla oikeudet raporttivarastoon, muuten syy kerrotaan.
  - Sama on tarjolla tapauksessa: jos repossa on eri tila, vikaraportissa näkyy **🌐 Vie tila myös varastoon …**.
- **Vastaukset tiimiltä**: kommentit, jotka tiimi on kirjoittanut raporttivarastoon tapaustesi alle. **💬 Lisää historiaan** vie valitut kehittäjän kanssa käytyyn historiaan, mukana nimi, päivämäärä ja esivalinta kohtaan ”Tämä on:”. **Ei tarpeen** piilottaa ne. Jokainen kommentti tulee vain kerran. Omat kommenttisi, botin kommentit ja pelkät rivit kuten ”Status: Fixed” eivät näy tässä, eikä tilassa muutu mitään itsestään. Sama koskee ehdotuksiasi, niissä ne ovat sen jälkeen kohdassa **💬 Vastaukset**.
- **Vain sinulla**: ilmoitetut tapaukset, jotka puuttuvat sieltä. **🌐 Ilmoita …** avaa tapauksen ja esikatselun. **🌐 Ilmoita kaikki puuttuvat …** näyttää luettelon kaikista tapauksista, joilla on viesti Discordissa, tai vain valituista, jos olet valinnut useita ja napsautat ”Ilmoita …”. Rivin napsautus näyttää tarkalleen tekstin, josta tulee julkinen. Jos jokin pistää silmään (saksankielisiä jäänteitä, käyttäjänimesi, ehkä jo olemassa), rastia ei ole. Vasta **🌐 Ilmoita 12 julkisesti** (luku on rastitettujen määrä) lähettää ne, yksi kerrallaan pienin tauoin. **Pysäytä** onnistuu milloin tahansa, ja seuraava ajo jatkaa lopuista. Tässäkin työkalu katsoo ennen jokaista raporttia, onko se jo olemassa.
- **Poistettu reposta** ilmestyy, kun jotakin raporttiasi ei siellä enää ole. Valitse kullekin tapaukselle **Irrota raportista**, **Ilmoita uudelleen …**, **Jätä ennalleen** tai **🗑 Tapaus roskakoriin …**. Mikään ei muutu itsestään, eikä poistettuihin raportteihin enää lähetetä mitään. Irrottamisen jälkeen työkalu kysyy, siirretäänkö myös tapaus roskakoriin.
- Sen jälkeen Ilmoitukset-välilehden sarakkeet **Repon nro** ja **Keneltä** näyttävät, mitä repossa on. Nimi pysyy tässä luettelossa, eikä se mene mihinkään tapaukseen, pakettiin tai tekoälylle lähtevään kyselyyn. Jos repo tuntee jo tapahtuman, se lukee vikaraportissa liikennevalon alla.
- Käynnistyksessä ja sen jälkeen 30 minuutin välein työkalu katsoo itse, vain lukien. Painikkeessa näkyy silloin luku. Kohdassa **⚙ Asetukset** → **Viestit** poistat sen käytöstä (**Etsi uusia raportteja käynnistettäessä**) tai muutat väliä (**Katso sen jälkeen uudelleen, väli**). Tapauksiisi tulee jotain vasta, kun napsautat. Jos joku muu muutti tilan siellä, ilmoituksissa sen edessä on 🌐. Työkalu katsoo myös, kun avaat ilmoitukset, enintään viiden minuutin välein.
- Kehittäjille: kun avaat raportin, joka on vielä ”Avoin”, sen tila raporttirepossa voi muuttua itsestään muotoon ”Nähty”, kaikkien nähtävissä. Ensimmäisellä kerralla työkalu kysyy. Sen jälkeen tarjolla on joka kerta **↩ Kumoa**, ja kohdassa **⚙ Asetukset** → **Viestit** on kytkin. 👀 näyttää kohdassa ”Viestit” ja vertailussa, minkä joku tiimistä on jo nähnyt.

### Onko raportti vielä ajan tasalla?

**Vieläkö ajankohtainen? …** näyttää suuressa ikkunassa, ovatko raportin mainitsemat kohdat muuttuneet: vasemmalla kohdat, oikealla ”Silloin” ja ”Nyt” vierekkäin, muutokset väreillä ja merkeillä. Painike on vertailussa, testipoolissa ja hiiren oikean painikkeen valikossa tapauksissa, joilla on raportti. Tapauksissa ilman raporttia ja löydetyissä kohdissa sama reitti on nimeltään **↔ Vertaa toiseen versioon**. Kyse on vain vertailusta ilman tekoälyä, ja tulos jää koneellesi. Muuttunut ei tarkoita korjattua: vain peli näyttää, onko virhe todella poissa, ja sitä varten on **✅ Testisuunnitelmaan**. Jos ilmoitettua versiota ei ole koneellasi, valitset ylhäältä jonkin muun. Kun uusi beta saapuu, ikkunan yläreunan palkki tarjoutuu tarkistamaan kaikki avoimet raportit kerralla. Käsin se onnistuu vertailussa painikkeella **Mitä raportteja uusi beta koskee? …**, myös raporteille, joita et ole hakenut.

### Tapauksen hakeminen

**🌐 Hae tapaus …** (Ilmoitukset-välilehden yläosassa) avaa raporttivaraston raportin omaksi tapaukseksi: kirjoita numero tai linkki, katso ja valitse **Luo tapaus**. Otsikko, tekstit, tagit, versio, kartta, imperiumi, tila ja linkki tulevat mukana.

- Liitteet ja kuvat työkalu lataa vasta, kun hyväksyt sen. Ennen sitä näkyvät nimi ja koko. Lataus tehdään vain GitHubista, ja vain kuviksi, teksteiksi, pakkauksiksi tai tallennuksiksi tunnetut tiedostot ladataan.
- Jos raportista on jo tapaus, sitä voi halutessasi täydentää: se saa vain sen, mitä siitä puuttuu, ja omat tekstisi säilyvät.
- Teksti on muiden kirjoittamaa, ja se mainitaan myös tapauksessa. Vain luetaan, mitään ei lähetetä.

## 11. Modin versiot

Osio **🔄 Versiot** näyttää, mikä kahdessa modin versiossa on erilaista. **A**:lla ja **B**:llä on kummallakin yksi valinta, joka avaa luettelon: kaikki asetustesi versiot ja niiden alla tilat versioineen ja päivämäärineen. Ylhäällä kirjoitat osan nimestä, versiosta tai päiväyksestä hakeaksesi. **▶ Vertaa A:ta B:hen** näyttää, mikä B:ssä on toisin kuin A:ssa, vain lukien. **⇄ Vaihda** vaihtaa ne keskenään, **🕘 Viimeksi** palauttaa aiemman parin. Betaa siihen ei tarvita.

- Jos kansiolla on Git-historia, sen viisi viimeisintä tilaa ovat luettelossa, **Näytä vanhemmat …** näyttää lisää. Kun uusi beta on saapunut, sitä verrataan itsestään siihen, jonka jo tunnet. Jos olet itse muuttanut kansiossa jotakin, se on mukana merkinnällä ”omilla muutoksilla”. Ilman Gitiä on vain kansio, ja työkalu vertaa tiedosto kerrallaan.
- Jos A on uudempi kuin B, työkalu kertoo sen mutta ei estä. Jos molemmat ovat samat, painike on harmaa. Jos valittavaa ei ole, **⚙ Anna kansiot …** vie luetteloon.
- **📋 Yhteenveto …** kopioi lyhyen englanninkielisen version, esimerkiksi Discordiin: mikä on uutta, mikä on tilan mukaan korjattu ja mikä on toistaiseksi vain kehityksessä. Jos toinen puoli ei ole julkinen, työkalu kysyy ensin.
- Raporttirepon raportit, joissa mainitaan muutettu kohta, näkyvät numeroineen. Muutettu ei tarkoita korjattua, sen kertoo vain tila.
- Vertailu tehdään tapahtumittain, skriptikohteittain ja tekstiavaimittain, ei riveittäin. Napsautus näyttää vanhan ja uuden.
- Mitä testata ensin? Tapahtumat, kartat ja kaikki, joista on jo raportteja, ovat ylimpänä. **✅ Lisää testisuunnitelmaan …** tekee niistä kohtia testisuunnitelmaan, ja valitset ne etukäteen. Kehitysversiosta se ei tarkoituksella onnistu.
- **Teksti puuttuu** näyttää uudet objektit, joilla ei ole englannin- tai saksankielistä tekstiä. Jos lähteellä on Git-historia, rivin napsautus näyttää myös, milloin tiedostoa on viimeksi muutettu.
- **Koskee** näyttää ylhäällä, mikä liittyy tapauksiisi (myös arkistoituihin): ehkä jokin vika on korjattu. Jos siitä on raportti raporttivarastossa, siinä näkyvät numero ja otsikko, ja kaksoisnapsautus avaa sen. Katsomista varten avautuu kaikkialla verkkosivu, hiiren oikealla myös GitHub.
- Uusi peli? Osa muutoksista ei vaikuta käynnissä olevaan tallennukseen. Karttojen kohdalla lukee ”Uusi peli tarvitaan”, valmiiden imperiumien, aloitusjärjestelmien, alkuperien ja vain pelin alussa ajettavien tapahtumien kohdalla ”Uusi peli luultavasti tarvitaan”. Jälkimmäinen on arvaus. Jos mitään ei lue, työkalu ei tiedä. Tapauksessa tätä varten on valintaruutu **Vaatii uuden pelin** (vikaraportissa ja ”💬 Kehittäjä …” -ikkunassa). Ilmoitukset-välilehdellä tilan edessä näkyy silloin 🆕.
- Kun Fork hakee uuden betan, työkalu ilmoittaa siitä lokissa ja lukee modin tiedostot uudelleen.

## 12. Testaussuunnitelma

**✅ Testaussuunnitelma** osiossa **🧪 Testaa** avaa oman ikkunan kohdille, jotka haluat tarkistaa tällä kierroksella. Ikkuna voi olla toisella näytöllä, vaikka työkalu olisi pienennetty.

### Kohtien hakeminen

- **🌐 Kehittäjien suunnitelmat …** hakee avoimet testaussuunnitelmat raporttivaraston sivulta: valitse, katso ja tuo. Tulokset ja muistiinpanot säilyvät, jos haet saman suunnitelman myöhemmin uudelleen. Omia kohtiasi suunnitelma ei muuta koskaan, vaikka niillä olisi sama nimi. Kohdassa lukee, mistä suunnitelmasta se on. Nettiin mennään vain napsautuksestasi, vain lukien ja vain tälle yhdelle sivulle, ilman kirjautumista ja ilman tietoja sinusta tai koneestasi.
- **🧪 Testipooli …** näyttää, kuka testaa mitäkin näiden suunnitelmien kohtaa juuri nyt. **✋ Minä testaan tämän** ottaa kohdan ja tuo sen testisuunnitelmaasi, **↩ Palauta** vapauttaa sen. **Tulokset testisuunnitelmastani** kerää, mitä olet siellä merkinnyt tehdyksi. Alhaalla näkyy tarkasti, mitä lähtee, ja vasta **🌐 Lähetä julkisesti** lähettää sen kommenttinasi suunnitelman alle. Siihen sinun on oltava kirjautuneena GitHubiin. Ketään ei suljeta pois, ja 14 hiljaisen päivän jälkeen kohta on taas vapaa. Jos luettelo on tyhjä, siinä kerrotaan syy. Jos kohta on peräisin raportista, kaksoisnapsautus avaa sen. Taulukon alla **↗ Näytä raportti**, **↗ Näytä suunnitelma** ja **Avaa oma tapaukseni** avaavat valittuun kohtaan kuuluvan. Kehittäjät luovat itse kohdan painikkeella **🌐 Kohta muille testaajille …** uuteen tai olemassa olevaan suunnitelmaan. Koko teksti näytetään ensin. Jos useampi testaa samaa kohtaa, kaikki nimet näkyvät ja niiden vieressä jokainen tulos versioineen ja muistiinpanoineen. Jos tulokset eroavat, se on tärkeä tieto eikä virhe. **En ole vielä testannut** piilottaa sen, minkä olet jo tarkistanut.
- **Tiedostosta …** lukee tekstiluettelon: jokainen kohta on yksi rivi `[ ] 1.2 Handel` ja sen alla sisennettynä kuvaus. Lisätietoa: [Tekstiluettelon muoto](experte.md#tekstiluettelon-muoto).
- **📋 2/6 listaa** ylhäällä avaa listasi näkyviin: tiedostosta, kehittäjien suunnitelmasta, välilehdeltä ”Modin versiot” tai omat kohtasi. Rivin napautus rastittaa sen, ja taulukossa ovat vain rastitettujen listojen kohdat. Rastin poistaminen ei poista mitään. **Kaikki** ja **Ei mitään** rastittavat kaikki tai poistavat kaikki rastit kerralla, ja kahdeksasta listasta alkaen on hakukenttä. Listan voi nimetä uudelleen tai poistaa hiiren oikealla painikkeella tai painikkeesta **Lista**. Kansion `testplaene` tiedostot näkyvät siellä itsestään, **📂 Avaa kansio** vie sinne. Jos listassa lukee ”uusi versio”, sen napautus lukee muuttuneen tiedoston. Tulokset ja muistiinpanot säilyvät.
- **＋ Oma kohta** ja **✎ Muokkaa** ovat käsin kirjoittamista varten. Lajittelu tapahtuu imperiumin ja sen sisällä otsikon mukaan.
- **Valtakunta …** lisää imperiumin kaikille kohdille, joilla ei ole omaa, myös jo tuodulle luettelolle. Tuotaessa työkalu kysyy sitä itsestään ja ehdottaa tekstistä löytynyttä.

### Kuittaaminen

- **✓ Kyllä, kunnossa**, **– Ei testattavissa** ja **⏳ Myöhemmin** hyppäävät seuraavaan avoimeen kohtaan. Valinnalla **✗ Ei, virhe** kohta pysyy näkyvissä, jotta voit kirjoittaa muistiinpanon.
- **✗ Ei, virhe** luo lisäksi luonnoksen, jossa on kellonaika, kuva ja uusin tallennus. Siis: paina pelissä Win + Shift + S, valitse alue ja napauta sitten ”Ei, virhe”. Avoin tapaus pysyy ennallaan, eikä mitään analysoida. **↗ Avaa luonnos** vie siihen. Kuva käytetään vain kerran. Jos leikepöydällä on vielä vanha kuva, poista se luonnoksesta painikkeella ✕.
- Sormella: pyyhkäisy vierittää luetteloa, tekstiä ja muistiinpanoa, ja napautus valitsee kohdan. Vierityspalkit ovat sitä varten leveämmät. Pitkä painallus näyttää, mitä painike tekee, käynnistämättä sitä.
- Listan, kuvauksen ja muistiinpanon välisiä rajoja voi vetää, kaksoisnapsautus palauttaa ne. Leveässä ikkunassa taulukko on vasemmalla. Pienessä ikkunassa ensin pienenevät neljä suurta painiketta, ja lopuksi kuvauksen ja muistiinpanon osa vierii.
- Pelin päällä ikkuna näkyy vain ikkunatilassa tai reunattomassa tilassa, ei aidossa koko näytön tilassa.
- **Avaa kaikki uudelleen** aloittaa uuden kierroksen: valittujen listojen tulokset ja muistiinpanot tyhjennetään. Ensin kaikki tallennetaan tiedostoon `testplan_<Datum>_<Uhrzeit>.json`. Luonnokset pysyvät ennallaan.
- Jokaisen muutoksen jälkeen tallennetaan itsestään tiedostoon `testplan.json` työkalun viereen. Muistiinpanon yläpuolella oikealla lukee, milloin viimeksi.

### Kohdat ilmoitettuihin tapauksiin

**🔗 Linkitä tapaus …** on kohdille, jotka tarkistavat jo ilmoitettua tapausta. Tekstiluettelossa tämä onnistuu myös rivillä `Fall: 2026-12-25_232901` (tunnus on tapauksen tiedostonimi).

- **✓ Kyllä, kunnossa** kirjaa tapaukseen uudelleentestin, ja sen tilaksi tulee ”testaaja: korjattu”. Jos samaan tapaukseen kuuluu useita kohtia, vasta kun kaikki ovat kunnossa. Lisäys on sen jälkeen valmiina (**➕ Vastaus …**), ja vain sinä lähetät sen.
- **✗ Ei, virhe** avaa ”Testattu uudelleen” -ikkunan, jossa on valmiina ”yhä olemassa” ja muistiinpanosi, eikä toista tapausta luoda. **Tämä on eri vika** luo sittenkin luonnoksen.
- Jos muutat vastaustasi, tapaus saa takaisin edellisen tilansa, ellei kukaan ole muuttanut sitä sen jälkeen.
- Jos mitään ei ole linkitetty, mutta kohta kuulostaa ilmoitetulta tapaukselta, työkalu kysyy ennen uuden luonnoksen luomista. Se ei koskaan linkitä itsestään.

## 13. Pelaamisen jälkeen

Jos työkalu on käynnissä pelaamisen ajan, se näyttää Stellariksen sulkemisen jälkeen lyhyen yhteenvedon:

- Uudet viestit tiedostossa `error.log`: sellaiset, joita ei ollut missään aiemmassa lokissa. Valitut menevät luonnokseen, ja viisi ensimmäistä lajia on valmiiksi valittu. Aivan ensimmäisellä kerralla vertailua ei vielä ole.
- Viimeisin tallennus ja käynnistyksen jälkeen otetut uudet kuvakaappaukset, pelistä (F11) ja Windowsista. Poista valinta niistä, jotka eivät kuulu asiaan.
- Jos Stellaris kaatui, se lukee ylimpänä päivämäärän ja kellonajan kanssa. Rastitettuna kaatumisraportti menee luonnokseen.
- Kannattaako luonnos tehdä? Tutut viestit työkalu selittää yksinkertaisin sanoin, kun napsautat riviä. Se kertoo vain, mitä viesti itse sanoo. Tuntemattomat jäävät ilman selitystä.
- **→ Luo luonnos** tekee siitä tapauksen Ilmoitukset-välilehdelle. Avoin tapaus pysyy ennallaan. Viestit, jotka eroavat vain yhden arvon osalta, ovat luonnoksessa yhdellä rivillä kaikkine arvoineen. Valitse alta **Yksi koontitapaus** tai **Oma tapaus joka syylle**. Painike kertoo, montako luonnosta syntyy.

Kytke pois: valintaruutu **Näytä pelaamisen jälkeen** ikkunassa tai **Yhteenveto pelaamisen jälkeen** kohdassa **⚙ Asetukset**. Aloittelijan tilassa yhteenvetoa ei näytetä. Työkalu ei muuta peliä, se vain katsoo, onko peli käynnissä.

### Pelin lokit ja pelit

Stellaris tyhjentää `game.log`- ja `error.log`-tiedostot joka käynnistyksessä. Pelaamisen jälkeen työkalu tallentaa molemmat pakattuina kansioon `spiellogs`, yksi kansio peliä kohden. Jos se ei ollut käynnissä, se hoitaa asian seuraavassa käynnistyksessä. Kohdassa **⚙ Asetukset** → **Pelin lokit** kytket tämän pois, tai valinnalla **Tallenna lokit myös taustalla** päälle myös työkalun ollessa suljettu. Siellä luet sisään myös vanhojen skriptien varmuuskopiot. Lokit jäävät koneellesi, koska niissä on muiden pelaajien nimiä. **🎮 Pelit …** Lokivirheet-välilehdellä näyttää jokaisesta pelistä, mitä vuosia pelasit milloin. Jos latasit vanhemman tallennuksen, hylätyt vuodet ovat katkoviivalla, eikä niitä lasketa mihinkään. Jos se oli vain lyhyt vilkaisu vanhaan tilanteeseen, työkalu kysyy, mikä on voimassa.

**Varmuuskopioi tallennukset pelatessa** samoissa asetuksissa on oletuksena pois. Kun se on päällä, työkalu kopioi pelatessa jokaisen uuden tallennuksen kansioon `spielstaende`, päivämäärä ja kellonaika nimessä. Näin säilyvät myös automaattitallennukset, jotka Stellaris muuten korvaisi. Kopiot vievät tilaa: yksi tallennus on yleensä 5–15 Mt.

**📈 Talous …** pelien ikkunassa näyttää, miten pelaajien valtakunnat kehittyvät: laivastot, tulot, varastot, kauppasopimukset ja alamaiset veroineen. Valitse peli vasemmalta ja sitten **▶ Arvioi**. Jokainen tallennus on yksi piste, joten mitä enemmän niitä on, sitä tarkempi kuva. **Valitse tallennukset …** ottaa tiedostoja myös toisesta kansiosta, esimerkiksi isännän. Kohdassa ”Mikä pistää silmään” on lukuja, ei tuomioita: napsauta riviä, niin alla lukee, miten se voi syntyä viattomasti. Arvioidaan vasta, kun Stellaris on suljettu.

Sen alla näkyy, montako sekuntia pelivuosi kesti ja mistä alkaen se kestää kauemmin. Se on vihje, ei syy: tauot ja muuttunut nopeus eivät näy lokissa. Kaksi peliä voi asettaa rinnakkain. Aikajanan pisteet ovat tapauksia, jotka loit pelatessasi, ja `error.log`-tiedoston viesteissä on pelin päiväys. **📊 Avaa loki-analysaattorissa** avaa pelin selaimessa: talous, sodat, sijoitukset ja kartta. Tämän osan on tehnyt Grinsel, eikä se tarvitse internetiä. Väestö ja valtakunnat ovat mukana vain, jos kirjaus on pelissä päällä: Contacts → Adv Diplomacy → Advanced country data logging options. Yläpuolella ovat pelin asetukset sen uusimmasta tallennuksesta, **⚙ Asetukset …** näyttää kaikki.

## 14. Asetukset

**⚙ Asetukset** oikealla ylhäällä on joka tasolla. Valitse vasemmalta osio, ja kaikki vaikuttaa heti.

- **Yleiset**: modin versio, oikeinkirjoitus (**Alleviivaa tuntemattomat sanat**), yhteenveto pelaamisen jälkeen ja **Kieli**. Lipullinen valinta (saksa, englanti, suomi) vaihtaa koko käyttöliittymän heti (englanti on brittienglantia), ja foorumiviesti pysyy englanniksi. Debug-loki, tallennusten arviointi ja CSV pysyvät saksaksi. Käännösten parantaminen: `sprachen.json` (saksankielinen teksti → `en`, `fi`) ja sitten työkalun uudelleenkäynnistys.
- **Olen** (kohdassa ”Yleiset”): pelaaja, betatestaaja tai kehittäjä. Kehittäjät saavat kohtaan ”Kansiot” kaksi riviä lisää, kehitysversiolle ja julkaisukansiolle. Kumpikaan ei ole julkinen, eikä niistä tule mitään raporttiin. Saman valinnan voit tehdä oikean yläkulman painikkeella. Vain sinä näet sen.
- **Ulkoasu**: väri, muoto, koko, värisokeus, kuvake ja kiinnittäminen tehtäväpalkkiin. Vaihtoehdot kerrotaan kohdassa [Ulkoasu yksityiskohtaisesti](experte.md#ulkoasu-yksityiskohtaisesti).
- **Kansiot**: modi, Stellaris, lokit, tallennukset ja talteen otetut Stellaris-versiot. ✓ tarkoittaa löytynyttä. Jos ”Kansiot”-sanan perässä on ⚠, jotakin kansiota ei löytynyt. Pääikkunan vasemmassa yläkulmassa olevan modin napsautus avaa suoraan tämän osion.
- **Viestit**: arkisto, tunnisteet, **Käytä Discordia** ja kuinka usein työkalu katsoo raporttirepoon.
- **Ylläpito**: **🔎 Tarkista asetukset** näyttää merkeillä ✓ ja ✗, toimiiko kaikki, ja kertoo, mitä puuttuu. **🧹 Siivoa debug-kansio** luetteloi kaikki kansiot otsikoineen, päivämäärineen ja kokoineen. ”⚠ tapausta ei enää ole” tarkoittaa, että kansion tapausta ei enää ole. Valitut siirretään vahvistuksen jälkeen roskakoriin. Avoin tapaus ja `fehler.log` säilyvät aina.
  **⬆ Tarkista uusi versio …** on vain paketissa, jossa ei tarvita Python-asennusta, muuten Fork hakee uuden version. Ennen asennusta työkalu varmuuskopioi vanhan tilan tapauksineen, ehdotuksineen, testaussuunnitelmineen ja asetuksineen kansioon `_sicherung_…`. Kuviin ja tallennuksiin se ei koske. Ennen kuin napsautat **⬆ Asenna ja käynnistä uudelleen**, ikkunassa lukee, mitä uutta on.
  **Tarkista uusi versio kerran päivässä**: paketti kysyy tätä kerran toisella käynnistyksellä. Ilman myöntävää vastausta mitään ei mene nettiin. Jos uusi versio on tarjolla, versionumeron tilalla on nuoli ja uusi numero, ja napsautus avaa saman ikkunan.
  **🧹 Siivoa vanhat varmuuskopiot** näyttää `_sicherung_…`-kansiot päivämäärineen ja kokoineen. Valitut siirretään vahvistuksen jälkeen roskakoriin, ja uusin säilyy aina.
- **Tietoja: A.R.G.U.S.**: versio ja ongelman ilmoittaminen.

### Kieli

**Kieli** on kohdassa ⚙ Asetukset, osiossa Yleiset. Saksa, englanti ja suomi ovat täydellisiä. Jos muulla kielellä jokin teksti puuttuu, se näkyy englanniksi. Tekoälyn kääntämä teksti on merkitty siellä sellaiseksi. Vieressä oleva **✏ Ilmoita väärästä tekstistä …** auttaa parantamaan sitä: etsi teksti, kirjoita oikea teksti, kopioi ja lähetä se itse GitHubiin.

## 15. Taulukot ja ikkunat

- Taulukot: otsikon napsautus lajittelee, ja siinä oleva pieni **▾** suodattaa. Otsikon napsautus hiiren oikealla antaa sarakkeet ja leveydet, rivin napsautus oikealla kopioinnin. Kaikki muu kerrotaan kohdassa [Taulukot yksityiskohtaisesti](experte.md#taulukot-yksityiskohtaisesti).
- Haku teksteistä: Ctrl + F missä tahansa tekstikentässä, esim. löydöissä. Enter hyppää eteenpäin, Shift + Enter taaksepäin, Esc sulkee. Valittu sana otetaan suoraan hakuun.
- Toinen näyttö: kaikki ikkunat avautuvat sinne, missä ne olivat viimeksi. **⧉** (välilehtien ”Löydöt” … oikealla puolella ja vikaraportin esikatselun yläpuolella) näyttää tekstin omassa ikkunassa. Teksti päivittyy siinä mukana, ja ikkuna pysyy näkyvissä, kun työkalu pienennetään. Tekstiä ei voi muuttaa siellä.

### Mitä värit tarkoittavat

Sama sääntö kaikkialla. Mukana on aina sana tai merkki.

- Punainen: rikki, tai sitä ei voi enää perua. Peruutus-, hylkäys- ja poistopainikkeet ovat viininpunaisia.
- Oranssi: tässä sinun täytyy tehdä jotain. Myös tärkein painike on oranssi.
- Vihreä: valmis.
- Sininen: napsautettavissa tai valittu.
- Harmaa: vain tiedoksi.

## 16. Loki ja työkalun ongelmat

Oikealla alhaalla ovat **🗒** (loki), **🩺** (virheenjäljitysloki), **🛠 Ilmoita ongelmasta** ja versionumero. Kun osoitat merkkiä, näet sen nimen:

- **Loki**: kaikki tilaviestit käynnistyksestä lähtien.
- **Virheenjäljitysloki**: mitä olet tehnyt työkalussa ja mitä taustalla tapahtuu, reaaliajassa ja vain luettavana. ”Näytä” valitsee lajin, esim. tapaus, ja virheet näkyvät aina. Ctrl + F hakee, **📂 Avaa kansio** vie tiedostoihin. Kun vierität ylös, voit lukea rauhassa. Molemmat ikkunat muistavat paikkansa ja avautuvat seuraavalla käynnistyksellä uudelleen, jos ne olivat auki suljettaessa. Valinta ”Virhe” näyttää vain sen, mikä työkalussa meni vikaan, yksityiskohtineen. Virheen jälkeen punainen painike vie suoraan sinne.
- **🛠 Ilmoita ongelmasta** on itse työkalun vikoja varten, ei modin. Aiempi kaatumisraportti on nyt sen osana. Painike on myös kohdassa **⚙ Asetukset** ja virheenjäljityslokissa. Työkalun virheen jälkeen painikkeessa näkyy ”⚠”. Jos ilmoitat selaimen kautta, ikkuna kysyy sen jälkeen, onnistuiko se, ja tyhjentää kentät vasta, kun vastaat kyllä.
  - Otsikko ja kolme lyhyttä kenttää riittävät. Työkalu kerää itse lisäksi: version, kaatumiset ja ohjelmavirheet, asetusten tarkistuksen tuloksen, joitakin asetuksia ja viimeksi painetut painikkeet. Avoin tapaus ja kuva tulevat mukaan vain, jos haluat.
  - Avaimet, kirjautumiset, nimesi, koneesi nimen, täydet polut ja verkkosi osoitteet työkalu poistaa. Alhaalla näkyy kaikki, mitä lähtee, ja voit muuttaa sitä.
  - **📋 Kopioi** ja **💾 Tallenna …** ovat edelleen välittämistä varten, ja **🌐 Ilmoita GitHubissa …** luo raportin julkisesti työkalun repoon. GitHub-kirjautumisella tämä onnistuu suoraan, ja näet ensin otsikon ja tekstin. Ilman kirjautumista selain avautuu: otsikko on jo valmiina, ja raportin liität näppäimillä Ctrl + A ja Ctrl + V. Mitään ei lähetetä itsestään.
  - **🤖 Kopioi tila tekoälylle …** kuvaa tekstinä, mitä työkalu näyttää juuri nyt, tekoälylle, joka auttaa sinua. Näet sen ensin. Tapaukset, kirjoitettu teksti, avaimet ja polut eivät ole mukana.
  - Kaatumisen jälkeen työkalu kysyy asiasta seuraavalla käynnistyksellä. Näin käy myös, jos Windows sulkee sen koneen sammuttamisen yhteydessä. Jos työkalu ei käynnisty ollenkaan, raportti on tiedostossa `debug/startfehler.md`.

**📂 Debug** ”Tapaus”-osion kohdassa ”Lisää” avaa kansion, jossa ovat nykyisen tapauksen kaikki vaiheet. Mitä tässä kansiossa on ja mitä työkalu kirjaa jumiutumisista ja kaatumisista, kerrotaan [asiantuntijan hakuosassa](experte.md#debug-kansio).

## 17. Tunnetut rajoitukset

Tallennusten arviointi tarkastelee vain omaa imperiumiasi ja planeettoja, joiden tunnuksen annat, ei laivastoja eikä tekoälyimperiumeja yksitellen. Ehtoja, joissa käytetään modin omia laukaisimia (kyselyjä), esim. `has_ancrel`, se ei voi tarkistaa, ja se sanoo sen.
