# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `DawnOfGreenEventText` · elementów: 3

1. [AI · content] 1회 전투에서 지휘팀 팀장이 공격 스킬로 녹빛 여명 처치
   źródło: DawnOfGreenEventText.json :: dataList[id=missionConditionTitle_10007].content ; dataList[id=missionConditionTitle_20007].content
   EN: Dawn of Green entities defeated by the Control Team Captain's Attack Skill in a single Encounter
   PL: Pokonaj w jednej walce istoty Zielonego Świtu Umiejętnością ataku Szefa Zespołu Kontroli

2. [AI · content] 지휘팀 팀장이 적의 공격 스킬에 피해를 10회 미만으로 받고 생존한 상태로 제압 종료
   źródło: DawnOfGreenEventText.json :: dataList[id=missionConditionTitle_10008].content
   EN: Complete Suppression with Control Team Captain surviving and taking less than 10 hits from enemy Attack Skills
   PL: Zakończ Tłumienie, w którym Szef Zespołu Kontroli przeżyje, otrzymawszy mniej niż 10 trafień Umiejętnościami ataku wroga

3. [AI · content] 지휘팀 팀장이 적의 공격 스킬에 피해를 5회 미만으로 받고 생존한 상태로 제압 종료
   źródło: DawnOfGreenEventText.json :: dataList[id=missionConditionTitle_20008].content
   EN: Complete Suppression with Control Team Captain surviving and taking less than 5 hits from enemy Attack Skills
   PL: Zakończ Tłumienie, w którym Szef Zespołu Kontroli przeżyje, otrzymawszy mniej niż 5 trafień Umiejętnościami ataku wroga
