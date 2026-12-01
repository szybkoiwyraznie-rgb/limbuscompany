# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleUIText` · elementów: 8

1. [AI · content] 사용된 K사 앰플
   źródło: BattleUIText.json :: dataList[id=KAA1C9ActivateEffect].content
   EN: Used K Corp. Ampule
   PL: Zużyta Ampułka K Corp.

2. [AI · content] E.G.O 기프트 획득
   źródło: BattleUIText.json :: dataList[id=get_ego_gift].content
   EN: E.G.O Gift GET
   PL: Zdobyto E.G.O Gift

3. [AI · content] E.G.O 기프트를 획득했습니다.
   źródło: BattleUIText.json :: dataList[id=get_ego_gift_desc].content
   EN: E.G.O Gift GET!
   PL: Zdobyto E.G.O Gift!

4. [AI · content] 타격
   źródło: BattleUIText.json :: dataList[id=hit].content
   EN: Blunt
   PL: Uderzenie

5. [AI · content] 타격 내성
   źródło: BattleUIText.json :: dataList[id=hit_resistance].content
   EN: Blunt Res.
   PL: Odp. na Uderzenie

6. [AI · content] 관통
   źródło: BattleUIText.json :: dataList[id=penetrate].content
   EN: Pierce
   PL: Przebicie

7. [AI · content] 관통 내성
   źródło: BattleUIText.json :: dataList[id=penetrate_resistance].content
   EN: Pierce Res.
   PL: Odp. na Przebicie

8. [AI · content] 진동 폭발!
   źródło: BattleUIText.json :: dataList[id=vibration_explosion].content
   EN: Tremor Burst!
   PL: Wyładowanie Drżenia!
