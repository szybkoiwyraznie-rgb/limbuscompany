# Decyzje

Każda decyzja ma numer, datę, uzasadnienie i ewentualne warunki rewizji.
Decyzji podjętych **nie** przedstawiamy właścicielowi ponownie, chyba że
zmieniły się fakty (wtedy nowy wpis odwołuje stary).

## Podjęte

### D-01 · 2026-11-25 · Pliki gry dostarcza zbieracz, nie ręczny upload katalogu

Pliki tekstowe Limbus Company są małe (spodziewane ~35–40 MB dla jednego
języka), więc dało się je wrzucić ręcznie na Dysk, jak w SRW OE. Wybrano jednak
zbieracz (wzorzec WWM), bo:

- właściciel nie musi szukać folderu gry ani wiedzieć, które pliki są potrzebne;
- zbieracz odczytuje **build Steam** (`appmanifest_1973530.acf`) — bez tego nie
  da się powiązać tekstu z wersją gry ani wykryć aktualizacji;
- kopie są weryfikowane SHA-256, a inwentarz (`INWENTARZ.jsonl`) pokazuje, co
  jeszcze jest w instalacji, bez przesyłania tego;
- ten sam `URUCHOM.bat` służy co tydzień po aktualizacji gry (nowy ZIP, stary
  zostaje).

Ręczny upload folderu `Localize` na Dysk pozostaje **awaryjnym wyjściem**, gdy
zbieracz nie działa. Wtedy agent zapisuje w `EXPERIMENT_LOG.md`, że brak buildu
i hashy źródłowych.

### D-02 · 2026-11-25 · Wyciąg tekstów jest wersjonowany w `index/`

Jak w WWM i SRW: teksty potrzebne do budowania pakietów, paczki `Lang/` i
Czytanek są w Git (z manifestem źródła). Pozwala to budować bez
dostępu do Dysku i robić diffy między wersjami gry. Szczegóły i granice:
[DATA_POLICY.md](DATA_POLICY.md). Wykonanie (E-006): pliki JSON gry bajt w
bajt, bez normalizacji — [INDEX_FORMAT.md](INDEX_FORMAT.md).

### D-03 · 2026-11-25 · ~~Przekład z angielskiego~~ — ZASTĄPIONA przez D-05

Angielski jest językiem, z którego pracuje tłumacz. Oryginał koreański (`kr`) i
japoński (`jp`) zbieramy, bo pomagają rozstrzygać niejasności (płeć, ton, gry
słów); Pakiety mogą je dołączać jako informację, nie jako tekst do przekładu.
Rewizja, jeśli tłumacz zna koreański i woli pracować z oryginału.

### D-04 · 2026-11-25 · Tylko oficjalny Custom Language

Żadnych modyfikacji bundli Unity, pliku wykonywalnego ani loaderów modów.
Uzasadnienie: oficjalne wsparcie od wersji 1.73.0, brak ryzyka bana zgłaszany
przez społeczność, odinstalowanie przez usunięcie folderu. Teksty, których ten
mechanizm nie obejmuje (np. wpisane w grafiki), są poza zakresem i trafiają do
listy ograniczeń. [FEASIBILITY.md](FEASIBILITY.md).

### D-05 · 2026-11-25 · Przekład z koreańskiego; angielski jako odniesienie

Kierunek wskazany przez właściciela: Limbus Company jest napisane po
koreańsku, a angielski to już przekład. Tłumaczenie z angielskiego byłoby
„pochodną pochodnej”: przenosiłoby jego skróty, wybory i błędy. Dlatego:

- **Źródłem jest `kr`.** To z niego tłumacz robi przekład. Import sprawdza, że
  linia `KR:` w zwrotce się nie zmieniła; klucz przekładu to SHA-256 tekstu
  koreańskiego.
- **`en` to odniesienie (benchmark):** widoczne przy każdym elemencie. Pomaga
  przy ustalonej terminologii znanej graczom (słowa kluczowe, nazwy statusów),
  przy szacowaniu długości tekstu w interfejsie (polski jest bliższy długością
  angielskiemu niż zwięzłemu koreańskiemu) i jako druga opinia przy
  niejasnościach.
- **`jp`:** opcjonalnie do wglądu (również przekład z koreańskiego).
- **Tokeny i znaczniki** bierzemy z `kr` i porównujemy z `en`; różnice trafiają
  do raportu (mogą oznaczać różnice w lokalizacji, a nie błąd).
- **Słowniczek** ma kolumny KR | oficjalne EN | PL. Nazwy własne
  (Sinnerzy, Miasto) w transkrypcji ustala właściciel z tłumaczem;
  domyślnie oficjalna pisownia angielska, bo tę znają gracze.
- Paczka `Lang/` i fallback dla nieprzetłumaczonych tekstów: bez zmian (tekst
  angielski, który gracz w Polsce zrozumie), z wpisem w raporcie pokrycia.

