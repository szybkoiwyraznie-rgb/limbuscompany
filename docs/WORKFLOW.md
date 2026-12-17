# Workflow projektu

## Kto co robi — obieg tygodniowy

```text
 WŁAŚCICIEL                         AGENT (Arena)                         TŁUMACZ
 ──────────                         ─────────────                         ───────
 1. po aktualizacji gry:
    uruchom grę, zamknij,
    URUCHOM.bat → LCB_DANE_*.zip
    → Dysk „Limbus Company”
                                    2. walidacja + inspekcja ZIP-a
                                       import_data → index/ (commit)
                                       audyt różnic z poprzednim buildem
                                    3. pakiet (pierwszy / uzupełniający)
                                       → Dysk właściciela
 4. przekazuje pakiet ────────────────────────────────────────────────▶  5. wypełnia PL:
                                                                            zwraca pliki .md
 6. wrzuca zwrotkę na Dysk  ◀────────────────────────────────────────────
                                    7. zwrotka → zwrotki/ + REJESTR.json
                                       rebuild_store --write (bramki)
                                       build_lang → dist/LCB_PL_*.zip
                                       build_czytanki → czytanki/
 8. instaluje Lang/, testuje w grze,
    zgłasza wynik / zrzuty           9. wpis w EXPERIMENT_LOG, STATUS,
                                       poprawki techniczne
```

Wczesne ostrzeżenie (O-07 = tak): publiczne lustro TW `story-data`
dostaje commit po każdej aktualizacji gry, więc agent może policzyć różnice
`kr` i przygotować audyt jeszcze przed paczką właściciela. Pakiet dla
tłumacza powstaje dopiero z paczki właściciela (znany build).

Komunikacja z właścicielem: krótko, po polsku, z jednym konkretnym krokiem do
zrobienia. Pytania tylko o otwarte decyzje z [DECYZJE.md](DECYZJE.md).

## Git i PR (każda sesja)

1. `git status --short --branch` i PR z bieżącej gałęzi
   (`gh pr list --state open --head "$(git branch --show-current)"`).
   Wyłącznie gałąź przydzielona sesji.
2. Brak PR → mały checkpoint, push, roboczy PR do `main` **przed** większą
   pracą.
3. Każdy spójny fragment: przegląd indeksu i diffu, kontrole z
   [ENVIRONMENT.md](../ENVIRONMENT.md), commit, push, sprawdzenie CI
   (`gh run list --branch <gałąź>`; błędy testów w adnotacjach:
   `gh api repos/<repo>/check-runs/<job>/annotations`).
4. W opisie PR: zakres, wyniki testów (Linux/Windows CI), ograniczenia, stan
   testów w grze. Bez scalania i zamykania bez prośby; bez force-push.
5. Po istotnej zmianie: [STATUS.md](STATUS.md); wyniki badań:
   [EXPERIMENT_LOG.md](EXPERIMENT_LOG.md).

## Aktualne narzędzia

To jest **jedyne źródło prawdy**, którego narzędzia używać. Zastąpione
narzędzie dostaje `NIEAKTUALNE` w pierwszej linii docstringa i znika z tej
tabeli.

