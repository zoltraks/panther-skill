---
code: pl
name: Polish
native-name: polski
---

# Styl i formatowanie dokumentów Markdown

## Przeznaczenie

Ten dokument definiuje styl tekstu oraz zasady formatowania dokumentów Markdown pisanych w języku polskim.

Obowiązuje w całej dokumentacji projektu, w tym w wytycznych, standardach, szablonach, notatkach i materiałach referencyjnych.

Jest przeznaczony dla narzędzi generujących treść oraz agentów AI, ale ma pozostać czytelny dla człowieka.

Zasady opisane poniżej stosują się również do samego tego dokumentu.

## Spis treści

| Sekcja                             | Wiersz | Zakres                                        |
|------------------------------------|--------|-----------------------------------------------|
| Struktura dokumentu                | 48     | Tytuł, cel i układ dokumentu                  |
| Nagłówki                           | 66     | Wielkość liter i kwalifikatory                |
| Numeracja sekcji                   | 98     | Zasady numerowania sekcji                     |
| Zasady spisu treści                | 110    | Kiedy dodawać spis treści                     |
| Akapity i zdania                   | 128    | Budowa akapitów i konstrukcja zdania          |
| Zawijanie wierszy                  | 172    | Wiersze logiczne i twarde łamania             |
| Listy                              | 196    | Punktory, numeracja i odstępy                 |
| Puste wiersze i odstępy            | 218    | Zasady odstępów                               |
| Bloki kodu                         | 232    | Ogrodzenia, znaczniki i kod liniowy           |
| Formatowanie w treści              | 246    | Cudzysłowy, pogrubienia i kursywa             |
| Średniki                           | 272    | Zakaz średników i zdań sklejonych przecinkiem |
| Znaki specjalne                    | 300    | Znaki ramek, emoji i znaki specjalne          |
| Słownictwo polskie                 | 318    | Preferowane terminy i kalki                   |
| Nazwy sekcji według typu dokumentu | 477    | Polskie nazwy sekcji i elementy typów         |
| Cechy dialektów                    | 861    | Numeracja rozdziałów i pseudo-nagłówki        |
| Tabele                             | 878    | Wyrównanie według źródła                      |
| Nazwy plików                       | 996    | Nazywanie nowych plików dokumentacji          |
| Przykład                           | 1008   | Przykład poprawny i niepoprawny               |
| Kontrola przed dostarczeniem       | 1042   | Kontrole językowe przed dostarczeniem         |
| Utrzymanie plików                  | 1052   | Kodowanie i złamania wierszy                  |
| Pytanie o aktualizację             | 1062   | Polskie brzmienie pytania o aktualizację      |
| Frazy aktywujące                   | 1068   | Polskie frazy i ich angielskie odpowiedniki   |

Korzystaj ze spisu, aby czytać sekcje istotne dla zadania, chyba że aktywna procedura wymaga całego pliku.

## Struktura dokumentu

Stosuj ten sam układ w każdym dokumencie.

- Tytuł H1 (`#`) na początku pliku, jeden na dokument, zwięzły i opisowy.
- Sekcja przeznaczenia lub celu, jeden akapit mówiący, co dokument obejmuje.
- Sekcje główne w poziomie H2 (`##`), podsekcje w poziomie H3 (`###`).

Sekcje **Informacje o dokumencie** oraz **Historia wersji** są opcjonalne.

Nie dodawaj tych sekcji do istniejącego dokumentu.

Nie dodawaj ich także w nowym dokumencie, o ile żądanie utworzenia dokumentu wyraźnie tego nie wymaga.

Jeśli dokument już je zawiera, aktualizuj je przy każdej zmianie treści.

Nie używaj nagłówków H4 i głębszych.

## Nagłówki

Nazwy sekcji i podsekcji pisz zwykłą wielką literą na początku, pozostałe wyrazy małą literą.

Nie stosuj angielskiego Stylu Tytułowego, w którym każdy wyraz zaczyna się wielką literą.

Nazwy własne, skróty i nazwy technologii zachowują swoją pisownię, na przykład "Formatowanie XML", "Integracja z Microsoft Fabric", "Warstwa gold w Lakehouse".

Utrzymuj krótkie nazwy sekcji.

Nie umieszczaj kwalifikatorów w nawiasach w nazwie sekcji.

Kwalifikatory w rodzaju "obowiązkowe" lub "nie powtarzać" umieszczaj w treści sekcji.

Nie kończ nagłówka znakiem interpunkcyjnym.

### Poprawnie

```markdown
## Zakres danych źródłowych

### Formatowanie XML
```

### Niepoprawnie

```markdown
## Zakres Danych Źródłowych

### Formatowanie XML (obowiązkowe):
```

## Numeracja sekcji

Domyślnie nie numeruj sekcji.

Brak numeracji upraszcza reorganizację dokumentu, ponieważ przeniesienie sekcji nie wymaga przenumerowania pozostałych.

Jeśli redagowany dokument już zawiera numerację sekcji, zachowaj ją i utrzymaj prawidłową kolejność numerów.

Po dodaniu, usunięciu lub przeniesieniu sekcji przenumeruj sekcje tak, aby numery były ciągłe i zgodne z kolejnością w dokumencie.

Numeracja podsekcji odzwierciedla numer sekcji nadrzędnej, na przykład `3.1.` w sekcji `3.`.

## Zasady spisu treści

Domyślnie nie dodawaj spisu treści.

Spis treści dodawaj tylko na żądanie i tylko wtedy, gdy sekcje dokumentu są numerowane.

Plik referencyjny dłuższy niż 300 wierszy może zawierać spis treści nawet bez numerowania sekcji.

Mapa nawigacji agenta w pliku reguł lub referencji pełni funkcję operacyjnych metadanych, a nie spisu treści dla czytelnika.

Może zawierać kotwice z numerami wierszy i zwięzłe warunki odczytu, gdy wymaga tego polityka nawigacji właścicielskiej umiejętności.

Umieszczaj go na początku dokumentu, bezpośrednio po opcjonalnej sekcji informacji o dokumencie i opcjonalnej sekcji historii wersji.

Jeśli tych sekcji nie ma, spis treści jest pierwszą sekcją po tytule H1.

Po zmianie struktury dokumentu zaktualizuj spis treści.

## Akapity i zdania

Pisz krótkie zdania.

Dla opisów technicznych stosuj jedno zdanie na akapit.

Taki układ pozostaje czytelny w edytorach tekstu, w terminalu i w wyniku porównania wersji.

Oddzielaj każde zdanie pustym wierszem.

Zdanie może zawierać kilka powiązanych części, jeśli wyrażają jedną myśl.

Nie upychaj niepowiązanych myśli w jednym długim akapicie.

### Konstrukcja zdania

Zdanie niesie jedną myśl i ma docelowo 15-25 wyrazów, z granicą około 35 wyrazów.

Dłuższą myśl rozbij na zdania albo przenieś do listy punktowanej.

Każde zdanie poza komórką tabeli ma jawnie wyrażone orzeczenie.

Wykonawcą czynności w zdaniu jest osoba lub narzędzie, nie plik, sekcja czy gałąź.

Stan repozytorium lub systemu opisuj stroną bierną albo rzeczownikiem czynności, na przykład "plik został usunięty" zamiast "plik usuwa".

Imiesłów przysłówkowy stosuj tylko wtedy, gdy jego podmiot jest tym samym podmiotem co zdanie główne.

Człon zdania otwierany imiesłowem przysłówkowym kończy się przecinkiem, na przykład "Wnosząc wkład, zgadzasz się".

W razie wątpliwości zastąp go konstrukcją "co" z czasownikiem albo rozdziel zdanie na dwa.

Człony wyliczenia zapisuj w tej samej formie gramatycznej, na przykład samych rzeczowników albo samych czasowników.

Wyliczenie dłuższe niż cztery człony lub zawierające zagnieżdżenie zapisuj jako listę punktowaną.

Łańcuch rzeczowników ograniczaj do trzech członów, a dłuższy rozwijaj czasownikiem lub przyimkiem.

Nie zostawiaj w zdaniu elipsy - każdy człon wymagany przez sens ma być zapisany wprost.

Korelatywne "to" otwierające zdanie podrzędne wymaga przecinka, na przykład "polega na tym, gdzie..." albo "sprowadza się do tego, że...".

Stan opisuj czasownikiem niedokonanym, na przykład "jest sformalizowany", a formę dokonaną "został" zachowaj dla dokonanych wyników i zdarzeń.

## Zawijanie wierszy

