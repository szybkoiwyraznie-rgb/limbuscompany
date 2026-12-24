# Czytanki

Materiały **do czytania przez właściciela jako gracza** — fabuła i lore
Limbus Company w „ludzkim” układzie, niezależnie od postępu przekładu. Wzorzec:
czytanki SRW (OE/Y: `srwy_episode_NN_PL.md`, `srwy_mission_deployments.md`).
Decyzja o układzie: [DECYZJE.md](DECYZJE.md) D-07.

## Serie

| Seria | Narzędzie | Zawartość | Stan |
|---|---|---|---|
| **Fabuła** | `tools/build_reading.py` | jeden plik na rozdział (Prolog, Canto, Intervallo, opowiadania) w kolejności gry | **prototyp** — [`czytanki/fabula_EN`](../czytanki/fabula_EN/00_spis_EN.md), [`czytanki/fabula_KR`](../czytanki/fabula_KR/00_spis_KR.md) (po 36 rozdziałów), [`czytanki/fabula_PL`](../czytanki/fabula_PL/00_spis_PL.md) (PL + fallback EN) |
| **Plik ID (Identity)** | `tools/build_profiles.py` | jeden plik na Grzesznika: akta, katalog Identity, profile z liczbami, umiejętnościami, pasywkami i kwestiami | **prototyp** — `czytanki/plik_ID_EN`, `czytanki/plik_ID_KR`, `czytanki/plik_ID_PL` (PL + fallback EN) |
| **E.G.O** | `tools/build_ego.py` | jeden plik na Grzesznika: karty E.G.O (typ karty, tag — źródło, Przebudzenie / Erozja / Wariant inscenizacyjny / Wymiana umiejętności, statystyki per Uptie, opisy monet), pasywki z wymaganiami i wersją rozszerzoną, kwestie E.G.O | **prototyp** — `czytanki/plik_EGO_PL` (PL + fallback EN, 12 plików) |
| **Historie Grzeszników (ID Stories)** | `tools/build_idstories.py` | jeden plik na Grzesznika: wszystkie Historie Tożsamości (`StoryData/P*`, Teatr Opowieści) jako dialog w układzie fabuły | **prototyp** — `czytanki/historie_ID_PL` (PL + fallback EN, 12 plików + spis) |
| **Plik META** | `tools/build_meta.py` | elementy spoza głównych grup: Dary E.G.O, Notatki Dantego, piosenki, samouczki… (E-020) | `czytanki/plik_META_PL` (6 plików) |
| **Deploymenty** | `tools/build_deployments.py` | przeciwnicy etapów: fale i karty jednostek (E-021) | `czytanki/deployment_PL` (32 pliki) |
| **Miasto (lore)** | planowane | słowniczek pojęć: Skrzydła, Dystrykty, Palce… | planowane |

Każda Czytanka ma wersję **EN** lub **KR** od razu, a później **PL** (z
przyjętego przekładu; tam, gdzie przekładu brak — tekst EN, oznaczony).

## Układ Czytanki fabularnej

```text
# Limbus Company — Canto I: The Outcast
*rok 984-01 · D Corp. · District 4*                      ← StageChapterText
> I was given the role of Manager. …                      ← motto z Teatru Opowieści
> **Uwaga dla czytelnika:** wersja językowa, źródło kolejności, luki
## Sceny fabularne
### Etap 1-1 · Vroom-vroom                                ← StageNode: numer i tytuł etapu
*Miejsce: Mephistopheles*
> The ride is awkward and intimidating. …                 ← opis etapu z gry
*— Przed walką —*                                         ← moment: przed / w trakcie walki / po walce
#### Aboard Mephistopheles                               ← zmiana miejsca w scenie (place)
**Charon:** Verg.                                         ← mówca jak w SRW (pojedynczy \n między kwestiami)
**Dongrang** (*K Corp. Dept. of Food Resource Development*): …   ← epitet przy pierwszym wystąpieniu w scenie
The chatter was what finally got me to open my eyes.      ← narracja: zwykły wiersz w scenie
**Dante:** Hey...                                        ← kwestie Dantego bez nawiasów <…>
```

- **Pojedynczy znak nowej linii (`\n`)** między kolejnymi kwestiami i narracją
  w obrębie sceny/miejsca (jak w czytankach WWM/SRW); pusta linia oddziela
  dopiero zmianę miejsca, moment walki i kolejną scenę.
- **Kwestie Dantego bez `<` i `>`** — w grze nawiasy ostre oznaczają tykanie
  zegara, w Czytance są zdejmowane (w pakiecie dla tłumacza i w `Lang/` zostają).
- **Mówca i epitet `"Me"` → `"Ja"`** w prologu przed poznaniem imienia Dantego.
- **Cenzura / luki w pamięci (`■…`) → `***`** — ciągi czarnych kwadratów z
  plików gry zastępowane są w Czytance i plikach ID zapisem `***`.
- **Bez identyfikatorów w tekście**; nazwa pliku sceny jest tylko w
  niewidocznym komentarzu HTML (do sprawdzania).
- Sceny eksploracji (lochy `nD…`) mają nagłówek „Eksploracja”; rozdziały z
  rozgałęzieniami (Canto X) — oznaczenie trasy A/B/C.
- `00_spis_EN.md` — spis rozdziałów z liczbą scen i kwestii.

## Układ pliku ID (profile Identity)

