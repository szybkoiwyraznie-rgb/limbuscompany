# Zwrotka AI K21 — tagi Tożsamości (UnitKeyword) i odwołania do nich w formach Tłumacza

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K21_tagi_tozsamosci.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BuffAbilities` · elementów: 1

1. [AI · desc] 새로운 적이 증원되면, 전투 시작 시 해당 적에게 출혈 5, 출혈 횟수 3 부여. 아군에 <혈귀>가 있다면, 위 조건 만족 시 모든 적의 출혈을 1회 발동시키고, 모든 적의 출혈 횟수 1 감소
   źródło: BuffAbilities.json :: dataList[id=MRR514].desc
   EN: When Backup enemies enter the battle, inflict 5 Bleed and +3 Bleed against them at Combat Start. If there is a <Bloodfiend> among allies: when above conditions are met: activate Bleed on all enemies once and reduce their Bleed Count by 1
   PL: Gdy wzmocnienia wprowadzą nowych wrogów, na początku ich walki nakłada na nich 5 Krwawienia i 3 Licznika Krwawienia. Jeśli wśród sojuszników jest <Krwiopijca>, po spełnieniu powyższego warunku wywołuje Krwawienie wszystkich wrogów i maleje Licznik Krwawienia wszystkich wrogów o 1
