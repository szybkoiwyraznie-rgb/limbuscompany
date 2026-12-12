# Zwrotka AI B04 — Aktualizacja 27030324: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `BattleKeywords` · elementów: 6

1. [AI · desc] - 최댓값: 40\n- 수치 1당 르루주 소속이 가하는 피해량 +5% (최대 +200%)\n- 수치 10당 르루주 소속의 합 위력 +1 (최대 +3)
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].desc
   limit: do 190 znaków
   EN: - Max Stack: 40\n- "Le Rouge" units deal +5% damage for every Stack (max 200%)\n- "Le Rouge" units gain Clash Power +1 for every 10 Stacks (max +3)
   PL: - Maks.: 40\n- jednostki Le Rouge zadają +5% obrażeń za każdy 1 (maks. +200%)\n- jednostki Le Rouge zyskują Moc Starcia +1 za każde 10 (maks. +3)

2. [AI · flavor] 이 낡고 냄새나는 골목은 이제부터 르루주의 플래그십 스토어가 될 것이랍니다. 저희의 신께서 찾아오실 수 있도록 준비해야죠.
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].flavor
   limit: do 240 znaków
   EN: This dilapidated, foul-smelling alley is to become Le Rouge's flagship fashion store. We will dress it, prepare it with everything in our power so that our new god may find Their way home.
   PL: Ten zaniedbany, cuchnący zaułek stanie się odtąd flagowym sklepem Le Rouge. Musimy wszystko przygotować, aby nasz bóg mógł do nas przybyć.

3. [AI · name] 붉은 신 맞이
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].name
   limit: do 40 znaków
   EN: Welcoming the Crimson God
   PL: Powitanie Szkarłatnego Boga

4. [AI · desc] 받는 피해 -50%\n가중치 2 이상 E.G.O 스킬에 받는 피해 +100%
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].desc
   limit: do 120 znaków
   EN: Take -50% damage\nTake +100% damage from E.G.O Skills with 2+ Atk Weight
   PL: Otrzymuje -50% obrażeń\nOtrzymuje +100% obrażeń od Umiejętności E.G.O z Wagą Ataku 2+

5. [AI · flavor] 상냥하게 요람을 보듬다가도, 방향성에 어긋난 것을 매섭게 쳐내는 늘어진 자락
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].flavor
   limit: do 170 znaków
   EN: A trailing sleeve hem that tenderly enfolds the cradle, yet ruthlessly sweeps aside anything that strays from the chosen course.
   PL: Zwisający rąbek, który czule otula kołyskę, a zarazem bezlitośnie odtrąca wszystko, co zbacza z obranego kierunku.

6. [AI · name] 소맷자락
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].name
   limit: do 40 znaków
   EN: Trailing Sleeve
   PL: Rąbek Rękawa