**Potwierdzone 2026-11-25:** tłumacz czyta po koreańsku (O-05 = tak). Pakiet
fabularny ma koreański w linii elementu i `EN:` jako odniesienie
([PAKIET_TLUMACZA.md](PAKIET_TLUMACZA.md)).

### D-06 · 2026-11-25 · Teksty gry w repozytorium (JSON/MD), binaria nigdy

Odpowiedzi właściciela na O-07 i O-06 (poprawka tego samego dnia — pierwsza
wersja tej decyzji błędnie trzymała teksty poza repo):

- Wolno pracować na plikach gry i publicznych lustrach (TW `story-data`,
  OpenLethe `StaticData`, także binaria) w piaskownicy — swobodnie.
- **Teksty gry są w repozytorium** jako JSON/MD, jak w WWM i SRW:
  `index/localize/{kr,en}` (pliki Localize bajt w bajt), `index/static-data/`
  (potrzebne tabele) z `index/MANIFEST.json`, wygenerowane `czytanki/`.
  Opis: [INDEX_FORMAT.md](INDEX_FORMAT.md), zasady: [DATA_POLICY.md](DATA_POLICY.md).
- **Binaria gry nigdy nie trafiają do repozytorium** (bundle, `*.assets`,
  pliki wykonywalne, archiwa, czcionki gry); pilnuje tego `.gitignore` i
  `tools/check_repository.py`.
- Repozytorium zostaje publiczne.
- Źródło jest zapisane w manifeście. Obecnie są to lustra o nieznanym buildzie
  Steam; po paczce zbieracza właściciela (`LCB_DANE_*.zip`) podmieniamy
  `index/` jednym poleceniem (`tools/import_data.py`), a `git diff` pokaże
  różnice. OpenLethe nie ma pliku licencji — w manifeście jest to zaznaczone.

### D-07 · 2026-11-25 · Pakiet i Czytanki w układzie SRW, z maksimum kontekstu

Polecenie właściciela:

- **Pakiet dla tłumacza** wzorowany na SRW Y: README + `sceny.zip`, element
  `N. [Dialog - mówca] źródło` / `limit:` / `tokeny:` / `EN:` / `PL:`, nagłówek
  sceny z kontekstem (rozdział, etap, miejsce, moment walki, sąsiednie sceny,
  uczestnicy), spisy rozdziałów i scen, mówcy/miejsca tłumaczone raz.
- **Czytanka** w „ludzkim” układzie: dokładna chronologia, nazwy Canto i etapów
  we właściwych miejscach, mówcy jak w SRW (`**Imię:** tekst`), bez
  identyfikatorów w tekście. Poprawki właściciela z 2026-11-25 po lekturze
  próbki: pojedynczy `\n` między kwestiami w scenie (bez pustych linii między
  wierszami dialogu), kwestie Dantego bez nawiasów `<…>` / `\<…>`, `"Me"` →
  `"Ja"`, ciągi `■…` (cenzura / zaniki pamięci z gry) → `***`.
- **Plik ID** (profile Identity): co naprawdę jest w danej Identity —
  statystyki, umiejętności, pasywki, opisy i kwestie w czytelnej formie.

Szczegóły: [PAKIET_TLUMACZA.md](PAKIET_TLUMACZA.md), [CZYTANKI.md](CZYTANKI.md).

### D-08 · 2026-11-25 · Jeden kompletny pakiet dla tłumacza obejmujący 100% gry

Polecenie właściciela (zamyka O-02): pakiet dla tłumacza zawiera **wszystkie
teksty gry do przetłumaczenia** naraz, nie tylko fabułę — tj. `sceny.zip` (całe
`StoryData/`) oraz `widoki.zip` (wszystkie pozostałe 1458 plików `Localize`:
słownik bojowy, karty i kwestie Tożsamości połączone ze statystykami per
Grzesznik, E.G.O i Dary E.G.O, Anomalie, wydarzenia i wrogowie, komentatorzy,
piosenki, tryb RPG z Canto X, Notatki Dantego, Teatr, Lochy, UI, samouczki,
wydarzenia sezonowe i sklep) z maksymalnym zachowaniem kontekstu z danych gry.
Tłumacz sam wybiera kolejność i tempo pracy, odsyłając dowolne partie plików
`.md` (zalecany start w `README.md`: słownik bojowy i słowniki mówców).

### D-09 · 2026-11-25 · Nazwa języka `Polski` i konfiguracja `Lang/config.json`

Polecenie właściciela (zamyka O-01) oraz uściślenie po pierwszym teście w grze
(`E-010`, `v.1.119.1`):

- Nazwa katalogu i wartość klucza `"lang"` w `LimbusCompany_Data/Lang/config.json`
  to **`Polski`** (`LimbusCompany_Data/Lang/Polski/`).