```text
# Limbus Company — Yi Sang: Identity
## Zakres i zasady odczytu        ← co znaczą liczby, czego nie ma (E.G.O, bonusy)
## Akta więźnia                   ← IntroduceCharacter
## Katalog Identity               ← tabela: rzadkość, Identity, sezon, grzech, słowa kluczowe
## Profile
### 00 Molar Office Fixer — Yi Sang
Season 2: Reminiscence [Specjalne Wydarzenie Listy Obecności] · Fikserzy, Biuro Trzonowiec
                                    ← przydział w grze (E-121, E-122, E-128, E-129): Standard /
                                    Season N: nazwa [wydarzenie] / Walpurgisnacht - N,
                                    a po „·” tagi Tożsamości (E-131)
| Parametr | Wartość bazowa |     ← rzadkość, sezon, HP (+za poziom), szybkość per ulepszenie,
                                    poziom obrony, odporności (×0,5 Endured…), progi Stagger,
                                    grzech wyróżniony, słowa kluczowe (tagów tu nie ma — E-131)
#### Umiejętność 1 (×3): Stay Calm
| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | Monety | Poziom ataku | Cele |
*Od ulepszenia 2:* opis ze słowami kluczowymi ([Tremor], [On Use]) i opisy monet
#### Obrona: Guard
#### Pasywka bojowa / wsparcia   ← od którego ulepszenia, wymaganie (posiadane / rezonans N× grzech)
#### Kwestie                      ← PersonalityVoiceDlg: sytuacja + kwestia
```

Liczby pochodzą z tabel `StaticData` (lustro OpenLethe, tylko lokalnie — D-06),
opisy z `Localize`. Kolejne ulepszenia nadpisują tylko zmienione pola, więc
narzędzie składa je kumulatywnie i pokazuje tylko wiersze, w których coś się
zmienia.
„Tagi” to cechy Tożsamości pokazywane w grze: `unitKeywordList` +
`associationList` po nazwach z `UnitKeyword_<KOD>` (np. Meursault, Młodszy Brat
Środkowego Palca: Palce, Środkowy Palec). Kody bez nazwy w plikach gry (`SMALL`,
`SALSOO`, `BASE_APPEARANCE`…) są techniczne i gra ich nie pokazuje — pomijane;
przynależność bez wpisu `X_CORP` → „X Corp.” (E-101, E-117). Tagi stoją
w wierszu pod tytułem profilu, po przydziale (`Standard · Limbus Company, LCB`;
E-131) — w tabelach (parametry profilu, katalog) ich nie ma.

**Przydział w grze (E-121, D-16)** — wiersz bezpośrednio pod tytułem każdego
profilu Identity i karty E.G.O, po angielsku jak w grze: pole `season` z
`StaticData` (`personality`, `ego`) i `additionalAttachment`. `0` (także brak
pola — klient czyta je jako 0) → `Standard`; `1`–`8` → `Season N: <nazwa>` z
`SeasonTitle` (nazwy pisane wersalikami w zapisie tytułowym, jak na banerach
Limbus Pass: `Season 4: Clear All Cathy`), przy `EVENT` z nazwą wydarzenia w
nawiasie, bez numeru rozdziału (`Season 3: Bon Voyage [Poświęcić Ciało, by
Zmiażdżyć Kości]`; E-122) — dane gry tego powiązania nie zawierają, tabela
`wiedza/wydarzenia_event.json` pochodzi z oficjalnych ogłoszeń (każda pozycja z
odnośnikiem do ogłoszenia; „BokGak” = powtórka wydarzenia, czytana tym samym
tytułem co pierwsza edycja). **Nazwa wydarzenia idzie za Tłumaczem (E-128,
D-18):** tabela EN daje powiązanie wydarzenia z rozdziałem, a `StageChapterText`
w języku czytanki — jego tytuł (`[M.O.R.Z.E.]`, `[Czas zabijania czasu]`,
`[Nocne Zamiatanie]`); wydarzenie bez rozdziału ma w tabeli pole `nazwa_pl`
(Special Attendance Check Event → `[Specjalne Wydarzenie Listy Obecności]`,
wpis AI do potwierdzenia). **Zapis tytułowy (E-129):** w nazwie wydarzenia każde
słowo zaczyna się wielką literą, a spójniki i przyimki (`w`, `by`, `z`, `na`,
`on`, `the`, `of`…) zostają małą — tak jak na banerach Limbus Pass. Zmieniana
jest tylko pierwsza litera wyrazu, więc skróty i wersaliki zostają
(`[Okresowe Badania LCB]`, `[M.O.R.Z.E.]`, `[Morderstwo w Warp Expressie]`). Jednostka `EVENT` spoza tabeli → `[Event]`, test
pilnuje kompletności; tytuł brakujący w języku czytanki zostaje angielski
(fallback), jak reszta Czytanek;
`9101`–`9110` → `Walpurgisnacht - I`…`X`; `8000` → `Collaboration - Limited`.
Karta bez wiersza w tabeli `ego` (nowsza niż lustro StaticData) → „—”. Ta sama
etykieta jest w wierszu „Sezon” i w kolumnie „Sezon” katalogu.

**Typ karty (E-130)** — wiersz pod tytułem karty E.G.O zaczyna się od jej typu,
czyli klasy zagrożenia z pola `egoType` tabeli `ego`: `ZAYIN`, `TETH`, `HE`,
`WAW`, `ALEPH` — dokładnie tak, jak zapisuje je gra (wersalikami, jak w
Notatkach Dantego i dialogach o klasyfikacji). Typ i przydział idą na jednej
linii, rozdzielone „·”: `ZAYIN · Standard`, `WAW · Season 4: Clear All Cathy
[Czas Zabijania Czasu]`. Karta bez wiersza w tabeli `ego` nie ma ani typu,
ani przydziału → `— · —`. Katalog E.G.O bez zmian (karta, podtytuł).

