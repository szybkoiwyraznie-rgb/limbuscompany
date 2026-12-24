# Status

Stan na **2026-12-24** (E-133…E-149).

## Gdzie jesteśmy

- **E-149 (2026-12-24): zwrotka `LC_PL13`** do pakietu przyrostowego `27565855`
  zaimportowana w całości; **patch v61** (`196 573 / 196 573`), Czytanki PL
  **v66**, Czytanki EN/KR przywrócone i przebudowane (D-22). **Następny krok:**
  test v61 w grze i scalenie PR #7 (publikuje wydanie). Do ewentualnej poprawki
  Tłumacza: 3 teksty nieznacznie ponad limit (E-149).
- **E-148 (2026-12-24): aktualizacja gry do buildu `27565855`** — `index/`,
  magazyn i indeks fabuły odświeżone; **pakiet przyrostowy**
  `pakiet_przyrostowy_27436545_do_27565855.zip` (727 pustych pól `PL:` + 24
  elementy reszty), **patch v60** (`195 592 / 196 573`, krótkie etykiety menu,
  D-21) i Czytanki **v65**. Czytanki EN/KR usunięte (D-22). Zwrotka przyszła (E-149).
- **E-147 (2026-12-23): audyt PR #6** — paczka v59 i Czytanki PL v64 odtworzone
  z repozytorium, wydanie `pl-build-33-3958edc7` opublikowane. **Do decyzji
  właściciela:** (1) etykiety menu z E-140 znów są długie (przekład Tłumacza
  z `LC_PL12` nadpisał krótkie wpisy AI); (2) zatwierdzone Czytanki EN/KR
  (25 plików) są starsze niż obecne buildery.
- **E-146 (2026-12-17): automatyczna „reszta” w paczce przyrostowej** —
  `audit_update.py` dokłada do ZIP-a `reszta-bez-tlumacza.md`: liście fabuły
  bez przekładu Tłumacza (dziś 24 elementy / 27 adresów pokrytych tymczasowym
  AI). Plik ma format zwrotki (`źródło:`/`limit:`/`EN:`/`PL:`), więc powrót
  przetłumaczonej wersji to zwykły `import_zwrotki.py`; pola mówców, tytułów
  i miejsc są pomijane (renderuje je słownik). Zapowiedź właściciela: patch gry
  przychodzi jutro, a ten plik pojedzie już w jego paczce przyrostowej.
  Podgląd z dzisiejszego magazynu jest na Dysku w folderze kanału
  (`reszta-bez-tlumacza_2026-12-17.md`).
  Testy **157/157**.
- **Paczka do gry — patch v59 (100%):** `LCB_PL_Polski_27436545_v59.zip`
  (Dysk, folder kanału; `7 418 368` B, SHA-256 `5f07659e…48c1c1`, build Steam
  **`27436545`**): 2 451 plików JSON (2 425 zmienionych),
  **`195 581 / 195 581` = `100,000%`** — Tłumacz `195 554` + **AI `27`**
  (wiersze `dataList[id=-1]`: źródła dźwięków, etykiety odcinków, `title`,
  trzy kwestie bajki z prologu — E-145), fallback EN **`0`**, fabuła
  `88 107 / 88 134` (reszta to liście puste w źródle), 0 znaczników
  diagnostycznych. Czytanki bez zmian (v64).
- **E-145 (2026-12-17): domknięcie ostatnich 27 liści** — polecenie właściciela
  („przetłumacz te 27 liści i będziemy mieli 100%”); zwrotka AI
  `K27_resztki_id_minus_1` (24 elementy / 27 adresów), wyjątek od D-11
  udokumentowany w `LANG_FORMAT.md`; nowe opcje
  `export_zwrotka_ai.py --tylko-adresy/--dopusc-storydata` i raport
  `fallback_addresses` w `build_lang.py`. Testy **156/156**.
- **Paczka do gry — patch v58:** `LCB_PL_Polski_27436545_v58.zip` (Dysk,
  folder kanału; `7 418 494` B, SHA-256 `e9bd25ff…52db3`, build Steam
  **`27436545`**): 2 451 plików JSON (2 425 zmienionych), **`195 554 / 195 581`
  = `99,986%`** liści po polsku — **wszystkie z przekładu Tłumacza
  (`195 554`), AI `0`**, fallback EN `27` (techniczne znaczniki
  `dataList[id=-1].content`), fabuła `88 107 / 88 134` = `99,97%`, 0 znaczników
  diagnostycznych. Źródło: E-144 — słownik Tłumacza (mówcy, miejsca, model)
  wygrywa z wcześniejszymi wpisami AI; wobec v57 zmienione 26 plików /
  933 liście (nazwy mówców). Czytanki bez zmian (v64).
- **E-144 (2026-12-17): pierwszeństwo Tłumacza przed AI w buildzie** —
  polecenie właściciela; w `build_lang.py` kolejność: wpis Tłumacza → słownik
  Tłumacza → wpis AI → słownik AI → EN (helper `_glossary_wins`, cztery
  przebiegi słownikowe: fabuła, `ScenarioModelCodes`, `rpg_speaker`,
  `abdlg_teller`). Skutek: 6 156 liści AI z v57 (wyłącznie nazwy mówców)
  zniknęło z paczki — 870 nazw pokazuje teraz brzmienie Tłumacza
  (np. „Oglądający klient” zamiast „Klient Tylko Oglądający”). Magazyn bez
  zmian (`--check` bajt w bajt); Czytanki bez zmian — tych nazw w Czytankach
  nie ma. Test `test_human_glossary_overrides_ai_speaker_entries`,
  **156/156**.
- **Paczka do gry — patch v57:** `LCB_PL_Polski_27436545_v57.zip` (Dysk,
  folder kanału; `7 418 593` B, SHA-256 `4fa223d0…8fa266e`, build Steam
  **`27436545`**): 2 451 plików JSON (2 425 zmienionych), **`195 554 / 195 581`
  = `99,986%`** liści po polsku (Tłumacz **`189 398`**, AI `6 156` — już tylko
  nazwy mówców, fallback EN **`27`**), fabuła `88 107 / 88 134` = `99,97%`,
  0 znaczników diagnostycznych. Źródło: paczki przyrostowe **LC_PL12.1–LC_PL12.4**
  (E-143) — tym razem zaimportowane; wobec v56 (`194 765`, EN `816`) **+789 liści**.
- **E-143 (2026-12-17): paczki przyrostowe Tłumacza LC_PL12.1–.4** —
  `LC_PL_przyrostowe.zip` z Dysku (`573 239` B, SHA-256 `8c1aa36d…9e3a4`) ma
  cztery zwrotki przyrostowe wg buildów (`26917622` 20 plików, `27030324` 11,
  `27283367` 28, `27436545` 11 — ten ostatni to niezaimportowany dotąd pakiet
  `27283367 → 27436545` z E-132). Import `--allow-older-package`: 0 błędów,
  3 855 przetłumaczonych + 587 odziedziczonych powtórzeń; rejestr:
  `LC_PL12.1`–`.3` przed `LC_PL12` (starsze buildy tylko uzupełniają luki),
  `LC_PL12.4` po nim. Magazyn: MANIFEST adresów `170 021 → 170 810`
  (Tłumacz `160 581 → 164 654`, AI `9 440 → 6 156`), plików `2 416 → 2 425`;
  `rebuild_store --check` bajt w bajt. Po angielsku zostało 27 liści — 21 to
  techniczne znaczniki `dataList[id=-1].content` (`Episode S0_1`, `Thwack`),
  których paczka nie zawiera, 2 nazwy mówców RPG i 4 nazwy bez wpisu
  w słowniku. Testy 155/155.