| Etap | Narzędzie | Stan |
|---|---|---|
| Zestaw zbieracza | `tools/build_collector_kit.py` (+ `collector/`) | gotowe, testy Linux + Windows CI |
| Kontrola ZIP-a od właściciela | `tools/validate_collector_return.py` | gotowe, testy syntetyczne |
| Rozpoznanie korpusu | `tools/inspect_localize.py` (czyta `tools/localize.py`) | gotowe, testy syntetyczne |
| Teksty gry → `index/` | `tools/import_data.py` | gotowe; Localize = build Steam `27436545` (zbieracz, E-132), StaticData = OpenLethe `281f0bf9` (E-086) ([INDEX_FORMAT.md](INDEX_FORMAT.md)) |
| Audyt różnic buildów | `tools/audit_update.py` | gotowe, sprawdzone na żywej aktualizacji `26652290` → `26917622` (`--old-rev`, `--delta-scope {files,items}`, pakiet przyrostowy E-013) |
| Indeks fabuły (kolejność scen z danych gry) | `tools/story_index.py` (+ `tools/static_data.py`) → `wiedza/indeks_fabuly.json` | gotowe, testy syntetyczne; uruchamiane po nowym rozdziale lub historii Identity |
| Pakiet dla Tłumacza | `tools/build_package.py` (+ `tools/package_views.py`) | gotowe (`sceny.zip` + `widoki.zip` = 100% tekstów gry; `--wypelnij-pl` wpisuje przekład Tłumacza z pominięciem AI, `--tylko-ai` buduje pakiet weryfikacyjny — [PAKIET_TLUMACZA.md](PAKIET_TLUMACZA.md)) |
| Plan i paczki `AI-tymczasowe` w zakresie D-11 (UI/meta) | `tools/prepare_ai_batches.py` → `paczki_ai/MANIFEST.json`, `local/paczki_ai/` | gotowe (`P01`–`P87`, 3 fale — [PLAN_TLUMACZENIA_AI.md](PLAN_TLUMACZENIA_AI.md)); nowe paczki tylko tym narzędziem albo `export_zwrotka_ai.py` |
| Plik roboczy / zwrotka AI w zakresie zatwierdzonym przez właściciela (D-13) i korekty AI | `tools/export_zwrotka_ai.py` (`--tryb puste` / `--tryb ai`, `--bazowy`) → `zwrotki/ai/<ID>_<slug>/` | gotowe, testy syntetyczne; nigdy `StoryData/`, nigdy wpisy Tłumacza |
| Pomocnicze do wypełniania paczek AI (zrzut, wstawianie `PL:`, mapa KR→PL, walidacja tokenów/limitów/Hangul) | `tools/ai_batch_dump.py`, `tools/validate_batch.py` | gotowe; wynik zawsze wraca jako plik `.md` w `zwrotki/ai/` |
| Import zwrotki | `tools/import_zwrotki.py` → `tlumaczenie/` | gotowe, **jedyna droga zapisu do magazynu**; pełny priorytet Tłumacza nad `--ai` (`"origin": "ai"`) + zgodność ze starszym pakietem (`--allow-older-package`) |
| Zwrotka AI z nomenklaturą Tłumacza ze stanu pracy (`stan_pracy.zip`) | `tools/zwrotka_ze_stanu_pracy.py` (`--stan google_drive/stan_pracy --pakiet <pakiet v2 src> --id Knn --out zwrotki/ai/<ID>_<slug>`) | gotowe (E-090, `K03`); wypełnia `@N` z `work/tr` w kopii pakietu, import `--ai` do kopii magazynu, eksport różnicy; nigdy nie nadpisuje wpisów Tłumacza |
| Korekta wpisów AI regułami (przecieki etykiet, kanon terminów Tłumacza) | `tools/korekta_ai.py` (`artefakty` / `terminy` / `mapa --mapa paczki_ai/<ID>_*.tsv` / `podmiany --podmiany paczki_ai/<ID>_*.tsv`, `--id Knn --out zwrotki/ai/<ID>_<slug> [--nazwy <zwrotka K03>] [--raport build/…json]`) | gotowe (E-090 `K04`, `K05`; E-091 `B01`, E-092 `B02` — tryb `mapa`: jawna tabela KR+EN→PL dla wpisów AI, które zostały po angielsku; E-093 `K06` — tryb `podmiany`: jawna tabela reguł zakres KR → wzorzec → zamiana, np. formy Tłumacza w dłuższych tekstach; E-094 `K07` — zakres `@<prefiks pliku>` ogranicza regułę do rodziny, np. `@BattleAnnouncerDlg/`; E-125 `K25` — reszty terminów po regułach, tabela `paczki_ai/K25_reszty_po_regulach.tsv`), testy `tests/test_korekta_ai.py`; zmienia tylko `origin: ai`, reguły z zakresem KR/EN i wyjątkami w `REGULY` |
| Spójność tekstów AI z Tłumaczem: generator tabeli K15 (ten sam KR → przekład Tłumacza; dawne nazwy AI → nazwy Tłumacza z odmianą) | `tools/spojnosc_tlumacza.py` (`--stary <magazyn sprzed zwrotki Tłumacza> [--reczne paczki_ai/K15_spojnosc_reczne.tsv] --out paczki_ai/K15_spojnosc_z_tlumaczem.tsv [--raport build/…json]`) | gotowe (E-107 `K15`, E-109 `K17` — po LC_PL6: `--stary` = magazyn z `2b5de8e`, `--reczne paczki_ai/K17_spojnosc_reczne.tsv`); wymaga `morfeusz2`; tabelę stosuje `tools/korekta_ai.py podmiany` |
| Odmiana polskich nazw wielowyrazowych (Morfeusz 2) dla generatorów korekt | `tools/odmiana_nazw.py` (CLI: `"fraza"`; moduł: `odmien`, `wszystkie_formy`) | gotowe (E-107); zależność opcjonalna `morfeusz2`, build i import z niej nie korzystają; testy pomijane bez Morfeusza |
| Terminy statusów według Tłumacza: generator tabeli K16 (Oparzenie, Drżenie, Rozerwanie, Ładunek, Przebicie, Uderzenie, E.G.O Gift, X Corp.; opisy wyborów według wzoru Tłumacza) | `tools/terminy_tlumacza.py` (`--out paczki_ai/K16_terminy_tlumacza.tsv`) | gotowe (E-107 `K16`), testy `tests/test_korekta_ai.py`; zakresy reguł `KR \| token & !@ścieżka` (`tools/korekta_ai.py`) |
| Rejestr zwrotek i odtworzenie magazynu | `tools/rebuild_store.py` + `zwrotki/REJESTR.json` | gotowe, `--check` w CI (magazyn = rejestr bajt w bajt), `--write` po dodaniu zwrotki |
| Paczka `Lang/` | `tools/build_lang.py` → `dist/LCB_PL_*.zip` | gotowe, **potwierdzone w grze (`v.1.119.1`, E-012)**; domyślnie Tłumacz + AI, opcjonalnie `--no-ai` ([LANG_FORMAT.md](LANG_FORMAT.md)) |
| Kolejność fabuły (heurystyka storylogs, kontrola indeksu) | `tools/story_order.py` → `wiedza/kolejnosc_fabuly.json` | gotowe, testy syntetyczne |
| **Wszystkie Czytanki jednym poleceniem** | `tools/build_czytanki.py` (`--jezyki en kr pl`, `--zip`) | gotowe (E-088): PL z paczki zbudowanej z repozytorium, snapshot w ignorowanym `build/` |
| **Wydanie w GitHub Releases** (paczka + Czytanki + pokrycie + notatki) | `tools/build_release.py` (`--version <nr>-<sha8> --out release [--poprzedni <rev>] [--sprawdz-czytanki]`) + `.github/workflows/release.yml` | gotowe (E-124, D-17): każde scalenie do `main` i ręczne uruchomienie w Actions publikuje wydanie `pl-build-<nr>-<sha8>`; PR do `main` tylko buduje; notatki z [release/NOTATKI_WYDANIA.md](release/NOTATKI_WYDANIA.md) |
| Czytanki fabularne | `tools/build_reading.py` (+ `tools/lcb_text.py`) → `czytanki/fabula_*` | gotowe, układ zaakceptowany i zamrożony (O-04, [CZYTANKI.md](CZYTANKI.md)) |
| Plik ID (profile Identity) | `tools/build_profiles.py` → `czytanki/plik_ID_*` | gotowe, układ zamrożony |
| Plik E.G.O | `tools/build_ego.py` → `czytanki/plik_EGO_PL` | gotowe, układ zamrożony; kwestie bojowe tylko przypisane do karty (D-20) |
| Plik META (+ seria deploymentów) | `tools/build_meta.py` → `czytanki/plik_META_PL` | gotowe, układ zamrożony (E-020) |
| Historie Grzeszników (ID Stories) | `tools/build_idstories.py` → `czytanki/historie_ID_PL` | gotowe, układ zamrożony (E-037) |
| Deploymenty (przeciwnicy etapów) | `tools/build_deployments.py` → `czytanki/deployment_PL` | gotowe, układ zamrożony (E-021) |
| Wyrównanie tabel Markdown w Czytankach | `tools/md_table_align.py` | gotowe (E-018), wołane przez buildery |
| Kontrole przed commitem | `tools/check_repository.py`, `tools/run_tests.py` | gotowe, w CI |