**Tag karty (E-131)** — ta sama linia zawiera też tag karty, czyli jej źródło:
nazwa anomalii z pola `abName` skillów E.G.O (`TETH · Spalona Dziewczynka ·
Season 1: Orientation`, `TETH · Obolały Miś · Standard`), dokładnie jak w grze.
Karty podstawowe mają w `abName` nazwę Grzesznika — to nie jest tag, więc
linia zostaje bez niego (`ZAYIN · Standard`).

## Układ pliku E.G.O

```text
# Limbus Company — Yi Sang: E.G.O
## Zakres i zasady odczytu        ← co znaczą liczby, czego nie ma
## Katalog E.G.O                  ← tabela: karta, podtytuł („Podstawowe/Wyłączny…”)
## Karty
### 4. Płomyk Zapałki
TETH · Spalona Dziewczynka · Season 1: Orientation         ← typ (E-130) + tag/źródło (E-131) + przydział w grze (E-121), StaticData `ego`
*Wyłączny Sprzęt E.G.O Yi Sanga*                          ← podtytuł z tabeli `Egos`
*Kwestie bojowe tej karty:*                               ← EGOVoiceDig: linie TEJ karty (E-127)
- **Aktywacja E.G.O:** …                                   ← `battle_awaken_<karta>_<n>`
- **Erozja E.G.O:** …                                      ← `battle_erosion_<karta>_<n>`
#### Przebudzenie: 4. Płomyk Zapałki                      ← `skillType` = EGO_AWAKEN
| Ulepszenie | Grzech | Typ | Moc bazowa | Moc monety | … |  ← Uptie 1/3/4, zmienne wiersze
*Od ulepszenia N:* opis + opisy monet
#### Erozja: …                                            ← `skillType` = EGO_EROSION, gdy karta ją ma
#### Wariant inscenizacyjny: …                            ← skille „…12” kart 연출 전용 (Egos-a1c9p3)
#### Wymiana umiejętności: …                              ← drugi skill bojowy karty (`additionalList`)
#### Pasywka: <nazwa>
*Wymagania: przebudzenie E.G.O na poziomie 2*             ← requireIDList skilla Przebudzenia
opis pasywki
*<flavor>*                                               ← pole `flavor` (są 2 w całej grze)
#### Pasywka: <nazwa> (wersja rozszerzona)                ← druga pasywka karty; `summary` jako *Skrót:*
```

Kwestie bez przypisania do karty (wiersz `EGOVoiceDig` bez id karty) **nie
mają w pliku osobnej sekcji — nie ma ich w Czytankach wcale** (D-20, E-135).

Wiersz „Zakres i zasady odczytu” mówi też, że **Przeciążenie E.G.O** (Stabilne /
Niestabilne) nie ma własnych statystyk — gra uruchamia wtedy umiejętność Erozji za
1,5× zasobów, więc liczby należy czytać z sekcji Erozja (E-126).

**Skąd bierze się podział sekcji (E-126).** Końcówka id skilla mówi, czym on jest:
`…11` = `EGO_AWAKEN` (Przebudzenie), `…21` = `EGO_EROSION` (Erozja), `…12` =
`EGO_AWAKEN`, ale jego rola zależy od karty:

* karta ma `additionalList` → `…12` to **druga umiejętność bojowa**, którą gra
  podmienia za Przebudzenie (21209 Młynar, 20211 Faust, 20608 Hong Lu; każda ma
  własne liczby);
* karta jest sprzętem wyłącznie do scen (`Egos-a1c9p3`, id 6-cyfrowe, podtytuł
  „… 연출 전용 EGO 장비”, `season: 9`, bez progu Erozji) → jej
  `awakeningSkillId` wskazuje na `…12` karty bazowej, więc skill jest **wersją
  inscenizacyjną** i stoi pod kartą bazową z adnotacją; taka karta nie jest
  drugą pozycją katalogu (ta sama nazwa i ta sama pasywka).

**Kwestie bojowe (E-127).** Każda karta E.G.O ma w grze własne linie wypowiadane
w walce; leżą w tabelach `EGOVoiceDig/Voice_EGO_<Grzesznik>_<1..12>.json`, w wierszach
o id `battle_<sytuacja>_<karta>_<n>`. Blok `*Kwestie bojowe tej karty:*` stoi **pod
nazwą i podtytułem karty**, przed sekcjami Przebudzenia/Erozji, żeby było widać, które
kwestie padają przy użyciu właśnie tej karty:

| sytuacja w id | etykieta PL | `desc` w grze |
|---|---|---|
| `awaken` | Aktywacja E.G.O | E.G.O 발동 / E.G.O Activation |
| `erosion` | Erozja E.G.O | E.G.O 침식 / E.G.O Corrosion |
| `upgrade` | Wyzwolenie E.G.O | E.G.O 해방 / E.G.O Liberation |
| `overdrive` | E.G.O w szale | E.G.O 폭주 발동 / Frenzied E.G.O Activation |