- **Czytanki PL v64:** `LCB_Czytanki_PL_2026-12-17_v64.zip` — 112 plików MD,
  `3 025 161` B, SHA-256 `4e4a085c…19fb0b`, na Dysku obok v63; 25 plików
  zmienionych wobec v63 (fabuła Canto IX/X, Notatki Dantego, META,
  deploymenty), reguła E-141 zachowana — E-143.
- **Paczka do gry — patch v56:** `LCB_PL_Polski_27436545_v56.zip` (Dysk,
  folder kanału; `7 434 295` B, SHA-256 `b22132dd…0af79b000a4d`, build Steam
  **`27436545`**): 2 451 plików JSON (2 420 zmienionych), **`194 765 / 195 581`
  = `99,58%`** liści po polsku (Tłumacz **`185 228`**, AI `9 537`, fallback
  EN `816`), fabuła `87 655 / 88 134` = `99,46%`, 0 znaczników
  diagnostycznych. Źródło: zwrotka **LC_PL12** (E-142) — pełne tłumaczenie gry;
  wobec v55 (`176 224 / 195 421`, Tłumacz `101 198`, AI `75 026`) **+18 541
  liści**.
- **E-142 (2026-12-17): zwrotka Tłumacza LC_PL12 — pełne tłumaczenie gry** —
  `LC_PL12.zip` z Dysku (`16 040 814` B, SHA-256 `1e4db3c4…bf348`) ma 169
  plików (96 scen, 73 widoki); import `--allow-older-package`: **129 942
  przetłumaczone + 27 560 odziedziczonych powtórzeń**, 160 581 adresów,
  0 błędów, 389 ostrzeżeń (w tym 99 pozycji ze zmienionym tekstem źródłowym
  — zachowane dotychczasowe przekłady). W repozytorium 127 plików (47 nowych,
  80 zmienionych; 42 identyczne pominięte): Canto IX b–c, Walpurgisnacht 8
  i 10, Intervallo VII ×2, Canto X a–b, słownik bojowy, dary E.G.O, piosenki,
  tryb RPG Canto X, Loch Lustra, UI, sklep, samouczki, wydarzenia sezonowe.
  4 elementy w 3 plikach dostały poprawkę znaczników TMP (`</link></u></color>`,
  `</size></style>`) bez zmiany treści. Magazyn z rejestru bajt w bajt:
  MANIFEST adresów `152 015 → 170 021` (Tłumacz `79 468 → 160 581`,
  AI `72 547 → 9 440`), plików `2 241 → 2 416`. Testy 155/155.
- **Czytanki PL v63:** `LCB_Czytanki_PL_2026-12-17_v63.zip` — 112 plików MD,
  `3 033 621` B, SHA-256 `640d3e8c…9defe3`, na Dysku obok v62; wszystkie
  6 serii przebudowane z magazynu LC_PL12 (polski zastąpił fallback EN
  w fabule, E.G.O, ID, META i deploymentach); reguła E-141 zachowana — E-142.
- **Wydania w GitHub Releases (D-17, E-124):** `.github/workflows/release.yml`
  publikuje paczkę, Czytanki PL, `PL_COVERAGE.json` i `SHA256SUMS.txt` po
  każdym scaleniu do `main` i na żądanie (Actions → *Wydanie* → *Run
  workflow*); PR do `main` tylko buduje. Wydania **`pl-build-2-c364e53f`**
  (pierwsze, E-124/E-125) i **`pl-build-17-d5a75060`** (Latest, E-133) są
  opublikowane; audyt E-134 odtworzył z repozytorium ich paczkę
  (`7 625 632` B) i Czytanki (`3 051 672` B) **bajt w bajt**.

- **Paczka do gry — patch v55:** `LCB_PL_Polski_27436545_v55.zip` (Dysk,
  folder kanału; `7 614 365` B, SHA-256 `280465dd…9f89`): etykiety powiadomień
  w menu głównym skrócone do szerokości zakładek — `Wydarzenia` i `Systemowe`
  (wcześniej 20-znakowe „Ogłoszenia Wydarzeń” nachodziło na sąsiednią
  zakładkę); w pakiecie dla Tłumacza te dwa sloty mają jawny
  `limit: do 12 znaków` (`NARROW_SLOTS`), a w README obu pakietów
  (pełnego i przyrostowego) sekcja „Uwagi do przekładu (poza zmianami
  w grze)” z `wiedza/uwagi_tlumacza.json` — E-140. Poza tym bez zmian wobec
  v54 (te same `176 224 / 195 421` liści, Czytanki bez zmian — v61).
- **Paczka do gry — patch v54:** `LCB_PL_Polski_27436545_v54.zip` (Dysk,
  folder kanału; `7 614 372` B, SHA-256 `481148cf…8491`, build Steam
  **`27436545`**): 2 443 pliki JSON, `176 224 / 195 421` = `90,18%` liści po
  polsku (Tłumacz `100 608` → **`101 198`**, AI `75 616` → `75 026`; wobec
  v53 bez zmian liczby przetłumaczonych liści — przewodniki Anomalii były już
  po polsku, teraz w przekładzie Tłumacza), 0 znaczników diagnostycznych.
  Źródło: zwrotka **LC_PL11** (E-138).
- **Paczka do gry — patch v53:** `LCB_PL_Polski_27436545_v53.zip` (na Dysku
  w folderze kanału; `7 625 632` B, SHA-256 `0652f5be…94fc`, build Steam
  **`27436545`**): `2 443` pliki JSON, **`176 224 / 195 421` = `90,18%`**
  liści po polsku (Tłumacz `100 608`, AI `75 616`, EN `19 197`; wobec v52
  `153 234 / 195 187` = `78,51%` — z tego na tym buildzie przed zwrotką
  LC_PL10 było `153 223`), fallback EN dla reszty, 0 znaczników
  diagnostycznych. Zbudowana z repozytorium (`build_lang.py`). Wcześniej:
  v52 `LCB_PL_Polski_27283367.zip` (`7 675 477` B, SHA-256 `0597f7f7…b096`).
- **E-132 (2026-12-17): aktualizacja gry do buildu `27436545`** — ZIP-a
  właściciela zwalidowany (0 problemów) i zaimportowany do `index/`
  (`kr` 2485 plików, `en` 2442; StaticData bez zmian); audyt `27283367` →
  `27436545`: 261 adresów liści w 20 plikach widoków i `StoryData/S633B`,
  zachowane 130 907 tłumaczeń (56 752 ludzkie / 74 155 AI), 14 nieaktualnych
  (zmieniony tekst źródłowy) + 12 osieroconych. Magazyn odtworzony z rejestru
  po oznaczeniu wpisów **B02** i **B05** jako `starszy_pakiet` (E-120):
  −16 adresów, 10 podmienionych na wcześniejszy przekład zgodny ze źródłem,
  `rebuild_store --check` bajt w bajt; indeks fabuły przebudowany. Pakiet
  przyrostowy dla Tłumacza `pakiet_przyrostowy_27283367_do_27436545.zip`
  (`42 099` B, SHA-256 `6789b543…606c`) na Dysku w folderze kanału. Testy
  141/141; Czytanki przebudowane i wydane jako **v56** (3 pliki: opis pasywy
  „Gdy wsłucham się w siebie…” bez nieaktualnego przekładu — fallback EN,
  spis META Notatek Dantego 283, nowe hasła zestawu 15); paczka do gry v52
  bez zmian — nowa dopiero po zwrotce Tłumacza (D-13).
