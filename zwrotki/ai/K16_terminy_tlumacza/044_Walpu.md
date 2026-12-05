# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Walpu` · elementów: 6

1. [AI · content] 환상체 1개체에게 화상, 출혈, 파열, 침잠 중 1개 효과의 위력을 일정 수치 이상 부여
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10018].content ; dataList[id=missionConditionTitle_20018].content
   EN: Inflict X+ Potency of (Burn, Bleed, Rupture, or Sinking) to a single Abnormality
   PL: Nałóż na jedną Anomalie określoną Siłę jednego z efektów: Oparzenie, Krwawienie, Rozerwanie albo Zatonięcie

2. [AI · content] 1회 전투에서 화상, 출혈, 파열, 침잠 피해로 환상체 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10019].content ; dataList[id=missionConditionTitle_20019].content
   EN: Defeat an Abnormality with Burn, Bleed, Rupture, or Sinking damage in a single Encounter
   PL: Pokonaj Anomalie obrażeniami Oparzenia, Krwawienia, Rozerwania albo Zatonięcia w jednej walce

3. [AI · content] 1회 전투에서 화상, 출혈, 파열, 침잠 피해로 여왕 요정 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10020].content ; dataList[id=missionConditionTitle_20020].content
   EN: Defeat the Fairy Queen with Burn, Bleed, Rupture, or Sinking damage in a single Encounter
   PL: Pokonaj Wróżkową Królową obrażeniami Oparzenia, Krwawienia, Rozerwania albo Zatonięcia w jednej walce

4. [AI · content] 한 턴에 적 하나에게 화상(특수 화상), 출혈, 파열, 침잠(특수 침잠) 피해를 8회 이상 입히고 제압 성공
   źródło: Walpu4EventText.json :: dataList[id=missionConditionTitle_10030].content
   EN: Complete Suppression after dealing (Unique)Burn, Bleed, Rupture, or (Unique)Sinking damage 8+ times to a single enemy
   PL: Ukończ Tłumienie, zadając jednemu wrogowi w jednej turze Oparzenie (specjalne), Krwawienie, Rozerwanie albo Zatonięcie (specjalne) 8 razy lub więcej

5. [AI · content] 한 턴에 적 하나에게 화상(특수 화상), 출혈, 파열, 침잠(특수 침잠) 피해를 18회 이상 입히고 제압 성공
   źródło: Walpu4EventText.json :: dataList[id=missionConditionTitle_20030].content
   EN: Complete Suppression after dealing (Unique)Burn, Bleed, Rupture, or (Unique)Sinking damage 18+ times to a single enemy
   PL: Ukończ Tłumienie, zadając jednemu wrogowi w jednej turze Oparzenie (specjalne), Krwawienie, Rozerwanie albo Zatonięcie (specjalne) 18 razy lub więcej

6. [AI · content] 1회 전투에서 복지팀 우수 직원 버프가 있는 아군의 스킬로 적에게 침잠 또는 파열 위력을 일정 수치 이상 부여
   źródło: Walpu6EventText.json :: dataList[id=missionConditionTitle_10053].content ; dataList[id=missionConditionTitle_20058].content
   EN: Have the Welfare Team Model Employee inflict a certain amount of Sinking or Rupture Potency with its Skills in an Encounter
   PL: W jednej walce Wzorowy Pracownik Zespołu Dobrobytu nakłada Umiejętnościami określoną Siłę Zatonięcia albo Rozerwania na wroga