Liczba po karcie (`_1`, `_2`, `_1-1`) to **wariant kwestii**, nie id karty — id karty
ma zawsze 5–6 cyfr (`20101`, `201011`). Wiersze powtarzające ten sam tekst pod dwoma
wariantami są scalane. Karty spoza gry (sceniczne, `Egos-a1c9p3`) dziedziczą id karty
bazowej, więc ich kwestia stoi pod kartą bazową i liczy się raz. Tabela
`Voice_EGO_Common_998` to linie wspólne z przerywnikami — należą do Grzesznika
z id karty (`203011` → Don Quixote), więc trafiają pod jego kartę. Wiersze
`Voice_EGO_Enemy_999` i `Voice_EGO_Common_998` **bez id karty** nie mają
przypisania, więc nie ma ich w Czytankach wcale (właściciel, D-20, E-135): z 389
wierszy `EGOVoiceDig` pokazywanych jest 321 w 118 kartach, 12 powtórzeń
(„…_1” / „…_1-1”) jest scalanych, a 56 wierszy bez przypisania (53 bez id karty,
w tym linie wrogów i `battle_special_*`, + 3 z kartą spoza gry) jest pomijanych;
6 wierszy źródła ma puste `dlg`.

**Pasywki** (`awakeningPassiveList`): `Passive_Ego` kluczuje je **7-cyfrowym id
pasywki** (`2010111`), nie id karty (`20101`) — dlatego karta musi wskazać je
swoją listą. W danych pasywkę ma 122 z 123 kart (129 sekcji: 115 kart po jednej,
7 po dwie — podstawowa + rozszerzona z polem `summary`, tytuł z dopiskiem
„(wersja rozszerzona)”); w plikach wychodzi **124 nagłówki `#### Pasywka:` dla
118 kart katalogu** (110 kart po jednej, 7 po dwie, 1 karta bez pasywki), bo 5
kart scenicznych (`201011` Yi Sang i pozostałe) dzieli pasywkę z kartą bazową
i nie jest osobnymi pozycjami (E-126, E-135).

## Wersja PL (fallback EN)

Wersje `*_PL` Czytanek łączą przekład z oryginałem: tam, gdzie przekładu
jeszcze nie ma (wpis AI-tymczasowe lub Tłumacza), tekst pozostaje
**angielski**. Czytanka fabularna mówi to wprost w „Uwadze dla czytelnika”
(liczba scen jeszcze nieprzetłumaczonych), a pliki ID i E.G.O — w „Zakresie
i zasadach odczytu”. Dane PL budowane są z produkcyjnej paczki
`Lang/Polski` (fallback EN jest w niej wbudowany per wpis); wiersz
`Uwaga` przy scenach bez przekładu pochodzi z porównania z tabelami EN.

## Zasady

- Kolejność opiera się na danych gry ([`wiedza/indeks_fabuly.json`](../wiedza/indeks_fabuly.json)).
  Niepewność = jawna uwaga w dokumencie, nie zgadywanie.
- Układ zaakceptowany przez właściciela jest **zamrożony** (lekcja SRW Y);
  bieżący jest propozycją do akceptacji (O-04).
- EN/KR są poboczne (D-22): zostają w repozytorium, ale nie wchodzą do wydań.
- Czytanki są częścią projektu i leżą w repozytorium: `czytanki/fabula_EN`,
  `czytanki/fabula_KR` (fabuła) i `czytanki/plik_ID_EN`, `czytanki/plik_ID_KR`
  (pliki ID), zbudowane z `index/` ([INDEX_FORMAT.md](INDEX_FORMAT.md)). Po zmianie `index/` lub
  generatorów budujemy je od nowa i commitujemy razem.
- **Formatowanie tabel (konwencja mtgcrawler, zaakceptowana przez właściciela):**
  wszystkie tabele Markdown w Czytankach są składane przez
  `tools/md_table_align.py` (genery wywołują `align_markdown_tables` przed
  zapisem) — kolumny `|` wyrównane w pionie dla edytora o stałej szerokości
  znaków, budżet szerokości linii 216 komórek, długa ostatnia kolumna
  zawijana z 2-spacjowym wcięciem kontynuacji, kolumny liczbowe/indeksowe
  (`#`, `Slot`, `Ulepszenie`, `Rzadkość`, `Sezon`, liczniki, moce) prawostronnie
  przez `---:`, tekstowe lewostronnie. Weryfikacja: ponowne przejście
  alignera na plikach jest operacją tożsamościową.
- **Bez czysto technicznych znaczników:** identyfikatory scen (`<!-- S001B -->`)
  nie trafiają do tekstu Czytanki — granice scen wyznaczają nagłówki etapów
  i dopiski faz (`*— Przed walką —*`); test `test_reading_layout` kotwiczy
  zakaz `<!--` w wydaniu.

## Kolejność fabuły

Plik **[`wiedza/indeks_fabuly.json`](../wiedza/indeks_fabuly.json)** (narzędzie
`tools/story_index.py`) zawiera rozdziały w kolejności czytania i sceny w
każdym z nich jako identyfikatory (numery rozdziałów, węzłów etapów, walk,
nazwy plików scen i moment); teksty dokłada generator z `index/`. Źródła, w kolejności
ważności (E-005):

1. **Teatr Opowieści** gry (`storytheater-main`, `storytheater-other`): lista
   scen każdego rozdziału w kolejności z menu gry, z węzłem etapu i momentem
   (`Before`/`After`/`Inter`); opowiadania i Intervalla mają `sortingOrder` i
   warunek odblokowania.
2. `StageChapterText` (Localize): oficjalna kolejność rozdziałów z datami w
   świecie gry; Canto wstawiamy przed pierwszym Intervallem/opowiadaniem, które
   według tej listy lub warunku odblokowania jest po nim.
