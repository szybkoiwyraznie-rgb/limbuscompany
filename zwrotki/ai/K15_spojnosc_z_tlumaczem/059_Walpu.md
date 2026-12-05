# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Walpu` · elementów: 16

1. [AI · content] 1회 전투에서 새벽 사무소 해결사를 모두 처치한 상태로 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_10159].content ; dataList[id=missionConditionTitle_20080].content
   EN: Complete the Reception after defeating all Dawn Office Fixers in a single Encounter
   PL: Ukończ Przyjęcie, pokonawszy wszystkich Fikserów Biura Jutrzenka w jednej walce

2. [AI · content] 1회 전투에서 쐐기 사무소 해결사를 모두 처치한 상태로 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_10160].content ; dataList[id=missionConditionTitle_20081].content
   EN: Complete the Reception after defeating all Wedge Office Fixers in a single Encounter
   PL: Ukończ Przyjęcie, pokonawszy wszystkich Fikserów Biura Klin w jednej walce

3. [AI · content] 새벽 사무소 / 쐐기 사무소 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_10161].content ; dataList[id=missionConditionTitle_20082].content
   EN: Complete the Dawn Office / Wedge Office Reception
   PL: Ukończ Przyjęcie Biura Jutrzenka / Biura Klin

4. [AI · content] 쐐기 사무소 해결사들의 연계 스킬을 5회 이상 발동시키지 않고 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_10166].content
   EN: Complete the Reception with fewer than 5 activations of the Wedge Office Fixers' combo Skills
   PL: Ukończ Przyjęcie z mniej niż 5 aktywacjami Umiejętności łączonych Fikserów Biura Klin

5. [AI · content] 아군이 1회 전투에서 필립의 타오르는 일격 스킬과의 합을 1회 이상 승리하고 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_20086].content
   EN: Complete the Reception after an ally wins at least 1 Clash against Philip's "Blazing Strike" Skill in a single Encounter
   PL: Ukończ Przyjęcie, gdy sojusznik wygra co najmniej 1 Starcie z Umiejętnością „Płonący cios” Philipa w jednej walce

6. [AI · content] 쐐기 사무소 해결사들의 연계 스킬을 3회 이상 발동시키지 않고 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_20089].content
   EN: Complete the Reception with fewer than 3 activations of the Wedge Office Fixers' combo Skills
   PL: Ukończ Przyjęcie z mniej niż 3 aktywacjami Umiejętności łączonych Fikserów Biura Klin

7. [AI · content] 새벽 사무소 / 쐐기 사무소
   źródło: Walpu10EventText.json :: dataList[id=walpu_battle_name_10574].content ; dataList[id=walpu_battle_name_10575].content ; dataList[id=walpu_battle_name_10576].content ; dataList[id=walpu_battle_name_10577].content
   EN: Dawn Office / Wedge Office
   PL: Biuro Jutrzenka / Biuro Klin

8. [AI · content] 1회 전투에서 여왕 요정의 양 팔 부위를 파괴하고 제압 성공
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10014].content ; dataList[id=missionConditionTitle_20014].content
   EN: Complete Suppression after breaking both of the Fairy Queen's Arms in a single Encounter
   PL: Ukończ Tłumienie, zniszczywszy obie części ramion Wróżkowej Królowej w jednej walce

9. [AI · content] 여왕 요정이 요정 덩이를 1마리도 처치하지 않고 제압 성공
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10015].content ; dataList[id=missionConditionTitle_20015].content
   EN: Complete Suppression without the Fairy Queen defeating any of the Fairy Masses
   PL: Ukończ Tłumienie, gdy Wróżkowa Królowa nie pokona ani jednej Zgraji Wróżek

10. [AI · content] 1회 전투에서 여왕 요정이 요정 덩이를 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10016].content ; dataList[id=missionConditionTitle_20016].content
   EN: Let Fairy Queen defeat a Fairy Mass in a single Encounter
   PL: W jednej walce Wróżkowa Królowa pokonuje Zgraję Wróżek

11. [AI · content] 1회 전투에서 1턴에 여왕 요정이 요정 덩이를 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10017].content
   EN: Let Fairy Queen defeat a Fairy Mass in the first turn of a single Encounter
   PL: W jednej walce Wróżkowa Królowa pokonuje Zgraję Wróżek w pierwszej turze

12. [AI · content] 1회 전투에서 화상, 출혈, 파열, 침잠 피해로 여왕 요정 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_10020].content ; dataList[id=missionConditionTitle_20020].content
   EN: Defeat the Fairy Queen with Burn, Bleed, Rupture, or Sinking damage in a single Encounter
   PL: Pokonaj Wróżkową Królową obrażeniami Podpalenia, Krwawienia, Rozdarcia albo Zatonięcia w jednej walce

13. [AI · content] 1회 전투에서 1턴 안에 여왕 요정이 요정 덩이를 일정 수 이상 처치
   źródło: Walpu3EventText.json :: dataList[id=missionConditionTitle_20017].content
   EN: Let Fairy Queen defeat X+ Fairy Mass within a single turn of a single Encounter
   PL: W jednej walce Wróżkowa Królowa pokonuje określoną liczbę Zgraj Wróżek w ciągu jednej tury

14. [AI · content] 1회 전투에서 저돌적인 톱니 광신도 처치
   źródło: Walpu5EventText.json :: dataList[id=missionConditionTitle_10040].content ; dataList[id=missionConditionTitle_20042].content
   EN: Defeat an Aggressive Gear Fanatic in an Encounter
   PL: Pokonaj Szarżującego fanatyka Zębatki w jednej walce

15. [AI · content] 현재 체력이 최대 체력의 80% 이상인 저돌적인 톱니 광신도를 공격 스킬 1회 사용으로 처치
   źródło: Walpu5EventText.json :: dataList[id=missionConditionTitle_10046].content ; dataList[id=missionConditionTitle_20050].content
   EN: Defeat an Aggressive Gear Fanatic with 80%+ HP with a single Attack Skill
   PL: Pokonaj Szarżującego fanatyka Zębatki z HP 80% lub wyższym jednym użyciem Umiejętności ataku

16. [AI · content] 1회 전투에서 잊혀진 기사의 검 소환 후 1회 이상 부활하지 않고 클리어
   źródło: Walpu6EventText.json :: dataList[id=missionConditionTitle_10049].content
   EN: Complete the Encounter without letting Sword of a Forgotten Knight revive once or more after they are summoned
   PL: W jednej walce ukończ walkę bez odrodzenia Miecza Zapomnianego Rycerza po przywołaniu
