# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleHint` · elementów: 2

1. [AI · content] 집중 전투 중에는 선택지가 발생하고 결과에 따라 다양한 효과나 E.G.O 기프트를 얻을 수 있습니다.
   źródło: BattleHint.json :: dataList[id=27].content
   EN: When confronting Abnormalities in Focused Encounters, you may come across situations requiring you to make a choice; depending on the outcome, you might receive various effects or even E.G.O Gifts.
   PL: Podczas starć skupionych mogą pojawić się wydarzenia wymagające wyboru — w zależności od wyniku można uzyskać rozmaite efekty lub E.G.O Gift.

2. [AI · content] 던전을 진행하면서 선택지와 전투로 E.G.O 기프트를 얻을 수 있습니다.
   źródło: BattleHint.json :: dataList[id=29].content
   EN: You can obtain E.G.O Gifts from both checks and battles as you progress through a Dungeon.
   PL: Podczas eksploracji lochu E.G.O Gift można zdobywać zarówno z wydarzeń, jak i z walk.