3. Powiązania etap → scena (`story`) dla bieżącego Canto, którego Teatr jeszcze
   nie wymienia.
4. Sceny w trakcie walk (`battle-story`, `battle-ab`: `enter` → `others` →
   `exit`) — wstawiane za sceną otwierającą walkę.
5. Reguła nazw (z E-004) dla reszty scen tej samej rodziny (np. trasy Canto X z
   `RPGSystem/EndingRoute*`).

Wynik na lustrze (1002 pliki StoryData): **808 scen w 36 rozdziałach**
(667 z Teatru, 5 z etapów, 82 z walk, 54 z reguły nazw), **184 historie
Identity** (osobno, po Grzeszniku) i **11 bez miejsca** (`E000X`–`E003X` —
samouczki, `RPG1`, `S9991B`/`S9992B`). Kolejność 34 rozdziałów wspólnych z
fanowską biblioteką storylogs (E-004) jest **identyczna**; doszły Canto X i
10. Noc Walpurgii. Wcześniejszy heurystyczny plik
[`wiedza/kolejnosc_fabuly.json`](../wiedza/kolejnosc_fabuly.json) zostaje jako
niezależne sprawdzenie.

Ograniczenie: w Canto X (eksploracja z trzema trasami) kolejność scen tras
wynika z numeracji plików, nie z przejścia gry; Czytanka mówi to wprost.

| # | Rozdział (id) | Grupa | Scen | Od … do |
|---|---|---|---|---|
| 1 | Prologue (100) | canto | 7 | `S001B` … `S004A` |
| 2 | Canto I (101) | canto | 32 | `S101B` … `1D306A` |
| 3 | Canto II (102) | canto | 30 | `S201B` … `2D306A` |
| 4 | Canto III (103) | canto | 36 | `S301B` … `3D309A` |
| 5 | Intervallo I (9103) | intervallo | 11 | `E301B` … `E306A` |
| 6 | Opowiadanie (9010) | opowiadanie | 3 | `E010X` … `E030X` |
| 7 | Canto IV (104) | canto | 57 | `S401B` … `4D305A` |
| 8 | Intervallo II (9104) | intervallo | 10 | `E401B` … `E407A` |
| 9 | Opowiadanie (9011) | opowiadanie | 2 | `E041X` … `E042X` |
| 10 | Canto V (105) | canto | 70 | `S501B` … `5D304A` |
| 11 | Opowiadanie (9012) | opowiadanie | 1 | `E050X` … `E050X` |
| 12 | Intervallo III (9105) | intervallo | 13 | `E501B` … `E509B` |
| 13 | Opowiadanie (9013) | opowiadanie | 2 | `E051X` … `E052X` |
| 14 | Opowiadanie (9014) | opowiadanie | 1 | `E053X` … `E053X` |
| 15 | Intervallo III (9107) | intervallo | 15 | `E510B` … `E519A` |
| 16 | Opowiadanie (9015) | opowiadanie | 1 | `E054X` … `E054X` |
| 17 | Canto VI (106) | canto | 64 | `S601B` … `S648A` |
| 18 | Opowiadanie (9016) | opowiadanie | 2 | `E061X` … `E062X` |
| 19 | Intervallo IV (9109) | intervallo | 19 | `E601B` … `E615A` |
| 20 | Opowiadanie (9017) | opowiadanie | 1 | `E063X` … `E063X` |
| 21 | Intervallo IV (9110) | intervallo | 15 | `E616B` … `E627B` |
| 22 | Opowiadanie (9018) | opowiadanie | 2 | `E064X` … `E065X` |
| 23 | Canto VII (107) | canto | 66 | `S701B` … `7D112A` |
| 24 | Opowiadanie (9019) | opowiadanie | 2 | `E070X` … `E071X` |
| 25 | Intervallo V (9114) | intervallo | 23 | `E701B` … `E717A` |
| 26 | Intervallo V (9116) | intervallo | 19 | `E718B` … `E728B` |
| 27 | Canto VIII (108) | canto | 68 | `S801B` … `S833A` |
| 28 | Opowiadanie (9020) | opowiadanie | 3 | `E080X` … `E082X` |
| 29 | Intervallo VI (9119) | intervallo | 47 | `E801B` … `E812B` |
| 30 | 8.5-EX (9120) | intervallo | 19 | `PC01B` … `PC14B` |
| 31 | Canto IX (109) | canto | 60 | `S901B` … `S951B` |
| 32 | Opowiadanie (9021) | opowiadanie | 2 | `E090X` … `E091X` |
| 33 | Intervallo VII (9125) | intervallo | 17 | `E901B` … `E914B` |
| 34 | Intervallo VII (9127) | intervallo | 18 | `E915B` … `E927B` |
| 35 | Canto X (110) | canto | 65 | `S1000B` … `S1043C` |
| 36 | Opowiadanie (9022) | opowiadanie | 5 | `E100X` … `E103X` |

## Odpowiedzi i otwarte pytania

- ~~Gdzie są tytuły rozdziałów i scen?~~ **Rozwiązane (E-005):** rozdziały w
  `StageChapterText` i `StoryTheaterMain/Other`; etapy w `StageNode*`; pole
  `title` w StoryData to **epitet mówcy** (np. „K Corp. Dept. of Food Resource
  Development” nad imieniem Dongranga), nie tytuł sceny.
