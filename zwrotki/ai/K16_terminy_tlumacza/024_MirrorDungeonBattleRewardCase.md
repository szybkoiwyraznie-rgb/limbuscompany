# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `MirrorDungeonBattleRewardCase` · elementów: 5

1. [AI · content] 코스트 {0} 획득\n{1}% 확률로 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_all_tier_gift_acquisition].content
   EN: Gain {0} Cost\n{1}% chance to gain a random E.G.O Gift
   PL: Zyskaj {0} Kosztu\n{1}% szansy na losowy E.G.O Gift

2. [AI · content] 코스트 {0} 획득\n{1}% 확률로 {2}등급 이하의 무작위 (입장 시 선택한 키워드) E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition].content
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} or lower E.G.O Gift of the Keyword Category selected at the start of the Mirror Dungeon
   PL: Zyskaj {0} Kosztu\n{1}% szansy na losowy E.G.O Gift rangi {2} lub niższej (z kategorii słowa kluczowego wybranego na starcie)

3. [AI · content] 코스트 {0} 획득\n{1}% 확률로 {2}등급 무작위 {3} E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword].content
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} {3} E.G.O Gift
   PL: Zyskaj {0} Kosztu\n{1}% szansy na losowy E.G.O Gift ({3}) rangi {2}

4. [AI · content] 코스트 {0} 획득\n{1}% 확률로 {2}등급 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword_none_or_random].content
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} E.G.O Gift
   PL: Zyskaj {0} Kosztu\n{1}% szansy na losowy E.G.O Gift rangi {2}

5. [AI · content] {0}등급 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_random_gift_acquisition].content
   EN: Gain a random Tier {0} E.G.O Gift
   PL: Zyskaj losowy E.G.O Gift rangi {0}