- **E-133 (2026-12-17): zwrotka Tłumacza LC_PL10** — ze ściągniętego
  `LC_PL10.zip` w repozytorium **57 plików** (15 nowych scen fabuły od
  Canto VII b do Canto IX a, historie 12 Grzeszników, widoki Tożsamości,
  jednostki wsparcia, wydarzenia, komentatorzy, Notatki Dantego; 65 plików
  identycznych pominiętych), wpis w rejestrze ze `starszy_pakiet` (jak
  LC_PL1…LC_PL9): import **43 204 adresów** (36 761 przetłumaczonych +
  6 585 odziedziczonych powtórzeń), **1 149 adresów AI zastąpionych
  przekładem Tłumacza**, 0 błędów, 28 ostrzeżeń (23 pominięte z PL — 21 z nich
  to wyłącznie hanja, magazyn ma tekst Tłumacza; 2 bez pokrycia w magazynie do
  uzupełnienia z pakietu przyrostowego, 1 EN-referencja, 3 ruby-hangul,
  1 limit). Magazyn: +266 nowych plików (17 379 adresów), 130 zmodyfikowanych
  (+3 719 nowych, 154 zmienionych, 117 ai→tlumacz), MANIFEST przetłumaczonych
  **130 917 → 152 015** (Tłumacz 56 752 → 78 878, AI 74 165 → 73 137);
  `rebuild_store --check` bajt w bajt. Paczka do gry **v53** i Czytanki **v57**
  przebudowane; testy 141/141. Szczegóły: E-133 w EXPERIMENT_LOG.
- **Czytanki PL v56:** `LCB_Czytanki_PL_2026-12-17_v56.zip` (na Dysku, obok
  v55; `3 120 703` B, SHA-256 `85939c85…be77`) — 112 plików MD w 6 seriach;
  wobec v55: aktualizacja danych gry `27436545` — opis pasywy „Gdy wsłucham
  się w siebie…” bez nieaktualnego przekładu (fallback EN), nowe hasła Notatek
  Dantego (zestaw 15) — E-132.
- **Czytanki PL v57:** `LCB_Czytanki_PL_2026-12-17_v57.zip` (na Dysku, obok
  v56; `3 051 672` B, SHA-256 `6f8f05d9…f077`) — 112 plików MD w 6 seriach;
  wobec v56: zwrotka Tłumacza LC_PL10 — 46 plików: fabuła od Intervallo V
  (m.in. 21 scen Intervallo V wcześniej po angielsku, Canto VII b – Canto IX a
  po polsku), historie wszystkich 12 Grzeszników, pliki ID/E.G.O, deploymenty,
  spis META — E-133.
- **Czytanki PL v58:** `LCB_Czytanki_PL_2026-12-17_v58.zip` — 112 plików MD
  w 6 seriach; wobec v57 tylko seria deploymentów (pozostałe 5 serii bajt
  w bajt bez zmian): każda karta przeciwnika ma w tabeli wiersz **Cechy**
  (tagi jak w grze — `unitKeywordList` + `associationList`, nazwy z
  `UnitKeyword_<KOD>`; 1 063 karty, w tym 710 z nazwanymi tagami), a pod
  opisem Anomalii **Dziennik obserwacji** (`AbnormalityGuides*`: kod i nazwa,
  wpisy `storyList` po kolei, poszlaka — 114 bloków w 21 plikach) — E-136.
- **Czytanki PL v59:** `dist` → Dysk (folder kanału, obok v58) — 112 plików
  MD; wobec v58 tylko seria deploymentów: każda karta Anomalii ma pod Cechami
  wiersz **Klasa zagrożenia** (`ZAYIN`/`TETH`/`HE`/`WAW`/`ALEPH` z pola
  `classType`, 569 kart w 28 plikach) — E-137.
- **Czytanki PL v62:** `LCB_Czytanki_PL_2026-12-17_v62.zip` — 112 plików MD,
  `3 140 047` B, SHA-256 `b93f87dd…8740`, na Dysku obok v61; wobec v61 tylko
  seria deploymentów: w wpisach Dziennika obserwacji **jedno `\n` na wiersz**,
  bez wolnych wierszy (178 wpisów w 32 plikach, 0 pustych linii w opisach) —
  E-141. Patch do gry bez zmian (v55).
- **Czytanki PL v61:** `LCB_Czytanki_PL_2026-12-17_v61.zip` — 112 plików MD,
  `3 140 179` B, SHA-256 `b88663ec…30f3`, na Dysku obok v60; wobec v60 tylko
  seria deploymentów: **klasa zagrożenia poza tabelą**, w wierszu pod nazwą
  Anomalii (`WAW · F-04-03-04` — klasa z `classType` i kod wpisu Kompendium,
  jak w kartach E.G.O; 569 kart w 28 plikach, 80 z kodem, 489 z samą klasą),
  także przy `Lobotomy E.G.O::…` — E-139. Patch do gry bez zmian (v54).
- **Czytanki PL v60:** `LCB_Czytanki_PL_2026-12-17_v60.zip` — 112 plików MD,
  `3 141 678` B, SHA-256 `894520d4…f309`, na Dysku obok v59; wobec v59 tylko
  seria deploymentów (pozostałe 5 serii bajt w bajt): pod kartami Anomalii
  dzienniki obserwacji w przekładzie Tłumacza z LC_PL11 — 21 plików, 591
  adresów w 24 tabelach `AbnormalityGuides*` — E-138.
- **Listy jednorazowe Prolog – Canto IV (E-136, E-138):**
  `LCB_Dzienniki_Anomalii_Prolog-Canto_IV.md` (`68 187` B — 49 Anomalii:
  31 dzienników odświeżonych z LC_PL11, 9 odsyłaczy „Ten sam dziennik co …”,
  9 „Brak dziennika w danych gry.”; Cechy i klasy zagrożenia bez zmian) oraz
  bez zmian `LCB_Cechy_przeciwnikow_Prolog-Canto_IV.md` (`4 870` B).
- **Plik E.G.O (E-126):** 12 plików `czytanki/plik_EGO_PL` — karty z sekcjami
  `Przebudzenie` / `Erozja` / `Wariant inscenizacyjny` / `Wymiana umiejętności`
  i **pasywkami** z `awakeningPassiveList` (129 sekcji w danych dla 123 kart;
  w Czytankach 124 nagłówki dla 118 kart katalogu; wcześniej brak —
  `build_ego.py` szukał pasywki pod id karty zamiast pod id pasywki), z
  wymaganiami, `flavor` (2 w danych) i `summary` jako *Skrót*. Karty „연출 전용”
  nie są osobnymi wpisami katalogu: ich skill `…12` stoi pod kartą bazową jako
  wersja inscenizacyjna. Testy `tests/test_build_ego.py` (+4).