### Jedna procedura dla każdego przekładu AI (D-13)

Magazyn `tlumaczenie/` jest **pochodną** zwrotek zapisanych w
`zwrotki/REJESTR.json`. Nie ma innej drogi zapisu: ręczna edycja JSON-ów,
skrypty w `local/` i `TranslationStore.set_leaf` poza importerem są
zabronione, a `rebuild_store.py --check` w CI wykrywa każdy taki zapis.

1. **Zakres:** D-11 (UI/meta) albo zakres jawnie zatwierdzony przez
   właściciela w D-13. Fabuła (`StoryData/`) nigdy; fabuła Canto V+ nigdy.
2. **Plik roboczy:** `prepare_ai_batches.py` (D-11) albo
   `export_zwrotka_ai.py --tryb puste --id Bnn --pliki '<wzorzec>'`
   do `zwrotki/ai/Bnn_<slug>/`.
3. **Przekład:** agent wpisuje wyłącznie linie `PL:` (kanon Tłumacza ma
   pierwszeństwo — przed pracą sprawdź jego wybory dla tych samych KR).
   Nazwy ustala z kolumny KR według D-14: (a) z koreańskiego, nie z EN;
   (b) zapis fonetyczny obcego słowa → obca forma; (c) znaczeniowe → polski.