- Nazwa składa się wyłącznie ze znaków ASCII (brak ryzyka problemów ze
  ścieżkami w Windows/Unity) i nie koliduje z cudzą paczką `Polish`.
- Archiwum wynikowe (`tools/build_lang.py`) dostarcza pełny 5-kluczowy plik
  `LimbusCompany_Data/Lang/config.json` (`"lang": "Polski"`, `"titleFont": ""`,
  `"contextFont": ""`, `"samplingPointSize": 78`, `"padding": 5`).
- Pierwszy test w grze (`E-010`) potwierdził, że przycisk **`Select Custom
  Language`** na ekranie startowym (lewy dolny róg, obok `Clear all caches`)
  pojawia się już przy jednym zainstalowanym języku i potwierdza poprawne
  wykrycie katalogu `Lang/Polski/`. Jeśli przy pierwszej instalacji gra otworzy
  się po angielsku, jednorazowe kliknięcie `Select Custom Language` → `Polski`
  i restart gry aktywuje język na stałe dla wszystkich kolejnych uruchomień.

### D-10 · 2026-11-25 · Niemodyfikowane czcionki SIL OFL 1.1 (`Pretendard-Regular.ttf` + `Mikodacs.otf`) w `assets/fonts/`

Trzy kolejne testy w grze (`v.1.119.1`, build Steam `26652290` — `E-010`,
`E-011`, `E-012`) rozstrzygnęły i zamknęły **O-03**:

- W Limbus Company `v.1.119.1` własny język w `LimbusCompany_Data/Lang/Polski/`
  **wymaga** obecności niepustych plików `.ttf`/`.otf` w podkatalogach
  `Font/Context/` oraz `Font/Title/` — bez nich gra pomija paczkę językową nawet
  po wybraniu `Polski` w `Select Custom Language` (`E-011`).
- W `assets/fonts/` wersjonujemy w 100% **niemodyfikowane** pliki na licencji
  **SIL Open Font License 1.1** odpowiadające krojom samej gry:
  `Context/Pretendard-Regular.ttf` (`orioncactus/pretendard` v1.309) oraz
  `Title/Mikodacs.otf` (v0.28 polskiego projektanta Grzegorza Luka,
  `glukfonts.pl`). Brak modyfikacji gwarantuje pełną zgodność z zastrzeżonymi
  nazwami `Pretendard` i `Mikodacs` (pkt 3 SIL OFL 1.1).
- Test w grze (`E-012`) na `LCB_TEST_DROGI_Polski_26652290_v3.zip` potwierdził
  natychmiastowe uruchomienie gry w języku `Polski` i czyste renderowanie
  kompletu **18/18 polskich znaków diakrytycznych** (`ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ`) bez
  kwadratów ani artefaktów.

### D-11 · 2026-11-26 · Tymczasowy przekład UI, technikaliów i kart meta przez agenty (`AI-tymczasowe`, `"origin": "ai"`) z pełnym priorytetem Tłumacza

Polecenie właściciela (przeniesione z `szybkoiwyraznie-rgb/wherewindsmeet`):

- Aby gra była szybko i wygodnie grywalna po polsku jeszcze przed ukończeniem
  wszystkich działów `widoki.zip` przez ludzkiego Tłumacza, agenty Arena (ten
  oraz równoległe sesje) mogą tworzyć **tymczasowy przekład `AI-tymczasowe`**
  wyłącznie dla **interfejsu (UI), ustawień, samouczków, opisów technicznych
  mechanik/statusów oraz kart meta/statystyk** (Tożsamości, umiejętności,
  pasywki, E.G.O, Dary E.G.O, statystyki/skille wrogów, UI/zadania/przedmioty
  trybu RPG).
- **Ściśle wyłączone z `AI-tymczasowe` (100% zarezerwowane dla Tłumacza):**
  cały `StoryData/*` (`sceny.zip`), kwestie głosowe (`PersonalityVoiceDlg/*`,
  `EGOVoiceDig/*`, `BattleAnnouncerDlg/*`), piosenki (`BgmLyrics/*`), dymki
  bojowe (`BattleSpeechBubbleDlg*`), dzienniki obserwacji (`AbnormalityGuides*`),
  opisy lore w Notatkach Dantego (`StoryTheaterDanteNoteDetail*`, `Story-*`),
  biogramy Grzeszników (`IntroduceCharacter.description`), zdarzenia i dialogi
  Anomalii/Lochów (`AbEvents*`, `AbDlg*`, `ActionEvents*`) oraz dialogi i
  narracja RPG Canto X (`rpg-loc-dialogue*`, `rpg-loc-narration*`).
