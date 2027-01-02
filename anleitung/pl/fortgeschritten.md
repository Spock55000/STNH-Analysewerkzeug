# A.R.G.U.S. dla zaawansowanych

Dla wszystkich, którzy samodzielnie szukają błędów w modzie Star Trek: New Horizons (STNH) i zarządzają wieloma zgłoszeniami. Nie potrzebujesz nic poza Stellaris, modem i narzędziem. Pobieranie, uruchamianie i pierwsze zgłoszenie opisuje [instrukcja dla początkujących](anfaenger.md). Wszystko o AI oraz szczegóły do sprawdzenia znajdziesz w [instrukcji dla ekspertów](experte.md).

Foldery, ustawienia, sprawy i plik startowy nazywają się także pod nazwą A.R.G.U.S. tak jak dotąd. Narzędzie nigdy nie zmienia moda. Fork (program, którym pobiera się betę) i Steam niczego więc nie zauważą. Zasada: to, co jest w zgłoszeniu, zostało albo przetestowane w grze, albo potwierdzone w plikach.

Pisz od razu po angielsku, na tym poziomie nic nie jest tłumaczone. Teksty z gry w „…” mogą zostać w twoim języku. Pogrubione są tutaj przyciski, obszary, pola i pola wyboru.

- [1. Okno](#1-okno)
- [2. Szukanie błędów](#2-szukanie-błędów)
- [3. Zgłoszenie błędu](#3-zgłoszenie-błędu)
- [4. Discord](#4-discord)
- [5. Błędy z logów](#5-błędy-z-logów)
- [6. Zarządzanie zgłoszeniami](#6-zarządzanie-zgłoszeniami)
- [7. Ponowny test i uzupełnienie](#7-ponowny-test-i-uzupełnienie)
- [8. Odpowiedzi deweloperów](#8-odpowiedzi-deweloperów)
- [9. Sugestie](#9-sugestie)
- [10. Repozytorium zgłoszeń](#10-repozytorium-zgłoszeń)
- [11. Wersje moda](#11-wersje-moda)
- [12. Plan testów](#12-plan-testów)
- [13. Po graniu](#13-po-graniu)
- [14. Ustawienia](#14-ustawienia)
- [15. Tabele i okna](#15-tabele-i-okna)
- [16. Dziennik i problemy z narzędziem](#16-dziennik-i-problemy-z-narzędziem)
- [17. Znane ograniczenia](#17-znane-ograniczenia)

## 1. Okno

- U góry po lewej jest mod (najedź myszą, aby zobaczyć pełną ścieżkę), po prawej wyszukiwarka, przycisk z twoją rolą i poziomem, **❓ Poradnik** i **⚙ Ustawienia**. Numer wersji jest na samym dole po prawej i na pasku tytułu. Kliknięcie go pokazuje wszystkie wersje wraz ze zmianami.
- Wyszukiwarka znajduje miejsca w narzędziu i twoje sprawy. Wpisz słowo, także stare, jak „Zgłoszenie błędu”, a kliknięcie tam zaprowadzi.
- Przycisk z samym symbolem? Zatrzymaj na nim na chwilę mysz, a pojawi się opis działania.
- Pod spodem są obszary: **🏠 Start**, **🐞 Przypadek**, **📋 Zgłoszenia** (przegląd wszystkich spraw), **🔬 Sprawdź mod** (na tym poziomie: błędy z logów), **🧪 Testuj** (plan testów i rozgrywki) i **🔄 Wersje**. Zawartość obszaru widać wiersz niżej.
- Obszary można przestawiać myszą. Gdy brakuje miejsca, ostatnie pokazują tylko symbol, a nazwa pojawia się przy kursorze.
- **🏠 Start** pokazuje karty z tym, co robisz często, a pod nimi po lewej rozpoczęte sprawy i po prawej to, co na ciebie czeka: pytania, zgłoszenia do ponownego testu, nowości z repozytorium zgłoszeń. **Dostosuj …** pozwala wybrać karty.
- Pamiętasz jeszcze dawne dziewięć kart? „Co jest teraz gdzie?” w wyszukiwarce pokazuje, gdzie wszystko trafiło.
- Na samym dole widać, co narzędzie właśnie robi (pasek stanu). **⏹ Anuluj** pojawia się na górze, dopóki działa coś, co da się zatrzymać.
- Rolę i poziom zmienisz w każdej chwili przyciskiem w prawym górnym rogu, otwarta sprawa zostaje. Rola (gracz, tester bety, deweloper) decyduje o kartach na „Start” i o kolejności obszarów. Jeśli przycisk prowadzi do czegoś z poziomu „Ekspert”, narzędzie proponuje przełączenie. Istniejącą analizę można czytać na każdym poziomie.

### Beta czy wersja publiczna

W **⚙ Ustawienia**, w polu **Wersja moda**, wybierasz betę albo publiczną wersję z warsztatu Steam. Po przełączeniu narzędzie wczytuje wszystko od nowa. Otwarta sprawa zachowuje swoją wersję moda, dla drugiej wersji zacznij nową. Stan „Tylko nowe” jest osobny dla każdej wersji. Log liczy się do wersji ustawionej w chwili, gdy powstał. Jeśli mod nie pasuje do wersji gry, pojawia się informacja.

| W wersji publicznej jest inaczej | |
|---|---|
| Forum | `stnh_bugs_forum`, otwiera je przycisk **↗ Forum** |
| Zgłoszenie | takie samo, z wierszem „Mod Edition: Public (Steam Workshop)” |
| „Przetestować ponownie?” | ukryte, nie ma historii zmian |
| „Zapis rozpoczęty na” | zostaje puste, wpisz ręcznie, jeśli to wiesz |

Jeśli w instrukcjach jest „beta”, poza tym chodzi o wybraną wersję.

**Moje wersje moda** w **⚙ Ustawienia** → **Foldery** przyjmuje dowolnie wiele kopii moda, każdą z własną nazwą i informacją, czym jest. **＋ Folder …** dodaje jedną, **＋ Znajdź wszystkie w folderze …** znajduje wszystkie w folderze. Przyciskiem **✓ Zgłaszaj z tego** wybierasz, skąd powstają zgłoszenia. Folder bez informacji nie jest uznawany za publiczny. **Zdejmij z listy** usuwa tylko wpis, nigdy folder. Przy pierwszym uruchomieniu narzędzie pyta tylko, gdy coś nie jest jasne. Wersja rozwojowa nigdy sama nie staje się betą. Jeśli wykluczysz ten, który jest teraz używany, narzędzie przejdzie na drugi.

## 2. Szukanie błędów

Obszar **🐞 Przypadek**. Po lewej są trzy kroki **Opisz**, **Szukanie** i **Zgłoszenie**, a pod nimi to, co już jest (✓), i to, czego brakuje. Kliknięcie prowadzi w to miejsce. Nad nimi widać „Teraz:” z odpowiednim przyciskiem. Nic nie jest zablokowane, w każdej chwili możesz przejść do dowolnego kroku. Ten i następny nagłówek nazywają się jeszcze po staremu: „Szukanie błędów” to dwa pierwsze kroki, a „Zgłoszenie błędu” to trzeci.

![Obszar „Przypadek”, krok 2 „Szukanie”: po lewej trzy kroki z haczykami, pośrodku trafienia, po prawej znalezione miejsca z kodem](../en/bilder/fortgeschritten_1.png)

### Opis

- **＋ Nowa sprawa**: każdy błąd dostaje osobną sprawę, nawet gdy siedzi w tym samym evencie (wydarzeniu w grze). Przykład: brakująca nazwa i brakujące technologie w STH_borg.1007 to dwie sprawy i dwa zgłoszenia.
- Opisz błąd albo podyktuj go skrótem Win + H. Możliwe, że nie działa to we wszystkich polach. Ten tekst stanie się później „Problemem” w zgłoszeniu, wystarczy opisać go dobrze raz.
- **Tytuł:** jest nieobowiązkowy i taki sam jak w zgłoszeniu błędu. Gdy jest pusty, liczy się po kolei: twój pierwszy własny wiersz, tytuł ze zrzutu ekranu, ID wydarzenia lub klucz, data. To, co akurat obowiązuje, widać na szaro w pustym polu. Klucz to wewnętrzna nazwa, pod którą mod coś przechowuje, na przykład `tr_might_5`.
- Pisownia: nieznane słowa w tytule, opisie i zgłoszeniu błędu są podkreślane na czerwono, gdy tylko zrobisz przerwę w pisaniu. Kliknięcie prawym przyciskiem pokazuje propozycje i **Zapamiętaj słowo**. Nic nie zmienia się samo. Klucze, ID wydarzeń, ścieżki, komendy tekstowe, tekst w cudzysłowie i wszystkie słowa z tekstów moda nie są podkreślane. Niemiecki sprawdza słownik Windows, angielski też, jeśli jest skonfigurowany, w przeciwnym razie słownictwo gry. Wszystko bez internetu.
- „Już zgłoszone?” Po wyszukiwaniu i przy wczytywaniu pod listą spraw pojawia się informacja, gdy inna sprawa (także z archiwum) podaje to samo ID wydarzenia lub ten sam klucz. Sprawdzane są tylko twoje sprawy, nie forum.

### Obrazy i zapisy (opcjonalnie)

- W grze naciśnij Win + Shift + S, potem **📋 Obraz ze schowka** albo **🖼 Plik …**. Wybierz właściwy zrzut ekranu: ten, który pokazuje błąd, czyli na przykład dymek (małe okienko pod myszą) z technologiami, a nie stare okno wydarzenia. Przedtem włącz w konsoli gry `debugtooltip`, wtedy widać też ID wydarzenia i wewnętrzny klucz. Przepisz do opisu to, co na obrazie najważniejsze.
- Każdy nowy obraz jest dodawany. ◀ ▶ przewija, ✕ usuwa pokazywany.
- **💾 Analizuj zapisy …** bardzo się przydaje przy błędach w mechanice gry.
  - Przy jednym zapisie karta **Zapisy** pokazuje stan twojego imperium: pochodzenie, zasady państwa, zapas i dochód każdego surowca, politykę, technologie.
  - Przy dwóch (Ctrl + klik, przed błędem i po nim, możliwie blisko siebie) pokazuje, co zmieniło się w twoim imperium: technologie, tradycje, modyfikatory, flagi (znaczniki w skrypcie), zmienne, zasoby, wywołane i otwarte wydarzenia, zniszczone imperia. Jeśli znalezione wydarzenie coś przyznaje, jest tam jako potwierdzone znalezisko, czy to dotarło. Zapisy trafiają automatycznie do zgłoszenia błędu.
  - Planety: jeśli w opisie lub w szukanych słowach jest ID z dymka debug (`[ID: #8258]`), narzędzie pokazuje klasę, właściciela, stację i złoża tej planety razem z definicjami. Zgłasza też, gdy brakuje pasującej stacji albo surowiec jest ukryty dla twojego imperium (`visibility_prerequisite`).
  - Technologie: jeśli sprawa wymienia technologię (klucz taki jak `tech_…` albo nazwę z gry w cudzysłowie), jako potwierdzone znalezisko jest tam, czy twoje imperium ją zbadało. Wystarczy jeden zapis przy zgłoszeniu błędu, przy kilku liczy się ostatni.

Co zbierać podczas gry: zapis, zrzut ekranu z `debugtooltip`, jedno zdanie notatki. Zabezpiecz logi przed następnym uruchomieniem gry, bo Stellaris je nadpisuje. W grze wieloosobowej konsola jest wyłączona, więc `debugtooltip` tam nie działa. Wtedy liczą się `error.log` i `game.log`.

### Szukanie w modzie

**🔎 Szukaj w modzie** trwa kilka sekund. **Szukane słowa:** narzędzie bierze z opisu, możesz je zmienić. Potem pod **Dopasowania** widać, co znaleziono:

- wydarzenie z tekstami, wyzwalaczem, przyznawanymi technologiami wraz z `potential` (warunek, pod którym są dostępne) i wierszami logu;
- „Potwierdzone znaleziska”, na przykład „Pusty symbol zastępczy w grze” albo „$klucz$ nie istnieje”;
- „Łańcuch wyzwalaczy”, jeśli w opisie jest wewnętrzny klucz (np. `PLANET_KILLER_SUPER_BIO_INFEST_0`, wielkość liter nie ma znaczenia): obiekt → on_action (wyzwalacz w grze) → wydarzenie → efekty. Przy błędach mechaniki zgłasza też nietypowe miejsca w skrypcie, np. puste gałęzie w `random_list`. To wskazówki, gdzie szukać, nie każda jest błędem;
- „Kontrolę wstępną”: przy każdym wyszukiwaniu narzędzie samo sprawdza to, co da się sprawdzić na pewno. Co dokładnie, opisuje [część referencyjna dla ekspertów](experte.md#kontrola-wstępna-w-szczegółach).

„Czy chodziło ci o …?” Jeśli w sprawie jest klucz lub ID wydarzenia, którego nie ma ani w modzie, ani w grze podstawowej, pod szukanymi słowami pojawiają się maksymalnie trzy podobne nazwy. Kliknięcie przenosi jedną z nich do wyszukiwania i szuka od nowa. Opis zmienia się tylko przy zaznaczonym polu poniżej. **jest poprawnie** oznacza: napisane dobrze, tego klucza naprawdę brakuje.

Karta **Zależności** obok dopasowań pokazuje: kto wywołuje wydarzenie, czego ono potrzebuje, co ustawia i co wywołuje?

- Rozwiń wiersz małą strzałką, a zobaczysz powiązane miejsca z plikiem i numerem wiersza. Kliknięcie wiersza pokazuje niżej fragment kodu.
- „⚠ nie znaleziono miejsca” to wskazówka, nie dowód: niektóre rzeczy ustawia sama gra.
- **także mniej ważne** pokazuje typy imperiów, efekty i podobne. Na górze można wpisać dowolne ID wydarzenia.
- Pełna lista jest dla każdej sprawy w folderze debug jako `abhaengigkeiten_<Event>.csv`.
- Czytane są niezmieniony mod i gra podstawowa (vanilla), nie twój mod testowy.

Mało miejsca: na małych ekranach najpierw same zwijają się teksty z podpowiedziami, potem podgląd obrazu, a później lewą kolumnę można przewijać. **ⓘ** i **▾ Podgląd** przełączają jedno i drugie ręcznie. Linie między opisem a trafieniami można przeciągać, dwukrotne kliknięcie przywraca ich położenie.

Kliknięcie trafienia pokazuje tylko to miejsce. **← Wszystkie dopasowania** nad nim (albo Esc) wraca do całego tekstu, tam gdzie się czytało.

### Dalej do zgłoszenia

**Dalej do zgłoszenia** prowadzi do trzeciego kroku. Gdy sprawa jest zgłoszona, u góry widać **💬 Deweloper …**, a za nim informację, czy czeka wiadomość albo czy trzeba przetestować ponownie ([rozdział 8](#8-odpowiedzi-deweloperów)).

### Szukanie podobnych błędów

**🔁 Znajdź podobne błędy** (nad trafieniami) przeszukuje cały mod w poszukiwaniu innych błędów tego samego rodzaju. Na razie jest jeden rodzaj: symbole zastępcze w tekstach, których cel nigdy nie jest zapisywany, np. `[ziel_x.GetName]` bez `save_event_target_as = ziel_x`.

- To podejrzenie, nie dowód. Na szaro jest to, co prawdopodobnie jest nieszkodliwe albo ma już sprawę.
- Znaleziska o tej samej przyczynie to jeden wiersz i stają się jednym szkicem. Na dole widać, ile ich będzie. Dla znanych rzeczy szkic nie powstaje.
- **Wskazówka** podaje, co jeszcze w skrypcie jest o tej nazwie: ustawiona tylko jako flaga, zapis zakomentowany, podobna nazwa (literówka?).
- Takie szkice mają w „Zgłoszenia” oznaczenie **znalezione automatycznie**. Nic nigdy nie zgłasza się samo. W menu pod prawym przyciskiem można usunąć je wszystkie naraz, zgłoszone zostają.

## 3. Zgłoszenie błędu

Obszar **🐞 Przypadek**, krok **Zgłoszenie**. Pośrodku są pola w czterech blokach: „Sprawa”, „Gdzie i kiedy”, „Rozgrywka” i „Komputer”. W wąskim oknie jest mniej kolumn. Po prawej widać, czego jeszcze brakuje, oraz gotowy post.

1. **⇦ Pobierz ze sprawy** przenosi tytuł, wydarzenie, problem (twój tekst), zapis i zrzut ekranu. Potwierdzone znaleziska zostają w **Dopasowania**, bo są po niemiecku.
2. Wypełnij pola po angielsku.
   - **Rodzaj błędu** (nieobowiązkowe): Text, Event, Crash, Balance lub Graphics. Wtedy widać tylko potrzebne pola, a **▸ Więcej pól** pokazuje resztę. To, co wypełnione, zostaje widoczne.
   - **Imperium**: po pierwszej literze pojawiają się propozycje, najpierw z twoich spraw, potem z twoich zapisów, na końcu imperia z moda. Możesz też pisać dowolnie.
   - Do tego rok, mapa (1400+ Map, 1400+ Map with borders lub 3K Map), „Co / gdzie”, „Odpowiedzialny”, ostatnia akcja i ostatnie wydarzenie.
   - **Zapis rozpoczęty na** to wersja moda, na której zaczęła się kampania. Jest czytana z folderu .git bety (tam jest historia moda), 6 ostatnich wersji.
   - **Ustawienia rozgrywki** narzędzie odczytuje z zapisu: poziom trudności, agresywność AI i wszystko, co odbiega od domyślnych, także ustawienia moda, np. „Canon Mode”. **⚙ Wszystkie …** pokazuje resztę. Nazwy są po angielsku, tak jak w grze.
   - **Tryb gry** to jeden gracz albo wielu graczy. Narzędzie czyta to z zapisu, możesz to zmienić.
   - **System operacyjny** narzędzie wpisuje samo, np. `Windows 11 25H2`, a w systemie Linux także środowisko graficzne i to, czy Stellaris działa bezpośrednio, czy przez Proton. Grasz na innym komputerze? Wtedy zmień to w polu.
   - **Stellaris z** podaje sklep: Steam, GOG, Microsoft Store / Game Pass lub other. Jeśli narzędzie nie ma pewności, pole zostaje puste. Do zgłoszenia trafia tylko nazwa sklepu, nigdy folder.
   - **Karta graficzna** i **Pamięć RAM** przy awariach i błędach grafiki trafiają do zgłoszenia same, w innych przypadkach po zaznaczeniu pola **Do zgłoszenia**. Przy kilku kartach wybierz tę, na której działa Stellaris, narzędzie ją zapamięta. W systemie Linux wpisujesz kartę ręcznie. Narzędzie nie czyta numerów seryjnych ani nazw komputerów.
   - Blok „Komputer” można zwinąć, obok widać wtedy w skrócie, co w nim jest. Mimo to wszystko trafia do zgłoszenia. Jeśli brakuje w nim systemu, trybu gry lub potrzebnej karty graficznej, rozwija się sam.
   - **Wymaga nowej gry**: zaznacz, jeśli poprawka nie działa na trwającym zapisie, zobacz [rozdział 11](#11-wersje-moda).
3. Napisz teksty.
   - Streszczenie lub pytanie do deweloperów to od jednego do trzech zdań: wynik i to, czego chcesz się dowiedzieć. Zawsze stoi w całości na górze posta.
   - **Możliwa przyczyna** tylko wtedy, gdy możesz ją udowodnić. Jeśli żadna poprawka nie została sprawdzona, napisz krótkie pytanie do dewelopera i usuń zaznaczenie **Poprawka sprawdzona w modzie testowym**.
   - Problem i przyczyna są na forum w ramce (pole **Problem i przyczyna w ramce**).
4. **Tagi** to słowa kluczowe na forum. Narzędzie proponuje pasujące na podstawie rodzaju błędu, wydarzenia, „Co / gdzie”, przyczyny i znalezionych plików. Jeśli nie rozpozna tematu, jest tylko „Bug”. Przyciskiem **🏷 Zmień …** wybierasz ręcznie i twój wybór zostaje. **Gotowe** przyjmuje to, co zaznaczone, także niezmienioną propozycję. Esc tylko zamyka. Discord pozwala na pięć tagów na post, „Open” też się liczy.
5. Dołącz to, co pomaga: zapisy, zrzuty ekranu, `error.log` i **wycinek game.log** (wiersze z ID wydarzenia, automatycznie). Obrazy z szukania błędów dochodzą same przy otwarciu karty, także te dodane później. Jeśli zmienisz tu listę ręcznie, zostaje tak, a kolejne pobierzesz przez **Ze sprawy**. ✕ usuwa obraz tylko ze zgłoszenia, w szukaniu błędów zostaje.
6. Spójrz na sygnalizator po prawej nad postem. Niczego nie blokuje.
   - Pomarańczowy: brakuje czegoś koniecznego (tytuł, problem, wersja moda, przy „Crash” raport o awarii) albo został jeszcze tekst po niemiecku.
   - Szary: brakuje zapisu, zrzutu ekranu, kroków do odtworzenia lub streszczenia albo istnieje już sprawa na ten temat.
   - Zielony: gotowe.

### Awaria

**💥 Dołącz awarię Stellaris …** pojawia się przy awariach i błędach grafiki. Po awarii Stellaris tworzy folder w `crashes`, obok folderu `logs`. W oknie wstępnie wybrana jest najnowsza, starsze są niżej. Dołączenie następuje dopiero po twoim kliknięciu. Jeśli awaria jest starsza niż twój zapis lub starsza niż dzień, pojawia się informacja.

Folder trafia do zgłoszenia jako jeden plik `.zip`, bez nazwy użytkownika, nazwy gracza i urządzeń audio. Oryginał zostaje bez zmian. `minidump.dmp` zawsze jest pomijany: zawiera pamięć komputera, także nazwy. Jeśli coś jest za duże na Discorda, zostaje pominięte, a na pasku stanu na dole widać co. Przy tagu „Crash” raport o awarii jest obowiązkowy. Jeśli Stellaris go nie utworzył, zaznacz pole **Nie ma raportu o awarii**.

### Błąd, sugestia czy pytanie?

Jeśli twój tekst brzmi tak, jakby czegoś po prostu jeszcze nie dodano („brakuje”, „za mało”, „not implemented”), nad postem pojawia się informacja z trzema przyciskami: **To błąd, zgłoś tak**, **💡 Jako sugestię** (otwiera podgląd sugestii) i **Jako pytanie** (dodaje „Question: ” przed angielskim tytułem). Niczego nie blokuje, a po twoim wyborze w tej sprawie już się nie pojawi. Widać ją też w podglądzie dla repozytorium zgłoszeń.

### Prywatność

- Jeśli w tekstach, logach lub plikach CSV jest ścieżka taka jak `C:\Users\Name\…`, do paczki trafia jako `C:\Users\<user>\…`. Dotyczy to też `/home/Name/…` w systemie Linux i folderów z twoją nazwą użytkownika w innym miejscu, np. `D:\Eigene\Name\…`. Nazwa komputera zmienia się w `<pc>`. Oryginały zostają bez zmian.
- Na koniec narzędzie sprawdza, czy twoja nazwa użytkownika nie została gdzieś w paczce, także w `.zip` i zapisach, i podaje ci plik. Zmienić go musisz samodzielnie.
- Obrazy w paczce, w uzupełnieniach i w repozytorium zgłoszeń nazywają się `picture_1.png`, `picture_2.png` i tak dalej. Jeśli wymieniasz któryś w zgłoszeniu z nazwy, pojawi się tam nowa. Twoje oryginały zachowują nazwy. Narzędzie nie sprawdza, co widać na zrzutach ekranu.
- Zapisy w paczce to kopie bez nazw graczy, oryginał zostaje bez zmian. Jeśli zapis ma nietypową budowę, nie trafia do paczki. Narzędzie to mówi i proponuje stronę, która spróbuje zrobić to w przeglądarce. W zapisie, który tylko linkujesz, nazwy nadal są.
- Jeśli zapis jest już dołączony do zgłoszonej sprawy z linkiem, pod zapisami pojawia się „Nie wgrywaj, tylko podlinkuj”. Po zaznaczeniu w poście jest link, a plik nie trafia do paczki. Porównywana jest zawartość, nie nazwa.

## 4. Discord

Na serwer Discord moda dostaniesz się przez zaproszenie [discord.gg/pdg](https://discord.gg/pdg). **↗ Forum** nad podglądem otwiera forum błędów pasujące do wersji sprawy: „stnh-beta-forum” lub „stnh_bugs_forum”.

1. Naciskaj po kolei przycisk **▶ Krok** i za każdym razem wklejaj w Discordzie (Ctrl + V): szukane słowa (sprawdź duplikaty) → tytuł → wiadomość 1 → załączniki → kolejne wiadomości jako odpowiedzi. Załączniki też wkleja się przez Ctrl + V, wszystkie naraz (Discord przyjmuje 10 plików na wiadomość). Folder paczki tworzy sam ten krok. Przycisk odczekuje 5 sekund trybu powolnego forum.
2. Kliknij tagi podane w ostatnim kroku, na przykład „Open”, „Bug”, „Event”.
3. Wpisz **Link do posta:** (w Discordzie: kliknij post prawym przyciskiem → Kopiuj link). Sprawa ma teraz status „zgłoszone”. Później ustawisz ją na potwierdzoną, naprawioną lub odrzuconą. **↗** otwiera post w aplikacji Discord, a bez aplikacji w przeglądarce. Po naciśnięciu Enter w tym polu od razu otwiera się podgląd dla [repozytorium zgłoszeń](#10-repozytorium-zgłoszeń), jeśli zaznaczone jest **Też do repozytorium zgłoszeń**.
4. Pokrewne sprawy o tej samej przyczynie (np. ten sam wzorzec w innych wydarzeniach) zgłaszaj jako odpowiedź w istniejącym poście, a nie jako nowe zgłoszenie.

**⌨ Klawiszem F8**: zaznacz pole i zostań w Discordzie: F8 → Ctrl + V → F8 → Ctrl + V … Małe okno w prawym górnym rogu pokazuje, co jest właśnie skopiowane, oraz uwagi, np. przy więcej niż 10 plikach. Po ostatnim kroku klawisz F8 zostaje zwolniony. Dopóki pole jest zaznaczone, F8 nie działa w żadnym innym programie, także w Stellaris. Inny klawisz: w pliku `einstellungen.json` w `discord_hotkey`, np. `Strg+Alt+N`.

**Długie zgłoszenie: krótki post, reszta w pliku**: jeśli zgłoszenie nie mieści się w jednej wiadomości, do posta trafia skrócona wersja, a pełny tekst jako `report_details.md` w załączniku. Streszczenie zawsze zostaje w całości, skracane są tylko problem i przyczyna. Długa poprawka jest w załączniku, a post się do niej odwołuje. Bez zaznaczenia tekst dzieli się na kilka wiadomości.

**Używaj Discorda** w **⚙ Ustawienia** → **Komunikaty** wyłącza to wszystko. Zgłasza się wtedy tylko w [repozytorium zgłoszeń](#10-repozytorium-zgłoszeń), także uzupełnienia i ponowne testy. Linki, które już są w twoich przypadkach, zostają. Deweloperzy też mogą wyłączyć Discorda dla wszystkich, wtedy widać to raz u góry okna. Jeśli sam wybór ustawiono ręcznie, to on obowiązuje.

Jeśli aplikacja Discord nic nie robi przy otwieraniu wpisu, kliknij przycisk prawym przyciskiem myszy i wybierz **↗ Otwórz w przeglądarce**. Na stałe zmienisz to w ustawieniach przy **Otwieraj wpisy w**.

## 5. Błędy z logów

Obszar **🔬 Sprawdź mod**, **📄 Błędy z logów**. **▶ Analizuj** czyta błędy, które Stellaris samo zapisuje w `error.log`. Na liście są też kopie z `logs\backup`.

- Podobne komunikaty są w jednym wierszu z liczbą, plikiem i numerem wiersza. Rozwinięcie pokazuje pojedyncze.
- **Tylko nowe** (czerwone): nie było ich w poprzedniej wersji moda. Porównanie działa dopiero, gdy narzędzie zna logi z dwóch wersji moda. Numery wierszy, liczby oraz nazwy imperiów i flot się przy tym nie liczą. Jeśli lista jest pusta tylko przez to zaznaczenie, jest to tam napisane, z przyciskiem **Pokaż wszystkie**.
- **Tylko z miejscem w skrypcie** ukrywa komunikaty bez pliku.
- „Nie występują od” nie oznacza, że na pewno naprawione: niektóre błędy zdarzają się tylko w określonych rozgrywkach.
- **→ Utwórz sprawę** robi z wybranego wiersza sprawę z komunikatem, miejscem w kodzie i logiem w załączniku. Narzędzie samo spraw nie tworzy. Jeśli sprawa już jest, jej status widać w kolumnie **Sprawa**.
- Przy modzie testowym w playsecie (liście modów w launcherze) w logu są też jego błędy.

## 6. Zarządzanie zgłoszeniami

Zapis następuje automatycznie: chwilę po pisaniu, po wyszukiwaniu, przy tworzeniu paczki, przy wczytaniu innej sprawy i przy zamykaniu. Lista spraw u góry obszaru „Przypadek” pokazuje „ostatnio” i „utworzona”, a wczytana sprawa jest oznaczona „◀ aktualna”. Możesz zmienić sprawę w trakcie wyszukiwania: wynik trafi do sprawy, dla której je uruchomiono.

### Przegląd

Obszar **📋 Zgłoszenia** pokazuje wszystkie sprawy w jednej tabeli. W roli „Deweloper” nazywa się **✅ Zadania**, zobacz [Zadania dla deweloperów](#zadania-dla-deweloperów).

- Na górze filtrujesz według statusu lub tagu albo szukasz, a przy każdym pasującym nagłówku przyciskiem **▾** także według kilku wartości naraz. Listy wyboru na górze pokazują to samo, a jeśli się nie mieści, widać tam „kilka”. Otwarte pytania filtrujesz też przy „Tytuł”. Kliknięcie nagłówka sortuje.
- Dwukrotne kliknięcie otwiera sprawę. Zarchiwizowana wraca przy tym na listę.
- Zarchiwizowane są ukryte. Przycisk po prawej nad tabelą podaje ich liczbę i pokazuje je do następnego uruchomienia, także trafienia wyszukiwania. W **⚙ Ustawienia** można włączyć ich stałe wyświetlanie opcją **zawsze pokazuj**.
- Gdy zaznaczysz sprawy (kilka przez Ctrl lub Shift + klik), nad tabelą pojawia się pasek ze wszystkim, co można z nimi zrobić: **Ustaw status:**, **🏷 Tagi …** i **⧉ Scal …**. Szybciej prawym przyciskiem → **🏷 Zmień status**: jedno kliknięcie zmienia przypadek. Jeśli jest w repo zgłoszeń i masz tam uprawnienia, status od razu trafia tam publicznie, ostatni wiersz menu mówi o tym wcześniej. **↩ Cofnij** widać potem przez chwilę u góry okna.

### Status

W nawiasie jest nazwa na forum, pojawia się też po najechaniu myszą:

- szkic, gotowe, zgłoszone (Open), potwierdzone, przyjęte (To be Fixed)
- naprawione w wersji rozwojowej (Fixed in Dev), do ponownego testu (Pending Beta Testing)
- częściowo naprawione (fioletowy, nie ma go na forum), tester: naprawione (jasnozielony, na forum również Pending Beta Testing)
- tak ma być (Working as Intended), błąd użytkownika (User Error), naprawione i odrzucone (Closed)

„gotowe” znaczy: zgłoszenie jest skończone i trzeba je już tylko wkleić. Scalanie go nie zmienia, a po wpisaniu linku dostaje status „zgłoszone”. „naprawione” służy do zamknięcia przez zespół i nadal można je wybrać ręcznie. Starsze sprawy nie mają statusu, dopóki nie wybierzesz go w kroku „Zgłoszenie”.

### Zadania dla deweloperów

Pracujesz nad modem? Wybierz w prawym górnym rogu rolę „Deweloper”, a wtedy **✅ Zadania** pokaże po kolei otwarte zgłoszenia z repozytorium zgłoszeń: najpoważniejsze na górze, potem awarie. U góry filtrujesz według obszaru i według tego, kto nad czym pracuje.

![„Zadania” w roli Deweloper: po lewej otwarte zgłoszenia ze statusem i wagą, po prawej wybrane z miejscem w kodzie i przyciskami](../en/bilder/fortgeschritten_2.png)

- Po prawej jest wybrane zgłoszenie: miejsce w kodzie, odtworzenie, zapis i problem. **Następne ▶** przechodzi dalej.
- **🙋 Biorę to** informuje wszystkich, że nad tym pracujesz. Jeśli ktoś był szybszy, nic nie zostaje wysłane i widać, kto to był. **↩ Zwolnij** cofa to.
- **❓ Pytanie …**, **✔ Naprawione w wersji roboczej** i **Tak ma być** ustawiają odpowiedni status. Pole wyboru **Waga** mówi, jak poważny jest błąd. **↩ Cofnij** pojawia się potem na chwilę u góry okna.
- Wszystko to jest publicznym komentarzem pod twoją nazwą z GitHub. Musisz być zalogowany i mieć uprawnienia w repozytorium zgłoszeń. Przeglądać można bez tego.
- **🌐 Pobierz jako sprawę …** tworzy z niego własną sprawę, a **↔ Porównaj miejsce** pokazuje to miejsce w dwóch wersjach moda.

### Tagi dla wielu spraw

**🏷 Tagi …** zmienia wszystkie zaznaczone sprawy naraz. **Użyj propozycji** daje każdej sprawie bez tagów jej własną propozycję, istniejące tagi zostają. W tabeli jest na to kolumna i filtr. Lista tagów jest w **⚙ Ustawienia**.

### Scalanie

Jeśli kilka szkiców ma tę samą przyczynę, zaznacz je i kliknij **⧉ Scal …** (także prawym przyciskiem). Podgląd pokazuje, co z tego wyjdzie, a + stoi przed nowymi załącznikami. Na górze wybierasz pozycję **Główna sprawa**, która zachowuje tytuł i zgłoszenie. Dochodzą do niej opisy, zadania, obrazy, zapisy i pliki pozostałych, powtórzenia tylko raz. Pozostałe leżą potem bez zmian w archiwum, a w „Położenie” widać, z czym zostały scalone. Kliknięcie „Otwórz sprawę” je przywraca. Punkty w planie testów wskazują potem na główną sprawę. Starą analizę nadal można czytać. **⚙ Porównaj ustawienia …** po kliknięciu prawym przyciskiem na kilka zaznaczonych przypadków pokazuje, czy grano z tymi samymi ustawieniami. To wskazówka, a nie przyczyna.

### Archiwum i usuwanie

- Kliknięcie prawym przyciskiem w „Zgłoszenia”: przenieś sprawy do archiwum lub usuń je, także kilka naraz. Usunięte sprawy trafiają razem z folderem sprawy do Kosza Windows. Przedtem pojawia się pytanie z wszystkimi tytułami, przy zgłoszonych sprawach z ostrzeżeniem. Dziennik debugowania i foldery zgłoszeń błędów zostają.
- **Więcej**, **🗄 Przenieś do archiwum …** w szukaniu błędów przenosi sprawy do archiwum (`faelle\_archiv`): Tak = wybrana sprawa, Nie = wszystkie oprócz bieżącej.
- **🗑** w szukaniu błędów odrzuca otwartą sprawę: po pytaniu trafia do Kosza, przy zgłoszonych sprawach z ostrzeżeniem. Jeśli nigdy jej nie zapisano, czyszczone są tylko pola.

### Gdzie leżą sprawy

Każda sprawa ma plik `faelle\<Anlagezeit>.json` i folder `fallordner\<Fall-ID>`. Obrazy i zapisy są tam kopiowane, gdy tylko je dołączysz. Dzięki temu stan się zachowuje, nawet gdy gra nadpisze autozapis. Jeśli usuniesz załącznik, znika też kopia. Ten sam zapis w wielu sprawach zajmuje miejsce tylko raz, bo foldery spraw dzielą plik. Znika dopiero razem z ostatnią sprawą, która go potrzebuje. Kopie ze starszych wersji łączy po pytaniu **💾 Scal identyczne zapisy** (w **⚙ Ustawienia**).

## 7. Ponowny test i uzupełnienie

### Co warto przetestować ponownie?

**🔁 Przetestować ponownie?** (obszar zgłoszeń, tylko beta, po każdej nowej wersji) pokazuje zgłoszone i potwierdzone sprawy, których pliki zmieniły się od zgłoszenia. „sam zmieniony” znaczy: dokładnie to wydarzenie, obiekt lub tekst. „zmienił się tylko plik” znaczy: coś innego w tym samym pliku. Sprawy ze statusem „do ponownego testu” są niżej bez żadnych działań: jeśli błąd zniknął, „Ponownie przetestowane” zmienia go na „tester: naprawione”, w przeciwnym razie znów na „potwierdzone”. Sprawa pojawi się ponownie dopiero, gdy po teście znów coś się zmieni.

### Zapisanie wyniku

**🔁 Przetestowane …** jest dostępne przy zgłoszonych sprawach w zgłoszeniu błędu i w „Zgłoszenia”, tam także pod prawym przyciskiem.

- Sprawdź wersję moda, wybierz mapę (pusta, jeśli nie ma znaczenia), w razie potrzeby zaznacz **w nowej grze** i wybierz **✓ Naprawione** albo **✗ Problem nadal występuje**. **＋ Jeszcze jedna mapa** dodaje drugi wiersz z osobnym wynikiem.
- Niżej wpisz, co jest nowe lub inne, w razie chęci z obrazem lub zapisem. Angielskie uzupełnienie składa się samo.
- **✓ Wpisz**, **📋 Kopiuj** i **🌐 Do repo zgłoszeń** zapisują wynik przy sprawie. Obok „✓ Wpisz” widać przedtem, jaki będzie status: jeśli wszystko naprawione, „tester: naprawione”. Jeśli na jednej mapie działa, a na innej nie, „częściowo naprawione”, a za tym „naprawione 2 z 3”. Jeśli sprawa była już dalej, a problem nadal jest wszędzie, znów „potwierdzone”.
- Dla każdej mapy liczy się ostatni ponowny test z tą samą wersją moda, także z kilku dni. Gdy dojdzie ostatnia brakująca mapa, sprawa robi się jasnozielona. W „Zgłoszenia” mapy widać po najechaniu myszą na status.
- Na górze są wszystkie ponowne testy i informacja, której mapy w tej becie jeszcze brakuje.

### Uzupełnienie

**➕ Uzupełnienie …** (w tych samych miejscach, tylko przy zgłoszonych sprawach): coś jeszcze później rzuciło ci się w oczy? Napisz to w polu **Co nowego?**, w razie chęci z miejscem, obrazem lub zapisem. Zgłoszenie i status zostają bez zmian.

- Niżej jest tekst angielski, możesz go zmienić. Na tym poziomie twój tekst stoi tam bez tłumaczenia.
- **📋 Kopiuj** jest na forum. Skopiowane nie znaczy jeszcze wysłane: zaznacz potem **jest na forum**. **🌐 Do repo zgłoszeń** jest dostępne, gdy sprawa ma tam zgłoszenie. Po pytaniu tekst trafia tam jako komentarz, a narzędzie samo zaznacza pole. To, co od dawna jest na forum, możesz tu wpisać i od razu zaznaczyć.
- Zapisy wychodzą przy tym tylko jako kopie bez nazw graczy, niezależnie od tego, czy kopiujesz je na Discorda, czy dajesz do repozytorium zgłoszeń. Jeśli nazw nie da się bezpiecznie usunąć, zapis nie jest wysyłany, a okno go wymienia.
- W „Zgłoszenia” kolumna **Uzupełnienia** pokazuje, co doszło: „➕ 1” to uzupełnienie, „🔁 1” to ponowny test. To, czego jeszcze nie przekazano, ma oznaczenie „otwarte”. Można po tym filtrować, także na górze w „Status”. W oknie to samo jest w kolumnie **Typ**.

## 8. Odpowiedzi deweloperów

Jeśli deweloper odpisze na forum pod twoim postem, wklej jego tekst w **💬 Deweloper …**. Ten przycisk jest u góry obszaru „Przypadek”, gdy tylko sprawa jest zgłoszona, w kroku „Zgłoszenie” obok „Status sprawy” oraz w „Zgłoszenia” dla zaznaczonej sprawy, tam także pod prawym przyciskiem. Jeśli zespół dopytuje w repozytorium zgłoszeń, na „Start” widać „1 pytanie”: kliknięcie pobiera pytanie do historii. W nawiasie jest liczba wiadomości. Sprawa dostaje w ten sposób historię: po lewej wszystkie wiadomości, po prawej wybrana.

- **To jest:** wybierz, jaka to wiadomość: pytanie, błąd potwierdzony, poprawka potwierdzona, jest wbudowane, usunięte, prośba o test, tak ma być, to nie błąd, tylko sugestia, albo tylko do wiadomości. Niżej widać, co dalej. Jeśli wiadomość wymienia tylko część kluczy ze sprawy, to też jest tam napisane, zanim zmienisz status.
- Jeśli pasuje do tego inny status, widać go niżej, a przyciskiem **Użyj tego statusu** go zmieniasz. Sam nigdy się nie zmienia. Na górze okna też go widzisz i zmieniasz, to ten sam co w zgłoszeniu błędu. Za nim widać, jak nazywa się na forum, na przykład „do ponownego testu · Pending Beta Testing”.
- Odpowiedź napisz samodzielnie. **📋 Kopiuj odpowiedź** wkłada ją do schowka, a wiadomość uznaje się potem za obsłużoną. Nic nie jest wysyłane samo.
- „To nie błąd, tylko sugestia”: pojawiają się wtedy dwa przyciski. **💡 Prowadź dalej jako sugestię** ustawia sprawę na „tak ma być” i otwiera podgląd sugestii albo sugestię, która już istnieje. **Tylko utwórz sugestię** zostawia status, gdy chodzi tylko o część. Sprawa zostaje z linkiem i historią. W „Zgłoszenia” przy statusie widać „→ sugestia”, a w sugestii **↗ Jej sprawa** prowadzi z powrotem. Nic nie jest wysyłane. Jeśli sprawa jest w repozytorium zgłoszeń i masz tam uprawnienia, pojawia się też **🌐 Oznacz też jako sugestię w repozytorium zgłoszeń …**: po podglądzie trafia tam komentarz „Kind: Suggestion”, a ze zgłoszenia robi się sugestia.
- **🗑 Usuń** nad wiadomością (albo Delete na jej karcie) usuwa po pytaniu dokładnie tę jedną. **↶ Cofnij** przywraca ją, dopóki okno jest otwarte.
- W „Zgłoszenia” przy każdej sprawie z wiadomościami stoi 💬, kliknięcie otwiera historię. 💬❓ znaczy: pytanie czeka na odpowiedź. Filtr **otwarte pytanie** pokazuje tylko takie. Inne wiadomości nie czekają na odpowiedź.
- Imię dewelopera zostaje na twoim komputerze, nie trafia do żadnej paczki ani zapytania.

## 9. Sugestie

**💡 Nowa sugestia** (w „Zgłoszenia”, w trybie dla początkujących i w szukaniu błędów jako **💡 To nie błąd? Nowa sugestia**) jest dla rzeczy, które nie są błędem, np. zbyt wysokich kosztów utrzymania.

- Trzy pola na punkt: Jak jest teraz? Jaka jest propozycja? Dlaczego? Pisz po angielsku. **＋ Punkt** zbiera kolejne, także przez kilka dni. Zapis następuje sam, a dwukrotne kliknięcie w „Zgłoszenia” otwiera sugestię ponownie.
- Załatwione? Usuń zaznaczenie **w poście** albo skasuj punkt przyciskiem ✕.
- **📊 Dochody z zapisu …** wstawia po jednym wierszu na surowiec, także kilka naraz. Nazwy są z twojego imperium, np. `sr_crew` u Undine nazywa się „Bio-Forms”.
- Przycisk **▶ Krok** kopiuje najpierw tytuł, potem post. Z polem **⌨ Klawiszem F8** działa to bez wychodzenia z Discorda. **Teksty w ramkach** można wyłączyć. Po skopiowaniu widać, co dalej: wyślij, jeśli chcesz, załóż wątek, wpisz link.
- Na górze widać, na który kanał należy: beta do `stnh_beta_suggestions`, wersja publiczna do `stnh_suggestions`. Tak zostaje, nawet jeśli potem przełączysz wersję.

**💡 Z tej sprawy …** (szukanie błędów) robi sugestię z otwartej sprawy. **Przejmij teksty ze sprawy** kopiuje opis i zgłoszenie do trzech pól. Najpierw przeczytaj i popraw podgląd, potem przejmij. Sprawa zostaje, a potem ten sam przycisk otwiera jej sugestię. To samo działa w „Zgłoszenia” po kliknięciu sprawy prawym przyciskiem: **💡 Zrób z tego sugestię …**. Jeśli sprawa jest jeszcze szkicem, narzędzie pyta potem raz, czy ma trafić do archiwum.

## 10. Repozytorium zgłoszeń

[Repozytorium zgłoszeń](https://spock55000.github.io/stnh-reports/) to publiczny zbiór zgłoszeń na GitHub. Droga przez Discord istnieje obok niego.

### Zgłaszanie sprawy

Pole **Też do repozytorium zgłoszeń** stoi obok „Wymaga nowej gry”. Gdy jest zaznaczone, podgląd otwiera się po wpisaniu linku do posta i naciśnięciu Enter. W przeciwnym razie pod linkiem jest „Jest na forum. Dodać też do repozytorium zgłoszeń?” z przyciskiem **🌐 Podgląd i zgłoszenie …**. To samo okno otwiera **🌐 Zgłoś do repozytorium zgłoszeń …** pod folderem paczki. Logowanie i wysyłanie działają jak w [instrukcji dla początkujących](anfaenger.md#na-koniec-repozytorium-zgłoszeń). Dodatkowo:

- Nigdy nie wpisuj kodu, który przysłał ci ktoś inny. Dostęp leży w magazynie poświadczeń Windows, **Wyloguj z GitHuba** go usuwa.
- Przed utworzeniem narzędzie sprawdza na GitHub, czy do tego posta należy już jakieś zgłoszenie. Wtedy nie tworzy drugiego i zapamiętuje tylko link. Jeśli sprawdzenie się nie uda, nic nie jest zgłaszane. Potem przy sprawie widać „✓ Na forum i w repo” z oboma linkami.
- Jeśli zgłoszenie pod twoim linkiem napisał ktoś inny, narzędzie pyta: czy to ty? „Tak” zapamiętuje nazwę, jeśli zgłoszenie pochodzi z Discorda, i nigdy więcej nie pyta. Jeśli to tylko ten sam błąd, sprawa pozostaje z nim połączona. Jeśli link był zły, sprawa staje się znowu szkicem. Dopóki nie odpowiesz, żaden status tam nie trafi. Twoje nazwy są w **⚙ Ustawienia** → **Komunikaty** przy **Twoja nazwa w starszych zgłoszeniach**.
- Jeśli sprawa jest już dalej niż „zgłoszone” i masz uprawnienia w repo, status może od razu pójść jako komentarz. Karta graficzna i pamięć RAM idą razem, jeśli są w zgłoszeniu błędu.
- Po zgłoszeniu okno pokazuje, które pliki musisz jeszcze dołączyć, z przyciskami do folderu i zgłoszenia. Przeciągnij je w przeglądarce do komentarza i zaznacz **załączone**.
- Zapisy leżą w folderze już jako kopie bez nazw graczy, spakowane do .zip, bo GitHub nie przyjmuje .sav. Jeśli zapis ma nietypową budowę, narzędzie nie tworzy oczyszczonej kopii i odsyła na stronę [files.html](https://spock55000.github.io/stnh-reports/files.html). Logi zawsze idą przez tę stronę. Zrzut pamięci (`minidump.dmp`) nigdy nie jest dołączany.
- Obrazy narzędzie dołącza samo, jeśli jest program GitHub CLI (`gh`) w nowej wersji i możesz pisać w repo. Każdy obraz można przedtem obejrzeć i odznaczyć. W przeciwnym razie też są na liście.
- **📎 Dodaj pliki później …** (w „🔄 Porównaj” w części „Tylko u ciebie”) pokazuje wszystkie zgłoszenia, w których brakuje jeszcze plików.

### Porównywanie

**🔄 Porównaj** (na górze w „Zgłoszenia”) porównuje twoje sprawy z repozytorium zgłoszeń, tylko do odczytu. Przypisanie odbywa się przez link do posta.

- **Nowe zgłoszenia w repo**: pobierz zaznaczone, także kilka naraz. Jeśli za pozycją stoi „Może to samo co”, chodzi o to samo wydarzenie lub ten sam klucz.
- **Stany nowsze w repo**: tam coś się zmieniło, u ciebie nie. **Przejmij wszystkie** ustawia je u ciebie, **↩ Cofnij** to wycofuje. W **Inaczej po obu stronach** jest to, co zmieniło się po obu stronach, tylko wtedy musisz zdecydować. Proponowany jest dalszy z obu.
  - **Z repo** przejmuje tamtejszy status. **Zostaw tylko tutaj** nie zmienia nic w repo, a narzędzie zapyta znów dopiero, gdy któraś strona się zmieni. **Później** przesuwa sprawę na następne porównanie. Po zaznaczeniu pola **Pokaż już rozstrzygnięte** wiersz wraca.
  - **🌐 Wyślij mój do repo …** działa też dla kilku zaznaczonych: okno pokazuje wszystkie wiersze ze starym i nowym statusem. Dopiero kliknięcie tam zapisuje komentarze, jeden po drugim z krótką przerwą. **Zatrzymaj** działa w każdej chwili. Przy błędzie zatrzymuje się samo i mówi, co już poszło. Potrzebne jest do tego logowanie do GitHub i uprawnienia w repozytorium zgłoszeń, w przeciwnym razie widać powód.
  - To samo jest przy sprawie: jeśli w repo jest inny status, w zgłoszeniu błędu pojawia się **🌐 Przekaż status też do repo …**.
- **Odpowiedzi zespołu**: komentarze, które zespół dodał w repozytorium zgłoszeń pod twoimi sprawami. **💬 Dodaj do historii** wpisuje zaznaczone do historii z deweloperem, z imieniem, datą i wstępnym wyborem dla „To jest:”. **Niepotrzebne** je ukrywa. Każdy komentarz pojawia się tylko raz. Twoich własnych, tych od bota i samych wierszy takich jak „Status: Fixed” tu nie ma, a status sam się nie zmienia. To samo dotyczy twoich propozycji, tam znajdziesz je potem w **💬 Odpowiedzi**.
- **Tylko u ciebie**: zgłoszone sprawy, których tam brakuje. **🌐 Zgłoś …** otwiera sprawę z podglądem. **🌐 Zgłoś wszystkie brakujące …** pokazuje listę wszystkich spraw z postem na Discordzie albo tylko zaznaczone, gdy przy kilku zaznaczonych klikniesz „Zgłoś …”. Kliknięcie wiersza pokazuje dokładnie ten tekst, który stanie się publiczny. Gdzie coś zwraca uwagę (resztki niemieckiego, twoja nazwa użytkownika, być może już istnieje), pole nie jest zaznaczone. Dopiero **🌐 Zgłoś publicznie: 12** (liczba to zaznaczone) wysyła je, jedno po drugim z krótką przerwą. **Zatrzymaj** działa w każdej chwili, następne uruchomienie dokończy resztę. Tu też narzędzie przed każdym zgłoszeniem sprawdza, czy już istnieje.
- **Usunięte z repozytorium** pojawia się, gdy któregoś z twoich zgłoszeń już tam nie ma. Dla każdego przypadku wybierz **Odłącz od zgłoszenia**, **Zgłoś ponownie …**, **Zostaw bez zmian** albo **🗑 Przypadek do kosza …**. Nic nie zmienia się samo, a do usuniętych zgłoszeń nic już nie jest wysyłane. Po odłączeniu narzędzie pyta, czy sprawa też ma trafić do kosza.
- Potem w „Zgłoszenia” kolumny **Nr repo** i **Od** pokazują, co tam jest. Nazwa zostaje w tej liście, nie trafia do żadnej sprawy, paczki ani zapytania do AI. Jeśli repo zna już jakieś wydarzenie, widać to w zgłoszeniu błędu pod sygnalizatorem.
- Przy starcie, a potem co 30 minut narzędzie samo zagląda, tylko do odczytu. Na przycisku pojawia się wtedy liczba. W **⚙ Ustawienia** → **Komunikaty** to wyłączysz (**Szukaj nowych zgłoszeń przy starcie**) albo zmienisz odstęp (**Potem sprawdzaj ponownie co**). Do twoich przypadków nic nie trafia, dopóki nie klikniesz. Jeśli ktoś inny zmienił tam status, w „Zgłoszenia” stoi przed nim 🌐. Narzędzie sprawdza też przy otwarciu „Zgłoszenia”, najwyżej co pięć minut.
- Dla deweloperów: gdy otworzysz zgłoszenie, które ma jeszcze status „Otwarte”, może ono samo dostać w repo zgłoszeń status „Przejrzane”, widoczny dla wszystkich. Za pierwszym razem narzędzie pyta. Potem za każdym razem jest tam **↩ Cofnij**, a w **⚙ Ustawienia** → **Komunikaty** jest przełącznik. 👀 pokazuje w „Zgłoszenia” i przy porównywaniu, co już ktoś z zespołu przejrzał.

### Czy zgłoszenie jest nadal aktualne?

**Nadal aktualne? …** pokazuje w dużym oknie, czy zmieniły się miejsca wymienione w zgłoszeniu: po lewej miejsca, po prawej „Wtedy” i „Teraz” obok siebie, zmiany w kolorze i ze znakami. Przycisk znajdziesz przy porównywaniu, w puli testów oraz po kliknięciu prawym przyciskiem spraw ze zgłoszeniem. Przy sprawach bez zgłoszenia i przy dopasowaniach ta sama droga nazywa się **↔ Porównaj z inną wersją**. To tylko porównanie, bez AI, a wynik zostaje na twoim PC. Zmienione nie znaczy naprawione: czy błąd naprawdę zniknął, pokaże tylko gra, do tego służy **✅ Do planu testów**. Jeśli zgłoszonej wersji nie ma na twoim PC, wybierasz u góry inną. Gdy pojawi się nowa beta, pasek u góry okna proponuje sprawdzenie wszystkich otwartych zgłoszeń naraz. Ręcznie zrobisz to przy porównywaniu przyciskiem **Których zgłoszeń dotyczy nowa beta? …**, także dla niepobranych zgłoszeń.

### Pobieranie sprawy

**🌐 Pobierz sprawę …** (na górze w „Zgłoszenia”) otwiera zgłoszenie z repozytorium zgłoszeń jako osobną sprawę: wpisz numer lub link, obejrzyj i kliknij **Utwórz sprawę**. Przenoszą się tytuł, teksty, tagi, wersja, mapa, imperium, status i link.

- Załączniki i obrazy narzędzie pobiera dopiero po twojej zgodzie. Przedtem widać nazwę i rozmiar. Pobierane jest tylko z GitHub i tylko to, co znane jest jako obraz, tekst, archiwum lub zapis.
- Jeśli sprawa do tego zgłoszenia już istnieje, na życzenie jest uzupełniana: dostaje tylko to, czego jej brakuje, a twoje teksty zostają.
- Tekst pochodzi od innych, to też jest napisane w sprawie. Narzędzie tylko czyta, niczego nie wysyła.

## 11. Wersje moda

Obszar **🔄 Wersje** pokazuje, co się różni między dwiema wersjami moda. Dla **A** i **B** jest po jednym polu wyboru, które rozwija listę: wszystkie wersje z twoich ustawień, a pod nimi ich stany z numerem wersji i datą. U góry wpisujesz fragment nazwy, numeru wersji lub daty, żeby wyszukać. **▶ Porównaj A z B** pokazuje, co w B jest inne niż w A, tylko do odczytu. **⇄ Zamień** zamienia je miejscami, **🕘 Ostatnie** przywraca wcześniejszą parę. Beta nie jest do tego potrzebna.

- Jeśli folder ma historię Git, na liście jest pięć jego ostatnich stanów, **Pokaż starsze …** pokazuje więcej. Gdy jest nowa beta, sama zostaje zestawiona z tą, którą już znasz. Jeśli w folderze są twoje własne zmiany, występuje on na liście jako „z własnymi zmianami”. Bez Git jest tylko folder, a narzędzie porównuje plik po pliku.
- Jeśli A jest nowsza niż B, narzędzie o tym mówi, ale cię nie zatrzymuje. Jeśli obie są takie same, przycisk jest szary. Jeśli nie ma nic do wyboru, **⚙ Podaj foldery …** prowadzi do listy.
- **📋 Podsumowanie …** kopiuje krótką wersję po angielsku, na przykład na Discorda: co jest nowe, co według statusu jest naprawione i co na razie istnieje tylko w wersji rozwojowej. Jeśli jedna strona nie jest publiczna, narzędzie najpierw pyta.
- Zgłoszenia z repozytorium zgłoszeń, które wymieniają zmienione miejsce, są pokazane z numerem. Zmienione nie znaczy naprawione, mówi o tym tylko status.
- Porównywane są wydarzenia, obiekty skryptów i klucze tekstów, a nie wiersze. Kliknięcie pokazuje stare i nowe.
- Co testować najpierw? Wydarzenia, mapy i wszystko, do czego były już zgłoszenia, jest na górze. **✅ Dodaj do planu testów …** robi z tego punkty planu testów, a przedtem wybierasz. Z wersji rozwojowej celowo się nie da.
- **Brak tekstu** pokazuje nowe obiekty bez angielskiego lub niemieckiego tekstu. Jeśli źródło ma historię Git, kliknięcie wiersza pokazuje też, kiedy ostatnio zmieniono plik.
- **Dotyczy** pokazuje na górze to, co należy do twoich spraw (także zarchiwizowanych): być może jakiś błąd jest naprawiony. Jeśli w repo jest zgłoszenie na ten temat, widać tam jego numer i tytuł, a podwójne kliknięcie je otwiera. Do oglądania wszędzie otwiera się strona internetowa, a prawym przyciskiem myszy także GitHub.
- Nowa gra? Niektóre zmiany nie działają na trwającym zapisie. Przy mapach widać „Potrzebna nowa gra”, przy gotowych imperiach, układach startowych, pochodzeniach i wydarzeniach działających tylko na początku gry „Pewnie potrzebna nowa gra”. To drugie to przypuszczenie. Jeśli nic tam nie ma, narzędzie tego nie wie. Przy sprawie służy do tego pole **Wymaga nowej gry** (zgłoszenie błędu i „💬 Deweloper …”). W „Zgłoszenia” przed statusem stoi wtedy 🆕.
- Gdy Fork pobierze nową betę, narzędzie zgłasza to w dzienniku i wczytuje pliki moda od nowa.

## 12. Plan testów

**✅ Plan testów** w obszarze **🧪 Testuj** otwiera osobne okno z punktami, które chcesz sprawdzić w tej rundzie. Może leżeć na innym monitorze, także gdy narzędzie jest zminimalizowane.

### Pobieranie punktów

- **🌐 Plany deweloperów …** pobiera otwarte plany testów ze strony repozytorium zgłoszeń: wybierz, obejrzyj, wczytaj. Stan i notatki zostają, gdy później pobierzesz plan ponownie. Twoich punktów plan nigdy nie zmienia, nawet jeśli nazywają się tak samo. Przy punkcie widać, z którego planu pochodzi. Do internetu łączy się przy tym tylko po twoim kliknięciu, tylko do odczytu i tylko z tą jedną stroną, bez logowania i bez danych o tobie i twoim komputerze.
- **🧪 Pula testów …** pokazuje, kto teraz testuje który punkt z tych planów. **✋ Ja to testuję** bierze punkt i dodaje go do twojego planu testów, **↩ Oddaj** go zwalnia. **Wyniki z mojego planu testów** zbiera to, co tam odhaczono. Na dole widać dokładnie, co zostanie wysłane, a dopiero **🌐 Wyślij publicznie** wysyła to jako twój komentarz pod planem. Do tego trzeba zalogować się na GitHubie. Nikt nie jest wykluczony, a po 14 dniach ciszy punkt znów jest wolny. Jeśli lista jest pusta, widać tam powód. Jeśli punkt pochodzi ze zgłoszenia, podwójne kliknięcie je otwiera. Pod tabelą **↗ Zobacz zgłoszenie**, **↗ Zobacz plan** i **Otwórz moją sprawę** otwierają to, co należy do zaznaczonego punktu. Deweloperzy sami tworzą punkt przez **🌐 Punkt dla innych testerów …**, w nowym lub istniejącym planie. Najpierw widać cały tekst. Gdy ten sam punkt testuje kilka osób, widać wszystkie imiona, a obok każdy wynik z wersją i notatką. Jeśli wyniki się różnią, to ważna informacja, a nie błąd. **Jeszcze bez mojego testu** ukrywa to, co masz już sprawdzone.
- **Z pliku …** czyta listę tekstową: każdy punkt to wiersz `[ ] 1.2 Handel`, a niżej wcięty opis. Więcej: [format listy tekstowej](experte.md#format-listy-tekstowej).
- **📋 2 z 6 list** u góry rozwija twoje listy: z pliku, z planu deweloperów, z „Wersje moda” albo twoje własne punkty. Dotknięcie wiersza stawia haczyk, w tabeli są tylko punkty z zaznaczonych list. Usunięcie haczyka niczego nie kasuje. **Wszystkie** i **Brak** ustawiają lub usuwają wszystkie naraz, od ośmiu list pojawia się pole wyszukiwania. Zmiana nazwy i usuwanie działają po kliknięciu prawym przyciskiem albo przez **Lista**. Pliki z folderu `testplaene` pojawiają się tam same, **📂 Otwórz folder** do niego prowadzi. Gdy przy liście widnieje „nowa wersja”, dotknięcie tego napisu wczytuje zmieniony plik. Stan i notatki zostają.
- **＋ Własny punkt** i **✎ Edytuj** do wpisywania ręcznego. Sortowanie jest według imperium, a w nim według nagłówka.
- **Imperium …** wpisuje imperium wszystkim punktom, które go nie mają, także w już wczytanej liście. Przy wczytywaniu pytanie pojawia się samo, z propozycją z tekstu.

### Odhaczanie

- **✓ Tak, gra**, **– Nie da się sprawdzić** i **⏳ Później** przeskakują do następnego otwartego punktu. Przy **✗ Nie, błąd** punkt zostaje, żeby można było napisać notatkę.
- **✗ Nie, błąd** tworzy też szkic, z godziną, obrazem i najnowszym zapisem. Czyli: w grze naciśnij Win + Shift + S, wybierz obszar, a potem dotknij „Nie, błąd”. Otwarta sprawa zostaje bez zmian, nic nie jest analizowane. **↗ Otwórz szkic** prowadzi do niego. Obraz jest używany tylko raz. Jeśli w schowku jest jeszcze stary, usuń go w szkicu przyciskiem ✕.
- Palcem: przesunięcie przewija listę, tekst i notatkę, dotknięcie wybiera punkt. Paski przewijania są do tego szersze. Długie naciśnięcie pokazuje, co robi przycisk, bez uruchamiania go.
- Granice między listą, opisem i notatką można przeciągać, dwuklik je przywraca. W szerokim oknie tabela jest po lewej. W małym najpierw ustępują cztery duże przyciski, a na końcu przewija się część z opisem i notatką.
- Okno nad grą widać tylko w trybie okienkowym lub bez ramek, nie na prawdziwym pełnym ekranie.
- **Otwórz wszystkie ponownie** zaczyna nową rundę: stan i notatki zaznaczonych list są czyszczone. Przedtem wszystko jest zapisywane do `testplan_<Datum>_<Uhrzeit>.json`. Szkice zostają bez zmian.
- Po każdej zmianie zapis następuje sam do `testplan.json` obok narzędzia. Po prawej nad notatką widać, kiedy ostatnio.

### Punkty do zgłoszonych spraw

**🔗 Powiąż sprawę …** jest dla punktów, które sprawdzają już zgłoszoną sprawę. W liście tekstowej działa to też przez wiersz `Fall: 2026-12-25_232901` (identyfikatorem jest nazwa pliku sprawy).

- **✓ Tak, gra** wpisuje tam ponowny test, a sprawa dostaje status „tester: naprawione”. Jeśli do tej samej sprawy należy kilka punktów, dopiero gdy wszystkie grają. Uzupełnienie czeka potem gotowe (**➕ Odpowiedź …**), wysyłasz je tylko ty.
- **✗ Nie, błąd** otwiera „Ponownie przetestowane” z „nadal występuje” i twoją notatką, zamiast tworzyć drugą sprawę. **To inny błąd** jednak tworzy szkic.
- Jeśli zmienisz odpowiedź, sprawa odzyskuje poprzedni status, o ile od tamtej pory nikt go nie zmienił.
- Jeśli nic nie jest powiązane, a punkt brzmi jak zgłoszona sprawa, narzędzie pyta przed utworzeniem nowego szkicu. Samo nigdy nie wiąże.

## 13. Po graniu

Jeśli narzędzie działa obok podczas gry, po zamknięciu Stellaris pokazuje krótki przegląd:

- Nowe komunikaty w `error.log`: takie, których nie było w żadnym wcześniejszym logu. Zaznaczone trafią do szkicu, pierwszych pięć rodzajów jest już zaznaczonych. Za pierwszym razem nie ma jeszcze porównania.
- Ostatni zapis i nowe zrzuty ekranu od uruchomienia, z gry (F11) i z Windows. Odznacz to, co tu nie pasuje.
- Jeśli Stellaris miało awarię, widać to na górze, z datą i godziną. Po zaznaczeniu pola raport o awarii trafia do szkicu.
- Czy warto robić szkic? Znane komunikaty narzędzie wyjaśnia prostymi słowami po kliknięciu wiersza. Mówi tylko to, co mówi sam komunikat. Nieznane zostają bez wyjaśnienia.
- **→ Utwórz szkic** robi z tego sprawę w „Zgłoszenia”. Otwarta sprawa zostaje bez zmian. Komunikaty różniące się tylko jedną wartością są w szkicu w jednym wierszu, ze wszystkimi wartościami. Poniżej wybierasz **Jedna sprawa zbiorcza** lub **Osobna sprawa na przyczynę**. Przycisk mówi, ile szkiców powstanie.

Wyłączanie: pole **Pokazuj po graniu** w oknie albo **Przegląd po graniu** w **⚙ Ustawienia**. W trybie dla początkujących się nie pojawia. Narzędzie nic nie zmienia w grze, sprawdza tylko, czy działa.

### Logi gry i rozgrywki

Stellaris czyści `game.log` i `error.log` przy każdym uruchomieniu. Po graniu narzędzie zabezpiecza oba spakowane w folderze `spiellogs`, po jednym folderze na rozgrywkę. Jeśli nie było uruchomione, nadrobi to przy następnym starcie. W **⚙ Ustawienia** → **Logi gry** możesz to wyłączyć, a opcją **Zabezpieczaj logi także w tle** włączyć także przy zamkniętym narzędziu. Tam też wczytasz kopie zapasowe starych skryptów. Logi zostają na twoim PC, bo są w nich nazwy innych graczy. **🎮 Rozgrywki …** na karcie Błędy z logów pokazuje dla każdej rozgrywki, które lata i kiedy były przez ciebie grane. Jeśli wczytasz starszy zapis, odrzucone lata są narysowane linią przerywaną i nigdzie się nie liczą. Jeśli było to tylko krótkie zajrzenie do starego zapisu, narzędzie pyta, co obowiązuje.

**Zabezpieczaj zapisy podczas gry** w tych samych ustawieniach jest domyślnie wyłączone. Gdy jest włączone, narzędzie podczas gry kopiuje każdy nowy zapis do folderu `spielstaende`, z datą i godziną w nazwie. Dzięki temu zostają też automatyczne zapisy, które Stellaris by nadpisał. Kopie zajmują miejsce: jeden zapis ma zwykle od 5 do 15 MB.

**📈 Gospodarka …** w oknie rozgrywek pokazuje, jak rozwijają się imperia graczy: floty, dochody, zapasy, umowy handlowe i podwładni z ich daninami. Wybierz rozgrywkę po lewej, potem **▶ Analizuj**. Każdy zapis to jeden punkt: im ich więcej, tym dokładniej. **Wybierz zapisy …** bierze też pliki z innego folderu, na przykład od gospodarza. „Co rzuca się w oczy” podaje liczby, nie wyroki: kliknij wiersz, a poniżej przeczytasz, jak może to powstać niewinnie. Analiza rusza dopiero po zamknięciu Stellaris.

Niżej widać, ile sekund zajął rok w grze i od kiedy trwa dłużej. To wskazówka, a nie przyczyna: pauz i innej prędkości nie ma w logu. Dwie rozgrywki można położyć obok siebie. Punkty na osi czasu to sprawy założone przez ciebie podczas gry, a przy komunikatach z `error.log` stoi data w grze. **📊 Otwórz w analizatorze logów** otwiera rozgrywkę w przeglądarce, z gospodarką, wojnami, rankingami i mapą. Ta część jest autorstwa Grinsela i nie potrzebuje Internetu. Populacja i imperia są tam tylko wtedy, gdy w grze włączone jest zapisywanie: Contacts → Adv Diplomacy → Advanced country data logging options. Powyżej są ustawienia rozgrywki z jej najnowszego zapisu, **⚙ Ustawienia …** pokazuje wszystkie.

## 14. Ustawienia

**⚙ Ustawienia** w prawym górnym rogu są na każdym poziomie. Po lewej wybierasz dział, wszystko działa od razu.

- **Ogólne**: wersja moda, pisownia (**Podkreślaj nieznane słowa**), przegląd po graniu i **Język**. Wybór z flagą (niemiecki, angielski, fiński) od razu przełącza cały interfejs (angielski = brytyjski), post na forum zostaje po angielsku. Dziennik debugowania, analiza zapisów i CSV zostają po niemiecku. Poprawianie tłumaczeń: `sprachen.json` (tekst niemiecki → `en`, `fi`), potem uruchom narzędzie ponownie.
- **Jestem** (w „Ogólne”): gracz, tester bety albo deweloper. Deweloperzy mają w „Folderach” dwa wiersze więcej, na wersję rozwojową i na folder do publikacji. Oba nie są publiczne i nic z nich nie trafia do zgłoszenia. To samo wybierasz przyciskiem w prawym górnym rogu. Widzisz to tylko ty.
- **Wygląd**: kolor, kształt, rozmiar, daltonizm, ikona i przypinanie do paska zadań. Co dokładnie jest dostępne, opisuje [wygląd w szczegółach](experte.md#wygląd-w-szczegółach).
- **Foldery**: mod, Stellaris, logi, zapisy i zabezpieczone stany Stellaris. ✓ znaczy znaleziono. Jeśli za „Foldery” stoi ⚠, któregoś nie znaleziono. Kliknięcie moda w lewym górnym rogu głównego okna od razu otwiera ten dział.
- **Komunikaty**: archiwum, tagi, **Używaj Discorda** i jak często narzędzie zagląda do repozytorium zgłoszeń.
- **Konserwacja**: **🔎 Sprawdź konfigurację** pokazuje znakami ✓ i ✗, czy wszystko działa, i mówi, czego brakuje. **🧹 Posprzątaj folder debug** wypisuje wszystkie foldery z tytułem, datą i rozmiarem. „⚠ sprawy już nie ma” znaczy, że nie istnieje już sprawa do tego folderu. Wybrane po pytaniu trafiają do Kosza. Otwarta sprawa i `fehler.log` zawsze zostają.
  **⬆ Sprawdź, czy jest nowa wersja …** jest tylko w paczce bez instalacji Pythona, w przeciwnym razie nową wersję pobiera Fork. Przed instalacją narzędzie zapisuje stary stan razem ze sprawami, sugestiami, planem testów i ustawieniami w folderze `_sicherung_…`. Obrazów i zapisów nie rusza. Przed kliknięciem **⬆ Zainstaluj i uruchom ponownie** okno pokazuje, co nowego.
  **Raz dziennie sprawdzaj, czy jest nowa wersja**: o to paczka pyta raz przy drugim uruchomieniu. Bez zgody nic nie idzie do internetu. Jeśli jest nowa wersja, zamiast numeru wersji stoi strzałka z nowym numerem, a kliknięcie otwiera to samo okno.
  **🧹 Posprzątaj stare kopie zapasowe** pokazuje foldery `_sicherung_…` z datą i rozmiarem. Wybrane po pytaniu trafiają do Kosza, najnowszy zawsze zostaje.
- **O programie A.R.G.U.S.**: wersja i zgłaszanie problemu.

### Język

**Język** jest w ⚙ Ustawienia, w dziale Ogólne. Niemiecki, angielski i fiński są kompletne. Jeśli w innym języku brakuje tekstu, widać go po angielsku. To, co przetłumaczyła AI, jest tam tak oznaczone. **✏ Zgłoś błędny tekst …** obok pomaga to poprawić: znajdź tekst, wpisz poprawny, skopiuj i samodzielnie wyślij na GitHub.

## 15. Tabele i okna

- Tabele: kliknięcie nagłówka sortuje, mały **▾** przy nim filtruje. Kliknięcie nagłówka prawym przyciskiem pokazuje kolumny i szerokości, kliknięcie wiersza prawym przyciskiem kopiowanie. Reszta w rozdziale [tabele w szczegółach](experte.md#tabele-w-szczegółach).
- Szukanie w tekstach: Ctrl + F w każdym polu tekstowym, np. w dopasowaniach. Enter skacze dalej, Shift + Enter wstecz, Esc zamyka. Zaznaczone słowo przejmowane jest od razu.
- Drugi monitor: wszystkie okna otwierają się znów tam, gdzie były ostatnio. **⧉** (po prawej obok kart „Dopasowania” … i nad podglądem zgłoszenia błędu) pokazuje tekst w osobnym oknie. Tekst aktualizuje się na bieżąco, a okno zostaje, gdy narzędzie jest zminimalizowane. Edytować go tam nie można.

### Co oznaczają kolory

Wszędzie ta sama zasada. Zawsze jest też słowo albo znak.

- Czerwony: zepsute albo nie da się tego cofnąć. Przyciski anulowania, odrzucania i usuwania są bordowe.
- Pomarańczowy: tu trzeba coś zrobić. Najważniejszy przycisk też jest pomarańczowy.
- Zielony: gotowe.
- Niebieski: można kliknąć albo wybrane.
- Szary: tylko informacja.

## 16. Dziennik i problemy z narzędziem

Na dole po prawej są **🗒** (dziennik), **🩺** (dziennik debugowania), **🛠 Zgłoś problem** i numer wersji. Wskaż symbol, aby zobaczyć jego nazwę:

- **Dziennik**: wszystkie komunikaty stanu od uruchomienia.
- **Dziennik debugowania**: co zostało kliknięte w narzędziu i co działa w tle, na żywo i tylko do odczytu. „Pokaż” wybiera rodzaj, np. sprawa, błędy są zawsze widoczne. Ctrl + F szuka, **📂 Otwórz folder** prowadzi do plików. Po przewinięciu w górę można spokojnie czytać. Oba okna pamiętają swoje miejsce i otwierają się przy następnym uruchomieniu, jeśli były otwarte przy zamykaniu. Wybór „Błąd” pokazuje tylko to, co w narzędziu poszło źle, ze szczegółami. Po błędzie czerwony przycisk prowadzi od razu tam.
- **🛠 Zgłoś problem** jest dla błędów w samym narzędziu, nie w modzie. Zawiera dawny raport o awarii. Przycisk jest też w **⚙ Ustawienia** i w dzienniku debugowania. Po błędzie w narzędziu na przycisku widać „⚠”. Jeśli zgłaszasz przez przeglądarkę, okno pyta potem, czy się udało, i opróżnia pola dopiero po twoim „tak”.
  - Wystarczy tytuł i trzy krótkie pola. Narzędzie samo dokłada: wersję, awarie i błędy programu, wynik „Sprawdź konfigurację”, kilka ustawień i ostatnie przyciski. Otwarta sprawa i obraz są dołączane tylko, jeśli tego chcesz.
  - Klucze, dane logowania, twoje imię, nazwę twojego komputera, pełne ścieżki i adresy z twojej sieci narzędzie usuwa. Na dole widać wszystko, co wychodzi, możesz to zmienić.
  - **📋 Kopiuj** i **💾 Zapisz …** służą do przekazania dalej, a **🌐 Zgłoś na GitHub …** tworzy publiczne zgłoszenie w repo narzędzia. Po zalogowaniu do GitHub idzie to bezpośrednio, a przedtem widzisz tytuł i tekst. Bez logowania otwiera się przeglądarka: tytuł już tam jest, a zgłoszenie wklejasz przez Ctrl + A i Ctrl + V. Nic nie jest wysyłane samo.
  - **🤖 Kopiuj stan dla AI …** opisuje tekstem, co narzędzie teraz pokazuje, dla AI, która ci pomaga. Najpierw go widzisz. Przypadków, wpisanego tekstu, kluczy i ścieżek w nim nie ma.
  - Po awarii narzędzie pyta o to przy następnym uruchomieniu. Dzieje się tak też, gdy Windows zakończy je przy zamykaniu systemu. Jeśli w ogóle się nie uruchamia, zgłoszenie leży jako `debug/startfehler.md`.

**📂 Debug** pod „Więcej” w obszarze „Przypadek” otwiera folder ze wszystkimi krokami bieżącej sprawy. Co w nim jest i co narzędzie zapisuje przy zawieszeniach i awariach, opisuje [część referencyjna dla ekspertów](experte.md#folder-debug).

## 17. Znane ograniczenia

Analiza zapisów patrzy tylko na twoje imperium i na planety, których ID podasz, a nie szczegółowo na floty czy imperia AI. Warunków z własnymi triggerami (zapytaniami) moda, np. `has_ancrel`, nie potrafi sprawdzić i mówi to.
