# `local/` — archiwum pracy AI sprzed D-13

Katalog jest w Gicie (D-12) jako **archiwum** materiałów roboczych fali 4 i
paczek `P51`–`P87` (zrzuty `tl_input_*`, `parts_*`, `pv_batch*`, buildery
`build_parts_*`, notatki `fala4/RESUME.md`). **Nic z tego katalogu nie jest
procedurą i nic nie zapisuje magazynu `tlumaczenie/`.**

- Wynik tej pracy jest w magazynie wyłącznie przez zwrotkę rekonstrukcyjną
  `zwrotki/ai/R01_rekonstrukcja_P51-P87_fala4/` (E-086), zarejestrowaną w
  `zwrotki/REJESTR.json`.
- Skrypty, które zapisywały magazyn z pominięciem importera
  (`pipeline/fala4_apply.py`, `fala4_kierownik_apply.py`,
  `fala4_names_apply.py`, `fala4_p84_apply.py`, `fala4_pv_apply.py`,
  `skills_batch_apply.py`, `tr_dante/dante_notes_apply.py`) oraz pochodny zrzut
  `fala4/scope.json` (10 MB) usunięto w E-086; są w historii Git (commit
  `3f937e4`).
- Nowa praca AI: wyłącznie procedura z [docs/WORKFLOW.md](../docs/WORKFLOW.md)
  („Jedna procedura dla każdego przekładu AI”).
- Pozostałe skrypty `pipeline/` (`fala4_build.py`, `fala4_limbo_audit.py`,
  `fala4_zarzadca_audit.py`, `merge_pkg.py`) tylko czytają magazyn i zapisują
  pliki robocze w `local/` (np. `fala4_build.py` odtwarza `scope.json`) — nie
  uruchamiaj ich w nowej pracy; zakres paczek wyznacza
  `tools/export_zwrotka_ai.py --tryb puste`.