- **Oznaczenie pochodzenia i reguły priorytetu:**
  - każdy wpis AI w `tlumaczenie/pliki/*.json` i `tlumaczenie/slowniki.json`
    nosi jawne pole `"origin": "ai"` (`tools/import_zwrotki.py --ai`), a zwrotki
    źródłowe agentów są wersjonowane w `zwrotki/ai/PXX_<slug>.md`;
  - import `--ai` nigdy nie nadpisuje wpisu Tłumacza (`skipped_human_existing`),
    natomiast zwrotka Tłumacza zawsze nadpisuje wpis AI (`replaced_ai`) i usuwa
    znacznik `"origin": "ai"`;
  - paczka do gry (`tools/build_lang.py`) domyślnie włącza wpisy Tłumacza oraz
    `AI-tymczasowe` (z rozbiciem `human_leaves` / `ai_leaves` w `MANIFEST.json`
    i opcją `--no-ai`);
  - pakiety robocze i przyrostowe dla Tłumacza (`tools/build_package.py
    --wypelnij-pl`, `tools/audit_update.py --delta-out`) **pomijają wpisy
    `"origin": "ai"`**, zostawiając Tłumaczowi puste pola `PL:` (osobny pakiet
    kontrolny samych wpisów AI buduje flaga `--tylko-ai`).
- **Bramka startowa (historyczna):** po podziale na `87` paczek agenty czekały
  na sygnał właściciela; sygnał padł, paczki `P01`–`P87` są wykonane
  (od E-016/E-017, 2026-11-27). Zakres rozszerzony poleceniami właściciela —
  **D-13**.

### D-12 · 2026-11-25 · Wszystkie artefakty pracy w Gicie; poza Gitem tylko binaria gry

Decyzja właściciela po utracie artefaktów paczki P59 (`/tmp` znika razem z
piaskownicą, a ignorowane `local/` nie przechodzi przez odtworzenie sesji —
oba mechanizmy skasowały pliki pracy):

- **Jedyne pliki, których nie wolno trzymać w Git, to binarne pliki gry**
  (bundle Unity, `*.assets`, pliki wykonywalne, czcionki gry, archiwa, zapisy,
  zrzuty) oraz dane prywatne — jak w D-06 i [DATA_POLICY.md](DATA_POLICY.md).
- **Wszystko inne** — rendery paczek, wyciągi AI (`parsed`/`work`/`krmatch`/
  `fresh`), pliki `merged`/`filled`, skrypty builderów, `krmap`, indeksy,
  teksty, bazy — trafia do commitowanego drzewa (katalog `local/` przestaje
  być ignorowany) i jest zapisywana w checkpointach.
- **Zakaz pracy w `/tmp`** dla czegokolwiek, co ma przetrwać turę; narzędzia
  i pipeline AI zapisują pośrednie artefakty wyłącznie pod ścieżkami w repo.
- Surowe ZIP-y od właściciela nadal żyją w ignorowanym `google_drive/`.

### D-13 · 2026-11-30 · Rozszerzony zakres AI (fala 4) i jedna procedura dla każdego przekładu AI

Zapis poleceń właściciela wydanych w trakcie fali 4 (2026-11-27…11-30;
dotąd tylko w `local/fala4/RESUME.md`) oraz napraw z audytu E-085:

- **Zakres AI ponad D-11 (zatwierdzony przez właściciela):** kwestie
  komentatorów (`BattleAnnouncerDlg/*`), piosenki (`BgmLyrics/*`), dymki
  bojowe (`BattleSpeechBubbleDlg*`), dzienniki obserwacji
  (`AbnormalityGuides*`), zdarzenia i dialogi Anomalii/Lochów (`AbEvents*`,
  `AbDlg*`, `ActionEvents*`), kwestie E.G.O (`EGOVoiceDig/*`), lore Notatek
  Dantego (`StoryTheaterDanteNote*`, `Story-*`), dialogi i narracja trybu RPG
  Canto X (`RPGSystem/*`) oraz **kwestie Tożsamości (`PersonalityVoiceDlg/*`)
  wydanych do premiery Canto V włącznie (2023-11-16, 76 Tożsamości)**.
  Etykiety typów kwestii obejmują wszystkie Tożsamości.
- **Zakaz (właściciel):** fabuły Canto V i dalszych **nie tłumaczy AI** — to
  wyłącznie praca Tłumacza. `StoryData/*` pozostaje w 100% zarezerwowane
  dla Tłumacza; narzędzia AI go nie eksportują.
- **Otwarte (decyduje właściciel):** kwestie Tożsamości wydanych po Canto V
  (`143` Tożsamości, `2 895` pozycji) — do decyzji zostają po angielsku.
- **Pierwszeństwo Tłumacza bez zmian:** AI nigdy nie nadpisuje jego wpisów, a
  terminologia i etykiety AI idą za kanonem Tłumacza (np. etykiety kwestii —
  E-087).