- **Kwestie bojowe kart E.G.O (E-127):** pod nazwą i podtytułem każdej karty
  stoi blok `*Kwestie bojowe tej karty:*` z liniami z `EGOVoiceDig`
  (**Aktywacja E.G.O** / **Erozja E.G.O** / **Wyzwolenie E.G.O** / **E.G.O
  w szale**), a nie zbiorcza sekcja na końcu pliku. 118 kart z kwestiami,
  321 linii w 12 plikach; wiersze `Voice_EGO_Common_998` przypisane po id
  karty do Grzesznika-właściciela, a wiersze bez id karty są pomijane —
  każda kwestia musi być przypisana do karty, inaczej nie ma jej w Czytankach
  wcale (D-20, E-135). Testy `tests/test_build_ego.py` (+1); Czytanki
  przebudowane i wydane jako **v51** (ZIP na Dysku).
- **Nazwy wydarzeń po Tłumaczu (E-128, D-18):** w przydziale pod tytułem
  Identity i E.G.O nawias wydarzenia bierze tytuł rozdziału z języka czytanki
  zamiast nazwy z angielskiego ogłoszenia (`Season 2: Reminiscence [M.O.R.Z.E.]`,
  `[Czas zabijania czasu]`, `[Poświęcić ciało, by zmiażdżyć kości]`…), powtórki
  bez wyróżnika, Special Attendance Check Event →
  `[Specjalne Wydarzenie Listy Obecności]` (nazwa AI do potwierdzenia przez
  Tłumacza). Nazwy w zapisie tytułowym (E-129): wielka litera na każdym słowie,
  mała na spójnikach i przyimkach, skróty i wersaliki nietknięte. 46 jednostek
  (31 Tożsamości, 15 E.G.O), 23 pliki PL; wersje EN/KR bez zmian. Testy
  `test_event_titles_follow_the_translator` i `test_title_case_of_event_names`;
  Czytanki przebudowane i wydane jako **v53**.
- **E-131 (2026-12-12): tagi w wierszu pod tytułem** — E.G.O dostają tag
  (źródło, `abName`) obok typu (`TETH · Spalona Dziewczynka · Season 1:
  Orientation`; karty podstawowe bez tagu), a tagi Identity stoją przy
  przydziale (`Standard · Limbus Company, LCB`) i znikają z tabel (wiersz
  „Tagi” parametrów, kolumna katalogu); testy 141/141; wydanie **v55**.
- **Czytanki PL v55:** `LCB_Czytanki_PL_2026-12-12_v55.zip` (na Dysku, obok
  v54; `3 120 565` B, SHA-256 `505b718b…1829`) — 112 plików MD w 6 seriach;
  wobec v54: tagi kart E.G.O i Tożsamości w wierszu pod tytułem (E-131).
- **E-130 (2026-12-12): typ karty E.G.O** w wierszu pod tytułem każdej karty
  `ego_*` (`ZAYIN · Standard`, `WAW · Season 4: …`), z `egoType` StaticData,
  zapis grą; katalog bez zmian; test +1 → 141/141; wydanie **v54**.
- **Czytanki PL v54:** `LCB_Czytanki_PL_2026-12-12_v54.zip` (na Dysku, obok
  v53; `3 121 707` B, SHA-256 `76db905d…eeae1`) — 112 plików MD w 6 seriach;
  wobec v53: typ karty E.G.O w wierszu pod tytułem każdej karty `ego_*` (E-130).
- **Czytanki PL v53:** `LCB_Czytanki_PL_2026-12-12_v53.zip` (na Dysku, obok
  v52; `3 120 650` B, SHA-256 `78cf9183…5791`) — 112 plików MD w 6 seriach;
  wobec v52: nazwy wydarzeń w zapisie tytułowym (E-129).
- **Czytanki PL v52:** `LCB_Czytanki_PL_2026-12-12_v52.zip` (na Dysku, obok
  v51; `3 120 608` B, SHA-256 `3391a52e…6cead`) — 112 plików MD w 6 seriach;
  wobec v51: polskie nazwy wydarzeń w przydziale ID/E.G.O (E-128).
- **Czytanki PL v51:** `LCB_Czytanki_PL_2026-12-12_v51.zip` (na Dysku w
  folderze kanału, obok v50; `3 120 793` B, SHA-256 `f94c8cb9…f2ab`) — 112
  plików MD w 6 seriach; wobec v50: kwestie bojowe pod kartami E.G.O
  z etykietami sytuacji (E-127), pozostałe serie bez zmian.
- **Czytanki PL v50:** `LCB_Czytanki_PL_2026-12-12_v50.zip` (Dysk, `3 118 476`
  B) — 112 plików MD w 6 seriach; wobec v49: plik E.G.O z pasywkami kart
  i rozdzielonymi wariantami (E-126), pozostałe serie bez zmian.
- **Czytanki PL v49:** `LCB_Czytanki_PL_2026-12-11_v49.zip` — 112 plików MD w
  6 seriach (fabuła, plik ID, E.G.O, META, Historie Grzeszników, deploymenty),
  jedno polecenie `build_czytanki.py`. W Gicie także fabuła i plik ID EN/KR.
  Pod tytułem każdego profilu Identity i karty E.G.O — przydział w grze
  (`Standard` / `Season N: nazwa [wydarzenie]` / `Walpurgisnacht - N`; D-16,
  E-121, E-122).
- **Magazyn przekładów (`tlumaczenie/`):** `2 241` plików, **`78 878` wpisów
  Tłumacza** (zwrotki `LC_PL1`–`LC_PL10`: fabuła od Prologu do Canto IX a,
  w tym Intervalla I–VI i opowiadania, historie Tożsamości, akta
  Grzeszników, widoki rozdziałów/interfejsu, kwestie i karty Tożsamości,
  umiejętności i pasywki Tożsamości, E.G.O, wrogów i Anomalii, przewodnik
  Anomalii, mówcy, wydarzenia interaktywne i wydarzenia Anomalii,
  komentatorzy bitwy, dymki wrogów) i **`73 137` wpisów AI**
  (`"origin": "ai"`), `1 272` mówców/tytułów/miejsc Tłumacza (+ `111` AI).
  Magazyn jest **pochodną `zwrotki/REJESTR.json`** (`P01-P50`, `LC_PL1`–`7`, `LC_PL7.1`, `LC_PL8`, `LC_PL9`,
  `LC_PL10`, `LC_PL11`, `LC_PL12`, `LC_PL12.1`–`LC_PL12.4`, `R01`, `K01`–`K05`, `B01`, `B02`, `K06`–`K11`, `B03`, `K12`–`K17`, `B04`, `K18`–`K23`, `B05`, `K24`, `K25`, `K26`, `LC_PL12`) — CI sprawdza zgodność bajt w bajt (D-13).
- **Audyt po pierwszym wydaniu (E-125):** wydanie `pl-build-2-c364e53f`
  odtworzone lokalnie bajt w bajt (oba ZIP-y), `rebuild_store.py --write`
  bez różnic, 0 adresów spoza `index/`, 0 pustych `PL:`, 0 hangul w treści
  przekładu (5 wpisów z hangul wyłącznie w tokenach: 2 komentarze
  `//효과연출…`, 3 `<ruby=…>`), 0 nieaktualnych `kr_sha256`. Poprawiona reszta terminów, której nie objęły
  reguły `K05`/`K06`/`K16`–`K18` — zwrotka **`K25`** (26 adresów AI:
  흐트러짐 → Przełamanie w nagłówkach i formach czasownikowych, 우울 →
  Przygnębienie, 인격 → Tożsamość, 수감자 → Grzesznik, 브랜드 매니저 →
  **Menedżer marki** jak u Tłumacza, 죄인의 방 → **Komnata Potępionych**);
  reguły `STAGGER` w `tools/korekta_ai.py` uzupełnione, tabela
  `paczki_ai/K25_reszty_po_regulach.tsv`.