Nie zawijaj tekstu na sztywno na ustalonej szerokości kolumny.

Każde zdanie zajmuje jeden wiersz logiczny.

Zdanie może być długie, gdy myśl jest długa, edytor lub przeglądarka zawinie tekst przy wyświetlaniu.

Wstawiaj twarde złamanie wiersza tylko wtedy, gdy wymaga tego sama treść źródłowa, na przykład w bloku kodu lub w diagramie.

Dla istniejącego dokumentu jego własna konwencja zawijania ma pierwszeństwo przed tą regułą.

Wykryj, czy dokument zawija tekst przy stałej szerokości, czy utrzymuje wiersze logiczne, i zachowaj tę konwencję - zmieniaj ją tylko wtedy, gdy żądanie tego dotyczy.

Reguły repozytorium takie jak `STYLE.md` wymagający wierszy nie dłuższych niż 100 znaków ustalają konwencję dla nowych plików i rozstrzygają przypadki niejednoznaczne.

Użyj `scripts/reflow-prose.py --wrap --width N`, aby zastosować stałą szerokość, i `scripts/reflow-prose.py --unwrap`, aby połączyć zawinięte wiersze w wiersze logiczne.

Tryb zawijania tylko dzieli wiersze, tryb łączenia tylko je łączy, oba nie ruszają tabel, bloków kodu ani wciętych bloków kodu.

Układ tworzonego dokumentu wynika z `conventions/prose-layout.md` - ta podstawa opisuje konwencję `separated`, a parametry wejściowe `line-wrapping`, `sentence-spacing` i `wrap-width` mogą wybrać `flowing`, `bounded` albo `justified` przy tworzeniu.

Wykrywanie układu istniejącego dokumentu przebiega według `conventions/prose-layout.md` i nigdy nie zakłada domyślnej konwencji.

## Listy

Stosuj myślnik (`-`) dla punktów wypunktowania.

Domyślnie nie numeruj pozycji list.

Numerację stosuj dla kroków wykonywanych po kolei, gdy redagowany dokument już ją stosuje w danej liście albo gdy żądanie zmiany wyraźnie tego wymaga.

Jeśli lista jest numerowana, utrzymaj ciągłość numerów po dodaniu lub usunięciu pozycji.

Wstawiaj jeden pusty wiersz przed listą i jeden po liście.

Nie wstawiaj pustych wierszy między krótkimi pozycjami listy.

Wstawiaj pusty wiersz między pozycjami, gdy pozycje są długie lub zawierają kilka zdań.

Wstawiaj jeden pusty wiersz między pozycją nadrzędną a jej listą podrzędną.

Listę podrzędną wcinaj do poziomu pozycji nadrzędnej.

Listy zadań zapisuj w postaci `- [ ]` dla pozycji otwartej i `- [x]` dla pozycji wykonanej.

## Puste wiersze i odstępy

Stosuj jeden pusty wiersz między akapitami.

Stosuj jeden pusty wiersz przed listą i po liście.

Stosuj jeden pusty wiersz przed blokiem kodu i po bloku kodu.

Stosuj jeden pusty wiersz przed tabelą i po tabeli.

Nie zostawiaj kilku pustych wierszy jeden po drugim.

Nie zostawiaj znaków odstępu na końcu wiersza.

## Bloki kodu

Każdy blok kodu ogradzaj trzema znakami odwróconego apostrofu.

Podawaj znacznik języka tylko wtedy, gdy blok zawiera kod w języku programowania, znaczników lub danych.

Bloki ze zwykłym tekstem, promptami, wynikami konsoli lub standardowego wyjścia, drzewami katalogów, diagramami lub tabelami pozostawiaj bez znacznika - `text` i `txt` też są znacznikami, a dokument, który już ich używa konsekwentnie, zachowuje swoją konwencję.

Nie zostawiaj pustego wiersza jako pierwszego ani jako ostatniego wiersza wewnątrz bloku.

Utrzymuj bloki kodu zwięzłe i związane z opisywanym zagadnieniem.

Nazwy plików, katalogów, polecenia, nazwy kolumn i wartości zapisuj w kodzie liniowym, na przykład `docs/wytyczne`, `SELECT`, `Fact_Sales`.

## Formatowanie w treści

Do zwykłego tekstu używaj podstawowych znaków, bez ozdobnych odpowiedników.

Stosuj proste cudzysłowy ASCII (`"`) zamiast cudzysłowów typograficznych.

Stosuj prosty apostrof ASCII (`'`) zamiast apostrofu typograficznego.

Stosuj łącznik z odstępami (` - `) jako znak wtrącenia zamiast półpausy lub pausy.

Łącznik z odstępami służy do wtrąceń, wyliczeń i uzupełnień - nie łącz nim dwóch zdań samodzielnych.

Zdania samodzielne rozdzielaj kropką.