- **Jedna procedura:** każdy wpis AI powstaje wyłącznie jako zwrotka w
  formacie pakietu (`zwrotki/ai/<ID>_<slug>`), zarejestrowana w
  `zwrotki/REJESTR.json` i zaimportowana `tools/import_zwrotki.py --ai`
  (przez `tools/rebuild_store.py`). Magazyn `tlumaczenie/` jest pochodną
  rejestru; CI sprawdza zgodność bajt w bajt. Zapis z pominięciem importera
  jest zabroniony — wpisy fali 4 i paczek `P51`–`P87` zapisane wcześniej
  bezpośrednio zostały przeniesione do zwrotki rekonstrukcyjnej `R01`
  (E-086), a skrypty zapisujące z `local/pipeline/` wycofane.
- Prywatne identyfikatory plików Dysku nie trafiają do repozytorium (test
  dokumentacji); wydania opisuje nazwa pliku, rozmiar i SHA-256.
- **Wyjątek (właściciel, 2026-12-05, E-114):** „Przetłumaczysz na razie t?” —
  AI tłumaczy **imiona mówców, tytuły mówców i imiona z tabeli modeli**
  (słownik `mowcy-i-miejsca.md` → `slowniki.json` `story.*`) występujące w
  historiach Tożsamości i w scenach z kwestiami Tłumacza (zwrotka `K19`,
  `origin: ai`). Kwestie i narracja `StoryData/*` pozostają wyłącznie dla
  Tłumacza; każdy jego wpis słownika ma pierwszeństwo i wypiera wpis AI.

### D-14 · 2026-11-30 · Nazwy w przekładzie AI ustalane z koreańskiego (zasady a/b/c)

Polecenie właściciela po E-097 („Proste i jednoznaczne”):

- **(a)** tłumaczymy **z koreańskiego**, nie z angielskiego — EN służy tylko
  do kontroli znaczenia;
- **(b)** jeżeli słowo KR jest zapisem fonetycznym słowa angielskiego lub z
  innego języka, zostawiamy tę obcą formę (시테러 → Sea Terror, 시본 →
  Seaborn, 하모니 → Harmony, 헬스 치킨 → Hell’s Chicken, 쿠모기리 → Kumogiri);
  zwykłe zapożyczenia pospolite tłumaczymy jak Tłumacz (던전 → loch, 유닛 →
  jednostka, 기타 → gitara);
- **(c)** jeżeli słowo KR jest użyte znaczeniowo, tłumaczymy je na polski
  (명흔 → Piętno Morza Otchłani, 고요함 → Wielka Cisza, 조력자 → Pomocnik,
  겁화 → Ogień Kalpy, 발도 자세 → Postawa Dobycia, 아비규환 → Piekło na Ziemi).
- **속성 = Atrybut** (wybór właściciela; zastępuje kalkę „Afiniczność”).
- Kanon Tłumacza nadal ma pierwszeństwo; korekty dotyczą wyłącznie wpisów
  `origin: ai` i zostają `origin: ai`. Wykonanie: zwrotka `K11` (E-098),
  tabela form w `paczki_ai/SLOWNIK_TERMINOW.md`.
- **Nazwy jednostek i Umiejętności w tekstach AI (E-104):** właściciel:
  „Jeśli koreańskie nazwy są fonetycznie angielskie to je zostaw, jeśli nie
  to zmień. Nie musisz mnie pytać.” — angielska nazwa w tekście AI zostaje
  tylko przy KR fonetycznym (Lobotomy E.G.O, Sous Chef, Single Kick), w
  przeciwnym razie polska forma z nazwy jednostki, odmieniona. Wykonanie:
  zwrotka `K14`.

### D-15 · 2026-12-11 · Pytania po E-117…E-120 zamknięte bez zmian

Właściciel: „nic nie zmieniamy”. Zostaje stan obecny:

- „Środkowy Palec” / „Środkowy” — obie formy, jak u Tłumacza (tag i nazwa
  frakcji); bez ujednolicania;
- pozostałe pozycje słownika bez formy Tłumacza (`847`) — bez nowej zwrotki;
- RPG `D41410` — bez zmian;
- tryb zbieracza „tylko zmiany” — nie powstaje; zbieracz zbiera całość;
- 피바구니 → „Koszyki Krwi” (K23) zostaje;
- wybory AI z `B05` / `K24` (sekcja „B05 / K24” słownika agentów) zostają.

### D-16 · 2026-12-11 · Przydział w grze pod tytułem Identity i E.G.O w Czytankach

Właściciel: pod tytułem każdego profilu w plikach `identity_*` i `ego_*` —
przydział ID/EGO w grze, po angielsku: `Standard` (bez sezonu i wydarzenia),
`Season 1: Orientation`, `Season 1: Orientation [Event]`, `Season 2:
Reminiscence`…, `Walpurgisnacht - I`… Źródło: pole `season` i
`additionalAttachment` w `StaticData` (`personality`, nowa tabela `ego`),
nazwy sezonów z `SeasonTitle`; reguły w [CZYTANKI.md](CZYTANKI.md) (E-121).
- **Uzupełnienie (właściciel, 2026-12-11, E-122):** „[Event]” zastąpione nazwą
  wydarzenia bez numeru rozdziału, np. `Season 1: Orientation [Hell's Chicken]`;
  powiązanie z oficjalnych ogłoszeń w `wiedza/wydarzenia_event.json`.