- **Nomenklatura Tłumacza (E-090):** wpisy AI ujednolicone z jego archiwum
  roboczym `stan_pracy.zip` — `K03` nazwy R1 (882 adresy), `K04` przecieki
  etykiet (1 587), `K05` terminy (3 549: Przełamanie, Przygnębienie,
  Zazdrość, Zniekształcenie, Lochy Lustra, Lustrzana Kolej Refrakcyjna…);
  słownik agentów `paczki_ai/SLOWNIK_TERMINOW.md` przepisany (§1–§3 + tabela
  form wycofanych).
- **Pasywki przeciwników po polsku (E-091):** `B01` — 1 568 adresów AI, które
  fala 4 zostawiła 1:1 po angielsku (nazwy i opisy pasywek przeciwników i
  Anomalii, te same nazwy w Skills/Enemies/dymkach), tabela
  `paczki_ai/B01_nazwy_pasywek.tsv` (1 086 par KR+EN). Po angielsku w
  `Passive*` zostało 89 wpisów — celowo: nazwy francuskie/hiszpańskie/
  włoskie/łacińskie/sanskryckie/japońskie i „NOT FOR DISPLAY”.
- **Przeciwnicy i umiejętności po polsku (E-092):** `B02` — 1 199 adresów AI
  dotąd 1:1 po angielsku (nazwy i opisy przeciwników w `Enemies*`, nazwy,
  `abName` i opisy umiejętności w `Skills*`), tabela
  `paczki_ai/B02_przeciwnicy_umiejetnosci.tsv` (706 par KR+EN; Piastun z/ze …,
  Kolczasta Pętla, Bongi, Peccatula wg glosariusza Tłumacza).
- **Formy Tłumacza w pozostałych tekstach AI (E-093):** `K06` — 1 937 adresów:
  nazwy z `K03` przeniesione do opisów, misji, bannerów i tytułów historii
  (Dom Pająków, Bój odbić, Zaczarowana Kula, Czerwone Oczy, Słup
  Telegraficzny…), 370 warunków zdobycia Tożsamości odtworzonych z tytułów
  Tłumacza, usunięte 1 501 przecieków etykiet pakietu (`— opis skrócony] `…).
  Tabela reguł `paczki_ai/K06_nazwy_tlumacza_w_tekstach.tsv`
  (`tools/korekta_ai.py podmiany`). Wpisy zostają `origin: ai` — zwrotki
  Tłumacza je nadpiszą.
- **Komentatorzy bez nadmiarowych „ (E-094):** `K07` usuwa „ z 805 kwestii
  `BattleAnnouncerDlg`, które zaczynały się od niedomkniętego „ (zgłoszenie z
  gry; E-038 poprawiło wcześniej tylko `BattleSpeechBubbleDlg`). Tabela
  `paczki_ai/K07_cudzyslowy_komentatorow.tsv`, zakres `@BattleAnnouncerDlg/`.
- **Punkty wyboru i nazwy Anomalii (E-096):** karty Anomalii w deploymentach
  mają sekcję „Punkty wyboru” (`AbEvents`, indeks `abnormalityEventList`);
  `K08` daje 116 nazwom w Kompendium Anomalii i tytułach wydarzeń polską nazwę
  z `Enemies`, a `K09` poprawia komunikat wyniku 804701.
- **Angielskie nazwy własne w tekstach AI (E-097):** `K10` (203 adresy AI,
  tabela `paczki_ai/K10_angielskie_nazwy_w_tekstach.tsv`) wstawia w odmienionych
  formach Ród Ostrza, Klan Kurokumo, Motyl Splątanych Żywotów, Ćmę Szkarłatnego
  Płomienia, Morskie Koszmary, Zniekształconego Hohenheima i jego pasywki,
  Peccatula Zazdrości, Wstrząsową Stonogę itd.; Mżawka → Ślepy Deszcz. Teksty
  Tłumacza nietknięte.
- **Nazwy z koreańskiego — zasady a/b/c (E-098, D-14):** `K11` (262 adresy AI,
  tabela `paczki_ai/K11_zasady_kr_nazwy.tsv`) poprawia formy K10 i starsze:
  zapis fonetyczny → obca forma (Sea Terror, Seaborn, Harmony), znaczeniowe →
  polski (Piętno Morza Otchłani, Wielka Cisza, Pomocnik, Dłoń Świętego, Loch
  Umysłu, Ogień Kalpy, Postawa Dobycia, Cięcie Przestrzeni, Piekło na Ziemi,
  ::Motyl/::Kokon); 속성 = Atrybut zamiast „Afiniczności”. Teksty Tłumacza
  nietknięte.
- **Deploymenty: pełne lochy, narracja wydarzeń (E-099):** z map lochów
  (`dungeonMap` + nowa tabela `battle-dungeon`) 21 lochów (1-11, 2-19, 3-22,
  4-54, 5-39, 7-36, 8-20 i lochy wydarzeń) z wszystkimi walkami — 125 ze
  zwykłymi przeciwnikami (105 zwykłych, 20 trudnych), 105 z Anomaliami, 45 z
  bossami — wg pięter, sektorów i ścieżek, z nazwami pomieszczeń i kartami
  przeciwników. Punkty wyboru Anomalii: tylko narracja (bez id, cytatów „>”,
  znacznika imienia i komunikatów efektów; „Grzesznik” bez imienia).
- **Deploymenty: wydarzenia fabularne lochów (E-100):** wszystkie 124 węzły
  wydarzeń z map lochów (248 wydarzeń z ciągami dalszymi: 149 z wyborami,
  99 z testem monet) wplecione w przebieg lochu w miejscu na mapie — narracja,
  wybory, ich skutki fabularne, walki wynikające z wyboru (29) z falami
  (np. 1-11, piętro II, „Ludzka Ofiara”).
- **Jurodiwi i koreańskie notatki (E-101):** `K12` — 유로지비 według kanonu
  Tłumacza (Jurodiwi / Jurodiwy / Jurodiwych) zamiast Yurodiviye/Yurodivy w 28
  tekstach AI; `B03` — 4 opisy przeciwników Canto X pokazywane przez grę po
  koreańsku (Boss 4. piętra, Boss piętra B2/B3, Część potwora Czarnej Nici);
  Czytanki bez pasywek-zaślepek z notatką KR i z przynależnością z `UnitKeyword`.
- **Wydarzenia Anomalii (E-102):** punkty wyboru w walkach pokazują oba
  rodzaje wydarzeń — test monet (`AbEvents`) i zwykły wybór (`ActionEvents`,
  zapowiedź z `AbEvents`) — z ciągami dalszymi pod wydarzeniem; wszystkie 63
  wydarzenia walk obecne w Czytankach.
- **Lalka z Gliny Zagłady (E-103):** `K13` — 종말 토우 / 종말의 달력 jak w
  nazwach jednostek (Lalka z Gliny Zagłady, Kalendarz Zagłady) zamiast
  angielskich Clay Doll / Doomsday Calendar w 9 opisach pasywek i umiejętności.
