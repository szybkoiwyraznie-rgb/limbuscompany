# Dziennik eksperymentów

Każdy wpis: data, rodzaj (**fakt ze źródła / test syntetyczny / test na
kopii plików / test w grze**), wejście (build, SHA-256), metoda, wynik z
liczbami, ograniczenia. Bez tekstów gry i prywatnych ścieżek. Najnowsze na dole.

## E-001 · 2026-11-25 · rozpoznanie źródeł (fakt ze źródła)

- Oficjalne ogłoszenie Custom Language (Steam, 2025-03-31): położenie
  `Localize/{kr,en,jp}`, struktura `Lang/<Nazwa>/`, prefiksy usuwane, `Font/`,
  `config.json`. Szczegóły: [FEASIBILITY.md](FEASIBILITY.md).
- Publiczna paczka FR (`Eden-Office/LimbusCompanyBusFR`, commit `fcefec1`):
  2423 pliki JSON, ~34 MB, korzeń `{"dataList": […]}`; StoryData 999 plików.
- Polska paczka fanowska (`Echodial/…`, commit `12a3ebe`): 1980 plików,
  `lang` = `Polish`, `Font/replacement_map.json`. Tylko analiza techniczna.
- Dysk właściciela: wyszukiwanie nazw zawierających „Limbus” — 0 plików.
- Ograniczenie: to układ paczek fanowskich, nie oryginalnego `Localize`;
  struktura źródła do potwierdzenia na pierwszej paczce.

## E-002 · 2026-11-25 · zbieracz na Windows CI (test syntetyczny)

- Wejście: sztuczna instalacja z wymyślonymi plikami (`tests/synthetic_localize.py`),
  ścieżki z polskimi znakami, spacjami i nawiasami; Windows PowerShell 5.1 na
  `windows-latest`, Python 3.11 i 3.12.
- Pierwszy przebieg (commit `a989822`): 5/5 testów integracyjnych **nie
  przeszło** — `Get-FileHash` „nie jest rozpoznany” (cmdlet z modułu
  skryptowego `Microsoft.PowerShell.Utility.psm1`; PSModulePath na runnerze
  wskazuje moduły PowerShell 7). Ten sam problem może wystąpić u gracza.
- Poprawka (commit `dd45626`): SHA-256 przez .NET
  (`System.Security.Cryptography.SHA256`); test zakazujący cmdletów z modułów
  skryptowych. Wynik: wszystkie 4 zadania CI (Ubuntu/Windows × 3.11/3.12) zielone,
  w tym: pełne zbieranie tylko do odczytu, BAT z przeciągniętym folderem,
  brak języka → kod 2 i stan `partial`, wykrycie gry przez bibliotekę Steam
  i `appmanifest_1973530.acf`, kolejne uruchomienia bez nadpisania.
- Ograniczenie: nie uruchomiono na prawdziwej grze ani u właściciela.

## E-003 · 2026-11-25 · dostarczenie zestawu przez Dysk (test na kopii)

- `python tools/build_collector_kit.py` → `LCB_ZBIERZ_DANE.zip`, 29 652 B,
  SHA-256 `f12f73d4d4d5496ecca9518cff7b1589ff6a25319443402f299d8b7a4426656c`,
  członkowie: `CZYTAJ_TO.txt`, `URUCHOM.bat`, `zbierz.ps1`.
- Utworzono folder Dysku „Limbus Company” i wgrano zestaw konektorem; Dysk
  zwraca ten sam rozmiar i `sha256Checksum` — bajty nienaruszone. (W WWM
  konektor odrzucał ZIP z `.ps1`; tutaj nie.)
- Ograniczenie: nie sprawdzono, czy Windows/przeglądarka u właściciela nie
  zablokuje pobranego ZIP-a; BAT i tak zdejmuje znacznik pobrania z `*.ps1`.

## E-004 · 2026-11-25 · przegląd projektów społeczności i lustro oryginału (test na kopii plików)

- **Wejście:** publiczne repozytoria GitHub (lista i licencje w
  [PRIOR_ART.md](PRIOR_ART.md)); lustro oryginalnych plików
  `LocalizeLimbusCompany/LocalizeLimbusCompany` commit `231a8bc` (foldery
  `EN/ KR/ JP/`, ostatnia zmiana `KR/` 2026-08-06); biblioteka fabuły
  `retcons/limbus-storylogs` commit `c530489`. Wszystko lokalnie, wyniki
  pośrednie w ignorowanym `local/survey/`. Build Steam lustra **nieznany**.
- **Inspekcja** (`tools/inspect_localize.py`, 2,6 s): 2090/2074/2116 plików
  en/kr/jp, 0 błędów parsowania, 214 110 / 213 387 / 214 929 tekstów;
  2059 ścieżek wspólnych dla trzech języków; adresy `en`↔`kr`: 213 359
  wspólnych, 123 tylko `en`, 28 tylko `kr`. Pełna tabela:
  [FORMAT_LOCALIZE.md](FORMAT_LOCALIZE.md).
- **Znaczniki** (skrypt jednorazowy, lista nazw znaczników TMP): 22 603 / 18 452
  znaczników en/kr, 52 415 / 50 483 słów kluczowych `[…]` (963 różne),
  3050 / 3027 zmiennych `{n}`. Zbiory tokenów KR = EN w 22 921 tekstach,
  różne w 3474 (~13%). Ogólny wzorzec `<…>` dawał fałszywe trafienia w 3190
  tekstach dialogów — odrzucony.
- **Adresowanie:** przy kluczu tylko `id` 31 778 z 229 413 niepustych tekstów
  EN (13,9%) miało adres pozycyjny `[#i]`; po dodaniu `key`/`level`/`abilityID`
  (`c1ac5e0`) — 19 177 (8,4%). Reszta to głównie monety umiejętności.
- **Kolejność fabuły** (`tools/story_order.py` → `wiedza/kolejnosc_fabuly.json`):
  34 strony, 728 z 922 plików StoryData przypisane; reguła nazw
  `S < nD < E…; numer; B < I < A` zgodna dla 685 z 694 sąsiednich par.
- **Czcionki** (`fontTools`, pliki z publicznych paczek): Mikodacs i
  Pretendard z paczek PL (`Echodial`), IT (`louzhee`), FR (`Eden-Office`) i
  RCR — wszystkie mają 18/18 polskich liter; licencja w pliku: SIL OFL 1.1
  (Mikodacs: gluk, Reserved Font Name „Mikodacs”). `replacement_map.json`
  paczki PL: 5 czcionek × 203 znaki, w tym 66 cyrylicy i **0 polskich liter**.
- **Świeżość luster:** TW `story-data` i `x1bViolet/Limbus-Localization-Files`
  — ostatni commit 2026-11-19; lustro LLC — 2026-08-06 (nieaktualne,
  niepełne: 2090 plików EN wobec 2406 w TW).
- **Ograniczenia:** to nie są pliki właściciela ani bieżący build; liczby
  służą do projektu narzędzi, nie jako fakty o wersji gry. Wynik czcionek nie
  mówi, czy gra poprawnie wyrenderuje polskie znaki — to rozstrzygnie test w
  grze.

## E-005 · 2026-11-25 · źródła kontekstu: chronologia, etapy, mówcy, statystyki (test na kopii plików)

- **Wejście (lokalnie, D-06):** lustro TW `LimbusTraditionalMandarin/story-data`
  commit `f218bbec` (2026-11-19; `kr/ en/ jp/`, 1002 pliki StoryData) oraz
  `StaticData/static-data` z `LEAGUE-OF-NINE/OpenLethe` commit `8f24cba`
  (dane 2026-11-12; ~2340 plików JSON, część z BOM, jeden z przecinkiem przed
  `]`). Build Steam **nieznany**.
- **Chronologia:** `storytheater-main` (Canto: rozdział → lista scen w
  kolejności menu gry, węzeł etapu, `Before`/`After`/`Inter`) i
  `storytheater-other` (Intervalla i opowiadania z `sortingOrder` i warunkiem
  odblokowania). Do tego `StageChapterText` (Localize: kolejność rozdziałów z
  datą w świecie gry), `story` (etap → scena bieżącego Canto), `battle-story`
  i `battle-ab` (sceny w trakcie walki: `enter` → `others` → `exit`),
  `RPGSystem/EndingRoute*` (trasy Canto X), `storytheater-personality`
  (historie Identity).
- **Wynik** (`tools/story_index.py` → `wiedza/indeks_fabuly.json`): 36
  rozdziałów, 808 scen (667 z Teatru, 5 z etapów, 82 z walk, 54 z reguły nazw),
  184 historie Identity, 11 bez miejsca (`E000X`–`E003X`, `RPG1`,
  `S9991B`/`S9992B`). **Kolejność 34 rozdziałów wspólnych ze storylogs (E-004)
  identyczna**; doszły Canto X i 10. Noc Walpurgii. Canto VII nie ma wpisu w
  `StageChapterText` — ustawione wyłącznie z warunków odblokowania (przed
  opowiadaniem odblokowywanym przez Canto VII), zgodnie ze storylogs.
- **Kontekst sceny:** wiersz StoryData = `content` + opcjonalnie `model`
  (koreański klucz postaci → `ScenarioModelCodes`: imię), `teller` (imię
  wyświetlane, np. „???”), `title` (**epitet mówcy**, nie tytuł sceny),
  `place` (zmiana miejsca; 147 razy liczba zamiast tekstu — pomijane). Tytuły,
  miejsca i opisy etapów: `StageNode*`; motta rozdziałów:
  `StoryTheaterMain`. EN↔KR: wiersze parują się po `id` (1 plik z różnicą:
  `P10511`).
- **Statystyki Identity:** `personality` (HP + przyrost, szybkość per
  ulepszenie, poziom obrony, odporności, progi Stagger, grzech, słowa
  kluczowe), `skill` (moc bazowa, moc i liczba monet, grzech, typ ataku per
  ulepszenie — kolejne ulepszenia nadpisują tylko zmienione pola),
  `personality-passive` + `passive` (pasywki i wymagania). Opisy z Localize
  (`Skills_personality-NN`, `Passives`, `Bufs`/`SkillTag`/`BattleKeywords`
  dla `[Słów]`, `IntroduceCharacter`, `PersonalityVoiceDlg`).
- **Prototypy** (testy syntetyczne `tests/test_story_tools.py`):
  `tools/build_reading.py` (36 Czytanek EN, Prolog + Canto I KR),
  `tools/build_profiles.py` (12 plików ID), `tools/build_package.py`
  (`plik_dla_tlumacza_v1.zip`: 1001 scen, 63 010 elementów, 60 362 do
  przetłumaczenia, 1529 napisów słownika, limit kwestii 340 = 99,9. centyl
  długości EN; 4 897 791 B, SHA-256 `1a0b02f1…1c39`). Próbki na Dysku
  właściciela (folder „Limbus Company”): `LCB_PROBKI_2026-11-25.zip`
  (2 083 386 B, `edd13310…89df`) i `plik_dla_tlumacza_v1.zip`.
- **Ograniczenia:** dane z luster, nie z paczki właściciela; w Canto X
  kolejność scen tras wynika z numeracji plików; limit 340 to miara z
  danych, nie test w grze; nazwy przynależności (`MOLAR`) bez tłumaczenia w
  danych — pokazywane jako klucz.

## E-006 · 2026-11-25 · teksty gry w repozytorium: `index/` i `czytanki/`

- **Powód:** korekta właściciela — teksty gry mają być w repozytorium jako
  JSON/MD (jak w WWM i SRW), binaria nigdy. Wcześniejsze D-06 i raport E-005
  mówiły błędnie „bez tekstu gry w repo” (lekcja 29).
- **Narzędzie:** `tools/import_data.py` kopiuje pliki JSON bajt w bajt do
  `index/localize/<lang>/` i `index/static-data/<tabela>/`, zapisuje
  `index/MANIFEST.json` (źródło, liczby, SHA-256). Generatory domyślnie
  czytają `index/`; Czytanki i pliki ID trafiają do `czytanki/`.
- **Liczby:** `localize/kr` 2449 plików / 24 594 177 B (SHA-256 katalogu
  `7762f110…77bb`), `localize/en` 2406 / 25 492 917 B (`1958134f…91ea`) z
  lustra TW @ `f218bbec`; `static-data` 12 tabel, 1153 pliki / 21 620 590 B z
  OpenLethe @ `8f24cba5`. Największy plik < 5 MB. `czytanki/`: 2 × 37 plików
  fabuły (spis + 36 rozdziałów) i 2 × 12 plików ID.
- **Zmiana w indeksie fabuły:** 1001 plików StoryData zamiast 1002 —
  `S1002A` istnieje w lustrze tylko po japońsku (bez KR/EN), a JP nie jest
  kopiowany. Reszta indeksu bez zmian; `zrodla` podaje teraz opis z manifestu
  zamiast commitu katalogu.
- **Kontrola:** `diff -r` lustra z `index/localize/kr` — identyczne;
  ponowny import daje ten sam manifest; `.gitattributes` wyłącza konwersję
  końców wierszy w `index/localize` i `index/static-data` (28 plików z BOM
  zostaje nietkniętych).

## E-007 · 2026-11-25 · pierwsza paczka ze zbieracza właściciela: Steam build `26652290` (fakt ze źródła)

- **Wejście:** `LCB_DANE_20261125_190908_2e6403.zip` (19 086 393 B,
  SHA-256 `169c774e771dcb58f5bcd0fb2a57b230d179b2921a959aab285a49d403036f90`),
  zebrany narzędziem `LCB_ZBIERZ_DANE 1.0.0` na instalacji właściciela.
  `status = complete`, `problems = 0`, `skipped = 0`, build Steam
  **`26652290`**, `app.info` = `ProjectMoon` / `LimbusCompany`.
- **Walidacja** (`tools/validate_collector_return.py`): `passed`; 7320 plików
  zadeklarowanych i zgodnych po SHA-256 (`Localize`: 2449 `kr`, 2406 `en`,
  2464 `jp`; 1 × `app.info`; 0 × `Lang/config.json` — brak zainstalowanej
  paczki językowej), 78 813 543 B ładunku. `INWENTARZ.jsonl`: 9136 wpisów
  (7322 w `LimbusCompany_Data/Assets`, 1746 w `StreamingAssets` — banki FMOD
  `.bank` i konfiguracja usług; w katalogu instalacji Steam nie ma luźnych
  plików `StaticData`).
- **Import** (`tools/import_data.py` → `index/localize/`):
  `kr` — 2449 plików / 25 222 309 B (SHA-256 katalogu `7adf1c18…f832`);
  `en` — 2406 plików / 26 225 485 B (`12c225b0…892b`).
- **Porównanie z lustrem TW (`f218bbec`):** `git diff --ignore-space-at-eol`
  na całym `index/localize/` daje **0 różnic** — liczba plików, nazwy i cała
  treść JSON w `kr` i `en` są w 100% identyczne z buildem Steam `26652290`;
  różnica rozmiaru bajtowego (+628 132 B w `kr`, +732 568 B w `en`) wynika
  wyłącznie z zachowania oryginalnych końców linii CRLF z gry (lustro Git
  miało LF). Przebudowa `wiedza/indeks_fabuly.json` aktualizuje metadane
  źródła; wygenerowane `czytanki/` nie zmieniają ani jednego znaku.
- **Ograniczenia:** `StaticData` pochodzi nadal z lustra OpenLethe (`8f24cba5`),
  ponieważ gra nie trzyma `StaticData` jako luźnych JSON-ów w katalogu Steam.

## E-008 · 2026-11-25 · kompletny pakiet dla tłumacza 100% gry (`sceny.zip` + `widoki.zip`, build `26652290`) (fakt z pomiaru)

- **Cel:** rozszerzyć `tools/build_package.py` (z nowym modułem
  `tools/package_views.py`) tak, aby pakiet dla tłumacza obejmował **100%
  tekstów do lokalizacji** w całym `index/localize/{kr,en}` (zarówno `StoryData/`,
  jak i wszystkie 1458 pozostałych plików logicznych), z maksymalnym kontekstem
  z `index/static-data/`.
- **Rozpoznanie pól niefabularnych (1458 plików logicznych: 1401 wspólnych,
  47 tylko w `kr`, 10 tylko w `en`):**
  - łącznie **103 871** niepustych liści tekstowych podlegających lokalizacji
    (`103 476` w obu językach, `299` tylko w `kr`, `96` tylko w `en` — m.in.
    sztandary i bilety z sezonów 5–6 oraz 3 przydomki w `ScenarioModelCodes`);
  - pola nietłumaczone (identyfikatory, kolory hex, assety, kody klasyfikacji
    Anomalii `codeName`, warunki techniczne `usage`, wykonawcy `songWriter`,
    daty `timeline`, puste `undefined = "-"`): potwierdzono **0 różnic** między
    `kr` a `en` w całym korpusie;
  - w `BgmLyrics/*` (6 plików z tagami stylu) `kr` używa arkusza czcionki
    `<style="DKR_…">` / `<style="dkr…">`, natomiast `en` łacińskiego
    `<style="DEN_…">` / `<style="den…">` — narzędzie podaje w `tokeny:` styl
    łaciński z `en` wraz z jawną uwagą dla tłumacza.
- **Grupowanie kontekstowe i deduplikacja:**
  - złączenie identycznych napisów pomiędzy poziomami ulepszeń 1–4 tej samej
    umiejętności (`Skills*`) redukuje 28 832 liści do 21 354 elementów (−7478
    duplikatów ulepszeń) przy zachowaniu pełnej listy adresów JSON w `źródło:`;
  - powtarzalne pola mówców poza `StoryData/` (`RPGSystem/*.speaker`: 5989
    wystąpień → 106 unikalnych mówców; `AbDlg_*.teller`: 169 wystąpień → 23
    unikalnych mówców) trafiają do `mowcy-rpg-i-anomalii.md`, a w dialogach są
    wyświetlane jako etykieta mówcy;
  - uzupełniono również 80 liści tylko-EN (`title`, `teller`, `place`) w
    `StoryData/` w słowniku `mowcy-i-miejsca.md` (1533 pozycje zamiast 1529).
- **Wynik (`plik_dla_tlumacza_v2.zip`):** 11 449 704 B, SHA-256
  `9bb4dcad41ffebf64e3fb6547c894b4d17a4608a27afc2901f38d851551a5006`
  (deterministyczny bit w bit w dwóch niezależnych przebiegach):
  - `sceny.zip`: 68 plików `.md` (max 7998 linii), 1001 scen, 63 010 elementów,
    60 362 do przetłumaczenia + 1533 pozycje słownika mówców/miejsc;
  - `widoki.zip`: 104 pliki `.md` (max 6340 linii, 0 plików w awaryjnym dziale
    `09_pozostale`), 93 069 elementów, 68 148 unikalnych do przetłumaczenia;
  - niezależny audyt round-trip adresów `źródło:` + `słownik:` potwierdza
    pokrycie `103 871 / 103 871` liści JSON (`missing = 0`, `duplicates = 0`).

## E-009 · 2026-11-25 · `import_zwrotki.py`, `build_lang.py` i paczka diagnostyczna `Polski` dla buildu `26652290` (test syntetyczny + test na kopii plików)

- **Cel:** domknąć techniczny rurociąg od zwrotki tłumacza do gotowego archiwum
  `LimbusCompany_Data/Lang/` (D-09: `lang = Polski`, O-01 zamknięte; O-04
  zamknięte) oraz zbudować deterministyczną paczkę diagnostyczną Etapu 3 pod
  test w grze (O-03).
- **Ustalenia podczas walidacji na pełnym korpusie (`157 612` pozycji pakietu):**
  - doprecyzowano wyrażenie regularne znaczników TMP (`TMP_TAG`), aby
    jednoliterowe znaczniki (`<i>`, `<b>`, `<u>`, `<s>`) nie przyjmowały spacji
    po nazwie — eliminuje to fałszywe trafienia na kwestiach Dantego w nawiasach
    `<I …>` (w tym po polsku `<I wtedy…>`);
  - w `<ruby=…>…</ruby>` (np. `StoryData/S830B.json`) odczyt wewnątrz atrybutu
    podlega tłumaczeniu — bramka sprawdza zbalansowanie i niepusty odczyt zamiast
    wymuszać koreański tekst atrybutu;
  - w 27 plikach `StoryData/` (690 wierszy bez pola `id`, m.in. `S202A` oraz 8
    historii Identity `P10210`–`P11110`) oraz 2 plikach ze zduplikowanym `id`
    (`S737B`, `P10916`) poprawiono parowanie `Story.pair()` na `list_row_steps`,
    zachowując w `import_zwrotki.py` pełną zgodność wsteczną z
    `plik_dla_tlumacza_v2.zip` (przebieg kontrolny na archiwum `v2`:
    `169` plików `.md`, `157 612` pozycji, `0` błędów).
- **Wynik (`LCB_TEST_DROGI_Polski_26652290.zip`):**
  - `python3 tools/build_lang.py --probe` → 6 204 533 B, SHA-256
    `b897db11f3c2e2bc57da8e81e0c488397750413d7f1e1b8adcd20ed82bbff292`
    (identyczny bit w bit w dwóch przebiegach);
  - zawartość: `LimbusCompany_Data/Lang/config.json` (`{"lang": "Polski",
    "titleFont": "", "contextFont": ""}`), `2406` plików JSON w
    `LimbusCompany_Data/Lang/Polski/` (`191 140` liści tekstowych z fallbackiem
    EN, `100%` zgodności zbiorów adresów ze źródłem `Localize/en`), `4` pliki ze
    znacznikiem diagnostycznym `ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ` (`10` liści:
    `LoginUIText.json :: switch_allcacheclear`, `MainUIText.json ::
    mainui_main_button1/2`, `StoryData/S001B.json :: id=0`, `Skills.json ::
    id=1010101`), `INSTRUKCJA.txt` oraz `MANIFEST.json`;
  - archiwum wgrano na Dysk właściciela (suma SHA-256 potwierdzona po stronie
    Dysku).
- **Ograniczenia:** to jest wynik testów syntetycznych i walidacji na kopii
  plików gry z buildu `26652290` — rzeczywiste uruchomienie gry po polsku oraz
  poprawność wyświetlania 18 polskich znaków w domyślnej czcionce wymagają
  potwierdzenia przez właściciela w grze (*test w grze*, O-03).

---

### E-010 · 2026-11-25 · Pierwszy test w grze paczki diagnostycznej (`v.1.119.1`) i korekta `Lang/config.json`

- **Rodzaj dowodu:** **test w grze** (dwa zrzuty ekranu od właściciela z wersji
  `v.1.119.1`, build Steam `26652290`) + analiza formatu + **test syntetyczny**
  i **walidacja na kopii plików** dla poprawionej paczki `v2`.
- **Obserwacja z gry (`LCB_TEST_DROGI_Polski_26652290.zip`, v1):**
  - na ekranie tytułowym (`v.1.119.1`, lewy dolny róg) obok przycisku
    `Clear all caches` pojawił się przycisk **`Select Custom Language`**
    (`custom_localize_button` w `LoginUIText.json`), nieobecny w czystej
    instalacji — potwierdza to w 100%, że katalog
    `LimbusCompany_Data/Lang/Polski/` został rozpakowany we właściwe miejsce i
    wykryty przez grę (obala też wcześniejsze założenie, że przycisk pojawia się
    dopiero przy ≥2 językach);
  - mimo obecności 3-kluczowego `LimbusCompany_Data/Lang/config.json`
    (`{"lang": "Polski", "titleFont": "", "contextFont": ""}`) gra przy
    pierwszym uruchomieniu wyświetliła czysto angielskie napisy (`Clear all
    caches`, w lobby `Window` / `Sinners` / `Drive` / `Theater` / `Extract` /
    `Dispense`) bez znaczników `[PL: ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ]`.
- **Diagnoza techniczna:**
  1. W pełnym schemacie `LimbusCompany_Data/Lang/config.json` używanym przez
     grę i aktywne paczki dla `v.1.119.1` (`Limbus-RU-Full`, `LimbusCompanyBusFR`,
     `LocalizeLimbusIT`, `LLC_MOD_Toolbox`, `LLC-update-tool`) występują **5
     kluczy**: `lang`, `titleFont`, `contextFont`, `samplingPointSize` (`78`)
     oraz `padding` (`5`). Pominięcie `samplingPointSize` i `padding` daje w
     deserializacji C# wartość `0` dla parametrów atlasu SDF czcionki TMP.
  2. Zgodnie z oficjalnym komunikatem gry (`LoginUIText.json ::
     custom_localize_desc`: *„※ Restart the game to apply the language change.”*)
     oraz instrukcjami instalacji dla `v.1.119.1`, przy pierwszej instalacji
     wybór języka przyciskiem **`Select Custom Language` → `Polski`** na ekranie
     tytułowym i restart gry aktywuje język na stałe dla kolejnych uruchomień.
  3. Przy okazji wykryto i naprawiono w `_discover_fonts()` (`tools/build_lang.py`)
     wpisywanie ścieżki `Font/Title/<plik>` do `titleFont`/`contextFont` w
     `config.json` — w Limbus Company pola te pozostają pustymi ciągami `""`,
     gdyż silnik sam skanuje `Lang/<lang>/Font/Title/` i `Font/Context/`.
- **Wprowadzone poprawki i wynik walidacji (`v2`):**
  - zaktualizowano `tools/build_lang.py` (pełny 5-kluczowy `Lang/config.json` z
    `samplingPointSize: 78`, `padding: 5`, obsługa slotów `Font/Title` i
    `Font/Context`, poprawiona `INSTRUKCJA.txt` wskazująca lewy dolny róg oraz
    jednorazowy wybór `Select Custom Language` → `Polski` + restart);
  - dodano test syntetyczny `test_optional_font_slots_keep_five_key_config`
    (`58/58` testów zielonych);
  - zbudowano i wgrano na Dysk właściciela `LCB_TEST_DROGI_Polski_26652290_v2.zip`
    (`6 204 710` B, SHA-256 `e63b43c536b75db3d2ee0da1c56d5784922ed4a7a4b97e08bb536013c6537673`,
    suma SHA-256 potwierdzona po stronie Dysku).
- **Ograniczenia:** wykrycie folderu `Lang/Polski/` przez grę jest już
  potwierdzone *testem w grze*, natomiast sprawdzenie wszystkich 18 polskich
  liter (`ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ`) w domyślnej czcionce (zamknięcie O-03) wymaga
  wybrania `Select Custom Language` → `Polski` i restartu gry przez właściciela.

---

### E-011 · 2026-11-25 · Drugi test w grze (`v.1.119.1`): wymagalność `Font/{Context,Title}` i dołączenie niemodyfikowanych czcionek SIL OFL 1.1 (`v3`)

- **Rodzaj dowodu:** **test w grze** (dwa kolejne zrzuty ekranu od właściciela z
  `v.1.119.1`, build Steam `26652290`: ekran tytułowy i lobby po wcześniejszym
  wybraniu `Polski` w `Select Custom Language`) + porównanie 1:1 z aktywnymi
  paczkami `v.1.119.1` + weryfikacja tablic OpenType `cmap` + **test
  syntetyczny** (`59/59`).
- **Obserwacja z gry:**
  - właściciel zgłosił *„Bez zmian. Polski wybrałem wcześniej.”* — mimo że sama
    gra zapisała już wybór `Polski` w `LimbusCompany_Data/Lang/config.json`, przy
    kolejnym uruchomieniu zarówno ekran tytułowy (`Clear all caches`, `Select
    Custom Language`), jak i lobby (`Window`, `Sinners`, `Drive`, `Theater`,
    `Extract`, `Dispense`) pozostały w 100% po angielsku.
- **Diagnoza przyczyny źródłowej (100% pewności):**
  1. Porównanie drzewa naszego `index/localize/en` z działającą na `Ver. 1.119.1`
     paczką `Slavuck/Limbus-RU-Full` wykazało **2406 / 2406 identycznych ścieżek
     plików JSON** (`0` brakujących, `0` nadmiarowych), identyczne kodowanie
     UTF-8 bez BOM oraz identyczny 5-kluczowy `config.json` (`titleFont: ""`,
     `contextFont: ""`, `samplingPointSize: 78`, `padding: 5`).
  2. Sprawdzenie 13 niezależnych paczek Custom Language (`LocalizeLimbusCompany`,
     `LimbusTraditionalMandarin`, `Limbus-RU-Full`, `LimbusCompanyRuMTL`,
     `LimbusCompanyBusRUS`, `Divine-Company`, `RCR`, `LimbusCompanyBusFR`,
     `LocalizeLimbusIT`, `Uniao_LimbusCompanyPT-BR`, `CLT-District_Limbus-Brasil`,
     `LocalizeLimbusTH`, `Echodial`), oficjalnych ogłoszeń Project Moon z
     `2025-03-31` i `2025-04-16` (`1.74.0`) oraz walidatorów instalatorów
     (`KIDJourney/LimbusLLmTranslate`, `lightsing/llc-rs`) wykazało **jedyną
     różnicę**: `LimbusCompany_Data/Lang/<lang>/Font/Context/` (z niepustym
     plikiem `.ttf`/`.otf`) oraz `Font/Title/`. Bez tych katalogów i czcionek
     `CustomLanguageManager` w `v.1.119.1` przerywa inicjalizację własnego
     języka (przypadek rezerwowy przewidziany w [LANG_FORMAT.md](LANG_FORMAT.md):
     *„gdyby brakowało znaków albo gra wymagała pliku”*).
- **Dobór i weryfikacja czcionek (`assets/fonts/`, SIL Open Font License 1.1):**
  - `assets/fonts/Context/Pretendard-Regular.ttf` — oficjalny, w 100%
    niemodyfikowany plik z `orioncactus/pretendard` v1.309 (`2 725 828` B,
    SHA-256 `6d0af5258997aec7354a6e340fc2325ba321c410ca48b3af858c8c3d6e92a324`,
    `14 336` punktów kodowych w `cmap`, `18/18` polskich liter i `8/8` znaków
    polskiej typografii `„”«»–—…•`);
  - `assets/fonts/Title/Mikodacs.otf` — oryginalny, w 100% niemodyfikowany plik
    polskiego projektanta Grzegorza Luka (`gluk`, `glukfonts.pl`), v0.28
    (`110 228` B, SHA-256 `d685ef7fb3b0c88a8c830fb664079d30bacfb5a5dbb0d58d6170f732391b8d30`,
    `910` punktów kodowych w `cmap`, `18/18` polskich liter i `8/8` znaków
    polskiej typografii; brak jakichkolwiek modyfikacji zachowuje pełną zgodność
    z zastrzeżoną nazwą `Mikodacs` w SIL OFL 1.1);
  - pełne teksty licencji (`OFL-Pretendard.txt`, `OFL-Mikodacs.txt`) zapisano w
    `assets/fonts/` oraz w katalogu `LICENCJE_CZCIONEK/` każdego budowanego
    archiwum `.zip`, natomiast do `LimbusCompany_Data/Lang/<lang>/Font/{Context,Title}/`
    trafiają wyłącznie pliki `.ttf`/`.otf`.
- **Zmiany w generatorze i wynik budowy (`v3`):**
  - `tools/build_lang.py` domyślnie czyta `assets/fonts/` i wymaga niepustych
    czcionek `.ttf`/`.otf` w `Font/Title/` i `Font/Context/` (błąd zatrzymuje
    budowę); test `test_repository_ofl_fonts_cover_all_polish_glyphs` sprawdza
    tablice `cmap` obu czcionek w CI (`59/59` testów zielonych);
  - zbudowano i wgrano na Dysk właściciela `LCB_TEST_DROGI_Polski_26652290_v3.zip`
    (`7 430 569` B, SHA-256 `fe359fcd6a6898983a0c7accba8847ba2df7ef836b1c68e5638f0ead3ffb1ff1`).
- **Ograniczenia:** wymóg obecności `Font/{Context,Title}` został potwierdzony
  *testem w grze*, a pokrycie `18/18` polskich znaków zweryfikowano na tablicach
  `cmap`; ostateczne zamknięcie O-03 nastąpi po potwierdzeniu przez właściciela
  uruchomienia i wyglądu znaków w grze na paczce `v3`.

---

### E-012 · 2026-11-25 · Trzeci test w grze (`v.1.119.1`): pełne potwierdzenie end-to-end i 18/18 polskich znaków (`O-03` → `D-10`) + narzędzie aktualizacji `audit_update.py`

- **Rodzaj dowodu:** **test w grze** (zrzut ekranu od właściciela z wersji
  `v.1.119.1`, build Steam `26652290`, po rozpakowaniu
  `LCB_TEST_DROGI_Polski_26652290_v3.zip` z komentarzem *„i teraz działa”*) +
  **test syntetyczny** dla `tools/audit_update.py` (`60/60`).
- **Wynik w grze:**
  - gra wystartowała od razu w wybranym wcześniej języku `Polski` bez żadnych
    dodatkowych czynności;
  - przycisk na ekranie tytułowym wyświetlił napis
    **`Clear all caches [PL: ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ]`** w kroju `Mikodacs`
    Grzegorza Luka — wszystkie **18/18 polskich znaków diakrytycznych** (małych
    i wielkich, w tym ogonki `ą ę Ą Ę`, kreski `ć ń ó ś ź Ć Ń Ó Ś Ź`, `ł Ł` i
    kropka `ż Ż`) wyrenderowało się ostro, bez kwadratów i artefaktów SDF;
  - **obserwacja praktyczna dotycząca limitów długości w UI:** sztucznie
    wydłużony do `42` znaków napis diagnostyczny wyszedł poziomo poza stałą
    ramkę przycisku `switch_allcacheclear` (oryginał EN ma `16` znaków, brak
    auto-zmniejszania czcionki na tym przycisku), co potwierdza w praktyce
    zasadność podawanych w pakiecie limitów długości znaków `limit:` na polach
    interfejsu.
- **Domknięcie Etapu 6 (`tools/audit_update.py`):**
  - dodano `tools/audit_update.py` porównujący dwa snapshoty `Localize` (katalog
    `index/localize` lub archiwum `LCB_DANE_*.zip` ze zbieracza) po stabilnych
    identyfikatorach JSON, raportujący dodane/zmienione/usunięte pliki i liście
    w `kr` i `en`, sprawdzający wpływ łatki na wpisy w `tlumaczenie/`
    (`preserved`, `stale_kr_changed`, `orphaned_removed`) oraz budujący
    deterministyczny pakiet uzupełniający `--delta-out` (z zachowaniem nowych,
    jeszcze nieindeksowanych scen `StoryData/*.json` w `pozostale.md` i
    wstępnym wypełnieniem niezmienionych linii `PL:` jako kontekstu).

---

### E-013 · 2026-11-26 · Czwartkowa aktualizacja gry (`26652290` → `26917622`): import `index/localize` i deterministyczny pakiet przyrostowy (`pakiet_przyrostowy_26652290_do_26917622.zip`)

- **Rodzaj dowodu:** **test na kopii plików z gry właściciela** + **test syntetyczny** (`61/61`).
- **Wejście:** `LCB_DANE_20261126_094359_ef145d.zip` (`19 234 825` B, SHA-256
  `28f53cdbd6bd8b144ff48a5dd84ecd76bbcea5e90bdbf44db24069f005badfa8`; walidacja
  `tools/validate_collector_return.py`: `status = complete`, `problems = 0`,
  `skipped = 0`, `buildid = 26917622`; pliki `Localize`: `2 464` `kr`, `2 421`
  `en`, `2 481` `jp`; zebrany `Lang/config.json` potwierdza aktywny profil
  `{"lang": "Polski", "titleFont": "", "contextFont": "", "samplingPointSize": 78, "padding": 5}`).
- **Audyt różnic między buildem `26652290` a `26917622` (`tools/audit_update.py`):**
  - `kr` (źródło): **+15** nowych plików (`0` usuniętych), **27** zmienionych
    (`2 422` bez zmian); liście tekstowe: **+2 169** nowych, **5** zmienionych,
    **0** usuniętych (`191 140` bez zmian);
  - `en` (odniesienie): **+15** nowych plików (`0` usuniętych), **32** zmienione
    (`2 374` bez zmian); liście tekstowe: **+2 169** nowych, **36** zmienionych,
    **1** usunięty przy podziale identyfikatora w `BattleSpeechBubbleDlg.json`
    (`190 808` bez zmian);
  - zawartość merytoryczna łatki:
    1. **2 nowe Tożsamości 000 + historie + umiejętności + pasywki + kwestie:**
       *Haute Couture:: Le Noir B3F Drying Room* Yi Sang (`10117`, `StoryData/P10117.json`
       — `219` kwestii, `Voice_Yisang_Contem_10117.json`, `Skills_personality-01.json`,
       `Passives.json` `1011701..1011721`) oraz *Haute Couture:: Le Rouge B2F
       Skein Nest* Gregor (`11217`, `StoryData/P11217.json` — `165` kwestii,
       `Voice_Gregor_Contem_11217.json`, `Skills_personality-12.json`,
       `Passives.json` `1121701..1121721`, rozszerzenie `RougeFamilySinclair.desc`);
    2. **nowy komentator bitwy:** `BattleAnnouncerDlg/Announcer_Overseer_60.json`
       (`32` kwestie) + `Announcer.json`;
    3. **nowy tryb wydarzeniowy (`Limtochess` / `SchemaCraft` / `Synergy`):**
       `LimtochessUI.json` (`1 023` pola `kr` / `1 022` `en`),
       `SchemaCraftChoice.json` (`59`), `TutorialMainUIText.json` (`+119`),
       `BattleKeywords-schema.json` (`15`), `Bufs-schema.json` (`15`),
       `BattleKeywords_Synergy.json` (`2`), `Bufs_Synergy.json` (`2`),
       `Enemies-schema.json` (`1`), `PanicInfo-schema.json` (`3`),
       `Passives_Enemy-schema.json` (`30`), `Skills_Enemy-schema.json` (`92`),
       `Passive_Ego.json` (`+6`), `SynergyKeyword.json` (`+1`);
    4. **poprawki i erraty w istniejących plikach:** `5` zmian `KR`
       (`ActionEvents-walpu10.json` ×2, `EGOgift_walpu10.json` `9296.desc`,
       `BattleKeywords.json` `RougeFamilySinclair.desc`, `StageChapterText.json`
       `chapter_n_9128.chaptertitle`) oraz `36` poprawek sformułowań `EN`
       (m.in. `Skills_personality-09.json`, `Skills_Ego_Personality-06.json`,
       `BattleKeywords_Mirror3.json`, `Bufs_Mirror3.json`, `Skills_Enemy-a1c9116.json`).
- **Ulepszenia potoku aktualizacji i wynik budowy pakietu przyrostowego:**
  - `tools/story_index.py` i `tools/package_views.py` uzupełniono o regułę
    prefiksu dla nowych historii `P1xxNN` oraz pasywek `1xxNNyy`, dzięki czemu
    nowe Tożsamości trafiają od razu pod właściwego Grzesznika (`identity-01.md`,
    `identity-12.md`, `02_tozsamosc_01_Yi_Sang.md`, `02_tozsamosc_12_Gregor.md`),
    zanim zewnętrzne lustro `OpenLethe` opublikuje zaktualizowane `StaticData`;
  - `tools/audit_update.py` rozszerzono o `--old-rev <git-rev>` (budowa pakietu
    przyrostowego czysto z historii Git bez polegania na `local/` ani Dysku) oraz
    tryb `--delta-scope items`, emitujący wyłącznie nowe i zmienione sceny,
    wpisy słownika mówców oraz pojedyncze pozycje widoków;
  - `tools/import_zwrotki.py` uzupełniono o jawną flagę `--allow-older-package`
    do bezstratnego przyjmowania zwrotek z wcześniejszego pakietu bazowego
    (`26652290`) po przesunięciu `index/localize` na nowszy build (`169` plików /
    `157 612` pozycji z `26652290` przechodzi suchy przebieg bez błędów);
  - zaimportowano build `26917622` do `index/localize` (`kr` SHA-256
    `54c9f37d…fae6e2`, `en` SHA-256 `d10485fb…ee9c10`), odświeżono
    `wiedza/indeks_fabuly.json` (`186` historii Identity, `0` nowych
    nieprzypisanych) i `czytanki/`, a następnie zbudowano z repozytorium i
    wgrano na Dysk właściciela deterministyczny pakiet przyrostowy
    **`pakiet_przyrostowy_26652290_do_26917622.zip`** (`155 363` B, SHA-256
    `c20f006a1e7cb38a7a21b1b5f5f2307b784d5476527df72f4a0df9ba1953b3df`:
    `2` pliki scen + `3` nowe wpisy słownika mówców + `17` plików widoków =
    łącznie **`1 733`** unikalne puste pola `PL:` do przetłumaczenia; suchy
    przebieg ścisłego `import_zwrotki.py`: `0` błędów, `0` ostrzeżeń).
- **Ograniczenia:** tabele `StaticData` w `index/static-data/` pochodzą nadal z
  `LEAGUE-OF-NINE/OpenLethe` (`8f24cba5`, dane z `2026-11-12`), więc karty `10117`
  i `11217` pojawią się w liczbowych profilach `czytanki/plik_ID_*` po
  opublikowaniu nowego zrzutu `StaticData` w OpenLethe (w pakiecie dla tłumacza
  są już kompletne w 100% z `Localize`).

---

### E-014 · 2026-11-26 · Integracja pierwszej zwrotki tłumacza (`LC_PL1.zip`) i budowa pierwszej produkcyjnej paczki polskiej `LCB_PL_Polski_26917622_v1.zip`

- **Rodzaj dowodu:** **test na rzeczywistej zwrotce tłumacza i danych gry właściciela (`26917622`)** + **test syntetyczny** (`63/63`).
- **Wejście (`LC_PL1.zip`):** `1 692 944` B, SHA-256
  `ae9a4d7ada782d11d190875fba228e70d7ac53fffc9dbf7384fef247807ccb1f` — `19`
  plików Markdown z `plik_dla_tlumacza_v2.zip`:
  - kompletny **Prolog** (`01_prologue_selva_oscura.md`: `395/395`),
    **Canto I** (`02_canto_i_the_outcast.md`: `1 185/1 185`),
    **Canto II** (`03_canto_ii_the_unloving.md`: `1 242/1 242`) oraz
    **Canto III** (`04_canto_iii_the_unconfronting_a.md`: `1 553/1 553` +
    `04_canto_iii_the_unconfronting_b.md`: `107/107`);
  - **36 historii Tożsamości Sezonu 1** w `identity-01.md` … `identity-12.md`
    (`P10102` … `P11204`, łącznie `788` wypełnionych pól `PL:`);
  - słownik `mowcy-i-miejsca.md` (`169` wpisów: `78` `teller`, `37` `title`,
    `38` `place`, `16` `model`);
  - `widoki/07_notatki_dantego_i_teatr.md` (`113` wpisów: karty Teatru
    `StoryTheaterMain.json`, tytuły 36 historii lustrzanych
    `StoryTheaterMirrorWorldStoryTitle.json` + `StoryTheaterPersonality.json`
    oraz Notatki Dantego `StoryTheaterDanteNote*.json` / `StoryTheaterDanteNoteDetail*.json`).
- **Analiza korpusu dla pytania technicznego tłumacza (`//효과연출1`, `//효과연출2`):**
  - przeskanowano wszystkie `1 003` pliki `StoryData/*.json` (`id != -1`) w całym
    korpusie `index/localize/{kr,en}`: wiersze `StoryData/3D309I2.json` `id=56`
    (`"//효과연출1"`) i `id=61` (`"//효과연출2"`) są **jedynymi dwoma wierszami w
    całych `sceny/`** (`id != -1`), w których oficjalne `EN` (podobnie jak łatki
    społeczności `RU` i `FR`) pozostawia tekst koreański / prefiks `//`;
  - są to wewnętrzne znaczniki inscenizacji/VFX w scenie z Demianem i Kromer,
    którym scenarzysta omyłkowo nie nadał `id: -1` (w pozostałych scenach
    Canto III komentarze `//효과음` i `//CG` mają `id: -1`);
  - uzupełniono `tools/import_zwrotki.py` o bramkę chroniącą znaczniki `//…` w
    `StoryData/*` przed przypadkową zmianą treści oraz o ostrzeżenie przy
    niezamierzonych znakach Hangul w `PL:` (gdy `EN` ich nie zawiera), a w
    `tools/build_lang.py` dopięto rzutowanie `ScenarioModelCodes-AutoCreated.json`
    `nickName` ← `story_glossary["title"]` (z weryfikacją `en_sha256`, bez
    fałszywych dopasowań na zamazanych ciągach `■■■`).
- **Wynik importu (`tlumaczenie/`) i budowy paczki produkcyjnej (`dist/LCB_PL_Polski_26917622_v1.zip`):**
  - ścisły `tools/import_zwrotki.py` na buildzie `26917622`: **`0` błędów, `0`
    ostrzeżeń**; `5 552` przetłumaczonych pozycji + `176` odziedziczonych
    powtórzeń → `149` plików w `tlumaczenie/pliki/` (`5 559` adresów) + `169`
    wpisów w `tlumaczenie/slowniki.json` + `379` powiązań w `powtorzenia.json`;
  - deterministyczna paczka produkcyjna **`LCB_PL_Polski_26917622_v1.zip`**:
    `7 491 054` B, SHA-256
    `b335c53abf082a201a15dc4dfbc9f7710df84ee5d559f9f24bdd2ab7e4169e82`
    (`2 421` zweryfikowanych plików JSON, w tym **`469` zmodyfikowanych** i
    **`12 099 / 193 308` (`6,26%`)** przetłumaczonych liści w całej grze przy
    `0` zdezaktualizowanych źródłach i bezpiecznym fallbacku `EN` dla reszty) —
    wgrana na Dysk Google właściciela ze zgodną sumą kontrolną.

## E-015 · 2026-11-26 · Architektura `AI-tymczasowe` (`"origin": "ai"`) i deterministyczny podział 87 paczek UI/meta (`D-11`)

- **Rodzaj:** implementacja i audyt zakresu (testy syntetyczne + klasyfikacja pełnego korpusu buildu Steam `26917622`; bez tłumaczenia do sygnału właściciela).
- **Cel:** przenieść z projektu `wherewindsmeet` architekturę tymczasowego przekładu UI/technikaliów/meta przez agenty Arena (`AI-tymczasowe`) tak, aby:
  1. wpisy agentów i wpisy ludzkiego Tłumacza współistniały w `tlumaczenie/` z jawnym pochodzeniem i pełnym priorytetem Tłumacza,
  2. paczka do gry (`build_lang.py`) zawierała wpisy Tłumacza + AI, natomiast pakiety robocze i przyrostowe dla Tłumacza (`build_package.py --wypelnij-pl`, `audit_update.py --delta-out`) pomijały wpisy AI,
  3. cały materiał UI, techniczny i meta/statystyk został podzielony na bezkolizyjne paczki gotowe do równoległej pracy agentów.
- **Wyniki i liczby (build `26917622`):**
  - **Pochodzenie i bramki (`tools/import_zwrotki.py`, `tools/build_lang.py`, `tools/build_package.py`, `tools/audit_update.py`):**
    - flaga `--ai` oznacza wpisy polem `"origin": "ai"` w `tlumaczenie/pliki/*.json` i `tlumaczenie/slowniki.json`, zliczając osobno `human_addresses` (`5 559`) i `ai_addresses` (`0`) w `tlumaczenie/MANIFEST.json`;
    - import `--ai` nigdy nie nadpisuje wpisów Tłumacza (`skipped_human_existing`), a import zwrotki Tłumacza zawsze zastępuje wpisy AI (`replaced_ai`) i usuwa klucz `"origin"`;
    - `build_lang.py` raportuje osobno `human_leaves` i `ai_leaves` oraz udostępnia `--no-ai`; `build_package.py` obsługuje `--wypelnij-pl` (pomija `"origin": "ai"`) oraz `--tylko-ai` (pakiet weryfikacyjny samych wpisów AI).
  - **Audyt zakresu i podział na 3 Fale (`tools/prepare_ai_batches.py`, `paczki_ai/MANIFEST.json`):**
    - wyłączono `100%` fabuły (`StoryData/*.json`) oraz wszystkie pliki prozatorskie, dialogowe, głosowe i muzyczne poza `StoryData/` (`28 747` elementów w widokach, w tym m.in. `PersonalityVoiceDlg/*`, `EGOVoiceDig/*`, `BattleAnnouncerDlg/*`, `BgmLyrics/*`, `BattleSpeechBubbleDlg*`, `AbnormalityGuides*`, `StoryTheaterDanteNoteDetail*`, `IntroduceCharacter.description`, `AbEvents*`/`AbDlg*`/`ActionEvents*`, `rpg-loc-dialogue*`/`rpg-loc-narration*`, a także `293` nieprzetłumaczone robocze napisy KR w EN);
    - zakwalifikowano **`47 376` unikalnych slotów `PL:`** UI/technikaliów/meta (`72` już przetłumaczone przez człowieka w `LC_PL1.zip`, **`47 304` do wykonania**) i podzielono je deterministycznie na **`87` paczek (`P01`–`P87`)**:
      - **Fala 1 (`P01`–`P14`, `14` paczek, `7 219` pozostałych slotów):** fundament bojowy (`1A`), interfejs główny i ustawienia z `kr_settings-ui-donttranslate.json` (`1B`), tryby/etapy/Lochy/Teatr UI (`1C`), samouczki i wskazówki (`1D`);
      - **Fala 2 (`P15`–`P42`, `28` paczek, `14 994` slotów):** `BattleKeywords*` i `Bufs*` (`2A`), przedmioty/sklep/Przepustka/wydarzenia UI (`2B`), modele postaci + UI/zadania/przedmioty RPG Canto X (`2C`);
      - **Fala 3 (`P43`–`P87`, `45` paczek, `25 091` slotów):** komplet kart każdego z 12 Grzeszników po 1 paczce na postać + wspólne (`3A`), Dary E.G.O i karty/skille E.G.O (`3B`), statystyki i umiejętności wrogów/Anomalii/wsparcia (`3C`).
  - **Słownik terminów (`paczki_ai/SLOWNIK_TERMINOW.md`):** utrwalono kanoniczne terminy i odmianę imion 12 Grzeszników z `LC_PL1.zip` oraz konwencje bojowe dla Fal 1–3.

### E-016 · 2026-11-27 · Integracja drugiej zwrotki tłumacza (`LC_PL2.zip`) — priorytet Tłumacza nad AI (`replaced_ai: 696`) — i produkcyjna paczka `LCB_PL_Polski_26917622_v2.zip`

- **Rodzaj dowodu:** **test na rzeczywistej zwrotce tłumacza** (`1` błąd ścisłej bramki rozstrzygnięty `--allow-older-package` z `1` ostrzeżeniem) + pełne testy (`64/64`).
- **Wejście (`LC_PL2.zip`):** `1 968 062` B, SHA-256
  `b2f41e61d69b40a78f3f8a3ed143f9d993686f6f824d800d00f36a5beb6fed05` — `24`
  plików Markdown (nowość względem `LC_PL1`: **Intervallo I „Hell's Chicken”**,
  opowiadanie Notatek Dantego, widoki „Rozdziały, etapy i zdolności Dantego”
  a+b oraz „Interfejs główny i ustawienia” a). Zgodnie z polityką `D-12`
  treść MD obu zwrotek jest teraz w repozytorium:
  `zwrotki/tlumacz/LC_PL1/` i `zwrotki/tlumacz/LC_PL2/` (+ `import_report.json`).
- **Bramka zmienionego źródła (element `1110`):** ścisły import odrzucił
  `07_rozdzialy_etapy_i_zdolnosci_dantego_a.md` element `1110`:
  `StageChapterText.json :: dataList[id=chapter_n_9128].chaptertitle` — w danych
  gry wiersz rozdziału `chapter_n_9128` (korporacja N사/N Corp., `14구`, 10장)
  został podmieniony z tytułu dziesiątej Walpurgii (`제 10 회 발푸르기스의 밤` /
  `The 10th Walpurgis Night`) na tytuł **Canto X** (`바라보아지는` /
  `The Gaze Bearing`). PL Tłumacza „Dziesiąta Noc Walpurgii” przestał pasować do
  źródła — element **pominięty z ostrzeżeniem** (`--allow-older-package`),
  wróci w pakiecie przyrostowym dla Tłumacza z nowym źródłem.
- **Wynik importu (`tlumaczenie/`):** `24` plików, `22 989` elementów:
  **przetłumaczono `6 802`**, odziedziczono powtórzeń `402`, zaktualizowano
  adresów `7 007`, **nadpisano wpisów AI (`replaced_ai`): `696`**,
  `skipped_human_existing: 0`, słownik mówców/miejsc: `197` pozycji,
  `1` ostrzeżenie, `0` błędów. `tlumaczenie/MANIFEST.json`:
  `human_addresses` `5 559` → **`7 147`**, `ai_addresses` `43 358` → **`42 662`**
  (suma `49 809` adresów), `story_glossary_entries` `169` → `197`.
  Nowe pliki wynikowe: `StoryData/E01xx–E3xx` (Intervallo I), `EGOgift_StoryDungeon*`,
  `StoryTheaterDanteNoteDetail_4`, `MainUIText`, `StageNode*`/`DungeonNode*`/`DungeonArea1-*`,
  `FileDownloadDesc` i in. (łącznie `42` plików zmienionych/nowych).
  *Dopełnienie sesyjne:* 3 pliki wynikowe importu AI z P59
  (`EGOgift_MirrorDungeon_2/6/7.json`, `296` adresów `origin: "ai"`) dodane do
  Git poza kolejnością checkpointa.
- **Wynik budowy paczki produkcyjnej (`dist/LCB_PL_Polski_26917622_v2.zip`):**
  `7 566 960` B, SHA-256
  `4af4f29c01b47981933c721159b8fe567ad8eb04c48492dccb0955f8cc2501b8`
  (`2 422` plików JSON, w tym **`1 130` zmodyfikowanych**,
  **`57 071 / 193 309` = `29,52%`** przetłumaczonych liści w całej grze —
  Tłumacz + AI, `0` zdezaktualizowanych źródeł, fallback EN dla reszty) —
  wgrana na Dysk Google właściciela ze zgodną sumą kontrolną.



### E-017 · 2026-11-27 · Paczka produkcyjna v3 (`LCB_PL_Polski_26917622_v3.zip` — AI do P64) i Czytanki PL (fallback EN)

- **Paczka produkcyjna (`dist/LCB_PL_Polski_26917622_v3.zip`):**
  `7 574 690` B, SHA-256
  `af7087402f9c8c3ae46e166e99622bdb76a3543a6dc35a06c66e9a9b3eaf21a0` —
  `2 422` plików JSON (`1 161` zmodyfikowanych), **`62 476 / 193 309` = `32,32%`**
  przetłumaczonych liści (v2: 29,52%) — Tłumacz (LC_PL1+LC_PL2) + AI (P01–P64),
  `0` znaczników diagnostycznych, fallback EN dla reszty.
- **Nowa seria Czytanek E.G.O (`tools/build_ego.py` → `czytanki/plik_EGO_PL`, 12 plików):**
  łączy `StaticData` (`skill/ego-skill-*` z `skillType` `EGO_AWAKEN`/`EGO_EROSION`,
  `passive/passive-ego` wymagania) z `Localize` (`Egos`/`Skills_Ego`/`Passive_Ego`,
  głosy `EGOVoiceDig`). Układ plików ID (E-00x): katalog kart, per karta
  Przebudzenie/Erozja/wariant sezonowy z tabelą per Uptie i opisami monet,
  pasywka z wymaganiami, kwestie E.G.O. Identyfikator Grzesznika = cyfry 2–3
  id karty (`20101` → 1, `21201` → 12); warianty sezonowe (np. `2010112`
  z `ego-skill-a1c9p3`) etykietowane „Wariant”. Gra dopisuje adnotacje po
  tokenach („[Motyl]” z dopiskiem „Żyjącego”) — generator łamie sąsiedztwo
  nawiasu kwadratowego z okrągłym (znaki `]` i `(` obok siebie),
  by checker dokumentacji nie czytał tego jako linku.
- **Czytanki PL (fallback EN):** `czytanki/fabula_PL` (36 rozdziałów),
  `czytanki/plik_ID_PL`, `czytanki/plik_EGO_PL` — wejście: produkcyjna
  `Lang/Polski` (fallback EN wbudowany per wpis) jako katalog snapshotu
  `pl/` + `en/` dla nazw plików i detekcji nieprzetłumaczonych scen.
  Czytanka fabularna liczy sceny bez przekładu (porównanie tabel PL↔EN,
  np. Canto X: 57/65 scen w oryginale); `tools/build_reading.py` dostaje
  wersję „polską” w nocie, `tools/build_profiles.py` — dopisek o fallbacku.
  Snapshot `local/cz_snapshot/` i `local/lang_pl_v3/` regenerowalne,
  zignorowane w `.gitignore` (test polityki zaktualizowany razem, 65/65).
- **Dostawa na Dysk Google (folder kanału):** paczka produkcyjna
  `LCB_PL_Polski_26917622_v3.zip` (`<ID Dysku>`,
  `7 574 690` B) oraz Czytanki PL `LCB_Czytanki_PL_2026-11-27.zip`
  (`<ID Dysku>`, `2 115 411` B, 61 plików MD:
  fabula_PL + plik_ID_PL + plik_EGO_PL).

### E-018 · 2026-11-27 · Formatowanie Czytanek: tabele wyrównane w pionie (konwencja mtgcrawler) i usunięcie technicznych znaczników scen (uwagi właściciela)

Właściciel zgłosił dwie uwagi do wydania Czytanek: (1) tabele mają być
składane jak w wydaniach SRW (repo `mtgcrawler`) — kolumny `|` wyrównane
w pionie w edytorze o stałej szerokości znaków, kolumny liczbowe
prawostronnie przez `---:` — a nie jako gołe wiersze `|---|---|`;
(2) z Czytanek fabuły mają zniknąć czysto techniczne znaczniki scen
(`<!-- S001B -->`).

- **`tools/md_table_align.py` (nowy, port z `srw-oe-translation/tools/`):**
  formatter tabel Markdown „monospace-exact” — wyrównanie kolumn w pionie
  (nagłówek/separator/wiersze), budżet szerokości linii 216 komórek,
  długa ostatnia kolumna zawijana z wcięciem kontynuacji, `<br>` nigdy
  nie trafia do czystego tekstu, CJK (`unicodedata.east_asian_width`)
  liczone jako 2 komórki; CLI do poprawki plików w miejscu. Genery
  (`build_reading.py`, `build_profiles.py`, `build_ego.py`) wywołują
  `align_markdown_tables` przed zapisem; separatory liczbowe
  (`---:`) ustawione dla `#`/`Sceny`/`Kwestie` (spis), `Ulepszenie`/
  moce/monety/cele (tabele skilli), `Rzadkość`/`Sezon` (katalog Identity).
- **Znaczniki scen:** `build_reading.py` nie emituje `<!-- SXXX -->`;
  rolę separatora scen przejmuje czysta linia przerwy (granice wyznaczają
  nagłówki etapów i dopiski faz). Z wydania usunięto 2408 znaczników.
  Test `test_reading_layout` kotwiczy zakaz `<!--` (test zaktualizowany
  razem ze zmianą układu).
- **Regeneracja:** wszystkie 7 serii zbudowane z generatorów
  (EN/KR z `index/`, PL ze snapshotu `local/cz_snapshot`); 159 plików,
  diff zawiera wyłącznie usunięte znaczniki i przeformatowane tabele
  (0 niezamierzonych zmian), ponowne przejście alignera = operacja
  tożsamościowa (159/159). Testy: 69/69 (nowe 4 w
  `tests/test_md_table_align.py`, port z mtgcrawler + idempotencja).
- **Dostawa:** paczka `LCB_Czytanki_PL_2026-11-27.zip` odświeżona na
  Dysku Google (`<ID Dysku>`, `2 125 507` B,
  61 plików MD; wcześniejsza wersja `<ID Dysku>`
  z E-017 przeniesiona do kosza).

### E-019 · 2026-11-27 · Integracja trzeciej zwrotki tłumacza (`LC_PL3.zip`) — akta Grzeszników (#1–#12)

- **Wejście (`LC_PL3.zip`):** `2 871 898` B, SHA-256
  `cd1ae6b6b8e733497b3bf2fafc3681808a2411cff9ddfce336a3d97ec81f2b69` — `36`
  plików Markdown: `24` plików identycznych z `LC_PL2` (porównanie bajtowe)
  plus `12` **nowych** widoków `02_tozsamosc_01..12_<Grzesznik>_a.md`
  (karty Tożsamości Grzeszników #1–#12 z aktami więźnia). Do integracji
  wzięto wyłącznie deltę (`12` plików → `zwrotki/tlumacz/LC_PL3/PL/widoki/`,
  polityka `D-12`, wraz z `import_report.json`).
- **Wynik importu (`tlumaczenie/`, tryb Tłumacza, bez `--ai`):** `12` plików,
  `12 954` elementów: **przetłumaczono `12`**, odziedziczono powtórzeń `0`,
  zaktualizowano adresów `12`, bez przekładu `8 398` (karty Tożsamości
  pozostają niezapełnione w zwrotce — do osobnej dostawy), `replaced_ai: 0`,
  `skipped_human_existing: 0`, `0` ostrzeżeń, `0` błędów. Nowe wpisy PL =
  **akta (bio) wszystkich 12 Grzeszników** (`IntroduceCharacter.json ::
  dataList[id=<한글>].description`); `tlumaczenie/MANIFEST.json`:
  `human_addresses` `7 147` → **`7 159`**, `translated_addresses`
  `58 750` → **`58 762`**.

### E-020 · 2026-11-27 · Czwarta seria Czytanek „plik META" (`tools/build_meta.py` → `czytanki/plik_META_PL`) i paczka produkcyjna v4 (`LCB_PL_Polski_26917622_v4.zip`)

- **Zakres serii (prośba właściciela: elementy spoza trzech dotychczasowych
  grup):** (1) teksty tutoriali bojowych z misji — `TutorialRenewalDesc`
  (`198` tekstów) pogrupowane po etapach (`Etap 0-1 · Pantera, Lew i Wilk` …
  `Etap 2-12`; dekodowanie `tuto_<CH>_<ST>_*` → węzeł `StageNode`
  `10000+CH·100+ST`, `stage_label`) plus fragment `TutorialRenewalMainUIDesc`
  (`tuto_10108` = Etap 1-8); (2) Notatki Dantego — `100` haseł
  (`StoryTheaterDanteNote*`) i `177` pełnych wpisów „Zapiski"
  (`StoryTheaterDanteNoteDetail*`; `44` PL, `133` w oryginale EN — wpisane bez
  przekładu, jak konwencja fabuły); (3) splashe pobierania patcha
  (`FileDownloadDesc`, `9` ekranów Miasto/Gniazda/Skrzydła/…); (4) akta
  Grzeszników #1–#12 (`IntroduceCharacter` + imiona z `Characters`) z
  tłumaczeń E-019. Dodatkowo w pliku 01: poradniki poza misjami
  (`tuto_exp_mining`, `tuto_lobby_at_start`, `tuto_mirror_dungeon`,
  `tuto_personality_ego_info`), wskazówki w walce (`BattleHint*`, `46`) i
  pop-upy tutoriali (`TutorialPopUpDesc`). Poza zakresem (odnotowane w spisie):
  `TutorialMainUIText` (1 474 tekstów interfejsu), `TutorialMirrorDungeon`
  (575), starsze `TutorialDesc*` (167) — poprzednia wersja tutoriali,
  nadpisana przez zestawy Renewal.
- **Narzędzia:** `tools/build_meta.py` (5 plików + spis z tabelą liczbową
  `| ---: |`, wyrównanie `align_markdown_tables`, nagłówki etapów z `StageNode`
  i `stage_label`, źródła w nagłówkach; PL/EN etykiety) oraz
  `tests/test_build_meta.py` (`7` testów na syntetycznym snapshocie:
  grupowanie po misjach, łączenie `10108` z etapem 1-8, usuwanie markupu
  `<color>`, twarde łamania linii, pary title/desc, kolejność Grzeszników,
  puste źródła → brak pliku). Testy: **76/76**.
- **Seria PL:** `5` plików (`00_spis` + 4 grupy, `450` wpisów razem:
  `252` misje/hints/pop-upy, `277` Notatki, `9` splashe, `12` akta).
  Przebudowane serie istniejące: `plik_ID_PL` (12 plików — akta Grzeszników
  po polsku zamiast fallbacku EN, po E-019), `fabula_PL`/`plik_EGO_PL`
  bez zmian.
- **Paczka produkcyjna (`dist/LCB_PL_Polski_26917622_v4.zip`):**
  `7 581 096` B, SHA-256
  `b770b5058a8f07d02aa596070e9599fc92ea376cf4e5fe74edffaf373b43d508` —
  `2 422` plików JSON (`1 211` zmodyfikowanych), **`66 024 / 193 309` =
  `34,16%`** przetłumaczonych liści (v3: 32,32%) — Tłumacz
  (LC_PL1+LC_PL2+LC_PL3) + AI (P01–P68), `0` znaczników diagnostycznych.
- **Dostawa na Dysk Google (folder kanału):** paczka
  `LCB_PL_Polski_26917622_v4.zip` (`<ID Dysku>`,
  `7 581 096` B) oraz Czytanki `LCB_Czytanki_PL_2026-11-27_v2.zip`
  (`<ID Dysku>`, `2 205 379` B, `65` plików MD;
  SHA-256 `463a0a4740d2db86aa3240d73fc99f22f81795999acb15b3e8e781cc03daae10`).
  Poprzednie wersje przeniesione do kosza: paczka v3
  (`<ID Dysku>`) i Czytanki z E-018
  (`<ID Dysku>`).

## E-021 · 2026-11-28 · Patch v5, deploymenty misji i piosenki w Czytankach (fakt z pomiaru)

- **Zadania właściciela:** (1) nowy patch PL z magazynu tłumaczenia → Dysk;
  (2) nowe pliki w dziale `plik_META_PL` — piosenki + deployment misji
  (przeciwnicy ze statystykami); (3) nowe Czytanki → Dysk.
- **Nowe tabele StaticData (import_data.py, `STATIC_TABLES` +3):** `enemy`
  (42 pliki), `abnormality-unit` (68), `abnormality-part` (67) — lustro
  `LEAGUE-OF-NINE/OpenLethe` @ `8f24cba5` (ten sam commit co reszta indeksu;
  nowszy commit danych `281f0bf9` tylko dodaje pliki — nie mieszać).
  `index/MANIFEST.json` bez zmiany `zrodlo`, 3 nowe tabele z SHA-256.
- **PRIORYTET-1 + P84-REDO w paczce:** nazwy wrogów/skilli (1878 liści) i
  piosenka Prologu (`BgmLyrics_Pv`) weszły do patcha v5.
- **`tools/build_deployments.py` (nowy):** plik `06_deployment_<LANG>.md` —
  per część etapów (70 rodzin z tabel `enemy`/`abnormality-unit`, poza
  `mirrordungeon*`/`schema-craft`/`shadowenemy`): lista etapów (`StageNode`)
  i pula przeciwników; **406 jednostek** (wrogowie + Anomalie z częściami),
  **5134 sekcji** (statystyki/umiejętności/pasywki), **172 etapów** ze znanymi
  falami (`battle-ab` → `waveList`). Statystyki: poziom, HP (+/poziom),
  szybkość, sloty akcji, progi oszołomienia, odporności (atak ×2/×1,5/… i 9
  typów obrażeń), umiejętności (grzech/typ/moc bazowa/moc monety/monety/cele —
  sin z `AttributeText`, typy z `BattleUIText`, konwencje renderu z
  `build_profiles`), pasywki z opisami; PL z fallbackiem EN (liczba bez
  przekładu podana w „Zakresie"). Odporność ×1 pomijana (notacja „wszystkie ×1").
- **`tools/build_meta.py`:** dołożone pliki `05_piosenki_<LANG>.md`
  (17 piosenek `BgmLyrics`, **662 wierszy**; Pv przetłumaczona, pozostałe EN z
  adnotacją) i `06_deployment` (wrapper na `build_deployments_file`); spis serii
  (7 plików) aktualizowany automatycznie. Lekcja przy okazji: `edit_file`
  zapisuje teksty literalnie — sekwencje `"\n"` w nowych stringach sprawdzić
  w zbudowanym pliku (`cat -A`), zanim odda się wydanie.
- **Czytanki PL przebudowane** z `local/cz_snapshot` (paczka v5 rozpakowana →
  `Lang/Polski`): `fabula_PL` 37, `plik_ID_PL` 12, `plik_EGO_PL` 12,
  `plik_META_PL` 7 — razem **68 plików MD**.
- **Patch v5 (`dist/LCB_PL_Polski_26917622.zip`):** `7 607 934` B, SHA-256
  `b658c6d3f6d94e92e52b051429e7c56dbcbd1304382be56502edb45f0a601f57`,
  `2 422` plików JSON (`1 420` zmodyfikowanych), **`85 391 / 193 309` =
  `44,17%`** przetłumaczonych liści (v4: 34,16%), `0` znaczników diagnostycznych.
- **Dostawa na Dysk Google (folder kanału):** paczka
  `LCB_PL_Polski_26917622_v5.zip` (`<ID Dysku>`) i
  Czytanki `LCB_Czytanki_PL_2026-11-28_v3.zip`
  (`<ID Dysku>`, `2 444 164` B, SHA-256
  `b1dd9e6a8feec01ac53acd73da010ca695f81d23ac77af07eb4d99ce7e9a106f`).
  Poprzednie wersje przeniesione do kosza (odzyskiwalne): paczka v4
  (`<ID Dysku>`) i Czytanki v2
  (`<ID Dysku>`).
- **Testy:** `76/76` po importach i przebudowach. `docs/CZYTANKI.md`
  (seria META: 7 plików + opisy 05/06) i `docs/STATUS.md` (odnośnik do v5)
  zaktualizowane.

- **Poprawka tej samej sesji (reagując na trudność z nawigacją pliku
  `06_deployment`):** generator przepisany na układ dwusekcyjny. Sekcja
  **„1. Etapy i ich przeciwnicy”** (na początku pliku): **482 etapy** w
  kolejności gry z dokładnymi falami — źródło `battle-story` (457 stage'ów
  z `waveList`, w tym `stage_Tutorial` = Prolog 0-1…0-4), uzupełniająco
  `battle-ab` (172; 85 kolizji z battle-story — walka fabularna wygrywa).
  Sekcja „2. Szczegóły przeciwników” bez zmian (1044 jednostek). Famy z
  plików `StageNode*` rozplątane: `StageNode1-N` = **Canto N** (nie „część
  Canto 1”), `StageNode1-0` = Prolog, `StageNode91-N` = Intervallo 910N;
  chronologia: Canto N → 91-N → Canto N+1. Nazwy jednostek: pole `nameID`
  (787 wrogów/anomalii + 321 enemy rows) → wpis lokalizacji o tym id
  (np. 1131 → 90185 „Heishou Pack - Mao: Featherstriker”); bez nazwy zostało
  6 jednostek (bestie Prologu 99001–99003 Lion/Wolf/Panther — tytuł etapu
  „Pantera, Lew i Wilk” to potwierdza — i 3 podobne). Instrukcja obsługi
  pliku w jego nagłówku („Jak czytać ten plik”). Testy 76/76.

- **Druga poprawka tej samej sesji (preferencja właściciela: „dla każdego
  etapu lista przeciwników ze statystykami”, podział jak Fabuła):** seria
  deploymentów przebudowana na **`czytanki/deployment_PL/`** — 31 plików +
  spis (`00_spis_DEPLOYMENT_PL.md`), po jednym na część fabuły (Prolog →
  Canto I–X → Intervallo → Noce Walpurgii → inne → zestaw wspólny); każdy
  etap = fale + **pełne karty przeciwników inline** (celowa duplikacja).
  Grupy plików wg kolejności fabuły jak `fabula_PL`; tytuły rozdziałów z
  spisu fabuły; mapowanie fam→rozdział zweryfikowane tytułami StageNode
  (tkt/mowe/ycgd/twth/exme/91-14+91-24). `plik_META_PL` zredukowany do
  6 plików (spis zawiera tabelę serii deploymentów). Rozmiar serii:
  ~5,4 MB (największy plik ~0,7 MB). Testy 76/76.

## E-022 · 2026-11-28 · Masowe tłumaczenie nazw umiejętności wrogów (2825 wpisów) i karty przeciwników z poczytalnością/paniką — patch v6 + Czytanki v6

Reakcja na przegląd właściciela (przykład z etapu 0-4 „Chuligan Liczący
Liczby”: umiejętność „Clumsy Chop” pozostawała po angielsku). Zgłoszenie
właściciela: **najpierw tłumaczenie, potem poprawiona Czytanka**; do kart
dodać Poczytalność (progi), Typ paniki, Efekt Niskiego Morale, Efekt Paniki
oraz jawne „Pasywki: brak”.

- **Zasób pracy (gap):** porównanie snapshotu PL z indeksem EN/KR dało
  **2825 liści (1764 pary KR/EN)** o nazwach/opisach pl==EN w plikach
  `Skills_Enemy*`, `Skills_Abnormality*` i `Skills_Tutorial` (gra czyta
  tutorialowe skille z logical `Skills_Tutorial` — wpis tylko w
  `Skills_Enemy` nie pomaga). Adresy store: `dataList[id=N].levelList[level=L].name|desc`.
- **Tłumaczenie (własne, AI):** 1535 par residual + 7 opisów przełożone
  ręcznie w mapach `local/pipeline/tr_skills/skills_{a,b,c}.json`
  (indeks residual → PL; `null` = celowy 1:1). Zasady zgodne z LESSONS 31:
  KR fonetyka obcej nazwy → Latin 1:1 wg EN (morse ×24, „Furioso”,
  „Coup Droit”, „Triple Stitching” — fonetyczne 트리플 스티칭, onomatopeje
  „WHUMP! THUMP!”, hanja w nawiasach), KR konkret → PL (1340 nazw).
  Placeholder dev „사용하지않는스킬(번역x)” → 1:1; opis „사용하지 않는 스킬”
  → „NIEUŻYWANA UMIEJĘTNOŚĆ”.
- **Zasiew (229 par):** pary wyłączone z residual, bo kr-only zasiew
  poprzedniej sesji już je pokrył — ale brakowało ich mapowania; odtworzone
  z magazynu po **obu hashach** (kr_sha256+en_sha256): 204 dokładnie,
  5 konfliktów rozstrzygniętych większością (Garda/Rozbicie/Kontra/Unik),
  25 przełożonych świeżo (`overrides.json`, m.in. „Sanguine Dots” →
  „Krwiste Kropki”, „Captivity” → „Uwięzienie”). Błąd po drodze: pierwszy
  przebieg kluczył store bez rozszerzenia `.json` (klucz logical = nazwa
  pliku) i nadpisał zasiew 1:1 — odtworzone z `git show HEAD` i nałożone
  ponownie.
- **Aplikacja:** `local/pipeline/skills_batch_apply.py` (TranslationStore
  + `set_leaf(origin="ai")` + `save_atomic`): 2825 wpisów (2518 PL +
  288 celowych 1:1 + 18 opisów-tagów `[CantDuel]` itp. + 1 SPECIAL_DESC);
  pokrycie par 100% (1764/1764), ludzkie wpisy nietknięte.
- **Karty deploymentów:** w tabeli statystyk nowe wiersze **Poczytalność**
  (progi `lowMorale`/`panic` z StaticData; (0,0) = brak mechaniki SP) i
  **Typ paniki** (`panicType` → nazwa z plików `PanicInfo*` snapshotu PL,
  fallback EN, inaczej „id NNNN (brak danych)”); pod tabelą
  **Efekt Niskiego Morale** i **Efekt Paniki** (opisy PanicInfo przez
  `kw()` — markup sprite/link zamieniany na czysty tekst); sekcja Pasywki
  z jawnym „**Pasywki:** brak” (510 kart) i notą o wpisach bez lokalizacji
  (28); `_enemy_text_maps` dolicza `Skills_Tutorial` (fallback „umiejętność
  NNNN” zostaje tylko dla id bez danych wcale — 245 id poza lokalizacją).
- **Snapshot odświeżony:** `local/cz_snapshot/pl` nadpisany zawartością
  patcha v6 (2422 JSON), po czym przebudowane wszystkie serie Czytanek
  (`build_reading`/`build_profiles`/`build_ego`/`build_meta`).
- **Patch v6:** `dist/LCB_PL_Polski_26917622.zip` = **7 611 083** B, SHA-256
  `bb25c9128a3d8528bafdb54ae0926a5182d01028e623128e4220a6f6ccd27337`,
  2422 JSON (1420 zmodyfikowanych), `85 392 / 193 309` liści (licznik
  nieoddaje wzmocnienia: wpisy zastąpiły placeholdery pl==EN już liczone),
  `0` znaczników diagnostycznych.
- **Czytanki v6:** `dist/LCB_Czytanki_PL_2026-11-28_v6.zip` = **99** plików
  MD (`fabula_PL` 37, `deployment_PL` 32, `plik_ID_PL` 12, `plik_EGO_PL` 12,
  `plik_META_PL` 6), **2 589 079** B, SHA-256
  `967ab6add18a789e7645787d2d9baeaebce3d30b270d0e7ac640137894385deb`
  (v5 = ta sama struktura + 5 rekordów katalogowych zipa).
- **Dostawa na Dysk Google:** patch
  `LCB_PL_Polski_26917622_v6.zip` (`<ID Dysku>`) i
  Czytanki `LCB_Czytanki_PL_2026-11-28_v6.zip`
  (`<ID Dysku>`); poprzednie wersje (patch v5,
  Czytanki v5) przeniesione do kosza (odzyskiwalne).
- **Testy:** `76/76` po przebudowach. `docs/CZYTANKI.md` (opis kart) i
  `docs/STATUS.md` (odnośnik do v6) zaktualizowane.

## E-023 · 2026-11-28 · Karty deploymentów bez technicznych identyfikatorów (uwagi właściciela) — Czytanki v7

Reakcja na dwie uwagi właściciela do serii `deployment_PL`:

- **(a) Usunięte identyfikatory „czysto techniczne”:** nagłówki kart
  umiejętności, części i jednostek tracą sufiks „ — id NNN” (10 818
  wystąpień); fallback nazwy umiejętności „umiejętność NNN” → „(bez nazwy)”
  (381), fallback części „część id NNN” → „(bez nazwy)” (4); Typ paniki bez
  danych → „(brak danych)” zamiast „id NNNN (brak danych)”; nota o pasywkach
  bez lokalizacji bez listy id (164). Celowo **zostawiono** fallback
  „jednostka NNN” (23 karty, m.in. bestie Prologu 99001–99003) — to jedyne
  rozróżnienie tych jednostek, także w liniach fal etapów.
- **(b) Pasywki tylko gdy istnieją:** sekcja „**Pasywki:**” renderowana
  wyłącznie przy rzeczywistych wpisach (1325 kart); usunięte puste
  „**Pasywki:** brak” (510 kart); przy przypisanych pasywkach bez danych
  lokalizacji krótka nota „*(przypisane pasywki bez danych
  lokalizacji)*” (164 kart).
- **Czytanki v7:** `dist/LCB_Czytanki_PL_2026-11-28_v7.zip` = 99 plików MD,
  2 562 532 B, SHA-256
  `cc183faf658974f7618f5827c57d09899f2f9aef99cd3d5527ea0228576b1500`;
  Drive `<ID Dysku>`; v6 w koszu. Patch v6 bez zmian.
- **Testy:** `76/76`. `docs/CZYTANKI.md` (opis kart) i `docs/STATUS.md`
  zaktualizowane.

## E-024 · 2026-11-28 · Pusta linia przed nagłówkami umiejętności (mikro poprawka właściciela) — Czytanki v8

Bloki „Efekt Niskiego Morale/Efekt Paniki” kończyły się bez wiersza przerwy,
przez co nagłówek `##### Umiejętność: …` sklejał się z linią efektu paniki.
`sp_effects()` dopisuje teraz pustą linię po bloku; skan całej serii
potwierdza **0 nagłówków bez poprzedzającej pustej linii**.

- **Czytanki v8:** `dist/LCB_Czytanki_PL_2026-11-28_v8.zip` = 99 plików MD,
  2 562 510 B, SHA-256
  `76d758f1aa0d71bf371796b86ab22b6b63e4c7db22a7f7b19ad8a6f0fd0bacb8`;
  Drive `<ID Dysku>`; v7 w koszu. Patch v6 bez zmian.
- **Testy:** `76/76`.

## E-025 · 2026-11-28 · Fale czysto fabularnych etapów i przesunięte misje rozdz. 1 (zgłoszenie z gry) — Czytanki v9

**Zgłoszenie:** właściciel (gra w Canto I): „1-1 jest czysto fabularna, nie ma
żadnej walki" — czytanka pokazywała fale chuliganów pod „Etap 1-1 ·
Brum-brum", a kolejne etapy były przesunięte o jeden.

**Diagnoza (dane + wiki jako ground truth):** wiersze `battle-story` rozdziału
1 są przesunięte o +1 względem id misji (wiersz 10101 = misja 1-2 „Dance
Time"): kotwice skryptów `TutorialRenewal_C_N` (10101 → 1-2) i wiki (1-1 =
story episode, no battle; jednostki 1-2..1-10) zgadzają się po przesunięciu.
Dla rozdziałów 2+ id wiersza = id misji (wiersz 10202 = wiki 2-2 „The
Pawnshop": 90004 ×3 + wzmocnienia 90005/90007, Lv 6 = `unitCount` +
`subUnitList` wiersza ✓). Wiersze `battle-ab` NIE używają id misji — id =
podrozdział + porządkowy numer spotkania z Anomalią (dowody: ab „2-16/2-17"
istnieją, a wiki podaje 2-16/2-17 = czysto fabularne; ab „5-13..5-15" — wiki
bez walk; ab 10220..10230 = loch J-03: Pink Shoes, Baba Yaga; wyjątek
potwierdzony: ab 10403 = „Focused Encounter" misji 4-3 wg wiki). Stary kod
przypinał ab do misji o zbieżnych id (fałszywe „Etap 2-1 · Kasyno" z
anomaliami, „Etap 2-20..2-30", surowe „Etap 100101") i gubił 85 wierszy ab w
kolizjach z story.

**Fix (`tools/build_deployments.py`):**
- **(a) Remap misji:** kotwice `TutorialRenewal_C_N` → id misji; gdy wszystkie
  kotwice pliku mają jedno przesunięcie ≠ 0, stosowane też dla wierszy bez
  kotwic (rozdział 1: +1). Prolog i rozdziały 2–10: bez zmian (offset 0).
- **(b) battle-ab odpięte od id misji:** rozdziały główne — tylko wiersze z
  kotwicą (Loch D-02: wszystkie 12 wierszy 1001NN → etap 1-11 „Filia D-02"
  jako „Spotkanie N"); pozostałe → sekcja „Spotkania z Anomalią — Canto N"
  na końcu pliku rozdziału (kolejność = porządkowy numer; nagłówek „Spotkanie
  N", bez fałszywych numerów misji). Pliki wydarzeń (id 91CCNN ⊂ etapy
  wydarzeń) — przypisanie po id bez zmian.
- **(c) Konsekwencje:** etapy czysto fabularne (1-1, 2-1, 2-16/2-17, 3-1,
  5-13..5-15, 7-1..7-2 itd.) zniknęły z serii deploymentów; odzyskane 85
  wierszy anomalii renderuje się w pulach rozdziałów II/III/IV/V/VII/VIII
  (24/25/18/8/9/15 spotkań); karta ×0 „Peccatulum Irae??" z puli Canto VI
  znikła (jednostka ląduje w puli Canto VII, gdzie faktycznie jest walka);
  etykiety części rozdziałów 1–4: „Część `1-N`" → „Canto N (`1-N`)".
- **Pozostawione (bez kotwic, poza zakresem):** surowe nagłówki „Etap
  1100401"/„Etap 110999" (sekcja RPG Canto X) i „Etap 20250401" (wydarzenie)
  — zgłosić właścicielowi przy okazji.
- **Czytanki v9:** `dist/LCB_Czytanki_PL_2026-11-28_v9.zip` = 99 plików MD,
  2 532 807 B, SHA-256
  `2f198dc2c7a7743b044abc1ba2c47625d1d73355f9d95f0d728038eaee06ea25`;
  Drive `<ID Dysku>`; v8 w koszu. Patch v6 bez zmian.
- **Testy:** `76/76`. `docs/CZYTANKI.md` i `docs/STATUS.md` zaktualizowane.

## E-026 · 2026-11-28 · Format „Notatek Dantego": tytuły wpisów, numery i daty zapisków (zgłoszenie właściciela) — Czytanki v10

**Zgłoszenie:** `02_notatki_dantego_PL.md` bez tytułów wpisów, nagłówków i dat
zapisków — wszystkie wiersze treści jako cytaty blokowe „> ".

**Diagnoza:** stary `build_notes_file` renderował zestawy lokalizacji płasko
(cytaty), bez struktury encyklopedii. Struktura jest w StaticData:
`storytheater-dantenote/storytheater-dantenote-1.json` = drzewo (main City →
middle → small → smallDetail, każda kategoria z listą
`danteNoteDetailId`), a `storytheater-dantenote-detail-1..10.json` = metadane
zapisków {id, `titleOrder`, `days`}. Walidacja danych: 98 kategorii z
zapiskami / 176 id (43 i 61 nie istnieją w danych gry), `titleOrder` w każdej
kategorii = sekwencja 1..K, każda kategoria ma hasło w słowniku PL.

**Fix (`tools/build_meta.py` + `index/static-data`):**
- tabele `storytheater-dantenote` + `storytheater-dantenote-detail` dograne z
  OpenLethe (`origin/main 281f0bf9`) do `index/static-data/`;
- `build_notes_file(texts, lang, static=None)`: wpisy jako `## <hasło>`
  (mapowanie nazwy kategorii → hasło ze `StoryTheaterDanteNote*`), zapiski
  jako `### Zapiski #<titleOrder> - <days>` (kolejność wg danych gry); treść:
  wiersze zaczynające się od „- " = punkty listy, pozostałe = akapity
  (każdy wiersz osobnym blokiem); koniec cytatu blokowego „> ";
- zniknął podział na „Zapiski — zestaw N" (techniczne okna odblokowań;
  kolejność teraz = drzewo encyklopedii);
- test `test_notes_keywords_and_details` na syntetycznym StaticData
  (drzewo + metadane w fixturze) — licznik 4.
- **Wynik:** 98 wpisów / 176 zapisków; Złote Gałęzie = #1–#4
  (984.4.26 → 985.2.22) zgodnie z danymi.
- **Czytanki v10:** `dist/LCB_Czytanki_PL_2026-11-28_v10.zip` = 99 plików MD,
  2 535 896 B, SHA-256
  `c2adc62b19782393df66d48a7973c8f6df863355f351c397c38bdc4c337255aa`;
  Drive `<ID Dysku>`; v9 w koszu. Patch v6 bez zmian.
- **Testy:** `76/76`.

## E-027 · 2026-11-28 · Tłumaczenie 133 brakujących Notatek Dantego (PL==EN) — patch v7 + Czytanki v11

**Zgłoszenie:** właściciel zażądał najpierw pełnego tłumaczenia Notatek Dantego
(zakres: 133 wpisy `StoryTheaterDanteNoteDetail*` z PL==EN w cz_snapshot),
zanim fala 4 zostanie wznowiona. Przykład: `DanteNoteDetail_89` (Wielkie
Jezioro).

**Diagnoza:** diff EN↔PL `local/cz_snapshot` → 133 id bez PL; rozkład po
plikach: Detail [12], _2 [25,26,27,30,33,37], _3 [45–58], _4 [67–76],
_5 [77–91], _6 [92–114], _7 [115–121], _8 [122–130], _9 [131–137],
_10 [138–147], _11 [148–163], _12 [164–171], _13 [172–178]. EN treści w
`local/pipeline/tr_dante/dump_batch{1,2,3}.txt`; mapy
`category_map.json`+`meta_map.json` (176/176). Kanon terminologiczny
pobrany z 43 już przetłumaczonych wpisów i z nazw kategorii
(`StoryTheaterDanteNote*.content`): Lustrzane Lochy, Lochy Wydobywcze,
Tylne Drzwi, Głębia Jaźni, Kolej Załamania — Linia 1–5, Wypaczenia,
Poziomy Ryzyka, Nić, Splot Nici, Sprzątacze, Noc w Zaułkach, Palce
(Kciuk/Środkowy/Serdeczny/Mały Palec/Wskazujący), Dom Pająków,
Spopielacz Pojęć, Anamnoczerw, Rozkwitłe E.G.O, Konserwowe Doświadczenie,
Mefistofeles, Kamerdynerzy, Stowarzyszenie Diewiat', Ród Ostrza, Klan
Kurokumo, Monolit, Wędrowiec, Starzec Indygo, Podatek Czasowy, Peccatula
2./3. stadium, Torba Wymiarowa.

**Fix (`local/pipeline/tr_dante/`):**
- `notes_pairs_{a,b,c}.json` — 133 tłumaczeń (kontrola: 133/133 id, 0
  braków; parność liczby wierszy „- " EN↔PL = 133/133; brak markerów
  `<!--`/`■`; zero urwanych konstrukcji); stwierdzono 3 poprawki
  strukturalne (76: rozdzielony ostatni punkt; 93: pełne 7 punktów; 149:
  kontynuacja bez wypunktowania);
- `dante_notes_apply.py` — wgranie przez `TranslationStore.set_leaf`
  (`origin=ai`), klucz logical z `.json` (haczyk znany z LESSONS);
  wynik: 133/133 zapisanych, 0 pominiętych (human), 0 braków źródła;
  stan store: 13 plików detail, 177 liści `.desc` (każde id z
  localize ma PL);
- `local/cz_snapshot/pl/StoryTheaterDanteNoteDetail*.json` — odświeżone
  133 descs (BOM zachowany, format {id, title='', desc});
- **Patch v7:** `dist/LCB_PL_Polski_26917622.zip` = 7 614 185 B, SHA-256
  `368989c678bb5bfbfd44e266a5797ba2284bd26e165a73120ac3f3ccef93f463`;
  2422 JSON (zmodyfikowanych 1429), 85 525/193 309 liści, 0 znaczników
  diagnostycznych; Drive `<ID Dysku>`; v6 w koszu;
- **Czytanki v11:** rebuild `build_meta.py` → `02_notatki_dantego_PL.md`
  ma 99 haseł / 176 zapisków PL (było 43);
  `dist/LCB_Czytanki_PL_2026-11-28_v11.zip` = 99 plików MD, 2 571 855 B,
  SHA-256
  `a31381b047a85921b454ab3e80eb4928bd0ce923c8584536fe4e4a191496dbdf`;
  Drive `<ID Dysku>`; v10 w koszu.
- **Testy:** `76/76`.

**Propozycje terminów bez precedensu (do decyzji właściciela — nie
wdrożono nic wbrew zasadom):** wdrożono ostrożnie z zachowaniem kanonu;
formy użyte w nowych wpisach, które wymagają zatwierdzenia: Poziomy
Ryzyka (Risk Level), Sprzątacze (Sweeper — wcześniej „Zamiatacze” w
starym przekładzie), Serdeczny/Środkowy/Kciuk/Mały Palec/Wskazujący
(Fingers — polskie nazwy palców, wg przetłumaczonych kategorii),
Kamienie Księżycowe (Moonlight Stones), Wypaczenia (Distortion — kanon
kategorii), Spopielacz Pojęć (Concept Incinerator), Anamnoczerw
(Anamnaworm), Podatek Czasowy (Time Tax), Zakład Korekcyjny Traum
Otchłani (Abyss Trauma Correctional Facility), Punkty Przegięcia
(Inflection Points), Wataha (Pack — Heishou i R Corp.), Zespół Autobusu
(Bus Team), bronie rozstrzygające (decisive weapons), Księga Zemsty
(Book of Vengeance). Zachowano EN zgodnie z kanonem organizmów/nazw
własnych: First Kindred, Kindred, Trash Crabs, Tearful Thing, Time
Ripper, The Head, Claws, Arbiters, Inquisitors, Uptie, Wayfarer
Company, Molar Boatworks, King in Binds, Peccatulum Invidiae,
Mang (望)/Shin (心), Muga, Arayashiki,
Nursefather/Apprentice/Proselytes/Proxies/Messengers, Tiekan, Daguanyuan,
Butter Street, Grand Magasin Sisyphe.

**Korekta E-027a (decyzja właściciela 2026-11-28: „Tłumacz ma zawsze
rację"):** Sweeper = **Zamiatacze** (kanon Tłumacza z `Passives.json`
„Zamiataczy"), nie „Sprzątacze" — poprawione wpisy 147 (2 wyst.) +
kategoria `Sweeper` w store/cz_snapshot/02_notatki. Pozostałe
propozycje terminów bez precedensu Tłumacza (Punkty Przegięcia,
Wataha, Zakład Korekcyjny Traum Otchłani, Kamienie Księżycowe, Zespół
Autobusu, bronie rozstrzygające) — bez zmian. **Patch v8:**
7 614 182 B, SHA-256
`c8744a472373cb599de9e89ff57a5fa1b4df9e18ef91e7e50bf7fb201e37eeba`;
Drive `<ID Dysku>`; v7 w koszu. **Czytanki
v12:** 99 plików MD, 2 571 864 B, SHA-256
`59622a0f541fa212dbecd71140b2edbeab3b2224147aed88d997ef9df0547324`;
Drive `<ID Dysku>`; v11 w koszu. Testy `76/76`.

## E-028…E-036 · 2026-11-28…29 · Fala 4: odzywki Tożsamości, limbo, „Kierownik”, komentatorzy, piosenki, start RPGSystem, LC_PL4 (wpis odtworzony w E-086)

Wpisy tego zakresu nie trafiły do dziennika w PR #3; odtworzono je z
`local/fala4/RESUME.md` (skróty commitów odnoszą się do gałęzi PR #3,
dostępnej jako `refs/pull/3/head`). Wszystkie wpisy AI z tego okresu były
zapisywane skryptami `local/pipeline/*` z pominięciem importera — od E-086
są w magazynie wyłącznie przez zwrotkę `R01`.

- **E-028** — numer nieprzydzielony w żadnym źródle (luka w numeracji).
  W tym czasie: PRIORYTET-1 nazwy przeciwników/umiejętności (1 568 liści,
  32 pliki `Enemies*`/`Skills_Enemy*`) i P84-REDO (310 liści, zasada nazw —
  lekcja 31).
- **E-029** — odzywki Tożsamości (polecenie właściciela „aż do Canto V”):
  76 Tożsamości wydanych do 2023-11-16, 7 partii, 1 789 kwestii; etykiety
  typów kwestii dla wszystkich Tożsamości (6 540 liści). Tożsamości po
  Canto V zostają po angielsku (D-13, `O-08`).
- **E-030** — audyt „limbo” (przekłady w paczkach bez zapisu w magazynie):
  RPGSystem 138 / Announcer 63 / BgmLyrics 5 → dopisane (3 212 liści).
- **E-031** — Dante = „Kierownik” (kanon Prologu Tłumacza): 211 wpisów AI
  „Zarządc-” → „Kierownik-”.
- **E-032 / E-032b** — komentatorzy walki: 1 917/1 917 (parts_50…69).
- **E-033** — piosenki `BgmLyrics`: 501/501 (parts_70…79) + `BgmLyrics_Pv`.
- **E-034** — start RPGSystem: parts_81…85 (seq 12526–13230). Uwaga:
  wcześniejsze opisy „E-034…E-079/E-083 = parts_81…130” były skrótem
  myślowym — numery E-035…E-038 dotyczą innych prac (niżej i E-037/E-038);
  kolejne partie RPGSystem mają własne wpisy E-039…E-084.
- **E-035** — integracja zwrotki Tłumacza `LC_PL4` (13 plików widoków:
  1 681 przetłumaczonych, 3 263 odziedziczonych, 4 944 adresów,
  `replaced_ai` 4 775, 0 błędów).
- **E-036** — zapis paczek fali 4: Announcer + BgmLyrics (2 753 liści) i
  RPGSystem częściowo (4 114 liści).

## E-037 · 2026-11-29 · Nowa seria Czytanek: Historie Grzeszników (ID Stories) + rebuild 5 serii PL (patch v15, LC_PL4) — Czytanki v17

**Nowa seria** — Historie Tożsamości jako dialog w układzie fabuły
(zgłoszenie właściciela: „plik .md do czytania Historii Grzeszników,
format dialogów jak w istniejących Canto”):
- `tools/build_idstories.py` — builder serii `historie_ID`; dane
  `StoryData/{pl,en,kr}/P*.json` (186 plików = 155 historii + numery
  wariantów), przypisanie Grzesznika przez sekcję `identity` z
  `wiedza/indeks_fabuly.json`; tytuł nagłówka z
  `StoryTheaterPersonality` („tytuł historii” — nazwa Identity);
  `render_scene` z `build_reading.py` (format Canto: **Mówiący**
  (*tytuł*): wypowiedź, narrator kursywą, `PL | EN` przy fallbacku);
- `czytanki/historie_ID_PL/` — **13 plików**: `00_spis` + 12 Grzeszników
  (kwestie/historie/EN-fallback: YiSang 16/873/11, Faust 15/821/11,
  DQ 15/1111/12, Ryōshū 15/987/11, Meursault 14/749/11,
  HongLu 16/1115/13, Heathcliff 17/1107/13, Ishmael 15/854/12,
  Rodion 16/1332/12, Sinclair 16/913/12, Outis 15/983/12,
  Gregor 16/1150/13). Commitowane: tylko `historie_ID_PL` + EN snapshot
  pozostaje poza gitem zgodnie z konwencją snapshotów.

**Rebuild 5 serii PL** z odświeżonego `local/cz_snapshot` (po E-035
LC_PL4 + E-036 apply fala4 — wszystkie buildery zawsze z argumentami,
default-args tworzy EN): `build_reading|build_profiles|build_ego|
build_meta --lang pl` + `build_idstories --lang pl`. Delta: 12×
`plik_ID_PL` (karty tożsamości + głosy z LC_PL4), `plik_META_PL/02_
notatki_dantego` + `05_piosenki` (E-036); `fabula_PL`, `plik_EGO_PL`,
`deployment_PL` bez zmian.

**Czytanki v17:** `dist/LCB_Czytanki_PL_2026-11-29_v17.zip` = **112
plików MD** (99 + 13 historii_ID), 3 029 517 B, SHA-256
`f3a3fa6aed37f12d00f4cb3e6c2e115bcdf3c0bb24e3cddf8c262c2fc4213891`;
Drive `<ID Dysku>`; v16 w koszu.

**Patch v15:** `dist/LCB_PL_Polski_26917622.zip` = 7 679 188 B, SHA-256
`f82c7d13100d06db60be4d33af6f02637fe1102367e7de48a225dd6aeef85146`;
2424 JSON (1884 zmodyfikowanych), **107 777/193 309 liści**, 0 znaczników
diagnostycznych — zawiera E-035 (LC_PL4: karty tożsamości + notatki
Dantego) i E-036 (Announcer + BgmLyrics + RPGSystem 12526–13230);
Drive `<ID Dysku>`; v14 w koszu. Testy `76/76`.

## E-038 · 2026-11-29 · Dymki bitewne: ASCII cudzysłowy → polskie „…” (zgłoszenie z gry) — patch v16

Zgłoszenie właściciela: część dymków z luźnymi komentarzami Grzeszników
podczas walk poprzedzona znakiem `"` (ASCII). Diagnoza: rodzina
`BattleSpeechBubbleDlg` (dymki bitewne) — 23 wpisy PL z ASCII `"`
zamiast polskich znaków cudzysłowu; 6 z nich zaczynało się od `"`
(sygnał z gry), 13 miało mieszankę „…” + ASCII domknięcie, pozostałe
4 kompletne pary ASCII. EN/KR też mają cudzysłowy w tych wpisach, więc
parność z oryginałem zachowana — poprawiona tylko typografia.

**Fix:** transformacja store `tlumaczenie/pliki/BattleSpeechBubbleDlg*.json`
(4 pliki, 23 wpisy): poza tagami markup `<...>` każdy ASCII `"`
po polskim otwierającym `„` → `”`; w tekstach bez `„` — naprzemiennie
`„`/`”`. Weryfikacja po transformacji: 0 ASCII poza tagami, „=” zawsze
w parach (46/46). Kwestie `.dlg` PV/EGOVoiceDig i etykiety — czyste (0).

**Patch v16:** `dist/LCB_PL_Polski_26917622.zip` = 7 679 199 B, SHA-256
`a20a153d4e9de909f1dc9a96c37758952688f0fa6247db486c1685a01b743ebe`;
2422 JSON (1884 zm.), 107 777/193 309 liści, 0 znaczników
diagnostycznych; Drive `<ID Dysku>`; v15
`<ID Dysku>` w koszu. Czytanki bez zmian (v17).
Testy `76/76`.

Nota techniczna: store PL trzyma łamanie wiersza jako literal `\n`
(konwencja całego przekładu; gra rozwija sekwencję przy renderze
dymków/tekstów — potwierdzone wieloma wersjami patchy w grze). Przy
odtworzeniu sandboxa (`local/` czyszczone) repo odtworzono przez
`git fetch origin <branch> && git reset --hard origin/<branch>`.

**E-038b (decyzja właściciela: „usuń te cudzysłowy w ogóle"):** z 25
wpisów `BattleSpeechBubbleDlg*` usunięto wszystkie cudzysłowy (23 po
E-038 + 2, które miały polskie pary już wcześniej: 10SV-032, twth).
Cudzysłowy nie wracają — dymki bez nich są spójne z większością korpusu.
Naprawiony przy okazji efekt uboczny czyszczenia (BAT18-06: zjedzona
spacja po `</i>`). **Patch v17:** 7 679 066 B, SHA-256
`169438814192cff64d107d6dc7b776b528779fbeb06ffd0e5cb0745ef5a37410`;
107 777/193 309 liści, 0 diagnostyki; Drive
`<ID Dysku>`; v16 w koszu. Testy `76/76`.

## E-039 · 2026-11-29 · Wznowienie fali 4: RPGSystem parts_86 (13231–13370) — patch v18

**parts_86:** `local/fala4/build_parts_86.py` — 137 seq (13231–13370;
floor-1-b ciąg dalszy + floor-1-c1 Kromer). 1. run ✓ (137/137;
set-equality + token + break + LEN parity). Typo-pass właściciela:
17 poprawek (literówka „ucieśo”, orfany „na about”, styl: „nadano→
przybrał”, „głosicie→mianujecie (zdemodowaną”, fem projektantki),
„Jakże ma się→Jak się przed tym w ogóle”, „W powietrzu nad działem
perfum”, „Moje rozkazy przyszły za późno”). Kanon: „Symboliczny” i
„Cień” (the Symbolic/the Shadow — Le Rouge filozofia światów Grand
Magasin Sisyphe), Mannequin EN 1:1, Złota Gałąź/Skóra/Żywica, chłonka
(Lymph), Niemodne Ubranie Rouge, Kaki (Le Kaki), labelka, wybieg,
Kromer 1:1, „Cue Kromer”→„Wchodzi Kromer”, Dante męski, buława,
300 milionów ludzi, „*wzdycha*”.

**Apply:** `fala4_apply --fams RPGSystem --partial` — 4326 liści /
959 par; 1 TOKEN MISS (13346: KR „오리가미 컬렉션 N°92, 5 중에 1” — PL
trzyma EN 1:1 „[Origami CollectioN ° 92, 1 of 5]”, nawiasy to literał
wyświetlany — triage, nie blokuje). MANIFEST: **100 729/193 309**
(human 11 934, ai 88 795). Testy `76/76`. Commity: builder+parts
`ecceafc3`, apply `8d91aeb3`.

**Patch v18:** 7 678 908 B, SHA-256
`4308c31b7da86d8714a7399ebdf6f97c98ca85571561131f20fe4a40618f94a3`;
2422 JSON (1884 zm.), 107 989/193 309 liści, 0 diagnostyki; Drive
`<ID Dysku>`; v17 w koszu. RPGSystem stan:
**684+137=821/6742**; missing 5921 od seq 13371 (rpg_work_g.txt do
wygenerowania).

## E-040…E-046 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_87…93 (13371–14350) — patch v19

Siedem chunków w jednej turze (957 seq, ~136–138 każdy; każdy: dump
`rpg_work_[g–m].txt` → builder → 1. run ✓ → apply `--partial` → testy
76/76 → commit+push bezzwłocznie):
- **parts_87** (13371–13510, 138): floor-1-c1/c2 — pętla po Kapelanie,
  Źródło (Fount), Zlikwidowane, zapiski Pwie na słupie, gałki=waluta
  (siostra Kromer), rozmowy w toalecie (czworo/piętro, kalambur
  W.C./W.Z.), Meursault „w magazynie”, układ z pracownikiem.
- **parts_88** (13511–13650, 137): Symboliczny/Cień explicite, Le Kaki
  porwania, Konserwowe Doświadczenia (canon z notatek Dantego),
  podróbki Gustave'a (Bernard/Laura, kaucja, Gniazdo, Zaułki), pun
  „rzeczowo”/„rzecz oczywistą”, Wieża Sisyphe/kadź.
- **parts_89** (13651–13790, 137 = 104 nowe + 33 reuse): frakcje
  Noir/Rouge/Kaki, materiał=klienci, łaty Złotej Żywicy, Wypaczenia,
  floor-2-b start (głos #515aee). **Nowe narzędzie:** `rpg_reuse.py`
  buduje `en2pl.json` (EN→PL z przetłumaczonych parts) — buildery
  od parts_89 automatycznie recyklingują identyczne EN (duplikaty
  floor-1-b w floor-1).
- **parts_90** (13791–13930, 136): Kołyska (Cradle canon) budowa,
  Rouge uczta na Noirach, karmienie kokonu, nożyczki Alterationist,
  Konserwowe Widowisko („ma puce” FR 1:1, 78 odsłon), narodziny
  dziecka, **Dying Noir EN 1:1**, Dyrektorka Marki, Heathcliff vs
  dzieciak (bebop EN 1:1).
- **parts_91** (13931–14070, 137): Pwie noworodkiem (14015), Faust o
  instynkcie, śmierć Dyrektorki, Złota Skóra Dyrektorki, Luxury Hall:
  Poziomy Prestiżu, incydent z kuponem na włosy, gwóźdź/młot (wybór
  drogi), floor-2-c1 (głos o słońcu).
- **parts_92** (14071–14210, 136): **Złoty Gwóźdź** (Golden Nail),
  Głos Boga #7d7d7d (polski archaiczny), Kapelan/**Przybytek**
  (Tabernacle), **Umar EN 1:1**, Jeanne 1:1, czarna lista klientów,
  głos #E1B643 o gwoźdźowanej Kołysce, 14122 z łamem literal.
- **parts_93** (14211–14350, 136): **Le Noir Hammer EN 1:1**, śmierć
  dziecka (urywana kołysanka), Gesellschaft/Faustów, floor-3-b:
  Jeanne ponownie, kramarka przybita gwoździami, matka Meursaulta
  na taśmie magnetofonowej, „Ubeeerrz” (#cf0000, donned→ubrany),
  Two-piece EN 1:1.

**Patch v19:** 7 679 977 B, SHA-256
`fb82f973830d767b0a86c3628b98e0729bfffaf5d1dbd605cb8d0b14b083e170`;
2422 JSON (1887 zm.), **109 063/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v18 w koszu.

RPGSystem: **1778/6742** (missing 4964, od 14351; zrzut
`rpg_work_n.txt` gotowy). Sandbox zrestartowany między turami —
repo odtworzone fetch+reset --hard (jeszcze raz; procedura żywa).

## E-047…E-051 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_94…98 (14351–15049) — patch v20

Pięć chunków w jednej turze (692 seq; sandbox restart na starcie —
recovery fetch+reset, zrzut `rpg_work_n.txt` regenerowany):
- **parts_94** (14351–14490, 138): koniec pętli floor-3-b („stagnacja”,
  filary, asymilacja), **Jeanne o Liquidacji**: nie pętla czasu, lecz
  czyszczenie wspomnień klientów (T Corp., upadek Lobotomy
  Corporation, restart systemu), 4 Olbrzymy warunkiem pełnego resetu,
  Noiry wrogami (Dyrektorka Marki), Złota Żywica jako opoka domu,
  Alterationist przygotowana na ścięcie („ciach-ciach”).
- **parts_95** (14491–14630, 139 = 137+2 reuse): śmierć Alterationist
  (nożyczki = szkielet), narady pełzających Noirów (Punkt obrad,
  protokół, smak narady słony jak łzy), dar dziecka przyjęty przez
  kramarkę (czerwona chusteczka, „błogosławiona”), instalacje-artefakty
  na skórze (zapiski twórcy), centrala łączności, **Otrzymano Martwego
  Ptaka** (HUD canon), skarpety-funkcjonalne.
- **parts_96** (14631–14770, 137 = 136+1 reuse): ekspozycje floor-3-b:
  **Origami CollectioN° 92** (etykiety EN 1:1 z zachowaną spacją
  „CollectioN °”), **Prêt-à-porter**, **Złota Przędza** (Yarn) 0,00015%,
  sztaboret (strawer), kaftan/formalny garnitur, **Differential of
  Falling** (Seria 1–3: Cynthia/Siegel/Stockmann), Les Oiseaux, Jeanne
  o „kradzieży” i „zniszczeniu mienia”, walka z Rouge (szarża, wcięcia
  w ścianach), Mobiles EN 1:1.
- **parts_97** (14771–14910, 139): ruiny floor-3-c2 (zwalone filary,
  martwe ptaki, stare taśmy z Głosem), list do Kierownika Piętra 3F,
  Certyfikaty Autentyczności Le Noir, floor-3: Meursault o matce i
  romantycznych (Sisyphe System, N Corp.), „zasłonięte” religie,
  kramarka ukarana gwoździami (jej „kara”), **Kierownik Piętra 3F:
  Narrator Nieskończoności**, klatka z **Taśmą Magnetofonową Systemu
  PA** (Otrzymano …), !CIENIOWA BITWA!.
- **parts_98** (14911–15049, 138): kramarka w rozpaczy (kokon
  czerwonych dłoni — narodziny Wypaczenia), narady ciąg dalszy
  (Outis/Meursault o torturach), głowa Meursaulta otwarta przez
  Alterationist („szuflady” bez zgody — kodeks), **Enthralled Noir EN
  1:1**, „wycofanie” produktów marki (recall), rzadkość=scenariusz
  luksusu, **Jeanne: śmierć w symulacji jest ostateczna** (B1 dla
  świeżego startu — niegdyś), ciała w N Corp. się rozpadają.

**Patch v20:** 7 683 049 B, SHA-256
`13eeea4310b5470c392d351cbc789ac2bb94ecd7e5094265b0108ae9389cbd7f`;
2422 JSON (1887 zm.), **109 896/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v19 w koszu.

RPGSystem: **2469/6742** (missing 4273, od 15051; zrzut
`rpg_work_s.txt` gotowy). `rpg_reuse.py` → en2pl **2404**
(parts_81..98, range (81,99)). Nowy kanon: Liquidacja (Liquidation
1:1), Złota Przędza (Golden Yarn), Złota Tkanina (Golden Fabric),
Martwy Ptak (Dead Bird), narada (meeting), Punkt obrad (Agenda),
Kierownik Piętra (Floor Manager), Narrator Nieskończoności, Enthralled
Noir EN 1:1, „wycofanie” (recall), Mobilność nie — Mobiles EN 1:1,
Mannequin=mannequin rozróżnienie wielkie/małe.

## E-052…E-056 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_99…103 (15051–15750) — patch v21

Pięć chunków w jednej turze (681 seq, 130–140 każdy; 4/3/0/0/0 dup):
- **parts_99** (15051–15190, 138 = 134+4): Noiry po recall (Certyfikat
  Autentyczności, VIP), Jeanne o Olbrzymach (filary, strach przed
  czymś), taśma 10/200/500 lat, Rouge „desiderują” (1:1), kokon
  dziecka (#E1B643 „To słońce” — Meursault: matka), legendarne ostrze,
  sentrala CCC (Centrum Dowodzenia i Kontroli), skarpety dla Outis,
  Origami „CollectioN° 92, 4 of 5”, Prêt-à-porter powtórki.
- **parts_100** (15191–15330, 137 = 134+3): ekspozycje floor-3 warianty,
  **D.R.A.B. Ryōshū** („Daremne. Rutynowe. Amatorskie. Beznadziejne.”
  — akronim PL z tymi samymi inicjałami), narada końcowa („Mam dwie
  nogi”? nie — jeden/dwa, uchwała odrzucona), quest **Gwóźdź/Złota
  Tkanina/Motka/Kokon** (B1/B2, Flannel EN 1:1), rdzeń kręgowy=gwóźdź
  („Jest <i>zdefiniowane</i> jako gwóźdź”), floor-4-b: Don Quixote
  archaiczna („W-kimże?”, Fikser, Dostojny Kierownik Esquire).
- **parts_101** (15331–15470, 135): nadanie imienia Pwie (bułgotanie
  Buu/Pwuh/Pwuhie/Pwie EN 1:1), Hong Lu archaiczny o nudzie (10 rund
  wpatrywania), Jeanne o Złotej Gałęzi i byłej miłości (<i>domknięcie</i>),
  **Hala Obuwnicza**: Jedna Noga/Cztery Nogi (canon c45), tirada,
  cios Pwie („Mam dwie nogi. Ale stoję na jednej nodze”), but dla Pwie.
- **parts_102** (15471–15610, 135): **Hala Mebli**: lampa EN 1:1 (4 000
  gałek, jęzory), **Happy Closet EN 1:1**, Meble (Furnishings) EN 1:1,
  „kewl~” EN 1:1, colección DQ (hiszp.), wefiksacja (infixation),
  U-u-spokójcie się, tysiąccalowe spojrzenie (typo-fix po apply).
- **parts_103** (15611–15750, 136): Meble chytają wszystko („Yoink!”),
  kanapa roszczeniowa, sprawiedliwy podział (Kotara), **Red Mist** odznaka
  (b EN 1:1), śmierć Happy Closet (odznaka Fiksera + czerwona
  chusteczka Pwie na pozostałościach), Meursault: „Ich chciwość była
  ich zgubą”.

**Patch v21:** 7 685 770 B, SHA-256
`9f2c222b0d6a85632c068c7d6dd21e6af86535c3525c221fab8b6925ad346ac3`;
2422 JSON (1887 zm.), **110 760/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v20 w koszu.

RPGSystem: **3150/6742** (missing 3592, od 15751; zrzut
`rpg_work_x.txt` gotowy). `rpg_reuse.py` range rozszerzony do
(81,104) → en2pl **3077** (parts_81..103). Nowy kanon: Złota Motka
(Golden Skein), Złoty Kokon (Golden Cocoon), Flannel/Rocking Chair/
Red Mist/Fikser odznaka EN 1:1, kewl~/Yoink/Far out/W-kimże EN 1:1,
Hala Obuwnicza/Hala Mebli, Panie Lampie, tysiąccalowe spojrzenie.
Pułapka: łańcuch z `cd local/fala4` w środku znowu zjadł apply —
wykonany osobno z ROOTA (lekcja utrwalona).

## E-057…E-062 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_104…109 (15751–16590) — patchy v22/v23

Sześć chunków w jednej turze (840 seq, 140/134/139/138/140/138; dup
0/0/1/1/4/3):
- **parts_104** (15751–15890, 140): floor-4-c2 — Dorothea EN 1:1,
  Mrug (Blink, ×32 łącznie), [WYPRZEDANE], Kolekcja Le Rouge
  Malletier/Chevalier EN 1:1, Rocinante EN 1:1, Golden Fiber→**Złote
  Włókno**.
- **parts_105** (15891–16030, 134): Golden Thread→**Złota Nitka** (≠
  Tkanina/Przędza/Motka/Kokon), Golden Eye/Tooth/Hair→Złote
  Oko/Ząb/Włosy, **Świecące Buty** (Luminous Shoes), **Kapcie Odłamka
  Serca**, **Centrum Zagubionych Dzieci**, **Kara Sisyphe**; 2
  niepowodzenia buildera (BRAK 16030 — tail poza podglądem; LEN 16018
  151>160 — skrócenie).
- **parts_106** (16031–16170, 139): Renée/**Le Néant** EN 1:1, Briand
  EN 1:1 (modelka 6F), dusza dająca (giving soul), **Pan Czerwone
  Spojrzenie** (Lord Red Gaze), młoda **Charon** EN 1:1; 9 błędów
  językowych poprawionych wsadowo PRZED runem buildera.
- **parts_107** (16171–16310, 138): „bus!" EN 1:1 kursywą,
  **Karmazynowy Bóg** (Crimson God), **Dziewczyna Trawiasta** (Grass
  Maiden), Jedna Noga/Cztery Nogi/Dwie Nogi, Courthouse/Plaza Sisyphe
  EN 1:1, [OSOBA ZAGINIONA]/Hala ■■■, **Złota Żywica** (Golden Resin),
  N Corp. EN 1:1, słońce=Carmen (żeńskie), Kaki l.mn. EN 1:1, kręg L2
  EN 1:1, „Ma puce" (Jeanne); łam EN 16257/16258.

**Patch v22:** 7 687 162 B, SHA-256 `1f83fbbf…`; 2422 JSON (1887
zm.), **111 216/193 309 liści**, 0 diagnostyki; Drive
`<ID Dysku>`; v21 w koszu.

- **parts_108** (16311–16450, 140): Carmen=słońce (żeńska; głos
  #E1B643 nad kokonem dziecka), Jeanne i Złota Gałąź (wymiana matki
  Meursaulta), legenda broni Jedna Noga; 4 reuse.
- **parts_109** (16451–16590, 138): lampa 4 000→3 900 gałek (2,5%
  zniżki), Happy Closet=„dusza dająca", serce cięte na trzy równe
  części, **Kino Konserwowe** (Canned Film EN 1:1; „Samotny Fikser
  Odpływa w Zachód Słońca"), prolog strachu Jeanne („przed
  <i>wszystkim</i>"), Olbrzymowie obserwujący Grand Magasin z
  zewnątrz; 3 reuse.

**Patch v23:** 7 687 086 B, SHA-256
`204a9d4c09574e4243af6ff34ec9404bd4910797595f5c4d02e38a0cfe90d246`;
2422 JSON (1887 zm.), **111 697/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v22 w koszu.

RPGSystem: **3839/6742** (missing 2903, od 16591; zrzut
`rpg_work_ad.txt` do wygenerowania). en2pl **3077** STALE — range
(81,104), parts_81..103; odświeżyć do (81,110) przed parts_110.

## E-063…E-066 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_110…113 (16591–17150) — patch v24

Cztery chunki w jednej turze (548 seq, 138/137/138/135; dup 0/1/0/0):
- **parts_110** (16591–16730, 138): Olbrzymowie = ci, którzy się boją;
  papier „Złota Tkanina i Gwóźdź”; misja Jednej Nogi (Dwie Nogi EN 1:1,
  luksusowa etykieta, dress code); Flesh Lamp 16654 EN 1:1; doniczki
  (Xichun/Yihongyuan, Nicolina); floor-5-b: kurtyna, **cnota** (Kromer!),
  Głos Boga #7d7d7d (młot, Sisyphe), restauracja = stół jadalny,
  Wriggley zjedzony przez Pwie, kokon/poczwarka.
- **parts_111** (16731–16870, 137): Buffet ogłasza ucztę (#cf0000);
  Alterationist pokoleń EN 1:1; historia domu towarowego ([Złota
  Gałąź], [Epoka Oświecenia/Barbarzyństwa/Odcięcia], [Upadek
  Olbrzyma]…); aforyzmy [Błąkający się/Zakotwiczeni/Przypięci];
  Wriggley = encja rodzicielska Złotego Kokonu.
- **parts_112** (16871–17010, 138): Carmen (głos słońca #E1B643)
  „Meur” EN 1:1; Buffet=Pwie przymierze i pytanie o pustkę;
  Olbrzym-kucharz: Rouge'owie/Kaki l.mn./Néanty, **Kapelan** (Chaplain),
  **Strażnik** (Warden), Zegarogłowy, nadgodziny Olbrzymów, „dress code”.
- **parts_113** (17011–17150, 135): Kromer (Olbrzym-porucznik?) żegna;
  floor-7-c2: dach Grand Magasin („ma puce” 1:1), pokój Matki
  Meursaulta (płaszcz z pierwszej wypłaty, Konserwowe Doświadczenia,
  Nawóz Doświadczeń); floor-b1-b: Mięsna Soda, Szef Kuchni, bilet/kompas
  („clocking out”), Porterzy Rouge, Skóry z B3; łam końcowy 17051.

**Patch v24:** 7 689 648 B, SHA-256
`5c1f8d99fc2a3649dbbbbbe40805d4ba3e59b306ba0b55eb5560c29538a5ca7b`;
2422 JSON (1887 zm.), **112 323/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v23 w koszu.

RPGSystem: **4527/6742** (missing 2215, od 17151; zrzut
`rpg_work_ah.txt` do wygenerowania). en2pl **3892** (range (81,110)).
Nowy kanon: Dwie Nogi (Two-legs), Kapelan (Chaplain), Strażnik
(Warden), Mięsna Soda (Meat Soda), Szef Kuchni (Head Chef), Porterzy
(Porters), Nawóz Doświadczeń (Experience Fertilizer), Rouge'owie/
Noiry/Néanty l.mn., Kaki l.mn. EN 1:1, „ma puce” EN 1:1, Buffet EN 1:1,
„dress code” 1:1, rib eye EN 1:1.

## E-067…E-069 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_114…116 (17151–17570) — patch v25

Trzy chunki w jednej turze (416 seq, 138/138/140; dup 1/0/1):
- **parts_114** (17151–17290, 138): B1 domy/mięso (zsyp — dust chute,
  „Herr Gregor”, vendinginformator), definicja Mięsnej Sody,
  Rouge'owie vs Noiry (portfel), **Rozmyślania Zdobyczy** (Ruminations
  of the Prey), Liquidacja ukrywana przed Grzesznikami („Frau Faust”/
  „Herr Gregor” 1:1), **Hala Skór** (Leather Hall), Sous Chef i jej tic
  „słyszycie?” (you hear?), Złoty Kokon w magazynie mięsa Boucher;
  17288 trailing space EN (bez łamu).
- **parts_115** (17291–17430, 138): Sous Chef negocjuje, filozofia
  Boucher („kokony oszukują język”), **Shore EN 1:1** (Targ Rybny,
  larwy wracające do morza), ocalała larwa, Meursault „Nie kłamię”,
  **geneza Wriggleya** („Wrigglewriggle…” → „Wriggly” → „Wriggley”);
  17325 spacja wiodąca EN, 17387 trailing space EN.
- **parts_116** (17431–17570, 140): imię Wriggley; Jeanne #ebcaa2
  („przybijać dalej”, matka Meursaulta); Faust↔Dante („odrobiła wagę
  Faust”); B2 eskalatory (Pwie wybiera „jak Wriggleya”); zbiornik
  wodny (mielenie stworzeń, „Śmierć to koniec?”), zakopany statek
  (plaża U Corp.), Sous Chef skatowana → **Złota Skóra Sous Chef**;
  17530 łam EN, 17519 brakujący zamykający „>” w RAW (edit pre-run).

**Patch v25:** 7 690 868 B, SHA-256
`a423226351fbd7e9428e95e264c29c353a653d336860b81ad7bee70102605867`;
2422 JSON (1887 zm.), **112 857/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v24 w koszu.

RPGSystem: **4805/6742** (missing 1937, od 17571; zrzut
`rpg_work_ak.txt` do wygenerowania). Nowy kanon: Rozmyślania Zdobyczy
(Ruminations of the Prey), Hala Skór (Leather Hall), zsyp (dust chute),
Frau Faust/Herr Gregor EN 1:1, „słyszycie?” (you hear?), Sous Chef
EN 1:1, Shore/Targ Rybny, larwa (f), „dotykasz, kupujesz”, Złota
Skóra Sous Chef, plaża U Corp. EN 1:1.

## E-070…E-072 · 2026-11-29 · Fala 4 ciąg dalszy: RPGSystem parts_117…119 (17571–17990) — patch v26

Trzy chunki w jednej turze (413 seq, 139/138/136; dup 0/1/1):
- **parts_117** (17571–17710, 139): ramię Gregora za Złotą Skórę
  (czerwona linia → restart do toalety), Sous Chef atakuje (ramię
  Meursaulta), Cieniowe; floor-b1: **Sekcja Świeżego Mięsa** (Fresh
  Meat Section), Rodya/Ezra, Frau Faust opowieści, eskalatory
  (Grzesznicy nie mogą oddalać się od podmiotu); łam końcowy 17691.
- **parts_118** (17711–17850, 138): Sous Chef ucieka i wraca (trzy
  lizania ramienia Gregora), wymiana Rozmyślań Zdobyczy za Złoty
  Kokon, Jeanne #ebcaa2 („Gratulacje, ma puce”), przejście po schodach
  na B2, **Zupa Chef** (Soup Chef), Camemblack Scabbardfish EN 1:1,
  Hala Jedzenia (Food Hall) ≠ Sala Jedzenia (Food Court).
- **parts_119** (17851–17990, 136): Noir-urzędnik (**Hala Odzieży
  Codziennej** — Casualwear Hall), domy-mimy (**Fragment Mapy**),
  klienci-sprzedawcy kierunków (spiralne skorupy = ślimaki), debata o
  nostalgii (Meursault odmawia sody), **Złoty Kokon płacze**, kawa
  Matki (Jeanne „pułapka znajomości”), start B2: **Kolorowa Motka**
  (Colorful Skein), Executive Manager EN 1:1, **Queueing Needlekin**;
  17930 spacja przed „>” EN.

**Patch v26:** 7 690 798 B, SHA-256
`cff084b4728bd8cc2e3b396f2a67acf319e43a0458bbc185c7c5d64bb90ae410`;
2422 JSON (1887 zm.), **113 296/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v25 w koszu.

RPGSystem: **5079/6742** (missing 1663, od 17991; zrzut
`rpg_work_an.txt` do wygenerowania). Nowy kanon: Fragment Mapy (Map
Fragment), Hala Odzieży Codziennej (Casualwear Hall), Hala Jedzenia
(Food Hall), Kolorowa Motka (Colorful Skein), Sekcja Świeżego Mięsa
(Fresh Meat Section), Executive Manager EN 1:1, Queueing Needlekin
EN 1:1, Camemblack Scabbardfish EN 1:1, Zupa Chef (Soup Chef),
Cieniowe (the Shadowed), „robaczy-robaczy” (buggy-buggy).

## E-073…E-079 · 2026-11-30 (pierwotnie błędnie 2026-12-01) · Fala 4 ciąg dalszy: RPGSystem parts_120…126 (17991–18970) — patch v27

Siedem chunków w jednej turze (915 seq, 134/139/140/136/138/133/135; dup
0/0/0/0/0/0/1):
- **parts_120** (17991–18130): B2 Oficer Le Noir, Złota Farba, Pwie/Wriggley
  (Cichy Deathmatch, A.A.A. = widownia w każdym wieku, „C.-enzurowane”),
  Fałszywy Głos, rewizja „od rąbka do kołnierza”, Palette z Farbiarni
  (siostra Pwie? M.Q.), układ motka za drogę w dół; „obcy” potwierdzone.
- **parts_121** (18131–18270): Głos Przeznaczenia, skrzyżowane nici, A.Y.B.D.
  („czy jesteś ślepy, dureń”), Kierownik Personelu Le Noir (chwali się),
  Annette Alterationist, nożyczki↔Złota Żywica, ulubiony kolor siotry =
  błękit nieba, Putty EN 1:1, L'Incolore, „Im wyższe słońce, tym krótszy
  cień”; typo 18106 złapane pre-run („zablokowała m ją”).
- **parts_122** (18271–18410): Południowy Błękit, filozofia kolejki (Yi
  Sang), Kromer przeniknęła w ścianę, maszyna: ekstrakcja/przędzenie/
  barwienie, nici ze skóry Meursaulta (S.I.T./S.E.N.I.T. „rozdziel każdy
  nerw w nici”), Araya radzi przestać jak dziecko, farby z etykietami,
  T.A.R.T. „palący i rapsodyczny smak”, kanapa; typy 18307/18399 pre-run.
- **parts_123** (18411–18550): Kromer/#515aee „jak zawsze…”, skróty Ryōshū
  EN 1:1 (I.O.T./D.D./D.E./N.O.W./C.H./M.B./W.W.A./A.B.), „Zegarze”
  (Clock), Kapelan, godzina wyrzutu, Jeanne #ebcaa2 (głośnik, „Jak zawsze
  dżentelmen”), Meursault↔Jeanne „granie boga”, Prestiżowy Tier, L'Incolore
  (głębinowa farba, bez kolejki), „bulgot-bąble” w łzy, S.L.O.P. (gloss EN);
  EN-remnant 18411 („thanks”) złapany pre-run; 18524/18561 EN trailing
  space zachowane w PL.
- **parts_124** (18551–18690): L'Incolore u Nakeda (serce zmechaciałe =
  pilled), Outis sprzedaż („Naprawdę coś ty”), Naked: piąte piętro
  marzeniem; trzy twarze Kierownika Piętra B2F przyjmują kokon, „Starodawna
  rzecz przychodzi”, M.U.G. = „Śmiertelnie Pilny Prezent”, T.M. =
  „Zegarze, ruszaj” vs „czas zmanipulowany”, kokon pożarty a wraca (związany
  z Meursaultem), pokój Kierownika Piętra, sprzedawca igieł.
- **parts_125** (18691–18830): koniec B2 + **start B3**: skórownicy
  (hideworkers), gigant z twarzami w pancerzu (język systemowy → PL
  KAPITALIKI: ERA OBFITOŚCI, WĄTPIĄC W INTELIGENCJĘ OBCYCH, Księga
  zaktualizowana!), Wieloryb Porowatej Ręki (Ishmael), Prestiż, pilne
  zamówienie/dopłata, Ryōshū „profesjonalistką”, MANNEQUIN CLASSIFICATION
  UNLIKELY.
- **parts_126** (18831–18970): **Garbarz** (Tanner, F) i **Opiekun**
  (Nurturer, M — EN „he”), przymiarka Pwie („Zmierzcie też Wriggleya”),
  szycie = lizanie (*slurp* *smack*), klapy (rybi pysk), wyżęcie Złotego
  Kokonu (8 skrętów), Pwie odmawia → rozdarcie („Urodziłem się, bo…”,
  Don Quixote apetyt) → **pożera Wriggleya**, Rouges oślepieni światłem;
  reuse 18897 („… Słusznie.”); LEN 18848 skrócone.

**Patch v27:** 7 694 109 B, SHA-256
`51bd54d07b00fcb5aacad1a950397fa28421bdb0f4e67f22bfcab131c343b484`;
2422 JSON (1887 zm.), **114 349/193 309 liści**, 0 diagnostyki;
Drive `<ID Dysku>`; v26 w koszu.

RPGSystem: **5765/6742** (missing 977, od 18971; zrzut
`rpg_work_au.txt` do wygenerowania). Nowy kanon: Garbarz (Tanner),
Opiekun (Nurturer), Wieloryb Porowatej Ręki, Kolejkujący Klient,
Kierownik Personelu Le Noir, Annette Alterationist EN 1:1, Putty/Araya/
Arayashiki EN 1:1, Głos Przeznaczenia, „Zegarze” (Clock), godzina
wyrzutu, Certyfikat Autentyczności, Prestiżowy Tier, skórownicy,
Izba Cięcia, garbarnia, Cichy Deathmatch, „kłutki-kłucie”, „Zakres”
— język systemowy B3 CAPS→PL CAPS.

## E-080…E-084 · 2026-11-30 (pierwotnie błędnie 2026-12-01) · Fala 4 finał: RPGSystem parts_127…130 KOMPLETNY (18971–19405) + resztki PV/StoryTheater — patch v28

Cztery chunki + sprzątanie w jednej turze; sandbox restart ×1 (recovery
fetch+reset --hard origin skuteczna):
- **parts_127** (18971–19110, 139; dup 2 = 19056+19100 reuse z en2pl):
  ostateczna kontrola szycia giganta (KONTROLA SZYCIA UKOŃCZONA, MOTYWACJA
  ROŚNIE, FAKT ZREWIDOWANY, CHCIWOŚĆ PRZEKRACZAJĄCA BEZPIECZNE POZIOMY),
  **Złote Haute Couture** EN 1:1, **Nadzorca** (Overseer ≠ Kierownik Piętra,
  zabity!), Ishmael dołącza (Heathcliff „babysitting”), ostatnie piętro
  podziemne, **Złoty Całun** Pwie (Golden Shroud), ekspozycje skór garbarni
  (ludzkie skóry, „Proszę, rozedrzyjcie mnie”, „Wstrętny zdrajca”), kadzie
  chemii, Pwie „Pachnie soczyście i bogato” (suszenie jedzenia), **Wailer**
  EN 1:1 (śmiertelny krzyk kokonu), Wieloryb Porowatej Ręki/Syreny/Wielkie
  Jezioro; WSZYSTKIE TWARZE OSIĄGNĘŁY MAKSYMALNY POZIOM CHCIWOŚCI.
- **parts_128** (19111–19250, 139; dup 4 = 19166–19169 reuse): **Nieugięty
  Klient** (Adamant Customer, rozbijanie skóry), toaleta-powrót (Meursault:
  „zwróceni”, Grand Magasin zresetowany; potwór z gwoździami = nie Wypaczenie
  ani Osobliwość — „człowiekiem?”), Źródło (Pwie przytłumione), **Dozorca**
  (Warden) „Będzie bezpiecznie... jeśli zatonicie”, **41 szyfrów symbolowych
  19180–19220 KOPIA 1:1** (mowa Fałszywego Głosu), retrospekcje pętli
  (Hong Lu/Heathcliff/Ishmael/Rodya), Faust „Wyrok... słuszny”.
- **parts_129** (19251–19390, 138; dup 1 = 19284 reuse): **Cinéma Sisyphe**
  EN 1:1 + **Konserwowe Doświadczenie** (Canned Experience — kanon z reuse),
  para J (czerwony płaszcz/zegarowa głowa w ogniu — „ja” w lustrze) +
  **Gwiazda** (Star = #ffe066, ona), nicość/obcość, prawdziwy zachód słońca
  vs z puszki, szal→„słoneczne miejsce”, walka z Dozorcą (świeca), hill:
  **Głaz** (boulder), Ayin „narzędzia”/Ubrania (Carmen: „wierzyłam”,
  „mój młodszy”), Głos archaiczny przykazania (Powstrzymywał będziesz...),
  Pożądaj/Desideruj (#cf0000), modelki/wybieg (kanon), Meur EN 1:1.
- **parts_130** (19391–19405, 15): finał serii — Gwiazda „puść na moment”,
  czerwony głos = **głos Le Rouge** (taśmy, czytał manual słowo w słowo;
  pragnienia mieszkańców = surowy materiał na Konserwowe Doświadczenia),
  Jeanne osady pięter + sterty gałek ocznych, Gwiazda półmetek/linia startu.
- **E-084**: resztki PersonVoice (59 par) + StoryTheater-lore (1 para)
  z apply idempotentnego — WSZYSTKIE famy fali 4 = 0 braków poza **PV 2895
  seq bez PL** (odłożona decyzja usera: „PV post-Canto V — osobna decyzja”).

**Odkrycie strukturalne (korekta po pytaniu właściciela)**: scope RPGSystem
ma 6880 rekordów i kończy się na seq **19405** — powyżej NIE MA seqów w danych
gry. 138 seqów serii (12534–19374, m.in. krótkie etykiety: Nail→Gwóźdź,
Hammer→Młotek) było już przetłumaczonych przed parts pipeline i leży w
`pool.json` — builder je pomija, apply wypełnia je z pool. Realna robota =
6880 − 138 = **6742** → **6742/6742 DONE**. Stary szacunek „missing 977,
koniec ≈19950” powstał z pomieszania jednostek: licznik „5765” liczył
liście par (multi-addr), nie seqy; faktyczny brak od 18971 = 435 seqów
(431 novel + 4 z pool). Stan weryfikowany dry-runem (`pomijam 15` po
parts_129).

**Patch v28:** 7 695 807 B, SHA-256
`3607a0bef899c4d08ee07c8277de065ed7e3b0a4708bb72b0d71b3e7c1da77ff`;
2424 JSON (1892 zm.), **114 977/193 311 liści = 59,48%**, 0 diagnostyki;
Drive `<ID Dysku>`; v27 w koszu.

## E-085 · 2026-11-30 · Audyt PR #3 i dokumentacji (stan po scaleniu `3f937e4`)

**Wejście:** `main` = `3f937e4` (scalenie PR #3 jako jeden commit, 359 commitów
gałęzi, 3 387 plików, +2 881 862 / −126 872 linii). **Metoda:** kontrole z
`ENVIRONMENT.md`, odtworzenie paczki i Czytanek PL z repozytorium, porównanie
magazynu z rejestrem zwrotek, przegląd dokumentów wobec `D-01`…`D-12`.

**Wyniki pozytywne:** CI zielone (Ubuntu/Windows × 3.11/3.12), lokalnie
`check_repository` OK, testy `76/76`; `build_lang.py` odtwarza patch v28 bajt
w bajt (`3607a0be…`, 7 695 807 B, 114 977/193 311 liści); 5 z 6 serii Czytanek
PL odtwarza się bez różnic; Hangul w PL tylko w 3 uprawnionych wpisach.

**Uchybienia (naprawione w E-086…E-089):**
1. ~28 465 wpisów AI w rodzinach, które `D-11` rezerwuje dla Tłumacza (fala 4 —
   polecenia właściciela zapisane wyłącznie w `local/fala4/RESUME.md`), bez
   decyzji w `DECYZJE.md` i bez korekty `AGENTS.md`/`PLAN_TLUMACZENIA_AI.md`.
2. 44 identyfikatory prywatnych plików Dysku w publicznych dokumentach.
3. Brak wpisów E-028…E-036 w dzienniku; brak zwrotek P51–P58 w repozytorium;
   od P59 źródła AI w niejednolitym układzie, a fala 4 i poprawki zapisywały
   magazyn bezpośrednio (`TranslationStore.set_leaf`) z pominięciem importera
   — w tym 2 832 wpisy z dosłownym `\n` (dwa znaki) zamiast łamania wiersza
   oraz `tlumaczenie/MANIFEST.json` bez buildu (`steam_buildid: null`).
4. Daty `2026-12-01` w dzienniku/STATUS/RESUME (commity z 29–30.11).
5. Nieaktualne `STATUS.md`, `README.md`, `ENVIRONMENT.md`, `WORKFLOW.md`,
   `PLAN_TLUMACZENIA_AI.md` (bramka startowa, liczby, brak 6 narzędzi).
6. `czytanki/plik_ID_PL/` nieaktualny wobec magazynu (12 plików).
7. Opis PR #3 kończy się na E-014; `local/fala4/scope.json` = 97% limitu pliku;
   Czytanki PL bez jednego polecenia budującego z repozytorium.

## E-086 · 2026-11-30 · Magazyn: StaticData do najnowszej wersji i jedna procedura AI (rejestr zwrotek, `R01`)

- **StaticData:** `tools/import_data.py --static-data` z lustra OpenLethe
  `281f0bf9` (2026-11-27, „update resources”) zamiast `8f24cba5` (dane
  2026-11-12). Sprawdzenie buildu: wszystkie 52 pliki `Localize/en`
  zmienione w tym commicie są identyczne (JSON) z naszym `index/localize/en`
  = **ten sam build Steam `26917622`** — StaticData i Localize są wreszcie z
  jednego buildu. Zmiany: 20 plików (m.in. `personality`, `skill`,
  `passive`, `battle-story`, `storytheater-personality`): tabele dla
  Tożsamości `10117` (Yi Sang) i `11217` (Gregor) z łatki 2026-11-26.
  `story_index.py`: obie historie przypisane z danych zamiast reguły nazw.
  Tabele `storytheater-dantenote` i `…-detail` dograno w E-026 z pominięciem
  importera (brak w `MANIFEST.json`) — są teraz w `STATIC_TABLES` (17 tabel,
  1 348 plików), a test pilnuje zgodności `index/` z manifestem.
  Nowszego buildu gry niż `26917622` brak (Dysk: brak nowszego `LCB_DANE_*`;
  lustro TW `story-data` 2026-11-26 = ten sam dzień).
- **Rejestr zwrotek:** `zwrotki/REJESTR.json` (kolejność: `P01-P50` AI,
  `LC_PL1`…`LC_PL4` Tłumacz, `R01`, `K01` AI) + `tools/rebuild_store.py`
  (`--write` odtwarza `tlumaczenie/` kanonicznym importerem, `--check`
  porównuje bajt w bajt; krok CI na Ubuntu i Windows; importer zapisuje LF
  niezależnie od systemu).
- **Odtworzenie:** sama sekwencja `P01`–`P50` + `LC_PL1`–`4` daje 11 934
  wpisy Tłumacza (100% zgodne z magazynem) i 35 096 wpisów AI; **60 687
  wpisów AI nie miało żadnej zwrotki** (P51–P87, fala 4), 19 kolejnych
  różniło się od swoich zwrotek (korekta E-031 „Kierownik”).
- **`R01`** = `tools/export_zwrotka_ai.py --tryb ai --bazowy <odtworzenie>`
  na stanie `3f937e4`: 42 pliki w formacie widoków, **39 889 elementów /
  60 704 adresy**; import przez `--ai`: 0 błędów, 0 ostrzeżeń (wszystkie
  bramki: adresy, źródło, tokeny, Hangul).
- **Normalizacja przez importer (jedyne różnice treści wobec v28):**
  2 828 wpisów AI miało dosłowne `\n` (dwa znaki) zamiast łamania wiersza
  (EN/KR i wszystkie wpisy z importera mają prawdziwe łamania — notatka
  „literal `\n`” z RESUME była obejściem skryptów fali 4) → prawdziwe
  łamania; 9 wpisów bez spacji na brzegach; 2 puste wpisy dla nieużywanych
  tekstów KR `[미사용]` (`rpg-loc-dialogue-theater-b/c.json`, brak EN) nie są
  przekładem i odpadły — paczka ma 2 422 zamiast 2 424 plików.
  `tlumaczenie/MANIFEST.json` ma znów build, źródło i SHA-256 Localize
  (wcześniej `null` — zapis spoza importera).
- **Wycofane:** skrypty zapisujące magazyn z pominięciem importera
  (`local/pipeline/fala4_apply.py`, `…_kierownik_apply.py`,
  `…_names_apply.py`, `…_p84_apply.py`, `…_pv_apply.py`,
  `skills_batch_apply.py`, `tr_dante/dante_notes_apply.py`) i pochodny
  `local/fala4/scope.json` (10,1 MB = 97% limitu pliku); `local/README.md`
  opisuje katalog jako archiwum. Decyzja: **D-13**.

## E-087 · 2026-11-30 · Etykiety kwestii AI według kanonu Tłumacza (`K01`)

Fala 4 nadała etykietom typów kwestii (`PersonalityVoiceDlg/*.desc`) własne
nazwy, sprzeczne z etykietami Tłumacza z `LC_PL1`–`4` dla **tego samego KR**
(np. `인격 획득`: AI „Zdobyto Tożsamość” vs Tłumacz „Pozyskanie Tożsamości”;
`인격 편성`: „Wtrącenie” vs „Wybór do składu”; `흐트러질 시 대사`:
„Pochwianie” vs „Przełamanie”; „Rozmowa #1” vs „Rozmowa 1”; „Rozmowa po
Synchronizacji #1” vs „Rozmowa po synchronizacji 1”). Korekta procedurą
D-13: eksport `--tryb ai --pliki '*Voice*'`, zamiana `PL:` na etykietę
Tłumacza o identycznym KR (warianty numerowane = etykieta + numer;
`본인 사망 시` → „Własna śmierć”), zwrotka **`K01`: 1 066 elementów** w 73
plikach. Etykiety E.G.O (`EGOVoiceDig`) bez odpowiednika u Tłumacza — bez
zmian. Plik ID PL ma teraz jednolite etykiety (0 × „Uptie”, „Wysłanie”,
„Pozyskanie Persony”).

## E-088 · 2026-11-30 · Czytanki jednym poleceniem i Czytanki v18

- `tools/build_czytanki.py`: buduje paczkę z repozytorium, snapshot w
  ignorowanym `build/czytanki/` (koniec z ręcznym `local/cz_snapshot`),
  uruchamia 6 builderów PL z jawnymi argumentami; `--jezyki en kr` dla
  fabuły i pliku ID EN/KR; `--zip` pakuje serie PL deterministycznie.
  `build_deployments.py` domyślnie czyta ten snapshot.
- **Angielskie etykiety w Czytankach PL:** `build_profiles.py` i
  `build_deployments.py` brały etykiety odporności z listy EN („Fatal”,
  „Endured”, „Normal”), a plik ID miał wiersz „Progi Stagger”. Etykiety
  pochodzą teraz z `ResistText` gry w języku Czytanki (PL: Zabójcza / Słaba /
  Zwykła / Odporna / Nieskut. / Niewrażl.; EN bez zmian poza „Endure” jak w
  grze), wiersz = „Progi Oszołomienia (HP)” (słownik: 흐트러짐 = Oszołomienie).
  5 tekstów AI z „Fatal” w treści poprawiła zwrotka **`K02`** (7 adresów,
  procedura D-13). W seriach PL 0 × „Fatal/Endured/Stagger” (poza
  nieprzetłumaczoną fabułą Canto IV — zakres Tłumacza).
- Zmiany treści: `plik_ID_PL` (12 plików — był nieaktualny wobec magazynu,
  audyt E-085; plus `K01` i nowe Tożsamości `10117`/`11217`), `plik_ID_EN/KR`
  (nowe Tożsamości w 2 plikach, etykiety odporności we wszystkich 12),
  `deployment_PL` (31 plików: etykiety odporności, nowe StaticData),
  `plik_META_PL` (spis, `K02`). `fabula_PL`, `plik_EGO_PL`, `historie_ID_PL` bez
  zmian.
- **Czytanki v18:** `dist/LCB_Czytanki_PL_2026-11-30_v18.zip` = **112 plików
  MD** (6 serii), 3 047 459 B, SHA-256
  `fc69e5551cd2a5acb984a34eab16ddcd7af1a27592cc7f7669111e22dbb6382e`.

## E-089 · 2026-11-30 · Patch v29 i dokumentacja po audycie

- **Patch v29:** `dist/LCB_PL_Polski_26917622.zip` = 7 692 003 B, SHA-256
  `b27447b98fe70f1479ffc6bff333d634341523a9023d06a8a0f9c571938c3fe6`;
  2 422 JSON (1 890 zmodyfikowanych), **114 975 / 193 309 liści = 59,48%**,
  0 znaczników diagnostycznych. Porównanie liść po liściu z v28 (odbudowanym
  z `3f937e4` bajt w bajt): 2 840 zmian łamań/spacji (E-086), 1 066 etykiet
  (E-087), 7 adresów `K02`, 2 nieużywane pliki KR mniej; nic więcej.
- **Magazyn:** 11 934 wpisy Tłumacza, 95 781 AI, 1 552 pliki; zgodny z
  rejestrem `P01-P50` → `LC_PL1`–`4` → `R01` → `K01` → `K02`
  (`rebuild_store.py --check`).
- **Znana luka (następna paczka AI, nie korekta):** ok. 7 100 wpisów AI ma PL
  identyczne z EN; większość to nazwy własne i kody zgodne ze słownikiem, ale
  nazwy pasywek przeciwników i Anomalii (`Passives_Enemy` 308,
  `Passives_Abnormality*` ~1 060, np. „Injured Augmentation” = 부상당한 강화
  육체) zostały 1:1 po angielsku wbrew lekcji 31 — 646 takich nazw widać w
  deploymentach PL. Do przełożenia jako paczka `B01` (D-13,
  `export_zwrotka_ai.py --tryb ai --pliki 'Passives_*'`).
- **Dokumentacja:** D-13 i `O-08` w `DECYZJE.md` (zakres fali 4, zakaz fabuły
  Canto V+, otwarte odzywki po Canto V), D-11 bez nieaktualnej bramki;
  `AGENTS.md`, `PLAN_TLUMACZENIA_AI.md` (sekcja „Jedna procedura”),
  `WORKFLOW.md` (pełna tabela narzędzi + procedura), `ENVIRONMENT.md`
  (katalogi zgodne z D-12, kontrola `rebuild_store`), `CZYTANKI.md` (6 serii,
  jedno polecenie), `README.md`, `STATUS.md` od nowa; wpis E-028…E-036
  odtworzony; daty „2026-12-01” → 2026-11-30; 44 identyfikatory Dysku
  usunięte z dokumentów (pozostają w historii Git sprzed tego PR).
- **Testy:** 84/84 (nowe: `tests/test_store_registry.py` — eksport/import,
  normalizacja `\n`, kolejność i priorytet Tłumacza w rejestrze, wykrycie
  zapisu z pominięciem importera, walidacja rejestru; dokumentacja: każde
  `tools/*.py` w tabeli WORKFLOW, brak identyfikatorów Dysku; `index/`
  zgodny z manifestem). Lekcja 32 w `LESSONS.md`.

## E-090 · 2026-11-30 · Nomenklatura Tłumacza ze `stan_pracy.zip` w magazynie AI i słowniku

Zadanie właściciela: archiwum robocze Tłumacza (`stan_pracy.zip` — glosariusz
`work/glossary_pl.tsv`, `work/research/terminologia.md`, surowe przekłady
`work/tr/`) ma poprawić wszystkie słowniki agentów AI i przekłady AI w
magazynie („Tłumacz ma zawsze rację i pierwszeństwo”). Archiwum leży w
ignorowanym `google_drive/stan_pracy/` (D-12), nie w Gicie.

- **`K03` — nazwy R1 Tłumacza (882 adresy):** `work/tr` to przekłady na
  pakiecie v2 (E-008, odtworzonym bajt w bajt z `3d79dc27`); nowe narzędzie
  `tools/zwrotka_ze_stanu_pracy.py` wpisuje `@N` do kopii pakietu, importuje
  je `--ai` do kopii magazynu i eksportuje różnicę jako zwrotkę. Zakres:
  nazwy Tożsamości, E.G.O, umiejętności i pasywek (`Skills_Ego_Personality`
  343, `Personalities` 194, `Skills_Ego` 135, `Passives` 89, `Egos` 84,
  `Passive` 32, inne 5). 2 ostrzeżenia importera (Gregor_a 153 > 40 znaków;
  `StageChapterText` 1110 — zmienione źródło). Wpisy mają `origin: ai`, bo
  to wersja robocza Tłumacza, nie dostawa `LC_PL*` — dostawa ją zastąpi.
- **`K04` — przecieki etykiet (1 587 adresów):** rekonstrukcja `R01`
  zostawiła na początku tekstów etykiety pakietu („— nazwa] ”, „— opis] ”,
  „(ulepszenie N) — moneta N, efekt N — opis] ”), widoczne w grze.
  `tools/korekta_ai.py artefakty` je usuwa (pozostałe 83 z 1 670 wykrytych
  pokrywał już `K03`).
- **`K05` — terminy Tłumacza (3 549 adresów):** `tools/korekta_ai.py
  terminy` — reguły z zakresem KR/EN i wyjątkami: Stagger 흐트러짐 →
  Przełamanie (1 965 podstawień; „Oszołomiony Strażnik” 어지러운 i 기절
  bez zmian), Zniekształcenie, Przygnębienie (bez „Posępny Jęk”, „Posępna
  Chmura”), Zazdrość, Wskaziciel, Mephistopheles/Mefi (r. męski),
  Kierownik (bez „Menedżer Piętra”/„Menedżerka Marki”), Grzesznik, Fikser,
  Barwny Fikser, Anomalia, Tożsamość, Lochy Lustra, lustrzane światy,
  Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii / Interpretacja E.G.O,
  Loch Wydobywczy nici, Don Quixote i inne imiona nieodmienne, Hell’s
  Chicken, Ekipa Tieqiu / Gang Tingtang, tytuły Canto IV–X i Intervallo
  (np. Przebudzona, Uznana za zło, Poświęcić ciało, by zmiażdżyć kości), oraz
  208 nazw o KR identycznym z adresami `K03` (Bufs/BattleKeywords/
  Passives_Abnormality; pominięte etykiety „Start”, „Słaba”, „Obżar.”, pliki
  `ResistText`, `FormationNameFilterUI`, `BattleUIText`, `LimtochessUI`).
- **Kontrola:** 0 zmienionych wpisów Tłumacza (porównanie wpis po wpisie z
  `HEAD`: 5 911 zmian, wszystkie `origin: ai`); `rebuild_store.py --check`
  zgodny bajt w bajt. Po korekcie w AI zostało 15 → 0 form „Oszołom-” w
  kontekście 흐트러짐, 0 × „Kolej Załamania”, „Splot Nici”, „Mefistofeles”,
  „Don Kichot”, „Kierownik Wykonawczy”, „Piekielny Kurczak”.
- **Słownik `paczki_ai/SLOWNIK_TERMINOW.md`:** §1–§3 przepisane wg glosariusza
  Tłumacza; nowa tabela „Formy wycofane → forma Tłumacza”; §2 z Dantem
  (r. męski), Charon/Yuri/Kromer/Hermann (kobiety, nieodmienne),
  Sonya/Effie (mężczyźni), Mefi. Dziennik paczek (§4+) zostaje jako historia z
  adnotacją, że obowiązuje tabela form wycofanych.
- **Czytanki (treść etykiet, nie układ):** `build_profiles.py` „Progi
  Przełamania (HP)”, `build_deployments.py` „Canto VII: Przebudzona”,
  „Hell’s Chicken”, `build_meta.py` „Lochy Lustra”.
- **Otwarte (do decyzji Tłumacza, nie zmieniane):** 도감 „Kompendium” vs
  „dziennik obserwacji” w UI, „Erozja” (5) vs Korozja, Jurodiwi, ok. 1 370
  angielskich nazw pasywek przeciwników (luka `B01`).

## E-091 — `B01`: nazwy i opisy pasywek przeciwników po polsku (2026-11-30)

- **Problem (uwaga właściciela):** fala 4 zostawiła w `Passive*` 1 477 wpisów
  AI 1:1 po angielsku (PL = EN; nazwy i opisy pasywek przeciwników i
  Anomalii, widoczne w grze i w deploymentach Czytanek). „To przeoczenie —
  przetłumacz.”
- **Tabela `paczki_ai/B01_nazwy_pasywek.tsv` (1 086 par KR+EN):** 4 źródła
  w kolejności pierwszeństwa — glosariusz Tłumacza (`glossary_pl.tsv`: 살수 →
  Salsu, 혈찬 → Krwawa Uczta, HP탄 → Pociski HP…), istniejący PL tego samego KR
  w magazynie (forma większościowa, 20 poprawionych ręcznie: np. Pobladnienie,
  Łowca Krwiożerców, Wymiarowe Ostrze Demonów), nowy przekład AI (981 par,
  w tym opisy wielowierszowe) oraz 71 par świadomie 1:1: nazwy obce (Le
  Fauvisme…, La Spada di Palermo, Hora de Fiesta, Unctio Extrema,
  Sacramentum Paenitentiae, Anatman, Nirmāna, Bhaishajya, Kokuuntō),
  placeholdery „NOT FOR DISPLAY”, nazwy identyczne po polsku (Gambit,
  Generator, Dullahan). Żartobliwe napisy deweloperskie („NOTHING TO SEE
  HERE”, „THREE WISE TEXTS”) przełożone, bo gra może je wyświetlić.
  Ucięte nazwy (zakłócenia „...rity”, „Bod... ...st”) odtworzone jako ucięte
  polskie odpowiedniki. Terminy wg K05 (Przełamanie, Korozja E.G.O,
  Krwiożerca, Wskaziciel, Ojciec Zastępczy Serdecznego Palca…).
- **Narzędzie:** nowy tryb `tools/korekta_ai.py mapa --mapa <tsv>` — zmienia
  wyłącznie wpisy `origin: ai` z PL = EN i identyczną parą KR+EN; wpisy
  zwrotki `K03` chronione; testy `tests/test_korekta_ai.py` (+3).
- **Wynik:** zwrotka `zwrotki/ai/B01_nazwy_pasywek` — 1 568 adresów w 9
  rodzinach plików (`Passives`/`Passive` oraz te same nazwy w `Skills`,
  `Enemies`, `BattleSpeechBubbleDlg`, `RPGSystem`, `ScenarioModelCodes`,
  `AbEvents`, `ActionEvents`), wpis w `REJESTR.json` po `K05`,
  `rebuild_store.py --check` zgodny bajt w bajt; 0 zmienionych wpisów
  Tłumacza; 0 zgubionych tagów/placeholderów/łamań wiersza. W `Passive*`
  zostało 89 wpisów 1:1 (wyłącznie celowe, j.w.).
- **Wydanie:** patch v31 (`7 691 352` B, SHA-256 `39634a9a…c774`; liczba
  liści PL bez zmian — `114 975 / 193 309`, bo wpisy 1:1 liczyły się już jako
  obecne), Czytanki v20 (112 MD; 38 plików z polskimi nazwami pasywek, głównie
  deploymenty).
- **Dalej (`B02`):** `Enemies` 581 wpisów / 360 par i `Skills*` 872 / 348
  wciąż 1:1 po angielsku — ten sam tryb `mapa`. RPGSystem,
  ScenarioModelCodes, Personalities i LobbyBGM 1:1 to w większości nazwy
  własne / tytuły utworów (bez zmian).

## E-092 — `B02`: nazwy i opisy przeciwników oraz umiejętności po polsku (2026-11-30)

- **Problem:** po `B01` zostały 1:1 po angielsku (PL = EN) wpisy AI w
  `Enemies*` (581 wpisów / 360 par KR+EN: nazwy i opisy przeciwników) oraz
  `Skills*` (872 wpisy / 348 par: nazwy umiejętności, `abName`, opisy).
- **Tabela `paczki_ai/B02_przeciwnicy_umiejetnosci.tsv` (706 par KR+EN, 533
  z PL ≠ EN):** glosariusz Tłumacza (20 par; np. 질투 죄종 → **Peccatula
  Zazdrości** — l.mn. jak w glosariuszu, także „Peccatula Lenistwa?”…),
  istniejący PL tego samego KR (109 par, 32 poprawione ręcznie) i nowy
  przekład AI (577 par). Świadomie 1:1: nazwy francuskie/włoskie/hiszpańskie/
  sanskryckie, imiona, onomatopeje oraz „Maximized Reversed Arcana Slave -
  Erasure of Hatred” (wybór samego Tłumacza w `work/tr`). Formy Tłumacza:
  거미집 엄지/중지/약지/검지/소지 아비 → **Piastun z Kciuka / ze Środkowego
  Palca / z Serdecznego Palca / ze Wskaziciela / z Małego Palca** (dawniej
  „Ojciec Zastępczy…”), 가시 올가미 → **Kolczasta Pętla**, 봉이 → **Bongi**
  (np. „Ogromny Bongi”, „Bongistraż”).
- **Wynik:** zwrotka `zwrotki/ai/B02_przeciwnicy_umiejetnosci` — 1 199
  adresów w 9 rodzinach (`Enemies`, `Skills`, `Passives`, `AbEvents`,
  `AbnormalityGuides`, `ActionEvents`, `BattleSpeechBubbleDlg`, `RPGSystem`,
  `ScenarioModelCodes`), tryb `tools/korekta_ai.py mapa`, wpis w
  `REJESTR.json` po `B01`; 0 wpisów Tłumacza zmienionych; parzystość tagów i
  łamań wiersza zachowana. Po angielsku zostały celowo: `Enemies` 63,
  `Skills*` 553 (w tym 132 tagi `[SuperCoin]<style…>` bez treści do
  przekładu), `Passive*` 89.

## E-093 — `K06`: formy Tłumacza z `K03` w pozostałych tekstach AI (2026-11-30)

- **Problem:** `K03` ustawił nazwy R1 Tłumacza tylko w wpisach z identycznym
  KR (nazwy E.G.O, tytuły Tożsamości). W opisach, misjach, bannerach i
  warunkach zdobycia zostały stare formy AI (Dom Pajęczyn, Ojciec
  Środkowego, Walka Projekcyjna, Magiczna Amunicja, Czerwone Oko, Telepole…),
  a 1 501 wpisów AI zaczynało się przeciekiem etykiety pakietu
  (`— opis skrócony] ` 1 118, `— tekst] ` 370, `— podsumowanie] `,
  `— tekst klimatyczny] `, `— tytuł] `, `— nazwa Anomalii] `), którego K04 nie
  objął.
- **Narzędzie:** nowy tryb `tools/korekta_ai.py podmiany --podmiany <tsv>` —
  jawna tabela reguł (zakres KR / wzorzec / zamiana / uwaga): zakres `*`,
  „KR zawiera” albo `=KR` (dokładnie). Działa tylko na `origin: ai`, adresy
  `K03` chronione; testy `tests/test_korekta_ai.py` (+3, razem 97).
- **Tabela `paczki_ai/K06_nazwy_tlumacza_w_tekstach.tsv` (498 reguł):**
  przecieki etykiet; 370 warunków zdobycia Tożsamości odtworzonych z tytułów
  `Personalities` (formy Tłumacza): „Zdobądź Tożsamość {tytuł} {imię}”,
  „Doprowadź Tożsamość {tytuł} {imię} do 3. stopnia Synchronizacji” (동기화 =
  synchronizacja wg glosariusza; dawniej „Doprowadź Ród Ostrza Zabójca Yi Sang
  do 3. etapu Uptie”); 25 tytułów Tożsamości z `K03` w innych tekstach;
  Dom Pająków (거미집) oraz 아비/제자 z palcami w odmianie (Piastuna,
  Piastunowi, Ucznia z…); nazwy E.G.O i statusy z odmianą i składnią
  (Kolczastym Lasso → Kolczastą Pętlą, Czerwonego Oka → Czerwonych Oczu,
  Nie zniszczono Słupa Telegraficznego, „dodany zostanie Bój odbić” — także
  lustrzane „][ćibdo jóB”), 봉이 → Bongi. Pokuta → Skrucha tylko przy 적안
  (Tłumacz: 적안・참회 → Czerwone Oczy i Skrucha; „Pokuta Queequega”
  zostaje). Świadomie pominięte fałszywe trafienia skanu: 시작 (Starcie),
  탐식, 약점, 응원, 탄산 음료 (≠ 소다 Oranżada).
- **Wynik:** zwrotka `zwrotki/ai/K06_nazwy_tlumacza_w_tekstach` — 1 937
  adresów w 35 rodzinach (1 128 samych przecieków, 370 warunków zdobycia,
  439 nazw), wpis w `REJESTR.json` po `B02`; `rebuild_store.py --check`
  zgodny bajt w bajt; 0 wpisów Tłumacza zmienionych; 0 przecieków
  w magazynie; łamania wiersza zachowane. Wszystkie wpisy zostają
  `origin: ai` — zwrotka Tłumacza je zastąpi.
- **Wydanie (B02 + K06):** patch v32 (`7 691 908` B, SHA-256
  `0be85988…82da`; `114 975 / 193 309` liści — bez zmian, bo zmieniły się
  tylko teksty AI), Czytanki v21 (112 MD, 42 pliki zmienione;
  SHA-256 `c3a2d632…5faa`).

## E-094 · 2026-11-30 · Nadmiarowe „ w kwestiach komentatorów (BattleAnnouncerDlg) — patch v33

- **Zgłoszenie właściciela (zrzuty z gry):** kwestie komentatorów w walce
  zaczynają się od „ bez domknięcia, np. `Announcer_EpiSode_7`:
  „- Trafienie krytyczne!⏎„- Ta bitwa prawie nasza, co?…”, `Announcer_Charon_3`:
  „Pasażer przywalił im z kopyta.”. Ten błąd był już zgłaszany:
  E-038/E-038b poprawiło wtedy tylko rodzinę `BattleSpeechBubbleDlg*`
  (dymki postaci), a komentatorzy (`BattleAnnouncerDlg/`, fala 4, same wpisy
  AI) zostali bez zmian. Przyczyna: poprawka trafiła do niewłaściwej rodziny,
  bo nie sprawdzono, który plik wyświetla zgłoszony tekst.
- **Diagnoza:** `BattleAnnouncerDlg` ma 1 982 wpisy AI w 68 plikach; 805
  wpisów w 30 plikach ma „ na początku linii (791 bez domykającego ”,
  12 z linią w całości w „…”). KR/EN tych kwestii nie mają cudzysłowów
  (apostrofy w EN to skróty „That's”), więc „ dopisało AI. Wyjątek to
  `Announcer_Charon_3` „Dwa szczury na jednym kamieniu”: EN ma tam cudzysłów,
  a AI podwoiło „„, więc zostaje jeden „…”.
  Inne rodziny dialogów (`.dlg`, dymki, PV, kwestie E.G.O) mają 0 takich
  wpisów. W opisach zostają poprawne „ cytatów wieloakapitowych i nazwy w
  samouczkach („Starcie”).
- **Narzędzie:** `tools/korekta_ai.py podmiany` ma nowy zakres reguły
  `@<prefiks pliku logicznego>` (np. `@BattleAnnouncerDlg/`), bo dotąd zakres
  działał tylko po KR. Dodane testy `tests/test_korekta_ai.py` (+2, razem 99).
- **Tabela `paczki_ai/K07_cudzyslowy_komentatorow.tsv` (2 reguły):** linia
  w całości w „…” traci oba cudzysłowy; początkowe „ (także podwójne) bez
  domknięcia ” w tej samej linii zostaje usunięte. Słowa cytowane w środku
  zdania („zaufaniem”, „Binah”, „instynkt”) zostają, a wszystkie pary są
  domknięte. Zgodnie z decyzją E-038b dymki nie mają cudzysłowów.
- **Wynik:** zwrotka `zwrotki/ai/K07_cudzyslowy_komentatorow`, 805 adresów,
  wpis w `REJESTR.json` po `K06`; `rebuild_store.py --check` zgodny bajt
  w bajt; 0 wpisów Tłumacza zmienionych; w `BattleAnnouncerDlg` 0 linii
  zaczynających się od niedomkniętego „. Wpisy zostają `origin: ai`.
- **Wydanie:** patch v33 (`7 691 492` B, SHA-256 `51d354e1…811b`;
  `114 975 / 193 309` liści, bez zmian). Czytanki bez zmian (v21, ten sam
  SHA-256 — komentatorów w nich nie ma).

## E-095 · 2026-11-30 · Tutoriale lochu 1-11 w Czytance „Teksty z misji” — Czytanki v22

- **Zgłoszenie właściciela:** w pierwszym lochu gra pokazuje teksty
  tutoriala, których brakuje w `czytanki/plik_META_PL/01_teksty_z_misji_PL.md`,
  np. „Pojawiła się nowa Anomalia. Sprawdźmy jej wpis w Kompendium
  Anomalii.”, „W Kompendium Anomalii zapisywane są informacje…” oraz wcześniejsze
  teksty o walkach z Anomaliami.
- **Przyczyna:** `tools/build_meta.py` brał z `TutorialRenewalDesc` tylko id
  `tuto_CC_SS_NN_NN`. Pominął w ten sposób 68 ze 198 wpisów (wszystkie miały
  już przekład AI): 48 wpisów lochu 1-11 (42 teksty i 6 tytułów; grupy
  `abbattle_01/02`, `snow_white_01–03`), 17 tytułów paneli `*_title` w
  innych etapach, okienko
  `tuto_00_02_03_05_popup_*` (Obliczanie Mocy Końcowej) i
  `tuto_02_12_01_01_start`. W `TutorialPopUpDesc` brakowało 2 wpisów
  (`tutorial_dungeon_formation_start_button`, `tutorial_dungeon_saveroom`).
- **Indeks:** StaticData `battle-ab/abbattle1-1.json` wiąże tutoriale ze
  spotkaniami w lochu przez `stageScriptList`. `TutorialRenewal_1_11_Peccatulum`
  należy do walki `100101` (Spotkanie 1 · Peccatulum Obżarstwa), a
  `TutorialRenewal_1_11_SnowWhite` do walki `100107` (Spotkanie 7 · Jabłko
  Hebanowej Królowej). Numeracja jest taka sama jak w serii deploymentów.
- **Zmiana:** `build_meta.py` przyjmuje każde id `tuto_CC_SS_…` w kolejności
  z danych gry. Tytuły paneli są pogrubione przed swoim tekstem, a grupy
  lochu mają podtytuły `#### Spotkanie N · <Anomalia>` z nazwą skryptu
  (`TUTORIAL_GROUP_SCRIPT`). Okna pop-up idą w kolejności z gry (dawniej
  alfabetycznie po treści). Wpisy bez sufiksu liczbowego trafiają do swojej
  grupy, a powtórzenia są pomijane. Test
  `tests/test_build_meta.py` (+1, razem 100).
- **Wynik:** `01_teksty_z_misji_PL.md` ma 322 wpisy (dawniej 252), w tym nową
  sekcję „Etap 1-11 · Filia D-02”. Przekład się nie zmienił, więc patch
  zostaje w wersji v33. Czytanki v22: 112 MD, `3 049 125` B, SHA-256 `4bf81ea7…4921`.
- **Poza zakresem (bez zmian):** `TutorialMainUIText`, `TutorialMirrorDungeon`,
  starsze `TutorialDesc*`, `TutorialNewUpperSkillInfoUI`.

## E-096 · 2026-11-30 · Punkty wyboru Anomalii w deploymentach; nazwy Anomalii po angielsku (K08, K09) — patch v34, Czytanki v23

- **Zgłoszenie właściciela:** Jabłko Hebanowej Królowej ma fabularny „punkt
  wyboru” („Serce porwane na tysiące strzępów musi…”), którego nie ma w
  Czytankach. Ten tekst powinien być w karcie Anomalii w serii deploymentów.
- **Źródło:** tekst pochodzi z `AbEvents` 800101 (`title` „백설선택지1”).
  Każde wydarzenie ma pola `prevDesc` (zapowiedź), `eventDesc`,
  `behaveDesc` (kto się podejmie) oraz `successDesc[]` i `failureDesc[]`, a
  komunikaty wyniku są w `AbEventsResultLog*` (`800101_whitesnow_success_1_1`).
  Indeksem jest StaticData: `abnormalityEventList` wiersza walki. Walka
  `100107` (loch 1-11, Spotkanie 7) ma `[800101, 800105]`. Łącznie 38
  wierszy walk odwołuje się do 63 wydarzeń, z czego 44 mają tekst. 800102 i
  800104 nie mają wiersza walki, a ich zapowiedź to koreański zaślepek, więc
  to wycięte wydarzenia.
- **Zmiana:** `tools/build_deployments.py` (`_unit_events`,
  `_ab_event_maps`, `_render_events`) dodaje pod opisem Anomalii sekcję
  „Punkty wyboru (wydarzenia wyboru)”. Wydarzenie trafia do jednostki
  `id // 100` (`800101` → `8001`) lub `// 10000` (`12880101` → `1288`),
  a gdy jej nie ma w walce, do pierwszej Anomalii tej walki. `0` w tekście
  to ‹imię› Grzesznika, a w komunikatach wyniku ‹…› (nazwa stanu lub części).
  Komunikaty z niewypełnionymi zmiennymi i powtórzenia są pomijane. Tytuły są
  ukryte, gdy to robocza etykieta KR, CamelCase albo nazwa karty. Nowe testy
  `tests/test_build_deployments_events.py` (+4, razem 104). Sekcja pojawia
  się w 28 kartach w 10 plikach (44 wydarzenia).
- **Przy okazji (zasada: angielskie resztki to przeoczenie):** tytuły
  wydarzeń i nazwy w Kompendium Anomalii zostały po angielsku.
  - `K08` (`paczki_ai/K08_nazwy_anomalii_po_angielsku.tsv`, tryb `mapa`, 37
    par KR+EN): 116 wpisów AI (`AbnormalityGuides*` 93, `AbEvents*` 18,
    `ActionEvents` 5) dostało nazwę tej samej pary z `Enemies*`, np. So That
    No One Will Cry → By Nikt Nie Płakał, Faelantern → Wróżkowa Latarnia,
    Core → Główne Ciało, Ebony Queen's Apple → Jabłko Hebanowej Królowej.
    Poprawki: 여우비 = Ślepy Deszcz (glosariusz Tłumacza; w `Enemies` jest
    jeszcze „Mżawka”), „Który Zaprzecza Wszystkiemu” zamiast błędnego
    „Wszystku”. Pary 몸통, 왼팔 i 오른팔 mają sprzeczne formy, więc są pominięte.
  - `K09` (`paczki_ai/K09_komunikat_wyniku_talizmany.tsv`, tryb `podmiany`):
    komunikat 804701 brzmi teraz „By Nikt Nie Płakał zyskuje 5 Ponownie
    Naklejonych Talizmanów Klątwy” (status według `Bufs`).
  - Oba pakiety zostają `origin: ai`, a `rebuild_store.py --check` jest
    zgodny bajt w bajt.
  - Do dalszej korekty zostają angielskie nazwy własne w dłuższych tekstach
    `AbEvents*`/`AbEventsResultLog*`: Blade Lineage, Ardor Blossom Moth,
    Butterfly of Entangled Lives, pasywki Distorted Hohenheim, Harmony Guitar.
- **Wydanie:** patch v34 (`7 691 419` B, SHA-256 `dacfa3a5…bfa9`;
  `114 975 / 193 309` liści). Czytanki v23 (112 MD, `3 073 295` B,
  SHA-256 `c1e6e30d…9afd`).

## E-097 · 2026-11-30 · Angielskie nazwy własne w tekstach AI; Mżawka → Ślepy Deszcz (K10) — patch v35, Czytanki v24

- **Polecenie właściciela** (odpowiedź na pytanie z E-096): „zajmij się jednym
  i drugim. Nie poprawiaj tylko tego, co już przełożył Tłumacz”. Chodziło o
  dwie rzeczy. Pierwsza to „Mżawka” w nazwie przeciwnika, która ma brzmieć
  „Ślepy Deszcz”. Druga to angielskie nazwy własne w dłuższych tekstach
  `AbEvents*`/`AbEventsResultLog*` i tych samych nazwach w innych plikach.
- **Zakres:** skan magazynu (wpisy AI, w których PL zawiera angielską nazwę
  własną z EN). Żadna ze znalezionych nazw nie występuje we wpisie Tłumacza.
  `korekta_ai.py` i tak czyta wyłącznie wpisy `origin: ai`. Kontrola po
  `rebuild_store --write`: 203 zmienione wpisy, wszystkie AI→AI, 0 wpisów
  Tłumacza.
- **Formy** (z SLOWNIK §1, glosariusza Tłumacza albo istniejącej nazwy AI tej
  samej pary KR w `Enemies`/`Passives`/`Skills`):
  - 검계 Blade Lineage → **Ród Ostrza** („z Rodu Ostrza”, „wojna z Rodem
    Ostrza”, „Tacy właśnie są członkowie Rodu Ostrza”, kwestie „Outis/Sinclair
    z Rodu Ostrza”); literówka „Ródu” poprawiona.
  - 흑운회 Kurokumo Clan → **Klan Kurokumo** („groźby Klanu Kurokumo”,
    „pozwolili Klanowi Kurokumo”, „na Juna, Kapitana Klanu Kurokumo”).
  - 나생접 → **Motyl Splątanych Żywotów**. 18 opisów punktów wyboru
    Refraction6 przepisano w całości: Pasyw „Przeszłość/Teraźniejszość/
    Przyszłość”, Stan Przeszłości…, »Kalpāgni«, »Zgniot Złych«, »Krwisty
    Kwiat«, Podpalenie, Siła i Licznik Oddechu. Warianty „Splątanego Żywotu”,
    „Splątanych Życiów” i „Splecionych Żywotów” ujednolicone.
  - 홍염나방 → **Ćma Szkarłatnego Płomienia** (np. „stłumić Ćmę…”, „skrzydeł
    zbiegłej Ćmy…”).
  - 시테러 Sea Terror → **Morski Koszmar** (lock krmap P37, większość magazynu;
    „Postrach Mórz” i dawna uwaga „bez tłumaczenia” wycofane).
  - 뒤틀린 호엔하임 → **Zniekształcony Hohenheim** i nazwy pasywek
    (Adaptacja/Nieprzystosowanie, Mechanizm obronny/Nieudolny mechanizm
    obronny, Efekt potwierdzenia/Zwątpienie w siebie) w komunikatach wyniku,
    opcjach i opisach.
  - Pozostałe nazwy:
    - Peccatula/Peccatulum **Zazdrości**;
    - **Wstrząsowa Stonoga** (5 tytułów i nazw w Kompendium oraz opis);
    - **Fabryka Ulepszeń w Ruchu**;
    - „Tożsamości z %Umiejętnością ataku o Afiniczności {0}/%” (8
      komunikatów; również „Persony” → Tożsamości);
    - **Gitara Harmonia**;
    - **Bolus Mao**;
    - „Zgniot Złych” w pasywkach.
  - Mżawka → **Ślepy Deszcz** (`Enemies` 8043). Teraz wszystkie 22 wpisy
    여우비 brzmią tak samo.
- **Zostają 1:1:** imiona postaci, Kalpāgni, nazwy jednostek z kolaboracji
  (Shell Sea Runner, Nethersea Founder), Battō Shisei. Zostaje też „Rend Space”,
  bo tej umiejętności nie ma w magazynie.
- **Pakiet:** `paczki_ai/K10_angielskie_nazwy_w_tekstach.tsv` (76 reguł
  `podmiany`, odmiana według kontekstu). Zwrotka
  `zwrotki/ai/K10_angielskie_nazwy_w_tekstach` (14 rodzin, 203 adresy)
  zostaje `origin: ai`. `rebuild_store.py --check` jest zgodny bajt w bajt, a
  SLOWNIK ma nowe wiersze w tabeli form wycofanych.
- **Wydanie:**
  - patch v35 (`7 691 501` B, SHA-256 `c0f44a5b…98c4`; `114 975 / 193 309`
    liści — liczba bez zmian, bo zmienione wpisy już wcześniej różniły się od
    EN);
  - Czytanki v24 (112 MD, `3 073 265` B, SHA-256 `02db6130…2bb24`).

## E-098 · 2026-11-30 · Nazwy ustalane z koreańskiego — zasady a/b/c (K11, D-14) — patch v36, Czytanki v25

- **Polecenie właściciela** (odpowiedź na raport E-097): „We wszystkich
  przytoczonych przez ciebie przykładach powinny zostać zachowane nadrzędne
  zasady tłumaczenia: (a) tłumaczymy Z KOREAŃSKIEGO, nie angielskiego (b) jeśli
  słowo koreańskie podaje zapis fonetyczny słowa angielskiego lub z innego
  języka to w takiej formie je zostawiamy (c) jeśli słowo koreańskie
  traktowane jest znaczeniowo, nie fonetycznie to tłumaczymy to na polski”.
  Zapis jako `D-14`, w AGENTS.md, WORKFLOW.md i SLOWNIK.
- **Błąd K10:** część form ustalono z EN, nie z KR (Morski Koszmar dla
  fonetycznego 시테러; Gitara Harmonia; Kalpāgni i Battō Shisei z EN dla
  znaczeniowych 겁화 i 발도 자세). Każdą nazwę z raportu E-097 i z audytu
  Pielgrzymki sprawdzono w kolumnie KR.
- **Pytanie do właściciela** (`ask_user`): 속성 → wybrany **Atrybut**
  (zamiast kalki „Afiniczność”); zaakceptowane formy znaczeniowe poniżej.
  „Grzech X” dla grzechów zostaje.
- **Formy (b) — fonetyczne:** 시테러 → **Sea Terror** (l.mn. Sea Terrory,
  Sea Terrorów; D. l.poj. nieodmienne: „Próbka Sea Terror”, „Asymilacja Sea
  Terror”); 시본 → **Seaborn** (pasywka i słowo kluczowe „Zrodzony z Morza”);
  하모니 → **Harmony**; 하모닉스 → **Harmonics**; 하모니 기타 → **Gitara
  Harmony** (기타 to zwykłe zapożyczenie — jak 던전 → loch u Tłumacza);
  Kumogiri i Hell’s Chicken bez zmian.
- **Formy (c) — znaczeniowe:**
  - 명흔 → **Piętno Morza Otchłani** (dawniej Piętno Głębin / Nethersea Brand);
  - 고요함(대침묵) → **Wielka Cisza**;
  - 조력자 → **Pomocnik**; moduły z KR: Jednostka Przetrwania w Terenie,
    Moduł Pomocy Domowej, Firmware Zwiększania Ruchu, Zestaw do Usuwania Plam,
    Zewnętrzne Urządzenie Wzmacniające (także opcje i wyniki zdarzenia 129702);
  - 성도의 손 → **Dłoń Świętego** (zamiast Ręka Świętego / Hand of the Saint);
  - 심상 던전 → **Loch Umysłu**; 거울 던전 po angielsku → **Lochy Lustra**;
    공방 → **Warsztat** (lista broni warsztatowej z KR);
  - 겁화 → **Ogień Kalpy**; 파사 → **Odparcie Zła**; 무상 → **Nietrwałość**;
    낙뢰 → **Uderzenie Pioruna [落雷]** (było błędne „Robienie Zamieszania”);
  - 발도 자세 → **Postawa Dobycia**; 발도술[쿠로쿠모] → **Sztuka Dobycia
    [Kurokumo]**; 공간참 → **Cięcie Przestrzeni** (literówka „samoł”);
  - 아비규환 → **Piekło na Ziemi** (jak u Tłumacza);
  - 나생접::나비/고치 → **::Motyl** / **::Kokon**;
  - wrogowie Pielgrzymki w opisach po polsku (Biegacz Wybrzeża, Ślizgacz
    Morskiej Niziny, Założyciel/Wydzielacz Głębin, Żniwiarz Morskiej Niecki,
    Wyznawca Głębin, Mayors, Tęskniący Dryf), pasywka „Fototaktyczny Pochód”,
    umiejętność „Zanim dobroć, w którą wierzą, straci wartość.”, członkowie
    Klanu Kurokumo w pasywkach Schema; 린수 → łuskozwierz;
  - 강인환 → **Bolus Wytrwałości** (ujednolicone).
- **Pakiet:** `paczki_ai/K11_zasady_kr_nazwy.tsv` (115 reguł `podmiany`,
  baza bez K11), zwrotka `zwrotki/ai/K11_zasady_kr_nazwy` (25 rodzin, 262
  adresy), `origin: ai`. Kontrola: 262 zmienione wpisy, wszystkie AI→AI, 0
  wpisów Tłumacza; skan po zmianie — 0 resztek starych form.
- **Do rozważenia później:** około stu cytowanych angielskich nazw
  umiejętności i pasywek w opisach AI (np. „Cry of the Cocoon”, „Jeanne
  Sartre, the Sartorial Tailor”) — ta sama zasada (a), osobna korekta.
- **Wydanie:**
  - patch v36 (`7 691 260` B, SHA-256 `c2f0fe3e…9d6a`; `114 975 / 193 309`
    liści — bez zmian);
  - Czytanki v25 (112 MD, `3 073 161` B, SHA-256 `7a882b55…51b8`).

## E-099 · 2026-11-30 · Deploymenty: wszystkie walki lochów i karty zwykłych przeciwników; wydarzenia Anomalii jako sama narracja — Czytanki v26

- **Polecenie właściciela:** „(1) Jestem w etapie 1-11 Canto I. Dungeon. Tam
  jest wiele spotkań z walkami. Ale w pliku deplyment opisujesz tylko
  anomalie. A tam jest też sporo walk ze zwykłymi przeciwnikami. Nie ma ani
  ich Spotkań/fal ani opisów samych przeciwników i ich zdolności. (2)
  Czytanka deployment. Events anomalii. Prosiłbym o: (a) usunięcie dopisków
  czysto ID-technicznych […] (b) Usunięcie poprzedzania treści eventów
  znakami „>” (c) usunięcie znaczników ‹imię› z treści eventów. Niech
  zostanie Grzesznik, bez imienia. (d) całkowite usunięcie opisu efektów
  sukcesu/porażki […]. Zostaw tylko narrację.”
- **Przyczyna (1):** walki ze zwykłymi przeciwnikami w lochach są w tabeli
  StaticData `battle-dungeon`, której nie było w `index/`; spotkania z
  Anomaliami lochu 1-11 były dołączane po kotwicy skryptu
  `TutorialRenewal_1_11`, a w pozostałych rozdziałach lądowały w pulach
  „Spotkania z Anomalią” bez miejsca w lochu.
- **Dane:** `import_data.py` importuje dodatkowo `battle-dungeon` (19
  plików), `dungeon` (10) i `dungeonMap` (8) z tego samego lustra OpenLethe
  `281f0bf9` (pozostałe tabele bajt w bajt bez zmian; MANIFEST uzupełniony).
- **Lochy w deploymentach:** mapa `dungeonMap` (piętra → sektory → węzły);
  węzły `battle`/`hard_battle` → `battle-dungeon`, `ab_battle`/
  `hard_ab_battle`/`boss` → `battle-ab`. Etap lochu z `entranceStory`
  `S<rozdział><nr>B` (1-11, 2-19, 3-22, 4-54, 5-39, 8-20), jedynego etapu części
  pliku mapy (7-36) albo miejsca „…던전” w KR `StageNode` (5.5-12, 6.5-15);
  lochy wydarzeń bez etapu (Hell’s Chicken, wersje trudne, Okresowe badania
  LCB, Pielgrzymka, Pamięć doświadczeń) → blok z nazwą `DungeonName_Event`.
  Każda walka: „Spotkanie N · Walka / Trudna walka / Walka z Anomalią /
  Trudna walka z Anomalią / Walka z bossem (piętro, sektor; ścieżka i z n)”
  + nazwa pomieszczenia (`DungeonNode*`) + fale; karty wszystkich
  przeciwników lochu pod listą. Sektor o węzłach połączonych ze sobą
  (Canto VII) to łańcuch, nie wybór. Razem 21 lochów, 275 walk: 105 zwykłych,
  20 trudnych, 92 z Anomaliami, 13 trudnych z Anomaliami, 45 z bossami.
  Wiersze `battle-ab` użyte na mapach znikają z pul „Spotkania z Anomalią”
  (zostają tylko spoza map, np. 100112) i nie tworzą pseudo-etapów wydarzeń.
  Kotwica `TutorialRenewal_1_11` w deploymentach zbędna (nadal używa jej
  `build_meta.py` dla tutoriali).
- **Wydarzenia Anomalii (2):** bez `*(AbEvents NNN)*`, eventDesc zwykłymi
  akapitami (bez „>”), bez komunikatów `AbEventsResultLog` („*Efekt:*”);
  zostają zapowiedź, narracja, pytanie wyboru i narracja sukcesu/porażki.
  `{0}` → „Grzesznik” bez imienia: „Grzesznik {0}”/„Grzesznika {0}” → samo
  słowo; samodzielne `{0}`/`[{0}]` odmieniane heurystycznie (mianownik po
  granicy zdania, przecinku i spójniku; celownik po „ku” i czasownikach
  dawania; miejscownik po „po/przy/o”; inaczej dopełniacz = biernik). Tylko
  Czytanka — paczka do gry zachowuje `{0}`.
- **Testy:** `tests/test_build_deployments_events.py` (+3: mapa lochu,
  wyłączenie z pul, „Grzesznik” bez imienia; zaktualizowane oczekiwania
  narracji) — razem 107.
- **Wydanie:** Czytanki v26 (112 MD, `3 093 980` B, SHA-256
  `52c1f0d6…3aff`); patch v36 bez zmian.

## E-100 · 2026-11-30 · Deploymenty: wydarzenia fabularne lochów w miejscu na mapie — Czytanki v27

- **Polecenie właściciela:** „Jestem na II poziomie dungeon 1-11. Doszedłem do
  lokacji, gdzie Event nie jest powiązany z walką z anomalią tylko jest
  elementem narracyjnym. Nie mam go nigdzie w Czytankach. Takie eventy
  powinny być wplecione w deployment w miejscu gdzie występują.” (przykład:
  „Grzebią w zwłokach, jakby czegoś szukali…” = wydarzenie 101001 „Ludzka
  Ofiara”, 1-11, piętro 2, sektor 3).
- **Przyczyna:** E-099 renderowało z map lochów tylko węzły walk; węzły
  `event` pomijano (błędnie zakładając brak lokalizacji — teksty wydarzeń
  z opcjami są w `ActionEvents*`, wydarzenia z testem monet w `AbEvents*`).
- **Dane:** `import_data.py` importuje dodatkowo `abnormality-event` (logika
  wydarzeń: opcje, `nextEventID`, `nextBattleID`) z tego samego lustra
  OpenLethe `281f0bf9`; pozostałe tabele bez zmian, MANIFEST uzupełniony.
- **Deploymenty:** węzły `event` w kolejności mapy (piętro, sektor, ścieżka)
  jako „Wydarzenie · <nazwa>” z nazwą pomieszczenia; zapowiedź, opis,
  „Wybór N” z narracją wyniku (kilka wyników = „Wynik 1/2…”), bez opisów
  efektów (`messageDesc`), id i notatek z Hangul; `COIN_EVENT` jak punkty
  wyboru Anomalii (z Sukces/Porażka — decyzja właściciela po E-099). Ciągi
  dalsze (`nextEventID`) jako „— ciąg dalszy (po wyborze „…”)”; walki
  uruchamiane wyborem (`nextBattleID`, np. 100112 po „Nie poświęcać osoby”)
  z falami, przeciwnicy w kartach lochu, wiersze `battle-ab` (7) znikają z
  pul „Spotkania z Anomalią”. Razem 124 węzły, 248 wydarzeń (149 z
  wyborami, 99 z testem monet), 29 walk z wydarzeń; przy duplikatach id w
  dwóch plikach — wiersz z pliku części mapy.
- **Testy:** +1 (`test_dungeon_narrative_event_in_place`) — razem 108.
- **Wydanie:** Czytanki v27 (112 MD, `3 207 596` B, SHA-256
  `b63c14e4…f631`); patch v36 bez zmian.

## E-101 · 2026-11-30 · Jurodiwi zamiast Yurodiviye (K12), koreańskie notatki z danych gry (B03, Czytanki) — patch v37, Czytanki v28

- **Polecenie właściciela:** „Popraw to” — dwie uwagi zgłoszone po E-100:
  „Yurodiviye” w tekście wydarzenia Intervallo IV przy „Jurodiwy” w nazwach
  przeciwników; koreańskie notatki z danych gry w opisach przeciwników
  Canto IV, IX i X.
- **Jurodiwi (K12):** kanon Tłumacza (StoryData 2D306A/B, S203B, S216B, S217B,
  `DanteNoteDetail_118`): organizacja 유로지비 = **Jurodiwi** (Jurodiwych,
  Jurodiwym), członek = **Jurodiwy**. W tekstach AI zostały angielskie
  Yurodiviye (19) i Yurodivy (14). Tabela `paczki_ai/K12_jurodiwi.tsv`
  (12 reguł `podmiany` z odmianą: „od/do/w Jurodiwych”, „Tajna kryjówka
  Jurodiwych”, „Kapitan Jurodiwych”, „Członek Jurodiwych”, „Jurodiwi z
  Dystryktu 20”, „J-Jurodiwi Miasta, zjednoczcie się!”, „Jurodiwi nie mają
  do stracenia nic prócz łańcuchów” (KR 유로지비가 … 잃을 것이라고는 사슬뿐),
  „ludzie z Jurodiwych”; „Tożsamości/należy do Jurodiwi” → dopełniacz
  „Jurodiwych”). Zwrotka `zwrotki/ai/K12_jurodiwi`: 28 adresów w 13 plikach,
  wszystkie AI→AI, 0 wpisów Tłumacza; w magazynie 0 „Yurodiv” poza kluczami.
  W Czytankach „Yurodiviye” zostaje tylko w nieprzetłumaczonych tekstach
  (fallback EN): fabuła Intervallo IV i kwestie Tożsamości — dla Tłumacza.
- **Notatki KR w opisach przeciwników (B03):** 4 teksty `Enemies-a1c10p2`
  (EN = KR, gra pokazuje je po koreańsku) przełożone z KR: 4층 보스 = „Boss
  4. piętra”, B3 보스 = „Boss piętra B3”, B2층 보스 = „Boss piętra B2”, 검은 실
  괴물 부위 = „Część potwora Czarnej Nici” (jak nazwa „Czarna Nić Dawnego
  Morza”). Zwrotka `zwrotki/ai/B03_opisy_przeciwnikow_z_kr` (7 adresów,
  `export_zwrotka_ai.py --tryb puste`).
- **Zaślepki pasywek (Czytanki):** „나오면 안되는 텍스트 (번역 x)” (tekst,
  który nie powinien się pojawić — nie tłumaczyć; 804901/804902, Canto IV)
  i „(미사용 패시브)” (nieużywana pasywka; 132217/132218, Canto IX) to
  notatki twórców przy pasywkach, których gra nie pokazuje — nie tłumaczone,
  `build_deployments.py` je pomija (`DEV_NOTE`). Deploymenty PL: 0 linii z
  Hangul.
- **Przynależność w pliku ID:** zamiast surowego kodu (`Yurodivy`, `L_Corp`)
  nazwa z `UnitKeyword_<KOD>` (Jurodiwi, Stowarzyszenie Seven…); `L_CORP`
  bez wpisu → „Korp. L”.
- **Testy:** +1 (`test_dev_note_passives_hidden`) — razem 109.
- **Wydanie:** patch v37 (`7 691 214` B, SHA-256 `5e343ab1…ba16`; `114 982 /
  193 309` liści, +7 z B03); Czytanki v28 (112 MD, `3 206 977` B, SHA-256
  `68aba946…a2fc`).

## E-102 · 2026-11-30 · Wszystkie wydarzenia Anomalii w deploymentach (EVENT z ActionEvents) — Czytanki v29

- **Zgłoszenie właściciela:** w Czytankach deploymentów nadal brak części
  wydarzeń, np. Canto I, Kalendarz Zagłady: brak „Jest wiele sposobów, by
  kogoś uspokoić,” i „By osłabić płomień, potrzeba zimnej wody.”.
- **Przyczyna:** `abnormalityEventList` walki miesza dwa rodzaje wydarzeń.
  `COIN_EVENT` (test monet) ma tekst w `AbEvents*`, ale `EVENT` (zwykły
  wybór; typ w `abnormality-event`) ma tekst w `ActionEvents*`, a w
  `AbEvents*` tylko zapowiedź `prevDesc`. Stary `_render_events` czytał
  wyłącznie `AbEvents*` — z 800201/800203/800205 zostawała sama zapowiedź,
  a ich ciągi dalsze (800202/800204) wychodziły jako osobne „Punkty wyboru”
  bez kontekstu. Spośród 63 wydarzeń walk: 32 COIN (wiersze
  `personalityEvent` bez `eventType`), 5 `COIN_EVENT`, 25 `EVENT` (18 tylko
  w `ActionEvents*`, 7 w obu), 1 śmieciowe id `6`.
- **Naprawa (`build_deployments.py`):** typ z `eventType`, a przy braku i
  obecnym `personalityEvent` = `COIN_EVENT`; wspólne `_chain_lines` dla walk
  i lochów — `EVENT`: `desc`, „Wybór N: `message`”, wyniki; ciągi dalsze
  wplecione pod wydarzeniem (nie osobne punkty), nazwa z pierwszego ogniwa
  z sensowną nazwą (`_meaningful_title`: bez Hangul, CamelCase, „-”, nazwy
  jednostki — np. „Ahab” zamiast „Ahab 2”); notatki „UNUSED TEXT” /
  „NIEUŻYWANY TEKST” pomijane (`UNUSED_NOTE`).
- **Kontrola:** wszystkie 63 wydarzenia walk i 248 wydarzeń lochów obecne w
  `deployment_PL` (porównanie bez znaczników `<i>`/`\<`). Nieużyte
  pozostają teksty bez odwołań w StaticData: Lustrzane Lochy, Kolej
  Refrakcyjna, wycięte (800102/800104 „백설선택지”, 802901 Kromer). Zmienione
  pliki: Canto I, II, IV, V, VI, VII, IX, Intervallo IV i V, Noc Walpurgii 4,
  8.5 EX.
- **Testy:** +1 (`test_anomaly_action_event_with_follow_up`) — razem 110.
- **Wydanie:** Czytanki v29 (112 MD, `3 223 456` B, SHA-256
  `6c23b69f…a9ac`); patch v37 bez zmian.

## E-103 · 2026-11-30 · Lalka z Gliny Zagłady i Kalendarz Zagłady w pasywkach i umiejętnościach (K13) — patch v38, Czytanki v30

- **Polecenie właściciela:** „Tak, ujednolicić” — po uwadze, że pasywka
  Kalendarza Zagłady w Czytankach mówi „…po pokonaniu wszystkich Clay
  Dollów”, a jednostka w kartach nazywa się „Lalka z Gliny Zagłady”.
- **Zakres:** 종말 토우 (EN Clay Doll / Doomsday Clay Doll) = **Lalka z Gliny
  Zagłady**, 종말의 달력 (EN Doomsday Calendar) = **Kalendarz Zagłady** — jak
  nazwy jednostek (`Enemies` 8003/8713/8733, `AbnormalityGuides`). 9 adresów
  AI: pasywka „Niech Popłynie Festiwal Krwi” (800201, 139001 — „po pokonaniu
  wszystkich Lalek z Gliny Zagłady”, KR też 종말 토우), pasywka Lalki
  (800301, 139101 w Lochach Lustra 7 Extreme — „Zostaje pokonana razem z
  Kalendarzem Zagłady”), 5 umiejętności Lochów Lustra 7 Extreme („za każdą
  inną żywą Lalkę z Gliny Zagłady”, rodzaj żeński zamiast „każdego innego
  żywego”). Tabela `paczki_ai/K13_lalka_z_gliny.tsv`, zwrotka
  `zwrotki/ai/K13_lalka_z_gliny` (`korekta_ai.py podmiany`; 0 wpisów
  Tłumacza). W magazynie 0 „Clay Doll” i „Doomsday Calendar”.
- **Zauważone, poza zakresem:** w opisach pasywek i umiejętności AI zostaje
  więcej angielskich nazw jednostek (np. Candle of Retribution, Green Slime,
  Fairy Wine, Tanned Prisoner, Steam Blaster, Sign of Roses) — do osobnej
  decyzji właściciela.
- **Wydanie:** patch v38 (`7 691 230` B, SHA-256 `022da8cc…95a5`; `114 982 /
  193 309` liści, bez zmian liczby); Czytanki v30 (112 MD, `3 223 454` B,
  SHA-256 `af629217…b9b3`; zmiana tylko w Canto I).

## E-104 · 2026-11-30 · Angielskie nazwy jednostek i Umiejętności w tekstach AI (K14) — patch v39, Czytanki v31

- **Polecenie właściciela:** „Jeśli koreańskie nazwy są fonetycznie angielskie
  to je zostaw, jeśli nie to zmień. Nie musisz mnie pytać.” — dotyczy
  angielskich nazw jednostek, części, Anomalii i Umiejętności, które zostały w
  tekstach AI (uwaga z E-103).
- **Skan:** nazwy (`name`, `levelList[].name`) z `Enemies`, `AbnormalityGuides`,
  `Skills_*`/`Passives_*` (Abnormality, Enemy, Assist) i `Assist` bez Hangul,
  szukane w tekstach `origin: ai` — 300 nazw, 1 502 wystąpienia. Dla każdej
  porównana nazwa KR: zapis fonetyczny angielskiego → EN zostaje (D-14 b),
  KR znaczeniowy → polska forma z nazwy jednostki/Umiejętności (D-14 c),
  odmieniona w kontekście („przywołuje 2 Świece Kary”, „za każdego żywego
  Wygarbowanego Więźnia”, „HP Strażnika”, „po uaktywnieniu Złotego Czasu”,
  „przez Kroczącą Perłę”, „Rdzeń Znaku Róż zostaje zabity”); nazwy bez
  łatwej odmiany w cudzysłowie („używa „Szkarłatne Rozpłatanie””, „część
  „Odwrócona Łuska””).
- **Zakres (462 adresy AI, 0 wpisów Tłumacza):** m.in. Candle of Retribution
  → Świeca Kary, Green Slime → Zielony Śluz, Fairy Wine → Wino Wróżek, Tanned
  Prisoner → Wygarbowany Więzień, The Warden / The Chaplain → Strażnik /
  Ksiądz, Fairy Gentleman → Wróżkowy Dżentelmen, Bamboo-hatted Kim → Kim w
  Bambusowym Kapeluszu, Inverted Scale → Odwrócona Łuska, Sign of Roses → Znak
  Róż, Steam Blaster → Miotacz Pary, Le Rouge Senior Staff → Starszy Personel
  Le Rouge, Ripped Flesh of the Crimson God → Wyrwane Ciało Karmazynowego
  Boga, wymiary Refrakcji, części i przywołańce bossów, cytowane Umiejętności,
  dymki walki pozostawione po angielsku; 설계도 jako rodzaj jednostki w pasywkach Jeanne = „jednostka Planu”. Wedge Office → Biuro Klina
  (`Fikser <noparse>Biura Klina</noparse> Sinclair`, `Szef … Outis`; przy okazji
  „Biura Klin” → „Biura Klina” w tytułach Tożsamości). Nazwy-wpisy z KR
  znaczeniowym: Become Strong? Genuinely? → Silniejszy? Naprawdę?, Coil /
  Feral Mane / Mimicry Corroded → Skorodowany Zwój / Skorodowana Zwierzęca
  Grzywa / Skorodowane Mimicry, Four-hundred Roses → Czterysta Róż, Kromer the
  Attempted Protoplast → Kromer, która chciała być Pierwszym Człowiekiem, Pink
  Shoes / Pink Shoes-A → Różowe Buciki / Różowe Buciki-A (kanon Tłumacza 분홍신, także w 12 nazwach skutków E.G.O), W Corp. Bloodbag → Worek Krwi Korp. W, Peccatulum
  Irae/Luxuriae/… → Peccatulum Gniewu/Żądzy/…, a także łacina, włoski i
  hiszpański z KR znaczeniowym (Vicarius Dei → Namiestnik Boga, Dies Irae →
  Dzień Sądu, Unctio Extrema → Ostatnie Namaszczenie, Sacramentum
  Paenitentiae → Sakrament Spowiedzi, Regola Infranta → Złamana Reguła, Se
  Acabó la Fiesta → Koniec Imprezy, Dhyāna → Medytacja, Nirmāna → Przemiana).
  육참 = Oddam Ciało (SŁOWNIK) także w nazwach Umiejętności z formą
  „Poświęcić Ciało”; 재단사 잔느 사르트르 = Krojczyni Jeanne Sartre.
- **Zostaje EN (KR fonetyczny):** Lobotomy E.G.O, Sous Chef (수셰프), Refracted
  Clover → Załamany Clover (클로버), nazwy francuskie Le Rouge/Le Fauvisme,
  włoskie i hiszpańskie zapisane w KR fonetycznie (Sezionatura…, La Spada di
  Palermo, Hora de Fiesta = 파티 타임, ¡Excelente!…), imiona chińskie i
  koreańskie, Ch'unokkun, wykrzykniki, NOT FOR DISPLAY. Trzy nazwy, które AI
  wcześniej spolszczyło mimo zapisu fonetycznego, wróciły do EN: Punishing
  Burnishing Finishing (퍼니싱 버니싱 피니싱), Single Kick (- Couture Multiple)
  (원 킥), Violet~ Breaking Slam! (바이올렛 브레이크 슬램!).
- **Świadome wyjątki:** tytuły utworów `LobbyBGM` (KR też po angielsku) bez
  zmian; seria Le Fauvisme / Casque de Fauve zostaje po francusku jak w
  SŁOWNIKU, choć część KR jest znaczeniowa; „Kim w Słomkowym Kapeluszu” w
  węzłach lochu (52 wystąpienia) nie ujednolicone z nazwą jednostki.
- **Narzędzia:** tabela `paczki_ai/K14_nazwy_jednostek.tsv` (260 reguł:
  kontekstowe formy przed formą ogólną; wzorce całych wpisów zawężone
  zakresem KR tam, gdzie trzeba ominąć `LobbyBGM`), zwrotka
  `zwrotki/ai/K14_nazwy_jednostek` (`korekta_ai.py podmiany`). Po imporcie w
  tekstach AI nie zostało żadne angielskie wystąpienie nazw spoza listy
  wyjątków.
- **Wydanie:** patch v39 (`7 690 802` B, SHA-256 `5f6ff31e…79a4`; `114 982 /
  193 309` liści, bez zmian liczby); Czytanki v31 (112 MD, `3 222 375` B,
  SHA-256 `e4ef4fae…256c`).

## E-105 · 2026-11-30 · Deploymenty chronologicznie: spotkanie → karty nowych przeciwników — Czytanki v32

- **Polecenie właściciela:** zamiast listy spotkań i osobnego katalogu
  przeciwników — chronologicznie: „Spotkanie 1 — lista przeciwników/Anomalii,
  występujący w nim przeciwnicy — pełne opisy; Spotkanie 2 — …”, wydarzenia
  wplecione jak dotąd; pełne opisy tylko przy pierwszym wystąpieniu w danym
  Canto.
- **`build_deployments.py`:** `Context.encounter()` — dla każdego spotkania
  (etap fabularny, walka lochu, walka po wyborze w wydarzeniu, spotkanie z
  Anomalią z puli rozdziału) fale, a pod nimi pełne karty jednostek nowych w
  pliku; jednostki już opisane — odsyłacz „*Opis przy wcześniejszym spotkaniu:
  …*”. Stan zerowany na początku każdego pliku (`begin_file`), więc „pierwsze
  wystąpienie” liczy się osobno dla każdego Canto/Intervallo/Nocy Walpurgii.
  Karta podaje sumę z całego pliku: „Wystąpienia w tej części: ×N w M
  spotkaniach (poz. …)” (znacznik rozwiązywany po zbudowaniu pliku).
- **Warianty:** wiele jednostek ma tę samą nazwę, ale inne dane (np. Chuligan
  Liczący Liczby w 1-2: HP 20, w 1-3: HP 48; trzy różne Peccatulum Obżarstwa
  w jednej walce lochu 1-11). Karta identyczna z już opisaną (inne id) = ta
  sama jednostka (odsyłacz); inne dane → osobna karta „Nazwa (wariant N)”,
  tak samo w liniach fal, by było jasne, której karty dotyczy.
- **Efekt:** kart jednostek w serii `1 062` zamiast `2 129` (wcześniej
  powtarzane w każdym etapie), deploymenty `4,2` MB zamiast `7,0` MB; spis i META opisują nowy układ. Test
  `test_cards_only_at_first_encounter`; testy 111/111.
- **Wydanie:** Czytanki v32 (112 MD, `3 151 771` B, SHA-256 `3f4ec651…2e14`);
  patch v39 bez zmian.

## E-106 · 2026-12-01 · Zwrotka Tłumacza LC_PL5 — patch v40, Czytanki v33

- **Wejście:** `LC_PL5.zip` z Dysku (5 406 696 B, MD5 `4f41cd03…8e9d`), 78
  plików MD (21 scen, 57 widoków) — zbiorcza: zawiera też treść `LC_PL1`–`4`,
  nowe widoki: karty Tożsamości `_b`, `02_tozsamosc_13_wspolne_i_dodatkowe`,
  `03_ego_postaci_a–d`, `04_anomalie_przewodnik`, `04_jednostki_wsparcia`,
  `04_wrogowie_dymki_i_umiejetnosci_a–w`, `04_wydarzenia_interaktywne_b`,
  `mowcy-rpg-i-anomalii`.
- **Import:** `zwrotki/tlumacz/LC_PL5/` + pozycja w `REJESTR.json` po `LC_PL4`
  (`starszy_pakiet: true`). Bez tego trybu import odrzucał 15 elementów
  (pakiet starszy niż build 26917622): 14 ze zmienioną linią EN — wszystkie
  bez przekładu Tłumacza; 1 przetłumaczony ze zmienionym KR (StageChapterText:
  제 10 회 발푸르기스의 밤 → 바라보아지는) — pominięty z ostrzeżeniem. Drugie
  ostrzeżenie: tytuł Tożsamości Gregora (Personalities 11203) „Zastępca
  kierownika\npierwszej klasy G Corp.” ma 43 znaki przy limicie 40.
- **Raport:** przeczytano 71 361 elementów; przetłumaczonych 16 306 +
  6 756 odziedziczonych powtórzeń, bez przekładu 35 680; zaktualizowano
  24 534 adresy (reszta to treść LC_PL1–4 bez zmian), 197 pozycji słownika
  scen.
- **Magazyn:** wpisy Tłumacza `11 934` → `24 708`, AI `95 788` → `83 018`.
  Zmiany: 12 770 tekstów AI zastąpionych przekładem Tłumacza (umiejętności
  wrogów i Anomalii 3 205, Tożsamości 1 612, inne 725, E.G.O 672; pasywki
  wrogów i Anomalii 1 607, Tożsamości i inne 881, E.G.O 126; nazwy i opisy
  wrogów 1 425; mówcy `ScenarioModelCodes` 1 117; karty Tożsamości 624, E.G.O
  122; wydarzenia interaktywne 411; przewodnik Anomalii 193; jednostki
  wsparcia 25; inne 25), 42 poprawki wcześniejszego przekładu Tłumacza (fabuła
  i Teatr 36, etapy 6), 4 nowe adresy. Korekty AI `K03` (0 adresów) i część
  `K14` (378 z 462) i innych straciły znaczenie — ich wpisy przejął Tłumacz.
- **Pokrycie gry:** przekład Tłumacza `19 409` → `32 146` z `193 308` liści
  (`10,04%` → `16,63%`); razem z AI `114 986 / 193 309` (`59,48%`).
- **Zauważone (do decyzji):** Tłumacz nazywa część jednostek i Umiejętności
  inaczej niż AI — 3 819 nazw o innym brzmieniu (np. Złoty Czas → Złota
  godzina, Różowe Buciki → Czerwone Trzewiki, Krojczyni → Krawcowa Jeanne
  Sartre, Oddam Ciało → Poświęcić ciało, Łamanie Kości → Zmiażdżyć kości),
  1 195 różniących się tylko wielkością liter (nazwy Umiejętności zdaniowo).
  Pozostałe teksty AI cytują dawne formy (co najmniej 222 teksty z nazwą w
  „…”) — do korekty AI zgodnej z kanonem Tłumacza.
- **Wydanie:** patch v40 (`7 686 655` B, SHA-256 `377cde98…8082`); Czytanki
  v33 (112 MD, `3 149 753` B, SHA-256 `22b34d75…1a70`).

## E-107 · 2026-12-01 · Teksty AI zgodne z Tłumaczem (K15, K16) — patch v41, Czytanki v34

- **Polecenie Właściciela:** „Tłumacz decyduje, więc jeśli masz coś w
  tłumaczeniach AI niezgodnych z Tłumaczem to teraz je popraw”. Ustalenia
  (`ask_user`): terminy słów kluczowych zmienić wszędzie z odmianą i
  zaktualizować słownik; interpunkcji/stylu nie ruszać; „Ojciec X” / „Uczeń X”
  / „Uczennica X” w tekstach AI, 4 tytuły Tożsamości „Dom Pająków: Piastun z …”
  zostają jak u Tłumacza.
- **Narzędzia:** `tools/korekta_ai.py` — zakresy reguł `^plik :: adres`,
  alternatywy ` | `, koniunkcja ` & `, negacja `!` (`scope_match`);
  `tools/odmiana_nazw.py` (odmiana nazw wielowyrazowych, Morfeusz 2 —
  zależność opcjonalna generatorów); `tools/spojnosc_tlumacza.py` (generator
  K15); `tools/terminy_tlumacza.py` (generator K16). Testy
  `tests/test_korekta_ai.py` 15 → 20.
- **K15 — nazwy (2 363 adresy AI, 59 plików):** A — 1 216 reguł: wpis AI o tym
  samym KR co wpis Tłumacza (ta sama rodzina pól) dostaje jego tekst (pominięte:
  niejednoznaczne 49, inna rodzina pól 420, krótki KR w innej rodzinie 48);
  B — 360 reguł (4 570 par): dawne nazwy AI cytowane w dłuższych tekstach AI →
  nazwy Tłumacza we właściwym przypadku (pominięte m.in.: tylko w cudzysłowie
  509, niejednoznaczna forma 303, jednowyrazowy krótki KR 226); 45 reguł
  ręcznych (Ojciec/Uczeń/Uczennica Kciuka…, Morski Postrach zamiast Sea Terror
  z K11, Zastępca szefa kuchni, Korporyzm, Śmieciokrab, odmiana Wróżkowej
  Królowej, Wróżki-Długonóżki, Jednonoga, Wróżkowej przynęty).
- **K16 — terminy (3 273 adresy AI, 45 plików):** 화상 Podpalenie → Oparzenie,
  진동 Wstrząs → Drżenie, 파열 Rozdarcie → Rozerwanie, 충전 Ładowanie → Ładunek,
  관통 Kłucie → Przebicie, 타격 Obuch → Uderzenie (przymiotnik „obuchowy” małą
  literą), Dar/podarunek E.G.O → E.G.O Gift (nieodmienne), Korp. X → X Corp.,
  Duma → Pycha, Smutek → Przygnębienie, Pożądanie → Żądza, Ochłota → Obżarstwo;
  uzgodnienie rodzaju (Szczególne Drżenie, Szczególny Ładunek). Terminy
  statusów tylko w tekstach z terminem KR lub tokenem statusu, poza
  `StoryData/`; wyjątki: 뇌진탕 „Wstrząs Mózgu”, 점화, „Rozdarcie
  przestrzeni”, 긍지/품격 Duma, 욕망. 198 opisów wyborów (`messageDesc`) według
  wzoru Tłumacza: „Po wyborze otrzymujesz E.G.O Gift (Drżenie)”, „Test z
  ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Oparzenie)”.
- **Razem:** `5 573` wpisy AI zmienione w `459` plikach magazynu; wpisów
  Tłumacza `24 708` (bez zmian), AI `83 018`. Pokrycie gry bez zmian
  (`59,48%`).
- **Zostawione (świadomie):** różnice znaczeniowe, gdzie Tłumacz ma kilka form
  lub forma AI jest poprawna w kontekście (Korpus/Tułów, Rozwój/Wzrost,
  Strażnik/Strażnik Więzienny, Ksiądz/Kapelan, Gigant/Olbrzym), wyjątki r1
  (UI „Wejdź”, wykrzykniki, „Bezruch”), narracja fabuły (`StoryData/`).
  Znane drobne usterki do następnej korekty: „Dom Towarowy Sisyphe” w
  mianowniku w kilku pozycjach zależnych, pojedyncze nazwy z cytatów.
- **Wydanie:** patch v41 (`7 685 709` B, SHA-256 `29b00cf0…49a1`); Czytanki
  v34 (112 MD, `3 148 962` B, SHA-256 `a92e2359…3fa0`).

## E-108 · 2026-12-02 · Zwrotka Tłumacza LC_PL6 — patch v42, Czytanki v35

- **Wejście:** `LC_PL6.zip` z Dysku (6 971 658 B, MD5 `6829010b…d2a4`), 88
  plików MD (23 sceny, 65 widoków) — zbiorcza, z treścią `LC_PL1`–`5` (48
  plików zmienionych wobec LC_PL5); nowe: sceny `07_canto_iv_the_unchanging_a/b`,
  widoki `04_wrogowie_dymki_i_umiejetnosci_i/o`, `04_wydarzenia_anomalii_a/b`,
  `04_wydarzenia_interaktywne_a/c`, `05_komentatorzy_bitwy_a/b`.
- **Import:** `zwrotki/tlumacz/LC_PL6/` + pozycja w `REJESTR.json` po `LC_PL5`
  (`starszy_pakiet: true`); pełny priorytet Tłumacza — wpisy AI nadpisane.
  Ostrzeżenia (5): 3 przetłumaczone elementy ze zmienionym KR pominięte
  (ActionEvents-walpu10 ×2: 범용 → 관통 E.G.O GIFT; StageChapterText: 제 10 회
  발푸르기스의 밤 → 바라보아지는), 1 zmieniona referencja EN (dymek
  BattleSpeechBubbleDlg), tytuł Tożsamości Gregora 43/40 znaków (jak w E-106).
- **Raport:** przeczytano 81 084 elementy; przetłumaczonych 26 810 + 8 358
  odziedziczonych powtórzeń, bez przekładu 33 770; zaktualizowano 36 563
  adresy, 275 pozycji słownika scen.
- **Magazyn:** pliki `1 552` → `1 631`; wpisy Tłumacza `24 708` → `36 737`
  (+12 029), AI `83 018` → `74 189`. Zmiany: 8 829 tekstów AI zastąpionych
  przekładem Tłumacza (wydarzenia interaktywne `ActionEvents` 2 136,
  komentatorzy `BattleAnnouncerDlg` 1 950, dymki wrogów
  `BattleSpeechBubbleDlg` 1 557, wydarzenia Anomalii `AbEvents` 1 306 +
  `AbEventsResultLog` 328, kwestie E.G.O 699, kwestie Tożsamości 300, węzły
  etapów i lochów 272, `ChoiceEvent*` 161, dialogi Anomalii 120), 3 200
  nowych adresów (fabuła Canto IV `StoryData` 3 076, wydarzenia 95, kwestie
  Tożsamości 29), 17 zmian we wcześniejszym przekładzie Tłumacza. Korekty AI
  straciły część adresów — przejął je Tłumacz (K07 1 → 0, K15 2 363 → 2 163,
  K16 3 273 → 2 918).
- **Zmiany kanonu Tłumacza:** Czerwone Trzewiki → Różowe Trzewiki (Enemies,
  AbnormalityGuides; 13 wpisów), Morski Postrach → Sea Terror
  (ScenarioModelCodes; powrót do formy z K11), Impreza z piniatą → Pañata Party
  (Skills 1100403; w innych 8 wpisach Tłumacz ma nadal „piniatę”). Teksty AI z
  dawnymi formami: Morski Postrach 24, Czerwone Trzewiki 14 — do korekty `K17`.
- **Pokrycie gry:** przekład Tłumacza `32 146` → `46 198` z `193 308` liści
  (`16,63%` → `23,90%`); razem z AI `120 211 / 193 309` (`62,19%`).
- **Wydanie:** patch v42 (`7 644 680` B, SHA-256 `e26bb48c…e63a`); Czytanki
  v35 (112 MD, `3 136 537` B, SHA-256 `4de088d3…16b2`).

## E-109 · 2026-12-02 · Teksty AI zgodne z LC_PL6 (K17) — patch v43, Czytanki v36

- **Polecenie Właściciela:** „dostosuj przekład AI do najnowszej wersji
  Tłumacza” — kanon z LC_PL6 także w tekstach AI (`origin: ai`); przekład
  Tłumacza i interpunkcja AI bez zmian.
- **Tabela:** `tools/spojnosc_tlumacza.py --stary <magazyn sprzed LC_PL6,
  2b5de8e> --reczne paczki_ai/K17_spojnosc_reczne.tsv` → 40 reguł A (ten sam
  KR co nowy wpis Tłumacza), 17 reguł ręcznych, 5 reguł B (183 pary nazw);
  odrzucone 3 reguły A (status CollapseAmpoule w l.mn. z tytułu etapu → reguła
  ręczna w l.poj.; RPG D1945 — sama interpunkcja). Wynik:
  `paczki_ai/K17_spojnosc_z_tlumaczem.tsv`, zastosowany przez
  `tools/korekta_ai.py podmiany` → `zwrotki/ai/K17_zgodnosc_z_LC_PL6/`,
  pozycja `K17` w `REJESTR.json` po `K16`.
- **Zmiany (112 adresów AI w 53 plikach magazynu):** 시테러 Morski Postrach →
  **Sea Terror** 24 (Sea Terrory / Sea Terrorów; „Próbka Sea Terror”,
  „Asymilacja Sea Terror”, słowo kluczowe jednostki), 빨간 구두 Czerwone
  Trzewiki → **Różowe Trzewiki** 14 (12 nazw Umiejętności E.G.O, „Czarujące
  Różowe Trzewiki” w Lochu Nici, przewodnik Anomalii), Sojusz Wyzwolenia
  Technologii → **Techniki** 12, 육참 „Oddam Ciało” → **„Poświęcić ciało”** 6,
  Ampułka Rozpadu / Ampułki Rozkładu → **Ampułka / Ampułki rozpadu** 5, ten sam
  KR co nowe wpisy Tłumacza 23 (7 kwestii Tożsamości, RPG 그렇다 → „Tak.”,
  „…Co pan powiedział?”, „Otrzymujesz E.G.O Gift”, „Cisio! Cisio!”, „Nic tu nie
  ma”…). Przy okazji poprawki K15: status 염색실 ThreadDye (EN Dyed Thread)
  „Farbiarnia” → **„Barwiona Nić”** 4 (homonim z lokacją RPG — ta zostaje
  „Farbiarnią”), „Dom Towarowy Sisyphe” w dopełniaczu / miejscowniku → **Domu
  Towarowego / Domu Towarowym Sisyphe** 24 (mianownik zostaje tam, gdzie jest
  mianownikiem lub w cudzysłowie).
- **Kontrola:** w tekstach AI 0 form „Morski Postrach”, „Czerwone Trzewiki”,
  „Sojusz Wyzwolenia Technologii”, „Oddam Ciało”, „Ampułka Rozkładu”.
  Pañata Party (Umiejętność Tożsamości 1100403) — brak tekstów AI do zmiany;
  „Impreza z piniatą~!” Anomalii/wroga zostaje jak u Tłumacza.
  `rebuild_store.py --check` OK, testy 116/116, `check_repository` OK.
  Słownik `paczki_ai/SLOWNIK_TERMINOW.md` zaktualizowany.
- **Wydanie:** patch v43 (`7 644 654` B, SHA-256 `89f7f261…477b`; pokrycie bez
  zmian: `120 211 / 193 309` = `62,19%`, Tłumacz `46 198`); Czytanki v36 (112 MD,
  `3 136 507` B, SHA-256 `ab541e54…53c7`).

## E-110 · 2026-12-03 · Aktualizacja gry `27030324`: paczka zbieracza bez nowych tekstów (fakt z pomiaru)

- **Wejście:** `LCB_DANE_20261203_111810_f9ef5c.zip` (`19 235 021` B, SHA-256
  `71c50769…4b731`); `validate_collector_return.py`: `complete`, 0 problemów,
  build Steam **`27030324`** (aktualizacja Steam 2026-12-03 10:08 UTC, zbieranie
  10:19 UTC), `Localize` `2 464` `kr` / `2 421` `en` / `2 481` `jp`.
- **Audyt (`audit_update.py --old-rev HEAD`):** 0 zmian — pliki `Localize`
  identyczne bajt w bajt z buildem `26917622` (daty w inwentarzu: 2026-11-25/26);
  Steam podmienił tylko pliki silnika (`level*`, `sharedassets*`, `il2cpp`,
  `StreamingAssets/aa`). Teksty tej aktualizacji gra dociąga przy uruchomieniu —
  gra nie była uruchomiona przed zbieraniem. **Do powtórzenia** po uruchomieniu
  gry i pobraniu danych. `index/` bez zmian.
- **Wczesne ostrzeżenie (lustro TW `story-data`, commit `146b4a01`
  „2026/12/3”; poprzedni `5e47052c` = nasz `index/` dla wszystkich dotkniętych
  plików):** `kr` +1 plik (`UiSkin.json`), 12 zmienionych; liście: **+199**
  nowych, 4 zmienione, 2 usunięte (przekład 2 adresów do usunięcia); `en` +203,
  79 zmienionych. Treść: rozbudowa trybu Limtochess / SchemaCraft
  (`LimtochessUI`, `SchemaCraftChoice`, `*-schema`: wrogowie, umiejętności,
  pasywki, statusy), `MainUIText`, `SelectDUI`, `MirrorDungeonRentalName`,
  `UiSkin`; poprawki EN w historiach Tożsamości `P10117`, `P11217`.
  Do zrobienia po paczce właściciela: import, pakiet przyrostowy dla Tłumacza
  (2 sceny + 17 widoków, 277 adresów), patch dla `27030324`.

## E-111 · 2026-12-03 · Aktualizacja gry `27030324`: import, zwrotka AI `B04`, pakiet przyrostowy — patch v44, Czytanki v37

- **Wejście:** pełna paczka zbieracza `LCB_DANE_20261203_132402_eb9261.zip`
  (`19 248 136` B, SHA-256 `4d6c245d…aa2b`), zebrana po uruchomieniu gry;
  `validate_collector_return.py`: `complete`, 0 problemów, build Steam
  **`27030324`**, `Localize` `2 465` `kr` / `2 422` `en` / `2 478` `jp`,
  inwentarz `11 608` wierszy.
- **Audyt (`audit_update.py --old-rev HEAD`, `build/upd/audit2.json`):** `kr`
  +1 plik (`UiSkin.json`) / 12 zmienionych, liście +199 / 4 zmienione / 2
  usunięte; `en` +1 / 17, liście +203 / 79 zmienionych. Dotknięte: 2 sceny
  (`StoryData/P10117`, `P11217` — tylko EN) i 17 widoków, 277 adresów. Zgodne
  z wczesnym ostrzeżeniem z lustra TW (E-110). Treść: Konstrukcja Schematów
  (`LimtochessUI` 274 adresy, `SchemaCraftChoice` — zakończenie z Le Rouge,
  osiągnięcia, szanse odświeżenia), boss Dyrektorka Marki Le Rouge
  (`Enemies/Passives/Skills/Bufs/BattleKeywords-schema`), `MainUIText`,
  `SelectDUI` + nowy `UiSkin` (skórka UI Beta), `MirrorDungeonRentalName`,
  `Passives_Abnormality_Refraction6` 955301 (bez akapitu o początku walki),
  pasywki 600201/600508 (próg Poczytalności 0 → -15), w `BattleSpeechBubbleDlg`
  nowy identyfikator `battle_s3_10910_1_1-02` zamiast `-01` (ten sam tekst).
- **Pakiet przyrostowy dla Tłumacza:**
  `pakiet_przyrostowy_26917622_do_27030324.zip` (`53 890` B, SHA-256
  `23ab9471…7882`; `--delta-scope items`): 2 historie Tożsamości, 0 pozycji
  glosariusza, 9 plików widoków, 425 pustych pozycji PL, 0 wypełnionych.
- **Import:** `import_data.py --localize <zip>` → `index/` (30 plików
  zmienionych, 2 nowe `UiSkin.json`), `index/MANIFEST.json` z buildem
  `27030324`. StaticData bez zmian (OpenLethe `281f0bf9` nadal najnowszy).
- **Odtworzenie magazynu:** `rebuild_store.py --check` po nowym `index/`
  odrzucił zwrotki AI ze zmienioną linią EN / usuniętym adresem → 8 pozycji
  rejestru (`P01-P50`, `R01`, `K05`, `K06`, `K10`, `K11`, `K15`, `K16`)
  dostało `"starszy_pakiet": true`. **Błąd znaleziony przy okazji:** w trybie
  starszego pakietu importer pomijał adres, jeżeli magazyn miał już wpis
  zapisany przy bieżącej referencji EN — także wpis AI z *wcześniejszej*
  zwrotki, przez co późniejsze korekty (`K11`/`K15`/`K16`) przegrywały z
  pierwotnymi paczkami (np. 환상 해석 wracało do „Analiza Anomalii”, 도상 왜곡
  do „Wypaczenie Schematu”, „Postawa Dobycia” do „Battō Shisei”).
  Poprawka: `keep_fresher_existing` w `tools/import_zwrotki.py` chroni
  wyłącznie świeższy wpis Tłumacza przed starszą zwrotką Tłumacza; między
  zwrotkami AI wygrywa późniejsza, a Tłumacz zawsze zastępuje AI. Na starym
  `index/` magazyn odtwarza się bajt w bajt jak przed poprawką (sprawdzone w
  osobnym drzewie roboczym). Test `OlderPackagePriorityTests`.
- **Skutek w magazynie:** 9 plików — zaktualizowane referencje EN (bez zmiany
  PL), usunięte 6 adresów: kwestia Tłumacza `battle_s3_10910_1_1-01` (adres
  zniknął z gry), `limtochess_map_elite_conversion_warning` (zniknął z gry) i
  4 teksty AI ze zmienionym KR. Żaden przekład Tłumacza nie zmienił brzmienia.
- **Zwrotka AI `B04`** (`zwrotki/ai/B04_aktualizacja_27030324/`, 12 plików,
  193 pozycje / 208 adresów): `export_zwrotka_ai.py --tryb puste` dla 13 plików,
  zawężony do adresów zmienionych w `27030324` (pozostałe puste pozycje
  `BattleSpeechBubbleDlg` / `LimtochessUI` sprzed aktualizacji poza zakresem).
  Przekład z KR według kanonu Tłumacza i słownika: Starszy personel Le Rouge,
  Sprzedawca Le Rouge, Szkarłatny Bóg, Wszyscy na zbiórkę, Ród Ostrza, Dom
  Pająków, Wskaziciel, Środkowy / Serdeczny Palec, Biuro Jutrzenka / Klin,
  Tułów, „Sierp szuka powolnych szyj”; formy AI z `LimtochessUI`
  (Konstrukcja Schematów, Schemat, Okruchy, Próby, Zniekształcenie Schematu,
  Siła Konstrukcji); nowe: Dyrektorka Marki Le Rouge, (Firmowy) Rąbek Rękawa,
  „Dłoń, Która Podtrzymuje Kołyskę”; zapisy fonetyczne zostają (D-14 b):
  Directing, Feedback, Rebranding, A Necessary Touch, sezon Rough-out.
  Kwestia `-02` ma brzmienie Tłumacza z `-01`. 0 ostrzeżeń importera; po
  `--write` 0 przetłumaczalnych adresów z 27030324 bez wpisu.
- **Kontrola:** `rebuild_store.py --check` OK, testy 117/117,
  `check_repository.py` OK.
- **Wydanie:** patch v44 `LCB_PL_Polski_27030324.zip` (`7 650 737` B,
  SHA-256 `1417107a…9fc5`): `2 423` pliki JSON, `120 415 / 193 512` =
  `62,23%`, Tłumacz `46 198`; Czytanki v37 `LCB_Czytanki_PL_2026-12-03_v37.zip`
  (112 MD, `3 136 559` B, SHA-256 `91e5335d…8244`; zmiany: poprawki EN w
  historiach Tożsamości, pasywka 600201 w pliku ID).

## E-112 · 2026-12-05 · Zwrotka Tłumacza LC_PL7 — patch v45, Czytanki v38

- **Wejście:** `LC_PL7.zip` z Dysku (`7 013 003` B, MD5 `cae0d88b…4007` —
  zgodny z Dyskiem), 88 plików MD (23 sceny, 65 widoków) — zbiorcza, ten sam
  zestaw plików co `LC_PL6`; 20 plików różnych: sceny `identity-01, -02, -04,
  -06…-12` i widoki `02_tozsamosc_<NN>_<Grzesznik>_a` tych Grzeszników.
  Wszystkie różnice to wypełnione puste linie `PL:` (864); 0 zmian w
  dotychczasowym przekładzie, 0 zmian poza liniami `PL:`.
- **Import:** `zwrotki/tlumacz/LC_PL7/` + pozycja w `REJESTR.json` po `LC_PL6`
  (`starszy_pakiet: true`), `rebuild_store.py --write`. Ostrzeżenia (5) — te
  same co przy LC_PL6: tytuł Tożsamości Gregora 43/40 znaków, usunięty adres
  `battle_s3_10910_1_1-01` (w buildzie `27030324` `-02`, tekst AI z brzmieniem
  Tłumacza — B04), 3 elementy ze zmienionym KR (ActionEvents-walpu10 ×2,
  StageChapterText). Raport: przeczytano 81 084 elementy, przetłumaczonych
  27 674 + 8 238 odziedziczonych powtórzeń, bez przekładu 32 906.
- **Magazyn:** pliki `1 632` → `1 653` (+21 plików `StoryData`); wpisy
  Tłumacza `36 736` → `37 617` (+881), AI `74 392` → `74 056`. Zmiany: 545
  nowych adresów fabuły — 14 historii Tożsamości w całości (`P10105`,
  `P10106`, `P10205`, `P10206`, `P10207`, `P10405`, `P10606`, `P10607`,
  `P10706`, `P10807`, `P10907`, `P11007`, `P11105`, `P11206`) i 17
  odziedziczonych powtórzeń w 8 innych scenach; 336 tekstów AI zastąpionych
  przekładem Tłumacza — kwestie tych 14 Tożsamości (`PersonalityVoiceDlg`,
  14 × 24). Żaden wpis Tłumacza nie zmienił brzmienia.
- **Pokrycie gry:** przekład Tłumacza `46 198` → `47 079` z `193 511` liści
  (`23,87%` → `24,33%`); razem z AI `120 415` → `120 960 / 193 512`
  (`62,23%` → `62,51%`).
- **Kontrola:** testy 117/117, `check_repository` OK, `rebuild_store.py
  --check` OK.
- **Wydanie:** patch v45 `LCB_PL_Polski_27030324.zip` (na Dysku
  `LCB_PL_Polski_27030324_v45.zip`; `7 648 669` B, SHA-256 `ce482e9a…d807`);
  Czytanki v38 `LCB_Czytanki_PL_2026-12-05_v38.zip` (112 MD, `3 135 044` B,
  SHA-256 `6dd8b008…feb0`; zmienione 21 plików: historie Tożsamości i pliki
  ID 10 Grzeszników, spis — historie z EN bez przekładu 123 → 105).

## E-113 · 2026-12-05 · K18: teksty AI zgodne z formami Tłumacza + zwrotka LC_PL7.1 — patch v46, Czytanki v39

- **Polecenie Właściciela** (po raporcie E-112): „tak, ujednolić co trzeba z
  wersją tłumacza”, a przed produkcją paczek — zaimportować z Dysku
  `LC_PL7.1.zip` („delikatne korekty”).
- **LC_PL7.1:** `7 012 852` B, MD5 `a76aa640…8308` (zgodny z Dyskiem), te same
  88 plików co `LC_PL7`; różni się 12 scen `identity-01…12` — 443 linie `PL:`,
  głównie dosłowne „dziecko” (아이) zastąpione imieniem lub zaimkiem
  Grzesznika z właściwym rodzajem („Yi Sang wsunął miecz…”, „Faust wsunęła
  nadajnik…”). W repozytorium `zwrotki/tlumacz/LC_PL7.1/` tylko te 12 plików
  (pakiet częściowy, jak `LC_PL1`), w `REJESTR.json` po `LC_PL7`
  (`starszy_pakiet: true`). Magazyn: 443 wpisy Tłumacza w `StoryData`
  zmieniły brzmienie, liczba wpisów bez zmian (`37 617`).
- **K18 (AI):** ręczna tabela `paczki_ai/K18_spojnosc_reczne.tsv` (113
  reguł, każda z KR i źródłem: tytuł Tożsamości z `Personalities` albo
  tekst Tłumacza), `korekta_ai.py podmiany` → `zwrotki/ai/K18_zgodnosc_z_LC_PL7/`
  (29 plików MD), w rejestrze po `B04`. Zmieniono 361 adresów AI w 65
  plikach logicznych (469 podmian); wpisy Tłumacza nietknięte, `origin: ai`
  zachowany. Większość rozbieżności to resztki sprzed LC_PL7 (tytuły
  Tożsamości z LC_PL5/6). Największe grupy: 인격 osobowość → Tożsamość (64),
  Kamerdyner → Butler (20), Salsu → Zabójca Rodu Ostrza (18), Rep →
  Szef/Szefowa (18), Wichrowe Wzgórza → Wuthering Heights (14), Biuro
  Trzonowca → Trzonowiec (12), szyk „Południowa/Wschodnia Sekcja N
  Stowarzyszenia X” (16), Biura Kropki → Kropka (10), Chief Butler (10),
  Kapitan → Wicedowódca Klanu Kurokumo (10), „… Serdecznego/Środkowego” →
  „… Palca” (18), Różany Klucz (9), Ring → Serdeczny Palec (9), Ryośu →
  Ryōshū (8), Kapitan Zespołu Dowodzenia → Szef Zespołu Kontroli (8), Piraci
  Dwóch Haków (8), Heishou Przodownik Gałęzi (8), La Manchalandu (7), Ojciec
  Serdecznego Palca (7), Zastępca kapitana, Dead Rabbits, Ognista Pięść (po 6),
  Warp, Devyat' (po 5), Balwierz, Osobliwość, Awangarda Udjat (po 4) i
  pojedyncze (Proboszcz, Kamelia, Łowca zbiegów, Pracownik ekscyzji, Zespół
  Dedukcji Terenowej, Pomoc kuchenna, Zielony Świt, Próba Bursztynowego Świtu).
- **Decyzje:** zgodnie z odpowiedziami Właściciela z E-107 — w tekstach AI
  „Ojciec X” / „Uczeń X” / „Uczennica X” (pasywki Domu Pająków), interpunkcja
  i styl bez zmian; przy kobiecie forma żeńska słowa Tłumacza (Agentka
  porządkowa — Ryōshū, Szefowa porządkowych i Poborczyni siłowa — Outis,
  Szefowa Outis); przy mężczyźnie forma Tłumacza („Agent porządkowy … Yi Sang”,
  „Zastępca kapitana” zamiast „Pierwsza Oficer” u Gregora). Bez zmian:
  „Kompendium Anomalii”, LobbyBGM „Cut Your Rings” / „Fallen Rings”, różnice
  samego rodzaju, odmiany lub wielkości liter, „E.G.O::”, identyfikatory
  `[…TheRings]`. `SLOWNIK_TERMINOW.md`: nowa notka i 19 wierszy „K18” w
  tabeli form wycofanych.
- **Kontrola:** testy 117/117, `check_repository` OK, `rebuild_store.py
  --check` OK (bajt w bajt); w magazynie zmieniło się wyłącznie 443 wpisy
  Tłumacza (StoryData) i 361 wpisów AI, 0 usuniętych.
- **Wydanie:** patch v46 `LCB_PL_Polski_27030324.zip` (na Dysku
  `LCB_PL_Polski_27030324_v46.zip`; `7 648 550` B, SHA-256 `504b448c…c887`,
  `120 960 / 193 512` = `62,51%`); Czytanki v39
  `LCB_Czytanki_PL_2026-12-05_v39.zip` (112 MD, `3 134 534` B, SHA-256
  `d57a665b…be39`; zmienione 32 pliki: historie Tożsamości, pliki ID,
  deploymenty i fabuła z tytułami Tożsamości). v45 i v38 przeniesione do kosza.

## E-114 · 2026-12-05 · K19: imiona mówców i tytuły w historiach Tożsamości (AI) — patch v47, Czytanki v40

- **Polecenie Właściciela** (czytając historię „Średni Młot N Corp.” Don
  Quixote): „Czemu to wszystko jest nieprzetłumaczone? Dużo takich jest w
  historiach IDs? Nie chodzi mi o same dialogi, ale o nazwy mówców. […]
  Przetłumaczysz na razie t?” Wyjątek od D-13 dopisany w `docs/DECYZJE.md`.
- **Diagnoza:** imiona mówców / tytuły / miejsca to osobny słownik
  (`mowcy-i-miejsca.md` w pakiecie Tłumacza → `slowniki.json` `story.*`).
  Na `1 536` pozycji Tłumacz wypełnił `275`; pustych było `1 261` (mówcy 423,
  miejsca 381, tytuły 288, modele 169) — te w Czytankach i w grze zostawały po
  angielsku (Terrified Prosthesis, Solemn Inquisitor, Stern Inquisitor…). W
  historiach Tożsamości występowało `405` pustych pozycji (`361` wyłącznie
  tam).
- **K19 (AI):** `zwrotki/ai/K19_mowcy_ID/PL/sceny/mowcy-i-miejsca.md` (format
  pakietu, tylko wypełnione pozycje), w rejestrze po `K18`. Zakres: historie
  Tożsamości + sceny z kwestiami Tłumacza = `414` pozycji (207 imion mówców,
  11 imion postaci z tabeli modeli, 196 tytułów; w tym 2 napisy tylko-EN z
  historii Heathcliffa P10705). Miejsca i nazwy występujące tylko w Cantach
  bez przekładu Tłumacza — poza zakresem (`847`).
- **Zasady:** tytuły Tożsamości dosłownie z `Personalities` (Tłumacz: Średni /
  Wielki / Mały Młot N Corp., Wicedowódca Klanu Kurokumo, Capitano Nocnych
  Szydeł, Zastępca kierownika LCCB, „Południowa Sekcja N Stowarzyszenia X” →
  w tytułach bez kierunku „Sekcja N Stowarzyszenia X”…); pozostałe wg form
  Tłumacza z magazynu (이단심문관 Inkwizytor, 의체 proteza, 혈귀 Krwiopijca,
  작은 형님/아우 Starszy/Młodszy Brat, 큰 형님 Wielki brat, 어르신 Starszy,
  주민 mieszkaniec, 시민 obywatel, 사병 najemnik, 부장 Dyrektor, 점원
  Sprzedawca, 피주머니 Bukłak Krwi, 붉은 신 Szkarłatny Bóg, 환상체 Anomalia…)
  i D-14; „Ojciec X” / „Uczeń X” / „Uczennica X” (E-107); formy żeńskie przy
  kobietach (Szefowa Zespołu Kontroli — Faust, jak u Tłumacza w dialogu;
  Szefowa Zespołu Bezpieczeństwa — Ryōshū, Szefowa Zespołu Szkoleniowego —
  Outis, Uczennica Środkowego Palca — Ishmael, Pracownica Zespołu Informacji —
  Vera). Przykłady z P10304: 경악한 의체보유자 Przerażony człowiek z protezą,
  중후한 이단심문관 Dostojny Inkwizytor, 근엄한 이단심문관 Surowy Inkwizytor,
  사로잡힌 의체보유자 Schwytany człowiek z protezą. Odrzucone kandydaty AI z
  magazynu: 부하 „Obciążenie”, 보좌 „Asysta przy Boskości”, 앰버 „Bursztyn”,
  혈귀 „Krwiożerca”. Limit pola (43 znaki) sprawdzony.
- **Kontrola:** import bez ostrzeżeń, w `story.*` 414 nowych wpisów AI (wpisy
  Tłumacza bez zmian: 127 mówców, 71 miejsc, 60 tytułów, 17 modeli);
  `rebuild_store.py --check` OK, testy 117/117, `check_repository` OK. W
  Czytankach historii Tożsamości nie zostało żadne angielskie imię/tytuł z
  zakresu (poza nazwami identycznymi w PL: Sancho, N Corp.).
- **Wydanie:** patch v47 `LCB_PL_Polski_27030324.zip` (na Dysku
  `LCB_PL_Polski_27030324_v47.zip`; `7 652 322` B, SHA-256 `d8d1b560…23d7`,
  `130 821 / 193 512` = `67,60%`); Czytanki v40
  `LCB_Czytanki_PL_2026-12-05_v40.zip` (112 MD, `3 135 618` B, SHA-256
  `49b5e33e…7202`; zmienione 25 plików: 13 historii Tożsamości i 12 rozdziałów
  fabuły z tymi mówcami). v46 i v39 przeniesione do kosza.

## E-115 · 2026-12-05 · Czytanki v41: bez licznika „N-ta Tożsamość X” w plikach ID

- **Polecenie Właściciela:** „czy możesz usunąć z czytanek - identity* takie
  wiersze: > Druga Tożsamość Ryōshū. To odliczanie nic nie wnosi, tylko mi
  przeszkadza.”
- `tools/build_profiles.py` nie wypisuje już pola `desc` z `Personalities`
  (we wszystkich 197 Tożsamościach to wyłącznie licznik: „Pierwsza Tożsamość
  Yi Sanga”, EN „Don Quixote's 13th Identity”, KR „…의 n번째 인격”). Akta
  więźnia (cytat „Akta więźnia”) bez zmian. Przekład w magazynie i patch v47
  bez zmian.
- Przebudowane `plik_ID_PL` (12 plików, −197 wierszy) oraz `plik_ID_EN` /
  `plik_ID_KR` (te same wiersze; przy okazji zaległe etykiety builderów, np.
  „Progi Przełamania”, „Przynależność” po nazwie frakcji).
- **Wydanie:** Czytanki v41 `LCB_Czytanki_PL_2026-12-05_v41.zip` (112 MD,
  `3 134 256` B, SHA-256 `2dcf2c2e…dc53`); v40 przeniesione do kosza.

## E-116 · 2026-12-05 · Zwrotka Tłumacza LC_PL8 + K20 — patch v48, Czytanki v42

- **Polecenie Właściciela:** „Na drive znajdziesz nowe tłumaczenie LC_PL8.zip
  z poprawionym tłumaczeniem i nowymi tłumaczeniami. Tradycyjna procedura —
  import, patch i czytanki.”
- **LC_PL8:** `7 038 204` B, MD5 `fe903c39…ebf5` (zgodny z Dyskiem); te same
  88 plików co `LC_PL7`, bez zmian poza liniami `PL:`. Różni się 16 plików:
  sceny `identity-01, 03, 04, 05, 07, 10, 11, 12` i karty `02_tozsamosc_*_a`
  tych Grzeszników. W repozytorium `zwrotki/tlumacz/LC_PL8/` tylko te pliki
  (jak `LC_PL7.1`), w `REJESTR.json` po `LC_PL7.1` (`starszy_pakiet: true`).
- **Treść:** 587 nowych przekładów — historie (386 linii) i karty (opis,
  kwestie Tożsamości) 8 Tożsamości: P10107 Pierwszy oficer Pequoda Yi Sang,
  P10306 Młodsza Siostra Środkowego Palca Don Quixote, P10406 Zastępca
  kierownika LCCB Ryōshū, P10507 Młodszy Brat Środkowego Palca Meursault,
  P10707 Harpunnik Pequoda Heathcliff, P11008 Dyrektor Sekcji 4 Stowarzyszenia
  Cinq Sinclair, P11106 Sekcja 4 Stowarzyszenia Cinq Outis, P11207 Zastępca
  kapitana Piratów Dwóch Haków Gregor. 2 zmiany: umiejętności Ryōshū z Sekcji
  6 Seven 슬래시 Cięcie → **Slash**, 스워시 Zamaszyste cięcie → **Swash**
  (spójnie z „Upper Slash”; pytanie Właściciela po E-115). Ostrzeżenie
  importu (1) bez zmian względem LC_PL7: tytuł 11203 „Zastępca
  kierownika\npierwszej klasy G Corp.” 43 > 40 znaków (dwie linie).
- **Magazyn:** wpisy Tłumacza `37 617` → `38 221` (539 nowych, 65 tekstów AI
  zastąpionych, 3 zmienione), AI `74 056` → `73 991`; K18 obejmuje teraz 359
  adresów (2 przejął Tłumacz).
- **K20 (AI):** Tłumacz odmienia w opisach Tożsamości „Ósma Tożsamość
  Sinclaira”, „Siódma Tożsamość Gregora”; 34 opisy AI („N-ta Tożsamość
  Gregor / Sinclair”) dostosowane (`paczki_ai/K20_odmiana_desc.tsv`,
  `korekta_ai.py podmiany` → `zwrotki/ai/K20_odmiana_z_LC_PL8/`). Opisy nie
  trafiają do Czytanek (E-115), tylko do gry.
- **Kontrola:** `rebuild_store.py --check` OK, testy 117/117,
  `check_repository` OK.
- **Wydanie:** patch v48 (`LCB_PL_Polski_27030324_v48.zip`; `7 651 752` B,
  SHA-256 `ea46122c…618d`, `131 360 / 193 512` = `67,88%`, Tłumacz `47 683`
  = `24,64%`); Czytanki v42 `LCB_Czytanki_PL_2026-12-05_v42.zip` (112 MD,
  `3 133 879` B, SHA-256 `9a2a5ff3…1269`; zmienione 17 plików: historie i pliki
  ID 8 Grzeszników, spis). v47 i v41 przeniesione do kosza.

## E-117 · 2026-12-05 · Tagi Tożsamości w plikach ID + K21 — patch v49, Czytanki v43

- **Prośba Właściciela:** „Każda Tożsamość (ID) ma w grze tagi. Przykładowo
  Meursault Młodszy Brat Środkowego Palca ma 'palce' 'środkowy' → chciałbym,
  żebyś te tagi podawał w czytance w plikach identity*.”
- **Źródło:** tagi w grze to `unitKeywordList` + `associationList` z tabeli
  `personality` (StaticData), nazwy z `UnitKeyword_<KOD>` (wszystkie pliki
  rodziny `UnitKeyword*`). Kody bez nazwy w plikach gry (`SMALL` — 195 z 197
  Tożsamości, `BASE_APPEARANCE`, `SALSOO`, `BUTLER`, `SPIDER_HOUSE_FATHER`…)
  są techniczne i gra ich nie pokazuje — pomijane. Przynależność bez wpisu
  (`L_CORP`) → „L Corp.” (dawniej „Korp. L” — forma sprzed K16).
- **`tools/build_profiles.py`:** wiersz „Tagi” w tabeli parametrów (zamiast
  „Przynależność”, która jest jego częścią) i kolumna „Tagi” w „Katalogu
  Identity”; objaśnienie w „Zakresie”. Test `test_story_tools.test_profile`.
  `docs/CZYTANKI.md` zaktualizowane.
- **K21 (AI):** nazwy tagów to wyłącznie teksty AI; część różniła się od form
  Tłumacza. Tabela `paczki_ai/K21_tagi_tozsamosci.tsv`, `korekta_ai.py
  podmiany` → `zwrotki/ai/K21_tagi_tozsamosci/` (72 wpisy): 혈귀 Krwiożerca →
  **Krwiopijca** (z odmianą, także w umiejętnościach, nazwach wrogów, filtrze
  składu i Notatkach Dantego; przymiotnik „krwiożerczy” = 살기/흡혈 갈망 bez
  zmian), 권속 Pokrewny → **krewniak** („Drugi krewniak”, „(Wyższy krewniak)”),
  중지/약지 Środkowy/Serdeczny → **Środkowy/Serdeczny Palec** (tylko tagi),
  갈고리 사무소 Biuro Haka → **Biuro Hak**, 지혜성 Gwiazda Dihui → **Gwiazda
  Mądrości Ziemi**, 신탁 대행자 → **Pełnomocnik wyroczni**, 구 G사 → **Dawne G
  Corp.**, 피쿼드호 → **Pequod**, E.G.O 장비 → **Sprzęt E.G.O**. „Wołanie
  Pokrewnych” (동족의 부름) to inne słowo — bez zmian.
- **Nie zmienione (do decyzji):** angielskie „Bloodfiend”/„Kindred” w kilku
  tekstach AI (przewodnik Anomalii a1c7p3/mowe, pasywki wrogów a1c7, ~25
  wystąpień) — wymagają ręcznej odmiany.
- **Kontrola:** `rebuild_store.py --check` OK, testy OK, `check_repository` OK.
- **Wydanie:** patch v49 (`7 651 769` B, SHA-256 `31832a6e…fb90`, `131 360 /
  193 512` = `67,88%` bez zmian — korekty, nie nowe przekłady); Czytanki v43
  (112 MD, `3 138 121` B, SHA-256 `c4259662…9c96`). v48 i v42 do kosza.

## E-118 · 2026-12-10 · Zwrotka Tłumacza LC_PL9 + K22 — patch v50, Czytanki v44

- **Polecenie Właściciela:** „na drive znajdziesz nową paczkę od Tłumacza
  LC_PL9.zip — poproszę o integrację, statystyki zmiany oraz patch i czytankę
  na drive”.
- **LC_PL9:** `8 847 104` B, MD5 `0aec80f8…05b8` (zgodny z Dyskiem); 107
  plików = 88 z LC_PL8 + 19 nowych plików scen fabuły. Porównanie z
  efektywnym stanem LC_PL7 + LC_PL7.1 + LC_PL8: w 33 dotychczasowych plikach
  różnią się wyłącznie linie `PL:` (te same liczby linii, 0 zmian struktury).
  W repozytorium `zwrotki/tlumacz/LC_PL9/` tylko 52 pliki (33 zmienione + 19
  nowych, 17 MB; największy 552 KB); w `REJESTR.json` po `LC_PL8`
  (`starszy_pakiet: true`).
- **Nowe sceny (linie PL):** Intervallo II „S.E.A.” 722, opowiadanie „Rooms
  Past the Backdoor” 207, Canto V a/b/c 1 648/1 691/246, „A Notable Change”
  80, Intervallo III „Miracle in District 20” 838, „The 2nd Walpurgis Night”
  130, „Back to the Bus” 96, Intervallo III „Yield My Flesh…” 836, „Risk
  Levels & Classifications” 158, Canto VI a/b 1 691/1 350, „The 3rd Walpurgis
  Night” 103, Intervallo IV „Timekilling Time” 1 267, „A Familiar Siren” 164,
  „Murder on the Warp Express” 1 246, „The 4th Walpurgis Night” 154, Canto VII
  a 1 254 z 1 667 (413 pustych) — razem 13 881 linii.
- **Uzupełnienia w dotychczasowych plikach (4 241 linii):** historie
  Tożsamości identity-01…12 (2 033), karty kwestii 02_tozsamosc_*_a (1 051),
  mówcy i miejsca (533), Notatki Dantego i teatr (470), rozdziały/etapy a/b
  (54/275).
- **7 poprawek:** „katalog Anomalii” → „dziennik obserwacji Anomalii”
  (identity-02, P10205), „pozostanie Ahabem” → „Ahab” (EGOVoiceDig), „Pokuta
  Queequega” → „Queequeg” (Passives a1c5p3), „Porzucona, gnijąca La
  Manchaland” → „Porzucony, gnijący” (r. męski), „N.N.G.K. … Głównego
  Kamerdynera” → „N.N.C.B. … Chief Butler”, „Fantasy Blood Shooting” →
  „Fantasy Blood-shooting” (2×).
- **Import:** 0 błędów, 5 ostrzeżeń (znane z LC_PL7: tytuł 11203 43 > 40
  znaków; usunięty adres BattleSpeechBubbleDlg; 3 elementy ze zmienionym KR
  w `27030324` — ActionEvents-walpu10 ×2, StageChapterText — pominięte).
- **Magazyn:** wpisy Tłumacza `38 221` → `56 814` (+18 593: 17 456 nowych —
  StoryData 16 593, PersonalityVoiceDlg 819, StoryTheaterPersonality 44 —
  1 137 zastąpionych tekstów AI — StageNode/StageNode91 349, tytuły historii
  i teatru, Notatki Dantego, Personalities `desc` 34 — oraz 7 zmienionych);
  AI `73 991` → `72 854`; 0 usuniętych. Historie Tożsamości w przekładzie
  Tłumacza: 93 → 140 ze 186. Słownik fabuły (mówcy/tytuły/miejsca/modele):
  Tłumacz 275 → 808, AI (K19) 414 → 226. K18/K20/K21 obejmują teraz 275/31/67
  adresów (resztę przejął Tłumacz).
- **K22 (AI):** Tłumacz pisze Ahab (86×) i Queequeg (59×) zawsze nieodmiennie
  — 5 wpisów AI („Ahaba”, „Queequega”) dostosowanych
  (`paczki_ai/K22_nieodmienne_z_LC_PL9.tsv`). Chief Butler, Fantasy
  Blood-shooting, „dziennik obserwacji” i La Manchaland nie wymagały zmian w
  tekstach AI.
- **Kontrola:** `rebuild_store.py --check` OK, testy OK, `check_repository` OK.
- **Wydanie:** patch v50 (`7 610 840` B, SHA-256 `a54e369d…2587`, `151 832 /
  193 512` = `78,46%`, wcześniej `67,88%`; Tłumacz `74 198` = `38,34%`,
  wcześniej `24,64%`); Czytanki v44 `LCB_Czytanki_PL_2026-12-10_v44.zip` (112
  MD, `3 087 386` B, SHA-256 `1442b51b…975a`; zmienione: fabuła 29 plików,
  historie Tożsamości 13, deploymenty 8, pliki ID 12, Notatki Dantego). v49 i
  v43 do kosza.

## E-119 · 2026-12-10 · K23: Bloodfiend / Kindred / Bloodbag w formach Tłumacza — patch v51, Czytanki v45

- **Decyzja Właściciela** (pytanie z raportu E-118 o angielskie resztki w
  tekstach AI): „tak, jeśli Tłumacz to tak przetłumaczył”.
- **Formy Tłumacza (zliczone po KR w magazynie):** 혈귀 = Krwiopijca (ok. 180×,
  wielką literą, odmiana), 권속 = krewniak / krewniaczka (ok. 45×; „wyższego
  krewniaka”, „Siódmy krewniak”, „krewniakami Krwiopijcy”), 피주머니 = Bukłak
  (Krwi) (ok. 100×; „Bukłak Krwi” w AbEvents_mowe-re). 피바구니 („Bloodbaskets”,
  żart z pomyłki w nazwie) — brak formy Tłumacza; przyjęto „Koszyki Krwi”, by
  zachować grę słów („Bukłaki Krwi”, nie „Koszyki Krwi”).
- **K23** (`paczki_ai/K23_krwiopijcy_z_LC_PL9.tsv`, 30 reguł z zakresem
  `^plik :: adres`, odmiana ręczna; `tools/korekta_ai.py podmiany`): 14 wpisów
  AI — AbnormalityGuides-mowe 8346/8347/8350, AbnormalityGuides-a1c7p3 8375
  (L1, L3), Passives 1121101 („<Wornikiem Krwi>” → „<Bukłakiem Krwi>”),
  Passives_Abnormality a1c7p2 838106 („2 Kindred Bloodfiends” → „2 Krwiopijców
  krewniaków”), a1c7p3 837801/837802/839002, mowe-re 123806, Passives_Enemy
  a1c7p1 9015207/9015601, a1c7p2 9017305. Wpisy Tłumacza nietknięte.
- **Wynik:** 0 wpisów magazynu z Bloodfiend/Kindred/Bloodbag/Wornik Krwi
  (pozostałe wystąpienia w Czytankach to fallback EN scen jeszcze bez
  przekładu). `rebuild_store.py --check` zgodny, testy i `check_repository.py` OK.
- **Wydania:** patch v51 `LCB_PL_Polski_27030324_v51.zip` (`7 610 855` B, MD5
  `90827c0f…3a`, SHA-256 `8b4d003e…f5bf`; `151 832 / 193 512` = `78,46%`, bez
  zmian liczby), Czytanki v45 `LCB_Czytanki_PL_2026-12-10_v45.zip` (112 MD,
  `3 087 375` B, MD5 `9aec4028…2c461c`, SHA-256 `b4efd278…ef0ee7`; zmienione:
  deploymenty Warp Express, Canto VII, inne wydarzenia, plik ID Gregora). v50 i
  v44 do kosza.

## E-120 · 2026-12-10 · Aktualizacja gry `27283367`: import, zwrotki AI `B05` i `K24`, pakiet przyrostowy — patch v52, Czytanki v46

- **Wejście:** pełna paczka zbieracza `LCB_DANE_20261210_112353_a5f8c2.zip`
  (`19 434 950` B, SHA-256 `4e48c0e1…7dc28c`), zebrana po najnowszym patchu;
  `validate_collector_return.py`: 0 problemów, build Steam **`27283367`**,
  `Localize` `2 482` `kr` / `2 439` `en`.
- **Audyt (`audit_update.py --old-rev HEAD`):** `kr` +17 plików / 64
  zmienione, liście +1 687 / 148 zmienionych / 2 usunięte; `en` +17 / 64,
  liście +1 677 / 156 / 2. Treść: powtórka wydarzenia Wiosenne szlify
  (`*-cultivation-re`, `EGOgift_cultivation-BokGak`, samouczki BokGak), Lustro 8
  (`Skills_Abnormality_Mirror8*`), `Announcer_Nightdrift_61`, `ProjectGSSpeech`
  (314 kwestii Xichun i Sinclaira), dwie nowe Tożsamości — Meursault „Wataha
  Heishou - Przodownik Gałęzi Si” (10516) i Sinclair „Nocny Wędrowiec Pijanej
  Dłoni” (11018) — z historiami, umiejętnościami, pasywkami i E.G.O,
  `StoryTheaterDanteNote(Detail)_14` (Notatki Dantego z Canto IX),
  `LimtochessUI` (220), przekreślone cechy `UnitKeyword` (`*_CANCELED`).
  Fabuła: 362 linie KR w `StoryData` (Intervallo VI, Warp Express, 2 historie
  Tożsamości) — wyłącznie dla Tłumacza (D-13); 144 nowe kwestie Tożsamości
  (`PersonalityVoiceDlg`) poza zakresem (O-08).
- **Ustalenie (hanja):** gra dopisała znaki chińskie (`[漢字]`) do 61 nazw
  przetłumaczonych przez Tłumacza (np. 오혈읍루 → 오혈읍루 [汚血泣淚]); zmiana
  KR unieważnia wpis po skrócie. Wpisy wypadły z magazynu i wróciły w `B05`
  jako „brzmienie Tłumacza + [漢字]” (`origin: ai`, do potwierdzenia przez
  Tłumacza w pakiecie przyrostowym).
- **Import:** `import_data.py --localize <zip>` → `index/` (`MANIFEST.json`
  build `27283367`); StaticData bez zmian (OpenLethe `281f0bf9` nadal
  najnowszy — nowe Tożsamości nie mają jeszcze profili w plikach ID);
  `story_index.py`: 36 rozdziałów / 807 scen / 188 historii Tożsamości.
- **Odtworzenie magazynu:** 6 pozycji rejestru (`K03`, `K04`, `K14`, `B04`,
  `K18`, `K21`) dostało `"starszy_pakiet": true`. Skutek: wpisy Tłumacza
  `56 814` → `56 753` (61 nazw z dopisanym hanja), AI `72 854` → `72 765`
  (teksty ze zmienionym KR), 2 osierocone adresy `LimtochessUI` usunięte.
- **Zwrotka AI `B05`** (`zwrotki/ai/B05_aktualizacja_27283367/`, 33 pliki,
  1 150 pozycji / 1 415 adresów): `export_zwrotka_ai.py --tryb puste --id B05`
  zawężony do adresów zmienionych w `27283367` (bez `StoryData` i
  `PersonalityVoiceDlg`). 760 unikalnych tekstów KR: 334 pozycje z identycznym
  KR w magazynie (109 Tłumacza, 225 AI — Tłumacz ma pierwszeństwo), 25 nazw
  „Tłumacz + [漢字]”, 735 przełożonych ręcznie z KR (robocze
  `paczki_ai/B05_robocze/tr_01…tr_15.json`, klucz = numer pozycji listy).
  Formy Tłumacza sprawdzane po KR przed każdym nowym terminem (Shi Huazhen,
  Władca Heishou, Ród Jia, Kandydat na głowę rodu, Upojenie, Bez dźwięku / bez
  formy / bez myśli, Szkarłatna wiosna, Klin Grzebiący Kwiaty, Ostateczne
  ścięcie, Pijacki sen, rozkołysane fale, Nowe Koło Dziewięciu, Dom Towarowy
  Sisyphe, konserwy z doświadczeniem, Punkt Zagubionych Dzieci…); nowe wybory
  AI dopisane do `paczki_ai/SLOWNIK_TERMINOW.md` (sekcja B05 / K24). Tytuł
  10516 z `\n` jak tytuły Heishou Tłumacza. Limity pól dotrzymane (6 pozycji
  skróconych); 0 ostrzeżeń importera.
- **Zwrotka AI `K24`** (`zwrotki/ai/K24_mowcy_ID_27283367/`, wyjątek od D-13
  z E-114): 6 nowych pozycji słownika mówców z historii P10516 / P11018 —
  Stary kamerdyner, Shi Dazhen, Strażnik Jialan, Nocny Wędrowiec Pijanej Dłoni,
  Wataha Heishou - Przodownik Gałęzi Si, Straż Jialan.
- **Kontrola:** `rebuild_store.py --write` i `--check` (bajt w bajt), testy
  117/117, `check_repository.py` OK. Magazyn: `1 975` plików, Tłumacz
  `56 753`, AI `74 180`; słownik fabuły Tłumacz 808 / AI 232.
- **Pakiet przyrostowy dla Tłumacza:**
  `pakiet_przyrostowy_27030324_do_27283367.zip` (`205 079` B, SHA-256
  `c0c40669…df8b`; `--delta-scope items`): 5 scen (4 pliki `.md`: Intervallo
  IV, Intervallo VI, historie Tożsamości Meursaulta i Sinclaira), 6 pozycji
  słownika mówców, 24 pliki widoków, 1 547 pustych pozycji PL, 89 wypełnionych
  kontekstowo.
- **Wydanie:** patch v52 `LCB_PL_Polski_27283367.zip` (na Dysku
  `…_v52.zip`; `7 675 477` B, MD5 `b479f2a5…5a1f`, SHA-256 `0597f7f7…b096`):
  `2 440` plików JSON, `153 234 / 195 187` = `78,51%` (Tłumacz `74 160` =
  `37,99%`); Czytanki v46 `LCB_Czytanki_PL_2026-12-10_v46.zip` (112 MD,
  `3 095 118` B, MD5 `040f19eb…4853`, SHA-256 `359d2cf3…ea7`;
  zmienione 45 plików: historie Tożsamości Meursaulta i Sinclaira, Notatki
  Dantego, deploymenty Canto IV/V/VII/IX, Wiosenne szlify, E.G.O Hong Lu /
  Ishmael / Sinclaira, pliki ID). v51 i v45 do kosza.

## E-121 · 2026-12-11 · Przydział w grze pod tytułem Identity i E.G.O — Czytanki v47

- **Polecenie właściciela:** w plikach `identity*` i `ego*` bezpośrednio pod
  tytułem (np. `### 000 Południowa Sekcja 4 Stowarzyszenia Seven — Faust`)
  przydział ID/EGO w grze: `Standard`, `Season 1: Orientation`, `Season 1:
  Orientation [Event]`, `Walpurgisnacht - I`… (D-16). Równocześnie zamknięte
  bez zmian wszystkie pytania z poprzednich raportów (D-15).
- **Dane:** Identity — `personality.season` (+ `additionalAttachment: EVENT`);
  E.G.O — nowa tabela StaticData `ego` (18 plików, `175 721` B) z tego samego
  commitu OpenLethe `281f0bf9` co reszta `index/static-data`
  (`import_data.STATIC_TABLES` + `MANIFEST.json`). Nazwy sezonów z
  `SeasonTitle` (EN): wersaliki w zapisie tytułowym jak na banerach Limbus
  Pass (`ORIENTATION` → `Orientation`, `CLEAR ALL CATHY` → `Clear All
  Cathy`, `PUNCTUM` → `Punctum`), pozostałe dosłownie (`Zàng Huā Yín`, `Kumo
  no ito · oti on akA`); `9101`–`9110` → `Walpurgisnacht - I`…`X` (numer z id,
  zgodnie z kolejnością wydarzeń); `8000` → `Collaboration - Limited` (4 E.G.O
  kolaboracji).
- **Ustalenia:** 2 Tożsamości nie mają pola `season` w żadnym zrzucie danych
  (10311 Cinq Don Quixote, 10708 Öufi Heathcliff; sprawdzone także w
  niezależnych lustrach StaticData) — klient gry czyta brak jako 0, więc
  `Standard`. Karta 20811 (Ishmael, nowa w `27283367`) nie ma jeszcze wiersza w
  lustrze `ego` → „—” zamiast zgadywania. Przydział E.G.O: 33 `Standard`, 84
  sezonowych/wydarzeń/Walpurgisnacht/kolaboracji, 1 „—”; Identity: 68
  `Standard`, 129 pozostałych.
- **Kod:** `build_profiles.season_label()` / `season_titles()`; wiersz pod
  `###` w profilu Identity i karcie E.G.O, ta sama etykieta w wierszu „Sezon” i
  kolumnie „Sezon” katalogu (zamiast `0` / `wydarzenie 9101`); objaśnienie w
  „Zakres i zasady odczytu”. Test `test_season_label` + asercja wiersza pod
  tytułem w `test_profile`.
- **Kontrola:** testy 118/118, `check_repository.py` OK.
- **Wydanie:** Czytanki v47 `LCB_Czytanki_PL_2026-12-11_v47.zip` (112 MD,
  `3 102 300` B, MD5 `98dc456c…1eb3c4`, SHA-256 `dd0f288f…391687`; zmienione
  24 pliki PL — `plik_ID_PL`, `plik_EGO_PL` — oraz w Gicie `plik_ID_EN/KR`).
  Patch v52 bez zmian. v46 do kosza.

## E-122 · 2026-12-11 · Nazwy wydarzeń zamiast „[Event]” w przydziale — Czytanki v48

- **Polecenie właściciela:** w Czytankach zamienić „[Event]” na nazwę
  wydarzenia (bez numeru rozdziału).
- **Źródło:** dane gry oznaczają jednostki tylko flagą `additionalAttachment:
  EVENT` (31 Tożsamości, 15 E.G.O poza Walpurgisnacht), bez identyfikatora
  wydarzenia. Powiązanie z oficjalnych ogłoszeń Project Moon (archiwum
  `ItsMalikx/limbus-news-archive`): dla każdej jednostki ogłoszenie, w którym
  wychodzi jako jednostka wydarzenia / nagroda / Target Extraction wydarzenia.
  18 wydarzeń: Hell's Chicken, S.E.A, Special Attendance Check Event, Miracle
  in District 20 (+ BokGak), Yield My Flesh to Claim Their Bones (+ BokGak),
  Timekilling Time (+ BokGak), Murder on the WARP Express (+ BokGak), LCB
  Regular Check-Up (+ BokGak), Nocturnal Sweeping (+ BokGak), Spring
  Cultivation, Twining Threads, Mnestic Experience. Każde wydarzenie mieści się
  w okresie sezonu z `season-info` (kontrola krzyżowa).
- **Dane i kod:** `wiedza/wydarzenia_event.json` (wydarzenie → rozdział,
  miesiąc, ogłoszenie; `identity`/`ego` → wydarzenie);
  `build_profiles.event_names()`, `season_label(..., events)` → `Season 3: Bon
  Voyage [Yield My Flesh to Claim Their Bones]`; jednostka `EVENT` spoza tabeli
  → `[Event]`. Test `test_event_names_cover_repository_data` (tabela = dokładnie
  jednostki `EVENT` w `index/static-data`), rozszerzony `test_season_label`.
- **Kontrola:** testy 119/119, `check_repository.py` OK; w plikach ID/E.G.O PL
  46 wierszy z nazwą wydarzenia, 0 „[Event]”.
- **Wydanie:** Czytanki v48 `LCB_Czytanki_PL_2026-12-11_v48.zip` (112 MD,
  `3 103 862` B, MD5 `af8a9223…6be020`, SHA-256 `a5851f52…aff1e`). v47 do
  kosza.

## E-123 · 2026-12-11 · Deploymenty bez zaślepek deweloperskich w „Zapowiedzi” — Czytanki v49

- **Polecenie właściciela:** usunąć z deploymentów wstawki „*Zapowiedź:* Czym
  jest subDesc?” przy wydarzeniach.
- **Przyczyna:** pole `subDesc` w `ActionEvents*` ma w danych gry zaślepkę KR
  „subDesc가 뭘까?” (18 adresów) i „사용 안하는 텍스트” (14). Filtr narracji
  (`_clean`) odrzucał tylko KR (Hangul) i „Unused text / Nieużywany tekst”, a
  przekład Tłumacza („Czym jest subDesc?”, „Tekst nieużywany”, „Nieużywany
  wybór”) przechodził jako zapowiedź. Wpisów Tłumacza nie zmieniano (patch bez
  zmian) — to wyłącznie warstwa Czytanek.
- **Zmiana:** `build_deployments._clean` odrzuca też tekst z `subDesc` i
  przełożone formy „Tekst nieużywany” / „Nieużywany wybór”. Test
  `test_placeholder_notes_hidden`.
- **Wynik:** z deploymentów zniknęło 15 „Czym jest subDesc?” (Canto II, III) i
  6 „Tekst nieużywany” (Canto II, Pilgrimage of Compassion); prawdziwych
  zapowiedzi zostało 24. Testy 120/120, `check_repository.py` OK.
- **Wydanie:** Czytanki v49 `LCB_Czytanki_PL_2026-12-11_v49.zip` (112 MD,
  `3 103 757` B, MD5 `5c065d23…a5a1fb`, SHA-256 `53a1d108…193cdf`). v48 do
  kosza.

## E-124 · 2026-12-12 · Oficjalne wydania w GitHub Releases (D-17)

- **Polecenie właściciela:** na wzór `szybkoiwyraznie-rgb/mtgcrawler` — każde
  scalenie PR do `main` albo ręczne uruchomienie w Actions tworzy nowe
  wydanie tłumaczenia i Czytanek; opis ma podkreślać, że tłumaczenie trwa,
  że robi je wyspecjalizowany Tłumacz wspierany tłumaczeniem AI i że
  tłumaczymy z koreańskiego, nie z angielskiego.
- **Wzór:** `mtgcrawler/.github/workflows/release.yml` (build → artefakt →
  publish: checkout przed download-artifact, `sha256sum --check`, szkic,
  upload `--clobber`, `--latest` tylko gdy `main` = `GITHUB_SHA`).
- **Zmiana:** `tools/build_release.py` (paczka `build_lang_pack`, Czytanki PL
  `build_czytanki.py --zip`, `PL_COVERAGE.json`, `RELEASE_NOTES.md` z szablonu
  `docs/release/NOTATKI_WYDANIA.md`, `SHA256SUMS.txt`; `--sprawdz-czytanki`,
  `--poprzedni` = lista commitów od poprzedniego wydania);
  `.github/workflows/release.yml` (push/PR do `main`, `workflow_dispatch`; PR
  tylko buduje); `BuildSummary` liczy też liście fabuły (`StoryData/`) i
  przekład Tłumacza w fabule. Testy `tests/test_build_release.py` (10:
  szablon, wymagania właściciela w notatkach, liczby, kolejność checkout →
  artefakt, warunek publikacji, „Latest”).
- **Próba lokalna** (`6d582ed`, `--version 0-test`): 22 s; paczka `7 675 477`
  B, SHA-256 `0597f7f7…b096` (identyczna z v52 — budowa deterministyczna),
  Czytanki 112 MD, `3 103 757` B, SHA-256 `53a1d108…193cdf` (identyczne z
  v49), `czytanki/` bez różnic wobec Gita. Pokrycie: `153 234 / 195 187` =
  `78,51%` po polsku (liście z przekładem Tłumacza `73 985` = `37,90%`, AI
  `79 249` = `40,60%`, EN `41 953`); fabuła `44 143 / 87 976` = `50,18%` w
  przekładzie Tłumacza. Testy 130/130.
- **Ograniczenie:** publikacja działa dopiero na `main` — pierwsze wydanie
  powstanie po scaleniu PR #4; na PR przebieg tylko buduje i zapisuje artefakt.

## E-125 · 2026-12-12 · Audyt po pierwszym wydaniu: zwrotka `K25`

- **Polecenie właściciela:** na początku sesji przeczytać dokumentację i
  zrobić audyt poprzedniego PR — bez plików z Dysku, bez nieproszonych zmian.
- **Sprawdzone bez zmian w repo:** wydanie `pl-build-2-c364e53f` (przebieg
  *Wydanie* `48960635807`, *Kontrole* `48960635826` — zielone); przebudowa
  lokalna `build_release.py --version 0-audyt` odtworzyła **oba ZIP-y bajt w
  bajt** (SHA-256 `0597f7f7…b096` i `53a1d108…193cdf`), a
  `rebuild_store.py --write` odtworzył `tlumaczenie/` bez różnic. Plik z Dysku
  `LC_3_22f.md` to wydruk obecnych Czytanek (Canto III + Notatki Dantego +
  plik ID Heathcliffa) — bez zmian; ZIP Czytanek v49 = `czytanki/` w Gicie.
- **Audyt magazynu** (`tlumaczenie/`, 1 975 plików, 130 840 adresów):
  0 adresów spoza `index/`, 0 pustych `PL:`, 0 znaków hangul w PL, 0
  nieaktualnych `kr_sha256`, 0 rozjazdów znaczników warunków między KR i PL
  (poza jednym nieszkodliwym `EndSkill` w `Skills_Ego_Personality-12`
  2121011), 20 826 wpisów Tłumacza i 74 089 AI w plikach magazynu.
  Wpisy AI równe EN (835) i Tłumacza równe EN (1 409) to nazwy własne i
  tabele techniczne — nie defekty.
- **Domknięta kwestia liczby adresów:** `index/localize/kr` ma **`195 196`**
  niepustych, tłumaczalnych liści (po odjęciu pól technicznych
  `NON_TRANSLATABLE_FIELDS`), a magazyn **`130 840` wpisów w `1 975`
  plikach** (1 019 z nich leży w podkatalogach, np. `StoryData/`,
  `PersonalityVoiceDlg/`, `BattleAnnouncerDlg/`). Różnica `64 356` to
  **`41 093`** liści w `517` plikach, których Tłumacz jeszcze nie
  dostarczył (m.in. 442 pliki `StoryData/` bez zwrotki) oraz **`23 266`**
  liści bez wpisu w plikach już dostarczonych — w praktyce `title`/`teller`/
  `place` dialogów (nagłówek mówcy jest częścią linii `[Dialog — …]`, a nie
  osobnym wpisem) i znaczniki `표시용`/`어시스트 이름`. Wcześniejsze „76 754”
  brało się z pominięcia plików w podkatalogach. Liczby pokrycia w wydaniu
  (`153 234 / 195 187`) liczą się z tych samych liści — spójne.
- **Defekty potwierdzone wobec KR/EN** (hejlistyka wskazała 141 „zgubionych”
  tagów `[Burst]` i 58 form „Załamanie…” — po sprawdzeniu KR okazało się, że
  tagi są zgodne z KR, a „Załamany/-a” to forma Tłumacza dla 굴절된, więc
  **nie ruszane**): 26 adresów AI ze starą formą terminu, którego reguły
  `K05`/`K06`/`K16`–`K18` nie objęły:
  1. 흐트러짐 Stagger → Przełamanie — `OSZOŁOMIENIE` w `BattleUIText.break`,
     `LimtochessUI`, `EGOgift_MirrorDungeon_7` 9231; „oszołomieni sojusznicy”
     (EGOgift 9077); „Oszłamia”/„oszołomiasz” (Nakaz Index, `Bufs`/`BattleKeywords`
     `IndexPrescriptStudent_2`/`IndexPrescriptEnemy_2`); „priorytet: oszołomieni
     wrogowie” 852711. Przyczyna: wzorce `STAGGER` wymagały końcówki fleksyjnej
     (rzeczownik i mianownik l. mn. bez końcówki nie łapały się), a `Oszłamia`
     wchodziło tylko przez regułę EN.
  2. 우울 Gloom → Przygnębienie — „obrażenia Posępności” w
     `Passives_Enemy-schema` 600104/600201 (reguła `gloom` nie miała formy po
     „obrażenia”).
  3. 인격 Identity → Tożsamość — „Osobowości <La Manchaland>” w
     `Bufs`/`BattleKeywords` `ParadeConcentration` (reguła `tozsamosc` nie miała
     formy po „<…> 소속”).
  4. 수감자 Sinner → Grzesznik — „bazowymi Skazańcami” w
     `UI_Mission_NewReturnUserEvent` 103005002 (기본 인격 = bazowe Tożsamości).
  5. 브랜드 매니저 Brand Manager → **Menedżer marki** — forma Tłumacza z
     `Personalities` 10315 („Haute Couture::\nLe Noir\nMenedżer marki”, 4×),
     a AI miało „Menedżerka Marki” (6×) i „Menedżer marki” (2×). Ujednolicone
     do formy Tłumacza (`GachaTitle` 299, `IAPProduct-a1c10` 508/509,
     `BattleResultHint-a1c10p2`, `NoirNailDonQuixote`, `Personality_Get_Condition`
     10315 obie, `UI_Mission_MirrorDungeon8Event` 201003043,
     `Skills_Abnormality-a1c10p1` 148303 `flavor`).
  6. 죄인의 방 Chamber of the Condemned → **Komnata Potępionych** (4 adresy
     `DungeonNode1-8` 10812/10813/10820/10821): AI miało „Komnata Skazańca”,
     ale 죄인 w tytule etapu to „potępiony” (EN Condemned), nie 수감자
     (Grzesznik); „Skazaniec” jest formą wycofaną (SŁOWNIK §1).
- **Zmiana:** tabela `paczki_ai/K25_reszty_po_regulach.tsv` (reguły z zakresem
  KR), zwrotka `zwrotki/ai/K25_reszty_po_regulach/` (12 plików, 23 elementy,
  26 adresów) → `tools/import_zwrotki.py --ai` → `rebuild_store.py --check`
  zgodny bajt w bajt. Reguły `STAGGER` w `tools/korekta_ai.py` uzupełnione
  o rzeczownik (także wersaliki), mianownik l. mn. i 2./3. os. czasownika;
  testy `tests/test_korekta_ai.py` +3 (formy rzeczownikowe, `기절`/흐트러진
  마음 nietknięte, tabela `K25`).
- **Wynik:** 0 wpisów AI z „OSZOŁOMIENIE/Oszołomienie/oszołomieni/Oszłamia/
  oszołomiasz” poza świadomym `BattleKeywords.Stun` (KR 기절 = Ogłuszenie),
  0 „obrażenia Posępności”, 0 „Osobowości” w znaczeniu Identity, 0 „Skazańc”
  w tekstach AI, 0 „Menedżerka Marki”; Czytanki przebudowane (2 pliki: Canto
  VIII — „Komnata Potępionych”, wydarzenia — „obrażenia Przygnębienia”).
  Testy 133/133, `check_repository.py` OK, `rebuild_store.py --check` OK.
- **Ograniczenie:** wpisy pozostają `origin: ai` — każdy zastąpi zwrotka
  Tłumacza; wersji gry i pakietu nie zmieniono (wersja pozostaje
  `27283367`), więc patch v52 dalej pasuje do builda.

- **Sprostowanie (E-135):** „0 znaków hangul w PL” dotyczy treści przekładu.
  W magazynie jest 5 wpisów z hangul w tokenach: 2 komentarze techniczne
  `//효과연출1` / `//효과연출2` (`3D309I2`) i 3 znaczniki ruby
  `<ruby=천퇴성>` / `<ruby=천구성>` (`S830B`, `S833A`) — do zachowania w tekście.

## E-126 · 2026-12-12 · Plik E.G.O: pasywki kart, wersja inscenizacyjna i wymiana umiejętności (pytanie właściciela o dane E.G.O)

- **Pytanie właściciela:** czy dane kart E.G.O niosą fabułę / dialogi / opisy
  nietechniczne, czy statystyki różnią się między zwykłym użyciem a
  Przeciążeniem (Stabilne/Niestabilne), i co znaczą sekcje Czytanek
  **Przebudzenie / Erozja / Wariant**.
- **Odpowiedź (dane gry, bez zmian w plikach):** karta E.G.O to rekord
  techniczny — `Egos`/`Egos-a1c9p3` mają tylko `id`, `name`, `desc`
  (podtytuł „… 기본/전용/연출 전용 EGO 장비”, 123 rekordy, 0 innych pól), brak
  sekcji fabularnej (w `Localize` nie ma ciągu „E.G.O 스토리”, `StoryTheaterMain`
  to fabuła główna); jedyne teksty literackie w domenie E.G.O to pola `flavor`
  dwóch pasywek (2021111 Faust, 2051011 Meursault). **Przeciążenie nie ma
  własnych statystyk:** w `StaticData` nie ma ani `오버클록` (koreański termin to
  zapożyczenie, nie 과부하), ani `overclock`; tutorial (`TutorialDesc0-4`,
  `TutorialMainUIText`) mówi, że Przeciążenie wymusza umiejętność Erozji za
  1,5× zasobów i PP, a Stabilne/Niestabilne różnią się tylko rozróżnianiem
  sojuszników i ujemnymi zasobami — efekt i wartości są te same co w Erozji.
  Różnica Przebudzenie vs Erozja jest natomiast realna (dwie umiejętności, np.
  Yi Sang 14 → 15 mocy bazowej, 1 → 3 monety).
- **Defekty znalezione przy tej okazji:**
  1. **Sekcje `#### Pasywka` nie powstawały** — `build_ego.py` szukał pasywki
     pod id karty (`Passive_Ego['20101']`), a `Passive_Ego` kluczuje pasywki
     7-cyfrowym id (`2010111`); karta wskazuje je polem `awakeningPassiveList`.
     W 12 plikach `czytanki/plik_EGO_PL` było **0** nagłówków „Pasywka”, choć
     dane mają 129 pasywek dla 123 kart (7 kart ma dwie: podstawową i
     rozszerzoną z polem `summary`). Nie powstawały też `*Wymagania: …*`.
  2. **Etykieta „Wariant” mieszała dwie rzeczy.** Skill `…12` to `EGO_AWAKEN`,
     ale (a) na kartach z `additionalList` (21209, 20211, 20608) jest **drugą
     umiejętnością bojową** o własnych liczbach, (b) na pięciu kartach
     „연출 전용” (`Egos-a1c9p3`: 201011, 203011, 205011, 206011, 211011) jest
     **wersją inscenizacyjną** — te karty mają `awakeningSkillId` wskazujący na
     `…12` karty bazowej, nie mają progu Erozji i nie są drugą pozycją katalogu.
     Dokumentacja (`CZYTANKI.md`) nazywała to „sezonowymi wariantami danych”.
- **Zmiana:** `tools/build_ego.py` — sekcja pasywki z `awakeningPassiveList`
  (nazwa, `*Wymagania: …*` z `requireIDList` skilla Przebudzenia, `desc`,
  `flavor` kursywą, `summary` jako `*Skrót: …*` przy dwóch pasywkach karty);
  nowe etykiety **Wariant inscenizacyjny** i **Wymiana umiejętności** z
  adnotacją pod tą drugą („Wersja inscenizacyjna z karty «…»…”); dobór skilli
  karty przez `id // 100` zamiast dopasowania prefiksu (prefiks `20101` łapał
  też skille karty `201011`); dwa wiersze w „Zakresie i zasadach odczytu”
  (Przeciążenie = Erozja za 1,5×; co znaczą oba warianty). Testy
  `tests/test_build_ego.py` **+4** (pasywki z listy karty, etykieta wymiany,
  wersja inscenizacyjna pod kartą bazową, brak przecieku skilli między kartami).
- **Wynik:** Czytanki PL przebudowane (12 plików): sekcje `Pasywka` **129**,
  `Przebudzenie` 117, `Erozja` 105, `Wariant inscenizacyjny` 5, `Wymiana
  umiejętności` 3, katalog 118 kart (5 kart scenicznych zostaje przy kartach
  bazowych jako adnotacja, nie jako osobne wpisy). Testy 137/137,
  `check_repository.py` OK.
- **Wydanie:** Czytanki PL **v50** — `dist/LCB_Czytanki_PL_2026-12-12_v50.zip`,
  `3 118 476` B, SHA-256 `94d5d86e…26ca`, 112 plików MD w 6 seriach (wobec v49
  zmienia się tylko seria `plik_EGO_PL`); ZIP na Dysku w folderze kanału jako
  `LCB_Czytanki_PL_2026-12-12_v50.zip`.
- **Ograniczenie:** wersji gry (`27283367`) i patcha (v52) nie zmieniono —
  zmiana dotyczy wyłącznie Czytanek.

- **Sprostowanie (E-135):** liczba „129” to sekcje **w danych** (123 karty
  `Egos` + `Egos-a1c9p3`). W plikach Czytanek powstaje **124 nagłówki
  `#### Pasywka:` dla 118 kart katalogu** (110 po jednej, 7 po dwie, 1 bez
  pasywki) — 5 kart scenicznych dzieli pasywki z kartami bazowymi.

## E-127 · 2026-12-12 · Plik E.G.O: kwestie bojowe pod kartą, z przypisaniem do Grzesznika (korekta właściciela po E-126)

- **Pytanie właściciela:** kwestie E.G.O mają stać **przy karcie** („że dany
  Grzesznik mówi to i to”), a nie w jednym bloku na końcu pliku — poprzednia
  wersja (zbiorcza sekcja `## Kwestie E.G.O`) została odrzucona.
- **Dane:** `EGOVoiceDig/Voice_EGO_<Grzesznik>_<1..12>.json` + `Common_998.json`
  + `Enemy_999.json`; 14 plików, 389 wierszy KR / 388 EN. Id wiersza to
  `battle_<sytuacja>_<karta>_<wariant>` (sytuacje: `awaken` 184, `erosion` 144,
  `upgrade` 2, `overdrive` 3, rzadkie `entry`/`sacrifice`/`order`/`ak`/`selection`).
- **Przyczyna błędu pierwszej wersji:** parser brał liczbę **po** id karty za id
  karty (`battle_awaken_20101_1` → 201011), więc prawie każda linia trafiała
  poza katalog kart i spadała do sekcji zbiorczej. Id karty to stała szerokość
  **5–6 cyfr**, a wszystko po niej (`_1`, `_1-1`, `_3-01`) to wariant kwestii —
  jedno wyrażenie `^battle_([a-z]+?)_(\d{5,6})(?:[-_].*)?$`.
- **Zmiana:** `tools/build_ego.py` — `self.voices[grzesznik] = [(karta, sytuacja,
  wiersz)]`; blok `*Kwestie bojowe tej karty:*` z etykietami **Aktywacja E.G.O** /
  **Erozja E.G.O** / **Wyzwolenie E.G.O** / **E.G.O w szale**, wstawiany pod
  nazwą i podtytułem karty (przed Przebudzeniem); scalanie identycznego tekstu
  pod dwoma wariantami („…_1” i „…_1-1”); karty 6-cyfrowe (`Egos-a1c9p3`)
  dziedziczą kartę bazową, więc ich kwestia liczy się raz; wiersze
  `Voice_EGO_Common_998` przypisane po id karty do Grzesznika-właściciela
  (`203011` → Don Quixote) zamiast do osobnika 998; wiersze 999 bez id karty
  (wrogowie/anomalie) w sekcji „Kwestie E.G.O bez przypisania do karty” —
  nic nie jest gubione. Poprawka parsowania nazw tabel (`EN_EGOVoiceDig/…`) —
  bez niej blok nie powstawał w testach. Testy `tests/test_build_ego.py` **+1**
  (blok pod właściwą kartą, wariant nie mylony z kartą, linia karty scenicznej
  dokładnie raz, brak sekcji zbiorczej).
- **Wynik:** 12 plików PL — **118 bloków / 321 linii** (aktywacja 180, Erozja
  136, szał 3, wyzwolenie 2), 0 kart bez bloku, 0 tekstów z etykietą zapasową;
  EN buduje się identycznie. Kwestie PL pochodzą z przekładu Tłumacza
  (`dataList[id=battle_…].dlg`); wpisów Tłumacza nie ruszano.
- **Wydanie:** Czytanki PL **v51** (przebudowana seria `plik_EGO_PL`).
- **Ograniczenie:** wersji gry ani patcha nie zmieniono — zmiana dotyczy
  wyłącznie Czytanek.

- **Sprostowanie (E-135):** zdanie „nic nie jest gubione” było nieprawdziwe —
  sekcja `## Kwestie E.G.O bez przypisania do karty` nie powstawała nigdy
  (`voice_extra` kluczowane 998/999, a blok wołany tylko dla Grzeszników 1–12),
  więc z 389 wierszy `EGOVoiceDig` poza Czytankami zostawało 56. Właściciel
  zdecydował (D-20): kwestie bez przypisania do karty **mają nie pojawiać się
  w Czytankach wcale** — martwy kod usunięty w E-135, opis poprawiony.

## E-128 · 2026-12-12 · Nazwa wydarzenia w przydziale ID/E.G.O po Tłumaczu (pytanie właściciela o „[S.E.A]”) — Czytanki v52

- **Pytanie właściciela:** czy wydarzenia w nawiasie (`Season 2: Reminiscence
  [S.E.A]`, `[Special Attendance Check Event]`) nie mają polskich nazw
  Tłumacza (`M.O.R.Z.E.` itp.).
- **Ustalenie:** w grze nazwy sezonów (`SeasonTitle`) są po angielsku także po
  polsku (`REMINISCENCE`, `BON VOYAGE`…), więc `Season 2: Reminiscence` jest
  poprawne. Ale **nazwy wydarzeń** brałem z angielskich ogłoszeń
  (`wiedza/wydarzenia_event.json`, E-122), a Tłumacz ma je po polsku w
  `StageChapterText` (pole `chaptertitle` rozdziałów Intervallo; wpisy własne,
  bez `origin: ai`): `S.E.A` → **M.O.R.Z.E.**, `Miracle in District 20` →
  **Cud w Dystrykcie 20**, `Yield My Flesh to Claim Their Bones` → **Poświęcić
  ciało, by zmiażdżyć kości**, `Timekilling Time` → **Czas zabijania czasu**,
  `Murder on the WARP Express` → **Morderstwo w Warp Expressie**, `LCB Regular
  Check-Up` → **Okresowe badania LCB**, `Nocturnal Sweeping` → **Nocne
  zamiatanie**, `Spring Cultivation` → **Wiosenne szlify**, `Twining Threads` →
  **Splatanie nici**, `Mnestic Experience` → **Pamięć doświadczeń**; `Hell’s
  Chicken` Tłumacz zostawia po angielsku.
- **Decyzja właściciela (D-18):** nazwy Tłumacza; powtórki (BokGak) bez
  wyróżnika; Special Attendance Check Event z nazwą AI „Specjalne wydarzenie
  listy obecności” (wpis `origin: ai`; Tłumacz go jeszcze nie potwierdził).
- **Zmiana:** `build_profiles.event_titles(texts, lang, path)` — tabela EN daje
  powiązanie wydarzenia z rozdziałem (`StageChapterText`), język czytanki jego
  tytuł; `season_label(..., event_labels)` podstawia etykietę; `Library`
  (profile i E.G.O) przekazuje `lang=texts.lang`. `wiedza/wydarzenia_event.json`:
  pole `nazwa_pl` + źródło przy wydarzeniu bez rozdziału. Test
  `test_event_titles_follow_the_translator` (tytuł z rozdziału, powtórka = ten
  sam tytuł, `nazwa_pl` tylko w PL).
- **Wynik:** 46 jednostek (31 Tożsamości, 15 E.G.O) w 23 plikach PL; 0
  pozostałych angielskich nazw wydarzeń; etykiety `Season 2: Reminiscence
  [M.O.R.Z.E.]`, `Season 3: Bon Voyage [Poświęcić ciało, by zmiażdżyć kości]`,
  `Season 5: Oblivion [Okresowe badania LCB]`… Wersje EN/KR bez zmian (EN
  dostaje tytuł z tabeli EN, więc czyta się jak dotąd). Wpisy Tłumacza
  nietknięte; testy 139/139.
- **Wydanie:** Czytanki PL **v52** — `dist/LCB_Czytanki_PL_2026-12-12_v52.zip`,
  112 plików MD, `3 120 608` B, SHA-256 `3391a52e…6cead`; ZIP na Dysku w
  folderze kanału. Wersji gry (`27283367`) i patcha nie zmieniono.

## E-129 · 2026-12-12 · Nazwy wydarzeń w zapisie tytułowym (uwaga właściciela) — Czytanki v53

- **Uwaga właściciela:** nazwy wydarzeń mają być wielkimi literami —
  `Season 2: Reminiscence [Specjalne Wydarzenie Listy Obecności]`.
- **Zmiana:** `build_profiles.title_case()` — wielka litera na początku każdego
  słowa, mała na spójnikach i przyimkach PL/EN (`w`, `by`, `z`, `na`, `on`,
  `the`, `of`, `and`…), jak na banerach Limbus Pass; zmieniana jest tylko
  pierwsza litera wyrazu, więc wersaliki i skróty zostają. Reguła działa na
  etykietę wydarzenia, nie na tytuł rozdziału w magazynie przebrań — wpisy
  Tłumacza bez zmian.
- **Wynik (PL):** `[M.O.R.Z.E.]`, `[Czas Zabijania Czasu]`, `[Poświęcić Ciało,
  by Zmiażdżyć Kości]`, `[Morderstwo w Warp Expressie]`, `[Nocne Zamiatanie]`,
  `[Wiosenne Szlify]`, `[Splatanie Nici]`, `[Pamięć Doświadczeń]`, `[Cud w
  Dystrykcie 20]`, `[Okresowe Badania LCB]`, `[Specjalne Wydarzenie Listy
  Obecności]`, `[Hell’s Chicken]`; EN bez zmian (nazwy już w tym zapisie).
- **Testy:** `test_title_case_of_event_names` (10 przypadków: spójniki,
  wersaliki, skróty z kropkami, myślnik w `Check-Up`); zaktualizowane asercje
  `test_event_titles_follow_the_translator`; 140/140.
- **Wydanie:** Czytanki PL **v53** — `dist/LCB_Czytanki_PL_2026-12-12_v53.zip`
  (112 plików MD, `3 120 650` B, SHA-256 `78cf9183…5791`), ZIP na Dysku
  w folderze kanału. Wersji gry i patcha bez zmian.

## E-130 · 2026-12-12 · Typ karty E.G.O w plikach `ego_*` — Czytanki v54

- **Uwaga właściciela:** w Czytankach `ego_*` brakuje typu danej karty
  (ZAYIN, TETH, HE, WAW, ALEPH).
- **Zmiana:** wiersz pod tytułem karty zaczyna się od typu — pola `egoType`
  tabeli `StaticData` `ego`, zapisane grą (wersalikami, jak w Notatkach Dantego
  i dialogach o klasyfikacji), obok przydziału na tej samej linii, po „·”:
  `ZAYIN · Standard`, `WAW · Season 4: Clear All Cathy [Czas Zabijania Czasu]`.
  Katalog E.G.O bez zmian (pytał tylko o sekcję karty — decyzja właściciela).
- **Zakres:** 118 kart w 12 plikach `czytanki/plik_EGO_PL` — ZAYIN 22, TETH 34,
  HE 41, WAW 20; jedna karta bez typu: `20811` „Łzy Skażonej Krwi” nie ma
  wiersza w tabeli `ego` (lustro StaticData starsze niż karta) → `— · —`,
  jak przydział; dane gry typu nie zawierają, więc nie zgadujemy (ALEPH w
  grze nie ma na żadnej karcie E.G.O).
- **Testy:** `test_card_type_sits_on_the_line_under_the_title` (typ, przydział,
  fallback „—” dla karty spoza lustra); 141/141.
- **Wydanie:** Czytanki PL **v54** — `dist/LCB_Czytanki_PL_2026-12-12_v54.zip`
  (112 plików MD, `3 121 707` B, SHA-256 `76db905d…eeae1`), ZIP na Dysku
  w folderze kanału. Wersji gry i patcha bez zmian.

## E-131 · 2026-12-12 · Tagi kart E.G.O i Tożsamości w wierszu pod tytułem — Czytanki v55

- **Prośba właściciela:** w plikach `ego_*` brakuje haseł kart E.G.O
  (Płomień Czwartej Zapałki → „Spalona Dziewczynka”, Gwóźdź Klątwy →
  „Obolały Miś”, Dożywotni Gulasz → „Bazylizupa”), a w `identity_*` tagi mają
  stać przy sezonie, nie w tabeli.
- **E.G.O:** tag = `abName` skillów karty — nazwa anomalii-źródła z danych gry
  (`Skills_Ego*`), tuż po typie: `TETH · Spalona Dziewczynka · Season 1:
  Orientation`, `TETH · Obolały Miś · Standard`. Karty podstawowe mają
  w `abName` nazwę Grzesznika — to nie jest tag, więc linia zostaje
  `ZAYIN · Standard`. Wynik: 106 kart z tagiem, 12 podstawowych bez.
  Uwaga: polskie `abName` pochodzą z tłumaczenia AI (`origin: ai` w
  `tlumaczenie/pliki/Skills_Ego*`) — do przeglądu przez Tłumacza.
- **Identity:** tagi (`unitKeywordList` + `associationList`, E-117) przeniesione
  do wiersza pod tytułem, po przydziale — `Standard · Limbus Company, LCB`,
  `Standard · Fikserzy, Stowarzyszenie Seven`; usunięte z wiersza „Tagi”
  tabeli parametrów i z kolumny „Katalogu Identity” (kolumny: Rzadkość,
  Identity, Sezon, Grzech wyróżniony, Słowa kluczowe). 197 profili.
- **Testy:** `test_profile` (wiersz pod tytułem z tagami, brak `| Tagi |`,
  nagłówek katalogu bez kolumny), `test_card_type_sits_on_the_line_under_the_title`
  (tag `Synthetic Teddy` przy typie; karta podstawowa bez tagu); 141/141.
- **Wydanie:** Czytanki PL **v55** — `dist/LCB_Czytanki_PL_2026-12-12_v55.zip`
  (112 plików MD, `3 120 565` B, SHA-256 `505b718b…1829`), ZIP na Dysku
  w folderze kanału. Wersji gry i patcha bez zmian.

## E-132 · 2026-12-17 · Aktualizacja gry do buildu Steam `27436545`: import `index/`, Magazyn ze zwrotek i pakiet przyrostowy dla Tłumacza

- **Rodzaj dowodu:** **fakt ze źródła** (ZIP-a właściciela) + audyt na
  żywym patchu. Wejście: `LCB_DANE_20261217_102744_b7e9a2.zip`
  (`19 462 993` B, SHA-256 `e6d81a23…4704`), build Steam **`27436545`**
  (patch 2026-12-17); StaticData bez zmian (OpenLethe `281f0bf9`).
- **Walidacja i inspekcja:** `validate_collector_return.py` → `passed`,
  0 problemów, 7427 plików (Localize 7425: `kr` 2485 / `en` 2442 / `jp` 2498);
  `inspect_localize.py` → `local/inspekcja/LCB_DANE_20261217_102744_b7e9a2.json`
  (2504 pliki logiczne, 999 scen `en`).
- **Audyt (`tools/audit_update.py --old-rev HEAD --new <zip> --delta-scope items`,
  `build/audyt_27436545.json`, `27283367` → `27436545`):** lokalizacja `kr`
  +3 pliki (liście +241 / −12 / 14 zmienionych), `en` +3 (+241 / −7 / 21);
  impakt: `StoryData/S633B.json` + 20 plików widoków, 261 adresów liści.
  Zachowane tłumaczenia **130 907** (ludzkie 56 752 / AI 74 155); nieaktualne
  (zmieniony tekst źródłowy): **1 ludzki + 13 AI**; osierocone (adresy
  usunięte z gry): **12**.
- **Import (`tools/import_data.py --localize <zip>`):** `index/` na buildzie
  `27436545` — `kr` 2485 plików / 25 223 592 B, `en` 2442 / 26 135 979 B;
  101 plików zmodyfikowanych/dodanych.
- **Magazyn (`zwrotki/REJESTR.json` + `tools/rebuild_store.py`, wzorzec E-120):**
  wpisy **B02** i **B05** oznaczone `starszy_pakiet: true` (B02: zmiana hanja
  w `Skills_Assist` `40000103`; B05: 10 studyjnych statusów Sinclaira,
  `notice_max`, `148504`, `9102603` + 12 osieroconych `limtochess_egogrowth_*`
  i `Personalities 40401`), potem `--write` i `--check` → **bajt w bajt**
  (exit 0). Magazyn: −16 adresów (4 nieaktualne + 12 osieroconych),
  10 nieaktualnych podmienionych na wcześniejszy przekład zgodny ze źródłem
  gry, 7 odświeżonych `en_sha256`; wpisy Tłumacza nietknięte (LC_PL*);
  fabuła bez tłumaczenia (D-13, O-08). Ręczna edycja `tlumaczenie/` zabroniona.
- **Indeks fabuły:** `tools/story_index.py` → `wiedza/indeks_fabuly.json`
  (36 rozdziałów, 807 scen, 188 historii Identity, 11 nieprzypisanych z 1005).
- **Pakiet przyrostowy dla Tłumacza:** `dist/pakiet_przyrostowy_27283367_do_27436545.zip`
  (`42 099` B, SHA-256 `6789b543…606c`, zakres `items`): 1 sceny `.md`,
  11 widoków `.md`, 33 pozycje PL wypełnione, 167 pustych, 0 nieindeksowanych
  nowych scen; przekazany na Dysk właściciela (folder kanału).
- **Czytanki:** przebudowane z nowych danych (`tools/build_czytanki.py` —
  bramka `--sprawdz-czytanki` w wydaniu wykryła rozjazd), wydanie **v56** —
  `dist/LCB_Czytanki_PL_2026-12-17_v56.zip` (112 plików MD, `3 120 703` B,
  SHA-256 `85939c85…be77`): opis pasywy „Gdy wsłucham się w siebie…” wraca do
  fallbacku EN (źródło zmienione w patchu, przekład nieaktualny — adres
  `Passives_Enemy-cultivation 9102603` jest w pakiecie przyrostowym do
  przetłumaczenia), spis META Notatek Dantego 279 → 283 i nowe hasła zestawu 15
  (Le Kaki, Le Néant, Le Noir, Le Rouge); seria EN/KR bez zmian.
  Paczka do gry (v52, build `27283367`) bez zmian — nowa dopiero po zwrotce
  Tłumacza (D-13).
- **Testy:** `run_tests.py` 141/141, `check_repository.py` OK (10 796 wpisów
  indeksu); CI: „Kontrole repozytorium” zielone, „Wydanie” buduje się
  (`--sprawdz-czytanki` po przebudowie).

- **Dopisek (E-135):** „130 907” to stan po imporcie nowego buildu, a E-133
  podaje „130 917” jako stan magazynu przed zwrotką `LC_PL10` — różnicę `10`
  stanowią przekłady odtworzone z wcześniejszej zwrotki (te same, które ten
  wpis opisuje jako „10 nieaktualnych podmienionych na wcześniejszy przekład
  zgodny ze źródłem gry”). Obie liczby są poprawne, dotyczą różnych momentów.

## E-133 · 2026-12-17 · Zwrotka Tłumacza LC_PL10 — Magazyn, patch v53 i Czytanki v57

- **Rodzaj dowodu:** **fakt na rzeczywistej zwrotce Tłumacza** + testy
  syntetyczne (141/141). Wejście: `LC_PL10.zip` z Dysku (10 889 758 B,
  SHA-256 `6eab2639…cb20`; 122 pliki `PL/sceny` + `PL/widoki`).
- **Zakres zwrotki:** w repozytorium **57 plików** — 15 nowych scen fabuły
  (Canto VII „The Dream-Ending” b–c, opowiadanie Walpurgisnacht 5, Intervallo V
  „LCB Regular Check-Up” i „Nocturnal Sweeping”, Canto VIII „The Surrendered
  Witnessing” a–d, opowiadanie Walpurgisnacht 6, Intervallo VI „Spring
  Cultivation” a–b, 8.5 Ex „Pilgrimage of Compassion” a–b, Canto IX „The
  Unsevering” a) i 42 zmienionych (Canto VII a, historie wszystkich 12
  Grzeszników, mówcy i miejsca, widoki Tożsamości, jednostki wsparcia,
  wydarzenia Anomalii, komentatorzy bitwy, Notatki Dantego i teatr,
  rozdziały/etapy/zdolności Dantego, mówcy RPG i Anomalii); 65 plików
  identycznych ze zwrotkami LC_PL1…LC_PL9 — pominięte.
- **Rejestr:** wpis `LC_PL10` (`"pochodzenie": "tlumacz"`, `"starszy_pakiet":
  true` — jak LC_PL1…LC_PL9 po aktualizacji gry, WORKFLOW). Bez flagi import
  odrzucał **40 elementów**: 28 ze zmienionym KR (głównie hanja dopisane przez
  grę w nazwach umiejętności i pasywek Tożsamości), 11 ze zmienioną linią EN,
  1 ze zmienionym KR sceny (E812B).
- **Import (`rebuild_store --write`, potem `--check` bajt w bajt):** 57 plików,
  56 794 elementy — przetłumaczonych 36 761 + 6 585 odziedziczonych powtórzeń,
  bez przekładu 11 149, **zaktualizowanych 43 204 adresy**, 1 272 pozycje
  słownika scen, **1 149 adresów AI zastąpionych przekładem Tłumacza**.
  28 ostrzeżeń: 23 elementy pominięte z PL — 21 z nich to wyłącznie hanja
  (magazyn ma tekst Tłumacza + `[漢字]`, bez straty), 2 bez pokrycia
  w magazynie i do uzupełnienia z pakietu przyrostowego (`Skills_Assist`
  `40000103` — zmieniona tylko kolejność hanja w źródle; scena `E812B` el. 105 —
  gra zmieniła honorifik), 1 zmiana referencji EN (ES280A — PL przyjęty,
  zgodny ze świeżym źródłem), 3 ruby `<ruby=…>Chachihu/Meizhelan</ruby>`
  (hangul w znaczniku), 1 limit (tytuł Gregora 43/40 — jak w E-106).
- **Magazyn:** +266 nowych plików (17 379 adresów — głównie nowe sceny
  `StoryData/`), 130 zmodyfikowanych (+3 719 nowych adresów, 154 zmienionych,
  117 ai→tlumacz). MANIFEST: przetłumaczonych **130 917 → 152 015** (+21 098),
  Tłumacz **56 752 → 78 878** (+22 126), AI **74 165 → 73 137** (−1 028);
  `rebuild_store --check` zgodny bajt w bajt.
- **Paczka do gry:** `dist/LCB_PL_Polski_27436545_v53.zip` (`7 625 632` B,
  SHA-256 `0652f5be…94fc`): 2 443 pliki JSON, **176 224 / 195 421 = 90,18%**
  liści po polsku (Tłumacz 100 608, AI 75 616, EN 19 197; na tym buildzie
  przed zwrotką 153 223 = +23 001), fabuła Tłumacz 68 692 / 87 976,
  0 znaczników diagnostycznych; na Dysku w folderze kanału.
- **Czytanki:** przebudowane, wydanie **v57** —
  `dist/LCB_Czytanki_PL_2026-12-17_v57.zip` (112 plików MD, `3 051 672` B,
  SHA-256 `6f8f05d9…f077`): 46 plików — fabuła od Intervallo V (m.in. 21 scen
  Intervallo V wcześniej po angielsku), historie wszystkich 12 Grzeszników,
  pliki ID/E.G.O, deploymenty, spis META; na Dysku w folderze kanału.
- **Testy:** `run_tests.py` 141/141, `check_repository.py` OK (10 796 wpisów
  indeksu), `rebuild_store.py --check` bajt w bajt.

## E-134 · 2026-12-17 · Audyt po scaleniu PR #5 (E-125…E-133) — odtworzenie wydania i ustalenia

- **Rodzaj dowodu:** audyt na czystym klonie gałęzi z `main` = `d5a7506`
  (squash PR #5: baza `c364e53f`, głowa `a9a2ceb8`, 15 commitów, 668 plików,
  `+416 346 / −33 197`). Bez plików z Dysku i bez zmian w danych.
- **Odtworzenie (fakt, liczby z tego przebiegu):** `check_repository.py` OK
  (11 125 wpisów indeksu), `run_tests.py` **141/141**, `rebuild_store.py
  --check` **bajt w bajt** (43 zwrotki; `LC_PL10` 57 plików / 43 204 adresy /
  28 ostrzeżeń, `K25` 12 plików / 26 adresów). `build_lang.py` →
  `7 625 632` B, SHA-256 `0652f5be…94fc`, 2 443 pliki JSON,
  **`176 224 / 195 421` = `90,18%`** (Tłumacz 100 608 / AI 75 616),
  0 znaczników — **identyczne z patchem v53 i z assetem wydania**
  `pl-build-17-d5a75060`. `build_czytanki.py --jezyki pl` → **0 różnic**
  wobec Gita; ZIP `3 051 672` B, SHA-256 `6f8f05d9…f077` — **identyczny
  z Czytankami v57**. Magazyn: 2 241 plików, 78 878 Tłumacz + 73 137 AI =
  152 015, 0 pustych `PL:`, zgodny z `MANIFEST.json` (`steam_buildid`
  27436545). Wniosek: to, co publikuje `release.yml`, odtwarza się z
  repozytorium co do bajtu.
- **Ustalenia (nic nie zmieniono — czekają na polecenie właściciela):**
  1. **`tools/build_ego.py`: sekcja „Kwestie E.G.O bez przypisania do karty”
     nie powstaje.** `voice_extra` jest kluczowane numerami tabel (998/999),
     a `extra_voice_section()` woła się tylko dla Grzeszników 1–12, więc
     w 12 plikach `czytanki/plik_EGO_PL` jest **0** takich nagłówków, choć
     opisuje ją [CZYTANKI.md](CZYTANKI.md) i E-127 („nic nie jest gubione”).
     Z 389 wierszy KR `EGOVoiceDig` nie trafia do Czytanek **56**: 53 bez id
     karty (`Common_998` 4, `Enemy_999` 47, `Voice_EGO_Ishmael_8`
     `battle_special_1/2`) + 3 z kartą spoza Gry (`battle_entry_10001_*`);
     pozostałe 333 wiersze to 321 linii po scaleniu 12 powtórzeń
     („…_1” / „…_1-1”). Dotyczy wyłącznie Czytanek — paczka `Lang/` bez zmian.
  2. **`tools/build_profiles.py: title_case()` psuje token z wiodącym
     cudzysłowem/nawiasem.** `tail = token[len(head):]` liczy końcówkę
     z długości słowa po `lstrip`, więc `„Nocne` → `Nocnee`, `(Special` →
     `Speciall`, `"Hell's` → `Hell'ss` (znak ginie, ostatnia litera się
     dubluje). W obecnych danych **żaden** tytuł rozdziału (`kr` i `en`) nie
     zaczyna się takim znakiem, więc objaw jest utajony; test
     `test_title_case_of_event_names` pokrywa tylko zwykłe tytuły.
  3. **Dokumentacja nieaktualna wobec E-132/E-133:** `README.md` („Stan”:
     v52, `78,51%`, Czytanki v49 — a jest v53, `90,18%`, v57);
     `STATUS.md` „Magazyn przekładów” (`1 975` plików / `56 753` Tłumacza /
     `74 180` AI / `808`+`232` mówców, lista zwrotek bez `LC_PL10`) —
     sprzeczny z nagłówkiem tego samego pliku i z `MANIFEST.json`
     (2 241 / 78 878 / 73 137 / 1 272+111); `STATUS.md` o wydaniach
     („Pierwsze wydanie powstanie po scaleniu PR #4”) — wydania
     `pl-build-2-c364e53f` i `pl-build-17-d5a75060` (Latest) już są.
  4. **Drobne, do dopisania przy okazji:** `STATUS.md` „129 sekcji” pasywek
     to liczba z danych (123 karty `Egos` + `Egos-a1c9p3`), a w plikach PL
     wychodzi 124 nagłówki `#### Pasywka:` dla 118 kart katalogu (5 kart
     scenicznych zwiniętych pod karty bazowe) — dwie liczby z różnych
     poziomów; E-125 „0 hangul” — w magazynie jest 5 wpisów z hangul
     w tokenach (2 `//효과연출…` z komentarzy KR, 3 `<ruby=천퇴성>` /
     `<ruby=천구성>`), czyli 0 w samej treści przekładu; E-132 „130 907”
     i E-133 „130 917” to dwa różne momenty (po imporcie vs przed zwrotką
     `LC_PL10`, po odtworzeniu 10 przekładów) — brak zdania, które je wiąże.
- **Ograniczenia:** brak testu w grze (patch v53 czeka na właściciela),
  brak danych spoza `index/`; audyt nie sięgał na Dysk.

## E-135 · 2026-12-17 · Poprawki po audycie E-134 (decyzje właściciela: D-20, tytuły, README, STATUS)

- **Polecenie właściciela:** sekcja „Kwestie E.G.O bez przypisania do karty”
  niepotrzebna — każda kwestia ma być przypisana do karty, a nieprzypisanej nie
  ma być w Czytankach wcale; naprawić `title_case()`, poprawić README
  i dokumentację, domknąć drobiazgi z audytu.
- **Kod — `tools/build_ego.py` (D-20):** usunięte `self.voice_extra`
  i `extra_voice_section()` wraz z wywołaniem; wiersz `EGOVoiceDig` bez id
  karty jest pomijany (53 wiersze: `Common_998` 4, `Enemy_999` 47, w tym
  `battle_special_1/2` Ishmaela), a wiersz z tabeli 998/999 liczy się tylko
  wtedy, gdy id niesie kartę Grzesznika (1–12; `201011` → `20101`) — inaczej
  też jest pomijany (3 wiersze `battle_entry_10001_*`). Kwestie przypisane
  zostają bez zmian: 321 linii w 118 kartach, scalanie wariantów („…_1” /
  „…_1-1”) bez zmian.
- **Kod — `tools/build_profiles.title_case()` (E-129):** token dzielony na
  interpunkcję wiodącą, słowo i interpunkcję końcową (`split_token()`,
  `^(\W*)(.*?)(\W*)$`). Wcześniej `tail = token[len(head):]` liczyło końcówkę
  z długości słowa po `lstrip`, więc `„Nocne` → `Nocnee`, `(Special` →
  `Speciall`, `"Hell's` → `Hell'ss` (znak ginął, ostatnia litera się
  dublowała). Teraz `„Nocne Zamiatanie”`, `(Special Attendance) Event`,
  `"Hell's Chicken"`, `…Zatem, świat` zostają nietknięte poza wielkością
  pierwszej litery; funkcja jest idempotentna i obsługuje też spójniki
  z interpunkcją (`„a tale of two cities”` → `„A Tale of Two Cities”`).
- **Testy:** `tests/test_build_ego.py` — `test_unassigned_voice_lines_are_left_out`
  (wiersze bez id karty nie występują w pliku; wiersz 999 z id karty trafia pod
  kartę Grzesznika; brak sekcji zbiorczej); `tests/test_story_tools.py` —
  `test_title_case_of_event_names` rozszerzony o 5 przypadków z interpunkcją.
  `run_tests.py` **142/142**, `check_repository.py` OK.
- **Wynik w danych:** `build_czytanki.py --jezyki pl` — **0 różnic** wobec
  Gita (usunięcie martwej sekcji i poprawka `title_case` nie zmieniają żadnego
  pliku: sekcja nie powstawała, a żaden obecny tytuł rozdziału nie zaczyna się
  interpunkcją); `build_lang.py` — `7 625 632` B, SHA-256 `0652f5be…94fc`,
  `176 224 / 195 421` = `90,18%` — paczka bez zmian. Nowe wydanie Czytanek
  nie jest potrzebne (v57 bez zmian), ale przy scaleniu powstanie wydanie
  z identycznymi plikami.
- **Dokumentacja:** `README.md` (stan: v53, `90,18%`, Czytanki v57, zwrotki
  `LC_PL1`–`LC_PL10`); `docs/STATUS.md` (wydania zamiast „pierwsze powstanie
  po PR #4”, magazyn `2 241` / `78 878` / `73 137` / `1 272`+`111`, lista
  zwrotek z `LC_PL10`, „0 hangul w treści przekładu”, `129` vs `124` sekcji
  pasywek, `142/142` testów); `docs/CZYTANKI.md` (brak sekcji zbiorczej,
  56 wierszy bez przypisania pomijanych, `129` vs `124` pasywek);
  `docs/DECYZJE.md` — **D-20**. Sprostowania w E-125, E-126, E-127 i E-132.
- **Ograniczenia:** bez zmian w `index/`, magazynie, patchu i Czytankach;
  testu w grze dla v53 nadal nie ma (czeka na właściciela).

## E-136 · 2026-12-17 · „Cechy” przeciwników i Dziennik obserwacji Anomalii w deploymentach — Czytanki v58

- **Rodzaj dowodu:** fakt ze źródła (`index/` — StaticData `enemy`,
  `abnormality-unit`, Localize `UnitKeyword*`, `AbnormalityGuides*`)
  + testy syntetyczne (148/148). Wejście: ten sam build gry `27436545`
  i magazyn co w E-133/E-135 (bez zmian w `index/`, magazynie i patchu).
- **Polecenie właściciela:** przy opisie każdego przeciwnika w Czytankach
  `deployment_*` dopisać (a) **Cechy** — tagi widoczne w grze po kliknięciu
  przeciwnika (np. Prolog → „Zaułki”; „Lobotomy E.G.O::Chlupot” w Canto IV →
  „Sojusz Wyzwolenia Techniki” i „Sprzęt E.G.O”), (b) **Dziennik
  obserwacji** Anomalii — „kopalnia wiedzy” o Anomaliach. Oba braki wskazane
  jako „super istotne”.
- **Cechy — źródło i reguła:** `unitKeywordList` + `associationList`
  w wierszach `enemy*` (654 wiersze) i `abnormality-unit*`; kody zamieniane
  na nazwy z tabel `UnitKeyword*` (`id = "UnitKeyword_" + KOD`, 147 wpisów;
  PL z magazynu), przynależność `X_CORP` bez wpisu → „X Corp.”. Kody bez
  nazwy w plikach gry (`SMALL`, `REGULAR`, `MERMAID`, `CLAN`…) są techniczne
  — gra ich nie pokazuje, więc są pomijane; to samo robi seria plików ID od
  E-117. Renderowanie: pierwszy wiersz tabeli karty, `| Cechy | … |`, bez
  tagów „—”. Części Anomalii (anatomia) nie dostają wiersza Cech — nie są
  osobnymi jednostkami Kompendium.
- **Dziennik — źródło i reguła:** `AbnormalityGuides*` (26 plików, 196 id;
  183 z fabułą, 13 to wiersze-części z samym `desc`), pola `codeName`
  (klasa i numer, np. `F-04-03-04`), `name`, `clue`, `storyList[{level,
  story}]` (398 wpisów). Sekcja `##### Dziennik obserwacji` pod opisem
  Anomalii: `codeName · nazwa`, potem „Wpis 1…N” w kolejności poziomów,
  na końcu poszlaka. `clue` w danych gry to zwykle sama etykieta pola
  („Clue”/„Poszlaka” — 180 z 183 wierszy); realnych poszlak są **3**,
  etykieta-pułapka nie renderuje się. Klasa nieznana w grze (`??-??-??-??`,
  bez cyfr) i nazwa-zaślepka (`???`, np. id 1501) nie trafiają do wiersza
  tytułu — karta nad dziennikiem i tak podaje nazwę jednostki; klasa częściowo
  znana (`??-??-??-01`, np. Dongrang w Canto IV) zostaje jak w danych. Wpisy
  części (sam `desc`) nie są dziennikami. Teksty z magazynu (PL, fallback EN), bez roboczych notatek
  (`_clean`: Hangul, „subDesc”, „UNUSED TEXT”); 0 Hangul w 114 blokach.
- **Wynik w Czytankach** (`build_czytanki.py --jezyki pl`, seria
  `deployment`; pozostałe 5 serii **bajt w bajt bez zmian**):
  32 pliki, **114 bloków dziennika w 21 plikach** (tylko tam są Anomalie),
  **1 063 wiersze Cech** (710 z nazwanymi tagami, 353 „—”). Katalog
  `deployment_PL`: `4 252 340` → `4 567 556` B (+315 216 B), 5 613 linii
  dopisanych / 450 zmienionych (wyrównanie tabel po nowym wierszu). Karta
  Canto VI przybyło 1 (karta z dziennikiem przestała być „tą samą kartą”
  co karta bez dziennika — odcisk karty obejmuje całą treść).
- **Wydanie:** `dist/LCB_Czytanki_PL_2026-12-17_v58.zip` — 112 plików MD,
  `3 145 216` B, SHA-256 `790fe027…5ab8` (v57: `3 051 672` B,
  `6f8f05d9…f077`); wgrany na Dysk właściciela (folder kanału, obok v57),
  suma po stronie Dysku zgodna.
- **Testy:** nowy `tests/test_build_deployments_cards.py` (5 testów:
  `unit_tags` — nazwy, kody techniczne, `X_CORP`, bez powtórzeń;
  `_ab_guides` — scalanie wpisów z kilku plików, sortowanie poziomem,
  pomijanie wierszy-części, etykieta „Clue”; `_render_guide` — PL i EN,
  akapity, poszlaka; `stats_table` — wiersz Cech z tagami, „—” i brak
  wiersza bez argumentu; wiersz tytułu bez klasy `??-??-??-??` i nazwy `???`).
  `run_tests.py` **148/148**, `check_repository.py` OK (11 126 wpisów).
- **Dokumentacja:** `docs/CZYTANKI.md` (opis obu sekcji w rozdziale
  deploymentów), `docs/STATUS.md` (Czytanki v58), `README.md` (v58).
- **Ograniczenia:** dziennik jest wspólny dla wszystkich wcieleń Anomalii
  (dane gry nie mają osobnych dzienników dla wariantów Mirror/Refraction —
  pokazuje się ten sam tekst); brak tłumaczenia fragmentu = fallback EN, jak
  w całej serii; testu w grze nie ma (Czytanki to pliki MD, nie paczka do gry).

## E-137 · 2026-12-17 · Klasa zagrożenia Anomalii w kartach Czytanek — v59

- **Rodzaj dowodu:** fakt ze źródła (`abnormality-unit*`, pole `classType`)
  + testy syntetyczne (149/149). Polecenie właściciela po lekturze
  jednorazowych list: „w czytankach też dopisz klasę zagrożenia”.
- **Reguła:** w tabeli karty Anomalii, pod wierszem „Cechy”, dochodzi wiersz
  **Klasa zagrożenia** z pola `classType` — dosłownie jak w grze
  (`ZAYIN`/`TETH`/`HE`/`WAW`/`ALEPH`; w danych zdarza się też zapis `ZYAIN`,
  zostaje bez „poprawiania”). Wiersz mają tylko jednostki z tabeli
  `abnormality-unit` — przeciwnicy i części Anomalii nie mają `classType`,
  więc u nich wiersza nie ma (tak samo jak w jednorazowej liście).
- **Wynik:** seria `deployment` — 32 pliki, **569 kart z klasą w 28 plikach**
  (4 pliki nie mają Anomalii); `deployment_PL` `4 567 556` → `4 621 565` B (+54 009 B),
  zmiany obejmują 28 plików (5 048 linii dopisanych / 4 479 przepisanych —
  wyrównanie szerokości tabel po nowym wierszu). Pozostałe 5 serii **bajt
  w bajt bez zmian**.
- **Wydanie:** `dist/LCB_Czytanki_PL_2026-12-17_v59.zip` — 112 plików MD,
  `3 147 978` B, SHA-256 `760d41a9…b96f` (v58: `3 145 216` B,
  `790fe027…5ab8`); wgrany na Dysk właściciela obok v58.
- **Testy:** `tests/test_build_deployments_cards.py` —
  `test_stats_table_threat_class` (wiersz pod Cechami; bez klasy brak wiersza)
  → `run_tests.py` **149/149**; przebudowa Czytanek deterministyczna.
- **Dokumentacja:** `docs/CZYTANKI.md` (wiersz Klasy zagrożenia w rozdziale
  deploymentów), `docs/STATUS.md` (v59), `README.md` (v59).
- **Ograniczenia:** klasa jest pokazywana bez odmiany i bez opisu słownego
  (gra też używa samych kodów — patrz karty E.G.O); karty części Anomalii
  i przeciwników bez zmian.

## E-138 · 2026-12-17 · Zwrotka Tłumacza LC_PL11 — dzienniki obserwacji Anomalii — patch v54, Czytanki v60

- **Rodzaj dowodu:** fakt ze źródła (ZIP od Tłumacza + magazyn + raport
  importera). Wejście: `LC_PL11.zip` z Dysku właściciela (`11 008 030` B,
  SHA-256 `74f1fe94…e8033`, 125 wpisów / 122 pliki MD, zmodyfikowany
  2026-12-20T18:19Z), build gry `27436545` bez zmian w `index/`.
- **Import:** pierwsza próba bez flagi → **94 błędy** (74 pozycje ze
  zmienionym tekstem KR, 18 ze zmienioną linią EN, 1 zmieniony KR,
  1 nieistniejący adres `BattleSpeechBubbleDlg.json` w
  `04_wrogowie_dymki_i_umiejetnosci_o.md`) — pakiet jest starszy od indeksu,
  więc import z `--allow-older-package` (jak LC_PL1…LC_PL10): **0 błędów,
  39 ostrzeżeń**, 122 pliki, `items_seen` 112 755, **67 592**
  przetłumaczonych, 9 552 odziedziczonych powtórzeń, `addresses_updated`
  **77 509**, **590 adresów AI zastąpionych**. Import najpierw do kopii
  magazynu, ocena zakresu, potem `rebuild_store.py --write` i `--check`
  (bajt w bajt).
- **Zakres w repozytorium:** 121 plików paczki identycznych z wcześniejszymi
  zwrotkami — pominięte; do `zwrotki/tlumacz/LC_PL11/PL/widoki/` trafia
  **1 plik**: `04_anomalie_przewodnik.md` (`1 155 363` B, 3 961 linii,
  783 adresy). W magazynie zmienionych **591 adresów w 24 plikach** —
  wyłącznie tabele `AbnormalityGuides*` (dzienniki obserwacji Anomalii:
  `AbnormalityGuides.json` 347 adresów, `_Mirror` 43, `_Refraction2` 40,
  `-a1c5p3` 18, `-a1c7p3` 17, `_Refraction4` 17, `_Refraction3/5/6` po 12,
  `-mowe` 10, `_exme` 10, resztę po 2–8); 0 nowych plików, `slowniki.json`
  bez zmian. MANIFEST: Tłumacz `78 878` → **`79 468`**, AI `73 137` →
  **`72 547`** (−590), przetłumaczonych adresów bez zmian `152 015`.
- **Paczka do gry — patch v54:** `dist/LCB_PL_Polski_27436545.zip` —
  `7 614 372` B, SHA-256 `481148cf…8491`, 2 443 pliki JSON (2 344
  zmodyfikowane), `176 224 / 195 421` = `90,18%` liści po polsku
  (Tłumacz `100 608` + 590, AI `75 616` − 590), 0 znaczników
  diagnostycznych. Liczba przetłumaczonych liści bez zmian — przewodniki
  były już po polsku (AI), teraz w przekładzie Tłumacza.
- **Czytanki v60:** `dist/LCB_Czytanki_PL_2026-12-17_v60.zip` — 112 plików
  MD, `3 141 678` B, SHA-256 `894520d4…f309` (v59: `3 147 978` B,
  `760d41a9…b96f`). Zmienia się **tylko seria deploymentów** (pozostałe
  5 serii bajt w bajt): 21 plików, **2057 linii dopisanych / 2143
  przepisanych**, `deployment_PL` `4 621 565` → `4 613 273` B (−8 292 B) —
  sekcje `##### Dziennik obserwacji` pod kartami Anomalii mają teksty
  Tłumacza (krótsze niż dotychczasowe AI).
- **Jednorazowa lista `LCB_Dzienniki_Anomalii_Prolog-Canto_IV.md`:**
  przegenerowana z nowego magazynu (`build/gen_listy.py`): 49 Anomalii,
  **31 dzienników odświeżonych**, 9 wskaźników „Ten sam dziennik co …”
  i 9 „Brak dziennika w danych gry.” bez zmian; „Cechy”
  (12 Anomalii z widocznymi tagami) i wiersze Klasy zagrożenia bez zmian
  (dane gry te same). Plik `68 187` B (poprzedni `69 415` B); 0 Hangul,
  64 wpisy `Wpis 1…N`. Lista `LCB_Cechy_przeciwnikow_Prolog-Canto_IV.md`
  nie wymaga zmiany (tagi jednostek bez zmian).
- **Testy i kontrole:** `run_tests.py` **149/149**,
  `check_repository.py` OK (11 126 wpisów), `rebuild_store.py --check`
  „Magazyn zgodny z rejestrem zwrotek (bajt w bajt)”.
- **Ograniczenia:** 94 pozycji paczki ze starszym tekstem źródłowym (KR/EN
  poprawione w nowszym buildzie gry) nie da się zaimportować — zachowany
  dotychczasowy przekład; wymagają uzupełnienia po aktualizacji pakietu
  Tłumacza do bieżącego indeksu.

## E-139 · 2026-12-17 · Klasa zagrożenia poza tabelą, w wierszu pod nazwą Anomalii — Czytanki v61

- **Rodzaj dowodu:** fakt ze źródła (`abnormality-unit*.classType`,
  `AbnormalityGuides*.codeName`) + testy syntetyczne (150/150). Wejście: ten
  sam build `27436545`, magazyn po LC_PL11 i patch v54 (bez zmian).
- **Polecenie właściciela:** „klasę zagrożenia wolę **poza tabelą w linii
  z nazwą anomalii**. Także **przy EGO**.” — format jak w kartach E.G.O
  (`ZAYIN · Standard`), czyli klasa i kod w jednym wierszu.
- **Reguła:** wiersz `| Klasa zagrożenia | … |` znika z tabeli statystyk
  (E-137 cofnięte co do miejsca, nie co do treści); zamiast niego **wiersz
  pod nazwą Anomalii**: `WAW · F-04-03-04` — klasa z `classType` (dosłownie,
  także `ZYAIN`) i kod wpisu Kompendium (`codeName`). Kod bez cyfr
  (`??-??-??-??`, `-`) jest pomijany jak w tytule dziennika (E-136), więc
  zostaje sama klasa. Dotyczy **każdej** Anomalii w kartach deploymentów,
  także jednostek o nazwie `Lobotomy E.G.O::…` (E.G.O w walce), bo to wiersze
  `abnormality-unit`; przeciwnicy i części Anomalii wiersza nie mają.
- **Wynik:** seria `deployment` — **569 kart** z nowym wierszem (80 z kodem,
  489 z samą klasą) w 28 plikach; 569 usuniętych wierszy tabeli i 569
  dopisanych wierszy pod nazwą (1:1 — żadna karta nie traci klasy).
  `deployment_PL` `4 613 273` → `4 564 161` B (−49 112 B: krótszy wiersz
  zamiast wiersza tabeli plus wyrównanie tabel). Pozostałe 5 serii
  (w tym pliki E.G.O) **bajt w bajt bez zmian**.
- **Wydanie:** `dist/LCB_Czytanki_PL_2026-12-17_v61.zip` — 112 plików MD,
  `3 140 179` B, SHA-256 `b88663ec…30f3` (v60: `3 141 678` B,
  `894520d4…f309`); wgrany na Dysk właściciela obok v60.
- **Testy:** `tests/test_build_deployments_cards.py` —
  `test_stats_table_without_threat_row` (tabela bez wiersza klasy) i
  `test_threat_caption` (klasa · kod, sam kod, sam klasa, kody bez cyfr,
  puste dane) → `run_tests.py` **150/150**; przebudowa deterministyczna.
- **Dokumentacja:** `docs/CZYTANKI.md` (rozdział deploymentów: wiersz pod
  nazwą), `docs/STATUS.md` (v61), `README.md` (v61).
- **Ograniczenia:** wiersz jest tekstem pod nagłówkiem karty (nie częścią
  nazwy w nagłówku), bo nagłówek jest kotwicą odsyłaczy między częściami;
  patch do gry bez zmian — to zmiana wyłącznie Czytanek.

## E-140 · 2026-12-17 · Etykiety powiadomień w menu głównym nie mieściły się w zakładkach — patch v55

- **Rodzaj dowodu:** zrzut z gry od właściciela (dwie zakładki powiadomień,
  napisy zachodzą na siebie) + dane `Localize` (`MainUIText.json`:
  `mainui_event_notice` „이벤트 공지”, `mainui_system_notice` „시스템 공지”) +
  testy syntetyczne (153/153).
- **Polecenie właściciela:** „ten element ze screena nie mieści się na ekranie,
  limit jest błędny. Uwzględnij to w kolejnej paczce przyrostowej dla Tłumacza.”
- **Przyczyna:** oba napisy były przekładem AI („Ogłoszenia Wydarzeń”,
  „Ogłoszenia Systemowe” — po 20 znaków) przy koreańskim oryginale 6 znaków
  i zakładce wymierzonej na Hangul. Limit w pakiecie liczy się z najdłuższego
  napisu KR/EN ×1,25 (min. 120 znaków dla pola `content`), więc dla tego
  elementu wychodziło `limit: do 120 znaków` — formalnie dotrzymany, w grze
  nie do użycia.
- **Poprawka przekładu (D-13, `origin: ai`):** nowa zwrotka **K26**
  (`zwrotki/ai/K26_etykiety_powiadomien`, eksport `export_zwrotka_ai.py
  --tryb ai --pliki 'MainUIText.json'`, zostawione 2 zmienione elementy):
  `mainui_event_notice` → **„Wydarzenia”**, `mainui_system_notice` →
  **„Systemowe”** (9–10 znaków, mieszczą się w zakładce, para zachowuje
  równoległość). Magazyn: 2 adresy, `rebuild_store --check` bajt w bajt;
  MANIFEST bez zmian (AI → AI).
- **Poprawka limitu w pakiecie:** `tools/package_views.py` dostaje jawną
  tabelę `NARROW_SLOTS` (`mainui_event_notice`, `mainui_system_notice` = 12
  znaków) i `narrow_slot_limit(addrs)`; limit z tej tabeli wygrywa
  z heurystyką, więc **następna paczka (w tym przyrostowa) dla Tłumacza**
  pokaże przy tych elementach `limit: do 12 znaków`. Sprawdzone na zbudowanym
  pakiecie: `widoki.zip` → `08_interfejs_glowny_i_ustawienia_a.md`, elementy
  673 i 674. Nowy wąski slot dopisuje się do tabeli z komentarzem.
- **Uwaga jedzie z paczką:** nowy rejestr `wiedza/uwagi_tlumacza.json`
  (format `lcb-uwagi-tlumacza-v1`) trzyma poprawki, które **nie wynikają
  ze zmian w grze**, a nie mogą zginąć w pakiecie przyrostowym (ten powtarza
  tylko nowe i zmienione teksty). `package_views.uwagi_lines()` zamienia go na
  sekcję **„Uwagi do przekładu (poza zmianami w grze)”** w README **każdego**
  pakietu — pełnego (`build_package.py`) i przyrostowego
  (`audit_update._format_incremental_readme`) — z adresem, limitem, KR/EN
  i obecnym PL. Sprawdzone na zbudowanym pakiecie: README w
  `plik_dla_tlumacza_v1.zip` ma sekcję z obiema pozycjami.
- **Wydanie:** patch v55 — `dist/LCB_PL_Polski_27436545_v55.zip`,
  `7 614 365` B, SHA-256 `280465dd…9f89` (v54: `7 614 372` B,
  `481148cf…8491`); 2 443 pliki JSON, `176 224 / 195 421` = `90,18%`,
  0 znaczników diagnostycznych. Czytanki **bez zmian** (v61 — teksty
  interfejsu nie wchodzą do Czytanek).
- **Testy:** nowy `tests/test_package_views_limits.py` (5 testów: jawny limit
  dla obu slotów, fallback do heurystyki poza tabelą, wyszukiwanie wśród
  wielu adresów elementu, sekcja uwag z rejestru, brak rejestru = brak
  sekcji) → `run_tests.py` **155/155**.
- **Dokumentacja:** `docs/PAKIET_TLUMACZA.md` (skąd bierze się `limit:` i jak
  dodać wąski slot), `docs/STATUS.md` (patch v55), `README.md` (v55).
- **Ograniczenia:** szerokość zmierzona ze zrzutu (12 znaków to oszacowanie
  z koreańskiego oryginału 6 znaków); innych wąskich slotów nie zgłoszono,
  więc nie zmieniamy ich limitów.

## E-141 · 2026-12-17 · Dziennik obserwacji bez wolnych wierszy w Czytankach — v62

- **Rodzaj dowodu:** zrzut wpisu z Czytanki (właściciel: „Opisy z Dzienników
  Anomalii dodawane do pliku deployment mają niepotrzebnie po dwa entery
  (\n\n) po każdej linijce”) + dane `AbnormalityGuides*` (te same przewodniki
  używają **wymiennie** pojedynczego `\n` i pustej linii `\n\n` między
  zdaniami, np. `F-01-11-12 · Wróżkowy Dżentelmen`) + testy syntetyczne
  (155/155).
- **Przyczyna:** dziennik szedł przez `_narration` (renderer wydarzeń:
  akapity + twarde złamanie `"  \n"`). Gdy tekst gry ma `\n\n` między
  zdaniami, wychodził wolny wiersz po każdej linijce opisu — inaczej niż
  w fabule, gdzie wiersze łączy zwykłe `\n` (E-099).
- **Reguła:** nowa funkcja `_diary` (tylko dzienniki obserwacji): każdy wiersz
  w nowej linii przez **jedno `\n`**, bez wolnych wierszy i bez twardych
  złamań; puste linie z danych gry są pomijane, tekst wiersza przycinany.
  Wydarzenia (`_narration`) bez zmian.
- **Wynik:** seria `deployment` — **178 wpisów w 32 plikach**: 0 wolnych
  wierszy w opisach (było 135 wpisów z pustą linią w środku), 0 twardych
  złamań; `deployment_PL` `4 564 161` → `4 557 241` B (−6 920 B). Pozostałe
  5 serii (poza spisem META) bajt w bajt bez zmian.
- **Wydanie:** `dist/LCB_Czytanki_PL_2026-12-17_v62.zip` — 112 plików MD,
  `3 140 047` B, SHA-256 `b93f87dd…8740` (v61: `3 140 179` B, `b88663ec…30f3`);
  wgrany na Dysk właściciela obok v61.
- **Testy:** `tests/test_build_deployments_cards.py` — wpis syntetyczny ma
  teraz `\n\n` w danych gry, a test wymaga `\n` w Czytance i braku `"  \n"`
  → `run_tests.py` **155/155**.
- **Dokumentacja:** `docs/CZYTANKI.md` (rozdział deploymentów: wiersze bez
  wolnych wierszy), `docs/STATUS.md` (v62), `README.md` (v62).
- **Ograniczenia:** patch do gry bez zmian (v55) — to wyłącznie rending
  Czytanek; jednorazowe listy poza zakresem tej poprawki.

## E-142 · 2026-12-17 · Zwrotka Tłumacza LC_PL12 (pełne tłumaczenie) — patch v56, Czytanki v63

- **Rodzaj dowodu:** `LC_PL12.zip` z Dysku właściciela (`16 040 814` B,
  SHA-256 `1e4db3c4…bf348`, folder kanału) — pełne tłumaczenie gry razem
  ze wszystkimi wcześniejszymi paczkami: **169 plików** (96 scen fabuły
  + 73 widoki), ten sam format paczki (`PL/sceny/…`, `PL/widoki/…`).
- **Import (`import_zwrotki.py --allow-older-package`):** cała paczka —
  157 612 pozycji: **129 942 przetłumaczone + 27 560 odziedziczonych
  powtórzeń**, 160 581 adresów, 0 bez przekładu, 0 błędów, 389 ostrzeżeń
  (250 przekroczeń limitu znaków, 99 pozycji ze zmienionym tekstem
  źródłowym w nowszym buildzie — pominięte, 35 zmienionych referencji EN,
  3 ślady Hangul, 1 zmieniony oryginał KR, 1 wpis bez pary).
- **Do repozytorium 127 plików** (47 nowych, 80 zmienionych; **42 identyczne**
  z wcześniejszymi zwrotkami — pominięte, jak przy LC_PL10). Nowe treści:
  Canto IX „The Unsevering” b–c, opowiadanie 8. Walpurgisnacht, Intervallo VII
  „Twining Threads” a–b i „Mnestic Experience”, Canto X „The Gaze-Bearing” a–b,
  opowiadanie 10. Walpurgisnacht, sceny pozostałe, słownik bojowy, dary E.G.O,
  muzyka i teksty piosenek, tryb RPG Canto X a–l, Loch Lustra / kolej i rajdy,
  interfejs i ustawienia, przedmioty i sklep, samouczki, wydarzenia sezonowe
  i przepustka. Zmienione: historie 12 Tożsamości, karty Tożsamości, E.G.O
  postaci, przewodnik po Anomaliach, jednostki wsparcia, wrogowie, wydarzenia
  Anomalii i interaktywne, komentatorzy bitwy, Notatki Dantego, rozdziały,
  etapy i zdolności Dantego, mówcy RPG i Anomalii.
- **Poprawki techniczne znaczników TMP (4 elementy, 3 pliki, treść bez zmian):**
  `02_tozsamosc_02_Faust_a.md` el. 384 i `04_wrogowie_dymki_i_umiejetnosci_t.md`
  el. 8 — zamknięcia `</color></link></u>` → `</link></u></color>`;
  `05_muzyka_i_piosenki.md` el. 208 i 213 — `</style></size>` → `</size></style>`
  (jak w EN). Źródło KR ma tam zagnieżdżenie krzyżowe, a importer wymaga
  strumienia tagów 1:1 z KR tylko przy braku błędów LIFO — po naprawie
  zagnieżdżenie jest poprawne, a zbiory znaczników bez zmian.
- **Magazyn:** wpis `LC_PL12` w `zwrotki/REJESTR.json` (ze `starszy_pakiet`),
  `rebuild_store.py --write` (2 min), `--check` **bajt w bajt**; MANIFEST:
  plików `2 241 → 2 416`, adresów `152 015 → 170 021`, **Tłumacz
  `79 468 → 160 581`**, AI `72 547 → 9 440`, słownik fabuły `1 383 → 1 542`,
  słownik widoków `0 → 129`, powtórzeń fabuły `1 992 → 2 648`.
- **Patch v56:** `dist/LCB_PL_Polski_27436545_v56.zip` — `7 434 295` B,
  SHA-256 `b22132dd…0af79b000a4d`, 2 451 plików JSON (2 420 zmienionych),
  **`194 765 / 195 581` = `99,58%`** liści po polsku (Tłumacz `185 228`,
  AI `9 537`, fallback EN `816`), fabuła `87 655 / 88 134` = `99,46%`,
  0 znaczników diagnostycznych. Wobec v55 (`176 224 / 195 421` = `90,18%`,
  Tłumacz `101 198`, AI `75 026`, EN `19 197`) — **+18 541 liści**; mianownik
  urósł o 160 liści, bo doszły 8 plików JSON, których magazyn wcześniej nie
  miał (`RPGSystem/rpg-loc-dialogue-theater*`, sceny `E…X`).
- **Czytanki v63:** `dist/LCB_Czytanki_PL_2026-12-17_v63.zip` — 112 plików MD,
  `3 033 621` B, SHA-256 `640d3e8c…9defe3` (v62: `3 140 047` B, `b93f87dd…8740`);
  wszystkie 6 serii przebudowane (polski tekst zastąpił fallback EN w plikach
  E.G.O, ID, META, fabule i deploymentach). Reguła E-141 (dziennik obserwacji
  bez wolnych wierszy) zachowana.
- **Testy:** `run_tests.py` **155/155**, `check_repository.py` OK
  (11 130 wpisów indeksu).
- **Dokumentacja:** ten wpis, `docs/STATUS.md` (patch v56, Czytanki v63,
  E-142), `README.md` (v56/v63, zwrotki `LC_PL1`–`LC_PL12`).
- **Ograniczenia:** 816 liści pozostaje po angielsku — w większości pozycje
  pominięte przy imporcie (zmieniony tekst źródłowy w nowszym buildzie gry);
  uzupełni je następna zwrotka. Patch wymaga testu w grze przez właściciela.

## E-143 · 2026-12-17 · Paczki przyrostowe Tłumacza (LC_PL12.1–.4) — patch v57, Czytanki v64

- **Rodzaj dowodu:** `LC_PL_przyrostowe.zip` z Dysku właściciela (`573 239` B,
  SHA-256 `8c1aa36d…9e3a4`; „pakiety przyrostowe były w innym miejscu”) — cztery
  zwrotki przyrostowe wg buildów: `PL_delta_26917622/` (20 plików),
  `PL_delta_27030324/` (11), `PL_delta_27283367/` (28), `PL_delta_27436545/` (11);
  razem 70 plików `.md`.
- **Diagnoza przed importem:** zwrotka pełna `LC_PL12` pokrywała 89 665 adresów
  widoków, a paczki przyrostowe wnosiły **3 300+ adresów, których w niej nie
  było** (stąd 816 liści po angielsku i 9 440 z tekstem AI w patchu v56).
  Największa luka: `PL_delta_26917622` — 1 499 adresów nieobecnych w LC_PL12.
- **Import (`--allow-older-package`, 0 błędów):** `.1` 1 722 przetłumaczone
  + 217 powtórzeń (1 988 adresów, 93 ostrzeżenia), `.2` 417 + 29 (446, 15),
  `.3` 1 529 + 247 (1 860, 28), `.4` 167 + 94 (261, 0) — `.4` to dokładnie
  pakiet przyrostowy `27283367 → 27436545` (E-132), dotąd niezaimportowany.
- **Rejestr:** `LC_PL12.1`, `LC_PL12.2`, `LC_PL12.3` **przed** `LC_PL12`
  (starsze buildy — nie nadpisują jego późniejszego brzmienia, tylko uzupełniają
  luki), `LC_PL12.4` **po** `LC_PL12` (najnowszy build). `rebuild_store.py
  --write` + `--check` bajt w bajt.
- **Magazyn (MANIFEST):** plików `2 416 → 2 425`, adresów `170 021 → 170 810`,
  **Tłumacz `160 581 → 164 654`**, AI `9 440 → 6 156`.
- **Patch v57:** `dist/LCB_PL_Polski_27436545_v57.zip` — `7 418 593` B,
  SHA-256 `4fa223d0…8fa266e`, 2 451 plików JSON (2 425 zmienionych),
  **`195 554 / 195 581` = `99,986%`** liści po polsku (Tłumacz `189 398`,
  AI `6 156`, fallback EN **`27`**), fabuła `88 107 / 88 134` = `99,97%`,
  0 znaczników diagnostycznych. Wobec v56 (`194 765 / 195 581`, Tłumacz
  `185 228`, AI `9 440`, EN `816`): **+789 liści**.
- **Co zostało (27 liści EN):** 21 × `dataList[id=-1].content` — techniczne
  znaczniki skryptu scenariusza (`Episode S0_1`, `Thwack`, `딩동댕동 (학교 종소리)`),
  których paczka nie zawiera (pomija `id=-1`); 2 nazwy mówców RPG bez wpisu
  w magazynie; 4 pojedyncze `teller`/`title`/`place` bez wpisu w słowniku.
- **Co zostało (6 156 liści AI):** już **wyłącznie nazwy mówców** — 5 987
  `speaker` w dialogach RPG/Anomalii i 169 `teller`. To nie są osobne pozycje
  paczki (mówcy jadą w `mowcy-rpg-i-anomalii.md` jako słownik); AI wpisało je
  wcześniej: 5 117 zgodnych z brzmieniem Tłumacza, 4 630 to po prostu imiona
  (`Dante`, `Ishmael`), **870 ma starsze brzmienie AI** (np. „Klient Tylko
  Oglądający” zamiast jego „Oglądający klient”).
- **Czytanki v64:** `dist/LCB_Czytanki_PL_2026-12-17_v64.zip` — 112 plików MD,
  `3 025 161` B, SHA-256 `4e4a085c…19fb0b` (v63: `3 033 621` B); 25 plików
  zmienionych wobec v63 (fabuła Canto IX/X, Notatki Dantego, META, deploymenty).
  Reguła E-141 zachowana (114 bloków dziennika, 0 wolnych wierszy w opisach).
- **Testy:** `run_tests.py` **155/155**, `check_repository.py` OK
  (11 432 wpisy indeksu).
- **Ograniczenia:** 870 nazw mówców do wyrównania ze słownikiem Tłumacza
  (propozycja: słownik wygrywa z wpisem AI dla `speaker`/`teller`) — do decyzji
  właściciela; 21 znaczników `id=-1` świadomie po angielsku.

## E-144 · 2026-12-17 · Słownik Tłumacza wygrywa z wpisami AI — patch v58

- **Rodzaj dowodu:** polecenie właściciela — „Oczywiście Tłumacz ma zawsze
  pierwszeństwo przed AI — wszystkie elementy AI powinny być zastąpione przez
  Tłumacza, o ile Tłumacz je przetłumaczył”; analiza E-143: 6 156 liści AI
  w patchu v57 to wyłącznie nazwy mówców (5 987 `speaker` + 169 `teller`),
  z czego **870 miało starsze brzmienie AI** niż słownik Tłumacza
  (`mowcy-rpg-i-anomalii.md`, np. „Klient Tylko Oglądający” zamiast
  „Oglądający klient”, `AbDlg_*` — „Blade Lineage Outis”).
- **Przyczyna:** renderer aplikował wpisy bezpośrednie ze sklepu (w tym AI),
  a słowniki dopiero jako uzupełnienie pustych adresów — więc wpis AI blokował
  słownik Tłumacza.
- **Reguła:** kolejność pierwszeństwa w `build_lang.py` — wpis Tłumacza →
  **słownik Tłumacza** → wpis AI → słownik AI → EN. Nowy helper
  `_glossary_wins()`: słownik zastępuje wartość adresu, gdy nie ma wpisu
  bezpośredniego albo gdy bieżący wpis pochodzi z AI, a trafienie słownikowe
  jest przekładem Tłumacza (wpis bezpośredni Tłumacza nadal wygrywa ze
  słownikiem; słownik AI nigdy nie nadpisuje wpisu AI). `_apply_entry()`
  zdejmuje znacznik `origin: ai`, gdy w to miejsce wchodzi przekład Tłumacza.
  Dotyczy czterech przebiegów: słownik fabuły (`teller`/`title`/`place`),
  `ScenarioModelCodes-AutoCreated` (`name`/`nickName`), `rpg_speaker`
  i `abdlg_teller`.
- **Wynik:** patch v58 — `7 418 494` B, SHA-256 `e9bd25ff…52db3`, 2 451 plików
  (2 425 zmienionych; **26 plików / 933 liście** inne niż w v57 — wyłącznie
  nazwy mówców): `195 554 / 195 581` = `99,986%`, **Tłumacz `195 554`,
  AI `0`**, fallback EN `27`, fabuła `88 107 / 88 134`, 0 znaczników
  diagnostycznych.
- **Magazyn bez zmian** (`rebuild_store --check` bajt w bajt): wpisy AI
  pozostają w sklepie jako warstwa zapasowa (`MANIFEST.ai_addresses` = 6 156),
  ale **żaden nie trafia do paczki** — o obrazie w grze decyduje build.
  Czytanki bez zmian (v64) — nazwy mówców RPG/AbDlg nie występują w Czytankach
  (sprawdzone: 0 wystąpień obu brzmień).
- **Testy:** nowy `test_human_glossary_overrides_ai_speaker_entries`
  (`tests/test_lang_pipeline.py`) — wpis AI mówcy + słownik Tłumacza → w paczce
  brzmienie Tłumacza, `ai_leaves == 0`; `run_tests.py` **156/156**.
- **Dokumentacja:** `docs/LANG_FORMAT.md` (kolejność pierwszeństwa),
  `docs/STATUS.md` (v58), `README.md` (v58).

## E-145 · 2026-12-17 · Ostatnie 27 liści domknięte — patch v59 (100%)

- **Rodzaj dowodu:** polecenie właściciela po E-144 — „To może przetłumacz te
  27 liści i będziemy mieli 100% i spokój”. Pozostałe 27 liści to **wyłącznie
  wiersze `dataList[id=-1]`** w 13 plikach `StoryData/` (potwierdzone: w całej
  fabule tylko te 27 wierszy z `id=-1` ma tekst) — źródła dźwięków („퍽”,
  „쾅 쾅 쾅”, „털썩”), etykiety odcinków (`S0_1 에피소드`), trzy kwestie
  bajki „Wilk i Lew” z prologu, `title` `???`, jeden komentarz dewelopera.
- **Decyzja:** wypełniamy je tymczasowym przekładem AI (`origin: ai`) na
  wyraźne polecenie właściciela — to **wyjątek od D-11** (fabuła = wyłącznie
  Tłumacz). Wpisy AI są nadpisywane automatycznie, gdy tylko Tłumacz poda
  własne brzmienie (E-144: wpis Tłumacza ma pierwszeństwo), więc wyjątek jest
  w pełni odwracalny.
- **Narzędzia:** `tools/export_zwrotka_ai.py` dostał dwie opcje: `--tylko-adresy
  PLIK` (TSV `ścieżka :: adres` — eksport pojedynczych liści) i
  `--dopusc-storydata` (wyjątek od D-11, domyślnie wyłączony). `build_lang.py`
  raportuje teraz `fallback_addresses` (do 1000 adresów bez przekładu) — dzięki
  temu lista braków jest jawna bez ręcznego porównywania ZIP-a.
- **Zwrotka:** `zwrotki/ai/K27_resztki_id_minus_1/001_StoryData.md` — 24
  elementy / 27 adresów, import `--ai`, rejestr `REJESTR.json` (51 zwrotek),
  magazyn `rebuild_store --write` + `--check` bajt w bajt (AI 6 156 → 6 183).
- **Wynik:** patch v59 — `7 418 368` B, SHA-256 `5f07659e…48c1c1`,
  **`195 581 / 195 581` = `100,000%`**, Tłumacz `195 554`, **AI `27`**,
  fallback EN `0`, fabuła `88 107 / 88 134` (różnica to liście puste w źródle),
  0 znaczników diagnostycznych, 0 ostrzeżeń wersji.
- **Czytanki bez zmian (v64)** — wiersze `id=-1` nie trafiają do Czytanek
  (przebudowa dała identyczny ZIP: `4e4a085c…19fb0b`, 3 025 161 B).
- **Testy:** `run_tests.py` **156/156**, `check_repository.py` OK.

## E-146 · 2026-12-17 · `reszta-bez-tlumacza.md` w każdej paczce przyrostowej

- **Rodzaj dowodu:** zapowiedź właściciela („Jutro będzie patch — wrzucę ci nowe
  pliki, a ty dodaj proszę do pakiety przyrostowego plik md z tymi 27 brakującymi
  tekstami od Tłumacza”) → zadanie nie jest jednorazowe, tylko wchodzi na stałe
  do budowy pakietu przyrostowego.
- **Reguła:** `tools/audit_update.py` dodaje do ZIP-a przyrostowego
  `reszta-bez-tlumacza.md` — listę **liści fabuły bez przekładu Tłumacza**:
  wpisy pokryte tymczasowym AI (`[AI · pole]`, dziś 24 elementy / 27 adresów)
  oraz liście bez żadnego przekładu (`[brak · pole]`). Format jest identyczny jak
  w pozostałych plikach pakietu (`źródło:`, `limit:`, `EN:`, `PL:`), więc zwrotka
  wraca przez `import_zwrotki.py` bez zmian w narzędziach; po imporcie wpis
  Tłumacza automatycznie wypiera AI (E-144).
- **Czego plik nie zawiera:** pól renderowanych ze słownika Tłumacza (`teller`,
  `title`, `place`, `name`, `nickName`) — bez tego zabiegu lista puchła do 441
  adresów mówców i miejsc, które i tak mają przekład w słowniku; oraz wpisów
  Tłumacza (nic nie nadpisujemy).
- **Zakres:** plik trafia do obu rodzajów paczek (`--delta-scope files|items`),
  a gdy luka jest pusta — README mówi to wprost („brak: w tej wersji nie ma
  w fabule ani jednego tekstu bez przekładu Tłumacza”). Liczba elementów ląduje
  w `MANIFEST.json` (`delta_stats.gap_items`).
- **Sprawdzenie:** `run_tests.py` **157/157** — nowy
  `test_gap_md_lists_only_story_leaves_without_translator_text` (AI tak, brak
  wpisu tak, wpis Tłumacza i pola słownikowe nie) plus asercje w teście paczki
  przyrostowej (`reszta-bez-tlumacza.md` z pustymi `PL:`).
- **Wydanie dla Tłumacza już teraz:** `reszta-bez-tlumacza_2026-12-17.md`
  (24 elementy, 4 911 B) na Dysku w folderze kanału — ten sam plik, wygenerowany
  z bieżącego magazynu; jutro powstanie jego odpowiednik dla nowego builda.

## E-147 · 2026-12-23 · Audyt PR #6 (scalony jako `3958edc`)

- **Zakres:** domyślne zadanie startu sesji (`AGENTS.md`, punkt 1): kontrole na
  czystym klonie, odtworzenie paczki i Czytanek, przegląd zmian E-135…E-146.
  Bez plików z Dysku.
- **Kontrole:** `check_repository.py` OK (11 512), `run_tests.py` 157/157,
  `rebuild_store.py --check` bajt w bajt.
- **Odtworzenie:** paczka v59 — `7 418 368` B, SHA-256 `5f07659e…48c1c1`,
  `195 581 / 195 581`; Czytanki PL — `3 025 161` B, `4e4a085c…19fb0b` (v64),
  0 różnic wobec Gita. Wydanie `pl-build-33-3958edc7` opublikowane; rozmiary
  obu ZIP-ów zgodne z lokalnymi (bajtów nie porównano — host pobierania
  niedostępny z piaskownicy).
- **Plik `reszta-bez-tlumacza.md` (E-146):** próbny import z bieżącego magazynu
  (kopia w `build/`): 24 elementy / 27 adresów, 0 ostrzeżeń.
- **Skan paczki:** 0 niedomkniętych „ w dymkach i komentatorach (E-038/E-094),
  0 przeciekających etykiet struktury (E-090); hangul w polach tekstowych tylko
  w 5 polach `content` (komentarze reżyserskie z gry i `ruby`).
- **Ustalenie 1 — regresja E-140 (otwarte):** w v59 są „Ogłoszenia wydarzeń”
  (19 znaków) i „Komunikaty systemowe” (20), a nie „Wydarzenia” / „Systemowe”.
  Zwrotka `LC_PL12` (pakiet z limitem 120) zgodnie z pierwszeństwem Tłumacza
  nadpisała wpisy AI z `K26`; regresja jest od v56 (E-142) i nie została
  zauważona. Układu w grze na tych napisach nie sprawdzono — ryzyko wynika
  z długości (zrzut E-140). Przekładu Tłumacza nie zmieniono; poprawiono tylko
  `wiedza/uwagi_tlumacza.json` (pole „obecnie” było nieprawdziwe).
- **Ustalenie 2 — nieaktualne Czytanki EN/KR (otwarte):** pełny
  `build_czytanki.py` zmienia 25 zatwierdzonych plików (`fabula_EN` 1,
  `plik_ID_EN` 12, `plik_ID_KR` 12; +1 318 / −1 772 wierszy). Ostatni commit
  tych katalogów to #4, więc brakuje im m.in. układu tagów z E-131.
  `release.yml` sprawdza tylko PL, a wydanie zawiera tylko PL.
- **Drobne:** E-143 twierdzi, że paczka pomija `id=-1` — nie pomija (E-145
  wypełnił te wiersze i weszły do paczki).

## E-148 · 2026-12-24 · Aktualizacja gry `27436545` → `27565855`: pakiet przyrostowy, patch v60, Czytanki v65

- **Wejście:** `LCB_DANE_20261224_101553_0d9799.zip` (`19 553 164` B, SHA-256
  `8fd25a87…d132`); walidator `passed`, 0 problemów, 7 442 pliki.
- **Audyt:** `kr` +5 plików, liście +1 040 / −48 / 43 zmienione; `en` +5,
  +1 040 / −48 / 33; dotknięte: 1 scena (nowa historia `P10817`) i 52 widoki.
- **Magazyn:** `rebuild_store --write`, `--check` bajt w bajt; adresy
  `170 837 → 170 746` (Tłumacz `164 654 → 164 563`, AI `6 183`): 43 nieaktualne
  i 48 usuniętych. `StaticData` bez zmian (OpenLethe `281f0bf9`), więc nowe
  Tożsamości nie mają w Czytankach statystyk z tych tabel.
- **Pakiet przyrostowy (`items`):** `105 398` B, SHA-256 `a4a28fce…e484`;
  `sceny.zip` 1 scena (100 pustych), `widoki.zip` 18 plików, razem 727 pustych
  i 1 wypełnione; `reszta-bez-tlumacza.md` 24 elementy. Sprawdzone: wszystkie
  981 liści bez przekładu w v60 są w pakiecie (881 w widokach wg `źródło:`,
  100 w scenie `P10817`).
- **Błąd E-146 naprawiony:** plik z resztą powtarzał 100 liści nowej sceny
  (124 elementy zamiast 24); sceny z `sceny.zip` są teraz pomijane.
- **Patch v60:** `7 453 176` B, SHA-256 `2d80cc12…4000`, 2 456 plików JSON,
  `195 592 / 196 573`; „Wydarzenia” i „Systemowe” (D-21).
- **Czytanki PL v65:** 112 plików, `3 030 231` B, SHA-256 `8578a63e…893f`;
  8 plików zmienionych. EN/KR usunięte (D-22).
- **Testy:** `run_tests.py` 158/158. Testu w grze nie było.

## E-149 · 2026-12-24 · Zwrotka `LC_PL13`, patch v61, Czytanki v66 i przywrócone EN/KR

- **Wejście:** `PL_delta_27565855.zip` z Dysku (`133 631` B, SHA-256
  `caf6d192…e0b5`), 20 plików → `zwrotki/tlumacz/LC_PL13/`.
- **Import:** `passed`, 752 przełożone + 198 powtórzeń = `1 010` adresów,
  0 pustych, 0 błędów; `rebuild_store --write` i `--check` bajt w bajt.
- **Ostrzeżenia (3, limit długości; przekładu nie zmieniano),**
  `widoki/04_wrogowie_dymki_i_umiejetnosci.md`: element 68
  (`Passives_Abnormality-mr8` `165002.summary`, 178/170), element 116
  (`Skills_Abnormality_Mirror8-extreme` `164105` opis, 331/310), element 323
  (152/150).
- **Patch v61:** `7 448 044` B, SHA-256 `d8b295f8…7158`, 2 456 plików JSON,
  `196 573 / 196 573`; krótkie etykiety menu nadal z D-21.
- **Czytanki PL v66:** 112 plików, `3 028 907` B, SHA-256 `ce9ab60c…4bc`.
- **Czytanki EN/KR (D-22):** przywrócone i przebudowane — 25 plików
  (`+1 339` / `−1 793`), co zamyka ustalenie 2 z E-147.
- Testu w grze nie było.

## E-150 · 2026-12-24 · Audyt PR #7 (scalony jako `8ac219b`)

- **Zakres:** domyślne zadanie startu sesji (`AGENTS.md`, punkt 1) —
  kontrole na czystym drzewie, odtworzenie patcha v61, Czytanek PL v66
  i Czytanek EN/KR z repozytorium oraz przegląd zmian E-147…E-149, D-21,
  D-22 i D-23. Do odtworzenia bez plików z Dysku; metadane Dysku tylko do
  weryfikacji obecności i sum plików właściciela.
- **Kontrole:** `check_repository.py` OK (11 547 wpisów), `run_tests.py`
  **158/158**, `rebuild_store.py --check` bajt w bajt (`LC_PL13`: 1 010
  adresów, 3 ostrzeżenia — zgodnie z E-149).
- **Odtworzenie:** patch v61 — `7 448 044` B, SHA-256
  `d8b295f8dabf930c1cf7bde714f380a17b2380e17b4c76333e48bee454297158`,
  2 456 plików JSON, `196 573 / 196 573`, 0 znaczników diagnostycznych;
  Czytanki PL v66 — 112 plików, `3 028 907` B, SHA-256
  `ce9ab60c1f6340adf8ca4dd4478f87cf26fb69928c823033fef0c9f37e92a4bc`
  (w E-149 suma była ucięta do `…4bc`), `git status` bez różnic po
  przebudowie; Czytanki EN/KR przebudowane również bez różnic (D-22).
- **Wydanie z merge'a PR #7:** przebieg `release.yml` dla `8ac219b` —
  success; wydanie `pl-build-40-8ac219b0` (Latest) opublikowane.
  Lokalne `build_release.py --version 40-8ac219b0 --sprawdz-czytanki`
  odtwarza assety co do rozmiaru (patch `7 448 044` B, Czytanki
  `3 028 907` B, `PL_COVERAGE.json` 673 B, `SHA256SUMS.txt` 286 B);
  pokrycie: Tłumacz 196 571, **AI 2** (wyłącznie krótkie etykiety D-21),
  EN 0; fabuła Tłumacza `88 336 / 88 336`.
- **D-21 w paczce:** `mainui_event_notice` → „Wydarzenia”,
  `mainui_system_notice` → „Systemowe” (wyjątek tylko ponad limit 12
  i przy zgodnym KR; `--no-ai` go pomija).
- **Reszta bez Tłumacza domknięta przez Tłumacza:** `LC_PL13/reszta-bez-
  tlumacza.md` ma 24 wypełnione `PL:`; w magazynie wszystkie 27 adresów
  `id=-1` w `StoryData/` jest po Tłumaczu (0 wpisów AI w fabule) —
  E-149 nie podawał tego rozbicia dla v61.
- **Skan paczki:** 0 niedomkniętych „ w dymkach i komentatorach,
  0 przeciekających etykiet; hangul w polach `content` tylko w 5 polach
  (2 komentarze reżyserskie, 3 `<ruby=…>`) — jak w E-125/E-147.
- **Dysk:** pliki v61 i v66 są w folderze kanału; ich rozmiary i sumy
  SHA-256 z metadanych Dysku są zgodne z odtworzeniem. Brak nowszych
  plików `LCB_*` po E-149 — nic nowego nie czeka na import.
- **Poprawki dokumentacji z audytu:** `docs/STATUS.md` wskazywał w
  „Następnym kroku” patch v55 i Czytanki v62 oraz scalenie PR #7 (już
  scalony, wydanie opublikowane); podsumowania na końcu `STATUS.md`,
  `ENVIRONMENT.md` i tabela w `WORKFLOW.md` opisywały usunięte `ci.yml`
  i build `27436545` — zaktualizowane do D-23 i buildu `27565855`.
- **Ograniczenia:** testu patcha v61 w grze nadal brak (po stronie
  właściciela); host pobierania assetów wydania jest niedostępny
  z piaskownicy (jak w E-147) — porównano rozmiary assetów i lokalne
  odtworzenie `build_release.py`.

## E-151 · 2026-12-24 · Zwrotka zbiorcza Tłumacza `LC_PL_2026-12-24.zip` — patch v62, Czytanki v67

- **Wejście:** `LC_PL_2026-12-24.zip` z Dysku (`16 701 302` B, SHA-256
  `5a281a6ee5dd79f8a0a798dfbc2729da8eb609ef7106d73f48f9b6c603c0c8eb`;
  MD5 zgodny z metadanymi Dysku) — paczka zbiorcza przesłana na prośbę
  właściciela po zmianie formatowania przekładów przez Tłumacza.
  Zawartość: `PL/` (baza: 66 scen + 102 widoki) i pięć delt wg buildów
  (`26917622`: 20 plików, `27030324`: 11, `27283367`: 28,
  `27436545`: 11, `27565855`: 20); kolejność importu wg `CZYTAJ_MNIE.md`
  Tłumacza. Baza wobec `LC_PL12`: 70 plików zmienionych, 56 identycznych,
  a 42 pliki scen bez odpowiednika w `LC_PL12` to dokładnie te, które
  E-142 pominął jako identyczne z wcześniejszymi zwrotkami.
- **Charakter zmian:** wg Tłumacza ujednolicenie wielkich liter w
  nazwach Umiejętności, pasywek, E.G.O i statusów; potwierdzone na
  magazynie po imporcie — zmienia się 4 679 wpisów i **każdy wyłącznie
  wielkością liter** (porównanie `casefold` równe), 0 dodanych/0 usuniętych
  adresów, `slowniki.json` i MANIFEST bez zmian.
- **Import (D-13, addytywnie):** `LC_PL14` (baza, 156 817 adresów,
  414 ostrzeżeń) + `LC_PL14.1`–`.4` (`starszy_pakiet`, jak odpowiedniki
  z `LC_PL12.x`) + `LC_PL14.5` (delta `27565855` bez `starszy_pakiet`:
  752 przełożone + 198 powtórzeń = 1 010 adresów, 3 ostrzeżenia o limicie
  — te same co w `LC_PL13`). Rejestr: 52 → 58 pozycji. Poprawki
  techniczne znaczników TMP jak w E-142 (2 elementy: `02_tozsamosc_02_
  Faust_a` 384 i `04_wrogowie_dymki_i_umiejetnosci_t` 8 — zamknięcia
  `</link></u></color>` zamiast `</color></link></u>`, treść bez zmian);
  bez nich importer odrzuca bazę (7 błędów LIFO).
- **Magazyn:** `rebuild_store.py --write` + `--check` bajt w bajt;
  225 plików zmienionych (4 679 wierszy wpisów).
- **Rozbieżność do decyzji właściciela:** baza `PL/` nie zawiera
  `05_muzyka_i_piosenki.md` (Tłumacz: „teksty piosenek celowo
  nieprzetłumaczone”). Import addytywny zostawia dotychczasowy przekład
  piosenek z `LC_PL12` (883 wypełnione `PL:`) w magazynie i paczce —
  usunięcie wymagałoby osobnej decyzji właściciela.
- **Patch v62:** `LCB_PL_Polski_27565855_v62.zip` — `7 449 264` B,
  SHA-256 `bddd869c45fb14300ba4108ad4353f8d463368d92e9742487181339785b0f599`,
  2 456 plików JSON (2 430 zmienionych), **`196 573 / 196 573`**,
  0 znaczników diagnostycznych; etykiety D-21 nadal „Wydarzenia” /
  „Systemowe”.
- **Czytanki PL v67:** 112 plików, `3 029 865` B, SHA-256
  `77f718c931492fa9b52c7305fbebd23a55f158928c01f5f2b2e49422a4ca470b`;
  wobec v66 zmienionych 57 plików (same linie z nazwami w nowym zapisie).
- **Testy:** `run_tests.py` 158/158, `check_repository.py` OK. Testu
  w grze nie było — patch v61 nie został przetestowany przed
  zastąpieniem go przez v62; do testu jest v62.

## E-152 · 2026-12-24 · Piosenki: decyzja właściciela (D-24) i weryfikacja

- **Decyzja właściciela:** piosenki przetłumaczył inny tłumacz i zostają
  dokładnie w wersji z poprzedniej paczki (`LC_PL12`); nie będzie nowych
  tłumaczeń piosenek. Zapisane jako **D-24** — rozstrzyga rozbieżność
  z E-151 (brak `05_muzyka_i_piosenki.md` w bazie `LC_PL14`).
- **Weryfikacja (bez zmian w magazynie i paczce):** `git diff` katalogu
  `tlumaczenie/pliki/BgmLyrics/` oraz plików `LobbyBGM*` między stanem
  sprzed `LC_PL14` (`db6819a`) a obecnym (`048d354`) jest pusty —
  17 plików, 662 wpisy, wszystkie ludzkie (`origin` brak), 0 AI.
  Patch v62 zawiera przekład piosenek z `LC_PL12` bez zmian
  (kontrola: `BgmLyrics_10948` id=0 „Araya wcale nie czeka.”).
- Import addytywny `LC_PL14`–`.5` z E-151 już spełnia D-24; przyszłe
  paczki zbiorcze bez pliku piosenek również ich nie usuwają.
  Opis `LC_PL14` w `zwrotki/REJESTR.json` doprecyzowany do D-24.

## E-153 · 2026-12-24 · Dwie usterki wyświetlania: długie nazwy zdolności i licznik wydarzenia

- **Wejście:** zgłoszenie właściciela po teście w grze (patch v62):
  (a) nazwy umiejętności dłuższe niż 26 znaków są ucinane lub niewidoczne
  (przykład: 3. umiejętność Ishmael ze Stowarzyszenia Liu) — właściciel
  upoważnił agenta do samodzielnego skracania takich nazw;
  (b) licznik wydarzenia na ekranie głównym pokazuje `8 d12 godz.`
  (zrzut właściciela) — brak spacji po „d”.
- **Ustalenia wstępne (a):** 3. umiejętność Liu Ishmael to „Cios Łokciem
  Wewnętrznej Bramy” (30 znaków; `Skills_personality-08` +
  `Skills.json`). Pomiar `visible_len` po magazynie: odrębnych nazw
  > 26 znaków — `Skills_personality` 143 (331 adresów),
  `Passives.json` (pasywki Tożsamości) 103, `Skills_Ego_Personality` 6,
  `Passive_Ego` 14, `Egos` 2, `Skills.json` 2; wrogowie/ANR (poza
  ekranem Tożsamości) kilkaset. Zakres skracania wymaga decyzji
  właściciela (pytanie zadane przed realizacją).
- **Ustalenia wstępne (b):** stringi formatujące mają spacje
  (`mainui_shop_remain_days_minutes` = `{0} d {1} godz.`,
  `battlepass_remain_time` = `Pozostało: {0} d {1} godz.`), ale baner
  wydarzenia składa licznik z fragmentów `remain_days` = `{0} d`
  i `remain_hours` = `{0} godz.` (KR `{0}일` + `{0}시간`, EN `{0}d` +
  `{0}h`) bez separatora w kodzie — odcisk ze zrzutu: spacja przed „d”
  i przed „godz.” jest, po „d” nie ma. Planowana poprawka: spacja
  końcowa fragmentu dni (i ew. godzin przed minutami).
- Mechanizm realizacji zależny od decyzji właściciela co do zakresu
  (a); kandydat: wyjątki `w_paczce` z rejestru `uwagi_tlumacza.json`
  (wzór D-21) albo zwrotka poprawek D-13. Bez testu w grze do czasu
  wydania poprawki.
- **Decyzja właściciela co do zakresu:** poprawka (a) dotyczy wyłącznie
  aktywnych umiejętności odpalanych podczas walki (nazwa ciosu nad
  uczestnikiem walki, ucinana po 26 znakach) — **wszystkich** rodzin
  `Skills*` (Tożsamości, E.G.O, wrogowie, Anomalie, asysta); pasywki
  bez zmian. Skrócenia tylko w grze (wyjątki `w_paczce`, wzór D-21);
  Czytanki PL zostają przy pełnych nazwach Tłumacza.
- **Realizacja:** 450 odrębnych nazw (860 adresów we wszystkich plikach
  `Skills*`) skróconych przez agenta do ≤ 26 znaków (zachowany sens
  i styl Tłumacza; np. „Cios Łokciem Wewnętrznej Bramy” → „Cios Łokciem
  Bramy”) + fragment `remain_days` ze spacją końcową — łącznie 861
  nowych wpisów w `wiedza/uwagi_tlumacza.json` (mechanizm D-21:
  `w_paczce`, limit 26; magazyn i Czytanki bez zmian). Decyzja: **D-25**.
- **Weryfikacja w paczce:** kontrola wszystkich 6 405 nazw umiejętności
  w ZIP-ie — 0 dłuższych niż 26 znaków; `ShopUI remain_days` =
  `{0} d ` (z końcową spacją). Hipoteza składania licznika z fragmentów
  potwierdzona kształtem wyniku (pojedynczy string formatujący miał
  spacje już wcześniej).
- **Patch v63:** `LCB_PL_Polski_27565855_v63.zip` — `7 444 224` B,
  SHA-256 `4337ef53e29666e404ba6cdcf0837112a2937ed10048e0ccba0582fdb7c25a66`,
  2 456 plików JSON (2 430 zmienionych), `196 573 / 196 573`
  (Tłumacz 195 710 + AI 863 = 861 nowych wyjątków + 2 etykiety D-21),
  0 znaczników diagnostycznych. Czytanki PL **bez zmian (v67)**:
  snapshot Czytanek buduje paczkę z nową flagą `--no-exceptions`
  (`build_lang.py`/`build_czytanki.py`, test `test_label_exception_…`),
  więc pełne nazwy Tłumacza zostają w Czytankach; `build_release.py
  --sprawdz-czytanki` odtwarza v67 bajt w bajt (SHA-256
  `77f718c9…0470b`) i patch v63 bajt w bajt.
- **Testy:** `run_tests.py` 158/158, `check_repository.py` OK.
  Testu w grze nie było — do testu jest v63 (nazwy nad uczestnikami
  walki i licznik „8 d 12 godz.” na ekranie głównym).

## E-154 · 2026-12-24 · Zapis tytułowy fraz-nazw umiejętności

- **Uwaga właściciela:** nazwa „To co, robimy skok?” (3. umiejętność
  Rodion, `Skills.json` id `1090503`) jest zapisana jak zwykłe zdanie,
  nie jak nazwa techniki — sąsiednie nazwy są tytułowe („Ściskanie
  Wibracyjne”). Zmienić należy też pozostałe takie przypadki.
- **Reguła właściciela:** tam, gdzie nazwa jest frazą (etykietą
  techniki) — wielkie litery według konwencji po `LC_PL14`; pełne
  zdania i kwestie mówione zostają bez zmian; spójniki i przyimki
  (`i`, `w`, `z`, `na`, `się`, `dla`, `do`, …) zostają małe.
- **Audyt:** wszystkie `.name` umiejętności gracza (Tożsamości,
  E.G.O, asysta, `Skills.json`, Tutorial — 3 086 nazw) przeanalizowane
  z oryginałami KR/EN: 270 odrębnych tekstów z małą literą wyrazu
  znaczącego w środku. Po klasyfikacji frazami jest **120 odrębnych
  nazw (262 adresy)** — np. „Pijacki sen, rozkołysane fale”,
  „Walka obezwładniająca T Corp.”, „Zatopienie w studiach”,
  „Pożyczony czas”, „Sekwencja wsparcia i kontroli kuriera”.
  Zdania/kwestie bez zmian (m.in. „To co, robimy skok?”, „To tylko…
  strategiczna przerwa!”, „Polu! Daj czadu!”) oraz nazwy obce
  (włoskie/francuskie/hiszpańskie w poprawnym lokalnym zapisie).
  Wrogowie i Anomalie poza zakresem — osobny audyt na życzenie.
- **Realizacja (plan):** wyjątki `w_paczce` rodzaju `wielkosc_liter`
  w `wiedza/uwagi_tlumacza.json` (rozszerzenie mechanizmu D-21/D-25):
  magazyn bez zmian (pełny tekst Tłumacza), forma tytułowa w grze
  i w Czytankach; przy nakładce ze skróceniem D-25 (89 adresów)
  w grze wygrywa krótka forma, w Czytankach pełna tytułowa.
  Decyzja właściciela: **D-26**. Bez testu w grze do czasu wydania.
- **Realizacja:** 262 nowe wpisy rodzaju `wielkosc_liter` w
  `wiedza/uwagi_tlumacza.json` (razem 1 125 uwag); `label_exceptions()`
  i nowy `title_exceptions()` w `tools/package_views.py`; `build_lang.py`
  stosuje tytuły przed skróceniami (tryby `all`/`wielkie`/`none`, flaga
  `--tylko-wielkie-litery` dla snapshotu Czytanek w `build_czytanki.py`);
  magazyn bez zmian (`rebuild_store.py --check` bajt w bajt). Test
  `test_title_exception_modes`. Przykład: „To co, robimy skok?” bez zmian;
  „Zatopienie w Studiach”, „Pożyczony Czas”, „Walka Obezwładniająca
  T Corp.” (w grze krótka forma D-25) tytułowo.
- **Wydanie:** patch **v64** `LCB_PL_Polski_27565855_v64.zip` —
  `7 444 242` B, SHA-256 `62afaf3c…1814`, `196 573 / 196 573`;
  w paczce zweryfikowano 262/262 adresów tytułowych (przy nakładce
  krótka forma D-25), 0 nazw umiejętności > 26 znaków. Czytanki PL
  **v68** `LCB_Czytanki_PL_2026-12-24_v68.zip` — `3 029 954` B,
  SHA-256 `5e067000…568f` (112 plików; zmienione 12 plików
  `plik_ID_PL`, 112 nagłówków; pełne nazwy tytułowe, bez skróceń D-25).
- **Testy:** `run_tests.py` 159/159, `check_repository.py` OK.
  Testu w grze nie było — do testu jest v64 (nazwy nad uczestnikami
  walki; „To co, robimy skok?” celowo bez zmian).

## E-155 · 2026-12-31 · Aktualizacja gry `27565855` → `27648395` ze Zbieracza

- **Wejście:** `LCB_DANE_20261231_211755_54f5fe.zip` z Dysku właściciela
  (folder „Limbus Company”), `19 555 367` B, SHA-256
  `366876518f46a5457bbba7dde5a065bce39c748f33fc8017bcf5d13c4c5ed5df`
  (zgodna z metadanymi Dysku); walidator `passed` — 0 problemów,
  0 pominiętych, 7 443 pliki Localize (en 2 448, kr 2 491, jp 2 504),
  build Steam **27648395** (poprzednio 27565855).
- **Plan:** audyt różnic względem rewizji `e876067` (indeks buildu
  27565855), `import_data` → nowy `index/`, przebudowa magazynu,
  pakiet przyrostowy dla Tłumacza na Dysk, patch **v65** i Czytanki
  PL **v69** z pełnymi kontrolami. Bez testu w grze do czasu wydania.
- **Audyt:** `kr` +1 plik (`AbnormalityGuideBookUI`), liście
  +19 / −0 / 10 zmienionych; `en` +1 plik, +19 / −0 / 5; dotknięte
  8 plików widoków (31 adresów liści), 0 scen fabuły. StaticData bez
  zmian (lustro OpenLethe `281f0bf9`).
- **Magazyn:** `171 727 → 171 717` adresów (Tłumacz `165 571 → 165 561`,
  AI `6 156`): usuniętych 10 nieaktualnych (KR zmieniony:
  `AbnormalityGuides*` ×7, `LimtochessUI` ×3), 2 odświeżone `en_sha`
  przy zachowanym PL (`Passive_Ego` desc; nazwa `Skills_Abnormality_
  Mirror8-extreme` „Sąd” — EN: Judgement → Judgment). Przy okazji:
  `LC_PL13` i `LC_PL14.5` w `zwrotki/REJESTR.json` → `starszy_pakiet:
  true` (po aktualizacji gry paczki do buildu 27565855 są starsze;
  importer odrzucał w nich 2 zmienione linie EN). Wszystkie 1 125
  uwag właściciela (D-21/D-25/D-26) nadal aktywnych (KR bez zmian
  na tych adresach).
- **Pakiet przyrostowy:** `pakiet_przyrostowy_27565855_do_27648395.zip`
  — `74 426` B, SHA-256 `39cb52f7…47a147` (6 plików widoków,
  23 elementy puste + 2 wypełnione PL; sceny puste; `gap_items: 0`).
  Wgrany na Dysk właściciela do przekazania Tłumaczowi.
- **Patch v65:** `LCB_PL_Polski_27648395_v65.zip` — `7 446 187` B,
  SHA-256 `461c4c3a…b9ab71bb`, 2 457 plików JSON (2 430 zmienionych),
  `196 563 / 196 592` (Tłumacz 195 527 + AI 1 036; brakuje 19 nowych
  i 10 nieaktualnych liści — do czasu zwrotki Tłumacza gra pokazuje
  angielski), 0 znaczników diagnostycznych.
- **Czytanki PL bez zmian (v68):** przebudowa po imporcie odtwarza
  v68 bajt w bajt (SHA-256 `5e067000…568f`); te same teksty usunięte
  z magazynu występują w przewodnikach pod innymi adresami.
  Czytanki EN/KR również bez różnic.
- **Testy:** `run_tests.py` 159/159, `check_repository.py` OK,
  `rebuild_store.py --check` bajt w bajt, `build_release.py
  --sprawdz-czytanki` odtwarza patch v65 bajt w bajt. Testu w grze
  nie było — do testu jest **v65**.

## E-156 · 2026-12-31 · Nachodzące napisy slota przedmiotu („Skrzynka Enkefaliny”) — patch v66

- **Zgłoszenie właściciela (zrzut):** napis „Skrzynka Enkefaliny”
  nachodzi na sąsiedni licznik „Posiadane 15” — polska nazwa ma
  19 znaków, slot jest na miarę angielskiego oryginału
  „Enkephalin Box” (14). Polecenie: skrócić samodzielnie i dopisać
  do informacji przyrostowej dla Tłumacza.
- **Realizacja:** 3 adresy tej samej nazwy (przedmiot 301):
  `Items.json dataList[id=301].name`,
  `MainUIText.json dataList[id=mainui_main_enkephalin_Box].content`,
  `ShopUI.json dataList[id=enkephalin_box].content` — wyjątki `w_paczce`
  (mechanizm D-21, limit 14) z formą „Box Enkefaliny” w
  `wiedza/uwagi_tlumacza.json` (razem 1 128 uwag; sekcja uwag trafia
  do README każdego pakietu dla Tłumacza, w tym przyrostowego).
  Magazyn bez zmian; gdy Tłumacz skróci swój tekst do ≤14 znaków,
  wyjątek sam się wyłącza. Decyzja: **D-27**.
- **Patch v66:** `LCB_PL_Polski_27648395_v66.zip` — `7 446 186` B,
  SHA-256 `a113dfe6…35aaf0`, `196 563 / 196 592` (Tłumacz 195 524 +
  AI 1 039); w ZIP-ie zweryfikowano 3/3 adresów = „Box Enkefaliny”.
  Czytanki PL bez zmian (**v68**). Testy 159/159, `check_repository`
  OK, `build_release --sprawdz-czytanki` odtwarza v66 bajt w bajt.
  Testu w grze nie było — do testu jest **v66** (slot przedmiotu
  301 / waluty Enkefaliny).