### D-17 · 2026-12-12 · Oficjalne wydania w GitHub Releases

Właściciel: każde scalenie PR do `main` oraz ręczne uruchomienie w Actions
tworzy nowe wydanie w GitHub Releases — paczka językowa i Czytanki PL — na
wzór `szybkoiwyraznie-rgb/mtgcrawler`. Opis wydania podkreśla, że
tłumaczenie trwa, że tworzy je wyspecjalizowany Tłumacz wspierany
tłumaczeniem AI i że tłumaczymy z koreańskiego, nie z angielskiego (pełna
immersja i duch oryginału).
- **Mechanizm (E-124):** `.github/workflows/release.yml` → `tools/build_release.py`
  (wyłącznie dane z repozytorium, deterministyczne ZIP-y) → szkic wydania
  `pl-build-<numer przebiegu>-<sha8>` z plikami `LCB_PL_Polski_<build>_<wersja>.zip`,
  `LCB_Czytanki_PL_<wersja>.zip`, `PL_COVERAGE.json`, `SHA256SUMS.txt` →
  publikacja; „Latest” tylko, gdy `main` nadal wskazuje budowany commit. PR do
  `main` tylko buduje (artefakt na 30 dni).
- **Notatki:** szablon [release/NOTATKI_WYDANIA.md](release/NOTATKI_WYDANIA.md)
  (po polsku, liczby pokrycia wstawiane z budowy, lista commitów od
  poprzedniego wydania).
- Dysk Google pozostaje kanałem roboczym właściciela; wydania nie zawierają
  identyfikatorów Dysku.

### D-18 · 2026-12-12 · Nazwa wydarzenia w przydziale ID/E.G.O po przekładzie Tłumacza

Uzupełnienie D-16 (właściciel, po pytaniu o „Season 2: Reminiscence [S.E.A]”):
nazwa wydarzenia w nawiasie ma być **polskim tytułem rozdziału Tłumacza**, a nie
nazwą z angielskiego ogłoszenia. Źródło: `StageChapterText` — tabela EN daje
powiązanie wydarzenia z rozdziałem, tabela w języku czytanki jego tytuł
(`S.E.A` → `M.O.R.Z.E.`, `Timekilling Time` → `Czas zabijania czasu`). Nazwy
sezonów (`SeasonTitle`) zostają po angielsku jak w grze.
- **Powtórki (BokGak):** bez wyróżnika — tytuł rozdziału jest ten sam, więc obie
  edycje czytają się tak samo, jak lista rozdziałów w grze.
- **Wydarzenie bez rozdziału** (Special Attendance Check Event): nazwa z
  magazynu (`Specjalne wydarzenie listy obecności`, wpis `origin: ai`) zapisana
  w `wiedza/wydarzenia_event.json` jako `nazwa_pl` z podanym źródłem — do
  potwierdzenia przez Tłumacza; jego wpisów nie zmieniano.
- **Kod i test:** `build_profiles.event_titles(texts, lang)` + argument
  `event_labels` w `season_label()`; test `test_event_titles_follow_the_translator`.

### D-19 · 2026-12-12 · Nazwy wydarzeń w zapisie tytułowym

Właściciel (po E-128): nazwy wydarzeń w przydziale ID/E.G.O mają być pisane
wielkimi literami — `Season 2: Reminiscence [Specjalne Wydarzenie Listy
Obecności]`. Zapis tytułowy: wielka litera na początku każdego słowa, mała na
spójnikach i przyimkach (`w`, `by`, `z`, `na`, `on`, `the`, `of`…), jak na
banerach Limbus Pass; zmieniana jest tylko pierwsza litera wyrazu, więc skróty
i wersaliki zostają (`Okresowe Badania LCB`, `M.O.R.Z.E.`, `Morderstwo w Warp
Expressie`). Reguła w `build_profiles.title_case()`, wspólna dla PL i EN;
wpis w [CZYTANKI.md](CZYTANKI.md) (E-129).

### D-20 · 2026-12-17 · Kwestie E.G.O tylko przypisane do karty — bez sekcji zbiorczej

Właściciel po audycie E-134: sekcja „Kwestie E.G.O bez przypisania do karty” nie
jest potrzebna — **każda kwestia ma być przypisana do karty, a jeżeli nie jest,
nie ma jej w Czytankach w ogóle**. Wykonanie (E-135): `tools/build_ego.py` nie
prowadzi już `voice_extra` i nie ma `extra_voice_section()`; wiersze
`EGOVoiceDig` bez id karty (w tym tabele `Voice_EGO_Enemy_999`,
`Voice_EGO_Common_998` i `battle_special_*`) są pomijane, a kwestia z tabeli
wspólnej/wrogów trafia pod kartę tylko wtedy, gdy jej id niesie kartę Grzesznika
(`201011` → karta `20101`). Opis w [CZYTANKI.md](CZYTANKI.md).

