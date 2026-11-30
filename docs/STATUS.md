# Status

Stan na **2026-11-30** (E-090).

## Gdzie jesteśmy

- **Paczka do gry — patch v30:** `LCB_PL_Polski_26917622.zip` (`7 690 400` B,
  SHA-256 `752b4804…f547`, build Steam **`26917622`**): `2 422` pliki JSON,
  **`114 975 / 193 309` = `59,48%`** liści po polsku, fallback EN dla reszty,
  0 znaczników diagnostycznych. Zbudowana z repozytorium (`build_lang.py`).
- **Czytanki PL v19:** `LCB_Czytanki_PL_2026-11-30_v19.zip` — 112 plików MD w
  6 seriach (fabuła, plik ID, E.G.O, META, Historie Grzeszników, deploymenty),
  jedno polecenie `build_czytanki.py`. W Gicie także fabuła i plik ID EN/KR.
- **Magazyn przekładów (`tlumaczenie/`):** `1 552` pliki, **`11 934` wpisy
  Tłumacza** (zwrotki `LC_PL1`–`LC_PL4`: Prolog, Canto I–III, Intervallo I,
  opowiadanie Notatek Dantego, 36 historii Tożsamości Sezonu 1, akta
  Grzeszników, widoki rozdziałów/interfejsu, kwestie Tożsamości) i
  **`95 781` wpisów AI** (`"origin": "ai"`), `197` mówców/tytułów/miejsc.
  Magazyn jest **pochodną `zwrotki/REJESTR.json`** (`P01-P50`, `LC_PL1`–`4`,
  `R01`, `K01`–`K05`) — CI sprawdza zgodność bajt w bajt (D-13).
- **Nomenklatura Tłumacza (E-090):** wpisy AI ujednolicone z jego archiwum
  roboczym `stan_pracy.zip` — `K03` nazwy R1 (882 adresy), `K04` przecieki
  etykiet (1 587), `K05` terminy (3 549: Przełamanie, Przygnębienie,
  Zazdrość, Zniekształcenie, Lochy Lustra, Lustrzana Kolej Refrakcyjna…);
  słownik agentów `paczki_ai/SLOWNIK_TERMINOW.md` przepisany (§1–§3 + tabela
  form wycofanych).
- **AI-tymczasowe:** paczki `P01`–`P87` (D-11) i fala 4 (D-13: komentatorzy,
  piosenki, dymki, dzienniki obserwacji, zdarzenia Anomalii, kwestie E.G.O,
  lore Notatek Dantego, RPGSystem 6 742/6 742, kwestie 76 Tożsamości do
  Canto V) — zakończone. Fabuła (`StoryData/`) ma 0 wpisów AI; fabuła
  Canto V+ jest wyłącznie dla Tłumacza.
- **Dane gry (`index/`):** Localize `kr`/`en` z paczki zbieracza (build
  `26917622`, `2 464`/`2 421` plików); StaticData z OpenLethe `281f0bf9`
  (2026-11-27) — **ten sam build**, z tabelami Tożsamości `10117` i `11217`
  (E-086). Nowszego buildu gry nie ma.
- **Pakiety dla Tłumacza na Dysku:** bazowy `plik_dla_tlumacza_v2.zip`
  (`26652290`, E-008) i przyrostowy
  `pakiet_przyrostowy_26652290_do_26917622.zip` (E-013).
- **Repozytorium:** decyzje `D-01`…`D-13` (otwarta `O-08`), 91/91 testów,
  CI Ubuntu + Windows × Python 3.11/3.12 (kontrola indeksu, testy, zgodność
  magazynu z rejestrem). Jedyna lista narzędzi: [WORKFLOW.md](WORKFLOW.md).

## Następny krok

1. **Właściciel:**
   - zainstalować i przetestować w grze patch v30 (zmiany wobec v29: 5 911
     tekstów AI w nomenklaturze Tłumacza, bez przecieków „— opis] ” — E-090)
     i przeczytać Czytanki v19;
   - przekazywać kolejne zwrotki Tłumacza (`LC_PL5`…);
   - gdy zechce — zdecydować `O-08` (kwestie Tożsamości po Canto V).
2. **Agenci:** po każdej zwrotce Tłumacza: `zwrotki/tlumacz/LC_PLn/` → wpis w
   `zwrotki/REJESTR.json` → `rebuild_store.py --write` → patch → Czytanki;
   po aktualizacji gry: zbieracz → `import_data.py` → `audit_update.py` →
   pakiet przyrostowy. Każda praca AI wyłącznie procedurą D-13.
3. **Następna paczka AI (`B01`):** nazwy pasywek przeciwników i Anomalii,
   które fala 4 zostawiła po angielsku (ok. 1 370 wpisów, 646 nazw widocznych
   w deploymentach PL; E-089, lekcja 31).

## Otwarte decyzje

`O-08` — kwestie Tożsamości wydanych po Canto V ([DECYZJE.md](DECYZJE.md)).