- **Nazwy jednostek w tekstach AI (E-104):** `K14` — 462 teksty AI z
  angielskimi nazwami jednostek, części, Anomalii i Umiejętności: KR
  znaczeniowy → polska forma odmieniona (Świeca Kary, Wygarbowany Więzień,
  Strażnik, Biuro Klina…), KR fonetyczny → EN zostaje (Lobotomy E.G.O, Sous
  Chef, Punishing Burnishing Finishing, Single Kick).
- **Deploymenty chronologicznie (E-105):** pod każdym spotkaniem (etap,
  walka lochu, walka po wydarzeniu) pełne karty przeciwników tylko przy ich
  pierwszym wystąpieniu w danym Canto, dalej odsyłacz; warianty o tej samej
  nazwie i innych danych jako „(wariant N)”. `1 062` karty zamiast `2 129`.
- **Zwrotka Tłumacza LC_PL5 (E-106):** 78 plików (zbiorcza, z treścią
  LC_PL1–4), wpisów Tłumacza `11 934` → `24 708`: `12 770` tekstów AI
  zastąpionych (umiejętności wrogów/Anomalii 3 205, Tożsamości 1 612, pasywki
  wrogów/Anomalii 1 607, nazwy i opisy wrogów 1 425, mówcy 1 117…), 42
  poprawki we wcześniejszym przekładzie Tłumacza, 4 nowe adresy. **Do
  zrobienia:** Tłumacz nazywa część jednostek i Umiejętności inaczej niż AI
  (3 819 nazw o innym brzmieniu, 1 195 różniących się wielkością liter —
  Tłumacz pisze nazwy Umiejętności zdaniowo) — pozostałe teksty AI cytują
  dawne formy (co najmniej 222 teksty z cytatem „…”) → korekta AI do formy
  Tłumacza — zrobione w E-107.
- **Teksty AI zgodne z Tłumaczem (E-107):** decyzja Właściciela „Tłumacz
  decyduje”. `K15` — nazwy (2 363 adresy AI w 59 plikach: ten sam KR co wpis
  Tłumacza → jego przekład, 1 216 reguł; dawne nazwy AI w dłuższych tekstach →
  nazwy Tłumacza z odmianą, 360 reguł / 4 570 par; 45 reguł ręcznych: Ojciec /
  Uczeń / Uczennica Kciuka…, Morski Postrach, Wróżkowa Królowa…). `K16` —
  terminy (3 273 adresy w 45 plikach): Oparzenie, Drżenie, Rozerwanie,
  Ładunek, Przebicie, Uderzenie, E.G.O Gift, X Corp., Pycha / Przygnębienie /
  Żądza / Obżarstwo; 198 opisów wyborów według wzoru Tłumacza. Razem `5 573`
  wpisy AI w `459` plikach; przekład Tłumacza nietknięty, interpunkcja AI bez
  zmian. Słownik `paczki_ai/SLOWNIK_TERMINOW.md` zaktualizowany.
- **Zwrotka Tłumacza LC_PL6 (E-108):** 88 plików (zbiorcza, z treścią
  LC_PL1–5; nowe: Canto IV „The Unchanging” a/b, wrogowie i/o, wydarzenia
  Anomalii a/b, wydarzenia interaktywne a/c, komentatorzy bitwy a/b). Wpisów
  Tłumacza `24 708` → `36 737`: `8 829` tekstów AI zastąpionych (wydarzenia
  interaktywne 2 136, komentatorzy 1 950, dymki wrogów 1 557, wydarzenia
  Anomalii 1 634, kwestie E.G.O 699, kwestie Tożsamości 300, węzły etapów i
  lochów 272, wybory wydarzeń 161, dialogi Anomalii 120), `3 200` nowych
  adresów (fabuła Canto IV 3 076), 17 zmian w przekładzie Tłumacza. **Do
  decyzji:** Tłumacz zmienił kanon — Czerwone Trzewiki → **Różowe Trzewiki**,
  Morski Postrach → **Sea Terror**, Impreza z piniatą → **Pañata Party** — a
  38 tekstów AI ma jeszcze formy z K15 (Morski Postrach 24, Czerwone Trzewiki
  14) → korekta AI `K17` — zrobione w E-109.
- **Teksty AI zgodne z LC_PL6 (E-109, `K17`):** 112 adresów AI — Sea Terror
  (24, zamiast Morskiego Postrachu), Różowe Trzewiki (14), Sojusz Wyzwolenia
  Techniki (12), „Poświęcić ciało” (6), Ampułka rozpadu (5), ten sam KR co nowe
  wpisy Tłumacza (23); przy okazji poprawki K15: status „Barwiona Nić” zamiast
  „Farbiarni” (4), odmiana „Domu Towarowego / Domu Towarowym Sisyphe” (24).
- **Aktualizacja gry `27283367` (E-120):** paczka zbieracza
  `LCB_DANE_20261210_112353_a5f8c2.zip` zaimportowana do `index/`: `kr` +1 687
  liści / 148 zmienionych / 2 usunięte (powtórka Wiosennych szlifów, Lustro 8,
  `ProjectGSSpeech`, Tożsamości Meursault „Wataha Heishou - Przodownik Gałęzi
  Si” i Sinclair „Nocny Wędrowiec Pijanej Dłoni”, Notatki Dantego z Canto IX,
  `LimtochessUI`). Gra dopisała hanja do 61 nazw Tłumacza — wróciły jako
  „jego brzmienie + [漢字]”. Zwrotka AI `B05` (1 415 adresów w 33 plikach:
  wszystkie nowe teksty spoza fabuły) i `K24` (6 mówców/tytułów z nowych
  historii Tożsamości). Dla Tłumacza pakiet przyrostowy
  `pakiet_przyrostowy_27030324_do_27283367.zip` (5 scen, 6 pozycji słownika,
  24 pliki widoków, 1 547 pustych pozycji). Fabuła (362 linie) i 144 kwestie
  nowych Tożsamości czekają na Tłumacza / O-08.
- **Aktualizacja gry `27030324` (E-110, E-111):** pełna paczka zbieracza
  `LCB_DANE_20261203_132402_eb9261.zip` zaimportowana do `index/`: `kr` +199
  liści / 4 zmienione / 2 usunięte, `en` +203 / 79 zmienionych (Konstrukcja
  Schematów, boss Dyrektorka Marki Le Rouge, skórka UI, poprawki EN historii
  Tożsamości `P10117` i `P11217`). Przekład zachowany w 110 920 adresach, 2
  adresy zniknęły z gry; 4 teksty AI ze zmienionym KR i kwestia Tłumacza z
  nowym identyfikatorem (`battle_s3_10910_1_1-02`, jego brzmienie) wróciły w
  zwrotce AI `B04` (208 adresów w 12 plikach: wszystkie nowe teksty). Dla
  Tłumacza pakiet przyrostowy `pakiet_przyrostowy_26917622_do_27030324.zip`
  (2 historie Tożsamości + 9 plików widoków, 425 pustych pozycji). 8 pozycji
  rejestru AI (`P01-P50`, `R01`, `K05`, `K06`, `K10`, `K11`, `K15`, `K16`)
  oznaczonych `"starszy_pakiet": true`; poprawka importera — późniejsza
  korekta AI nie ginie przy starszym pakiecie.