### D-21 · 2026-12-24 · Krótkie etykiety powiadomień mimo dłuższego przekładu Tłumacza

Właściciel po audycie E-147: „Tak, skróć je” — `mainui_event_notice` →
„Wydarzenia”, `mainui_system_notice` → „Systemowe”. To **wyjątek od
pierwszeństwa Tłumacza tylko dla tych dwóch adresów**. Wykonanie: pole
`w_paczce` w `wiedza/uwagi_tlumacza.json`, stosowane przez `build_lang.py`
wyłącznie, gdy przekład przekracza `limit`, a KR się nie zmienił; zwrotki i
`tlumaczenie/` bez zmian; `--no-ai` wyjątek pomija. Gdy Tłumacz skróci swój
tekst, wyjątek przestaje działać sam.

### D-22 · 2026-12-24 · Czytanki EN/KR: poboczne, ale zostają w repozytorium

Właściciel: „Czytanki angielskie i koreańskie nie są elementem projektu”, po
czym doprecyzował: „Przywróć i zaktualizuj […]. Nie są core projektu, ale skoro
są już gotowe to niech sobie będą w repo.” Obowiązuje: `czytanki/fabula_{EN,KR}`
i `czytanki/plik_ID_{EN,KR}` zostają i są przebudowywane
(`build_czytanki.py --jezyki en kr`) przy zmianach `index/` lub generatorów;
nie są częścią wydań ani bramki `release.yml`.

### D-23 · 2026-12-24 · Bez osobnych kontroli przy każdym pushu

Właściciel: jeśli testy nic nie wnoszą, usunąć. `ci.yml` (Ubuntu i Windows ×
Python 3.11/3.12, przy pushu i PR — 8 przebiegów) dublował kontrole z
`release.yml` — usunięty. Zostaje tylko `zbieracz.yml`: jedyny unikalny test
(PowerShell na Windows), uruchamiany po zmianie zbieracza.

### D-24 · 2026-12-24 · Piosenki zostają w przekładzie z `LC_PL12` (inny tłumacz)

Wyjaśnienie właściciela po E-151: teksty piosenek zostały przetłumaczone
przez innego tłumacza i pozostają dokładnie w wersji przekazanej
w poprzedniej paczce (`LC_PL12`, plik `05_muzyka_i_piosenki.md`).
Nie będzie już nowych tłumaczeń piosenek; w magazynie i paczce zostają
tak, jak trafiły tam z `LC_PL12`.

- Brak pliku piosenek w bazie `PL/` paczki zbiorczej Tłumacza
  (`LC_PL_2026-12-24.zip`, `CZYTAJ_MNIE.md`: „celowo nieprzetłumaczone”)
  **nie usuwa** ich z magazynu — importy addytywne (`LC_PL14` itd.)
  zostawiają wpisy z `LC_PL12` nietknięte. Weryfikacja E-152: katalog
  `tlumaczenie/pliki/BgmLyrics/` bajt w bajt identyczny przed i po
  imporcie `LC_PL14` (17 plików, 662 wpisy, wszystkie ludzkie).
- Wyjątek od zasady „nowa paczka zbiorcza zastępuje poprzednie pliki”
  z `CZYTAJ_MNIE.md` Tłumacza; przyszłe paczki bez pliku piosenek
  również ich nie ruszają.

## D-25 · Długie nazwy aktywnych umiejętności i licznik wydarzenia (2026-12-24, E-153)

Właściciel zgłosił po teście w grze dwie usterki wyświetlania i upoważnił
agenta do samodzielnych poprawek:

- **Nazwy aktywnych umiejętności walki** dłuższe niż 26 znaków gra ucina
  nad uczestnikiem walki (np. 3. umiejętność Ishmael ze Stowarzyszenia
  Liu: „Cios Łokciem Wewnętrznej Bramy”). Zakres: **wszystkie** rodziny
  `Skills*` (Tożsamości, E.G.O, wrogowie, Anomalie, asysta) — nie pasywki
  (zgłoszenie właściciela, E-153).
- **Licznik wydarzenia** pokazywał `8 d12 godz.` — gra składa go
  z fragmentów `remain_days` + `remain_hours` bez separatora; polski
  fragment dni dostaje spację końcową (`{0} d `).

Realizacja wyłącznie mechanizmem D-21: wyjątki `w_paczce` w rejestrze
`wiedza/uwagi_tlumacza.json` (860 adresów umiejętności + fragment dni).
Magazyn trzyma pełny tekst Tłumacza; krótszą formę podstawia dopiero
builder paczki (i tylko gdy koreański oryginał się nie zmienił).
**Czytanki PL zostają przy pełnych nazwach Tłumacza** (decyzja
właściciela). Przy audycie aktualizacji gry rejestr uwag wymaga
przeglądu limitów (nieaktualny KR wyłącza wyjątek).

