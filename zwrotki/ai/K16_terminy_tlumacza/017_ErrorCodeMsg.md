# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ErrorCodeMsg` · elementów: 1

1. [AI · content] 보유한 E.G.O 기프트 동기화에 실패하여\n작업을 완료할 수 없습니다.
   źródło: ErrorCodeMsg.json :: dataList[id=servererror_egogift_not_exist].content
   EN: Failed to sync currently owned E.G.O Gift list.\nTask could not be completed.
   PL: Synchronizacja posiadanych E.G.O Gift nie powiodła się,\nnie można ukończyć zadania.
