# Zwrotka AI K13 — Lalka z Gliny Zagłady i Kalendarz Zagłady zamiast Clay Doll / Doomsday Calendar

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K13_lalka_z_gliny.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 4

1. [AI · desc] 종말 토우를 전부 잡으면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139001].desc
   EN: The battle proceeds to the next phase after all the Clay Dolls are defeated
   PL: Bitwa przechodzi do następnej fazy po pokonaniu wszystkich Lalek z Gliny Zagłady

2. [AI · desc] 체력이 0이 되면 사망하지 않고, 행동, 타겟팅 불가 상태가 됨\n종말 달력 제압 시 함께 제압됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139101].desc
   EN: Does not die at 0 HP; instead, remains on the stage as an immobile and untargetable unit.\nSuppressed when the Doomsday Calendar is suppressed
   PL: nie ginie przy 0 HP; zamiast tego pozostaje na arenie jako jednostka niezdolna do działania, której nie można wybrać jako celu.\nZostaje pokonana razem z Kalendarzem Zagłady

3. [AI · desc] 종말 토우를 전부 잡으면 페이즈가 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=800201].desc
   EN: The battle proceeds to the next phase after all the Clay Dolls are defeated.
   PL: Bitwa przechodzi do następnej fazy po pokonaniu wszystkich Lalek z Gliny Zagłady.

4. [AI · desc] 체력이 0이 되면 사망하지 않고, 행동, 타겟팅 불가 상태가 된다.\n종말 달력 제압 시 함께 제압된다.
   źródło: Passives_Abnormality.json :: dataList[id=800301].desc
   EN: Does not die at 0 HP; instead, remains on the stage as an immobile and untargetable unit.\nSuppressed when the Doomsday Calendar is suppressed.
   PL: nie ginie przy 0 HP; zamiast tego pozostaje na arenie jako jednostka niezdolna do działania, której nie można wybrać jako celu.\nZostaje pokonana razem z Kalendarzem Zagłady.