### D-26 · 2026-12-24 · Zapis tytułowy fraz-nazw umiejętności (E-154)

Właściciel: nazwa „To co, robimy skok?” jest zapisana jak zdanie, nie jak
nazwa; tam, gdzie to fraza-etykieta — wielkie litery, pełne zdania i kwestie
mówione bez zmian, spójniki i przyimki małe.

- Zakres: aktywne umiejętności gracza (Tożsamości, E.G.O, asysta,
  `Skills.json`, Tutorial) — 120 odrębnych fraz, 262 adresy. Wrogowie
  i Anomalie poza zakresem (osobny audyt na życzenie właściciela).
- Realizacja: wyjątki `w_paczce` rodzaju `wielkosc_liter` w
  `wiedza/uwagi_tlumacza.json` (uzupełnienie mechanizmu D-21/D-25):
  magazyn trzyma tekst Tłumacza, formę tytułową podstawia builder —
  w grze i w Czytankach (snapshot Czytanek stosuje wyłącznie wyjątki
  wielkości liter, flaga `--tylko-wielkie-litery`). Wyjątek działa tylko,
  gdy bieżący tekst zgadza się z zapisanym `pl`, a KR się nie zmienił;
  gdy Tłumacz przyjmie formę tytułową w paczce, wyjątek sam się wyłącza.
- Przy nakładce ze skróceniami D-25 (89 adresów) w grze nadal wygrywa
  krótka forma ≤26 znaków; Czytanki pokazują pełną nazwę w zapisie
  tytułowym.

### D-27 · 2026-12-31 · Skrócenie nazwy „Skrzynka Enkefaliny” w wąskim slocie (E-156)

Właściciel zgłosił zrzutem nachodzenie napisu „Skrzynka Enkefaliny” na licznik
„Posiadane” i polecił agentowi skrócić tłumaczenie samodzielnie oraz dopisać
do informacji przyrostowej dla Tłumacza.

- Zakres: 3 adresy nazwy przedmiotu 301 (`Items.json`, `MainUIText.json`,
  `ShopUI.json`; KR 엔케팔린 박스, EN „Enkephalin Box” — 14 znaków).
- Realizacja mechanizmem D-21: wyjątki `w_paczce` (limit 14) z formą
  „Box Enkefaliny” w `wiedza/uwagi_tlumacza.json`; magazyn trzyma pełny
  tekst Tłumacza, a uwaga trafia do README pakietów dla Tłumacza.

## Otwarte (decyduje właściciel; agent przygotowuje opcje)

Wszystkie `O-01` … `O-07` rozstrzygnięte. Otwarta jest jedna sprawa
zakresu z D-13: kwestie Tożsamości wydanych po Canto V (`O-08`).

| Nr | Pytanie | Kiedy potrzebne | Uwagi |
|---|---|---|---|
| ~~O-01~~ | ~~Nazwa języka w `config.json` / folderu (`Polski`? `PL`?)~~ | — | **zamknięte 2026-11-25: `Polski`** → D-09 |
| ~~O-02~~ | ~~Kolejność prac / zakres pierwszego pakietu~~ | — | **zamknięte 2026-11-25: od razu cała gra (`sceny.zip` + `widoki.zip`, 100% tekstów z kontekstem)** → D-08 |
| ~~O-03~~ | ~~Czcionki i wyświetlanie polskich znaków w `Lang/Polski/`~~ | — | **zamknięte 2026-11-25: wymagane `Font/{Context,Title}` z niemodyfikowanymi czcionkami SIL OFL 1.1 (`Pretendard-Regular.ttf` + `Mikodacs.otf`); działanie i 18/18 polskich liter potwierdzone w grze (`E-012`)** → D-10 |
| ~~O-04~~ | ~~Akceptacja układu Czytanek (próbki w Markdown; ewentualnie HTML/DOCX)~~ | — | **zamknięte 2026-11-25: układ zaakceptowany i zamrożony; ewentualne usterki zgłaszane na bieżąco w trakcie czytania** → D-07 |
| ~~O-05~~ | ~~Czy tłumacz czyta po koreańsku~~ | — | **zamknięte 2026-11-25: tak** → D-05 potwierdzona |
| ~~O-06~~ | ~~Czy teksty gry mają być w repozytorium (publicznym)~~ | — | **zamknięte 2026-11-25: tak, jako JSON/MD; binaria nigdy** → D-06 |
| ~~O-07~~ | ~~Czy wolno pracować na publicznych lustrach~~ | — | **zamknięte 2026-11-25: tak** → D-06 |
| O-08 | Czy AI tłumaczy kwestie Tożsamości wydanych po Canto V (`143` Tożsamości, `2 895` pozycji)? | gdy właściciel zechce | do decyzji zostają po angielsku (D-13) |