Znaki typograficzne (cudzysłów `"`...", półpauza, strzałka `->`) są dozwolone tylko wtedy, gdy wynikają z wyraźnego żądania, konwencji istniejącego dokumentu albo charakteru przekładu.

Gdy żadne z tych źródeł nie rozstrzyga konwencji, pozostań przy ASCII albo spytaj zamawiającego.

Jeśli redagowany dokument konsekwentnie stosuje inną konwencję, zachowaj konwencję tego dokumentu.

Definicje terminów zapisuj z użyciem pogrubienia w postaci **Termin**: definicja.

Kursywę stosuj oszczędnie.

Nie nadużywaj wyróżnień.

## Średniki

Nie używaj znaku średnika w tekście ciągłym.

Zdania samodzielne rozdzielaj kropką, dwukropkiem (gdy drugie zdanie objaśnia pierwsze) albo spójnikiem takim jak "więc", "natomiast" lub "ponieważ".

Nie łącz zdań samodzielnych samym przecinkiem - taka konstrukcja jest błędem składniowym.

Średnik jest dozwolony w wyliczeniu ze złożonymi członami, które same zawierają przecinki.

Zasada nie dotyczy bloków kodu, kodu liniowego ani ścieżek plików.

### Poprawnie

```markdown
Dane surowe trafiają do warstwy `bronze`. Warstwa `silver` zawiera dane oczyszczone.

Konfiguracja jest kompletna, więc wdrożenie może ruszyć.
```

### Niepoprawnie

```markdown
Dane surowe trafiają do warstwy `bronze`; warstwa `silver` zawiera dane oczyszczone.

Konfiguracja jest kompletna, wdrożenie może ruszyć.
```

## Znaki specjalne

Znaki rysowania ramek są dozwolone w blokach kodu, w diagramach i w schematach.

Nie zamieniaj znaków rysowania ramek na `+`, `-` ani na inne przybliżenia ASCII.

Nie używaj emoji, o ile nie zostało to wyraźnie zamówione.

Strzałkę w tekście ciągłym zapisuj słowem, na przykład "przechodzi w" albo "skutkuje", a sekwencję `->` zachowaj tylko tam, gdy dokument już jej konsekwentnie używa.

Przybliżenie `~` przed liczbą zamieniaj na "ok." albo "około".

Ukośnik między pojedynczymi wyrazami zapisuj bez odstępów, na przykład `i/lub`, a między frazami z odstępami.

Zapis dostępu do źródła prowadź w formie `[dostęp: RRRR-MM-DD]`.

Zasada sierotek - spacja niełamliwa po jednoliterowych spójnikach - obowiązuje przy eksporcie do PDF albo DOCX, w źródle Markdown pozostaje zaleceniem.

## Słownictwo polskie

Pisz poprawną polszczyzną i unikaj przypadkowych kalek z języka angielskiego.

Nie odmieniaj angielskich wyrazów polskimi końcówkami, gdy istnieje naturalny polski odpowiednik.

Poniższa tabela jest źródłem prawdy dla mechanicznej kontroli - `scripts/lint-polish.py` odczytuje z niej wzorce zabronione.

| Zamiast                                                                                                                                                                          | Używaj                                                         |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| ownerzy biznesowi                                                                                                                                                                | właściciele biznesowi                                          |
| dane skrapane                                                                                                                                                                    | dane skrapowane                                                |
| deployować                                                                                                                                                                       | wdrażać                                                        |
| requestować                                                                                                                                                                      | zgłaszać                                                       |
| update'ować                                                                                                                                                                      | aktualizować                                                   |
| fixować                                                                                                                                                                          | poprawiać                                                      |
| kastomizacja                                                                                                                                                                     | dostosowanie                                                   |
| performance                                                                                                                                                                      | wydajność                                                      |
| stakeholderzy                                                                                                                                                                    | interesariusze                                                 |
| status report                                                                                                                                                                    | raport o statusie                                              |
| meeting minutes                                                                                                                                                                  | protokół zebrania                                              |
| commitowany                                                                                                                                                                      | dodany do repozytorium                                         |
| niecommitowany                                                                                                                                                                   | nieobecny w repozytorium                                       |
| onboardowanie                                                                                                                                                                    | wdrażanie nowych osób                                          |
| multi-agentowy                                                                                                                                                                   | wieloagentowy                                                  |
| prozatorski                                                                                                                                                                      | opisowy                                                        |
| usankcjonować                                                                                                                                                                    | sankcjonować / formalizować                                    |
| dostawczone                                                                                                                                                                      | dostarczone                                                    |
| cykl wydawniczy                                                                                                                                                                  | cykl wydaniowy                                                 |
| bramka wydawnicza                                                                                                                                                                | bramka wydaniowa                                               |
| siostrzana gałąź                                                                                                                                                                 | pozostała gałąź                                                |
| wielorazowy                                                                                                                                                                      | wielokrotnego użytku                                           |
| linkowany                                                                                                                                                                        | powiązany odnośnikami                                          |
| progresywne ujawnianie                                                                                                                                                           | stopniowe ujawnianie                                           |
| plus (jako spójnik)                                                                                                                                                              | oraz / wraz z                                                  |
| per pozycja                                                                                                                                                                      | dla każdej pozycji                                             |
| per endpoint                                                                                                                                                                     | dla każdego endpointu                                          |
| per adres                                                                                                                                                                        | dla każdego adresu                                             |
| pod (katalogiem)                                                                                                                                                                 | w katalogu                                                     |
| chudy (plik, dokument) / chuda / chude / chudym / chudą / chudego / chudej / chudemu / chudych                                                                                   | mały / drobny                                                  |
| najcięższy (dokument)                                                                                                                                                            | najbardziej rozbudowany                                        |
| najlżejszy                                                                                                                                                                       | najbardziej zwięzły                                            |
| deweloper / dewelopera / deweloperze / deweloperem / deweloperów / deweloperze                                                                                                   | programista /                                                  |
| deweloperski / deweloperska / deweloperskie / deweloperską / deweloperskiej / deweloperskich / deweloperskiego / deweloperskim / deweloperskimi / deweloperscy                   | programistyczny /                                              |
| niesie / niosą / niesione / niesiony / niesiona / niesiono / niósł                                                                                                               | zawiera / obejmuje                                             |
| dotyka                                                                                                                                                                           | zmienia / obejmuje                                             |
| zakotwiczone w                                                                                                                                                                   | oparte na                                                      |
| wskaźnik (odnośnik)                                                                                                                                                              | odnośnik / odwołanie                                           |
| wyposażenie agentowe                                                                                                                                                             | konfiguracja narzędzi AI                                       |
| zyskuje                                                                                                                                                                          | otrzymuje                                                      |
| właściciel (dokumentu)                                                                                                                                                           | dokument nadrzędny                                             |
| mieszkają / żyje                                                                                                                                                                 | znajdują się / jest zachowana                                  |
| lustro                                                                                                                                                                           | kopia struktury                                                |
| ładunek / ładunki / ładunku / ładunka / ładunkiem / ładunków / ładunkami                                                                                                         | zawartość zmiany / zakres zmian                                |
| rekord zmiany                                                                                                                                                                    | zapis / wpis                                                   |
| zaadresować                                                                                                                                                                      | uwzględnić / usunąć                                            |
| konsumowana                                                                                                                                                                      | obsługiwana / wykorzystywana                                   |
| rekursują                                                                                                                                                                        | są rozwijane rekurencyjnie                                     |
| celują w                                                                                                                                                                         | przyjmują jako cel / zalecają                                  |
| kosztuje kontekst                                                                                                                                                                | zajmuje miejsce w oknie kontekstu                              |
| przypięty (do trybu) / przypięta / przypięte / przypięciem / przypięcia / przypiąć / przypinanie / przypinają / przypinany                                                       | ograniczony do trybu                                           |
| rozdzielczy (rzeczownik)                                                                                                                                                         | plik kierujący                                                 |
| zestaw zarządzania                                                                                                                                                               | zestaw dokumentów regulujących                                 |
| autorytatywny                                                                                                                                                                    | wiążący / nadrzędny                                            |
| skonsultowano                                                                                                                                                                    | sprawdzono / przejrzano                                        |
| triaż                                                                                                                                                                            | przegląd i klasyfikacja                                        |
| dryf                                                                                                                                                                             | narastająca rozbieżność / odchylenie                           |
| parzystość (parity)                                                                                                                                                              | zgodność / równoważność                                        |
| baseline                                                                                                                                                                         | wartość bazowa / zbiór bazowy                                  |
| zmaterializowane ryzyko                                                                                                                                                          | ryzyko się zrealizowało                                        |
| re-audyt                                                                                                                                                                         | ponowny audyt / ponowny względem, gdy podmiotem jest już audyt |
| kontrola wykonawcza                                                                                                                                                              | kontrola dynamiczna                                            |
| strażnik (guard)                                                                                                                                                                 | mechanizm ochronny                                             |
| jednorazowa instancja                                                                                                                                                            | tymczasowa instancja                                           |
| dyspozycja (rozstrzygnięcie ustalenia)                                                                                                                                           | postanowienie                                                  |
| remediacja                                                                                                                                                                       | naprawa / plan naprawczy                                       |
| ocena zdrowia                                                                                                                                                                    | ocena stanu                                                    |
| findingi / findingów                                                                                                                                                             | ustalenia / ustaleń                                            |
| pewność siebie (o ocenie)                                                                                                                                                        | pewność oceny                                                  |
| zastany                                                                                                                                                                          | istniejący wcześniej / odziedziczony                           |
| pre-existing / preexisting                                                                                                                                                       | zastany / istniejący wcześniej                                 |
| placeholder sekretu                                                                                                                                                              | wartość zastępcza sekretu                                      |
| realna baza                                                                                                                                                                      | rzeczywista baza danych                                        |
| serwujący                                                                                                                                                                        | udostępniający                                                 |
| brama (quality gate) / bramę / bramie / bramy / bramom / bramami / bramach / bramą / bramkujące / bramkowanie / bramka / bramki / bramkę / bramką / bramkami / bramek / bramkach | kontrola blokująca / warunek jakości                           |
| bramy raportowe                                                                                                                                                                  | kontrole nieblokujące                                          |
| powierzchnia kodu                                                                                                                                                                | zakres kodu                                                    |
| delta kodowa                                                                                                                                                                     | zakres zmian w kodzie                                          |
| diff (rzeczownik)                                                                                                                                                                | zestaw zmian (diff)                                            |
| zaadaptowany / zaadaptowana / zaadaptowane                                                                                                                                       | dostosowany                                                    |
| audytowalny / audytowalna / audytowalne                                                                                                                                          | audytowy                                                       |
| wykonaniowy / wykonaniowa / wykonaniowe                                                                                                                                          | dynamiczny / wykonawczy                                        |
| podbicie                                                                                                                                                                         | inkrementacja                                                  |
| trasa (routing)                                                                                                                                                                  | routing                                                        |
| narzędziowy (tool-driven) / narzędziowa / narzędziowe                                                                                                                            | przez narzędzia / obsługiwane                                  |
| ustalenia robocze / ustalenie robocze / ustaleń roboczych                                                                                                                        | uzgodnienia robocze                                            |
| baza scalenia / bazę scalenia                                                                                                                                                    | wspólny przodek (merge base)                                   |
| mechanizm wytwarzania                                                                                                                                                            | proces wytwarzania                                             |
| mechanizm procesowy                                                                                                                                                              | proces                                                         |
| miejsce zdefiniowania / miejsca zdefiniowania / miejscu zdefiniowania / miejsc zdefiniowania / miejscem zdefiniowania / miejscami zdefiniowania                                  | dokument nadrzędny / wskazane źródło                           |
| dokumenty regulujące                                                                                                                                                             | dokumenty określające obowiązujące zasady                      |
| odchudzony (plik, dokument)                                                                                                                                                      | pomniejszony                                                   |
| zaspokaja rolę / zaspokoić rolę                                                                                                                                                  | pełni rolę / spełnia wymagania roli                            |
| wtóruje                                                                                                                                                                          | powtarza                                                       |
| rządzi (reguły)                                                                                                                                                                  | obowiązuje w                                                   |
| goły odnośnik                                                                                                                                                                    | sam odnośnik                                                   |
| postać zagęszczona                                                                                                                                                               | postać skrócona                                                |
| wolne wejście / wolny tekst                                                                                                                                                      | odpowiedź w dowolnej formie tekstowej                          |
| pusta selekcja                                                                                                                                                                   | brak wybranych opcji                                           |
| kontrole przechodzą                                                                                                                                                              | kontrole kończą się pomyślnie                                  |
| człowiek w pętli                                                                                                                                                                 | tryb z udziałem człowieka                                      |
| maintainer / maintainerzy                                                                                                                                                        | opiekun projektu                                               |
| końcowy kandydat                                                                                                                                                                 | końcowy etap                                                   |
| kandydat rozpoznania / kandydaci rozpoznania                                                                                                                                     | kandydat do sprawdzenia / kandydaci do sprawdzenia             |
| nie mycie                                                                                                                                                                        | niemycie                                                       |
| nie używanie                                                                                                                                                                     | nieużywanie                                                    |
| nie noszenie                                                                                                                                                                     | nienoszenie                                                    |
| nie zgłoszenie                                                                                                                                                                   | niezgłoszenie                                                  |
| szkolenie odnowieniowe                                                                                                                                                           | szkolenie odświeżające                                         |
| ważność (wypadku, zdarzenia)                                                                                                                                                     | powaga / nasilenie                                             |
| kompromitować (bezpieczeństwa, integralności)                                                                                                                                    | naruszać / osłabiać                                            |
| ucieczka (substancji, gazu)                                                                                                                                                      | uwolnienie / wyciek                                            |
| dostać winę                                                                                                                                                                      | zostać obwinionym / ponieść winę                               |

Wpis `pod` w tabeli dotyczy wyłącznie kalki opisu miejsca - `pod katalogiem` zamiast `w katalogu` - a stałe zwroty takie jak `pod kątem`, `pod względem` czy `pod opieką` są poprawne i nie podlegają zastąpieniu.

Zaprzeczenie `nie` przed rzeczownikiem odczasownikowym zapisuje się łącznie - `niemycie`, `niezgłoszenie`, `nieużywanie` - bo rozdzielny zapis jest błędem ortograficznym.

Ustalone nazwy własne, nazwy produktów i nazwy elementów architektury zachowuj w formie oryginalnej, na przykład Microsoft Fabric, Lakehouse, Warehouse, Power BI, workspace.

Nazwy techniczne pochodzące z systemu źródłowego zapisuj dokładnie tak, jak występują w systemie.

Stałe etykiety definiowane przez szablon albo kontrakt dokumentu - wartości decyzji, statusy, nazwy opcji zapisane wielkimi literami - zachowuj w formie oryginalnej i nie tłumacz ich nawet pod presją wyników lintu.
`lint-polish.py` traktuje token zapisany wyłącznie wielkimi literami jako taką etykietę i nie zgłasza w nim kalki.

Nazwy produktów i narzędzi zachowują oficjalną pisownię i odmieniają się normalnie, na przykład Git, SemVer, "plików Dockera".

Nazw plików, katalogów i poleceń nie odmieniaj - poprzedzaj je rzeczownikiem rodzajowym, na przykład "plik `AGENTS.md`", "katalog `.agents/`" albo "system GitLab".

Skróty rozwijaj przy pierwszym użyciu i wpisuj do słownika dokumentu, na przykład "żądanie scalenia (merge request, MR)".

Nie skracaj wyrazu "wierszy" do "w.".

Jedno pojęcie opisuj jedną nazwą w całym dokumencie.

Elementy policzalne nazywaj rzeczownikami policzalnymi, na przykład "wpisy .gitignore" - zodrębniała forma jak "ignorowanie" nazywa mechanizm, nie pozycję.

Przy wyborze nazwy kolejność to: ustalony termin polski, utrwalony termin angielski w formie nieodmienianej z polskim opisem przy pierwszym użyciu, na końcu opis polski.

Cytat obcojęzyczny podawaj dosłownie w cudzysłowie z polskim omówieniem obok, bez wplatania go w polską składnię zdania.

Własne tłumaczenie cudzego tekstu oznacz jako tłumaczenie albo podaj parafrazą bez cudzysłowu.

Zwroty do czytelnika pisz małą literą - "cię", "tobie", "twój" - albo pomiń zaimki, i nigdy nie mieszaj "Cię" z "cię" w jednym dokumencie.

W instrukcjach stosuj konsekwentnie tryb rozkazujący - "przeczytaj", "utwórz", "sprawdź" - a w opisach zdania oznajmujące, bez przechodzenia między bezokolicznikiem, rozkazem i konstrukcją bezosobową.

W nagłówkach przykładów stosuj polskie nazwy sekcji, na przykład "Przykład zawartości", "Poprawnie" oraz "Niepoprawnie".

## Nazwy sekcji według typu dokumentu

Nazwy polskich sekcji deklaruje wyłącznie ta sekcja.

Pliki w `types/` wymieniają tylko nazwy angielskie.

Dobieraj polską nazwę sekcji według typu dokumentu z poniższej tabeli.

| Typ dokumentu            | Sekcja angielska                   | Sekcja polska                          |
|--------------------------|------------------------------------|----------------------------------------|
| agent-instruction        | Purpose                            | Przeznaczenie                          |
| agent-instruction        | Audiences                          | Odbiorcy                               |
| agent-instruction        | Use Cases                          | Przypadki użycia                       |
| agent-instruction        | Decision Points                    | Punkty decyzyjne                       |
| agent-instruction        | Procedures                         | Procedury                              |
| agent-instruction        | Validation                         | Weryfikacja                            |
| agent-instruction        | Example Content                    | Przykład zawartości                    |
| agent-instruction        | Best Practices                     | Dobre praktyki                         |
| agent-instruction        | References                         | Referencje                             |
| article-text             | Introduction                       | Wprowadzenie                           |
| article-text             | Summary                            | Podsumowanie                           |
| article-text             | Further Reading                    | Dalsza lektura                         |
| article-text             | References                         | Referencje                             |
| change-request           | Document Information               | Informacje o dokumencie                |
| change-request           | Summary                            | Podsumowanie                           |
| change-request           | Description                        | Opis                                   |
| change-request           | Justification                      | Uzasadnienie                           |
| change-request           | Impact                             | Wpływ                                  |
| change-request           | Alternatives                       | Alternatywy                            |
| change-request           | Approval                           | Zatwierdzenie                          |
| changelog-file           | Changes                            | Zmiany                                 |
| changelog-file           | Version                            | Wersja                                 |
| changelog-file           | Added                              | Dodane                                 |
| changelog-file           | Improved                           | Ulepszone                              |
| changelog-file           | Fixed                              | Naprawione                             |
| changelog-file           | Removed                            | Usunięte                               |
| contributing-file        | Purpose                            | Przeznaczenie                          |
| contributing-file        | Ways To Contribute                 | Sposoby współpracy                     |
| contributing-file        | Reporting Issues                   | Zgłaszanie problemów                   |
| contributing-file        | Development Setup                  | Konfiguracja środowiska                |
| contributing-file        | Pull Requests                      | Pull requesty                          |
| contributing-file        | AI-Assisted Contributions          | Wkład wspomagany AI                    |
| contributing-file        | License                            | Licencja                               |
| contributing-file        | Code Of Conduct                    | Kodeks postępowania                    |
| contributing-file        | Getting Help                       | Uzyskiwanie pomocy                     |
| daily-plan               | Priorities                         | Priorytety                             |
| daily-plan               | Schedule                           | Harmonogram                            |
| daily-plan               | Tasks                              | Zadania                                |
| daily-plan               | Notes                              | Notatki                                |
| daily-plan               | Carry Over                         | Przeniesione                           |
| daily-plan               | Document Information               | Informacje o dokumencie                |
| daily-plan               | Version History                    | Historia wersji                        |
| daily-plan               | Contents                           | Spis treści                            |
| decision-record          | Status                             | Stan                                   |
| decision-record          | Context and Problem Statement      | Kontekst i opis problemu               |
| decision-record          | Decision Drivers                   | Czynniki decyzyjne                     |
| decision-record          | Considered Options                 | Rozważane opcje                        |
| decision-record          | Decision Outcome                   | Wynik decyzji                          |
| decision-record          | Consequences                       | Konsekwencje                           |
| decision-record          | Positive Consequences              | Konsekwencje pozytywne                 |
| decision-record          | Negative Consequences              | Konsekwencje negatywne                 |
| decision-record          | Pros and Cons of the Options       | Zalety i wady opcji                    |
| decision-record          | Links                              | Linki                                  |
| decision-record          | Supersedes                         | Zastępuje                              |
| engineering-standard     | Purpose                            | Przeznaczenie                          |
| engineering-standard     | Scope                              | Zakres                                 |
| engineering-standard     | How To Use This Standard           | Sposób użycia normy                    |
| engineering-standard     | Order Of Operations                | Kolejność działań                      |
| engineering-standard     | Precedence                         | Pierwszeństwo                          |
| engineering-standard     | Non-Negotiable Rules               | Zasady nienegocjowalne                 |
| engineering-standard     | Agent Intake Protocol              | Protokół startowy agenta               |
| engineering-standard     | Detection First                    | Najpierw wykrywanie                    |
| engineering-standard     | Existing Project                   | Istniejący projekt                     |
| engineering-standard     | New Project                        | Nowy projekt                           |
| engineering-standard     | Documentation                      | Dokumentacja                           |
| engineering-standard     | Language Version                   | Wersja języka                          |
| engineering-standard     | Core Technologies                  | Technologie podstawowe                 |
| engineering-standard     | Project Structure                  | Struktura projektu                     |
| engineering-standard     | Naming Conventions                 | Konwencje nazewnicze                   |
| engineering-standard     | Code Conventions                   | Konwencje kodowe                       |
| engineering-standard     | Formatting and Linting             | Formatowanie i lintowanie              |
| engineering-standard     | Testing                            | Testowanie                             |
| engineering-standard     | Build                              | Budowanie                              |
| engineering-standard     | Dependencies                       | Zależności                             |
| engineering-standard     | Security                           | Bezpieczeństwo                         |
| engineering-standard     | Observability                      | Obserwowalność                         |
| engineering-standard     | Logging                            | Logowanie                              |
| engineering-standard     | Comments                           | Komentarze                             |
| engineering-standard     | Error Handling                     | Obsługa błędów                         |
| engineering-standard     | Verification                       | Weryfikacja                            |
| engineering-standard     | Definition of Done                 | Definicja ukończenia                   |
| engineering-standard     | Correctness                        | Poprawność                             |
| engineering-standard     | Structure                          | Struktura                              |
| engineering-standard     | Quality                            | Jakość                                 |
| engineering-standard     | Hygiene                            | Higiena                                |
| engineering-standard     | General Principles                 | Zasady ogólne                          |
| engineering-standard     | Sources                            | Źródła                                 |
| format-specification     | Document Information               | Informacje o dokumencie                |
| format-specification     | Version History                    | Historia wersji                        |
| format-specification     | Quick Overview                     | Krótki przegląd                        |
| format-specification     | Design Principles                  | Zasady projektowe                      |
| format-specification     | Structure                          | Struktura                              |
| format-specification     | Implementation Notes               | Uwagi implementacyjne                  |
| management-plan          | Purpose                            | Przeznaczenie                          |
| management-plan          | Methodology                        | Metodyka                               |
| management-plan          | Methodology and Approach           | Metodyka i podejście                   |
| management-plan          | Roles and Responsibilities         | Role i odpowiedzialności               |
| management-plan          | Thresholds and Tolerances          | Progi i tolerancje                     |
| management-plan          | Cadence                            | Częstotliwość przeglądów               |
| management-plan          | Process                            | Proces                                 |
| management-plan          | Cadence and Process                | Częstotliwość przeglądów i proces      |
| management-plan          | Tools                              | Narzędzia                              |
| management-plan          | Reporting                          | Raportowanie                           |
| management-plan          | Related Plans                      | Plany powiązane                        |
| management-plan          | Related Registers                  | Powiązane rejestry                     |
| management-plan          | Related Plans and Registers        | Plany i rejestry powiązane             |
| management-plan          | Change Control                     | Kontrola zmian                         |
| management-plan          | Master Plan                        | Plan główny                            |
| meeting-minutes          | Meeting Details                    | Dane zebrania                          |
| meeting-minutes          | Attendees                          | Obecni                                 |
| meeting-minutes          | Absentees                          | Nieobecni                              |
| meeting-minutes          | Agenda                             | Porządek obrad                         |
| meeting-minutes          | Discussion                         | Dyskusja                               |
| meeting-minutes          | Decisions                          | Decyzje                                |
| meeting-minutes          | Action Items                       | Elementy działania                     |
| meeting-minutes          | Open Questions                     | Otwarte pytania                        |
| meeting-minutes          | Next Meeting                       | Następne zebranie                      |
| meeting-minutes          | Facilitator                        | Prowadzący                             |
| meeting-minutes          | Minute Taker                       | Protokolant                            |
| meeting-minutes          | Due Date                           | Termin                                 |
| meeting-minutes          | Owner                              | Właściciel                             |
| message-document         | Background                         | Tło                                    |
| message-document         | Details                            | Szczegóły                              |
| message-document         | Action Required                    | Wymagane działanie                     |
| message-document         | Next Steps                         | Następne kroki                         |
| message-document         | Contact                            | Kontakt                                |
| message-document         | Document Information               | Informacje o dokumencie                |
| message-document         | Version History                    | Historia wersji                        |
| message-document         | Contents                           | Spis treści                            |
| project-charter          | Purpose and Justification          | Cel i uzasadnienie                     |
| project-charter          | Measurable Objectives              | Mierzalne cele                         |
| project-charter          | Success Criteria                   | Kryteria sukcesu                       |
| project-charter          | High-Level Requirements            | Wymagania ogólne                       |
| project-charter          | Scope Boundaries                   | Granice zakresu                        |
| project-charter          | In Scope                           | W zakresie                             |
| project-charter          | Out of Scope                       | Poza zakresem                          |
| project-charter          | Deliverables and Milestones        | Rezultaty i kamienie milowe            |
| project-charter          | Deliverables                       | Rezultaty                              |
| project-charter          | Milestones                         | Kamienie milowe                        |
| project-charter          | High-Level Budget                  | Budżet                                 |
| project-charter          | Key Stakeholders                   | Kluczowi interesariusze                |
| project-charter          | Project Manager Role and Authority | Rola i uprawnienia kierownika projektu |
| project-charter          | Assumptions and Constraints        | Założenia i ograniczenia               |
| project-charter          | High-Level Risks                   | Ryzyka ogólne                          |
| project-charter          | Exit Criteria                      | Kryteria zakończenia                   |
| project-charter          | Approval                           | Zatwierdzenie                          |
| project-document         | Document Purpose                   | Cel dokumentu                          |
| project-document         | Document Navigation                | Nawigacja dokumentu                    |
| project-document         | Glossary                           | Słownik pojęć                          |
| project-document         | Abbreviations                      | Skróty                                 |
| project-document         | Vision                             | Wizja                                  |
| project-document         | Goals                              | Cele                                   |
| project-document         | Non-Goals                          | Cele wykluczone                        |
| project-document         | Quality Requirements               | Wymagania jakościowe                   |
| project-document         | System Architecture                | Architektura systemu                   |
| project-document         | Component Diagram                  | Diagram komponentów                    |
| project-document         | Functional Requirements            | Wymagania funkcjonalne                 |
| project-document         | Non-Functional Requirements        | Wymagania niefunkcjonalne              |
| project-document         | Use Cases                          | Przypadki użycia                       |
| project-document         | Design Decisions                   | Decyzje architektoniczne               |
| project-document         | Implementation Phases              | Fazy realizacji                        |
| project-document         | Testing Strategy                   | Strategia testowania                   |
| project-document         | Naming Conventions                 | Konwencje nazewnicze                   |
| project-document         | Version Control                    | Kontrola wersji                        |
| project-document         | Documentation                      | Dokumentacja                           |
| proposal-document        | Status                             | Stan                                   |
| proposal-document        | Summary                            | Podsumowanie                           |
| proposal-document        | Background                         | Tło                                    |
| proposal-document        | Background and Context             | Tło i kontekst                         |
| proposal-document        | Proposal                           | Propozycja                             |
| proposal-document        | Alternatives Considered            | Rozważane alternatywy                  |
| proposal-document        | Risks and Mitigations              | Ryzyka i środki zaradcze               |
| proposal-document        | Open Questions                     | Otwarte pytania                        |
| proposal-document        | Decision                           | Decyzja                                |
| proposal-document        | Reviewers                          | Recenzenci                             |
| procedure-manual         | Purpose                            | Przeznaczenie                          |
| procedure-manual         | Audiences                          | Odbiorcy                               |
| procedure-manual         | Operating Modes                    | Tryby działania                        |
| procedure-manual         | Decision Points                    | Punkty decyzyjne                       |
| procedure-manual         | Roles and Locations                | Role i lokalizacje                     |
| procedure-manual         | Procedures                         | Procedury                              |
| procedure-manual         | Validation                         | Weryfikacja                            |
| procedure-manual         | Examples                           | Przykłady                              |
| procedure-manual         | Template Library                   | Biblioteka szablonów                   |
| procedure-manual         | Appendix                           | Dodatek                                |
| readme-application       | Contents                           | Spis treści                            |
| readme-application       | Overview                           | Przegląd                               |
| readme-application       | Download                           | Pobieranie                             |
| readme-application       | Installation                       | Instalacja                             |
| readme-application       | Project Status                     | Status projektu                        |
| readme-application       | Technical Stack                    | Stos technologiczny                    |
| readme-application       | Features                           | Funkcje                                |
| readme-application       | Quick Start                        | Szybki start                           |
| readme-application       | Usage                              | Użycie                                 |
| readme-application       | Configuration                      | Konfiguracja                           |
| readme-application       | Repository Structure               | Struktura repozytorium                 |
| readme-application       | Documentation                      | Dokumentacja                           |
| readme-application       | Changelog                          | Dziennik zmian                         |
| readme-application       | License                            | Licencja                               |
| readme-application       | Credits                            | Autorzy                                |
| readme-cli               | Overview                           | Przegląd                               |
| readme-cli               | Install                            | Instalacja                             |
| readme-cli               | Commands                           | Polecenia                              |
| readme-cli               | Options                            | Opcje                                  |
| readme-cli               | Examples                           | Przykłady                              |
| readme-cli               | Configuration                      | Konfiguracja                           |
| readme-cli               | License                            | Licencja                               |
| readme-collection        | Overview                           | Przegląd                               |
| readme-collection        | About This Repository              | O tym repozytorium                     |
| readme-collection        | Contents                           | Spis treści                            |
| readme-collection        | Usage                              | Użycie                                 |
| readme-collection        | Notices                            | Uwagi                                  |
| readme-collection        | License                            | Licencja                               |
| readme-collection        | Credits                            | Autorzy                                |
| readme-docs              | Overview                           | Przegląd                               |
| readme-docs              | Documentation                      | Dokumentacja                           |
| readme-docs              | Project Guidelines                 | Zasady projektu                        |
| readme-docs              | Repository Layout                  | Struktura repozytorium                 |
| readme-docs              | License                            | Licencja                               |
| readme-general           | Contents                           | Spis treści                            |
| readme-general           | Overview                           | Przegląd                               |
| readme-general           | Installation                       | Instalacja                             |
| readme-general           | Usage                              | Użycie                                 |
| readme-general           | Project Layout                     | Struktura projektu                     |
| readme-general           | Documentation                      | Dokumentacja                           |
| readme-general           | License                            | Licencja                               |
| readme-general           | Credits                            | Autorzy                                |
| readme-library           | Install                            | Instalacja                             |
| readme-library           | Usage                              | Użycie                                 |
| readme-library           | API Reference                      | Dokumentacja API                       |
| readme-library           | Configuration                      | Konfiguracja                           |
| readme-library           | Contributing                       | Współpraca                             |
| readme-library           | License                            | Licencja                               |
| readme-skill             | Contents                           | Spis treści                            |
| readme-skill             | Overview                           | Przegląd                               |
| readme-skill             | What The Skill Does                | Możliwości                             |
| readme-skill             | Installation                       | Instalacja                             |
| readme-skill             | Agent Environments                 | Środowiska agentów                     |
| readme-skill             | Usage                              | Użycie                                 |
| readme-skill             | Example Prompts                    | Przykładowe polecenia                  |
| readme-skill             | What's Inside                      | Zawartość                              |
| readme-skill             | Verification                       | Weryfikacja                            |
| readme-skill             | License                            | Licencja                               |
| readme-skill             | Credits                            | Autorzy                                |
| register-log             | Purpose                            | Przeznaczenie                          |
| register-log             | Scoring Definitions                | Definicje skali                        |
| register-log             | Notes                              | Uwagi                                  |
| register-log             | Register                           | Rejestr                                |
| register-log             | Probability                        | Prawdopodobieństwo                     |
| register-log             | Impact                             | Skutek                                 |
| register-log             | Score                              | Wynik                                  |
| register-log             | Response Strategy                  | Strategia reagowania                   |
| register-log             | Owner                              | Właściciel                             |
| register-log             | Status                             | Stan                                   |
| register-log             | Review Date                        | Data przeglądu                         |
| register-log             | Raised Date                        | Data zgłoszenia                        |
| register-log             | Due Date                           | Termin                                 |
| register-log             | Resolution                         | Rozwiązanie                            |
| register-log             | Priority                           | Priorytet                              |
| register-log             | Description                        | Opis                                   |
| register-log             | Category                           | Kategoria                              |
| register-log             | Assumption                         | Założenie                              |
| register-log             | Constraint                         | Ograniczenie                           |
| register-log             | Validated By                       | Zweryfikowane przez                    |
| register-log             | Submitted By                       | Zgłoszone przez                        |
| register-log             | Decision                           | Decyzja                                |
| register-log             | Authority                          | Organ decyzyjny                        |
| register-log             | Recommendation                     | Rekomendacja                           |
| rules-document           | Purpose                            | Przeznaczenie                          |
| rules-document           | Sources Of Truth                   | Źródła prawdy                          |
| rules-document           | Scope                              | Zakres                                 |
| rules-document           | General Rules                      | Zasady ogólne                          |
| rules-document           | Exceptions                         | Wyjątki                                |
| rules-document           | Correct                            | Poprawnie                              |
| rules-document           | Incorrect                          | Niepoprawnie                           |
| rules-document           | Example Content                    | Przykład zawartości                    |
| rules-document           | File Maintenance                   | Utrzymanie plików                      |
| rules-document           | Verification                       | Weryfikacja                            |
| status-report            | Reporting Period                   | Okres raportowania                     |
| status-report            | Overall Status                     | Status ogólny                          |
| status-report            | Status by Area                     | Status według obszaru                  |
| status-report            | Schedule                           | Harmonogram                            |
| status-report            | Budget                             | Budżet                                 |
| status-report            | Scope                              | Zakres                                 |
| status-report            | Risk                               | Ryzyko                                 |
| status-report            | Summary                            | Podsumowanie                           |
| status-report            | Accomplishments                    | Osiągnięcia                            |
| status-report            | Milestones                         | Kamienie milowe                        |
| status-report            | Metrics                            | Mierniki                               |
| status-report            | Top Risks and Issues               | Najważniejsze ryzyka i problemy        |
| status-report            | Planned Next Period                | Plan na kolejny okres                  |
| status-report            | Decisions Needed                   | Wymagane decyzje                       |
| summary-document         | Purpose                            | Przeznaczenie                          |
| summary-document         | Abstract                           | Streszczenie                           |
| summary-document         | Summary                            | Podsumowanie                           |
| summary-document         | Detailed Abstract                  | Streszczenie szczegółowe               |
| summary-document         | Omitted Material                   | Pominięty materiał                     |
| supplement-document      | Purpose                            | Przeznaczenie                          |
| supplement-document      | Continuation Scope                 | Zakres kontynuacji                     |
| supplement-document      | Extended Content                   | Rozszerzona treść                      |
| supplement-document      | Continued Entries                  | Kontynuowane pozycje                   |
| supplement-document      | Updated Conclusions                | Zaktualizowane wnioski                 |
| technical-document       | Purpose                            | Przeznaczenie                          |
| technical-document       | Overview                           | Przegląd                               |
| technical-document       | Prerequisites                      | Wymagania wstępne                      |
| technical-document       | Configuration                      | Konfiguracja                           |
| technical-document       | Usage                              | Użycie                                 |
| technical-document       | Examples                           | Przykłady                              |
| technical-document       | Troubleshooting                    | Rozwiązywanie problemów                |
| technical-document       | Limitations                        | Ograniczenia                           |
| technical-document       | References                         | Referencje                             |
| work-breakdown-structure | Structure                          | Struktura                              |
| work-breakdown-structure | Work Packages                      | Pakiety robocze                        |
| work-breakdown-structure | WBS Dictionary                     | Słownik SPP                            |
| work-breakdown-structure | Acceptance Criteria                | Kryteria akceptacji                    |
| work-breakdown-structure | Owner                              | Właściciel                             |
| work-breakdown-structure | Estimate                           | Szacunek                               |
| work-breakdown-structure | Dependencies                       | Zależności                             |
| work-breakdown-structure | RACI Matrix                        | Macierz RACI                           |
| work-breakdown-structure | Baseline                           | Baza                                   |
| tutorial                 | Learning Goal                      | Cel nauki                              |
| tutorial                 | Prerequisites                      | Wymagania wstępne                      |
| tutorial                 | Steps                              | Kroki                                  |
| tutorial                 | Outcome                            | Rezultat                               |
| tutorial                 | Summary                            | Podsumowanie                           |
| tutorial                 | Next Steps                         | Następne kroki                         |
| tutorial                 | Further Reading                    | Dalsza lektura                         |
| tutorial                 | Alternatives                       | Alternatywy                            |
| tutorial                 | Troubleshooting                    | Rozwiązywanie problemów                |
| how-to-guide             | Goal                               | Cel                                    |
| how-to-guide             | Prerequisites                      | Wymagania wstępne                      |
| how-to-guide             | Steps                              | Kroki                                  |
| how-to-guide             | Verification                       | Weryfikacja                            |
| how-to-guide             | Troubleshooting                    | Rozwiązywanie problemów                |
| how-to-guide             | Examples                           | Przykłady                              |
| how-to-guide             | Next Steps                         | Następne kroki                         |
| how-to-guide             | Background                         | Tło                                    |
| reference                | Overview                           | Przegląd                               |
| reference                | Parameters                         | Parametry                              |
| reference                | Options                            | Opcje                                  |
| reference                | Fields                             | Pola                                   |
| reference                | Values                             | Wartości                               |
| reference                | Constraints                        | Ograniczenia                           |
| reference                | Examples                           | Przykłady                              |
| reference                | Notes                              | Uwagi                                  |
| reference                | See Also                           | Zobacz także                           |
| explanation              | Introduction                       | Wprowadzenie                           |
| explanation              | Background                         | Tło                                    |
| explanation              | Context                            | Kontekst                               |
| explanation              | Rationale                          | Uzasadnienie                           |
| explanation              | Trade-Offs                         | Kompromisy                             |
| explanation              | Alternatives                       | Alternatywy                            |
| explanation              | Implications                       | Implikacje                             |
| explanation              | Conclusion                         | Wnioski                                |
| explanation              | Examples                           | Przykłady                              |
| explanation              | Further Reading                    | Dalsza lektura                         |
| explanation              | References                         | Źródła                                 |

### Elementy specyficzne dla typu

Niektóre typy dokumentów określają także polskie tytuły, wzorce nagłówków i klucze pól.

| Typ dokumentu            | Element                             | Postać polska                                  |
|--------------------------|-------------------------------------|------------------------------------------------|
| changelog-file           | Tytuł H1                            | `# Zmiany`                                     |
| management-plan          | Wzorzec tytułu H1                   | `# Plan zarządzania <obszarem>`                |
| project-charter          | Nazwa typu i wzorzec tytułu H1      | `karta projektu`, `# Karta projektu <Nazwa>`   |
| project-document         | Typowe tytuły dokumentu             | `Projekt rozwiązania`, `Specyfikacja Projektu` |
| project-document         | Nagłówek grupy wymagań H3           | `Kamień milowy I: ...`                         |
| project-document         | Wiersz mechanizmów przypadku użycia | `**Wykorzystywane mechanizmy:**`               |
| project-document         | Klucze tabeli metadanych            | `Nazwa projektu`, `Wersja`                     |
| register-log             | Tytuł H1 rejestru ryzyk             | `# Rejestr ryzyk`                              |
| work-breakdown-structure | Nazwa typu i skrót                  | `struktura podziału pracy` (SPP)               |

## Cechy dialektów

Polskie dokumenty formalne często numerują rozdziały i podrozdziały, na przykład `# 1 Podstawowe informacje` i `## 1.1 Cel`.

Mogą też stosować pogrubione pseudo-nagłówki takie jak `**Uwaga**`, `**Ważne**` albo `**Opis:**` zamiast nagłówków sekcji.

Tabela metadanych z pustym wierszem nagłówka może zastępować komentarz wersji w polskiej konwencji dokumentu projektowego.

```markdown
|                |                          |
|----------------|--------------------------|
| Nazwa projektu | Data Integration Service |
| Wersja         | 1.0.7                    |
```

Zachowuj te cechy przy redakcji zgodnie z `conventions/markdown-dialects.md`.

## Tabele

Tabele mają pozostać czytelne w widoku tekstowym, przed przetworzeniem przez przeglądarkę Markdown.

Wyrównanie kolumn i jednolite wypełnienie komórek są głównym celem formatowania.

### Ograniczniki

Kolumny rozdzielaj znakiem kreski pionowej (`|`).

Wstawiaj jeden odstęp po kresce otwierającej komórkę i jeden odstęp przed kreską zamykającą komórkę.

Nie dodawaj dodatkowych odstępów wokół kresek ponad ten jeden wymagany.

Rozpoczynaj każdy wiersz - nagłówek, separator i dane - pojedynczą kreską pionową.

Podwójna kreska na początku wiersza (`||`) jest interpretowana jako pusta pierwsza komórka.

Narzędzie formatujące zamienia ją wtedy w dodatkową pustą kolumnę, co po cichu psuje strukturę tabeli, a nie tylko ją rozjeżdża.

Celowo pustą pierwszą komórkę zapisuj jako `| |` i tylko wtedy, gdy tabela jej rzeczywiście potrzebuje.

Pustą komórkę wolno zapisać wyłącznie w kolumnie zadeklarowanej przez wiersz separatora - jej komórka separatora musi zawierać co najmniej jeden łącznik.

Kolumna pusta w każdym wierszu, łącznie z nagłówkiem, nigdy nie jest dozwolona - usuń ją.

### Wiersz separatora

Wiersz separatora umieszczaj bezpośrednio po wierszu nagłówka.

Wiersz separatora zawiera wyłącznie łączniki i kreski pionowe.

Każda komórka wiersza separatora zawiera co najmniej jeden łącznik - komórka złożona z samych odstępów nie deklaruje kolumny.

Łączniki przylegają do kresek pionowych, bez odstępów między nimi.

Szerokość separatora kolumny odpowiada szerokości kolumny powiększonej o dwa łączniki.

Dodatkowe dwa łączniki odpowiadają odstępowi przed wartością komórki i odstępowi po niej.

Minimalna szerokość kolumny wynosi trzy znaki.

### Wypełnienie komórek

Wypełniaj każdą komórkę odstępami po prawej stronie do szerokości kolumny.

Komórki puste wypełniaj odstępami do szerokości kolumny.

Nie wypełniaj komórek ponad szerokość kolumny.

Nigdy nie skracaj treści komórki.

Stosuj wyrównanie do lewej we wszystkich komórkach.

### Szerokość kolumn

Szerokość kolumny to największa liczba znaków wśród wszystkich komórek tej kolumny, łącznie z komórką nagłówka.

Szerokość mierz jako długość tekstu **źródłowego** komórki, nie tekstu wyświetlanego.

Jest to najważniejsza zasada formatowania tabel.

Licz każdy znak obecny w źródle Markdown, w tym wszystkie znaki formatowania.

Nie usuwaj, nie interpretuj i nie zwijaj żadnych znaków przed pomiarem.

Przeglądarka Markdown ukrywa odwrócone apostrofy i gwiazdki, ale te znaki nadal są obecne w źródle i muszą być policzone.

Poniższe elementy są częścią treści komórki i wchodzą do pomiaru szerokości.

- Odwrócone apostrofy wokół kodu liniowego, na przykład komórka `` ` nazwa.wartosc ` `` ma 15 znaków, nie 13.
- Podwójne odwrócone apostrofy wokół wartości takich jak kody i liczby, na przykład komórka `` `` 00 `` `` ma 6 znaków, nie 2.
- Gwiazdki wyróżnienia, na przykład komórka `*kursywa*` ma 9 znaków, nie 7.
- Podwójne gwiazdki pogrubienia, na przykład komórka `**pogrubienie**` ma 15 znaków, nie 11.
- Podkreślenia wyróżnienia, na przykład komórka `_tekst_` ma 7 znaków, nie 5.
- Odstępy, znaki interpunkcyjne i wszystkie pozostałe znaki widoczne w źródle.

Polskie litery diakrytyczne liczą się jako jeden znak każda, na przykład wyraz `Częstotliwość` ma 13 znaków.

Zapisuj litery diakrytyczne w postaci złożonej z jednego znaku Unicode, aby pomiar szerokości był zgodny z liczbą znaków widocznych w tekście.

Najczęstszy błąd formatowania polega na zmierzeniu szerokości tekstu wyświetlanego zamiast szerokości tekstu źródłowego.

Komórka `` `api/konfiguracja` `` ma 18 znaków w źródle, a przeglądarka wyświetla tylko 16 znaków.

Użycie wartości 16 zamiast 18 daje zbyt wąską kolumnę i rozjeżdżone kreski pionowe w widoku tekstowym.

### Kompaktowanie

Kompaktuj tabelę po wyliczeniu szerokości kolumn.

Usuwaj wypełnienie przekraczające najszerszą komórkę w danej kolumnie.

Po skompaktowaniu przelicz wiersz separatora i wypełnienie wszystkich komórek.

Tabela skompaktowana ma najmniejsze szerokości kolumn wystarczające do poprawnego wyświetlenia wszystkich komórek.

Wersja skompaktowana jest wersją poprawną.

### Komórki wieloliniowe

Unikaj komórek wieloliniowych.

Jeśli komórka musi być łamana, zastosuj te same zasady formatowania we wszystkich wierszach tabeli.

### Przykład zawartości

Poniższa tabela jest skompaktowana i wyrównana.

Szerokości kolumn wynoszą 12, 8 oraz 21 znaków.

```markdown
| Kolumna      | Wartość  | Opis                  |
|--------------|----------|-----------------------|
| `id_klienta` | ``0001`` | Identyfikator klienta |
| `nazwa`      | ``ABC``  | Nazwa skrócona        |
```

## Nazwy plików

Nazwy nowych plików dokumentacji zapisuj małymi literami, a wyrazy rozdzielaj podkreśleniem, na przykład `specyfikacja_techniczna.md`.

Nie używaj liter diakrytycznych ani odstępów w nazwach nowych plików.

Nazwy przyjęte umownie zachowuj w formie oryginalnej, na przykład `README.md`, `CHANGELOG.md` albo `SPECYFIKACJA.md`.

Preferuj pełne wyrazy zamiast skrótów, których żądanie nie użyło, na przykład `przeglad_scalenia.md` zamiast `mr_przeglad.md`.

Nazwa pliku ma odpowiadać tematowi dokumentu.

## Przykład

### Poprawnie

```markdown
# Plan widoków danych

## Przeznaczenie

Ten dokument opisuje planowane widoki danych w warstwie `gold`.

Każde zdanie jest oddzielone pustym wierszem.

## Zasady redakcji

- Pisz krótkie zdania.
- Stosuj jedno zdanie na akapit.
- Utrzymuj krótkie nazwy sekcji.
```

### Niepoprawnie

```markdown
# Plan widoków danych

## Przeznaczenie
Ten dokument opisuje planowane widoki danych w warstwie gold. Każde zdanie jest w tym samym akapicie; tekst staje się trudny do porównania wersji.

## Zasady Redakcji (obowiązkowe):
- Pisz krótkie zdania.
- Stosuj jedno zdanie na akapit.
- Utrzymuj krótkie nazwy sekcji.
```

## Kontrola przed dostarczeniem

Przed dostarczeniem polskiego dokumentu wykonaj te kontrole.

- Sprawdź pisownię narzędziem dla polszczyzny, na przykład LanguageTool albo Hunspell ze słownikiem polskim.
- Uruchom `scripts/lint-polish.py`, aby wykryć kalki, sklejone zdania i naruszenia typografii.
- Przejrzyj zdania dłuższe niż 35 wyrazów i rozważ ich podział.
- Zestaw liczby i wartości w tekście z wartościami w tabelach tego dokumentu.
- Sprawdź, czy jedno pojęcie ma jedną nazwę oraz czy wszystkie skróty są rozwinięte przy pierwszym użyciu.

## Utrzymanie plików

Zachowuj istniejący styl złamania wiersza oraz kodowanie dokumentu, który redagujesz.

Nowe pliki twórz w kodowaniu UTF-8.

Nie zmieniaj konwencji istniejącego dokumentu w zakresie numeracji sekcji, numeracji list i sekcji opcjonalnych, o ile żądanie zmiany tego nie obejmuje.

Przy redakcji ograniczaj zmiany do zakresu wynikającego z żądania.

## Pytanie o aktualizację

Gdy repozytorium umiejętności ma nadchodzące zmiany do pobrania, pytanie o aktualizację brzmi `Dostępna jest aktualizacja umiejętności (<n> nowych commitów). Zaktualizować teraz czy pominąć w tej sesji?`.

Opcje odpowiedzi to `Zaktualizuj teraz` i `Pomiń w tej sesji`.

## Frazy aktywujące

Żądania kierowane do tej umiejętności mogą być sformułowane po polsku.

Poniższe frazy aktywują umiejętność tak samo jak ich angielskie odpowiedniki wymienione w `languages/en.md`.

Traktuj żądanie pasujące do frazy z listy jako jej angielski odpowiednik.

- create a document: napisz dokument, utwórz dokument
- draft a specification: specyfikacja
- project document: projekt rozwiązania
- technical documentation: dokumentacja techniczna
- project documentation: dokumentacja projektu
- write an article: artykuł
- quick note: notatka
- yaml document: plik yaml
- write a yaml config: napisz plik yaml
- edit this yaml file: edytuj plik yaml
- fix this table: popraw tabelę
- format this table: sformatuj tabelę
- update this document: zaktualizuj dokument
- translate this document: przetłumacz dokument, tłumaczenie dokumentu
- translate to Polish: przetłumacz na polski
- translate to English: przetłumacz na angielski
- new document in this project: dodaj dokument do projektu
- add a feature document: dokument funkcji
- write an implementation plan: plan implementacji
- write an ADR: napisz ADR
- design proposal: propozycja rozwiązania
- project charter: karta projektu
- risk register: rejestr ryzyk
- stakeholder register: rejestr interesariuszy
- status report: raport o statusie
- meeting minutes: protokół zebrania
- management plan: plan zarządzania
- work breakdown structure: struktura podziału pracy
- daily plan: plan dnia
- write a message: wiadomość, komunikat
- change request: żądanie zmiany
- detect document layout: wykryj układ
- analyze document structure: rozpoznaj strukturę dokumentów
- audit this document: audyt dokumentu
- check document formatting: sprawdź formatowanie dokumentu
- plan fixes for findings: zaplanuj poprawki ustaleń
- audit this translation: audyt tłumaczenia
- check the translation: sprawdź tłumaczenie
- verify the translation: zweryfikuj tłumaczenie
- fix this translation: popraw tłumaczenie, napraw tłumaczenie
- correct the translation: skoryguj tłumaczenie
- apply review findings to the translation: zastosuj uwagi do tłumaczenia
- adapted translation: przetłumacz adaptacyjnie
- agent instruction document: dokument instrukcji agenta
- preparation document: dokument przygotowania
- contributing guide: przewodnik współpracy, dokument współpracy
- describe: opisz
- describe shortly: opisz krótko
- make a description: przygotuj opis
- summarize: podsumuj
- write a summary: napisz podsumowanie
- give an overview: daj przegląd
- short description: krótki opis
- long description: długi opis
- detailed description: szczegółowy opis
- describe in detail: opisz szczegółowo
- full description: pełny opis
- summarize this document to a file: podsumuj dokument do pliku
- write an abstract of this document: streszczenie dokumentu
- write a brief of this document: napisz skrót dokumentu
- abridge this document: skróć ten dokument
- write a supplement: dopisz suplement
- extend this report: suplement do raportu
- work on panther: pracuj nad panther
- work on this skill: pracuj nad tą umiejętnością
- fix this skill: napraw tę umiejętność
- adjust the skill: dostosuj tę umiejętność
- update the skill documents: zaktualizuj dokumenty umiejętności
- run panther: uruchom panther
- use panther: użyj panther
- use skill: użyj umiejętności
- use this skill: użyj tej umiejętności
- activate the skill: aktywuj umiejętność
- work with skill: pracuj z umiejętnością
- list all operations: wymień wszystkie operacje
- show all capabilities: pokaż wszystkie możliwości
- correct this document: popraw dokument, skoryguj dokument, korekta dokumentu
- proofread this document: wykonaj korektę
- humanize this document: upodobnij dokument do człowieka
- make it read like a person wrote it: "spraw, by brzmiał po ludzku"
- rewrite the voice: przeredaguj głos dokumentu
- fix the errors in this document: popraw błędy w dokumencie
- correct the grammar: popraw gramatykę
- fix the typos: popraw literówki