- **Zwrotka Tłumacza LC_PL7 (E-112):** te same 88 plików co LC_PL6, 20
  uzupełnionych — 864 nowe przekłady (881 adresów z powtórzeniami), 0 zmian w
  dotychczasowym przekładzie. Nowe: 14 historii Tożsamości w całości (Yi Sang
  Trzonowiec / W Corp., Faust Zwei / Seven / Lobotomy E.G.O::Żal, Ryōshū
  W Corp., Hong Lu W Corp. / Hak, Heathcliff Seven, Ishmael i Sinclair Stocznia
  Trzonowiec, Rodion Dieci, Outis Trzonowiec, Gregor Zwei — 545 kwestii) i
  kwestie tych 14 Tożsamości (336 tekstów AI zastąpionych). Wpisy Tłumacza
  `36 736` → `37 617`, AI `74 392` → `74 056`.
- **LC_PL9 (E-118):** fabuła od Intervallo II „S.E.A.” do Canto VII „The
  Dream-Ending” a (19 nowych plików scen, Canto VII a w ok. 75%), historie
  wszystkich 12 Grzeszników (47 nowych historii Tożsamości), karty kwestii,
  mówcy i miejsca, Notatki Dantego, rozdziały i etapy — 18 593 wpisy (17 456
  nowych, 1 137 zastąpionych tekstów AI), 7 poprawek. K22: Ahab i Queequeg
  nieodmienne także w tekstach AI.
- **Krwiopijcy w tekstach AI (E-119):** K23 — resztki angielskich Bloodfiend
  / Kindred / Bloodbag (14 wpisów: przewodnik Anomalii Canto VII i Warp
  Express, pasywki wrogów) w formach Tłumacza: Krwiopijca, krewniak /
  krewniaczka, Bukłak Krwi (także zamiast „Wornik Krwi”); „Bloodbaskets” →
  „Koszyki Krwi” (Tłumacz nie ma formy — gra słów z „Bukłaki Krwi”).
- **Tagi Tożsamości (E-117):** pliki ID (Czytanki) podają w profilu i w
  katalogu tagi Tożsamości jak w grze (np. Meursault, Młodszy Brat Środkowego
  Palca: Palce, Środkowy Palec). K21: nazwy tagów i odwołania do nich w
  tekstach AI w formach Tłumacza (Krwiopijca, krewniak, Środkowy/Serdeczny
  Palec, Biuro Hak, Gwiazda Mądrości Ziemi…).
- **LC_PL8 (E-116):** historie i karty 8 kolejnych Tożsamości w przekładzie
  Tłumacza (Pierwszy oficer Pequoda Yi Sang, Młodsza Siostra Środkowego Palca
  Don Quixote, Zastępca kierownika LCCB Ryōshū, Młodszy Brat Środkowego Palca
  Meursault, Harpunnik Pequoda Heathcliff, Dyrektor Sekcji 4 Cinq Sinclair,
  Sekcja 4 Cinq Outis, Zastępca kapitana Piratów Dwóch Haków Gregor) — 587
  nowych przekładów; umiejętności Ryōshū z Sekcji 6 Seven: Slash / Upper Slash /
  Swash. K20: „Tożsamość Gregora / Sinclaira” w opisach AI.
- **K19 (E-114):** imiona mówców i tytuły w historiach Tożsamości po polsku
  (414 pozycji słownika `mowcy-i-miejsca.md`, których Tłumacz nie wypełnił —
  AI, `origin: ai`, wyjątek od D-13 na polecenie Właściciela). Tłumacz ma
  nadal `1 261` pustych pozycji tego słownika; jego wpis zawsze wypiera AI.
- **LC_PL7.1 i K18 (E-113):** korekta Tłumacza w 12 historiach Tożsamości (443
  linie: „dziecko” → imię/zaimek Grzesznika) oraz ujednolicenie 361 tekstów AI
  z tytułami Tożsamości i terminami Tłumacza (Tożsamość, Butler, Zabójca Rodu
  Ostrza, Wuthering Heights, „Południowa Sekcja N Stowarzyszenia X”, Kropka,
  Trzonowiec, Szef Zespołu Kontroli…; tabela
  `paczki_ai/K18_spojnosc_reczne.tsv`).
- **AI-tymczasowe:** paczki `P01`–`P87` (D-11) i fala 4 (D-13: komentatorzy,
  piosenki, dymki, dzienniki obserwacji, zdarzenia Anomalii, kwestie E.G.O,
  lore Notatek Dantego, RPGSystem 6 742/6 742, kwestie 76 Tożsamości do
  Canto V) — zakończone. Fabuła (`StoryData/`) ma 0 wpisów AI; fabuła
  jest wyłącznie dla Tłumacza (od LC_PL9 przełożona do Canto VII a).
- **Dane gry (`index/`):** Localize `kr`/`en` z paczki zbieracza (build
  `27436545`, `2 485`/`2 442` plików, E-132); StaticData z OpenLethe
  `281f0bf9` (2026-11-27, build `26917622` — nowszego commitu lustra nie ma;
  nowe Tożsamości z buildów po `26917622` nie mają więc jeszcze profili
  w plikach ID);
  od E-121 także tabela `ego` (przydział sezonowy kart E.G.O).
- **Pakiety dla Tłumacza na Dysku:** bazowy `plik_dla_tlumacza_v2.zip`
  (`26652290`, E-008) i przyrostowy
  `pakiet_przyrostowy_26652290_do_26917622.zip` (E-013) i
  `pakiet_przyrostowy_26917622_do_27030324.zip` (E-111) i
  `pakiet_przyrostowy_27030324_do_27283367.zip` (E-120) i
  `pakiet_przyrostowy_27283367_do_27436545.zip` (E-132).
- **Repozytorium:** decyzje `D-01`…`D-17` (otwarta `O-08`), 155/155 testów,
  CI Ubuntu + Windows × Python 3.11/3.12 (kontrola indeksu, testy, zgodność
  magazynu z rejestrem), wydania `release.yml` (D-17). Jedyna lista narzędzi: [WORKFLOW.md](WORKFLOW.md).

## Następny krok