- ~~Gdzie są historie Identity?~~ **Rozwiązane:** pliki `P1SSNN` w StoryData,
  przypisanie do Identity w `storytheater-personality` (StaticData).
- Zakres plików „fabularnych” poza StoryData: Dante's Notes
  (`storytheater-dantenote`), `AbnormalityGuides*`, `Egos*`, opisy E.G.O —
  do kolejnej serii.
- Jak Czytanka ma pokazywać trasy Canto X (osobne pliki na trasę czy jeden
  plik z oznaczeniami) — do decyzji właściciela po lekturze próbki.

## „Plik META” — elementy spoza trzech głównych grup (E-020)

Czwarta seria (`tools/build_meta.py` → `czytanki/plik_META_PL`, 6 plików)
zbiera teksty spoza fabuły, kart Tożsamości i kart E.G.O:

* `01_teksty_z_misji_PL` — teksty tutoriali bojowych pogrupowane po etapach
  (`Etap 0-1 · …` z tytułami z `StageNode`; źródła `TutorialRenewalDesc`
  i `TutorialRenewalMainUIDesc` [fragment `tuto_10108`]; kolejność z danych
  gry, tytuły paneli `*_title` pogrubione, okienka `*_popup_*`; loch 1-11
  z podtytułami „Spotkanie N · Anomalia” wg skryptu walki
  `stageScriptList: TutorialRenewal_1_11_<Skrypt>` w `battle-ab` — E-095),
  poradniki poza
  misjami (Lochy Wydobywcze, lobby, Lustrzane Lochy, przegląd Tożsamości
  i E.G.O), wskazówki w walce (`BattleHint*`) i okna pop-up tutoriali
  (`TutorialPopUpDesc`);
