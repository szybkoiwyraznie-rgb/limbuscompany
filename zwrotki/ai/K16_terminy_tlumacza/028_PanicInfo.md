# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `PanicInfo` · elementów: 2

1. [AI · lowMoraleDescription] 턴 시작시 취약 1, 체력 회복 증가 1 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: PanicInfo-a1c8p2.json :: dataList[id=1055].lowMoraleDescription
   EN: Turn Start: gain 1 Fragile and 1 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: Początek Tury: zyskaj 1 Wrażliwości i 1 Wzmocnienia Leczenia PŻ. Przy Trafieniu: nałóż 1 Rozerwania i 1 Krwawienia

2. [AI · panicDescription] 턴 시작시 취약 2, 체력 회복 증가 2 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: PanicInfo-a1c8p2.json :: dataList[id=1055].panicDescription
   EN: Turn Start: gain 2 Fragile and 2 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: Początek Tury: zyskaj 2 Wrażliwości i 2 Wzmocnienia Leczenia PŻ. Przy Trafieniu: nałóż 1 Rozerwania i 1 Krwawienia
