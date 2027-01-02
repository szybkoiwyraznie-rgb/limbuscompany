# Środowisko projektu

## Wymagania obecnego etapu

- Git dostępny w `PATH`.
- Python 3.11 lub 3.12. Obecne narzędzia i testy używają **wyłącznie
  biblioteki standardowej** — nie trzeba niczego instalować `pip`-em ani mieć
  plików gry.
- GitHub CLI (`gh`) do obsługi PR (nie jest potrzebne do testów).
- Właściciel uruchamia [zbieracz Windows](docs/COLLECTOR.md) bez Pythona —
  wystarczy Windows PowerShell 5.1 (część Windows 10/11).

## Kontrole z katalogu repozytorium

```sh
python --version
git status --short --branch
python tools/check_repository.py
python tools/run_tests.py
python tools/rebuild_store.py --check   # magazyn = rejestr zwrotek (D-13), ok. 30 s
git diff --check
```

W Windows można zamiast `python` użyć `py -3.11`. `check_repository.py`
sprawdza pliki **w indeksie Git** — nowe pliki trzeba najpierw dodać
(`git add`), aby je skontrolował. `run_tests.py` zwraca błąd także wtedy, gdy
nie uruchomiono żadnego testu albo któryś pominięto.

Testy integracyjne zbieracza (`tests/test_collector_windows.py`) są
definiowane **tylko w Windows** i uruchamiają prawdziwy `powershell.exe` 5.1
na sztucznej instalacji gry. Lokalnie w Linuksie działają testy buildera,
bajtów skryptów, walidatora i inspekcji. Kontrole w GitHub Actions (D-23):
`.github/workflows/release.yml` na Linuksie (kontrola indeksu, testy,
`rebuild_store.py --check`; PR do `main` tylko buduje, push do `main`
publikuje wydanie — D-17) oraz `.github/workflows/zbieracz.yml` na Windows
(prawdziwy PowerShell, tylko gdy PR zmienia zbieracz). Zwykły push na
gałąź roboczą niczego nie uruchamia — kontrole robimy lokalnie.

## Narzędzia

Pełna, jedyna lista aktualnych narzędzi z etapami i stanem jest w
[WORKFLOW.md](docs/WORKFLOW.md) („Aktualne narzędzia”; test dokumentacji
pilnuje, by każdy plik `tools/*.py` miał tam wiersz). Najczęstsze polecenia:

```sh
python tools/import_data.py --localize google_drive/LCB_DANE_….zip --localize-source "…"
python tools/rebuild_store.py --write          # po dodaniu zwrotki do zwrotki/REJESTR.json
python tools/build_lang.py                     # → dist/LCB_PL_Polski_<build>.zip
python tools/build_czytanki.py --zip dist/LCB_Czytanki_PL_<data>_vN.zip   # 6 serii PL
```

Przykład pracy z paczką od właściciela:

```sh
mkdir -p google_drive
# pobierz LCB_DANE_....zip z Dysku do google_drive/ (ignorowane przez Git)
python tools/validate_collector_return.py google_drive/LCB_DANE_....zip
python tools/inspect_localize.py google_drive/LCB_DANE_....zip
```

## Katalogi i wejścia

| Katalog | W Git? | Zawartość |
|---|---|---|
| `collector/` | tak | źródła zbieracza Windows (CRLF; `.ps1` z UTF-8 BOM, ASCII) |
| `tools/`, `tests/` | tak | narzędzia i testy na danych wymyślonych |
| `docs/` | tak | stan, decyzje, formaty, workflow, dziennik |
| `index/` | tak | teksty gry jako JSON: Localize `kr`/`en` bajt w bajt + tabele StaticData, `MANIFEST.json` ([INDEX_FORMAT.md](docs/INDEX_FORMAT.md)) |
| `czytanki/` | tak | wygenerowane Czytanki i pliki ID (Markdown) |
| `wiedza/` | tak | indeks i kolejność fabuły (identyfikatory) |
| `tlumaczenie/` | tak | magazyn przekładów — **pochodna** `zwrotki/REJESTR.json` (`rebuild_store.py`) |
| `zwrotki/` | tak | zwrotki Tłumacza (`tlumacz/LC_PLn/`) i AI (`ai/`), rejestr `REJESTR.json` |
| `paczki_ai/` | tak | plan paczek AI (D-11) i słownik terminów |
| `assets/fonts/` | tak | wyłącznie czcionki na wolnej licencji + plik licencji |
| `local/` | tak (D-12) | archiwum pracy AI sprzed D-13 (fala 4, P59–P87) — tylko do wglądu, nic stąd nie zapisuje magazynu ([local/README.md](local/README.md)) |
| `google_drive/`, `downloads/` | **nie** | surowe ZIP-y od właściciela, pobrane lustra (wejścia `import_data.py`) |
| `build/`, `dist/`, `artifacts/` | **nie** | wyniki budowania (ZIP-y, snapshot Czytanek, katalog roboczy `rebuild_store`) |

**Budowanie czyta wyłącznie repozytorium.** Pakiety dla Tłumacza, paczka
`Lang/`, Czytanki i audyt aktualizacji biorą dane z `index/`,
`tlumaczenie/` i `zwrotki/` — nie z `local/`, nie z `google_drive/` i nie z
Dysku. Pliki od właściciela służą tylko do zbudowania lub odświeżenia `index/`.

## Windows i końce wierszy

Dokumenty i kod są wersjonowane z LF. Pliki `.bat`, `.cmd` i `.ps1` mają w
`.gitattributes` ustawione `-text` — Git zachowuje ich bajty także w „Download
ZIP” z GitHuba. Źródła `collector/` mają CRLF, `.ps1` ma UTF-8 BOM i zawiera
tylko ASCII, `.bat` jest ASCII. Builder i testy sprawdzają te bajty i
odrzucają odstępstwa zamiast je cicho naprawiać.