* `02_notatki_dantego_PL` — hasła glosariusza świata (`StoryTheaterDanteNote*`)
  i pełne pierwszoosobowe wpisy („Zapiski", `StoryTheaterDanteNoteDetail*`);
  tytuły wpisów i kolejność wg drzewa encyklopedii z StaticData
  (`storytheater-dantenote*`, E-026), każdy zapis z nagłówkiem
  „Zapiski #N - data" (numer `titleOrder`, data `days` z danych gry);
  wiersze z „- " w danych = punkty listy, pozostałe = akapity;
  wpisy bez przekładu pozostają w oryginale;
* `03_splashe_pobierania_PL` — ekrany z lore Miasta podczas pobierania
  patcha (`FileDownloadDesc`);
* `04_akta_grzesznikow_PL` — akta osobowe Grzeszników #1–#12
  (`IntroduceCharacter`; imiona z `Characters`);
* `05_piosenki_PL` — słowa piosenek z tabel `BgmLyrics` (piosenka Prologu
  `BgmLyrics_Pv`, motywy bossów, utwory z napisów końcowych); tytuły =
  identyfikatory plików gry, wiersze w kolejności tabeli;
Poza zakresem: `TutorialMainUIText` (przechadzki po interfejsie),
`TutorialMirrorDungeon`, starsze zestawy `TutorialDesc*` (poprzednia wersja
tutoriali).

## „Deploymenty” — przeciwnicy etapów (E-021)

Piąta seria (`tools/build_deployments.py` → `czytanki/deployment_PL`,
31 plików + spis; wzór SRW `srwy_mission_deployments.md`) — **chronologicznie**
(E-105, polecenie właściciela): każde spotkanie (etap fabularny, walka lochu,
walka po wyborze w wydarzeniu, spotkanie z Anomalią) — lista fal, a zaraz pod
nią pełne karty jednostek, które **w tym pliku (Canto/części) pojawiają się po
raz pierwszy**; przy kolejnych spotkaniach tylko odsyłacz „*Opis przy
wcześniejszym spotkaniu: …*”. Wydarzenia wplecione w miejscu wystąpienia. Na
karcie „Wystąpienia w tej części: ×N w M spotkaniach (poz. …)” — suma z całego
pliku. Jednostka o innym id, ale z identyczną kartą jak już opisana, liczy się
jako ta sama; ta sama nazwa z innymi danymi (statystyki, umiejętności) ma
własną kartę „Nazwa (wariant N)”, tak też w liniach fal:

* pliki grupują etapy według kolejności fabuły, jak seria `fabula_PL`
  (Prolog → Canto I–X → Intervallo → Noce Walpurgii → inne wydarzenia →
  zestaw wspólny); tytuły części zgodne ze spisem `fabula_PL`;
* fale: `battle-story` (walka fabularna; id wiersza = id misji, w rozdziale 1
  wiersze są przesunięte o +1 — mapowanie kotwicami skryptów
  `TutorialRenewal_C_N` z E-025; etapy czysto fabularne jak 1-1 nie mają
  wiersza i nie renderują się wcale), uzupełniająco `battle-ab` — jego id NIE
  są id misji (podrozdział + porządkowy numer spotkania): pliki wydarzeń
  przypisywane po id etapu jak dotąd (poza wierszami będącymi wyłącznie
  węzłami map lochów);
* lochy (E-099): mapy `dungeonMap` (piętra → sektory → węzły) z walkami
  `battle-dungeon` (węzły `battle`/`hard_battle` — zwykli przeciwnicy) i
  `battle-ab` (`ab_battle`/`hard_ab_battle`/`boss`). Etap lochu:
  `entranceStory` `S<rozdział><nr>B` z tabeli `dungeon` (1-11, 2-19, 3-22,
  4-54, 5-39, 8-20), jedyny etap części pliku mapy (7-36) albo etap
  wydarzenia z miejscem „…던전” (5.5-12, 6.5-15); lochy wydarzeń bez etapu
  → osobny blok „### <nazwa z `DungeonName_Event`>” w części. W etapie:
  „Loch — walki” — „Spotkanie N · Walka / Trudna walka / Walka z Anomalią /
  Walka z bossem (piętro, sektor; ścieżka i z n)” z nazwą pomieszczenia
  (`DungeonNode*`) i falami, pod każdą walką karty nowych przeciwników.
  Sektor, którego węzły łączą się ze sobą, to łańcuch (bez „ścieżki”).
  Wydarzenia fabularne lochu (E-100): węzły `event` w kolejności mapy jako
  „Wydarzenie · <nazwa> (piętro, sektor; ścieżka)” — struktura z
  `abnormality-event` (`EVENT`: `actionEvent.eachOptionList`, `COIN_EVENT`:
  `personalityEvent.eventResults`), tekst `EVENT` z `ActionEvents*` (`name`,
  zapowiedź `subDesc`, `desc`, „Wybór N: `message`”, wyniki `result[]` — kilka
  = „Wynik 1/2…” wariantów losowych), `COIN_EVENT` z `AbEvents*` jak punkty
  wyboru (z Sukces/Porażka). Bez `messageDesc` (opis efektu), bez id;
  robocze notatki z Hangul pomijane. Dalsze wydarzenia (`nextEventID`) —
  „<nazwa> — ciąg dalszy (po wyborze „…” / po sukcesie / po porażce)”, każde
  raz; walki uruchamiane wyborem (`nextBattleID` w `battle-dungeon`,
  `battle-ab` lub `battle-story`) — „Walka po tym wyborze:” z falami i
  kartami nowych przeciwników, a wiersze `battle-ab` znikają z pul
  „Spotkania z Anomalią”.
  Spotkania z Anomaliami rozdziałów głównych spoza map → sekcja „Spotkania
  z Anomalią — Canto N” na końcu pliku rozdziału (E-025);
* karty bez technicznych identyfikatorów (E-023): nagłówki „Nazwa” zamiast
  „Nazwa — id NNN”; statystyki (poziom, HP z przyrostem, szybkość, sloty
  akcji, progi oszołomienia, poczytalność z progami Niskiego
  Morale/Paniki, typ paniki wg `PanicInfo`, odporności), efekty Niskiego
  Morale i Paniki, opis, umiejętności (grzech/typ/moc bazowa/moc
  monety/monety/cele per poziom; nazwy PL po E-022, także z
  `Skills_Tutorial`; „(bez nazwy)” gdy danych brak), pasywki wymieniane
  tylko gdy istnieją (bez pustych sekcji; E-101: bez pasywek z roboczymi
  notatkami KR „나오면 안되는 텍스트 (번역 x)”/„(미사용 패시브)”, których gra nie
  pokazuje); Anomalie z częściami
  (per część HP/odporności/opis/umiejętności);
* „Cechy” i Dziennik obserwacji (E-136, polecenie właściciela — braki wskazane
  jako „super istotne”): pierwszy wiersz tabeli karty to **Cechy** — tagi
  jednostki widoczne w grze po kliknięciu przeciwnika, z pól `unitKeywordList`
  i `associationList`: nazwy z tabel `UnitKeyword*` (`UnitKeyword_<KOD>` →
  np. „Zaułki”, „Palce”, „Sprzęt E.G.O”, „Sojusz Wyzwolenia Techniki”),
  przynależność `X_CORP` bez wpisu → „X Corp.”; kody bez nazwy w plikach gry
  (`SMALL`, `REGULAR`, `MERMAID`…) są techniczne — gra ich nie pokazuje, więc
  są pomijane; jednostka bez żadnego widocznego tagu ma „—”. Części Anomalii
  (anatomia) nie mają wiersza Cech. Pod opisem Anomalii sekcja **Dziennik
  obserwacji** (`AbnormalityGuides*`): wiersz `codeName · nazwa` (np.
  `F-04-03-04 · Jabłko Hebanowej Królowej`) i wpisy `storyList` po kolei
  („Wpis 1”, „Wpis 2”, … w kolejności poziomów — w grze odblokowywane po
  kolejnych walkach), na końcu poszlaka `clue`; **każdy wiersz wpisu w nowej
  linii przez jedno `\n`** — bez wolnych wierszy i bez twardych złamań, nawet
  gdy tekst gry dzieli zdania pustą linią (E-141, tak jak w fabule); pole `clue` ma w danych gry
  zwykle samą etykietę „Poszlaka” (realnych poszlak są 3) — taka etykieta się
  nie renderuje; klasa nieznana w grze (`??-??-??-??`, bez cyfr) i nazwa-zaślepka
  (`???`) są pomijane w tym wierszu (karta nad dziennikiem niesie nazwę
  jednostki), a klasa częściowo znana (`??-??-??-01`) zostaje jak w danych.
  **Klasa zagrożenia** stoi **poza tabelą**, w wierszu pod nazwą Anomalii
  (E-139): `WAW · F-04-03-04` — klasa z Kompendium (`ZAYIN`/`TETH`/`HE`/`WAW`/
  `ALEPH`, pole `classType`, dosłownie jak w danych, także zapis `ZYAIN`) i kod
  wpisu (`codeName`), tak jak w kartach E.G.O („`ZAYIN · Standard`”); kod bez
  cyfr (`??-??-??-??`, `-`) jest pomijany, więc zostaje sama klasa. Dotyczy
  każdej Anomalii w kartach, także tych o nazwie `Lobotomy E.G.O::…`;
  przeciwnicy i części Anomalii wiersza nie mają (classType mają tylko
  Anomalie). Dziennik jest wspólny dla wszystkich wcieleń tej Anomalii,
  więc pokazuje się w całości przy jej pierwszym wystąpieniu w części
  (114 bloków w 21 plikach — tylko tam występują Anomalie); wiersze-części mają w przewodniku tylko `desc`
  (nazwę części) i nie są dziennikami;
* punkty wyboru (E-096, E-099): pod opisem Anomalii sekcja „Punkty wyboru
  (wydarzenia wyboru)” — fabularne wydarzenia `AbEvents*`, **tylko
  narracja** (decyzja właściciela E-099): zapowiedź `prevDesc`, tekst
  `eventDesc` zwykłymi akapitami (bez cytatu „>”), `behaveDesc`,
  sukces/porażka; bez id technicznych i bez komunikatów efektów
  (`AbEventsResultLog*` nie trafia do Czytanki). `{0}` (Grzesznik wybrany do
  testu) → „Grzesznik” bez imienia: „Grzesznik {0}”/„Grzesznika {0}” → samo
  słowo, samodzielne `{0}` odmieniane heurystycznie (mianownik po granicy
  zdania/spójniku, celownik/miejscownik po przyimkach i czasownikach z
  listy, inaczej dopełniacz = biernik). Indeks: `abnormalityEventList`
  wiersza walki (`battle-ab`,
  `battle-story`), wydarzenie → jednostka `id // 100` (lub `// 10000`),
  inaczej pierwsza Anomalia walki; wydarzenia bez wiersza walki (wycięte,
  np. 800102 z zapowiedzią „백설 선택지 2 뜰 예정”) się nie renderują.
  E-102: lista walki miesza dwa rodzaje wydarzeń — typ z `abnormality-event`
  (`eventType`; wiersze `personalityEvent` bez typu = `COIN_EVENT`):
  `COIN_EVENT` z `AbEvents*` jak wyżej, `EVENT` z `ActionEvents*` (`desc`,
  „Wybór N: `message`”, wyniki `result[]`) z zapowiedzią `prevDesc` z
  `AbEvents*` (np. Canto I, Kalendarz Zagłady: „Jest wiele sposobów, by
  kogoś uspokoić”). Ciągi dalsze (`nextEventID`, także 2 → 3 …) wplecione
  pod wydarzeniem jak w lochach (wspólne `_chain_lines`), nie jako osobne
  punkty wyboru; nazwa z pierwszego ogniwa z sensowną nazwą (bez Hangul,
  CamelCase, „-” i nazwy jednostki), notatki „UNUSED TEXT”/„NIEUŻYWANY
  TEKST” pomijane;
* pule jednostek: tabele StaticData `enemy` i `abnormality-unit` poza
  proceduralnymi Lustrzanymi Lochami (`mirrordungeon*`, `schema-craft`,
  `shadowenemy`); jednostki nieoczekujące w żadnym etapie lądują w puli na
  końcu pliku swojej części; nieużywane jednostki `enemy.json` → plik
  `31_zestaw_wspolny_PL`;
* nazwy jednostek mapowane przez pole `nameID` (787 wrogów/anomalii +
  321 wierszy enemy); „jednostka NNNNN” = celowo nienazwane w danych
  (np. bestie Prologu 0-1: Panther/Lion/Wolf);
* mapowanie części na etapy z plików `StageNode*` (`StageNode1-N` = Canto N,
  `StageNode1-0` = Prolog, `StageNode91-N` = id 91NNxx); etykiety
  walpurgijskich/wydarzeniowych części zweryfikowane tytułami StageNode
  i spisem fabuły (tkt = Czas zabijania czasu, mowe = Warp Express,
  ycgd = Poświęcić ciało, twth = Splatanie nici, exme = Pamięć
  doświadczeń, 91-14/91-24 = Okresowe badania LCB).

## Odtworzenie

```sh
python tools/story_index.py                       # index/ → wiedza/indeks_fabuly.json
python tools/build_czytanki.py --jezyki en kr     # → czytanki/{fabula,plik_ID}_{EN,KR}/
```

W Gicie są wersje EN/KR tylko fabuły i pliku ID; pozostałe serie istnieją
wyłącznie po polsku. Wejściem EN/KR jest `index/` ([INDEX_FORMAT.md](INDEX_FORMAT.md)).

Wszystkie serie PL (sześć: fabuła, plik ID, E.G.O, META, Historie
Grzeszników, deploymenty) buduje **jedno polecenie** (E-088):

```sh
python tools/build_czytanki.py                                        # 6 serii PL
python tools/build_czytanki.py --zip dist/LCB_Czytanki_PL_<data>_vN.zip  # + archiwum do wydania
python tools/build_czytanki.py --jezyki en kr                         # fabuła i plik ID EN/KR
```

Narzędzie buduje paczkę `Lang/Polski` z repozytorium (`build_lang.py
--unpack-to`, fallback EN wbudowany per wpis), składa z niej snapshot
`build/czytanki/snapshot/{pl,en,kr}` (ignorowany, w pełni regenerowalny;
`en`/`kr` = kopie `index/localize`) i uruchamia buildery serii zawsze z
jawnymi argumentami (wywołanie buildera bez argumentów pisze serię EN).
Dawny ręczny snapshot `local/cz_snapshot/` nie jest już potrzebny.