4. **Korekta istniejących wpisów AI:** `export_zwrotka_ai.py --tryb ai
   --pliki …` → zmień `PL:` → zostaw tylko zmienione elementy → nowa zwrotka
   `Knn_<slug>/`.
5. **Rejestr:** dopisz pozycję do `zwrotki/REJESTR.json` (`"pochodzenie": "ai"`).
6. **Magazyn:** `python tools/rebuild_store.py --write` (wszystkie bramki
   importera; błąd = nic nie zapisano), potem `--check`.
7. **Wydanie:** `build_lang.py`, `build_czytanki.py` (zatwierdź przebudowane
   `czytanki/`), wpis w [EXPERIMENT_LOG.md](EXPERIMENT_LOG.md),
   [STATUS.md](STATUS.md). Publiczne wydanie w GitHub Releases powstaje samo
   po scaleniu do `main` (`release.yml`, D-17); przebieg przerywa się, gdy
   zatwierdzone `czytanki/` nie odpowiadają danym.

Zwrotki Tłumacza przechodzą tę samą drogę (`zwrotki/tlumacz/LC_PLn/`,
`"pochodzenie": "tlumacz"`, `"starszy_pakiet": true` po aktualizacji gry).

**Po imporcie nowego buildu do `index/` (E-111):** `rebuild_store.py --check`
odrzuca każdą zwrotkę (także AI), w której zmieniła się linia EN albo zniknął
adres — dopisz jej `"starszy_pakiet": true` w `REJESTR.json` i powtarzaj, aż
odtworzenie przejdzie. Przekład pozycji ze zmienionym KR i usuniętych adresów
wypada z magazynu (ostrzeżenie importera); nowe i zmienione teksty AI tłumaczy
w zwrotce `Bnn` (`export_zwrotka_ai.py --tryb puste`, zawężone do adresów
zmienionych w buildzie), a Tłumacz dostaje te same pozycje w pakiecie
przyrostowym. Przy starszych pakietach późniejsza zwrotka AI (korekta `Knn`)
nadal wygrywa z wcześniejszą — chroniony jest wyłącznie świeższy wpis
Tłumacza przed starszą zwrotką Tłumacza (`keep_fresher_existing`).

## Bramki między etapami

| Krok | Wejście → wynik | Bramka |
|---|---|---|
| Zbieranie | gra właściciela → `LCB_DANE_*.zip` | walidator OK, znany build, SHA-256 |
| Rozpoznanie | ZIP → raport inspekcji, [FORMAT_LOCALIZE.md](FORMAT_LOCALIZE.md) | pola tekstowe i tokeny opisane faktami z liczbami |
| Wyciąg | ZIP → `index/` | 100% plików `en` sparsowane, manifest, test spójności |
| Pakiet | `index/` → pakiet | kontekst scen, mówcy, tokeny, manifest |
| Zwrotka | pakiet + PL → `zwrotki/…` + `REJESTR.json` → `tlumaczenie/` | niezmienione EN, tokeny, atomowy zapis, raport; magazyn = rejestr (`rebuild_store.py --check`) |
| Paczka | `index/` + `tlumaczenie/` → `Lang/` | JSON-y parsują się, struktura = źródło, raport pokrycia |
| Gra | paczka → test właściciela | zgłoszenie z gry, wpis w dzienniku |
| Aktualizacja | stary + nowy `index/` → pakiet uzupełniający | nowe/zmienione/usunięte policzone, nic cicho nie przepada |

## CI

`.github/workflows/ci.yml`: kontrola indeksu, testy i zgodność magazynu z
rejestrem zwrotek (`rebuild_store.py --check`), Ubuntu i Windows ×
Python 3.11/3.12, dla PR do `main`, push na `main`/`arena/**` i ręcznie.
Uprawnienia tylko `contents: read`; CI **nie publikuje** wydań.

`.github/workflows/release.yml` (D-17, E-124): zadanie `build` (Ubuntu,
Python 3.12, `contents: read`) powtarza kontrole, uruchamia
`build_release.py --sprawdz-czytanki` (przerywa, gdy zatwierdzone `czytanki/`
różnią się od przebudowanych), sprawdza `SHA256SUMS.txt` i zapisuje artefakt
`limbus-pl-<wersja>` (30 dni). Zadanie `publish` — tylko `main` po push lub
ręcznym uruchomieniu, `contents: write` — najpierw `checkout`, potem pobranie
artefaktu (odwrotna kolejność kasuje pobrane pliki, lekcja mtgcrawler),
ponowna kontrola sum, szkic `pl-build-<wersja>`, upload plików, publikacja;
„Latest” tylko, gdy `main` nadal wskazuje budowany commit. Wersja =
`<numer przebiegu>-<pierwsze 8 znaków SHA>`.