1. **Właściciel:**
   - zainstalować i przetestować w grze patch v55 (build `27436545`, wobec v54:
     krótsze etykiety powiadomień w menu głównym („Wydarzenia” / „Systemowe”) — E-140; wobec v53:
     dzienniki obserwacji Anomalii w przekładzie Tłumacza — LC_PL11, E-138; wobec v52: zwrotka Tłumacza LC_PL10 — fabuła od Canto VII b do Canto IX a, historie 12 Grzeszników i widoki Tożsamości Tłumacza, pokrycie `176 224 / 195 421` = `90,18%` liści — E-133; wobec v51: nowe teksty aktualizacji — powtórka Wiosennych szlifów, Lustro 8, Tożsamości Heishou Meursault i Nocny Wędrowiec Sinclair, rozmowy Xichun i Sinclaira, Notatki Dantego z Canto IX — E-120; wobec v50: Bloodfiend / Kindred / Bloodbag w tekstach AI jako Krwiopijca / krewniak / Bukłak Krwi — K23, E-119; wobec v49: zwrotka Tłumacza LC_PL9 — fabuła Intervallo II–Canto VII a, 47 historii Tożsamości — E-118; wobec v48: nazwy tagów Tożsamości w formach Tłumacza — K21, E-117; wobec v47: zwrotka Tłumacza LC_PL8 — 8 historii i kart Tożsamości — E-116; wobec v46: imiona mówców i tytuły w historiach Tożsamości po polsku — E-114; wobec v45: korekty Tłumacza LC_PL7.1 w historiach Tożsamości i teksty AI z jego tytułami Tożsamości i terminami — E-113; wobec v44: zwrotka Tłumacza LC_PL7 — 14 historii Tożsamości i ich kwestie — E-112; v44 dla buildu `27030324`, wobec v43: nowe teksty aktualizacji — Konstrukcja Schematów, walka z Dyrektorką Marki Le Rouge, skórka UI — E-111; wobec v42: teksty AI z kanonem Tłumacza z LC_PL6 — Sea Terror, Różowe Trzewiki, Sojusz Wyzwolenia Techniki, „Poświęcić ciało”, Ampułka rozpadu — E-109; wobec v41: zwrotka Tłumacza LC_PL6 — fabuła Canto IV, komentatorzy, dymki wrogów, wydarzenia interaktywne i Anomalii, kwestie E.G.O — E-108; wobec v40: teksty AI zgodne z Tłumaczem — jego nazwy jednostek i Umiejętności z odmianą, Oparzenie / Drżenie / Rozerwanie / Przebicie / Uderzenie, E.G.O Gift, X Corp., Ojciec / Uczeń Kciuka — E-107; wobec v39: zwrotka Tłumacza LC_PL5 — 12 770 tekstów AI zastąpionych jego przekładem: umiejętności, pasywki, nazwy wrogów, karty Tożsamości i E.G.O, mówcy — E-106; wobec v38: polskie nazwy jednostek i Umiejętności zamiast angielskich w pasywkach, umiejętnościach i przewodnikach — E-104; wobec v37: Lalka z Gliny Zagłady i Kalendarz Zagłady zamiast Clay Doll / Doomsday Calendar w pasywkach i umiejętnościach — E-103; wobec v36: Jurodiwi/Jurodiwy zamiast Yurodiviye/Yurodivy, opisy bossów Canto X po polsku — E-101; wobec v35: nazwy ustalone z koreańskiego według zasad a/b/c — Sea Terror, Atrybut, Pomocnik, Postawa Dobycia… — E-098;
     wobec v34: polskie nazwy własne w tekstach wydarzeń i pasywek — E-097;
     wobec v33: polskie nazwy Anomalii w Kompendium — E-096;
     wobec v32 kwestie komentatorów bez nadmiarowego „ — E-094; wobec v31 także 1 199
     nazw i opisów przeciwników i umiejętności po polsku — E-092, 1 937
     tekstów AI z formami Tłumacza i bez przecieków etykiet — E-093) i
     przeczytać Czytanki v62 (nowości: dzienniki bez wolnych wierszy — E-141;
     klasa zagrożenia w wierszu pod nazwą
     Anomalii — E-139; dzienniki obserwacji Anomalii w przekładzie
     Tłumacza z LC_PL11 — E-138; „Cechy” przeciwników i Dziennik obserwacji Anomalii w deploymentach — E-136, klasa zagrożenia Anomalii — E-137; fabuła od Intervallo V i historie wszystkich Grzeszników w przekładzie Tłumacza z LC_PL10 — E-133; deploymenty bez zaślepek „Zapowiedź: Czym jest subDesc?” / „Tekst nieużywany” — E-123; przydział w grze pod tytułem każdej Tożsamości i E.G.O — `Standard` / `Season N: …` / `Walpurgisnacht - N` — E-121, z nazwą wydarzenia zamiast „[Event]” — E-122; historie nowych Tożsamości Meursaulta i Sinclaira — mówcy po polsku, kwestie po angielsku do czasu przekładu Tłumacza; Notatki Dantego z Canto IX — E-120; Krwiopijcy i Bukłaki Krwi w deploymentach Canto VII i Warp Express — E-119; fabuła Intervallo II–Canto VII a i 47 historii Tożsamości w przekładzie Tłumacza — E-118; tagi Tożsamości w plikach ID — E-117; 8 historii Tożsamości i karty z LC_PL8 — E-116; pliki ID bez licznika „N-ta Tożsamość X” — E-115; imiona mówców i tytuły w historiach Tożsamości po polsku — E-114; historie Tożsamości z korektą LC_PL7.1 i tytuły Tożsamości Tłumacza w tekstach AI — E-113; 14 historii Tożsamości i karty kwestii w przekładzie Tłumacza — E-112; poprawki EN aktualizacji `27030324` w historiach Tożsamości i pasywki Konstrukcji Schematów — E-111; Sea Terror i Różowe Trzewiki także w tekstach AI — E-109; Canto IV w przekładzie Tłumacza, wydarzenia i dymki w deploymentach — E-108; nazwy i terminy Tłumacza także w tekstach AI — E-107; przekład Tłumacza z LC_PL5 w kartach Tożsamości, E.G.O i przeciwników — E-106; deploymenty chronologicznie — pod każdym spotkaniem karty przeciwników przy ich pierwszym wystąpieniu w Canto — E-105; polskie nazwy jednostek w opisach walk — E-104; Lalka z Gliny Zagłady w pasywce Kalendarza — E-103; wszystkie wydarzenia Anomalii w walkach, także zwykłe wybory z `ActionEvents` z ciągami dalszymi, np. Kalendarz Zagłady — E-102; Jurodiwi, bez koreańskich notatek z danych gry, przynależność Tożsamości po polsku — E-101; wydarzenia fabularne lochów w miejscu
     na mapie — E-100; wszystkie walki lochów ze zwykłymi
     przeciwnikami i ich karty, wydarzenia Anomalii jako sama narracja — E-099;
     tutoriale lochu 1-11 w „Tekstach z misji” — E-095);
   - przekazać Tłumaczowi pakiety przyrostowe `26917622 → 27030324`, `27030324 → 27283367` i `27283367 → 27436545` (E-132);
   - przekazywać kolejne zwrotki Tłumacza (`LC_PL12`…);
   - gdy zechce — zdecydować `O-08` (kwestie Tożsamości po Canto V).
2. **Agenci:** po każdej zwrotce Tłumacza: `zwrotki/tlumacz/LC_PLn/` → wpis w
   `zwrotki/REJESTR.json` → `rebuild_store.py --write` → patch → Czytanki;
   po aktualizacji gry: zbieracz → `import_data.py` → `audit_update.py` →
   pakiet przyrostowy. Każda praca AI wyłącznie procedurą D-13.
3. **Do decyzji Tłumacza (otwarte po E-090):** Kompendium, Erozja/Korozja
   E.G.O, Jurodiwy; `Items-egoFifth` („Interpretacji Anomalii E.G.O”);
   uzupełnić §1 słownika agentów (Tabu, Korozja E.G.O, Werg, Przewodnik,
   X Corp., R.B. = R.P.M.).

## Otwarte decyzje

Pytania z raportów E-117…E-120 (Środkowy Palec / Środkowy, `847` pozycji
słownika, RPG `D41410`, tryb zbieracza „tylko zmiany”, „Koszyki Krwi”, wybory
AI `B05`/`K24`) zamknięte 2026-12-11 bez zmian — D-15.

`O-08` — kwestie Tożsamości wydanych po Canto V ([DECYZJE.md](DECYZJE.md)).
