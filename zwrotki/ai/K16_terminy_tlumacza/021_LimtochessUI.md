# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LimtochessUI` · elementów: 16

1. [AI · content] 충전 횟수가 7 미만이고 체력 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용. 충전 횟수 15 초과·체력 85% 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10116].content
   EN: Use a Defense Skill instead of Skill 1 if Charge Count is fewer than 7 and HP is at 60%+ after paying the HP cost. Also use a Defense Skill if Charge Count is at 15+ and HP is below 85%
   PL: Użyj Umiejętności obrony zamiast Umiejętności 1 przy Liczniku Ładunku poniżej 7 i HP 60%+ po zapłacie kosztu HP. Używaj też Umiejętności obrony przy Liczniku Ładunku 15+ i HP poniżej 85%

2. [AI · content] 공격받을 때 진동 횟수가 6 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10207].content
   EN: When targeted by an attack, use a Defense Skill if Tremor Count is fewer than 6
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony przy Liczniku Drżenia poniżej 6

3. [AI · content] 공격받을 때 충전 횟수가 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10210].content ; dataList[id=limtochess_defense_identity_condition_10506].content ; dataList[id=limtochess_defense_identity_condition_10709].content ; dataList[id=limtochess_defense_identity_condition_10914].content
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 5
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony przy Liczniku Ładunku poniżej 5

4. [AI · content] 공격받을 때 자기 화상이 10 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10211].content
   EN: Use a Defense Skill when targeted by an attack and this unit has 10+ Burn on self
   PL: Użyj Umiejętności obrony, gdy jesteś celem ataku i masz 10+ Oparzenia na sobie

5. [AI · content] 충전 횟수가 5 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10503].content ; dataList[id=limtochess_defense_identity_condition_10905].content
   EN: Use a Defense Skill instead of Skill 1 if Charge Count is fewer than 5
   PL: Użyj Umiejętności obrony zamiast Umiejętności 1 przy Liczniku Ładunku poniżej 5

6. [AI · content] 공격받을 때, 체력이 50% 이하이고 K사 앰플이 2 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10605].content
   EN: When targeted by an attack, use a Defense Skill if this unit has 50% or less HP and fewer than 2 K Corp Ampules
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony, gdy masz 50% HP lub mniej i mniej niż 2 Ampułki K Corp.

7. [AI · content] 공격받을 때 충전 횟수가 10 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10612].content
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 10
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony przy Liczniku Ładunku poniżej 10

8. [AI · content] 충전 횟수가 15 미만이고 과충전을 준비할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10713].content
   EN: Use a Defense Skill at fewer than 15 Charge Count if Overcharge can be readied
   PL: Użyj Umiejętności obrony przy Liczniku Ładunku poniżej 15, gdy można przygotować Nadładowanie

9. [AI · content] 공격받을 때 진동 횟수가 3 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11010].content
   EN: When targeted by an attack, use a Defense Skill if Tremor Count is fewer than 3
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony przy Liczniku Drżenia poniżej 3

10. [AI · content] 공격받을 때 충전 횟수가 15 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11110].content
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 15
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony przy Liczniku Ładunku poniżej 15

11. [AI · content] [권장 속성 : 타격·나태·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_alley].content
   EN: [Recommended: Blunt · Sloth · Pride]
   PL: [Zalecane Grzechy: Uderzenie · Lenistwo · Pycha]

12. [AI · content] [권장 속성 : 관통·색욕·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_cleaners].content
   EN: [Recommended: Pierce · Lust · Pride]
   PL: [Zalecane Grzechy: Przebicie · Żądza · Pycha]

13. [AI · content] [권장 속성 : 타격·나태·질투]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_ricardo].content
   EN: [Recommended: Blunt · Sloth · Envy]
   PL: [Zalecane Grzechy: Uderzenie · Lenistwo · Zazdrość]

14. [AI · content] E.G.O 기프트 현황
   źródło: LimtochessUI.json :: dataList[id=limtochess_giftstatus_title].content
   EN: E.G.O Gift Status
   PL: Stan E.G.O Gift

15. [AI · content] N사 E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_n_corp_ego].content
   EN: N Corp. E.G.O
   PL: E.G.O N Corp.

16. [AI · content] N사 광신도
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_n_corp_fanatic].content
   EN: N Corp. Fanatic
   PL: Fanatyk N Corp.
