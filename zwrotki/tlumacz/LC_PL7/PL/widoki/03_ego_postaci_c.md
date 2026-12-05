# E.G.O Grzeszników — karty, Przebudzenie, Korozja, pasywki i kwestie (część c) — Limbus Company

Każde E.G.O zgrupowane razem: nazwa i opis ekwipunku, umiejętność Przebudzenia (Awakening), umiejętność Korozji (Corrosion), pasywka oraz kwestie głosowe.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## E.G.O [20706] Binds (구속) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20706`

1. [Karta E.G.O — nazwa] 구속
   źródło: Egos.json :: dataList[id=20706].name
   limit: do 40 znaków
   EN: Binds
   PL: Więzy
2. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20706].desc
   limit: do 120 znaków
   EN: Heathcliff’s E.G.O Gear
   PL:
3. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 구속
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].name ; dataList[id=2070611].levelList[level=3].name ; dataList[id=2070611].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 묶인 왕
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].abName ; dataList[id=2070611].levelList[level=3].abName ; dataList[id=2070611].levelList[level=4].abName
   limit: do 40 znaków
   EN: The King in Binds
   PL:
5. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — opis] [EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].desc ; dataList[id=2070611].levelList[level=3].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill], [Binding], [ForwardToTheKing], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [ForwardToTheKing] = 왕의 앞으로 / Before the King; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EndSkill] For 3 turns, lose 10 SP at Turn End\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 1 [Enhancement]
   PL:
6. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL:
7. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL:
8. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL:
9. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL:
10. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2070611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2070611].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2070611].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheBoundKing] 1, [Enhancement] 2 얻음
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070611].levelList[level=4].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill], [Binding], [ForwardToTheBoundKing], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [ForwardToTheBoundKing] = 묶인 왕의 앞으로 / Before the King in Binds; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EndSkill] For 3 turns, lose 10 SP at Turn End\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheBoundKing], and 2 [Enhancement]
   PL:
14. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 구속
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].name ; dataList[id=2070621].levelList[level=3].name ; dataList[id=2070621].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 묶인 왕
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].abName ; dataList[id=2070621].levelList[level=3].abName ; dataList[id=2070621].levelList[level=4].abName
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 2 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 2명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Binding], [ForwardToTheKing], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [ForwardToTheKing] = 왕의 앞으로 / Before the King; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 2 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding] and 3 [Enhancement] to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max 2)
   PL:
17. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070621].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL:
18. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2070621].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2070621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2070621].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2070621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=2070621].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2070621].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 2 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3, <style="highlight">[AzureDamageUp]</style> 1 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">3</style>명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=3].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [Binding], [ForwardToTheKing], [Enhancement], [AzureDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [ForwardToTheKing] = 왕의 앞으로 / Before the King; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AzureDamageUp] = 우울 피해량 증가 / Gloom DMG Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 2 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding], 3 [Enhancement], and 1 <style="highlight">[AzureDamageUp]</style> to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max <style="highlight">3</style>)
   PL:
22. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 3 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3, [AzureDamageUp] <style="highlight">2</style> 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">4</style>명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [Binding], [ForwardToTheKing], [Enhancement], [AzureDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [ForwardToTheKing] = 왕의 앞으로 / Before the King; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AzureDamageUp] = 우울 피해량 증가 / Gloom DMG Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 3 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding], 3 [Enhancement], and <style="highlight">2</style> [AzureDamageUp] to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max <style="highlight">4</style>)
   PL:
23. [Pasywka E.G.O — nazwa] 구속의 사슬
   źródło: Passive_Ego.json :: dataList[id=2070611].name
   limit: do 40 znaków
   EN: Chains of Binding
   PL: Łańcuchy więzów
24. [Pasywka E.G.O — opis] - 전투 시작 시 자신의 스킬을 포함한 공명 중 가장 높은 공명이 4 이상이 되었다면, 자신과 공명에 포함된 모든 아군에게 [AttackUp] 3, [DefenseUp] 3 부여\n- 해당 공명이 완전 공명이면, 추가 2 부여
   źródło: Passive_Ego.json :: dataList[id=2070611].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: - Combat Start: At 4+ highest Reson. that includes this unit's Skills, apply 3 [AttackUp] and 3 [DefenseUp] to self and all allies who were a part of that Reson.\n- If the said Reson. was an A-Reson., apply 2 additional [AttackUp] and [DefenseUp]
   PL:
25. [Głos E.G.O [battle_awaken_20706_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20706_1].desc
   limit: do 120 znaków
   EN: E.G.O Activation
   PL: Aktywacja E.G.O
26. [Głos E.G.O [battle_awaken_20706_1] (E.G.O Activation)] 나는 이 왕좌에 묶여 홀로 통치하는 자일지니…
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20706_1].dlg
   limit: do 120 znaków
   EN: I am bound to reign alone atop this solitary throne...
   PL: Oto ja, przykuty do tego tronu, by władać w samotności…
27. [Głos E.G.O [battle_erosion_20706_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20706_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
28. [Głos E.G.O [battle_erosion_20706_1] (E.G.O Corrosion)] 이 끈은 붕대이자 족쇄… 대체 언제 나를 놓아줄 셈인 거냐!!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20706_1].dlg
   limit: do 120 znaków
   EN: These strands bandage and shackle me... When shall I be released?!!
   PL: Te więzy to bandaże i kajdany… Kiedy ty mnie wreszcie puścisz?!!

## E.G.O [20707] Fell Bullet (흉탄) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20707`

29. [Karta E.G.O — nazwa] 흉탄
   źródło: Egos.json :: dataList[id=20707].name
   limit: do 40 znaków
   EN: Fell Bullet
   PL: Złowieszcza Kula
30. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20707].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 흉탄
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].name ; dataList[id=2070711].levelList[level=3].name ; dataList[id=2070711].levelList[level=4].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 흉탄의 사수
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].abName ; dataList[id=2070711].levelList[level=3].abName ; dataList[id=2070711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Der Fluchschütze
   PL:
33. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2)만큼 얻음\n[BeforeAttack] [BoseProjektil]당 [Breath] 1 얻음 (최대 3)\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. +2) [BoseProjektil] instead\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max 3)\n[EndSkill] Lose every [BoseProjektil]
   PL:
34. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [BoseProjektil]당 크리티컬 피해량 +5% (최대 35%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BoseProjektil]
   znaczenie tagów: [BoseProjektil] = 찢어진 추억 / Torn Memory
   EN: +5% Damage on Critical Hit for every [BoseProjektil] (max 35%)
   PL:
35. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL:
36. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=2070711].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2070711].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict 3 [Sinking]
   PL:
37. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 2, efekt 4 — opis] [CriticalTargetKill] 자신에게 [Bullet] 효과가 있으면, [Bullet] 1 얻음 (전투 당 2회)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=1].coinlist[#1].coindescs[#3].desc ; dataList[id=2070711].levelList[level=3].coinlist[#1].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalTargetKill], [Bullet]
   znaczenie tagów: [CriticalTargetKill] = [크리티컬 처치 시] / [On Crit Kill]; [Bullet] = 탄환 / Ammo
   EN: [CriticalTargetKill] If this unit has the [Bullet] effect, gain 1 [Bullet] (2 times per Encounter)
   PL:
38. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2)만큼 얻음\n[BeforeAttack] [BoseProjektil]당 [Breath] 1 얻음 (최대 <style="highlight">4</style>)\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=3].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. + 2) [BoseProjektil] instead\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max <style="highlight">4</style>)\n[EndSkill] Lose every [BoseProjektil]
   PL:
39. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [BoseProjektil]당 크리티컬 피해량 +<style="highlight">10</style>% (최대 <style="highlight">70</style>%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BoseProjektil]
   znaczenie tagów: [BoseProjektil] = 찢어진 추억 / Torn Memory
   EN: +<style="highlight">10</style>% Damage on Critical Hit for every [BoseProjektil] (max <style="highlight">70</style>%)
   PL:
40. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL:
41. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2)만큼 얻음\n[BeforeAttack] [BoseProjektil]당 [Breath] 1 얻음 (최대 <style="highlight">7</style>)\n[BeforeAttack] 자신의 [Breath] 횟수 1 증가\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. + 2) [BoseProjektil] instead\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max <style="highlight">7</style>)\n[BeforeAttack] Gain +1 [Breath] Count\n[EndSkill] Lose every [BoseProjektil]
   PL:
42. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [BoseProjektil]당 크리티컬 피해량 +<style="highlight">15</style>% (최대 <style="highlight">105</style>%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BoseProjektil]
   znaczenie tagów: [BoseProjektil] = 찢어진 추억 / Torn Memory
   EN: +<style="highlight">15</style>% Damage on Critical Hit for every [BoseProjektil] (max <style="highlight">105</style>%)
   PL:
43. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL:
44. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 4 — opis] [CriticalTargetKill] 자신에게 [Bullet] 효과가 있으면, [Bullet] 1 얻음 (전투 당 3회)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070711].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalTargetKill], [Bullet]
   znaczenie tagów: [CriticalTargetKill] = [크리티컬 처치 시] / [On Crit Kill]; [Bullet] = 탄환 / Ammo
   EN: [CriticalTargetKill] If this unit has the [Bullet] effect, gain 1 [Bullet] (3 times per Encounter)
   PL:
45. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 흉탄
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=1].name ; dataList[id=2070721].levelList[level=3].name ; dataList[id=2070721].levelList[level=4].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 흉탄의 사수
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=1].abName ; dataList[id=2070721].levelList[level=3].abName ; dataList[id=2070721].levelList[level=4].abName
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2) 만큼 얻음\n[BeforeAttack] [BoseProjektil]당 피해량 +2% (최대 14%)\n[BeforeAttack] [BoseProjektil]당 호흡 1 얻음 (최대 3)\n[BeforeAttack] 자신의 [Breath] 5당 피해량 +3% (최대 15%)\n[BeforeAttack] 자신의 [Breath] 5 소모\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. + 2) [BoseProjektil] instead\n[BeforeAttack] Deal +2% damage for every [BoseProjektil] (max 14%)\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max 3)\n[BeforeAttack] Deal +3% damage for every 5 [Breath] on self (max 15%)\n[BeforeAttack] Consume 5 [Breath] on self\n[EndSkill] Lose every [BoseProjektil]
   PL:
48. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2, [Sinking] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and 2 [Sinking]
   PL:
49. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2) 만큼 얻음\n<style="highlight">[BeforeAttack] [BoseProjektil]이 3 이상이면, 공격 가중치 1 증가</style>\n[BeforeAttack] [BoseProjektil]당 피해량 +2% (최대 14%)\n[BeforeAttack] [BoseProjektil]당 호흡 1 얻음 (최대 <style="highlight">4</style>)\n[BeforeAttack] 자신의 [Breath] 5당 피해량 +<style="highlight">4</style>% (최대 <style="highlight">20</style>%)\n[BeforeAttack] 자신의 [Breath] 5 소모\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=3].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. + 2) [BoseProjektil] instead\n<style="highlight">[BeforeAttack] At 3+ [BoseProjektil], gain 1 Atk Weight</style>\n[BeforeAttack] Deal +2% damage for every [BoseProjektil] (max 14%)\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max <style="highlight">4</style>)\n[BeforeAttack] Deal +<style="highlight">4</style>% damage for every 5 [Breath] on self (max <style="highlight">20</style>%)\n[BeforeAttack] Consume 5 [Breath] on self\n[EndSkill] Lose every [BoseProjektil]
   PL:
50. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3, [Sinking] 3 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and 3 [Sinking]
   PL:
51. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수 + 1)만큼 [BoseProjektil]을 얻음 (최대 7)\n- 해당 공명이 완전 공명이면 [BoseProjektil]을 (최대 공명 수 + 2) 만큼 얻음\n[BeforeAttack] [BoseProjektil] <style="highlight">3당</style> 공격 가중치 1 증가 <style="highlight">(최대 2)</style>\n[BeforeAttack] [BoseProjektil]당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">21</style>%)\n[BeforeAttack] [BoseProjektil]당 호흡 1 얻음 (최대 <style="highlight">7</style>)\n[BeforeAttack] 자신의 [Breath] 5당 피해량 +<style="highlight">5</style>% (최대 <style="highlight">25</style>%)\n[BeforeAttack] 자신의 [Breath] 5 소모\n[EndSkill] [BoseProjektil] 전부 소모
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070721].levelList[level=4].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [BoseProjektil], [Breath], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BoseProjektil] = 찢어진 추억 / Torn Memory; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (highest Reson. + 1) [BoseProjektil] (max 7)\n- If it was an A-Reson., gain (highest Reson. + 2) [BoseProjektil] instead\n[BeforeAttack] Gain 1 Atk Weight for <style="highlight">every 3 [BoseProjektil] (max 2)</style>\n[BeforeAttack] Deal +<style="highlight">3</style>% damage for every [BoseProjektil] (max <style="highlight">21</style>%)\n[BeforeAttack] Gain 1 [Breath] for every [BoseProjektil] (max <style="highlight">7</style>)\n[BeforeAttack] Deal +<style="highlight">5</style>% damage for every 5 [Breath] on self (max <style="highlight">25</style>%)\n[BeforeAttack] Consume 5 [Breath] on self\n[EndSkill] Lose every [BoseProjektil]
   PL:
52. [Pasywka E.G.O — nazwa] 뭉개진 펜던트
   źródło: Passive_Ego.json :: dataList[id=2070711].name
   limit: do 40 znaków
   EN: Crushed Pendant
   PL: Zgnieciony wisiorek
53. [Pasywka E.G.O — opis] 전투 시작 시 최대 공명이 3 이상이면, [Breath] 3 얻음.
   źródło: Passive_Ego.json :: dataList[id=2070711].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Combat Start: At 3+ highest Reson., gain 3 [Breath].
   PL:
54. [Głos E.G.O [battle_awaken_20707_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20707_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Głos E.G.O [battle_awaken_20707_1] (E.G.O Activation)] 도망쳐봤자 헛수고다. 퍼져나간 탄환이 어디에서든 네 머리통을 화려하게 터뜨릴테니.
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20707_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Leg it, if you want. My scattering bullets...\n...will turn your brain into fireworks no matter where you run.
   PL: Uciekaj, ile chcesz, na nic to. Rozproszone kule\ni tak efektownie rozwalą ci łeb, gdziekolwiek będziesz.
56. [Głos E.G.O [battle_erosion_20707_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20707_1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Głos E.G.O [battle_erosion_20707_1] (E.G.O Corrosion)] 한 발로는 부족해… 총성과 연기에… 모든 기억이 파묻힐 때까지…!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20707_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A single bullet ain't enough...\nUntil echoes of gunshots and plumes of smoke bury all that I've ever remembered...!
   PL: Jedna kula to za mało… Aż huk wystrzałów i dym\npogrzebią wszystkie wspomnienia…!

## E.G.O [20708] Asymmetrical Inertia (쏠린 관성) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20708`

58. [Karta E.G.O — nazwa] 쏠린 관성
   źródło: Egos.json :: dataList[id=20708].name
   limit: do 40 znaków
   EN: Asymmetrical Inertia
   PL: Przechylona Bezwładność
59. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20708].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 쏠린 관성
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].name ; dataList[id=2070811].levelList[level=3].name ; dataList[id=2070811].levelList[level=4].name
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 태엽장치시간오뚝이
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].abName ; dataList[id=2070811].levelList[level=3].abName ; dataList[id=2070811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Clockwork-Time-Roly-Poly
   PL:
62. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 6, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [BeforeAttack] Gain (highest Reson.) [Vibration] Count (max 6, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
63. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL:
64. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 2 [Vibration]
   PL:
65. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] [Vibration] 횟수 2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2070811].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vibration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackTail] Inflict +2 [Vibration] Count
   PL:
66. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 나태 완전 공명 4 이상이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a 4+ Sloth A-Reson., inflict 1 [AmberTakeDamageUp] next turn as well
   PL:
67. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (<style="highlight">2 +</style> 최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 <style="highlight">8</style>, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=3].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [BeforeAttack] Gain (<style="highlight">2 +</style> highest Reson.) [Vibration] Count (max <style="highlight">8</style>, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
68. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 4 [Vibration]
   PL:
69. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 <style="highlight">나태 완전 공명</style>이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">Sloth A-Reson.</style>, inflict 1 [AmberTakeDamageUp] next turn as well
   PL:
70. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (<style="highlight">4 +</style> 최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 8, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=4].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [BeforeAttack] Gain (<style="highlight">4 +</style> highest Reson.) [Vibration] Count (max 8, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
71. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 5 [Vibration]
   PL:
72. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] [Vibration] 횟수 3 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vibration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackTail] Inflict +3 [Vibration] Count
   PL:
73. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 <style="highlight">나태 공명 3 이상</style>이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">3+ Sloth Reson.</style>, inflict 1 [AmberTakeDamageUp] next turn as well
   PL:
74. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 쏠린 관성
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].name ; dataList[id=2070821].levelList[level=3].name ; dataList[id=2070821].levelList[level=4].name
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 태엽장치시간오뚝이
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].abName ; dataList[id=2070821].levelList[level=3].abName ; dataList[id=2070821].levelList[level=4].abName
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (2 + 최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 8, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (2 + highest Reson.) [Vibration] Count (max 8, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
77. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070821].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] [Vibration] 횟수 2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2070821].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2070821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
81. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 나태 완전 공명 4 이상이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a 4+ Sloth A-Reson, inflict 2 [AmberTakeDamageUp] next turn as well
   PL:
82. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (<style="highlight">4 +</style> 최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 8, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=3].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (<style="highlight">4 +</style> highest Reson.) [Vibration] Count (max 8, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
83. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] [Vibration] 횟수 3 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 <style="highlight">나태 완전 공명</style>이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">Sloth A-Reson</style>, inflict 2 [AmberTakeDamageUp] next turn as well
   PL:
86. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (4 + 최대 공명 수)만큼 자신의 [Vibration] 횟수 증가 (최대 <style="highlight">10</style>, 턴 당 최대 20)\n- 해당 공명이 나태 공명이면 자신의 [Vibration]을 [VibrationSpring]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration], [VibrationSpring], [Switch_Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [VibrationSpring] = 진동 - 태엽감기 / Tremor - Clockwinding; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (4 + highest Reson.) [Vibration] Count (max <style="highlight">10</style>, 20 per turn)\n- If the said Reson. was a Sloth Reson., trigger [Switch_Vibration] on [Vibration] on self into [VibrationSpring]
   PL:
87. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL:
88. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Vibration] 6 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 6 [Vibration]
   PL:
89. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] [Vibration] 횟수 4 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vibration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackTail] Inflict +4 [Vibration] Count
   PL:
90. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 <style="highlight">나태 공명 3 이상</style>이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">3+ Sloth Reson.</style>, inflict 2 [AmberTakeDamageUp] next turn as well
   PL:
91. [Pasywka E.G.O — nazwa] 망가진 종
   źródło: Passive_Ego.json :: dataList[id=2070811].name
   limit: do 40 znaków
   EN: Broken Bell
   PL: Pęknięty dzwon
92. [Pasywka E.G.O — opis] 스킬, 코인, 패시브 효과로 [VibrationExplosion]이 발생한 적에게 이번 턴에 [Vulnerable] 1 부여 (적 1명 당 턴 당 1회 발동).\n- 진동 폭발 시 [Vulnerable]을 부여하는 E.G.O 기프트와 중첩하여 발동되지 않음. (해당 기프트가 강화 상태인 경우, 이 효과의 값을 차감한 뒤 부여됨.)
   źródło: Passive_Ego.json :: dataList[id=2070811].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [Vulnerable]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vulnerable] = 취약 / Fragile
   EN: Inflict [Vulnerable] this turn on enemies who were hit by [VibrationExplosion] from Skill, Coin, or Passive effects.\n- Does not stack with E.G.O Gifts that inflict [Vulnerable] upon triggering [VibrationExplosion]. (If the said E.G.O Gifts have been enhanced, subtract this effect's value from the final value before inflicting it.)
   PL:
93. [Pasywka E.G.O — podsumowanie] [VibrationExplosion]시 [Vulnerable] 1 부여
   źródło: Passive_Ego.json :: dataList[id=2070811].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [Vulnerable]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vulnerable] = 취약 / Fragile
   EN: Inflict 1 [Vulnerable] upon triggering [VibrationExplosion]
   PL:
94. [Głos E.G.O [battle_awaken_20708_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20708_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Głos E.G.O [battle_awaken_20708_1] (E.G.O Activation)] 균형을 잃은 게 아냐. 더 세게 후려치려고 기우뚱거린 거지!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20708_1].dlg
   limit: do 120 znaków
   EN: I ain't off balance—I was just swayin' this side to smack 'em even harder on the comeback!
   PL: Wcale nie straciłem równowagi. Przechyliłem się, żeby mocniej przywalić!
96. [Głos E.G.O [battle_erosion_20708_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20708_1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Głos E.G.O [battle_erosion_20708_1] (E.G.O Corrosion)] 도울 수 있었잖아… 내가 이렇게 무너지기 전에…!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20708_1].dlg
   limit: do 120 znaków
   EN: You could've helped me... Before I fell apart...!
   PL: Mogłeś mi pomóc… zanim się tak rozsypałem…!

## E.G.O [20709] Move-in Reg. (입주 신고) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20709`

98. [Karta E.G.O — nazwa] 입주 신고
   źródło: Egos.json :: dataList[id=20709].name
   limit: do 40 znaków
   EN: Move-in Reg.
   PL: Zameldowanie
99. [Karta E.G.O — opis] 히스클리프 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20709].desc
   limit: do 120 znaków
   EN: Heathcliff’s E.G.O Gear
   PL:
100. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 입주 신고
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].name ; dataList[id=2070911].levelList[level=3].name ; dataList[id=2070911].levelList[level=4].name
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] Kqe-1j-23
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].abName ; dataList[id=2070911].levelList[level=3].abName ; dataList[id=2070911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Kqe-1j-23
   PL:
102. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +2% (최대 30%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +2% damage for every [Charge] Count consumed (max 30%)
   PL:
103. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070911].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL:
104. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2070911].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2070911].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2070911].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [IDMicroChip] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2070911].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2070911].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [IDMicroChip]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip
   EN: [OnSucceedAttack] Inflict 2 [IDMicroChip]
   PL:
107. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1~2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2070911].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1~2 [Charge] Count
   PL:
108. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +3% (최대 45%)\n<style="highlight">- [Charge] 횟수를 5 이상 소모했다면, 기본 위력 +1</style>
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=3].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 45%)\n<style="highlight">- If this consumed 5+ [Charge] Count, Base Power +1</style>
   PL:
109. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] <style="highlight">메인 타겟의 [Combustion] 6당, 코인 위력 +1 (최대 3)</style>\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +3% (최대 45%)\n- [Charge] 횟수를 5 이상 소모했다면, 기본 위력 +1
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [BeforeAttack], [Charge]
   znaczenie tagów: [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: <style="highlight">Coin Power +1 for every 6 [Combustion] on the main target (max 3)</style>\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 45%)\n- If this consumed 5+ [Charge] Count, Base Power +1
   PL:
110. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Combustion]
   PL:
111. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">1~3</style> 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">1~3</style> [Charge] Count
   PL:
113. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 입주 신고
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].name ; dataList[id=2070921].levelList[level=3].name ; dataList[id=2070921].levelList[level=4].name
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] Kqe-1j-23
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].abName ; dataList[id=2070921].levelList[level=3].abName ; dataList[id=2070921].levelList[level=4].abName
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 8)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 8 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 50%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 8)\n- At 5+ Envy Reson., gain +8 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 50%)
   PL:
116. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070921].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2070921].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] 대상에게 [IDMicroChip]이 있으면, 피해량 +20%
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2070921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2070921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IDMicroChip]
   znaczenie tagów: [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip
   EN: If target has [IDMicroChip], deal +20% damage
   PL:
119. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2070921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2070921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [IDMicroChip] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2070921].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2070921].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1~2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#2].coindescs[#3].desc ; dataList[id=2070921].levelList[level=3].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 5 — opis] [EnemyKill] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].coinlist[#2].coindescs[#4].desc ; dataList[id=2070921].levelList[level=3].coinlist[#2].coindescs[#4].desc ; dataList[id=2070921].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Charge]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Charge] = 충전 / Charge
   EN: [EnemyKill] Gain +2 [Charge] Count
   PL:
123. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + <style="highlight">2</style>)만큼 자신의 [Charge] 횟수 증가 (최대 8)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 8 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 <style="highlight">55%</style>)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=3].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + <style="highlight">2</style>) [Charge] Count (max 8)\n- At 5+ Envy Reson., gain +8 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max <style="highlight">55</style>%)
   PL:
124. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n<style="highlight">메인 타겟의 [Combustion] 6당, 코인 위력 +1 (최대 3)</style>\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + <style="highlight">3</style>)만큼 자신의 [Charge] 횟수 증가 (최대 <style="highlight">10</style>)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 <style="highlight">10</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 <style="highlight">60%</style>)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Combustion], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n<style="highlight">Coin Power +1 for every 6 [Combustion] on the main target (max 3)</style>\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + <style="highlight">3</style>) [Charge] Count (max <style="highlight">10</style>)\n- At 5+ Envy Reson., gain +<style="highlight">10</style> [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max <style="highlight">60</style>%)
   PL:
125. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">1~3</style> 증가
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Pasywka E.G.O — nazwa] 회로 연결
   źródło: Passive_Ego.json :: dataList[id=2070911].name
   limit: do 40 znaków
   EN: Circuit Wiring
   PL: Okablowanie obwodu
129. [Pasywka E.G.O — opis] 자신이 [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여\n(소수점 올림, 턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2070911].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [TabExplain]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On Hit with Skills that apply [Combustion] Potency or 'Unique Burn[TabExplain]', or On Hit with Envy Skills: Inflict additional [Combustion] Potency on target by half of the Skill's total Coins (rounded up; max 3 times per turn)
   PL:
130. [Głos E.G.O [battle_awaken_20709_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20709_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Głos E.G.O [battle_awaken_20709_1] (E.G.O Activation)] 잠깐, 정지. 너… 기념품을 두고 갔잖아? 거기 그대로 있어… 견학 기념품을 집어넣어줄테니까!!!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20709_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Easy—halt. You've... gone and left the tour souvenir behind, haven't you?\nStay right where you are... I'll slot it in you now!
   PL: Chwila, stój. Ty… zostawiłeś pamiątkę, nie?\nNie ruszaj się… zaraz ci wsadzę pamiątkę z wycieczki!!!
132. [Głos E.G.O [battle_erosion_20709_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20709_1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Głos E.G.O [battle_erosion_20709_1] (E.G.O Corrosion)] 마을 견학은 즐거웠습니, 즐거웠냐?! 안녕히, 잘 가. 잘 가. 잘 가 잘 가 잘 가 잘 가… 꺼져!!!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20709_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Enjoyed your Town Tour, did you, dear gues—tosser?!\nGoodbye, farewell. Farewell,\nFarewellFarewellFarewellFarewell... Sod off!!
   PL: Czy wycieczka po miasteczku przypadła panu… ci do gustu?!\nDo widzenia, żegnaj. Żegnaj. Żegnaj żegnaj żegnaj żegnaj… Spadaj!!!

## E.G.O [20801] Snagharpoon (작살박이) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20801`

134. [Karta E.G.O — nazwa] 작살박이
   źródło: Egos.json :: dataList[id=20801].name
   limit: do 40 znaków
   EN: Snagharpoon
   PL: Wbity Harpun
135. [Karta E.G.O — opis] 이스마엘 기본 EGO 장비
   źródło: Egos.json :: dataList[id=20801].desc
   limit: do 120 znaków
   EN: Ishmael’s Base E.G.O
   PL:
136. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 작살박이
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=1].name ; dataList[id=2080111].levelList[level=3].name ; dataList[id=2080111].levelList[level=4].name
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 이스마엘
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=1].abName ; dataList[id=2080111].levelList[level=3].abName ; dataList[id=2080111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Ishmael
   PL:
138. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — opis] 가장 뒤에 있는 대상 공격 (일반 전투 한정)
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=1].desc ; dataList[id=2080111].levelList[level=3].desc ; dataList[id=2080111].levelList[level=4].desc
   limit: do 120 znaków
   EN: Targets the rearmost unit (In regular encounters)
   PL:
139. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 4 [Binding] next turn
   PL:
140. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 1 부여
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vibration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttackHead] Inflict 1 [Vibration]
   PL:
141. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 6 부여
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 6 [Binding] next turn
   PL:
142. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL:
143. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2080111].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL:
144. [Pasywka E.G.O — nazwa] 강박
   źródło: Passive_Ego.json :: dataList[id=2080111].name
   limit: do 40 znaków
   EN: Compulsion
   PL: Przymus
145. [Pasywka E.G.O — opis] 승률이 우세인 합 진행 시 합 위력 +2. 승률이 불리인 합 진행 시 합 위력 -2
   źródło: Passive_Ego.json :: dataList[id=2080111].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In a Clash:\n- If win rate is Favored or above, Clash Power +2\n- If win rate is Struggling or below, Clash Power -2
   PL:
146. [Głos E.G.O [battle_awaken_20801_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20801_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Głos E.G.O [battle_awaken_20801_1] (E.G.O Activation)] 그 자식은… 아직 살아있을 거야.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20801_1].dlg
   limit: do 120 znaków
   EN: That bastard… has to be alive still.
   PL: Ten drań… na pewno wciąż żyje.
148. [Głos E.G.O [battle_awaken_20801_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20801_2].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Głos E.G.O [battle_awaken_20801_2] (E.G.O Activation)] 내가 찾은 나만의 항해 방식…
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20801_2].dlg
   limit: do 120 znaków
   EN: This is how I will chart my own path…
   PL: Mój własny sposób na żeglugę…

## E.G.O [20802] Roseate Desire (분홍욕망) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20802`

150. [Karta E.G.O — nazwa] 분홍욕망
   źródło: Egos.json :: dataList[id=20802].name
   limit: do 40 znaków
   EN: Roseate Desire
   PL: Różowe Pożądanie
151. [Karta E.G.O — opis] 이스마엘 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20802].desc
   limit: do 120 znaków
   EN: Ishmael’s E.G.O Gear
   PL:
152. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 분홍욕망
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=1].name ; dataList[id=2080211].levelList[level=3].name ; dataList[id=2080211].levelList[level=4].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=1].abName ; dataList[id=2080211].levelList[level=3].abName ; dataList[id=2080211].levelList[level=4].abName
   limit: do 40 znaków
   EN: Pink Shoes
   PL:
154. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — opis] 가장 뒤에 있는 대상 공격 (일반 전투 한정)
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=1].desc ; dataList[id=2080211].levelList[level=3].desc ; dataList[id=2080211].levelList[level=4].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Offense Level Down
   PL:
156. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 2 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL:
157. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 7 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 7 Offense Level Down
   PL:
158. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080211].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL:
159. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 10 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Offense Level Down
   PL:
160. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080211].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL:
161. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 분홍욕망
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].name ; dataList[id=2080221].levelList[level=3].name ; dataList[id=2080221].levelList[level=4].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].abName ; dataList[id=2080221].levelList[level=3].abName ; dataList[id=2080221].levelList[level=4].abName
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n속도가 가장 빠른 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].desc ; dataList[id=2080221].levelList[level=3].desc ; dataList[id=2080221].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the fastest Speed
   PL:
164. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 2 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 다음 턴에 속박 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 4 [Binding] next turn
   PL:
167. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 7 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 공격 레벨 감소 10 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 5 [Paralysis]
   PL:
172. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080221].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL:
173. [Pasywka E.G.O — nazwa] 분홍 리본
   źródło: Passive_Ego.json :: dataList[id=2080211].name
   limit: do 40 znaków
   EN: Pink Ribbons
   PL: Różowe wstążki
174. [Pasywka E.G.O — opis] 합 승리 시 분홍 리본 1 부여
   źródło: Passive_Ego.json :: dataList[id=2080211].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PinkRibbon_Ishmael]
   znaczenie tagów: [PinkRibbon_Ishmael] = 분홍 리본 / Pink Ribbons
   EN: On Clash Win, inflict 1 [PinkRibbon_Ishmael]
   PL:
175. [Głos E.G.O [battle_awaken_20802_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20802_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Głos E.G.O [battle_awaken_20802_1] (E.G.O Activation)] 환락에 삼켜지기 전에…
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20802_1].dlg
   limit: do 120 znaków
   EN: Before pleasure swallows me whole…
   PL: Zanim pochłonie mnie rozkosz…
177. [Głos E.G.O [battle_erosion_20802_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20802_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
178. [Głos E.G.O [battle_erosion_20802_1] (E.G.O Corrosion)] 흐히! 저것을 싸매어… 취한다.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20802_1].dlg
   limit: do 120 znaków
   EN: Wheehee! I’ll enwrap it… enrapture it.
   PL: Hyhy! Owinąć to… i posiąść.

## E.G.O [20803] Ardor Blossom Star (홍염살) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20803`

179. [Karta E.G.O — nazwa] 홍염살
   źródło: Egos.json :: dataList[id=20803].name
   limit: do 40 znaków
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu
180. [Karta E.G.O — opis] 이스마엘 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20803].desc
   (powtórzenie elementu 151 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 홍염살
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].name ; dataList[id=2080311].levelList[level=3].name ; dataList[id=2080311].levelList[level=4].name
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 홍염나방
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].abName ; dataList[id=2080311].levelList[level=3].abName ; dataList[id=2080311].levelList[level=4].abName
   limit: do 40 znaków
   EN: Ardor Blossom Moth
   PL:
183. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — opis] 가장 뒤에 있는 대상 공격 (일반 전투 한정)
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].desc ; dataList[id=2080311].levelList[level=3].desc ; dataList[id=2080311].levelList[level=4].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] (분노 공명 수/2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Inflict [Combustion] by half of Wrath Reson.
   PL:
185. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 무작위 적 3명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Inflict 3 [Combustion] on 3 random enemies
   PL:
186. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 피해량의 40%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 40% of damage dealt
   PL:
187. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 분노 공명 수만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] by Wrath Reson.
   PL:
188. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 무작위 적 3명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EndSkillHead] 무작위 적 3명에게 화상 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead], [Combustion]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]; [Combustion] = 화상 / Burn
   EN: [EndSkillHead] Inflict 5 [Combustion] on 3 random enemies
   PL:
190. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 홍염살
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=1].name ; dataList[id=2080321].levelList[level=3].name ; dataList[id=2080321].levelList[level=4].name
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 홍염나방
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=1].abName ; dataList[id=2080321].levelList[level=3].abName ; dataList[id=2080321].levelList[level=4].abName
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 최대 체력의 10%만큼 체력 감소
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=1].desc ; dataList[id=2080321].levelList[level=3].desc ; dataList[id=2080321].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Lose HP by 10% of Max HP
   PL:
193. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 모든 캐릭터에게 분노 공명 수만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] by Wrath Reson. on all units
   PL:
194. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 모든 캐릭터에게 (분노 공명 수 *2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] by (2x) Wrath Reson. on all units
   PL:
195. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 60%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080321].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 60% of damage dealt
   PL:
196. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndSkill] 모든 캐릭터에게 (분노 공명 수 *2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Combustion]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Combustion] = 화상 / Burn
   EN: [EndSkill] Inflict [Combustion] by (2 * Wrath Reson.) on all units
   PL:
197. [Pasywka E.G.O — nazwa] 흩날리는 불꽃
   źródło: Passive_Ego.json :: dataList[id=2080311].name
   limit: do 40 znaków
   EN: Shower of Fire
   PL: Deszcz iskier
198. [Pasywka E.G.O — opis] [Combustion]이 부여된 적에게 공격 적중 시 무작위 적 3 명에게 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2080311].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On hit, if the target has [Combustion], inflict 1 [Combustion] on 3 random enemies
   PL:
199. [Głos E.G.O [battle_awaken_20803_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20803_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Głos E.G.O [battle_awaken_20803_1] (E.G.O Activation)] 당신을 인도해주진 못해도… 따뜻하게 안아줄 수는 있어요.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20803_1].dlg
   limit: do 120 znaków
   EN: Though I can’t guide you… I can offer a warm embrace.
   PL: Nie poprowadzę pana… ale mogę ciepło pana objąć.
201. [Głos E.G.O [battle_erosion_20803_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20803_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Głos E.G.O [battle_erosion_20803_1] (E.G.O Corrosion)] 보이나요? 세상과 함께 타들어 가고 싶었던 내 몸부림이…
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20803_1].dlg
   limit: do 120 znaków
   EN: Do you see? My writhing struggle, hoping the world is cocooned in flames with me…
   PL: Widzi pan? Jak się szamotałam, chcąc spłonąć razem ze światem…

## E.G.O [20804] Capote (카포테) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20804`

203. [Karta E.G.O — nazwa] 카포테
   źródło: Egos.json :: dataList[id=20804].name
   limit: do 40 znaków
   EN: Capote
   PL: Capote
204. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20804].desc
   limit: do 120 znaków
   EN: Ishmael’s E.G.O Gear
   PL:
205. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 카포테
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].name ; dataList[id=2080411].levelList[level=3].name
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 놋쇠 황소
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].abName ; dataList[id=2080411].levelList[level=3].abName
   limit: do 40 znaków
   EN: Brazen Bull
   PL:
207. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — opis] [EndSkill] 다음 턴에 모든 아군에게 분노 피해량 증가 1 부여
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].desc ; dataList[id=2080411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Apply 1 Wrath DMG Up to all allies next turn
   PL:
208. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL:
209. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 7 피해
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 7 SP damage
   PL:
210. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL:
211. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 15 피해
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 SP damage
   PL:
212. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 카포테
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].name ; dataList[id=2080421].levelList[level=3].name
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 놋쇠 황소
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].abName ; dataList[id=2080421].levelList[level=3].abName
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 모든 캐릭터에게 분노 취약, 분노 피해량 증가 1 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].desc ; dataList[id=2080421].levelList[level=3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Give 1 Wrath Fragility, and 1 Wrath DMG Up to all units next turn
   PL:
215. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 208 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 7 피해
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 209 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce target's [Vibration] Count by 2
   PL:
218. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL:
219. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 15 피해
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 3명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 3 random units
   PL:
221. [Pasywka E.G.O — nazwa] 환호 속 숨통 끊기
   źródło: Passive_Ego.json :: dataList[id=2080411].name
   limit: do 40 znaków
   EN: Slaying Amid Cheers
   PL: Dobicie wśród wiwatów
222. [Pasywka E.G.O — opis] 공격하는 대상의 체력이 30% 미만일 때 분노 속성 스킬의 피해량 + 20%
   źródło: Passive_Ego.json :: dataList[id=2080411].desc
   limit: do 120 znaków
   EN: When attacking a target that has less than 30% HP, Wrath Skills deal +20% damage
   PL:
223. [Głos E.G.O [battle_awaken_20804_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20804_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Głos E.G.O [battle_awaken_20804_1] (E.G.O Activation)] 자… 이쪽입니다!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20804_1].dlg
   limit: do 120 znaków
   EN: Come on… This way!
   PL: Proszę bardzo… tędy!
225. [Głos E.G.O [battle_erosion_20804_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20804_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Głos E.G.O [battle_erosion_20804_1] (E.G.O Corrosion)] 이쪽이군… 아, 거기였나?
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20804_1].dlg
   limit: do 120 znaków
   EN: Must be here… Oh, was it that way?
   PL: To tędy… a, może tam?

## E.G.O [20805] Blind Obsession (맹목) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20805`

227. [Karta E.G.O — nazwa] 맹목
   źródło: Egos.json :: dataList[id=20805].name
   limit: do 40 znaków
   EN: Blind Obsession
   PL: Ślepa Obsesja
228. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20805].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 맹목
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].name ; dataList[id=2080511].levelList[level=3].name ; dataList[id=2080511].levelList[level=4].name
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].abName ; dataList[id=2080511].levelList[level=3].abName ; dataList[id=2080511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Dream-Devouring Siltcurrent
   PL:
231. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 15 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 15 SP for 4 allies with the least SP
   PL:
232. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 자신의 충전 횟수 3 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Gain +3 Charge Count
   PL:
233. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 무작위 아군 1명에게 호흡 횟수 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2080511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Give +1 Poise Count to 1 random ally
   PL:
234. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 20 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 20 SP for 4 allies with the least SP
   PL:
235. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 자신의 충전 횟수 4 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Gain +4 Charge Count
   PL:
236. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [EndSkillHead] 정신력이 가장 높은 아군 4명에게 [PenetrateResultUp] 1, [AttackDmgUp] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead], [PenetrateResultUp], [AttackDmgUp]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EndSkillHead] Apply 1 [PenetrateResultUp] and 1 [AttackDmgUp] to 4 allies with the highest SP
   PL:
237. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 25 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 25 SP for 4 allies with the least SP
   PL:
238. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 충전 횟수 6 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +6 Charge Count
   PL:
239. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 무작위 아군 1명에게 호흡 횟수 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Give +2 Poise Count to 1 random ally
   PL:
240. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EndSkill] 정신력이 가장 높은 아군 4명에게 [PenetrateResultUp] 2, [AttackDmgUp] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [PenetrateResultUp], [AttackDmgUp]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EndSkill] Apply 2 [PenetrateResultUp] and 2 [AttackDmgUp] to 4 allies with the highest SP
   PL:
241. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 맹목
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=1].name ; dataList[id=2080521].levelList[level=3].name ; dataList[id=2080521].levelList[level=4].name
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=1].abName ; dataList[id=2080521].levelList[level=3].abName ; dataList[id=2080521].levelList[level=4].abName
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=1].desc ; dataList[id=2080521].levelList[level=3].desc ; dataList[id=2080521].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly
   PL:
244. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 호흡 1, 호흡 횟수 1 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Poise and +1 Poise Count
   PL:
245. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 오만 취약 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Pride Fragility this turn and next turn
   PL:
246. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 체력을 최대 체력의 3% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal 3% of Max HP on self
   PL:
247. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 호흡 1, 호흡 횟수 1 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 오만 취약 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 4 — opis] [EndSkillTail] 정신력이 가장 낮은 아군 4명에게 이번 턴과 다음 턴에 피해량 증가 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]
   EN: [EndSkillTail] Apply 2 Damage Up this turn and next turn to 4 allies with the least SP
   PL:
250. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 체력을 최대 체력의 3% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 3% of Max HP on self
   PL:
251. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 오만 취약 3 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Pride Fragility this turn and next turn
   PL:
252. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] [EndSkill] 정신력이 가장 낮은 아군 4명에게 이번 턴과 다음 턴에 피해량 증가 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080521].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Apply 2 Damage Up this turn and next turn to 4 allies with the least SP
   PL:
253. [Pasywka E.G.O — nazwa] 무모한 항해
   źródło: Passive_Ego.json :: dataList[id=2080511].name
   limit: do 40 znaków
   EN: Temeritous Voyage
   PL: Zuchwały rejs
254. [Pasywka E.G.O — opis] 턴 종료 시 자신을 제외한 체력이 가장 낮은 아군 1명에게 침잠 5를 부여하고, 다음 턴에 신속 1, 공격 레벨 증가 3 부여
   źródło: Passive_Ego.json :: dataList[id=2080511].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Sinking], [Agility], [AttackUp]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: At the end of the turn, inflict 5 [Sinking] to 1 other ally with the lowest HP; Apply 1 [Agility] and 3 [AttackUp] next turn
   PL:
255. [Głos E.G.O [battle_awaken_20805_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20805_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Głos E.G.O [battle_awaken_20805_1] (E.G.O Activation)] 총원, 조명이 점멸하는 저 곳으로.\n파도가… 모든 것을 쳐 부술 거다.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20805_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All hands, full speed toward where the lights flicker.\nThe waves... will lay waste to everything in our way.
   PL: Cała załoga, kurs na migoczące światła.\nFale… roztrzaskają wszystko.
257. [Głos E.G.O [battle_erosion_20805_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20805_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Głos E.G.O [battle_erosion_20805_1] (E.G.O Corrosion)] 바다, 바다로. 배를 버리고 모두 아래로 내려간다. 반짝이던 깊은 그 곳으로!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20805_1].dlg
   limit: do 130 znaków
   EN: To the sea, to the sea. All hands, abandon ship and descend. Into the flickering depths we sink.
   PL: Do morza, do morza. Porzucić statek, wszyscy w dół. Tam, w tę lśniącą głębię!
259. [Głos E.G.O [battle_erosion_20805_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20805_3].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Głos E.G.O [battle_erosion_20805_3] (E.G.O Corrosion)] 바다, 바다로. 배를 버리고 모두 아래로 내려간다. 반짝이던 깊은 그 곳으로!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20805_3].dlg
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## E.G.O [20806] Wingbeat (날갯짓) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20806`

261. [Karta E.G.O — nazwa] 날갯짓
   źródło: Egos.json :: dataList[id=20806].name
   limit: do 40 znaków
   EN: Wingbeat
   PL: Trzepot Skrzydeł
262. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20806].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 날갯짓
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].name ; dataList[id=2080611].levelList[level=3].name ; dataList[id=2080611].levelList[level=4].name
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 요정의 축제
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].abName ; dataList[id=2080611].levelList[level=3].abName ; dataList[id=2080611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Fairy Festival
   PL:
265. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 체력을 최대 체력의 15%만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 15% of Max HP on self
   PL:
266. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 정신력 1 ~ 2 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2080611].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2080611].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Lose 1~2 SP
   PL:
267. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 이 코인 재사용 (스킬당 최대 5회)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2080611].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2080611].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Reuse this Coin (5 times per Skill)
   PL:
268. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 체력을 피해량의 4 ~ 8%만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal self by 4~8% of damage dealt
   PL:
269. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [ShamrockTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#1].coindescs[#3].desc ; dataList[id=2080611].levelList[level=3].coinlist[#1].coindescs[#3].desc ; dataList[id=2080611].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ShamrockTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ShamrockTakeDamageUp] = 탐식 취약 / Gluttony Fragility
   EN: [OnSucceedAttack] Inflict 1 [ShamrockTakeDamageUp]
   PL:
270. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 2, efekt 5 — opis] [OnSucceedAttack] [Laceration] 1 ~ 3 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=1].coinlist[#1].coindescs[#4].desc ; dataList[id=2080611].levelList[level=3].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1~3 [Laceration]
   PL:
271. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] 이 스킬의 효과로 자신의 체력을 초과하여 회복한 경우, 초과한 회복량만큼 체력 비율이 가장 낮은 아군 1명의 체력을 대신 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=3].desc ; dataList[id=2080611].levelList[level=4].desc
   limit: do 170 znaków
   EN: If this Skill's healing exceeds this unit's max HP, redirect the excess healing to 1 ally with the least HP percentage instead
   PL:
272. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 체력을 최대 체력의 <style="highlight">18</style>%만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal <style="highlight">18%</style> of Max HP on self
   PL:
273. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 체력을 피해량의 <style="highlight">6 ~ 10</style>%만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal self by <style="highlight">6~10</style>% of damage dealt
   PL:
274. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 체력을 최대 체력의 <style="highlight">20</style>% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal <style="highlight">20</style>% of Max HP on self
   PL:
275. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 체력을 피해량의 <style="highlight">8 ~ 12</style>%만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal self by <style="highlight">8~12</style>% of damage dealt
   PL:
276. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 5 — opis] [OnSucceedAttack] [Laceration] 1 ~ <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080611].levelList[level=4].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1~<style="highlight">4</style> [Laceration]
   PL:
277. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 날갯짓
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=1].name ; dataList[id=2080621].levelList[level=3].name ; dataList[id=2080621].levelList[level=4].name
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 요정의 축제
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=1].abName ; dataList[id=2080621].levelList[level=3].abName ; dataList[id=2080621].levelList[level=4].abName
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격\n[BeforeAttack] 자신을 제외한 무작위 아군 최대 5명에게 최대 체력의 5%만큼 체력 피해.\n- 아군에게 입힌 피해의 합만큼 자신의 체력 회복.\n- 아군에게 피해를 주었으면, 이번 턴에 [Enhancement] 2, 다음 턴에 [Agility] 2 얻음.\n(턴 당 1회 발동. 입힌 피해에는 보호막 피해 포함. 이 효과로 피해를 받은 아군이 사망할 수 있음.)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Enhancement], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets the unit with the least Core HP\n[BeforeAttack] Deal 5% HP damage to at most 5 random other allies\n- Heal HP on self equal to the damage dealt to allies.\n- If this unit dealt damage to an ally, gain 2 [Enhancement] this turn, and gain 2 [Agility] next turn.\n(Once per turn. The 'dealt damage' includes damage dealt to Shield HP. This effect can kill allies.)
   PL:
280. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 체력을 피해량의 10% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal self by 10% of damage dealt
   PL:
281. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] [Laceration] 1 ~ 4 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict 1~4 [Laceration]
   PL:
282. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격\n<style="highlight">[BeforeAttack] (가장 높은 공명 수 -2) 만큼 공격 가중치 증가 (최대 1)</style>\n[BeforeAttack] 자신을 제외한 무작위 아군 최대 5명에게 최대 체력의 5%만큼 체력 피해.\n- 아군에게 입힌 피해의 합만큼 자신의 체력 회복.\n- 아군에게 피해를 주었으면, 이번 턴에 [Enhancement] 2, 다음 턴에 [Agility] 2 얻음.\n(턴 당 1회 발동. 입힌 피해에는 보호막 피해 포함. 이 효과로 피해를 받은 아군이 사망할 수 있음.)\n<style="highlight">[EndSkill] 이 스킬의 효과로 자신의 체력을 초과하여 회복한 경우, (초과한 회복량/자신의 최대 체력) x 10만큼 다음 턴에 [AttackUp]를 얻음. (턴 당 최대 증가량: 3)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=3].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Enhancement], [Agility], [EndSkill], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\nTargets the unit with the least Core HP\n<style="highlight">[BeforeAttack] Gain (# of highest Reson. -2) Atk Weight (max 1)</style>\n[BeforeAttack] Deal 5% HP damage to at most 5 random other allies\n- Heal HP on self equal to the damage dealt to allies.\n- If this unit dealt damage to an ally, gain 2 [Enhancement] this turn, and gain 2 [Agility] next turn.\n(Once per turn. The 'dealt damage' includes damage dealt to Shield HP. This effect can kill allies.)\n<style="highlight">[EndSkill] If this Skill's healing exceeds this unit's max HP, gain (excess heal/max HP) x 10 [AttackUp] next turn. (max 3 per turn)</style>
   PL:
283. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 체력을 피해량의 <style="highlight">15</style>% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal self by <style="highlight">15</style>% of damage dealt
   PL:
284. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] [Laceration] <style="highlight">2 ~ 5</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict <style="highlight">2~5</style> [Laceration]
   PL:
285. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격\n[BeforeAttack] (가장 높은 공명 수 -2) 만큼 공격 가중치 증가 (최대 <style="highlight">2</style>)\n[BeforeAttack] 자신을 제외한 무작위 아군 최대 5명에게 최대 체력의 5%만큼 체력 피해.\n- 아군에게 입힌 피해의 합만큼 자신의 체력 회복.\n- 아군에게 피해를 주었으면, 이번 턴에 [Enhancement] 2, 다음 턴에 [Agility] 2 얻음.\n(턴 당 1회 발동. 입힌 피해에는 보호막 피해 포함. 이 효과로 피해를 받은 아군이 사망할 수 있음.)\n[EndSkill] 이 스킬의 효과로 자신의 체력을 초과하여 회복한 경우, (초과한 회복량/자신의 최대 체력) x 10만큼 다음 턴에 [AttackUp]를 얻음. (턴 당 최대 증가량: <style="highlight">6</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=4].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Enhancement], [Agility], [EndSkill], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\nTargets the unit with the least Core HP\n[BeforeAttack] Gain (# of highest Reson. -2) Atk Weight (max <style="highlight">2</style>)\n[BeforeAttack] Deal 5% HP damage to at most 5 random other allies\n- Heal HP on self equal to the damage dealt to allies.\n- If this unit dealt damage to an ally, gain 2 [Enhancement] this turn, and gain 2 [Agility] next turn.\n(Once per turn. The 'dealt damage' includes damage dealt to Shield HP. This effect can kill allies.)\n[EndSkill] If this Skill's healing exceeds this unit's max HP, gain (excess heal/max HP) x 10 [AttackUp] next turn. (max <style="highlight">6</style> per turn)
   PL:
286. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 체력을 피해량의 <style="highlight">20</style>% 만큼 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal self by <style="highlight">20</style>% of damage dealt
   PL:
287. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] [Laceration] <style="highlight">3 ~ 6</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict <style="highlight">3~6</style> [Laceration]
   PL:
288. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EnemyKill] 다음 턴에 [Enhancement] 1 얻음 (최대 공격 위력 증가량 : 3)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] Gain 1[Enhancement] next turn (max 3)
   PL:
289. [Pasywka E.G.O — nazwa] 식탐
   źródło: Passive_Ego.json :: dataList[id=2080611].name
   limit: do 40 znaków
   EN: Gluttony
   PL: Łakomstwo
290. [Pasywka E.G.O — opis] 스킬 사용 시 메인 타겟이 이번 턴에 체력 피해를 받아 체력이 감소한 상태면, 적중시 자신의 체력이 최대인 경우, 피해량이 5 ~ 10% 증가하고, 자신의 체력이 감소한 상태인 경우, 체력을 2 ~ 5 회복. (턴 당 7회 발동)
   źródło: Passive_Ego.json :: dataList[id=2080611].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If the main target took HP damage this turn and isn't at max HP at Skill Use:\nOn Hit,\n- When this unit is at max HP, deal +5~+10% damage.\n- When this unit isn't at max HP, heal 2~5 HP. \n(7 times per turn)
   PL:
291. [Pasywka E.G.O — podsumowanie] 대상의 체력이 감소했으면, 적중시 피해량 증가 또는 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2080611].summary
   limit: do 120 znaków
   EN: If the target isn't at max HP, deal more damage On Hit or heal HP On Hit
   PL:
292. [Głos E.G.O [battle_awaken_20806_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20806_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Głos E.G.O [battle_awaken_20806_1] (E.G.O Activation)] 그래요. 그렇게 가만히 있어요. 상처난 고기는… 맛없으니까.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20806_1].dlg
   limit: do 120 znaków
   EN: Very good. Sit still and be gentle. Scarred meat isn't... tasty.
   PL: No właśnie. Proszę siedzieć spokojnie. Pokaleczone mięso… jest niesmaczne.
294. [Głos E.G.O [battle_erosion_20806_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20806_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Głos E.G.O [battle_erosion_20806_1] (E.G.O Corrosion)] 나를, 나를 의심했지…? 그런 나쁜 마음을 품은 놈은…!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20806_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Y-you suspected me, didn't you...?\nBastards harboring such evil thoughts must be...!
   PL: Podejrzewałeś mnie, tak…?\nKto chowa w sercu takie podłe myśli…!

## E.G.O [20807] Bygone Days (지난 날) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20807`

296. [Karta E.G.O — nazwa] 지난 날
   źródło: Egos.json :: dataList[id=20807].name
   limit: do 40 znaków
   EN: Bygone Days
   PL: Minione Dni
297. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20807].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 지난 날
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].name ; dataList[id=2080711].levelList[level=3].name ; dataList[id=2080711].levelList[level=4].name
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 어느 날의 초상
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].abName ; dataList[id=2080711].levelList[level=3].abName ; dataList[id=2080711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Portrait of a Certain Day
   PL:
300. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 +1\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명이 최대 체력의 (5 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 15% 회복)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [EndSkill], [Sinking]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[EndSkill] Heal 2 allies with the lowest HP percentages by (5 + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max 15%)
   PL:
301. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL:
302. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Curse] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 1 [Curse]
   PL:
303. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [UninvitedGuestPersonality] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [UninvitedGuestPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [UninvitedGuestPersonality] = 초청받지 않은 자 / The Uninvited
   EN: [OnSucceedAttack] Inflict 2 [UninvitedGuestPersonality]
   PL:
304. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 +1\n<style="highlight">- 해당 공명이 우울 공명이면, 공격 가중치 +1</style>\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명이 최대 체력의 (<style="highlight">10</style> + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 15% 회복)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill], [Sinking]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n<style="highlight">- If the said Reson. was a Gloom Reson., gain +1 Atk Weight</style>\n[EndSkill] Heal 2 allies with the lowest HP percentages by (<style="highlight">10</style> + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max 15%)
   PL:
305. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count<style="highlight"></style>
   PL:
306. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Curse] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 1 [Curse]<style="highlight"></style>
   PL:
307. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 우울 공명 4 이상이면, [AzureTakeDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: <style="highlight">[OnSucceedAttack] At 4+ Gloom Reson., inflict 1 [AzureTakeDamageUp]</style>
   PL:
308. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [UninvitedGuestPersonality] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2080711].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [UninvitedGuestPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [UninvitedGuestPersonality] = 초청받지 않은 자 / The Uninvited
   EN: [OnSucceedAttack] Inflict 2 [UninvitedGuestPersonality]<style="highlight"></style>
   PL:
309. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 +1\n- 해당 공명이 우울 공명이면, 공격 가중치 +1\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명이 최대 체력의 (10 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 <style="highlight">20</style>% 회복)\n<style="highlight">- 최대 공명이 우울 공명 4 이상이면, 회복량이 최대 체력의 10%만큼 증가</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill], [Sinking]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n- If the said Reson. was a Gloom Reson., gain +1 Atk Weight\n[EndSkill] Heal 2 allies with the lowest HP percentages by (10 + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max <style="highlight">20</style>%)\n<style="highlight">- If the highest Reson. was a 4+ Gloom Reson., heal 10% more of the max HP</style>
   PL:
310. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">+3</style> [Sinking] Count
   PL:
311. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Curse] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Curse]
   PL:
312. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 우울 공명 4 이상이면, [AzureTakeDamageUp] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] At 4+ Gloom Reson., inflict 1 [AzureTakeDamageUp]<style="highlight"></style>
   PL:
313. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 지난 날
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].name ; dataList[id=2080721].levelList[level=3].name ; dataList[id=2080721].levelList[level=4].name
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 어느 날의 초상
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].abName ; dataList[id=2080721].levelList[level=3].abName ; dataList[id=2080721].levelList[level=4].abName
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (5 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 10% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (5 + (([Sinking] on the main target + [Sinking] Count on the main target))/3)% HP (max 10%)\n- At 4+ highest Reson., heal 1 additional ally
   PL:
316. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Curse] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 우울 공명 3 이상이면, [AzureTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] At 3+ Gloom Reson., inflict 1 [AzureTakeDamageUp]
   PL:
319. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [UninvitedGuestPersonality] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (<style="highlight">10</style> + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 <style="highlight">15</style>% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=3].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (<style="highlight">10</style> + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max <style="highlight">15</style>%)\n- At 4+ highest Reson., heal 1 additional ally
   PL:
321. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Curse] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 2 [Curse]
   PL:
322. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 다음 턴에 [EchoOfMansion] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EchoOfMansion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EchoOfMansion] = 저택의 메아리 / Echoes of the Manor
   EN: [OnSucceedAttack] Inflict 2 [EchoOfMansion] next turn
   PL:
323. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (10 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 15% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1\n<style="highlight">- 해당 공명이 우울 공명이면, 회복량이 최대 체력의 5%만큼 증가</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=4].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (10 + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max 15%)\n- At 4+ highest Reson., heal 1 additional ally\n<style="highlight">- If the said Reson. was a Gloom Reson., heal an additional 5% HP</style>
   PL:
324. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 우울 공명 <style="highlight">3 당</style>, [AzureTakeDamageUp] 1 부여 <style="highlight">(최대 2)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] <style="highlight">For every 3</style> Gloom Reson., inflict 1 [AzureTakeDamageUp] <style="highlight">(max 2)</style>
   PL:
326. [Pasywka E.G.O — nazwa] 불청객 맞이
   źródło: Passive_Ego.json :: dataList[id=2080711].name
   limit: do 40 znaków
   EN: Interloper Reception
   PL: Powitanie intruza
327. [Pasywka E.G.O — opis] 대상에게 [UninvitedGuestPersonality] 또는 패닉 유형 변경 효과가 있으면, 합 위력 +1.\n해당 대상에게 공격 적중시 정신력이 가장 낮은 아군 1명의 정신력 5 회복. (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2080711].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [UninvitedGuestPersonality]
   znaczenie tagów: [UninvitedGuestPersonality] = 초청받지 않은 자 / The Uninvited
   EN: If the target has [UninvitedGuestPersonality] or any of the Panic Type changing effects, Clash Power +1.\nOn Hit against the said target, heal 1 ally with the least SP for 5 SP. (once per turn)
   PL:
328. [Głos E.G.O [battle_awaken_20807_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20807_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Głos E.G.O [battle_awaken_20807_1] (E.G.O Activation)] 주인께서 명하셨습니다. 당신을… 청소하라고.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20807_1].dlg
   limit: do 120 znaków
   EN: By the command of my master, I... will cleanse you from this place.
   PL: Gospodarz wydał polecenie. Mam pana… uprzątnąć.
330. [Głos E.G.O [battle_erosion_20807_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20807_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Głos E.G.O [battle_erosion_20807_1] (E.G.O Corrosion)] 청소가 끝나질 않잖아… 네가! 계속 저택을 더럽히고 있어!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20807_1].dlg
   limit: do 120 znaków
   EN: There's no end to this cleaning... You! Stop leaving your mess all over the manor!
   PL: Sprzątaniu nie ma końca… Ty! Ciągle brudzisz w rezydencji!

## E.G.O [20808] Christmas Nightmare (크리스마스 악몽) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20808`

332. [Karta E.G.O — nazwa] 크리스마스 악몽
   źródło: Egos.json :: dataList[id=20808].name
   limit: do 40 znaków
   EN: Christmas Nightmare
   PL: Świąteczny Koszmar
333. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20808].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 크리스마스 악몽
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].name ; dataList[id=2080811].levelList[level=3].name ; dataList[id=2080811].levelList[level=4].name
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 아늑한 침대
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].abName ; dataList[id=2080811].levelList[level=3].abName ; dataList[id=2080811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Cozy Bed
   PL:
336. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP
   PL:
337. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 5 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +5 [Vibration] Count
   PL:
338. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
339. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP
   PL:
340. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 5 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +5 [Vibration] Count<style="highlight"></style>
   PL:
341. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking]
   PL:
342. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 2
   PL:
343. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2080811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL:
344. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP<style="highlight"></style>
   PL:
345. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking]<style="highlight"></style>
   PL:
346. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion] <style="highlight">2회.</style> 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion] <style="highlight">twice</style>; then, reduce the target's [Vibration] Count by 2
   PL:
347. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 크리스마스 악몽
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].name ; dataList[id=2080821].levelList[level=3].name ; dataList[id=2080821].levelList[level=4].name
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 아늑한 침대
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].abName ; dataList[id=2080821].levelList[level=3].abName ; dataList[id=2080821].levelList[level=4].abName
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[BeforeAttack] 자신의 체력 10 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[BeforeAttack] Heal 10 HP
   PL:
350. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 5 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 337 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2080821].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">메인 공격 대상이 흐트러짐, 사기저하, 패닉 상태면, 기본 위력 +1</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[BeforeAttack] 자신의 체력 10 회복\n<style="highlight">[EndSkill] 흐트러짐, 사기저하, 패닉 상태인 적 1명 당 정신력 5 회복</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">If the main target is in Staggered, Low Morale, or Panic states, Base Power +1</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[BeforeAttack] Heal 10 HP\n<style="highlight">[EndSkill] Heal 5 SP for every enemy that is in Staggered, Low Morale, or Panic states</style>
   PL:
354. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking] and +2 [Sinking] Count
   PL:
355. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 1
   PL:
356. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2080821].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n메인 공격 대상이 흐트러짐, 사기저하, 패닉 상태면, 기본 위력 +<style="highlight">2</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[BeforeAttack] 자신의 체력 10 회복\n[EndSkill] 흐트러짐, 사기저하, 패닉 상태인 적 1명 당 정신력 5 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\nIf the main target is in Staggered, Low Morale, or Panic states, Base Power +<style="highlight">2</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[BeforeAttack] Heal 10 HP\n[EndSkill] Heal 5 SP for every enemy that is in Staggered, Low Morale, or Panic states<style="highlight"></style>
   PL:
358. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 355 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 1<style="highlight"></style>
   PL:
361. [Pasywka E.G.O — nazwa] 어둠 속 시선
   źródło: Passive_Ego.json :: dataList[id=2080811].name
   limit: do 40 znaków
   EN: A Gaze in the Shadows
   PL: Spojrzenie z mroku
362. [Pasywka E.G.O — opis] 아군이 스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1 (턴 당 2회 발동)\n- 아군의 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2080811].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Allies gain +1 more [Vibration] Count from Skill or Coin effects (2 times per turn)\n- If the ally's target is in Staggered, Low Morale, or Panic states, gain +2 more instead\n- Effect does not stack with E.G.O Gifts of an identical effect.
   PL:
363. [Głos E.G.O [battle_awaken_20808_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20808_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Głos E.G.O [battle_awaken_20808_1] (E.G.O Activation)] 괴물이요? 무슨… 잘못 본 거겠죠. 하아. 아무도… 못 봤지?
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20808_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monster? What are you... You've got to be hallucinating or something.\nHaah. ... No one saw that, right?
   PL: Potwór? Co pan… chyba się panu przywidziało. Haa.\n…Nikt nie widział, prawda?
365. [Głos E.G.O [battle_erosion_20808_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20808_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Głos E.G.O [battle_erosion_20808_1] (E.G.O Corrosion)] 호기심은 나쁜 거야… 넘치면, 어둠에게 잡아먹히거든!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20808_1].dlg
   limit: do 130 znaków
   EN: Curiosity is a dangerous thing, you know... too much of it, and the darkness will eat you whole!
   PL: Ciekawość to zło… Jak jest jej za dużo, pożera cię ciemność!

## E.G.O [20809] Hundred-Footed Death Maggot [蝍蛆殺] (즉저살 [蝍蛆殺]) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20809`

367. [Karta E.G.O — nazwa] 즉저살 [蝍蛆殺]
   źródło: Egos.json :: dataList[id=20809].name
   limit: do 50 znaków
   EN: Hundred-Footed Death Maggot [蝍蛆殺]
   PL: Śmiertelna Stonoga
368. [Karta E.G.O — opis] 이스마엘의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20809].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 즉저살 [蝍蛆殺]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].name ; dataList[id=2080911].levelList[level=3].name ; dataList[id=2080911].levelList[level=4].name
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 지네사도
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].abName ; dataList[id=2080911].levelList[level=3].abName ; dataList[id=2080911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Centipede Apostle
   PL:
371. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 5)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [CentipedePoison]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max 5)
   PL:
372. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080911].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL:
373. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2080911].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL:
374. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 4)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2080911].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CentipedePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [OnSucceedAttack] At 4+ Gluttony or Gloom Reson., inflict [CentipedePoison] by Reson. (max 4)
   PL:
375. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 <style="highlight">8</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [CentipedePoison]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max <style="highlight">8</style>)
   PL:
376. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 <style="highlight">10</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [CentipedePoison]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max <style="highlight">10</style>)
   PL:
377. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Sinking]
   PL:
378. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL:
379. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 <style="highlight">5</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [CentipedePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [OnSucceedAttack] At 4+ Gluttony or Gloom Reson., inflict [CentipedePoison] by Reson. (max <style="highlight">5</style>)
   PL:
380. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 즉저살 [蝍蛆殺]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].name ; dataList[id=2080921].levelList[level=3].name ; dataList[id=2080921].levelList[level=4].name
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 지네사도
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].abName ; dataList[id=2080921].levelList[level=3].abName ; dataList[id=2080921].levelList[level=4].abName
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 8)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [CentipedePoison]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max 8)
   PL:
383. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL:
384. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2080921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2080921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL:
385. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 4)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2080921].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 <style="highlight">10</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=3].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [CentipedePoison]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max <style="highlight">10</style>)
   PL:
387. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신과 메인 타겟의 부정적인 효과 수의 합만큼 [CentipedePoison] 부여 (최대 10<style="highlight"></style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [CentipedePoison]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [CentipedePoison] = 지네 독 / Centipede Venom
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Inflict [CentipedePoison] equal to the sum of the types of negative effects on self and the main target (max 10<style="highlight"></style>)
   PL:
388. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 <style="highlight">5</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 379 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Pasywka E.G.O — nazwa] 고독반살
   źródło: Passive_Ego.json :: dataList[id=2080911].name
   limit: do 40 znaków
   EN: Reversal Death by Gu Poison
   PL: Odwrócona śmierć od trucizny gu
390. [Pasywka E.G.O — opis] 자신의 공격 스킬로 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다, 다음 턴에 [AttackUp] 1 얻음 (최대 2)\n- 완전 공명 수가 3 이상이면, 위 효과를 대신하여, 다음 턴에 [AttackUp] 1 얻음 (최대 3)
   źródło: Passive_Ego.json :: dataList[id=2080911].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [AttackUp]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Whenever this unit inflicts [Sinking] Potency, [Sinking] Count, or 'Unique Sinking' using its Attack Skills, gain 1 [AttackUp] next turn (max 2)\n- At 3+ A-Reson., with the same conditionals, gain 1 [AttackUp] next turn instead (max 3)
   PL:
391. [Głos E.G.O [battle_awaken_20809_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20809_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Głos E.G.O [battle_awaken_20809_1] (E.G.O Activation)] 무량무변. 믿음을. 되새겼다면. 어리석은 의문은 품지 말았어야지!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20809_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unfathomable Infinity. If your faith. Was emboldened.\nYou should have cast those foolish doubts from your heart!
   PL: Niezmierzone, bezkresne. Jeśli. Utwierdziłeś. Wiarę.\nNie trzeba było żywić głupich wątpliwości!
393. [Głos E.G.O [battle_erosion_20809_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20809_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Głos E.G.O [battle_erosion_20809_1] (E.G.O Corrosion)] 의심 끊고. 믿음 새겨. 그저 맹목적으로… 기도해.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20809_1].dlg
   limit: do 120 znaków
   EN: No doubts. Engrave faith. Pray in the dark... Pray with obsession.
   PL: Odciąć wątpliwości. Wyryć wiarę. Po prostu ślepo… módl się.

## E.G.O [20810] Tidal Elegy (파도의 만가) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20810`

395. [Karta E.G.O — nazwa] 파도의 만가
   źródło: Egos.json :: dataList[id=20810].name
   limit: do 40 znaków
   EN: Tidal Elegy
   PL: Elegia Fal
396. [Karta E.G.O — opis] 이스마엘 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20810].desc
   (powtórzenie elementu 151 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 파도의 만가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].name ; dataList[id=2081011].levelList[level=3].name ; dataList[id=2081011].levelList[level=4].name
   (powtórzenie elementu 395 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 스카디
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].abName ; dataList[id=2081011].levelList[level=3].abName ; dataList[id=2081011].levelList[level=4].abName
   limit: do 40 znaków
   EN: Skadi
   PL:
399. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 이상이면, 합 위력 +1\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +2% (최대 10%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +5% (최대 20%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] If the main target has 4+ [Sinking], Clash Power +1\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +2% damage for every 0.1 excess Resist. (max 10%)\n[BeforeAttack] At 2+ Gloom Reson., deal +5% damage for every Gloom Reson. (max 20%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL:
400. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2081011].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081011].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL:
401. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL:
403. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2081011].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2081011].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Binding] next turn
   PL:
405. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2081011].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2081011].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; in Focused Encounters, each Part count as 1 target)
   PL:
407. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 3 — opis] - 공격 대상이 1명이면, 대신 3명에게 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: - If there is just a single target, apply it to 3 targets instead
   PL:
408. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 이상이면, 합 위력 +1\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">15</style>%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +<style="highlight">8</style>% (최대 <style="highlight">32</style>%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] If the main target has 4+ [Sinking], Clash Power +1\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +<style="highlight">3</style>% damage for every 0.1 excess Resist. (max <style="highlight">15</style>%)\n[BeforeAttack] At 2+ Gloom Reson., deal +<style="highlight">8</style>% damage for every Gloom Reson. (max <style="highlight">32</style>%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL:
410. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL:
412. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Binding] next turn<style="highlight"></style>
   PL:
413. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; for Focused Encounters, each Part count as 1 target)<style="highlight"></style>
   PL:
414. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] - 공격 대상이 1명이면, 대신 3명에게 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2081011].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: - When attacking just a single target, apply it to 3 targets instead<style="highlight"></style>
   PL:
415. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2081011].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 <style="highlight">당 합 위력 +1 (최대 2)</style>\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +<style="highlight">5</style>% (최대 <style="highlight">20</style>%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +<style="highlight">10</style>% (최대 <style="highlight">40</style>%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Sinking], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] <style="highlight">Clash Power +1 for every 4 [Sinking] on the main target (max 2)</style>\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +<style="highlight">5</style>% damage for every 0.1 excess Resist. (max <style="highlight">20</style>%)\n[BeforeAttack] At 2+ Gloom Reson., deal +<style="highlight">10</style>% damage for every Gloom Reson. (max <style="highlight">40</style>%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL:
417. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Sinking]
   PL:
418. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL:
419. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">2</style> [Binding] next turn
   PL:
420. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; in Focused Encounters, each Part count as 1 target)<style="highlight"></style>
   PL:
421. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 파도의 만가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].name ; dataList[id=2081021].levelList[level=3].name ; dataList[id=2081021].levelList[level=4].name
   (powtórzenie elementu 395 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 스카디
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].abName ; dataList[id=2081021].levelList[level=3].abName ; dataList[id=2081021].levelList[level=4].abName
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 메인 타겟의 [Sinking] 5 이상이면 합 위력 +1\n[BeforeAttack] 가장 높은 공명 수 3당 아래 효과 적용\n- 가중치 1 증가 (최대 2)\n- 피해량 +15% (최대 30%)\n[EndSkill] 다음 턴에 무작위 아군 (최대 공명 수)명에게 [HitDamageUp] 1 부여 (본인 포함, 최대 4명, 턴당 1회)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [Sinking], [BeforeAttack], [EndSkill], [HitDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] If main target has 5+ [Sinking], Clash Power +1\n[BeforeAttack] Gain the following effects for every 3 highest Reson.\n- Gain +1 Atk Weight (max 2)\n- Deal +15% damage (max 30%)\n[EndSkill] Apply 1 [HitDamageUp] next turn to (highest Reson.) random allies (including this unit; max 4 allies; once per turn)
   PL:
424. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2081021].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081021].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2081021].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2081021].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2081021].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 402 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2081021].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 402 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 메인 타겟의 [Sinking] 5 <style="highlight">당 합 위력 +1 (최대 2)</style>\n[BeforeAttack] 가장 높은 공명 수 3당 아래 효과 적용\n- 가중치 1 증가 (최대 2)\n- 피해량 +15% (최대 30%)\n[EndSkill] 다음 턴에 무작위 아군 (최대 공명 수)명에게 [HitDamageUp] 1 부여 (본인 포함, 최대 4명, 턴당 1회)\n<style="highlight">- 해당 공명이 우울 공명이거나 완전 공명이면, [AzureDamageUp] 1 추가 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=3].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [Sinking], [BeforeAttack], [EndSkill], [HitDamageUp], [AzureDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [AzureDamageUp] = 우울 피해량 증가 / Gloom DMG Up
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] <style="highlight">Clash Power +1 for every 5 [Sinking] on the main target (max 2)</style>\n[BeforeAttack] Gain the following effects for every 3 highest Reson.\n- Gain +1 Atk Weight (max 2)\n- Deal +15% damage (max 30%)\n[EndSkill] Apply 1 [HitDamageUp] next turn to (highest Reson.) random allies (including this unit; max 4 allies; once per turn)\n<style="highlight">- If the said Reson. was a Gloom Reson. or an A-Reson., apply 1 [AzureDamageUp] as well</style>
   PL:
430. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 다음 턴에 [AzureTakeDamageUp] 1 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: <style="highlight">[OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 1 [AzureTakeDamageUp] next turn against a random non-targeted enemy (once per turn; for Focused Encounters, each Part counts as 1 target)</style>
   PL:
431. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=2081021].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 메인 타겟의 [Sinking] 5 당 합 위력 +1 (최대 <style="highlight">3</style>)\n[BeforeAttack] 가장 높은 공명 수 3당 아래 효과 적용 <style="highlight">(우울 공명이면 공명 요구 값 2로 감소)</style>\n- 가중치 1 증가 (최대 2)\n- 피해량 +15% (최대 30%)\n[EndSkill] 다음 턴에 무작위 아군 (최대 공명 수)명에게 [HitDamageUp] 1 부여 (본인 포함, 최대 4명, 턴당 1회)\n- 해당 공명이 우울 공명이거나 완전 공명이면, [AzureDamageUp] 1 추가 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [Sinking], [BeforeAttack], [EndSkill], [HitDamageUp], [AzureDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [AzureDamageUp] = 우울 피해량 증가 / Gloom DMG Up
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Clash Power +1 for every 5 [Sinking] on the main target (max <style="highlight">3</style>)\n[BeforeAttack] Gain the following effects for every 3 highest Reson. <style="highlight">(if it was a Gloom Reson., for every 2 highest Reson.)</style>\n- Gain +1 Atk Weight (max 2)\n- Deal +15% damage (max 30%)\n[EndSkill] Apply 1 [HitDamageUp] next turn to (highest Reson.) random allies (including this unit; max 4 allies; once per turn)\n- If the said Reson. was a Gloom Reson. or an A-Reson., apply 1 [AzureDamageUp] as well
   PL:
433. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 다음 턴에 [AzureTakeDamageUp] 1 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 1 [AzureTakeDamageUp] next turn against a random non-targeted enemy (once per turn; for Focused Encounters, each Part counts as 1 target)<style="highlight"></style>
   PL:
436. [Pasywka E.G.O — nazwa] 심해의 춤
   źródło: Passive_Ego.json :: dataList[id=2081011].name
   limit: do 40 znaków
   EN: Abyssal Dance
   PL: Taniec otchłani
437. [Pasywka E.G.O — opis] - 전투 시작 시 적이 1명만 있으면, 조작 패널에서 가장 왼쪽에 있는 자신의 공격 스킬 합 위력 +1, 합 승리 후 적중시 피해량 +11.5% (E.G.O 스킬 포함)\n- 복귀, 대기 해제한 턴 동안 자신의 속도 최솟값, 최댓값 +1, 합 위력 +1
   źródło: Passive_Ego.json :: dataList[id=2081011].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Combat Start: if there is just a single enemy, this unit's leftmost Attack Skill on the Dashboard gains Clash Power +1, and deals +11.5% damage on Hit after Clash Win (including E.G.O Skills)\n- For the turns in which this unit Returned or Substituted in: Min & Max Speed +1, Clash Power +1
   PL:
438. [Głos E.G.O [battle_awaken_20810_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20810_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Głos E.G.O [battle_awaken_20810_1] (E.G.O Activation)] 한눈팔지 마세요. 메마른 당신에게… 파도는 반드시 밀려올 테니!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20810_1].dlg
   limit: do 120 znaków
   EN: Don’t look away, for the waves… will carry you out of your element!
   PL: Proszę nie odwracać wzroku. Fala na pewno… dosięgnie pana, wyschniętego na wiór!
440. [Głos E.G.O [battle_erosion_20810_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20810_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Głos E.G.O [battle_erosion_20810_1] (E.G.O Corrosion)] 길고 긴 어둠에서 올라와, 뒤엉킨 악몽과 함께 너의 바다로!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20810_1].dlg
   limit: do 120 znaków
   EN: Rise from the long dark, journey with the torturous nightmare to your sea!
   PL: Wynurz się z długiej, długiej ciemności i ze splątanym koszmarem - do swego morza!

## E.G.O [20901] What is Cast (던져지는 것) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20901`

442. [Karta E.G.O — nazwa] 던져지는 것
   źródło: Egos.json :: dataList[id=20901].name
   limit: do 40 znaków
   EN: What is Cast
   PL: To, co Rzucone
443. [Karta E.G.O — opis] 로쟈 기본 EGO 장비
   źródło: Egos.json :: dataList[id=20901].desc
   limit: do 120 znaków
   EN: Rodion’s Base E.G.O
   PL:
444. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 던져지는 것
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=1].name ; dataList[id=2090111].levelList[level=3].name ; dataList[id=2090111].levelList[level=4].name
   (powtórzenie elementu 442 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 로쟈
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=1].abName ; dataList[id=2090111].levelList[level=3].abName ; dataList[id=2090111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Rodion
   PL:
446. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 체력이 50%이상이면, 피해량 +10%
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has 50%+ HP, deal +10% damage
   PL:
447. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL:
448. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] 대상의 체력이 50%이상이면, 피해량 +30%
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=3].desc ; dataList[id=2090111].levelList[level=4].desc
   limit: do 120 znaków
   EN: If target has 50%+ HP, deal +30% damage
   PL:
449. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL:
450. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 정신력 회복 효율 +2
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +2 SP Heal Efficiency next turn
   PL:
451. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 정신력 감소 효율 -2
   źródło: Skills_Ego.json :: dataList[id=2090111].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain -2 SP Loss Efficiency next turn
   PL:
452. [Pasywka E.G.O — nazwa] 단절
   źródło: Passive_Ego.json :: dataList[id=2090111].name
   limit: do 40 znaków
   EN: Severance
   PL: Zerwanie
453. [Pasywka E.G.O — opis] 정신력 회복 효율 +1, 정신력 감소 효율 -1
   źródło: Passive_Ego.json :: dataList[id=2090111].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MentalSystemResultIncrease_Typo], [MentalSystemResultDecrease_Typo]
   znaczenie tagów: [MentalSystemResultIncrease_Typo] = 정신력 회복 효율 / SP Heal Efficiency; [MentalSystemResultDecrease_Typo] = 정신력 감소 효율 / SP Loss Efficiency
   EN: +1 [MentalSystemResultIncrease_Typo], -1 [MentalSystemResultDecrease_Typo]
   PL:
454. [Głos E.G.O [battle_awaken_20901_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20901_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Głos E.G.O [battle_awaken_20901_1] (E.G.O Activation)] 모든 걸 거둬들일 순 없었어…
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20901_1].dlg
   limit: do 120 znaków
   EN: I couldn’t undo a thing…
   PL: Nie mogłam wszystkiego cofnąć…

## E.G.O [20902] 4th Match Flame (4번째 성냥불) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20902`

456. [Karta E.G.O — nazwa] 4번째 성냥불
   źródło: Egos.json :: dataList[id=20902].name
   limit: do 40 znaków
   EN: 4th Match Flame
   PL: Płomień Czwartej Zapałki
457. [Karta E.G.O — opis] 로쟈 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20902].desc
   limit: do 120 znaków
   EN: Rodion’s E.G.O Gear
   PL:
458. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,5) — nazwa] 4번째 성냥불
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=1].name ; dataList[id=2090211].levelList[level=3].name ; dataList[id=2090211].levelList[level=5].name
   (powtórzenie elementu 456 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,5) — źródło (Anomalia)] 불타버린 소녀
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=1].abName ; dataList[id=2090211].levelList[level=3].abName ; dataList[id=2090211].levelList[level=5].abName
   limit: do 40 znaków
   EN: Scorched Girl
   PL:
460. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 6 부여
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL:
462. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 분노 취약 3 부여
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Wrath Fragility next turn
   PL:
463. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — opis] <style="highlight">최대 공명 수 1당, 피해량 +5% (최대 30%)\n[EndSkill] 다음 턴에 [CrimsonResultUp] 1, [CrimsonDamageUp] 1 얻음</style>
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=5].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [CrimsonResultUp], [CrimsonDamageUp]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [CrimsonResultUp] = 분노 위력 증가 / Wrath Power Up; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up
   EN: <style="highlight">Deal +5% damage for every highest Reson. (max 30%)\n[EndSkill] Gain 1 [CrimsonResultUp] and 1 [CrimsonDamageUp] next turn</style>
   PL:
464. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[SuperCoin]</style>
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=5].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">[SuperCoin]</style>
   PL:
465. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 2 — opis] <style="highlight">[UnBrokenCoinOnSucceedAttack]</style> [Combustion] 6 부여
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=5].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[UnBrokenCoinOnSucceedAttack]</style> Inflict 6 [Combustion]
   PL:
466. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonTakeDamageUp] 3 부여<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=5].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [CrimsonTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility
   EN: [OnSucceedAttack] Inflict 3 [CrimsonTakeDamageUp] next turn<style="highlight"></style>
   PL:
467. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,5) — nazwa] 4번째 성냥불
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=1].name ; dataList[id=2090221].levelList[level=3].name ; dataList[id=2090221].levelList[level=5].name
   (powtórzenie elementu 456 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,5) — źródło (Anomalia)] 불타버린 소녀
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=1].abName ; dataList[id=2090221].levelList[level=3].abName ; dataList[id=2090221].levelList[level=5].abName
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=1].desc ; dataList[id=2090221].levelList[level=3].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 6 부여
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 분노 취약 3 부여
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 462 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">최대 공명 수 1당, 피해량 +5% (최대 30%)\n[DefeatDuel] 기본 위력 -18\n[EndSkill] 다음 턴에 [CrimsonResultUp] 2, [CrimsonDamageUp] 1 얻음</style>
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=5].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DefeatDuel], [EndSkill], [CrimsonResultUp], [CrimsonDamageUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [CrimsonResultUp] = 분노 위력 증가 / Wrath Power Up; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Deal +5% damage for every highest Reson. (max 30%)\n[DefeatDuel] Base Power -18\n[EndSkill] Gain 2 [CrimsonResultUp] and 1 [CrimsonDamageUp] next turn</style>
   PL:
474. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[SuperCoin]</style>
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=5].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">10</style> 부여
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=5].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">10</style> [Combustion]
   PL:
476. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonTakeDamageUp] 3 부여<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=5].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Pasywka E.G.O — nazwa] 불씨
   źródło: Passive_Ego.json :: dataList[id=2090211].name
   limit: do 40 znaków
   EN: Spark of Flame
   PL: Iskra płomienia
478. [Pasywka E.G.O — opis] [Combustion]이 부여된 적 처치 시 최대 체력의 (분노 완전 공명 수)% 만큼 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2090211].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: After defeating an enemy that has [Combustion], heal (Wrath A-Reson.)% HP
   PL:
479. [Pasywka E.G.O — nazwa] 불씨
   źródło: Passive_Ego.json :: dataList[id=2090212].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Pasywka E.G.O — opis] <style="highlight">전투 시작 시 분노 완전 공명이 발동했으면, 합 승리 시 메인 타겟에게 [CrimsonTakeDamageUp] 1 부여 (턴당 1회)</style>\n\n[Combustion]이 부여된 적 처치 시 최대 체력의 <style="highlight">(분노 공명 수)</style>% 만큼 체력 회복 <style="highlight">(최대 12%)</style>
   źródło: Passive_Ego.json :: dataList[id=2090212].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CrimsonTakeDamageUp], [Combustion]
   znaczenie tagów: [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [Combustion] = 화상 / Burn
   EN: <style="highlight">Combat Start: If Wrath A-Reson. was activated, inflict 1 [CrimsonTakeDamageUp] on the main target on Clash Win (once per turn)</style>\n\nAfter defeating an enemy that has [Combustion], heal <style="highlight">(Wrath Reson.)</style>% HP <style="highlight">(max 12%)</style>
   PL:
481. [Pasywka E.G.O — podsumowanie] [CrimsonTakeDamageUp] 부여\n조건 만족 시 일정 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2090212].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CrimsonTakeDamageUp]
   znaczenie tagów: [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility
   EN: Inflict [CrimsonTakeDamageUp]\nHeal HP when conditions are met
   PL:
482. [Głos E.G.O [battle_awaken_20902_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20902_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Głos E.G.O [battle_awaken_20902_1] (E.G.O Activation)] 뜨거운 불꽃이 마음을 녹일 수 있다면…
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20902_1].dlg
   limit: do 120 znaków
   EN: If fervent flames can thaw the heart…
   PL: Gdyby gorący płomień mógł roztopić serce…
484. [Głos E.G.O [battle_erosion_20902_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20902_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Głos E.G.O [battle_erosion_20902_1] (E.G.O Corrosion)] 까맣게… 까맣게…
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20902_1].dlg
   limit: do 120 znaków
   EN: To ashes… To dust…
   PL: Na węgiel… na węgiel…

## E.G.O [20903] Rime Shank (얼음다리) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20903`

486. [Karta E.G.O — nazwa] 얼음다리
   źródło: Egos.json :: dataList[id=20903].name
   limit: do 40 znaków
   EN: Rime Shank
   PL: Lodowa Goleń
487. [Karta E.G.O — opis] 로쟈 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20903].desc
   (powtórzenie elementu 457 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 얼음다리
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=1].name ; dataList[id=2090311].levelList[level=3].name ; dataList[id=2090311].levelList[level=4].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 바바야가
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=1].abName ; dataList[id=2090311].levelList[level=3].abName ; dataList[id=2090311].levelList[level=4].abName
   limit: do 40 znaków
   EN: Baba Yaga
   PL:
490. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 체력이 50%이상이면, 피해량 +10%
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s HP is above 50%, deal +10% damage
   PL:
491. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttackHead] Trigger [VibrationExplosion]
   PL:
492. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL:
493. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] 대상의 체력이 50%이상이면, 피해량 +30%
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=3].desc ; dataList[id=2090311].levelList[level=4].desc
   limit: do 120 znaków
   EN: If target’s HP is above 50%, deal +30% damage
   PL:
494. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090311].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL:
496. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 5 부여\n[OnSucceedAttack] 침잠 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2090311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]\n[OnSucceedAttack] Inflict +5 [Sinking] Count
   PL:
497. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 얼음다리
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=1].name ; dataList[id=2090321].levelList[level=3].name ; dataList[id=2090321].levelList[level=4].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 바바야가
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=1].abName ; dataList[id=2090321].levelList[level=3].abName ; dataList[id=2090321].levelList[level=4].abName
   (powtórzenie elementu 489 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격\n대상의 체력이 50%이상이면, 피해량 +10%
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the most HP\nIf target’s HP is above 50%, +10% Damage
   PL:
500. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 4 증가
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +4 [Sinking] Count
   PL:
502. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격\n대상의 체력이 50%이상이면, 피해량 +30%
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=3].desc ; dataList[id=2090321].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the most HP\nIf target’s HP is above 50%, +30% Damage
   PL:
503. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 6 증가
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +6 [Sinking] Count
   PL:
505. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 10 부여\n[OnSucceedAttack] 침잠 횟수 8 증가
   źródło: Skills_Ego.json :: dataList[id=2090321].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 10 [Sinking]\n[OnSucceedAttack] Inflict +8 [Sinking] Count
   PL:
506. [Pasywka E.G.O — nazwa] 추위
   źródło: Passive_Ego.json :: dataList[id=2090311].name
   limit: do 40 znaków
   EN: Coldness
   PL: Chłód
507. [Pasywka E.G.O — opis] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 다음 턴에 속박, 공격 위력 감소 1 부여\n(적 1명 당 최대 3)
   źródło: Passive_Ego.json :: dataList[id=2090311].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [Binding], [Reduction]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Binding] = 속박 / Bind; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: On hit, if the target has 5+ [Sinking], inflict 1 [Binding] and [Reduction] next turn\n(3 times per unit)
   PL:
508. [Głos E.G.O [battle_awaken_20903_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20903_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Głos E.G.O [battle_awaken_20903_1] (E.G.O Activation)] 그래도, 언제나 추워할 수는 없으니까.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20903_1].dlg
   limit: do 120 znaków
   EN: Well, I can’t shiver in the cold forever.
   PL: W końcu nie można ciągle marznąć.
510. [Głos E.G.O [battle_erosion_20903_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20903_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Głos E.G.O [battle_erosion_20903_1] (E.G.O Corrosion)] 얼어버리면… 아플 필요도 없어서.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20903_1].dlg
   limit: do 120 znaków
   EN: Stay frozen… and there will be no pain.
   PL: Jak zamarzniesz… to już nic nie boli.

## E.G.O [20904] Effervescent Corrosion (들끓는 부식) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20904`

512. [Karta E.G.O — nazwa] 들끓는 부식
   źródło: Egos.json :: dataList[id=20904].name
   limit: do 40 znaków
   EN: Effervescent Corrosion
   PL: Wrząca Korozja
513. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20904].desc
   limit: do 120 znaków
   EN: Rodion’s E.G.O Gear
   PL:
514. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 들끓는 부식
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=1].name ; dataList[id=2090411].levelList[level=3].name ; dataList[id=2090411].levelList[level=4].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 걷는 진주
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=1].abName ; dataList[id=2090411].levelList[level=3].abName ; dataList[id=2090411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Ambling Pearl
   PL:
516. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 3 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Tremor Count
   PL:
517. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2090411].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2090411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bind next turn
   PL:
518. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 메인 공격 대상의 체력이 최대 체력의 50% 이상이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] If main target has 50%+ HP, Atk Weight +1
   PL:
519. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3, 진동 횟수 5 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor and +5 Tremor Count
   PL:
520. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL:
521. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 메인 공격 대상의 체력이 최대 체력의 50% 이상이면, 공격 가중치 +1, 최대 체력의 75% 이상이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] If main target has 50%+ HP, Atk Weight +1;\nIf main target has 75%+ HP, additional Atk Weight +1
   PL:
522. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3, 진동 횟수 7 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor and +7 Tremor Count
   PL:
523. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL:
524. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 들끓는 부식
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=1].name ; dataList[id=2090421].levelList[level=3].name ; dataList[id=2090421].levelList[level=4].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 걷는 진주
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=1].abName ; dataList[id=2090421].levelList[level=3].abName ; dataList[id=2090421].levelList[level=4].abName
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 자신의 체력 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090421].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 30% of damage dealt
   PL:
528. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 메인 공격 대상의 체력이 최대 체력의 50% 이상이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] If main target has 50%+ HP, Atk Weight +1
   PL:
530. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 3 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Defense Level Down
   PL:
531. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2090421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 메인 공격 대상의 체력이 최대 체력의 50% 이상이면, 공격 가중치 +1, 최대 체력의 75% 이상이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=4].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] If main target has 50%+ HP, Atk Weight +1;\nIf main target has 75%+ HP, additional Atk Weight +1
   PL:
533. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 5 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Defense Level Down
   PL:
534. [Pasywka E.G.O — nazwa] 끈적거리는 오물
   źródło: Passive_Ego.json :: dataList[id=2090411].name
   limit: do 40 znaków
   EN: Sticky Filth
   PL: Lepki brud
535. [Pasywka E.G.O — opis] 관통 속성 스킬로 앞면 적중 시 속박 1 부여 (턴 당 최대 2회)
   źródło: Passive_Ego.json :: dataList[id=2090411].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: On Heads Hit with a Pierce Skill, inflict 1 [Binding] (2 times per turn)
   PL:
536. [Głos E.G.O [battle_awaken_20904_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20904_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Głos E.G.O [battle_awaken_20904_1] (E.G.O Activation)] 꽤 끈적거리거든… 절대 피할 수 없을걸!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20904_1].dlg
   limit: do 120 znaków
   EN: It's pretty sticky... You won't dodge this!
   PL: Mocno się klei… nie ma szans, żebyś uniknął!
538. [Głos E.G.O [battle_erosion_20904_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20904_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Głos E.G.O [battle_erosion_20904_1] (E.G.O Corrosion)] 흐음… 켁, 맛없어. 진주로 만들 가치도 없네!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20904_1].dlg
   limit: do 120 znaków
   EN: Hmm... Ach, yuck. Not even worth turning into a pearl!
   PL: Hmm… Fe, niedobre. Szkoda nawet robić z tego perłę!

## E.G.O [20905] Pursuance (집행) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20905`

540. [Karta E.G.O — nazwa] 집행
   źródło: Egos.json :: dataList[id=20905].name
   limit: do 40 znaków
   EN: Pursuance
   PL: Egzekucja
541. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20905].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 집행
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=1].name ; dataList[id=2090511].levelList[level=3].name ; dataList[id=2090511].levelList[level=4].name
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 하늘 집행관의 보좌
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=1].abName ; dataList[id=2090511].levelList[level=3].abName ; dataList[id=2090511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Heavenly Executor’s Scribe
   PL:
544. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 나태 취약 1 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Sloth Fragility next turn
   PL:
545. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 현재 체력이 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 15%만큼 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 other allies with the least HP percentage for 15% of this unit's Max HP
   PL:
546. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 현재 체력이 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 25%만큼 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 other allies with the least HP percentage for 25% of this unit's Max HP
   PL:
547. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [EndSkillHead] 대상이 흐트러지거나 사망한 경우, 체력을 회복시킨 캐릭터들에게 자신의 최대 체력의 10%만큼 보호막 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]
   EN: [EndSkillHead] If target is Staggered or defeated, apply 10% of this unit's Max HP as Shield to allies that this unit healed
   PL:
548. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 나태 취약 1 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Sloth Fragility next turn
   PL:
549. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 현재 체력이 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 30%만큼 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 other allies with the least HP percentage for 30% of this unit's Max HP
   PL:
550. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EndSkillHead] 대상이 흐트러지거나 사망한 경우, 체력을 회복시킨 캐릭터들에게 자신의 최대 체력의 15%만큼 보호막 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]
   EN: [EndSkillHead] If target is Staggered or defeated, apply 15% of this unit's Max HP as Shield to allies that this unit healed
   PL:
551. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 집행
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=1].name ; dataList[id=2090521].levelList[level=3].name ; dataList[id=2090521].levelList[level=4].name
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 하늘 집행관의 보좌
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=1].abName ; dataList[id=2090521].levelList[level=3].abName ; dataList[id=2090521].levelList[level=4].abName
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 15 피해
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 체력이 50% 미만이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 50%- HP, Atk Weight +1
   PL:
557. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 20 피해
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2090521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 20 SP damage
   PL:
558. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 대상이 흐트러지거나 사망한 경우 자신의 정신력 5 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] If target is Staggered or defeated, heal 5 SP on self
   PL:
559. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 체력이 50% 미만이면, 공격 가중치 +2
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 50%- HP, Atk Weight +2
   PL:
560. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러지거나 사망한 경우 자신의 정신력 7 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target is Staggered or defeated, heal 7 SP on self
   PL:
561. [Pasywka E.G.O — nazwa] 하늘의 선고
   źródło: Passive_Ego.json :: dataList[id=2090511].name
   limit: do 40 znaków
   EN: Sentencing from Above
   PL: Wyrok z niebios
562. [Pasywka E.G.O — opis] 적이 흐트러짐 상태에 빠질 때마다 아군 중 현재 체력 비율이 가장 낮은 아군 1명이 해당 캐릭터의 최대 체력의 4%만큼 체력을 회복 (턴 당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2090511].desc
   limit: do 150 znaków
   EN: Whenever an enemy is Staggered, the ally with the least HP percentage heals 4% of their Max HP. (Once per turn)
   PL:
563. [Głos E.G.O [battle_awaken_20905_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20905_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Głos E.G.O [battle_awaken_20905_1] (E.G.O Activation)] 기록에 따라… 당신을 반드시 집행하겠습니다.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20905_1].dlg
   limit: do 120 znaków
   EN: You will be executed... as it is written.
   PL: Zgodnie z zapisem… egzekucja zostanie wykonana.
565. [Głos E.G.O [battle_erosion_20905_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20905_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Głos E.G.O [battle_erosion_20905_1] (E.G.O Corrosion)] 그분이 적으신 대로, 모든 것을 집행할테니.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20905_1].dlg
   limit: do 120 znaków
   EN: All shall be executed as it is written.
   PL: Tak, jak On zapisał, wszystko zostanie wykonane.

## E.G.O [20906] Sanguine Desire (핏빛욕망) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20906`

567. [Karta E.G.O — nazwa] 핏빛욕망
   źródło: Egos.json :: dataList[id=20906].name
   limit: do 40 znaków
   EN: Sanguine Desire
   PL: Krwawe Pożądanie
568. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20906].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 핏빛욕망
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].name ; dataList[id=2090611].levelList[level=3].name ; dataList[id=2090611].levelList[level=4].name
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 빨간 구두
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].abName ; dataList[id=2090611].levelList[level=3].abName ; dataList[id=2090611].levelList[level=4].abName
   limit: do 40 znaków
   EN: The Red Shoes
   PL:
571. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 [Laceration] 2당 코인 위력 +1 (최대 6)\n[StartBattle] 이 스킬의 메인 타겟은 이번 턴 동안 [Laceration] 횟수가 감소하지 않음.\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소.
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [StartBattle], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Coin Power +1 for every 2 [Laceration] on target (max 6)\n[StartBattle] The main target for this Skill does not lose [Laceration] Count for this turn.\n[EndSkill] For 3 turns, Lose 10 SP at Turn End.
   PL:
572. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 위력만큼 색욕 속성 피해를 줌.\n- 색욕 공명이 4 이상이면, 1.2배로 계산\n(계산 시 반영되는 [Laceration] 위력은 99를 초과할 수 없음.)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict Lust Affinity damage equal to [Laceration] Potency on target.\n- At 4+ Lust Reson., inflict Lust Affinity damage equal to ([Laceration] Potency on target x 1.2).\n([Laceration] Potency up to only 99 will be used to calculate for this Skill.)
   PL:
573. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — podsumowanie] [OnSucceedAttack] 대상의 [Laceration]에 비례하여 색욕 속성 피해
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].coinlist[#0].coindescs[#0].summary ; dataList[id=2090611].levelList[level=3].coinlist[#0].coindescs[#0].summary ; dataList[id=2090611].levelList[level=4].coinlist[#0].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal Lust Affinity damage based on [Laceration] on target
   PL:
574. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [EnemyKill] 이 스킬의 피해 또는 코인 효과로 적의 남은 체력을 초과하여 피해를 준 경우, 초과한 피해량을 고정 피해로 적 전체에 나눠서 가함.\n(집중 전투인 경우, 본체의 체력을 기준으로 계산)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2090611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2090611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] If this Skill or its Coin effects dealt damage that exceeds the target's(In Focused Encounters, the Core's) remaining HP, deal the excess damage as fixed damage between all enemies.
   PL:
575. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — podsumowanie] [EnemyKill] 초과 피해를 준 경우, 초과 피해량을 적 전체에 나눠서 가함.
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=1].coinlist[#0].coindescs[#1].summary ; dataList[id=2090611].levelList[level=3].coinlist[#0].coindescs[#1].summary ; dataList[id=2090611].levelList[level=4].coinlist[#0].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Inflict the excess damage between all enemies.
   PL:
576. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 대상의 [Laceration] 2당 코인 위력 +1 (최대 <style="highlight">9</style>)\n[StartBattle] 이 스킬의 메인 타겟은 이번 턴 동안 [Laceration] 횟수가 감소하지 않음.\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소.
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=3].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Laceration], [StartBattle], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Coin Power +1 for every 2 [Laceration] on target (max <style="highlight">9</style>)\n[StartBattle] The main target for this Skill does not lose [Laceration] Count for this turn.\n[EndSkill] For 3 turns, Lose 10 SP at Turn End.
   PL:
577. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] <style="highlight">(대상의 [Laceration] 위력 x 1.2)</style>만큼 색욕 속성 피해를 줌.\n- 색욕 공명이 4 이상이면, x<style="highlight">1.5</style>로 계산.\n<style="highlight">- 최대 색욕 완전 공명 수가 4 이상이면, x1.8로 계산.</style>\n(계산 시 반영되는 [Laceration] 위력은 99를 초과할 수 없음.)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict Lust Affinity damage equal to <style="highlight">([Laceration] Potency on target x 1.2)</style>.\n- At 4+ Lust Reson., inflict Lust Affinity damage equal to ([Laceration] Potency on target x <style="highlight">1.5</style>).\n<style="highlight">- At 4+ Lust A-Reson., inflict Lust Affinity damage equal to ([Laceration] Potency on target x 1.8).</style>\n([Laceration] Potency up to only 99 will be used to calculate for this Skill.)
   PL:
578. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 [Laceration] 2당 코인 위력 +1 (최대 <style="highlight">13</style>)\n[StartBattle] 이 스킬의 메인 타겟은 이번 턴 동안 [Laceration] 횟수가 감소하지 않음.\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소.
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Laceration], [StartBattle], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Coin Power +1 for every 2 [Laceration] on target (max <style="highlight">13</style>)\n[StartBattle] The main target for this Skill does not lose [Laceration] Count for this turn.\n[EndSkill] For 3 turns, Lose 10 SP at Turn End.
   PL:
579. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (대상의 [Laceration] 위력 x <style="highlight">1.5</style>)만큼 색욕 속성 피해를 줌.\n- 색욕 공명이 4 이상이면, x<style="highlight">1.8</style>로 계산.\n- 최대 색욕 완전 공명 수가 4 이상이면, x<style="highlight">2</style>로 계산.\n(계산 시 반영되는 [Laceration] 위력은 99를 초과할 수 없음.)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict Lust Affinity damage equal to ([Laceration] Potency on target x <style="highlight">1.5</style>)\n- At 4+ Lust Reson., inflict Lust Affinity damage equal to ([Laceration] Potency on target x <style="highlight">1.8</style>).\n- At 4+ Lust A-Reson., inflict Lust Affinity damage equal to ([Laceration] Potency on target x <style="highlight">2</style>).\n([Laceration] Potency up to only 99 will be used to calculate for this Skill.)
   PL:
580. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 핏빛욕망
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=1].name ; dataList[id=2090621].levelList[level=3].name ; dataList[id=2090621].levelList[level=4].name
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 빨간 구두
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=1].abName ; dataList[id=2090621].levelList[level=3].abName ; dataList[id=2090621].levelList[level=4].abName
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (가장 높은 공명 수 - 2) 만큼 공격 가중치 증가 (최대 2)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=1].desc ; dataList[id=2090621].levelList[level=3].desc ; dataList[id=2090621].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (# of highest Reson. - 2) Atk Weight (max 2)
   PL:
583. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 2 + (색욕 공명 수)만큼 [Laceration] 부여\n(공명 수 비례 최대 [Laceration] 부여량 : 4)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (2 + (Lust Reson.)) [Laceration]\n(Maximum Lust Reson. taken into account : 4)
   PL:
584. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — podsumowanie] [OnSucceedAttack] 2 + 색욕 공명 수만큼 [Laceration] 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=1].coinlist[#0].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (2 + (Lust Reson.)) [Laceration]
   PL:
585. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] <style="highlight">3</style> + (색욕 공명 수)만큼 [Laceration] 부여\n(공명 수 비례 최대 [Laceration] 부여량 : <style="highlight">5</style>)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (<style="highlight">3</style> + (Lust Reson.)) [Laceration]\n(Maximum Lust Reson. taken into account : <style="highlight">5</style>)
   PL:
586. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — podsumowanie] [OnSucceedAttack] 3 + 색욕 공명 수만큼 [Laceration] 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=3].coinlist[#0].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (3 + (Lust Reson.)) [Laceration]
   PL:
587. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL:
588. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] <style="highlight">4</style> + (색욕 공명 수)만큼 [Laceration] 부여\n(공명 수 비례 최대 [Laceration] 부여량 : <style="highlight">6</style>)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (<style="highlight">4</style> + (Lust Reson.)) [Laceration]\n(Maximum Lust Reson. taken into account : <style="highlight">6</style>)
   PL:
589. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — podsumowanie] [OnSucceedAttack] 4 + 색욕 공명 수만큼 [Laceration] 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=4].coinlist[#0].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (4 + (Lust Reson.)) [Laceration]
   PL:
590. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">3</style> [Laceration] Count
   PL:
591. [Pasywka E.G.O — nazwa] 집착
   źródło: Passive_Ego.json :: dataList[id=2090611].name
   limit: do 40 znaków
   EN: Obsession
   PL: Obsesja
592. [Pasywka E.G.O — opis] 자신의 스킬 패널에서 가장 왼쪽에 위치한 스킬의 [Laceration] 위력 부여량이 2배로 증가 (턴 당 1회 적용)
   źródło: Passive_Ego.json :: dataList[id=2090611].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: This unit's leftmost Skill on the Dashboard inflicts double the [Laceration] Potency (once per turn)
   PL:
593. [Pasywka E.G.O — podsumowanie] 스킬의 [Laceration] 위력 부여량 2배 증가
   źródło: Passive_Ego.json :: dataList[id=2090611].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: This Skill Inflicts x2 [Laceration] Potency
   PL:
594. [Głos E.G.O [battle_awaken_20906_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20906_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Głos E.G.O [battle_awaken_20906_1] (E.G.O Activation)] 아름다운 춤을 추는 건 나뿐이어야 해… 그러니 네 발목을 잘라버리면…!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20906_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I must be the only one to dance this beautiful dance...\nSo once I chop off your ankles...!
   PL: Tylko ja mogę tańczyć ten piękny taniec…\nwięc gdy utnę ci kostki…!
596. [Głos E.G.O [battle_erosion_20906_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20906_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Głos E.G.O [battle_erosion_20906_1] (E.G.O Corrosion)] 아하하! 날카롭게 갈아서… 더 황홀한 핏빛을…!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20906_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ahahaha! I'll carve it 'till it's sharp...\nAll for a more sanguine, luscious hue of red...!
   PL: Ahaha! Naostrzyć to… dla jeszcze bardziej upojnej\nczerwieni krwi…!

## E.G.O [20907] Hex Nail (저주못) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20907`

598. [Karta E.G.O — nazwa] 저주못
   źródło: Egos.json :: dataList[id=20907].name
   limit: do 40 znaków
   EN: Hex Nail
   PL: Gwóźdź Klątwy
599. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20907].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 저주못
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].name ; dataList[id=2090711].levelList[level=3].name ; dataList[id=2090711].levelList[level=4].name
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 아파하는 테디
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].abName ; dataList[id=2090711].levelList[level=3].abName ; dataList[id=2090711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Hurting Teddy Bear
   PL:
602. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 자신과 현재 체력 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 12.5%만큼 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal self and 2 other allies with the least HP percentage for 12.5% of this unit's max HP
   PL:
603. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL:
604. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [NailPersonality] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackHead] Inflict 2 [NailPersonality]
   PL:
606. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 자신과 현재 체력 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 12.5%만큼 회복\n<style="highlight">- 회복받는 대상이 보유한 부정적인 효과 종류 2개당 최대 체력의 2.5%만큼 회복량이 증가 (최대 7.5%)</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=3].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal self and 2 other allies with the least HP percentage for 12.5% of this unit's max HP\n<style="highlight">- Each heal-receiving unit heals +2.5% more HP for every 2 negative effect on themselves (max 7.5)</style>
   PL:
607. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Laceration]
   PL:
608. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 2 [Curse]<style="highlight"></style>
   PL:
609. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [NailPersonality] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackHead] Inflict 2 [NailPersonality]<style="highlight"></style>
   PL:
610. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 자신과 현재 체력 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 <style="highlight">15%</style>만큼 회복\n- 회복받는 대상이 보유한 부정적인 효과 종류 <style="highlight">1</style>개당 최대 체력의 2.5%만큼 회복량이 증가 (최대 <style="highlight">10%</style>)\n<style="highlight">- 이 스킬을 포함하여 질투 공명이 4 이상이면, 회복 대상 수 +1</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=4].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal self and 2 other allies with the least HP percentage for <style="highlight">15%</style> of this unit's max HP\n- Each heal-receiving unit heals +2.5% more HP for <style="highlight">every</style> negative effect on themselves (max <style="highlight">10%</style>)\n<style="highlight">- At 4+ Envy Reson. including this Skill, heal 1 additional ally</style>
   PL:
611. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Laceration]
   PL:
612. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Curse]
   PL:
613. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [NailPersonality] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackHead] Inflict <style="highlight">3</style> [NailPersonality]
   PL:
614. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 저주못
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].name ; dataList[id=2090721].levelList[level=3].name ; dataList[id=2090721].levelList[level=4].name
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 아파하는 테디
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].abName ; dataList[id=2090721].levelList[level=3].abName ; dataList[id=2090721].levelList[level=4].abName
   (powtórzenie elementu 601 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명의 체력을 자신의 최대 체력의 15%만큼 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Heal 3 other allies with the least HP percentage for 15% of this unit's max HP
   PL:
617. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] [NailPersonality] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackTail] Inflict 2 [NailPersonality]
   PL:
621. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명의 체력을 자신의 최대 체력의 15%만큼 회복\n<style="highlight">- 회복받는 대상이 보유한 부정적인 효과 종류 2개당 다음 턴까지 [AttackUp] 1 부여 (최대 2)</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=3].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Heal 3 other allies with the least HP percentage for 15% of this unit's max HP\n<style="highlight">- Each heal-receiving unit gains 1 [AttackUp] until next turn for every 2 negative effect on themselves (max 2)</style>
   PL:
622. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 607 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2090721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL:
624. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] [NailPersonality] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackTail] Inflict 2 [NailPersonality]<style="highlight"></style>
   PL:
626. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명의 체력을 자신의 최대 체력의 <style="highlight">20%</style>만큼 회복\n- 회복받는 대상이 보유한 부정적인 효과 종류 <style="highlight">1</style>개당 다음 턴까지 [AttackUp] 1 부여 (최대 <style="highlight">3</style>)\n<style="highlight">- 이 스킬을 포함하여 질투 공명이 4 이상이면, 회복 대상 수 +1</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Heal 3 other allies with the least HP percentage for <style="highlight">20%</style> of this unit's max HP\n- Each heal-receiving unit gains 1 [AttackUp] until next turn for <style="highlight">every</style> negative effect on themselves (max <style="highlight">3</style>)\n<style="highlight">- At 4+ Envy Reson. including this Skill, heal 1 additional ally</style>
   PL:
627. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttackTail] [NailPersonality] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [NailPersonality]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttackTail] Inflict <style="highlight">3</style> [NailPersonality]
   PL:
630. [Pasywka E.G.O — nazwa] 가슴에 박힌 쇠말뚝
   źródło: Passive_Ego.json :: dataList[id=2090711].name
   limit: do 40 znaków
   EN: Iron Stake against the Heart
   PL: Żelazny kołek w sercu
631. [Pasywka E.G.O — opis] 기본 공격 스킬을 사용하여 적에게 [Laceration] 또는 특수 출혈을 부여할 경우, [DefenseDown] 1 부여 (턴 당 1회)\n- 대상 적이 [Laceration] 또는 특수 출혈을 보유하였다면 [Laceration] 2 추가로 부여 (턴 당 1회)\n\n자신을 포함한 아군이 적에게 스킬로 직접적인 체력 피해를 받은 경우, 대상 적에게 [Curse] 1 부여 (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2090711].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefenseDown], [Curse]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Curse] = 저주 / Curse
   EN: When inflicting [Laceration] or 'Unique Bleed' against an enemy with Base Attack Skills, inflict 1 [DefenseDown] (once per turn)\n- If the target has [Laceration] or 'Unique Bleed', inflict additional 2 [Laceration] (once per turn)\n\nIf an ally, including this unit, takes direct HP damage from the enemy, inflict 1 [Curse] against the target enemy (2 times per turn)
   PL:
632. [Głos E.G.O [battle_awaken_20907_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20907_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Głos E.G.O [battle_awaken_20907_1] (E.G.O Activation)] 자, 테디~ 나를 따라 해보는 거야! 짜잔!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20907_1].dlg
   limit: do 120 znaków
   EN: Now, little teddy~ Dance after me! Ta-da!
   PL: No, Teddy~ Powtarzaj za mną! Ta-dam!
634. [Głos E.G.O [battle_erosion_20907_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20907_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Głos E.G.O [battle_erosion_20907_1] (E.G.O Corrosion)] 자, 로쟈. 직접 고통을 안겨주는 거야. 후훗, 짠!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20907_1].dlg
   limit: do 120 znaków
   EN: Now, little Rodya. Hurt them with your own hands. Fuhu, ta-da!
   PL: No, Rodia. Teraz sama zadasz ból. Hu, hu, ta-dam!

## E.G.O [20908] Indicant's Trial (지정 재판) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20908`

636. [Karta E.G.O — nazwa] 지정 재판
   źródło: Egos.json :: dataList[id=20908].name
   limit: do 40 znaków
   EN: Indicant's Trial
   PL: Wyznaczony Sąd
637. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20908].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 지정 재판
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].name ; dataList[id=2090811].levelList[level=3].name ; dataList[id=2090811].levelList[level=4].name
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 작열공작
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].abName ; dataList[id=2090811].levelList[level=3].abName ; dataList[id=2090811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Burning Duchess
   PL:
640. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명의 체력을 최대 체력의 15%만큼 회복 (최대 3명)\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal (1 + highest Reson.) allies with the least HP percentages for 15% of their max HP (max 3 allies)\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
641. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL:
642. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, 다음 턴에 [BirdCage] (1 + (분노 공명 수 / 3 ))만큼 부여 (최대 2, 소수점 버림)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BirdCage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [OnSucceedAttack] If this hits the main target, inflict (1 + (Wrath Reson. / 3)) [BirdCage] next turn on main target (max 2; rounded down)
   PL:
643. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 3, 소수점 버림)</style>\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명의 체력을 최대 체력의 <style="highlight">18</style>%만큼 회복 (최대 3명)\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=3].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">[BeforeAttack] Gain (highest Reson. / 2) Atk Weight (max 3; rounded down)</style>\n[EndSkill] Heal (1 + highest Reson.) allies with the least HP percentage for <style="highlight">18</style>% of their max HP (max 3 allies)\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
644. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">8</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">8</style> [Combustion]
   PL:
645. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, 다음 턴에 [BirdCage] (1 + (분노 공명 수 / 3 ))만큼 부여 (최대 <style="highlight">3</style>, 소수점 버림)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BirdCage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [OnSucceedAttack] If this hits the main target, inflict (1 + (Wrath Reson. / 3)) [BirdCage] next turn on main target (max <style="highlight">3</style>; rounded down)
   PL:
646. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 3, 소수점 버림)\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명의 체력을 최대 체력의 <style="highlight">20</style>%만큼 회복 (최대 3명)\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson. / 2) Atk Weight (max 3; rounded down)\n[EndSkill] Heal (1 + highest Reson.) allies with the least HP percentage for <style="highlight">20</style>% of their max HP (max 3 allies)\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
647. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 8 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 8 [Combustion]<style="highlight"></style>
   PL:
648. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, 다음 턴에 [BirdCage] (1 + (분노 공명 수 / 3 ))만큼 부여 (최대 3, 소수점 버림)<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BirdCage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [OnSucceedAttack] If this hits the main target, inflict (1 + (Wrath Reson. / 3)) [BirdCage] next turn on main target (max 3; rounded down)<style="highlight"></style>
   PL:
649. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 지정 재판
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].name ; dataList[id=2090821].levelList[level=3].name ; dataList[id=2090821].levelList[level=4].name
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 작열공작
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].abName ; dataList[id=2090821].levelList[level=3].abName ; dataList[id=2090821].levelList[level=4].abName
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 3, 소수점 버림)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].desc ; dataList[id=2090821].levelList[level=3].desc ; dataList[id=2090821].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Reson. / 2) Atk Weight (max 3; rounded down)
   PL:
652. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 6 [Combustion]
   PL:
654. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 메인 타겟이면, [BirdCage] (1 + 분노 공명 수)만큼 부여 (최대 3)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [BirdCage]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [UnBrokenCoinOnSucceedAttack] If this hits the main target, inflict (1 + Wrath Reson.) [BirdCage] on main target (max 3)
   PL:
655. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2090821].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2090821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 2 — opis] 메인 타겟의 [Combustion] 위력당 메인 타겟에게 가하는 피해량 +1% (최대 50%)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2090821].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Deal +1% damage on main target for every [Combustion] Potency on main target (max 50%)
   PL:
657. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 3 — opis] [EnemyKill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명에게 [CrimsonResultUp] 1, [CrimsonDamageUp] 1 부여 (최대 4명, 스킬당 1회)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [CrimsonResultUp], [CrimsonDamageUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [CrimsonResultUp] = 분노 위력 증가 / Wrath Power Up; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up
   EN: [EnemyKill] Apply 1 [CrimsonResultUp] and 1 [CrimsonDamageUp] to (1 + highest Reson.) allies with the least HP percentages (max 4 allies; once per Skill)
   PL:
658. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] <style="highlight">8</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">8</style> [Combustion]
   PL:
659. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 메인 타겟이면, [BirdCage] (1 + 분노 공명 수)만큼 부여 (최대 <style="highlight">4</style>)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [BirdCage]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [UnBrokenCoinOnSucceedAttack] If this hits the main target, inflict (1 + Wrath Reson.) [BirdCage] on main target (max <style="highlight">4</style>)
   PL:
660. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 3 — opis] [EnemyKill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명에게 [CrimsonResultUp] 1, [CrimsonDamageUp] 1 부여 (최대 <style="highlight">5</style>명, 스킬당 1회)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill], [CrimsonResultUp], [CrimsonDamageUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [CrimsonResultUp] = 분노 위력 증가 / Wrath Power Up; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up
   EN: [EnemyKill] Apply 1 [CrimsonResultUp] and 1 [CrimsonDamageUp] to (1 + highest Reson.) allies with the least HP percentages (max <style="highlight">5</style> allies; once per Skill)
   PL:
661. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] <style="highlight">10</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">10</style> [Combustion]
   PL:
662. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] <style="highlight">[UnBrokenCoinOnSucceedAttack] [Combustion] 횟수 1 증가</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[UnBrokenCoinOnSucceedAttack] Inflict +1 [Combustion] Count</style>
   PL:
663. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 메인 타겟이면, [BirdCage] (1 + 분노 공명 수)만큼 부여 (최대 <style="highlight">5</style>)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [BirdCage]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BirdCage] = 달궈진 새장 / Searing Birdcage
   EN: [UnBrokenCoinOnSucceedAttack] If this hits the main target, inflict (1 + Wrath Reson.) [BirdCage] on main target (max <style="highlight">5</style>)
   PL:
664. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] 메인 타겟의 [Combustion] 위력당 메인 타겟에게 가하는 피해량 +<style="highlight">2</style>% (최대 <style="highlight">100</style>%)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Deal +<style="highlight">2</style>% damage on the main target for every [Combustion] Potency on the main target (max <style="highlight">100</style>%)
   PL:
665. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [EnemyKill] 현재 체력 비율이 가장 낮은 아군 (1 + 최대 공명 수)명에게 [CrimsonResultUp] 1, [CrimsonDamageUp] 1 부여 (최대 <style="highlight">6</style>명, 스킬당 1회)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill], [CrimsonResultUp], [CrimsonDamageUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [CrimsonResultUp] = 분노 위력 증가 / Wrath Power Up; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up
   EN: [EnemyKill] Apply 1 [CrimsonResultUp] and 1 [CrimsonDamageUp] to (1 + highest Reson.) allies with the least HP percentages (max <style="highlight">6</style> allies; once per Skill)
   PL:
666. [Pasywka E.G.O — nazwa] 작열유희
   źródło: Passive_Ego.json :: dataList[id=2090811].name
   limit: do 40 znaków
   EN: Blazing Amusement
   PL: Ognista zabawa
667. [Pasywka E.G.O — opis] [Combustion] 횟수가 10 이상인 대상 사망 시 모든 적에게 대상의 [Combustion] 횟수를 나누어 부여하고, 자신의 정신력 8 회복 (집중 전투인 경우 모든 부위에 나누어 부여. 대상당 최대 부여량: 3, 턴 당 2회 발동)\n- 자신의 정신력이 최대치면, 대신 정신력이 가장 낮은 아군 1명 정신력 5 회복
   źródło: Passive_Ego.json :: dataList[id=2090811].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When a target that has 10+ [Combustion] Count is defeated, inflict the [Combustion] Count on target between all enemies and heal 8 SP on self (in Focused Encounters, between all Parts; 3 max per target, 2 times per turn)\n- At max SP, heal 5 SP for 1 ally that has the least SP instead
   PL:
668. [Głos E.G.O [battle_awaken_20908_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20908_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Głos E.G.O [battle_awaken_20908_1] (E.G.O Activation)] 매달고, 불태우거라. 끝끝내 뼛조각 하나 남지 않도록.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20908_1].dlg
   limit: do 120 znaków
   EN: Hang them, burn them. Reduce their bones to cinders.
   PL: Powiesić ich i spalić. Aż nie zostanie choćby okruch kości.
670. [Głos E.G.O [battle_erosion_20908_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20908_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Głos E.G.O [battle_erosion_20908_1] (E.G.O Corrosion)] 너일까? 아니면… 너? 누가 더 기품있게 타오를지… 궁금하네?
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20908_1].dlg
   limit: do 120 znaków
   EN: Who will it be? Is it you, or... you? Which of you shall burn with more grace... I wonder?
   PL: Ty? A może… ty? Ciekawe, kto spłonie z większą klasą?

## E.G.O [20909] Into the Sunset (노을 속으로) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20909`

672. [Karta E.G.O — nazwa] 노을 속으로
   źródło: Egos.json :: dataList[id=20909].name
   limit: do 40 znaków
   EN: Into the Sunset
   PL: W Łunę Zachodu
673. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20909].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 노을 속으로
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=1].name ; dataList[id=2090911].levelList[level=3].name ; dataList[id=2090911].levelList[level=4].name
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 노을 나그네
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=1].abName ; dataList[id=2090911].levelList[level=3].abName ; dataList[id=2090911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sunset Wayfarer
   PL:
676. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 5%만큼 회복하고 [ScarletMothRodion] 2 부여 (최소 체력 회복량: 1)\n- (색욕 공명 수 - 1) 만큼 회복 대상 수 증가 (최대 2명)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: [EndSkill] Heal 5% HP for 2 allies that have the lowest current HP percentages and apply 2 [ScarletMothRodion] to the said allies (minimum HP healed: 1)\n- Heal additional allies equal to (Lust Reson. - 1) (max 2 allies)
   PL:
677. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL:
678. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[WhenUse] 모든 대상의 [Combustion]과 [Laceration]의 합 6당 합 위력 +1 (최대 2)</style>\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 <style="highlight">8%</style>만큼 회복하고 [ScarletMothRodion] 2 부여 (최소 체력 회복량: 1)\n- (색욕 공명 수 - 1) 만큼 회복 대상 수 증가 (최대 2명)\n<style="highlight">- 회복 대상이 색욕 속성 스킬을 장착했으면, 정신력 3 회복</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=3].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Laceration], [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: <style="highlight">[WhenUse] Clash Power +1 for every 6 ([Combustion] + [Laceration]) on all targets (max 2)</style>\n[EndSkill] Heal <style="highlight">8%</style> HP for 2 allies that have the lowest current HP percentages and apply 2 [ScarletMothRodion] to the said allies (minimum HP healed: 1)\n- Heal additional allies equal to (Lust Reson. - 1) (max 2 allies)\n<style="highlight">- If the healed ally has equipped a Lust Skill, heal 3 SP on the said ally as well</style>
   PL:
680. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Combustion]
   PL:
681. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 607 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [WhenUse] 모든 대상의 [Combustion]과 [Laceration]의 합 6당 합 위력 +1 (최대 2)\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 <style="highlight">10%</style>만큼 회복하고 [ScarletMothRodion] 2 부여 (최소 체력 회복량: 1)\n- (색욕 공명 수 - 1) 만큼 회복 대상 수 증가 (최대 2명)\n- 회복 대상이 색욕 속성 스킬을 장착했으면, 정신력 <style="highlight">6</style> 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Laceration], [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: [WhenUse] Clash Power +1 for every 6 ([Combustion] + [Laceration]) on all targets (max 2)\n[EndSkill] Heal <style="highlight">10%</style> HP for 2 allies that have the lowest current HP percentages and apply 2 [ScarletMothRodion] to the said allies (minimum HP healed: 1)\n- Heal additional allies equal to (Lust Reson. - 1) (max 2 allies)\n- If the healed ally has equipped a Lust Skill, heal <style="highlight">6</style> SP on the said ally as well
   PL:
683. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]<style="highlight"></style>
   PL:
684. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]<style="highlight"></style>
   PL:
685. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] <style="highlight">[EndCoin] 적중한 대상에게 다음 턴에 [CrimsonTakeDamageUp] 1, [ScarletTakeDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090911].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [CrimsonTakeDamageUp], [ScarletTakeDamageUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: <style="highlight">[EndCoin] Inflict 1 [CrimsonTakeDamageUp] and 1 [ScarletTakeDamageUp] next turn on target hit</style>
   PL:
686. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 노을 속으로
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].name ; dataList[id=2090921].levelList[level=3].name ; dataList[id=2090921].levelList[level=4].name
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 노을 나그네
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].abName ; dataList[id=2090921].levelList[level=3].abName ; dataList[id=2090921].levelList[level=4].abName
   (powtórzenie elementu 675 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 모든 대상의 [Combustion]과 [Laceration]의 합 4당 피해량 +5% (최대 15%)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -6 (최대 -12)\n[EndSkill] 무작위 아군에게 [ScarletMothRodion] 1씩 3번 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Combustion], [Laceration], [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Deal +5% damage for every 4 ([Combustion] + [Laceration]) on all targets (max 15%)\n[BeforeAttack] Base Power -6 for every Cracked Coin (max -12)\n[EndSkill] Apply 1 [ScarletMothRodion] 3 times between random allies
   PL:
689. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2090921].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL:
692. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 4 — opis] [EndCoin] 적중한 대상에게 다음 턴에 [CrimsonTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=2090921].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2090921].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [CrimsonTakeDamageUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility
   EN: [EndCoin] Inflict 1 [CrimsonTakeDamageUp] next turn on target hit (once per turn)
   PL:
693. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2090921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2090921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL:
695. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=2090921].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL:
696. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 4 — opis] [EndCoin] 적중한 대상에게 다음 턴에 [ScarletTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=1].coinlist[#1].coindescs[#3].desc ; dataList[id=2090921].levelList[level=3].coinlist[#1].coindescs[#3].desc ; dataList[id=2090921].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [ScarletTakeDamageUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [EndCoin] Inflict 1 [ScarletTakeDamageUp] next turn on target hit (once per turn)
   PL:
697. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 모든 대상의 [Combustion]과 [Laceration]의 합 4당 피해량 +5% (최대 15%)\n<style="highlight">- 분노 완전 공명이나 색욕 완전 공명이 있으면, 추가로 피해량 +10%</style>\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -6 (최대 -12)\n[EndSkill] 무작위 아군에게 [ScarletMothRodion] 1씩 <style="highlight">4번</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=3].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Combustion], [Laceration], [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Deal +5% damage for every 4 ([Combustion] + [Laceration]) on all targets (max 15%)\n<style="highlight">- If there is a Wrath A-Reson. or a Lust A-Reson., deal an additional +10% damage</style>\n[BeforeAttack] Base Power -6 for every Cracked Coin (max -12)\n[EndSkill] Apply 1 [ScarletMothRodion] <style="highlight">4</style> times between random allies
   PL:
698. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Laceration]
   PL:
700. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 모든 대상의 [Combustion]과 [Laceration]의 합 4당 피해량 <style="highlight">+10% (최대 30%)</style>\n- 분노 완전 공명이나 색욕 완전 공명이 있으면, 추가로 피해량 <style="highlight">+20%</style>\n[BeforeAttack] 파괴된 코인 수당 기본 위력 <style="highlight">-5 (최대 -10)</style>\n[EndSkill] 무작위 아군에게 [ScarletMothRodion] 1씩 <style="highlight">5번</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Combustion], [Laceration], [EndSkill], [ScarletMothRodion]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ScarletMothRodion] = 주홍 나방 / Scarlet Moth
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">[BeforeAttack] Deal +10% damage for every 4 ([Combustion] + [Laceration]) on all targets (max 30%)</style>\n- If there is a Wrath A-Reson. or a Lust A-Reson., deal an additional <style="highlight">+20%</style>damage\n<style="highlight">[BeforeAttack] Base Power -5 for every Cracked Coin (max -10)</style>\n[EndSkill] Apply 1 [ScarletMothRodion] <style="highlight">5</style> times between random allies
   PL:
701. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL:
702. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Combustion] Count
   PL:
703. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL:
704. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090921].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Laceration] Count
   PL:
705. [Pasywka E.G.O — nazwa] 나방과 나비의 차이
   źródło: Passive_Ego.json :: dataList[id=2090911].name
   limit: do 60 znaków
   EN: What Distinguishes Moths from Butterflies
   PL: Czym ćma różni się od motyla
706. [Pasywka E.G.O — opis] 조작 패널에서 가장 왼쪽에 장착한 자신의 기본 공격 스킬이\n분노 또는 색욕 속성 스킬이면,\n해당 스킬로 메인 타겟에게 입힌 피해량의 30%만큼\n무작위 적 1명에게 공격 종료시 해당 스킬 죄악 속성 피해를 입힘 (최대 피해 30, 집중 전투의 경우, 부위로 판정)\n\n위 효과로 최대 피해를 입혔으면 다음 턴에 해당 죄악 속성 <noparse>피해량 증가</noparse> 1 얻고 2턴 동안 위 효과가 발동되지 않음
   źródło: Passive_Ego.json :: dataList[id=2090911].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: If this unit's leftmost Base Attack Skill on the Dashboard is a Wrath or a Lust Skill, at Attack End, deal 30% of the damage dealt against the main target with that Skill as its corresponding Affinity damage to a random enemy (max 30 damage; for Focused Encounters, a Part)\n\nIf this unit dealt the maximum possible damage with the above effect, gain 1 Affinity DMG Up for the corresponding Affinity next turn, and disable the above effect from triggering for 2 turns
   PL:
707. [Głos E.G.O [battle_awaken_20909_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20909_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Głos E.G.O [battle_awaken_20909_1] (E.G.O Activation)] 알아, 오느라 힘들었지? 여기서 잠깐 쉬어. 쳐다만 봐도 따스해질테니까.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20909_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I know... Wasn't it tiring coming all the way here?\nWhy don't you stop for a moment and take a breather?\nThe sight alone will warm your heart.
   PL: Wiem, ciężko było tu dotrzeć, co? Odpocznij chwilkę.\nSam widok cię rozgrzeje.
709. [Głos E.G.O [battle_erosion_20909_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20909_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Głos E.G.O [battle_erosion_20909_1] (E.G.O Corrosion)] 바빠보이네… 좀 쉬고 가라니까…? 이것 봐, 이 아이들이 너를 따라가고 싶어서… 이렇게 야단이잖아.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20909_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You look awfully busy... But really, you should take a breather.\nLook! These little ones are itching to tag along with you.
   PL: Wyglądasz na zabieganego… Mówię, odpocznij chwilę, no?\nPatrz, te maluchy tak się rwą, żeby iść z tobą, że aż nie mogą usiedzieć.

## E.G.O [20910] Mirror-touch (거울촉각) — Rodion
- postać: Rodion (로쟈) · ID E.G.O: `20910`

711. [Karta E.G.O — nazwa] 거울촉각
   źródło: Egos.json :: dataList[id=20910].name
   limit: do 40 znaków
   EN: Mirror-touch
   PL: Lustrzany Dotyk
712. [Karta E.G.O — opis] 로쟈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20910].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 거울촉각
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].name ; dataList[id=2091011].levelList[level=3].name ; dataList[id=2091011].levelList[level=4].name
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 길 잃은 마음
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].abName ; dataList[id=2091011].levelList[level=3].abName ; dataList[id=2091011].levelList[level=4].abName
   limit: do 40 znaków
   EN: Wandering Heart
   PL:
715. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 2)\n[BeforeAttack] (2 + 최대 공명 수)만큼 [Breath] 얻음 (최대 8)\n[BeforeAttack] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: Clash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max 2)\n[BeforeAttack] Gain (2 + highest Reson.) [Breath] (max 8)\n[BeforeAttack] Gain +2 [Breath] Count\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
716. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL:
717. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2091011].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2091011].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown]
   PL:
719. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2091011].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2091011].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">3</style>)\n[BeforeAttack] (<style="highlight">3</style> + 최대 공명 수)만큼 [Breath] 얻음 (최대 8)\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=3].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: Clash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max <style="highlight">3</style>)\n[BeforeAttack] Gain (<style="highlight">3</style> + highest Reson.) [Breath] (max 8)\n[BeforeAttack] Gain +<style="highlight">3</style> [Breath] Count\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
721. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 418 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Vibration] Count
   PL:
723. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">4</style>)\n[BeforeAttack] (<style="highlight">4</style> + 최대 공명 수)만큼 [Breath] 얻음 (최대 8)\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">4</style> 증가\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: Clash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max <style="highlight">4</style>)\n[BeforeAttack] Gain (<style="highlight">4</style> + highest Reson.) [Breath] (max 8)\n[BeforeAttack] Gain +<style="highlight">4</style> [Breath] Count\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
724. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Vibration]
   PL:
725. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091011].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">+3</style> [Vibration] Count
   PL:
726. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 거울촉각
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].name ; dataList[id=2091021].levelList[level=3].name ; dataList[id=2091021].levelList[level=4].name
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 길 잃은 마음
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].abName ; dataList[id=2091021].levelList[level=3].abName ; dataList[id=2091021].levelList[level=4].abName
   (powtórzenie elementu 714 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 2)\n[BeforeAttack] (2 + 최대 공명 수)만큼 [Breath] 얻음 (최대 10)\n[BeforeAttack] 자신의 [Breath] 횟수 2 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 자신의 [Breath] 횟수가 10 이상이면, 자신의 [Breath] 횟수를 4 소모하고, 메인 타겟에게 가하는 크리티컬 피해량 +20%\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max 2)\n[BeforeAttack] Gain (2 + highest Reson.) [Breath] (max 10)\n[BeforeAttack] Gain +2 [Breath] Count\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] At 10+ [Breath] Count, consume 4 [Breath] Count on self and deal +20% damage on Critical Hit against the main target\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
729. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2091021].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2091021].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL:
731. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2091021].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2091021].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수가 4 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=2091021].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2091021].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] If target has 4+ [Vibration] Count, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
733. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2091021].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2091021].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2091021].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2091021].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수가 4 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=2091021].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2091021].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 732 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2091021].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2091021].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [AttackDown] 3 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 3 [AttackDown]
   PL:
738. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">3</style>)\n[BeforeAttack] (<style="highlight">3</style> + 최대 공명 수)만큼 [Breath] 얻음 (최대 10)\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 자신의 [Breath] 횟수가 10 이상이면, 자신의 [Breath] 횟수를 4 소모하고, 메인 타겟에게 가하는 크리티컬 피해량 +<style="highlight">30</style>%\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=3].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max <style="highlight">3</style>)\n[BeforeAttack] Gain (<style="highlight">3</style> + highest Reson.) [Breath] (max 10)\n[BeforeAttack] Gain +<style="highlight">3</style> [Breath] Count\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] At 10+ [Breath] Count, consume 4 [Breath] Count on self and deal +<style="highlight">30</style>% damage on Critical Hit against the main target\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
740. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 횟수 1 증가</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Vibration] Count</style>
   PL:
742. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [AttackDown] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2091021].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 3 [AttackDown]<style="highlight"></style>
   PL:
743. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2091021].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 위력과 메인 타겟의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">4</style>)\n[BeforeAttack] (<style="highlight">4</style> + 최대 공명 수)만큼 [Breath] 얻음 (최대 10)\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">4</style> 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 자신의 [Breath] 횟수가 10 이상이면, 자신의 [Breath] 횟수를 4 소모하고, 메인 타겟에게 가하는 크리티컬 피해량 +<style="highlight">40</style>%\n[EndSkill] 공격 대상 중 무작위 적에게 (1 + 최대 공명 수)만큼 [EmpathicDistressAlly]을 1씩 나누어 부여 (최대 5)
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Vibration], [BeforeAttack], [EndSkill], [EmpathicDistressAlly]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [EmpathicDistressAlly] = 감각 균열 / Fracturing of the Senses
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 6 ([Breath] Potency on self + [Vibration] Potency on the main target) (max <style="highlight">4</style>)\n[BeforeAttack] Gain (<style="highlight">4</style> + highest Reson.) [Breath] (max 10)\n[BeforeAttack] Gain +<style="highlight">4</style> [Breath] Count\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] At 10+ [Breath] Count, consume 4 [Breath] Count on self and deal +<style="highlight">40</style>% damage on Critical Hit against the main target\n[EndSkill] Randomly inflict (1 + highest Reson.) [EmpathicDistressAlly] between targets, 1 Stack at a time (max 5)
   PL:
745. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">5</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">5</style> [Vibration]
   PL:
746. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2091021].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 722 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Pasywka E.G.O — nazwa] 분열된 촉각
   źródło: Passive_Ego.json :: dataList[id=2091011].name
   limit: do 40 znaków
   EN: Schismatic Stereognosis
   PL: Rozszczepiony dotyk
748. [Pasywka E.G.O — opis] [Breath] 위력 또는 횟수를 얻을 때, 자신의 [Breath] 횟수 1 증가 (턴당 2회)\n\n자신이 [PersonalityBreath] 또는 [PersonalityVibration]이면, 기본 공격 가중치가 1이거나 [WideAreaRampage]인 기본 스킬로 가하는 피해량 +10%\n\n공격 종료 시 대상이 흐트러짐 상태거나 사망했으면, 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들에게 나누어 부여 (소수점 올림, 집중 전투면, 부위로 판정)\n- 이 효과는 E.G.O 기프트 거울 촉각 공감각 효과와 중첩되어 발동하지 않음
   źródło: Passive_Ego.json :: dataList[id=2091011].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [PersonalityBreath], [PersonalityVibration], [WideAreaRampage], [Vibration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [PersonalityBreath] = 호흡 인격 / Poise Identity; [PersonalityVibration] = 진동 인격 / Tremor Identity; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Vibration] = 진동 / Tremor
   EN: When this unit gains [Breath] Potency or Count, gain +1 [Breath] Count (2 times per turn)\n\nIf this unit is a [PersonalityBreath] or a [PersonalityVibration], Base Skills that have 1 base Atk Weight or are [WideAreaRampage] deal +10% damage\n\nAt Attack End, if target is Staggered or defeated, randomly inflict 1/3 of [Vibration] Potency on target between other random enemies next turn (rounded up; for Focused Encounters, Parts)\n- This effect does not stack with the effects of the E.G.O Gift "Mirror Tactile Synaesthesia"
   PL:
749. [Głos E.G.O [battle_awaken_20910_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20910_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Głos E.G.O [battle_awaken_20910_1] (E.G.O Activation)] 너에게서 떠나 길 잃은 모든 마음을 그러모아, 품에 안고… 나의 텅 빈 허상 속으로.
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_awaken_20910_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All the minds that left you to wander... I'll gather them into my arms, hold them tight...\nand carry them into this hollow phantasm of mine.
   PL: Zbiorę wszystkie serca, które od ciebie odeszły i zabłądziły, przytulę je…\ni zabiorę w moją pustą ułudę.
751. [Głos E.G.O [battle_erosion_20910_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20910_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Głos E.G.O [battle_erosion_20910_1] (E.G.O Corrosion)] 잡아야 해… 내 손에, 움켜쥐어야 해… 이대로 비어버리기 전에, 무엇이라도!
   źródło: EGOVoiceDig/Voice_EGO_Rodion_9.json :: dataList[id=battle_erosion_20910_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I need to hold something... clutch it in my own hands... anything.\nI don't want to be hollowed out like this!
   PL: Muszę złapać… chwycić w dłonie… cokolwiek,\nzanim zupełnie opustoszeję!

## E.G.O [21001] Branch of Knowledge (지식나무의 가지) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21001`

753. [Karta E.G.O — nazwa] 지식나무의 가지
   źródło: Egos.json :: dataList[id=21001].name
   limit: do 40 znaków
   EN: Branch of Knowledge
   PL: Gałąź Drzewa Poznania
754. [Karta E.G.O — opis] 싱클레어의 기본 EGO 장비
   źródło: Egos.json :: dataList[id=21001].desc
   limit: do 120 znaków
   EN: Sinclair’s Base E.G.O
   PL:
755. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 지식나무의 가지
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=1].name ; dataList[id=2100111].levelList[level=3].name ; dataList[id=2100111].levelList[level=4].name
   (powtórzenie elementu 753 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 싱클레어
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=1].abName ; dataList[id=2100111].levelList[level=3].abName ; dataList[id=2100111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sinclair
   PL:
757. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 6 부여
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 6 [Burst]
   PL:
758. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 10 감소
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lose 10 SP
   PL:
759. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 12 부여
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 12 [Burst]
   PL:
760. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 정신력 10 감소
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Lose 10 SP
   PL:
761. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 정신력 10 회복
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal 10 SP
   PL:
762. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 정신력 10 감소. <style="highlight">다음 턴에 공격 위력 증가 1을 얻음</style>
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Enhancement]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttackHead] Lose 10 SP. <style="highlight">Gain 1 [Enhancement] next turn</style>
   PL:
763. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttackTail] 정신력 10 회복. <style="highlight">다음 턴에 보호 1을 얻음</style>
   źródło: Skills_Ego.json :: dataList[id=2100111].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Gain 10 SP. <style="highlight">Gain 1 Protection next turn</style>
   PL:
764. [Pasywka E.G.O — nazwa] 불안정
   źródło: Passive_Ego.json :: dataList[id=2100111].name
   limit: do 40 znaków
   EN: Unstable
   PL: Niestabilność
765. [Pasywka E.G.O — opis] 한 스킬에서 공격 적중 시 이전에 판정한 코인과 다른 면의 코인 나오면 정신력 -5, 이번 턴에 피해량 증가 1을 얻음 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2100111].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If a Coin hits with a different side from the previous Coin of the same Skill, lose 5 SP and gain 1 [AttackDmgUp] this turn (3 times per turn)
   PL:
766. [Głos E.G.O [battle_awaken_21001_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21001_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Głos E.G.O [battle_awaken_21001_1] (E.G.O Activation)] 나의 손으로 잘라낼 수 있다면…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21001_1].dlg
   limit: do 120 znaków
   EN: If I can sever it by my own hands…
   PL: Gdybym mógł odciąć to własnymi rękami…

## E.G.O [21002] Impending Day (다가올날) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21002`

768. [Karta E.G.O — nazwa] 다가올날
   źródło: Egos.json :: dataList[id=21002].name
   limit: do 40 znaków
   EN: Impending Day
   PL: Nadchodzący Dzień
769. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21002].desc
   limit: do 120 znaków
   EN: Sinclair’s E.G.O Gear
   PL:
770. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 다가올날
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=1].name ; dataList[id=2100211].levelList[level=3].name ; dataList[id=2100211].levelList[level=4].name
   (powtórzenie elementu 768 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 종말달력
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=1].abName ; dataList[id=2100211].levelList[level=3].abName ; dataList[id=2100211].levelList[level=4].abName
   limit: do 40 znaków
   EN: Doomsday Calendar
   PL:
772. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 체력이 25%미만일 때 피해량 +10%
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s HP is below 25%, deal +10% damage
   PL:
773. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [EnemyKill] 아군 전체가 각자 최대 체력의 10%만큼 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Heal all allies for 10% of their Max HP
   PL:
774. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 대상의 체력이 25%미만일 때 피해량 +20%
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=3].desc
   limit: do 120 znaków
   EN: If target’s HP is below 25%, deal +20% damage
   PL:
775. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [EnemyKill] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] Gain 1 [Enhancement] next turn
   PL:
776. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [EnemyKill] 아군 전체가 각자 최대 체력의 15%만큼 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100211].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Heal all allies for 15% of their Max HP
   PL:
777. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 체력이 25%미만일 때 피해량 +40%
   źródło: Skills_Ego.json :: dataList[id=2100211].levelList[level=4].desc
   limit: do 120 znaków
   EN: If target’s HP is below 25%, +40% Damage
   PL:
778. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 다가올날
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=1].name ; dataList[id=2100221].levelList[level=3].name ; dataList[id=2100221].levelList[level=4].name
   (powtórzenie elementu 768 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
779. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 종말달력
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=1].abName ; dataList[id=2100221].levelList[level=3].abName ; dataList[id=2100221].levelList[level=4].abName
   (powtórzenie elementu 771 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 체력이 25%미만일 때 피해량 +15%
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly\nIf target’s HP is below 25%, +15% Damage
   PL:
781. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [EnemyKillFail] 다음 턴에 출혈 10 얻음
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100221].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKillFail], [Laceration]
   znaczenie tagów: [EnemyKillFail] = [적 처치 실패 시] / [Failed Kill]; [Laceration] = 출혈 / Bleed
   EN: [EnemyKillFail] Gain 10 [Laceration] next turn
   PL:
782. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 체력이 25%미만일 때 피해량 +25%
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly\nIf target’s HP is below 25%, +25% Damage
   PL:
783. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [EnemyKillFail] 다음 턴에 공격 위력 증가 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100221].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKillFail], [Enhancement]
   znaczenie tagów: [EnemyKillFail] = [적 처치 실패 시] / [Failed Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKillFail] Gain 3 [Enhancement] next turn
   PL:
784. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 체력이 25%미만일 때 피해량 +50%
   źródło: Skills_Ego.json :: dataList[id=2100221].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly\nIf target’s HP is below 25%, +50% Damage
   PL:
785. [Pasywka E.G.O — nazwa] 산제물 의식
   źródło: Passive_Ego.json :: dataList[id=2100211].name
   limit: do 40 znaków
   EN: Live Offering
   PL: Żywa ofiara
786. [Pasywka E.G.O — opis] 공격, 반격 스킬로 적 처치 시 처치한 스킬의 E.G.O 자원을 5개 획득
   źródło: Passive_Ego.json :: dataList[id=2100211].desc
   limit: do 140 znaków
   EN: After defeating an enemy with an attack or counter skill, gain 5 E.G.O resources of that skill’s Affinity.
   PL:
787. [Głos E.G.O [battle_awaken_21002_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21002_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
788. [Głos E.G.O [battle_awaken_21002_1] (E.G.O Activation)] 짓이겨 버리겠어…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21002_1].dlg
   limit: do 120 znaków
   EN: I’ll crush you…
   PL: Zmiażdżę cię…
789. [Głos E.G.O [battle_erosion_21002_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21002_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Głos E.G.O [battle_erosion_21002_1] (E.G.O Corrosion)] 또한, 산 제물이 되어라.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21002_1].dlg
   limit: do 120 znaków
   EN: You, too, will be a live offering.
   PL: I ty stań się żywą ofiarą.

## E.G.O [21003] Lifetime Stew (평생 스튜) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21003`

791. [Karta E.G.O — nazwa] 평생 스튜
   źródło: Egos.json :: dataList[id=21003].name
   limit: do 40 znaków
   EN: Lifetime Stew
   PL: Dożywotni Gulasz
792. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21003].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4,5) — nazwa] 평생 스튜
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].name ; dataList[id=2100311].levelList[level=3].name ; dataList[id=2100311].levelList[level=4].name ; dataList[id=2100311].levelList[level=5].name
   (powtórzenie elementu 791 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4,5) — źródło (Anomalia)] 바질리스프크
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].abName ; dataList[id=2100311].levelList[level=3].abName ; dataList[id=2100311].levelList[level=4].abName ; dataList[id=2100311].levelList[level=5].abName
   limit: do 40 znaków
   EN: Basilisoup
   PL:
795. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n대상이 아군인 경우, 피해량이 항상 0으로 고정
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].desc ; dataList[id=2100311].levelList[level=3].desc ; dataList[id=2100311].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the least HP\nIf target is an ally, this deals 0 damage
   PL:
796. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상이 아군인 경우, 자신의 최대 체력의 5% 만큼 대상의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target is an ally, heal them for 5% of user’s Max HP
   PL:
797. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] 화상 7 부여. 대상이 아군인 경우, 다음 턴에 신속 2 부여
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Combustion], [Agility]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste
   EN: [OnSucceedAttackTail] Inflict 7 [Combustion]; if target is an ally, give 2 [Agility] next turn
   PL:
798. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상이 아군인 경우, 자신의 최대 체력의 10% 만큼 대상의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100311].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target is an ally, heal them for 10% of user’s Max HP
   PL:
799. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] 화상 7 부여. 대상이 아군인 경우, 다음 턴에 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O 자원 획득량 +</color></link></u> 1, 신속 2 부여
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <sprite name="GainSinStockAdder">, <color=#f8c200>, <u>, <link="GainSinStockAdder">, </color>, </link>, </u>, [OnSucceedAttackTail], [Combustion], [Agility]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste
   EN: [OnSucceedAttackTail] Inflict 7 [Combustion]; if target is an ally, give 2 [Agility] and 1 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O Resource Amp</color></link></u> next turn
   PL:
800. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — opis] [CantIdentify]\n현재 체력이 가장 낮은 대상 공격\n<style="highlight">스킬 사용 시 필요한 탐식 E.G.O 자원이 0으로 변경됨\n대상이 아군인 경우, 피해량이 항상 0으로 고정되고 수비 스킬을 발동하지 않음 (합 가능 수비 포함)\n[DefeatDuel] 기본 위력 -8\n[EndSkill] 이 스킬이 아군에게 적중했으면, 자신의 정신력을 이 스킬의 타겟으로 지정된 아군의 수만큼 회복\n[EndSkill] 자신의 최대 체력의 (5 x 이 스킬의 타겟으로 지정된 아군 수)% 만큼 자신의 체력 회복 (최소 5%, 최대 20%)\n[EndSkill] 다음 턴에 [GainSinStockAdder] 1, [Agility] 2 얻음</style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DefeatDuel], [EndSkill], [GainSinStockAdder], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets the unit with the least HP\n<style="highlight">Required Gluttony E.G.O resource to use this Skill is reduced to 0\nIf target is an ally, this Skill deals 0 damage and does not trigger Defense Skills (including Clashable Defense Skills)\n[DefeatDuel] Base Power -8\n[EndSkill] If this Skill hit an ally, this unit heals SP equal to the number of allies targeted by this Skill\n[EndSkill] Heal this unit for (5 x number of allies targeted by this Skill)% Max HP (min 5%, max 20%)\n[EndSkill] Gain 1 [GainSinStockAdder] and 2 [Agility] next turn</style>
   PL:
801. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[SuperCoin]</style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 대상이 아군인 경우,</style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] If target is an ally,</style>
   PL:
803. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 3 — opis] <style="highlight">- 자신의 최대 체력의 (5 x 이 스킬의 타겟으로 지정된 아군 수)%만큼 대상의 체력 회복 (최대 20%)</style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">- Heal target for (5 x number of allies targeted by this Skill)% of user's Max HP (max 20%)</style>
   PL:
804. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 4 — opis] <style="highlight">- 다음 턴에 [GainSinStockAdder] 1, [Agility] 2 부여</style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [GainSinStockAdder], [Agility]
   znaczenie tagów: [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp; [Agility] = 신속 / Haste
   EN: <style="highlight">- Apply 1 [GainSinStockAdder] and 2 [Agility] next turn</style>
   PL:
805. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 5 — opis] [OnSucceedAttackTail] [Combustion] 7 부여<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=5].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Combustion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackTail] Inflict 7 [Combustion]<style="highlight"></style>
   PL:
806. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4,5) — nazwa] 평생 스튜
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=1].name ; dataList[id=2100321].levelList[level=3].name ; dataList[id=2100321].levelList[level=4].name ; dataList[id=2100321].levelList[level=5].name
   (powtórzenie elementu 791 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4,5) — źródło (Anomalia)] 바질리스프크
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=1].abName ; dataList[id=2100321].levelList[level=3].abName ; dataList[id=2100321].levelList[level=4].abName ; dataList[id=2100321].levelList[level=5].abName
   (powtórzenie elementu 794 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n\n[BeforeAttack] 무작위 E.G.O 자원을 3개 소모하여 피해량 10% 증가
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets the unit with the least HP\n\n[BeforeAttack] Spend 3 random E.G.O resources to boost damage by 10%
   PL:
809. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL:
810. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n\n[BeforeAttack] 무작위 E.G.O 자원을 3개 소모하여 피해량 20% 증가
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets the unit with the least HP\n\n[BeforeAttack] Spend 3 random E.G.O resources to boost damage by 20%
   PL:
811. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n\n[BeforeAttack] 무작위 E.G.O 자원을 3개 소모하여 피해량 30% 증가
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets the unit with the least HP\n\n[BeforeAttack] Spend 3 random E.G.O resources to boost damage by 30%
   PL:
812. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — opis] [CantIdentify]\n현재 체력이 가장 낮은 대상 공격\n<style="highlight">스킬 사용 시 필요한 탐식 E.G.O 자원이 0으로 변경됨\n[DefeatDuel] 기본 위력 -12\n[BeforeAttack] 모든 공격 대상의 [Combustion] 위력 합 4당 피해량 +15% (최대 60%)\n[BeforeAttack] 가장 많은 E.G.O 자원을 최대 3개 소모하여, 소모한 자원 1당 피해량 +10% (최대 30%)</style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DefeatDuel], [BeforeAttack], [Combustion]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: [CantIdentify]\nTargets the unit with the least HP\n<style="highlight">Required Gluttony E.G.O resource to use this Skill is reduced to 0\n[DefeatDuel] Base Power -12\n[BeforeAttack] Deal +15% damage for every 4 ([Combustion] Potency on all targets) (max 60%)\n[BeforeAttack] Consume up to 3 of the most-owned E.G.O resource, and deal +10% damage for every 1 of the said E.G.O resource consumed (max 30%)</style>
   PL:
813. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[SuperCoin]</style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Combustion] 2 부여</style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [Combustion]</style>
   PL:
815. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count<style="highlight"></style>
   PL:
816. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 4 — opis] <style="highlight">[UnBrokenCoinOnSucceedAttack] 스킬 효과로 E.G.O 자원을 소모했을 경우, 이 코인 최종 피해량의 50% 만큼 색욕 피해</style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].coinlist[#0].coindescs[#3].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: <style="highlight">[UnBrokenCoinOnSucceedAttack] If E.G.O resource was spent due to this Skill's effect, deal Lust damage equal to 50% of this Coin's final damage</style>
   PL:
817. [Pasywka E.G.O — nazwa] 스튜 분출
   źródło: Passive_Ego.json :: dataList[id=2100311].name
   limit: do 40 znaków
   EN: Stew Spewage
   PL: Wytrysk gulaszu
818. [Pasywka E.G.O — opis] 뒷면 적중 시 대상이 적인 경우, 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2100311].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On Tails Hit, inflict 1 [Combustion] if target is an enemy
   PL:
819. [Pasywka E.G.O — nazwa] 스튜 분출
   źródło: Passive_Ego.json :: dataList[id=2100312].name
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Pasywka E.G.O — opis] 뒷면 적중 시 대상이 적인 경우, [Combustion] 1 부여\n\n<style="highlight">적에게 [Combustion] 위력 또는 횟수를 부여하는 기본 공격 스킬 사용 시\n\n- 더하기 코인 스킬이면\n· 정신력이 40 미만이면, 정신력 4 회복\n· 정신력이 40 이상이면, 피해량 +10%\n\n- 빼기 코인 스킬이면\n· 정신력이 -25 초과면, 정신력 4 감소 (이 효과로 정신력이 -40미만으로 내려가지 않음)\n· 정신력이 -25 이하면, 피해량 +10%</style>
   źródło: Passive_Ego.json :: dataList[id=2100312].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On Tails Hit, inflict 1 [Combustion] if target is an enemy\n\n<style="highlight">When using Base Attack Skills that inflict [Combustion] Potency or Count against enemies,\n\n- For Plus Coin Skills:\n· At lower than 40 SP, heal 4 SP\n· At 40 or higher SP, deal +10% damage\n\n- For Minus Coin Skills:\n· At higher than -25 SP, lose 4 SP (this effect cannot reduce this unit's SP below -40)\n· At -25 or lower SP, deal +10% damage</style>
   PL:
821. [Pasywka E.G.O — podsumowanie] 뒷면 적중시 [Combustion] 부여, 정신력 회복 및 감소 또는 <noparse>피해량 증가</noparse>
   źródło: Passive_Ego.json :: dataList[id=2100312].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: On Tails Hit, inflict [Combustion] on target. Heal or lose SP on self; or deal more damage
   PL:
822. [Głos E.G.O [battle_awaken_21003_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21003_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Głos E.G.O [battle_awaken_21003_1] (E.G.O Activation)] 이것이 구, 궁극의…! 웃, 우아악…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21003_1].dlg
   limit: do 120 znaków
   EN: This is the u-ultimate…! Whoa, uaaahh…
   PL: Oto o-ostateczny…! Uch, uaaa…
824. [Głos E.G.O [battle_erosion_21003_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21003_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Głos E.G.O [battle_erosion_21003_1] (E.G.O Corrosion)] 후우… 소화… 끝…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21003_1].dlg
   limit: do 120 znaków
   EN: Phew… All… churned up…
   PL: Uff… trawienie… zakończone…

## E.G.O [21004] Lantern (초롱) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21004`

826. [Karta E.G.O — nazwa] 초롱
   źródło: Egos.json :: dataList[id=21004].name
   limit: do 40 znaków
   EN: Lantern
   PL: Latarnia
827. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21004].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
828. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 초롱
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=1].name ; dataList[id=2100411].levelList[level=3].name ; dataList[id=2100411].levelList[level=4].name
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 요정초롱
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=1].abName ; dataList[id=2100411].levelList[level=3].abName ; dataList[id=2100411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Faelantern
   PL:
830. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL:
831. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 10%만큼 회복.
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 2 allies with the lowest HP Percentages by 10% of Max HP.
   PL:
832. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 체력이 50%미만이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 50%- HP, Atk Weight +1
   PL:
833. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 12%만큼 회복.
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 2 allies with the lowest HP by 12% of Max HP.
   PL:
834. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신의 체력이 50%미만이면, 공격 가중치 +2
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 50%- HP, Atk Weight +2
   PL:
835. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL:
836. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 15%만큼 회복.
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 2 allies with the lowest HP by 15% of Max HP.
   PL:
837. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 초롱
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=1].name ; dataList[id=2100421].levelList[level=3].name ; dataList[id=2100421].levelList[level=4].name
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 요정초롱
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=1].abName ; dataList[id=2100421].levelList[level=3].abName ; dataList[id=2100421].levelList[level=4].abName
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify] \nTarget the unit with the most HP
   PL:
840. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 파열 횟수 2 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Burst]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackTail] Inflict +2 [Burst] Count
   PL:
841. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 체력을 피해량의 30%만큼 회복
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal self by 30% of damage dealt
   PL:
842. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격\n[BeforeAttack] 자신의 체력이 50% 미만이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTarget the unit with the most HP\n[BeforeAttack] At 50%- HP, Atk Weight +1
   PL:
843. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 파열 횟수 3 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Burst]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackTail] Inflict +3 [Burst] Count
   PL:
844. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 3 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 3 [DefenseDown]
   PL:
845. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 체력을 피해량의 50%만큼 회복
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2100421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal self by 50% of damage dealt
   PL:
846. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격\n[BeforeAttack] 자신의 체력이 50% 미만이면, 공격 가중치 +2
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTarget the unit with the most HP\n[BeforeAttack] At 50%- HP, Atk Weight +2
   PL:
847. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL:
848. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 5 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 5 [DefenseDown]
   PL:
849. [Pasywka E.G.O — nazwa] 미끼 요정
   źródło: Passive_Ego.json :: dataList[id=2100411].name
   limit: do 40 znaków
   EN: Fairy Lure
   PL: Wróżkowa przynęta
850. [Pasywka E.G.O — opis] 전투 시작 시 자신을 메인 타겟으로 공격하는 대상을 처치하면, 자신의 체력을 최대 체력의 (3 + (탐식 완전 공명 수))% 만큼 회복
   źródło: Passive_Ego.json :: dataList[id=2100411].desc
   limit: do 140 znaków
   EN: After defeating an enemy that main-targets this unit at Combat Start, heal (3 + (Gluttony A-Reson.))% HP
   PL:
851. [Głos E.G.O [battle_awaken_21004_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21004_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Głos E.G.O [battle_awaken_21004_1] (E.G.O Activation)] 나무와 함께… 베어 넘겨 드리죠.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21004_1].dlg
   limit: do 120 znaków
   EN: I'll chop you down... along with the trees.
   PL: Zetnę pana… razem z drzewami.
853. [Głos E.G.O [battle_erosion_21004_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21004_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Głos E.G.O [battle_erosion_21004_1] (E.G.O Corrosion)] 숲에 발을 들일 때는… 조심했어야죠!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21004_1].dlg
   limit: do 120 znaków
   EN: Should've watched your steps in the woods...!
   PL: Wchodząc do lasu… trzeba było uważać!

## E.G.O [21005] 9:2 (9장 2절) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21005`

855. [Karta E.G.O — nazwa] 9장 2절
   źródło: Egos.json :: dataList[id=21005].name
   limit: do 40 znaków
   EN: 9:2
   PL: 9:2
856. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21005].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 9장 2절
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].name ; dataList[id=2100511].levelList[level=3].name ; dataList[id=2100511].levelList[level=4].name
   (powtórzenie elementu 855 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 살갗 예언자
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].abName ; dataList[id=2100511].levelList[level=3].abName ; dataList[id=2100511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Skin Prophet
   PL:
859. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Combustion]이 없으면 화상 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has no [Combustion], inflict 4 Burn
   PL:
860. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2100511].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Burn
   PL:
861. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (색욕 공명 수)가 4 이상이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 4+ (Lust Reson.), Atk Weight +1
   PL:
862. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (색욕 공명 수)가 4 이상이면, 공격 가중치 +1\n[BeforeAttack] (최대 색욕 완전 공명 수)가 4 이상이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 4+ (Lust Reson.), Atk Weight +1\n[BeforeAttack] At 4+ (Highest Lust A-Reson.), additional Atk Weight +1
   PL:
863. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 대상의 [Combustion]이 10 이상이면 다음 턴에 공격 위력 감소 1, 수비 위력 감소 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Combustion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackTail] If target has 10+ [Combustion], inflict 1 Attack Power Down and 1 Defense Power Down next turn
   PL:
864. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 9장 2절
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].name ; dataList[id=2100521].levelList[level=3].name ; dataList[id=2100521].levelList[level=4].name
   (powtórzenie elementu 855 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 살갗 예언자
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].abName ; dataList[id=2100521].levelList[level=3].abName ; dataList[id=2100521].levelList[level=4].abName
   (powtórzenie elementu 858 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
866. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
867. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Combustion]이 없으면 화상 6 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has no [Combustion], inflict 6 Burn
   PL:
868. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2100521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 860 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (색욕 공명 수)가 4 이상이면 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ (Lust Reson.), Atk Weight +1
   PL:
870. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 대상의 [Combustion]이 10 이상이면 다음 턴에 색욕 취약 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Combustion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackTail] If target has 10+ [Combustion], inflict 1 Lust Fragility next turn
   PL:
871. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (색욕 공명 수)가 4 이상이면, 공격 가중치 +1\n[BeforeAttack] (최대 색욕 완전 공명 수)가 4 이상이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ (Lust Reson.), Atk Weight +1\n[BeforeAttack] At 4+ (Highest Lust A-Reson), additional Atk Weight +1
   PL:
872. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 대상의 [Combustion]이 10 이상이면 다음 턴에 색욕 취약 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Combustion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackTail] If target has 10+ [Combustion], inflict 2 Lust Fragility next turn
   PL:
873. [Pasywka E.G.O — nazwa] 파멸의 예언
   źródło: Passive_Ego.json :: dataList[id=2100511].name
   limit: do 40 znaków
   EN: Prophecy of Ruin
   PL: Proroctwo zguby
874. [Pasywka E.G.O — opis] 색욕 속성 스킬의 앞면 적중 시 자신과 대상에게 정신력 피해 4를 입힘.\n(정신력이 없는 대상에게는 정신력 피해가 적용되지 않음)\n색욕 속성 스킬로 처치 시 색욕 E.G.O 자원을 5개 획득
   źródło: Passive_Ego.json :: dataList[id=2100511].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Heads Hit with a Lust affinity Skill, lower this unit and the target's SP by 4.\n(Does not work against targets that are Non-SP Units)\nGain 5 Lust E.G.O resources On Kill with a Lust affinity Skill
   PL:
875. [Głos E.G.O [battle_awaken_21005_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21005_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Głos E.G.O [battle_awaken_21005_1] (E.G.O Activation)] 여기에는 네 약한 부분도 쓰여있지… 자, 여기!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21005_1].dlg
   limit: do 120 znaków
   EN: Your weakness is written... Right here!
   PL: Tu jest też zapisana twoja słabość… O, tutaj!
877. [Głos E.G.O [battle_erosion_21005_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21005_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
878. [Głos E.G.O [battle_erosion_21005_1] (E.G.O Corrosion)] 파멸, 멸망, 파멸…! @#()*!%&#@&(!*)
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21005_1].dlg
   limit: do 120 znaków
   EN: Ruin, devastation, ruin...! @#()*!%&#@&(!*)
   PL: Zguba, zagłada, zguba…! @#()*!%&#@&(!*)

## E.G.O [21006] Cavernous Wailing (낮은울음) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21006`

879. [Karta E.G.O — nazwa] 낮은울음
   źródło: Egos.json :: dataList[id=21006].name
   limit: do 40 znaków
   EN: Cavernous Wailing
   PL: Głuche Zawodzenie
880. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21006].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
881. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 낮은울음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].name ; dataList[id=2100611].levelList[level=3].name ; dataList[id=2100611].levelList[level=4].name
   (powtórzenie elementu 879 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 울음 두꺼비
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].abName ; dataList[id=2100611].levelList[level=3].abName ; dataList[id=2100611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Blubbering Toad
   PL:
883. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 4+ highest Reson., Atk Weight +1
   PL:
884. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndSkill] 자신과 현재 체력이 가장 적은 아군 1명에게 자신의 최대 체력 10%만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Apply 10% of this unit's max HP as Shield to self and 1 other ally with the least current HP, and apply 2 [ShieldManagerCryingToad] as well
   PL:
885. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] - 최대 공명 수가 4 이상이면, 부여 대상 수 +1
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: - At 4+ highest Reson., apply it to 1 more ally
   PL:
886. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] - 대상에게 이미 [ShieldManagerCryingToad]이 있으면, [ShieldManagerCryingToad] 수치를 2로 변경
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - If the affected unit already has [ShieldManagerCryingToad], change the [ShieldManagerCryingToad] value to 2
   PL:
887. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 4 — opis] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'apply 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.
   PL:
888. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[BeforeAttack] (최대 공명 수-2)만큼 공격 가중치 증가 (최대 2)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: <style="highlight">[BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 2)</style>
   PL:
889. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [EndSkill] 자신과 현재 체력이 가장 적은 아군 <style="highlight">1+(최대 공명 수-2)</style>명에게 자신의 최대 체력 <style="highlight">14%</style>만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여 <style="highlight">(자신 제외 최대 부여 대상 수: 3)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Apply <style="highlight">14%</style> of this unit's max HP as Shield to self and <style="highlight">(1 + (highest Reson. - 2))</style> allies with the least current HP, and apply 2 [ShieldManagerCryingToad] as well\n<style="highlight">(max # of other allies that gain [ShieldManagerCryingToad]: 3)</style>
   PL:
890. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] - 대상에게 이미 [ShieldManagerCryingToad]이 있으면, [ShieldManagerCryingToad] 수치를 2로 변경<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - If the affected unit already has [ShieldManagerCryingToad], change the [ShieldManagerCryingToad] value to 2<style="highlight"></style>
   PL:
891. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2100611].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'apply 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.<style="highlight"></style>
   PL:
892. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (최대 공명 수-2)만큼 공격 가중치 증가 (최대 2)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 2)<style="highlight"></style>
   PL:
893. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndSkill] 자신과 현재 체력이 가장 적은 아군 1+(최대 공명 수-2)명에게 자신의 최대 체력 <style="highlight">20%</style>만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여 (자신 제외 최대 부여 대상 수: 3)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Apply <style="highlight">20%</style> of this unit's max HP as Shield to self and (1 + (highest Reson. - 2)) allies with the least current HP, and apply 2 [ShieldManagerCryingToad] as well\n(max # of other allies that gain [ShieldManagerCryingToad]: 3)
   PL:
894. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 낮은울음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].name ; dataList[id=2100621].levelList[level=3].name ; dataList[id=2100621].levelList[level=4].name
   (powtórzenie elementu 879 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
895. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 울음 두꺼비
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].abName ; dataList[id=2100621].levelList[level=3].abName ; dataList[id=2100621].levelList[level=4].abName
   (powtórzenie elementu 882 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1\n[BeforeAttack] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Aggro]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Aggro] = 도발치 / Aggro
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ highest Reson., Atk Weight +1\n[BeforeAttack] Gain +5 [Aggro] to this Skill Slot next turn
   PL:
897. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Sinking] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL:
898. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndSkill] 자신에게 자신의 최대 체력 (15+최대 공명 수x2.5)% 만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여. (최대 25%)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Gain (15 + 2.5(highest Reson.))% of this unit's max HP as Shield to self and gain 2 [ShieldManagerCryingToad]. (max 25%)
   PL:
899. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] - 자신에게 이미 [ShieldManagerCryingToad]이 있으면, [ShieldManagerCryingToad] 수치를 2로 변경
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - If this unit already has [ShieldManagerCryingToad], change the [ShieldManagerCryingToad] value to 2
   PL:
900. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 4 — opis] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'gain 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.
   PL:
901. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">[BeforeAttack] (최대 공명 수-2)만큼 공격 가중치 증가 (최대 2)</style>\n[BeforeAttack] 다음 턴에 이 스킬 슬롯의 <style="highlight">[Aggro] 10</style> 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=3].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Aggro]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Aggro] = 도발치 / Aggro
   EN: [CantIdentify]\nTargets Randomly\n<style="highlight">[BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 2)</style>\n[BeforeAttack] Gain <style="highlight">+10 [Aggro]</style> to this Skill Slot next turn
   PL:
902. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]<style="highlight"></style>
   PL:
903. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EndSkill] 자신에게 자신의 최대 체력 (<style="highlight">18</style>+최대 공명 수x<style="highlight">3</style>)% 만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여. (최대 <style="highlight">30%</style>)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Gain (<style="highlight">18</style> + <style="highlight">3</style>(highest Reson.))% of this unit's max HP as Shield to self and gain 2 [ShieldManagerCryingToad]. (max <style="highlight">30%</style>)
   PL:
904. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] - 자신에게 이미 [ShieldManagerCryingToad]이 있으면, [ShieldManagerCryingToad] 수치를 2로 변경<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ShieldManagerCryingToad]
   znaczenie tagów: [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: - If this unit already has [ShieldManagerCryingToad], change the [ShieldManagerCryingToad] value to 2<style="highlight"></style>
   PL:
905. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 891 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 공명 수-2)만큼 공격 가중치 증가 (최대 2)\n[BeforeAttack] 다음 턴에 이 스킬 슬롯의 [Aggro] 10 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Aggro]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Aggro] = 도발치 / Aggro
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 2)\n[BeforeAttack] Gain +10 [Aggro] to this Skill Slot next turn<style="highlight"></style>
   PL:
907. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Sinking] 2, <style="highlight">[Sinking] 횟수 3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and <style="highlight">+3 [Sinking] Count</style>
   PL:
908. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 자신에게 자신의 최대 체력 (<style="highlight">20</style>+최대 공명 수x<style="highlight">5</style>)% 만큼 보호막을 부여하고, [ShieldManagerCryingToad] 2 부여. (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [ShieldManagerCryingToad]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: [EndSkill] Gain (<style="highlight">20</style> + <style="highlight">5</style>(highest Reson.))% of this unit's max HP as Shield to self and gain 2 [ShieldManagerCryingToad]. (max <style="highlight">40%</style>)
   PL:
909. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 5 — opis] <style="highlight">- 우울 공명이 4 이상이면, 자신에게 자신의 최대 체력 10%만큼 보호막 추가 부여</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">- At 4+ Gloom Reson., gain additional Shield equal to 10% of this unit's max HP</style>
   PL:
910. [Pasywka E.G.O — nazwa] 눈물막
   źródło: Passive_Ego.json :: dataList[id=2100611].name
   limit: do 40 znaków
   EN: Tear Film
   PL: Film łzowy
911. [Pasywka E.G.O — opis] 턴 시작 시 자신에게 보호막이 적용 중일 때, [Protection] 1 얻음\n자신에게 [ShieldManagerCryingToad]이 적용 중일 때, [Protection] 1 추가로 얻음
   źródło: Passive_Ego.json :: dataList[id=2100611].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [ShieldManagerCryingToad]
   znaczenie tagów: [Protection] = 보호 / Protection; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: Turn Start: If this unit has Shield, gain 1 [Protection]\nIf this unit is under [ShieldManagerCryingToad]'s effect, gain 1 additional [Protection]
   PL:
912. [Pasywka E.G.O — podsumowanie] 보호막 적용 중일 때, [Protection] 1 얻음\n[ShieldManagerCryingToad] 적용 중일 때, [Protection] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=2100611].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [ShieldManagerCryingToad]
   znaczenie tagów: [Protection] = 보호 / Protection; [ShieldManagerCryingToad] = 울음 방울 / Blubberbubble
   EN: If this unit has Shield, gain 1 [Protection]\nIf [ShieldManagerCryingToad] is active, gain 1 [Protection]
   PL:
913. [Głos E.G.O [battle_awaken_21006_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21006_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Głos E.G.O [battle_awaken_21006_1] (E.G.O Activation)] 모든 슬픔과 눈물을 그러모아, 대신 울어드릴 수 있다면…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21006_1].dlg
   limit: do 120 znaków
   EN: If only I could gather all the sorrow, all the tears together, and cry in their stead...
   PL: Gdybym mógł zebrać cały smutek i wszystkie łzy, i wypłakać je za nich…
915. [Głos E.G.O [battle_erosion_21006_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21006_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## E.G.O [21007] Hex Nail (저주못) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21007`

916. [Karta E.G.O — nazwa] 저주못
   źródło: Egos.json :: dataList[id=21007].name
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21007].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 저주못
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].name ; dataList[id=2100711].levelList[level=3].name ; dataList[id=2100711].levelList[level=4].name
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 아파하는 테디
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].abName ; dataList[id=2100711].levelList[level=3].abName ; dataList[id=2100711].levelList[level=4].abName
   (powtórzenie elementu 601 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 대상에게 [Curse]가 있다면 즉시 해당 효과를 2번 발동시키고 [Curse] 2 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Curse]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Curse] = 저주 / Curse
   EN: [EndSkill] If target has [Curse], immediately activate it twice and reduce it by 2
   PL:
921. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 2 [Laceration]
   PL:
922. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여\n- [Curse]와 [NailPersonality]을 제외한 대상의 부정적 효과 3개당 [Curse] 1 추가로 부여 (최대 2)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Curse], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 2 [Curse]\n- Inflict 1 additional [Curse] for every 3 negative effect on target that aren't [Curse] or [NailPersonality] (max 2)
   PL:
923. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 2 [NailPersonality]
   PL:
924. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[BeforeAttack] 이 스킬을 포함하여 질투 공명이 4 이상이면 공격 가중치 +1</style>\n[EndSkill] 대상에게 [Curse]가 있다면 즉시 해당 효과를 2번 발동시키고 [Curse] 2 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=3].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill], [Curse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Curse] = 저주 / Curse
   EN: <style="highlight">[BeforeAttack] At 4+ Envy Reson. including this Skill, Atk Weight +1</style>\n[EndSkill] If target has [Curse], immediately activate it twice and reduce it by 2
   PL:
925. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 2 [Laceration]<style="highlight"></style>
   PL:
926. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여\n- [Curse]와 [NailPersonality]을 제외한 대상의 부정적 효과 3개당 [Curse] 1 추가로 부여 (최대 2)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Curse], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 2 [Curse]\n- Inflict 1 additional [Curse] for every 3 negative effect on target that aren't [Curse] or [NailPersonality] (max 2)<style="highlight"></style>
   PL:
927. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [NailPersonality]
   PL:
928. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttackHead] 다음 턴에 [Binding] 2 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttackHead] Inflict 2 [Binding] next turn (once per turn)</style>
   PL:
929. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] <style="highlight">[BeforeAttack] 이 스킬을 포함하여 공명 수 3당 공격 가중치 +1 (최대 2)</style>\n[EndSkill] 대상에게 [Curse]가 있다면 즉시 해당 효과를 2번 발동시키고 [Curse] 2 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill], [Curse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Curse] = 저주 / Curse
   EN: <style="highlight">[BeforeAttack] For every 3 Envy Reson. including this Skill, Atk Weight +1 (max 2)</style>\n[EndSkill] If target has [Curse], immediately activate it twice and reduce it by 2
   PL:
930. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 2 부여\n- [Curse]와 [NailPersonality]을 제외한 대상의 부정적 효과 <style="highlight">2</style>개당 [Curse] 1 추가로 부여 (최대 2)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Curse], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 2 [Curse]\n- Inflict 1 additional [Curse] for every <style="highlight">2</style> negative effect on target that aren't [Curse] or [NailPersonality] (max 2)
   PL:
931. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 3 [NailPersonality]<style="highlight"></style>
   PL:
932. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 대상의 [Curse]가 4 이상이면, [ParryingResultDown] 1 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse], [ParryingResultDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: <style="highlight">[OnSucceedAttack] At 4+ [Curse], inflict 1 [ParryingResultDown] (once per turn)</style>
   PL:
933. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 4 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 2 부여 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100711].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 2 [Binding] next turn (once per turn)<style="highlight"></style>
   PL:
934. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 저주못
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].name ; dataList[id=2100721].levelList[level=3].name ; dataList[id=2100721].levelList[level=4].name
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 아파하는 테디
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].abName ; dataList[id=2100721].levelList[level=3].abName ; dataList[id=2100721].levelList[level=4].abName
   (powtórzenie elementu 601 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 대상에게 [Curse]가 있다면 즉시 해당 효과를 2번 발동시키고 [Curse] 2 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Curse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Curse] = 저주 / Curse
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] If target has [Curse], immediately activate it twice and reduce it by 2
   PL:
937. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict 2 [Laceration]
   PL:
938. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 4 [Curse]
   PL:
939. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 대상에게 [Curse]가 있다면 즉시 해당 효과를 2번 발동시키고 [Curse] 2 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=3].desc ; dataList[id=2100721].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [EndSkill], [Curse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Curse] = 저주 / Curse
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] If target has [Curse], immediately activate it twice and reduce it by 2<style="highlight"></style>
   PL:
941. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict <style="highlight">3</style> [Laceration]
   PL:
942. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Curse] 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2100721].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 4 [Curse]<style="highlight"></style>
   PL:
943. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 927 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttackTail] 다음 턴에 [Binding] 2 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Binding]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttackTail] Inflict 2 [Binding] next turn (once per turn)</style>
   PL:
945. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] [Laceration] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Laceration]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackTail] Inflict 3 [Laceration]<style="highlight"></style>
   PL:
946. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 931 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 이 스킬을 포함하여 질투 공명이 4 이상이면, [ParryingResultDown] 1 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ParryingResultDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: <style="highlight">[OnSucceedAttack] At 4+ Envy Reson. including this Skill, inflict 1 [ParryingResultDown] (once per turn)</style>
   PL:
948. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 4 — opis] [OnSucceedAttackTail] 다음 턴에 [Binding] 2 부여 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [Binding]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackTail] Inflict 2 [Binding] next turn (once per turn)<style="highlight"></style>
   PL:
949. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 5 — opis] <style="highlight">[OnSucceedAttackTail] 다음 턴에 [DefenseDown] 2 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100721].levelList[level=4].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: <style="highlight">[OnSucceedAttackTail] Inflict 2 [DefenseDown] next turn (once per turn)</style>
   PL:
950. [Pasywka E.G.O — nazwa] 눌어붙은 가죽
   źródło: Passive_Ego.json :: dataList[id=2100711].name
   limit: do 40 znaków
   EN: Grimy Hide
   PL: Przywarta skóra
951. [Pasywka E.G.O — opis] 전투 시작 시 자신에게 부정적인 효과가 부여되어 있으면 [ParryingResultUp] 1, [Endurance] 1 얻음\n- 자신에게 부여된 부정적 효과 3개당 [Protection] 1 얻음 (최대 2)
   źródło: Passive_Ego.json :: dataList[id=2100711].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [ParryingResultUp], [Endurance], [Protection]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Endurance] = 수비 위력 증가 / Defense Power Up; [Protection] = 보호 / Protection
   EN: Combat Start: if this unit has a negative effect, gain 1 [ParryingResultUp] and 1 [Endurance]\n- Gain 1 [Protection] for every 3 negative effect on self (max 2)
   PL:
952. [Głos E.G.O [battle_awaken_21007_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21007_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
953. [Głos E.G.O [battle_awaken_21007_1] (E.G.O Activation)] 당신도 꽂혀보세요. 누군가에게 저주받는 기분이 어떤 것인지…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21007_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Why don't you try impaling yourself with it, then.\nFeel what it's like to have someone curse you...
   PL: Niech pan też da się przebić.\nI poczuje, jak to jest, gdy ktoś rzuca na pana klątwę…
954. [Głos E.G.O [battle_erosion_21007_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21007_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Głos E.G.O [battle_erosion_21007_1] (E.G.O Corrosion)] 찢었으니! 이제 꿰메야지! 히히… 이리와!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21007_1].dlg
   limit: do 120 znaków
   EN: Now that you're torn, I'll sew you up! Heheh... Get over here!
   PL: Rozdarłem! To teraz trzeba zszyć! Hi, hi… Chodź tu!

## E.G.O [21008] Tears of the Tarnished Blood [汚血泣淚] (오혈읍루 [汚血泣淚]) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21008`

956. [Karta E.G.O — nazwa] 오혈읍루 [汚血泣淚]
   źródło: Egos.json :: dataList[id=21008].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi
957. [Karta E.G.O — opis] 싱클레어의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21008].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].name ; dataList[id=2100811].levelList[level=3].name ; dataList[id=2100811].levelList[level=4].name
   limit: do 40 znaków
   EN: Tears of the Tarnished Blood
   PL: Łzy Skażonej Krwi
959. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].abName ; dataList[id=2100811].levelList[level=3].abName ; dataList[id=2100811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Yinglong
   PL:
960. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [YesdragonNodie], [BeforeAttack], [YesdragonSelf], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
961. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL:
962. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
963. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [YesdragonSelf]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: [OnSucceedAttack] If this unit has 30% or less HP, or is at 20 [YesdragonSelf] Stack, Reuse this Coin (once per Skill)
   PL:
964. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Consume all HP on self to deal +20% damage with this Coin (once per Turn)
   PL:
965. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">자신의 [YesdragonSelf]이 6 이상이면, 코인 위력 +1</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [YesdragonSelf], [StartBattle], [YesdragonNodie], [BeforeAttack], [EndSkill]
   znaczenie tagów: [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">At 6+ [YesdragonSelf], Coin Power +1</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
966. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL:
967. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Burst]
   PL:
968. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [YesdragonSelf]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: [OnSucceedAttack] If this unit has 30% or less HP, or is at 20 [YesdragonSelf] Stack, Reuse this Coin (once per Skill)<style="highlight"></style>
   PL:
969. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Consume all HP on self to deal +20% damage with this Coin (once per Turn)<style="highlight"></style>
   PL:
970. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] <style="highlight">자신의 [YesdragonSelf] 6 당 코인 위력 +1 (최대 3)</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [YesdragonSelf], [StartBattle], [YesdragonNodie], [BeforeAttack], [EndSkill]
   znaczenie tagów: [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">Coin Power +1 for every 6 [YesdragonSelf] on self (max 3)</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL:
971. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">자신의 잃은 체력 2%당 피해량 +1% (최대 40%)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight"> Deal +1% damage for every 2% missing HP on self (max 40%)</style>
   PL:
972. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]<style="highlight"></style>
   PL:
973. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 968 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 오혈읍루
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].name ; dataList[id=2100821].levelList[level=3].name ; dataList[id=2100821].levelList[level=4].name
   (powtórzenie elementu 958 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].abName ; dataList[id=2100821].levelList[level=3].abName ; dataList[id=2100821].levelList[level=4].abName
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [StartBattle], [YesdragonNodie], [BeforeAttack], [YesdragonSelf]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: [CantIdentify]\nTargets randomly\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL:
978. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 961 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 963 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 964 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [YesdragonSelf]이 10 이상이면, 기본 위력 +1</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [YesdragonSelf], [StartBattle], [YesdragonNodie], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">At 10+ [YesdragonSelf], Base Power +1</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL:
983. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 966 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 967 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 968 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [YesdragonSelf] 10 당 기본 위력 +1 (최대 2)</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [YesdragonSelf], [StartBattle], [YesdragonNodie], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [YesdragonSelf] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [StartBattle] = [전투 시작시] / [Combat Start]; [YesdragonNodie] = 불허[不許] / Denial [不許]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Base Power +1 for every 10 [YesdragonSelf] on self (max 2)</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL:
988. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 972 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">자신의 잃은 체력 2%당 피해량 +1% (최대 40%)</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 현재 체력이 최대 체력의 30% 미만이거나, [YesdragonSelf] 수치가 20이면 이 코인 재사용 (스킬 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 968 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 자신의 모든 체력을 소모하여 이 코인의 피해량 +20% (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
992. [Pasywka E.G.O — nazwa] 읍루
   źródło: Passive_Ego.json :: dataList[id=2100811].name
   limit: do 40 znaków
   EN: Crying Tears
   PL: Płacz łzami
993. [Pasywka E.G.O — opis] - 턴 종료시, 이번 턴에 자신이 부정적인 효과를 보유했거나 자신의 체력이나 정신력이 감소했으면 정신력 5 회복.\n- 아군이나 자신이 사망한 경우 다음 턴에 모든 적에게 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: Passive_Ego.json :: dataList[id=2100811].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: - Turn End: If this unit had a negative effect or lost its HP or SP, heal 5 SP.\n- If this unit or an ally is defeated, inflict 1 [Vulnerable] to all enemies next turn (once per turn)
   PL:
994. [Głos E.G.O [battle_awaken_21008_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21008_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
995. [Głos E.G.O [battle_awaken_21008_1] (E.G.O Activation)] 더는 하늘에 오르지 못한다해도… 당신을 품으려, 끝없이 아래로.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21008_1].dlg
   limit: do 120 znaków
   EN: Earthbound I have become, but... to embrace you, I endure this endless descent.
   PL: Choć do nieba już nie wstąpię… żeby pana objąć - w dół, bez końca.
996. [Głos E.G.O [battle_erosion_21008_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21008_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Głos E.G.O [battle_erosion_21008_1] (E.G.O Corrosion)] 당신의 죄는… 이 땅에서 벌할 수 없으니. 눈을 감고, 하늘께서 명하신 형벌을.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21008_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The earth has no punishment for your sins.\nShut your eyes, now. Accept the retribution of the heavens.
   PL: Za pańskie grzechy… ta ziemia nie wymierzy kary.\nProszę zamknąć oczy i przyjąć karę, jaką nakazało niebo.

## E.G.O [21009] Harmony (하모니) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21009`

998. [Karta E.G.O — nazwa] 하모니
   źródło: Egos.json :: dataList[id=21009].name
   limit: do 40 znaków
   EN: Harmony
   PL: Harmony
999. [Karta E.G.O — opis] 싱클레어 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21009].desc
   limit: do 120 znaków
   EN: Sinclair’s E.G.O Gear
   PL:
1000. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 하모니
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].name ; dataList[id=2100911].levelList[level=3].name ; dataList[id=2100911].levelList[level=4].name
   (powtórzenie elementu 998 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 노래하는 기계
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].abName ; dataList[id=2100911].levelList[level=3].abName ; dataList[id=2100911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Singing Machine
   PL:
1002. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 6)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 10%)\n서브 타겟에게 가하는 피해량 -50%\n[TargetKill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2 얻음 (스킬당 1회)\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 아군 (1 + 최대 공명 수)명의 정신력 8 회복 (최대 4명)\n[EndSkill] 2턴 동안 전투 종료 시 정신력 8 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Laceration], [Combustion], [TargetKill], [ThatIsRhythm], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [TargetKill] = [대상 처치 시] / [On Target Kill]; [ThatIsRhythm] = 리듬 / Rhythm; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max 6)\nDeal more damage based on missing HP on self (max 10%)\nDeal -50% damage against sub-targets\n[TargetKill] All allies gain 2 [ThatIsRhythm] next turn (once per Skill)\n[EndSkill] Heal 8 SP for (1 + highest Reson.) other allies with the least SP (max 4 units)\n[EndSkill] For 2 turns, lose 8 SP at Combat End
   PL:
1003. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100911].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2100911].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2100911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 677 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1005. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 자신의 체력이 10% 이상이면, 4 ~ 8 만큼 체력 피해 입음 (코인당 1회)\n- 이후 이 코인 재사용 (스킬당 최대 4회)\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] At 10%+ HP, take 4 ~ 8 HP damage (once per Coin)\n- Then, Reuse this Coin (4 times per Skill)\n- This damage does not Stagger or reduce this unit's HP below 1
   PL:
1006. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — podsumowanie] [OnSucceedAttackHead] 자신의 체력 소모 후 이 코인 재사용
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#0].summary ; dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#0].summary ; dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#0].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] After consuming HP on self, Reuse this Coin
   PL:
1007. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] 1 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ThatIsRhythm]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThatIsRhythm] = 리듬 / Rhythm
   EN: [OnSucceedAttack] A random ally gains 1 [ThatIsRhythm] next turn (once per Coin)
   PL:
1010. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 <style="highlight">8</style>)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 <style="highlight">15</style>%)\n서브 타겟에게 가하는 피해량 -50%\n[TargetKill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2 얻음 (스킬당 1회)\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 아군 (1 + 최대 공명 수)명의 정신력 <style="highlight">10</style> 회복 (최대 4명)\n[EndSkill] 2턴 동안 전투 종료 시 정신력 8 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [Laceration], [Combustion], [TargetKill], [ThatIsRhythm], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [TargetKill] = [대상 처치 시] / [On Target Kill]; [ThatIsRhythm] = 리듬 / Rhythm; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max <style="highlight">8</style>)\nDeal more damage based on missing HP on self (max <style="highlight">15</style>%)\nDeal -50% damage against sub-targets\n[TargetKill] All allies gain 2 [ThatIsRhythm] next turn (once per Skill)\n[EndSkill] Heal <style="highlight">10</style> SP for (1 + highest Reson.) other allies with the least SP (max 4 units)\n[EndSkill] For 2 turns, lose 8 SP at Combat End
   PL:
1011. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] <style="highlight">1 ~ 2</style> 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ThatIsRhythm]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThatIsRhythm] = 리듬 / Rhythm
   EN: [OnSucceedAttack] A random ally gains <style="highlight">1 ~ 2</style> [ThatIsRhythm] next turn (once per Coin)
   PL:
1012. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 <style="highlight">10</style>)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 <style="highlight">20</style>%)\n서브 타겟에게 가하는 피해량 -50%\n[TargetKill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2 얻음 (스킬당 1회)\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 아군 (1 + 최대 공명 수)명의 정신력 <style="highlight">12</style> 회복 (최대 4명)\n[EndSkill] 2턴 동안 전투 종료 시 정신력 8 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [Laceration], [Combustion], [TargetKill], [ThatIsRhythm], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [TargetKill] = [대상 처치 시] / [On Target Kill]; [ThatIsRhythm] = 리듬 / Rhythm; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max <style="highlight">10</style>)\nDeal more damage based on missing HP on self (max <style="highlight">20</style>%)\nDeal -50% damage against sub-targets\n[TargetKill] All allies gain 2 [ThatIsRhythm] next turn (once per Skill)\n[EndSkill] Heal <style="highlight">12 SP</style> for (1 + highest Reson.) other allies with the least SP (max 4 units)\n[EndSkill] For 2 turns, lose 8 SP at Combat End
   PL:
1013. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] 1 ~ <style="highlight">3</style> 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ThatIsRhythm]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThatIsRhythm] = 리듬 / Rhythm
   EN: [OnSucceedAttack] A random ally gains 1 ~ <style="highlight">3</style> [ThatIsRhythm] next turn (once per Coin)
   PL:
1014. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 하모니
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].name ; dataList[id=2100921].levelList[level=3].name ; dataList[id=2100921].levelList[level=4].name
   (powtórzenie elementu 998 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 노래하는 기계
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].abName ; dataList[id=2100921].levelList[level=3].abName ; dataList[id=2100921].levelList[level=4].abName
   (powtórzenie elementu 1001 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 6)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 10%)\n서브 타겟에게 가하는 피해량 -50%\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -6)\n[EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 10 회복\n[EndSkill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2, [CrimsonDamageUp] 1, [ScarletDamageUp] 1, [VioletDamageUp] 1, [Vulnerable] 1 얻음\n- 대상을 처치했으면, 이 효과 한 번 더 발동
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [CantIdentify], [Laceration], [Combustion], [BeforeAttack], [EndSkill], [ThatIsRhythm], [CrimsonDamageUp], [ScarletDamageUp], [VioletDamageUp], [Vulnerable]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [ThatIsRhythm] = 리듬 / Rhythm; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up; [ScarletDamageUp] = 색욕 피해량 증가 / Lust DMG Up …
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max 6)\nDeal more damage based on missing HP on self (max 10%)\nDeal -50% damage against sub-targets\n[BeforeAttack] Gain Atk Weight equal to (highest Reson. / 2) (max 2; rounded down)\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -6)\n[EndSkill] Heal 10 SP for 4 other allies with the least SP\n[EndSkill] All allies gain 2 [ThatIsRhythm], 1 [CrimsonDamageUp], 1 [ScarletDamageUp], 1 [VioletDamageUp], 1 [Vulnerable] next turn\n- If target was killed, activate the effect above once more
   PL:
1017. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2100921].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1019. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2100921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2100921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2100921].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2100921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 677 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 체력이 10% 이상이면, 10 ~ 20 만큼 체력 피해 입음 (코인당 1회)\n- 이후 이 효과로 소모된 체력의 합이 50미만이면, 이 코인 재사용 (스킬당 최대 4회)\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] At 10%+ HP, take 10 ~ 20 HP damage (once per Coin)\n- Then, Reuse this Coin if the sum of HP lost due to this effect is less than 50 (4 times per Skill)\n- This damage does not Stagger or reduce this unit's HP below 1
   PL:
1023. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 2 — podsumowanie] [OnSucceedAttack] 자신의 체력 소모\n조건 만족 시 이 코인 재사용
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#1].summary ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#1].summary ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Consume HP on self\nReuse this Coin if conditions are met
   PL:
1024. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#3].desc ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] 1 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 1009 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 <style="highlight">8</style>)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 <style="highlight">15</style>%)\n서브 타겟에게 가하는 피해량 -50%\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -6)\n[EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 <style="highlight">12</style> 회복\n[EndSkill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2, [CrimsonDamageUp] 1, [ScarletDamageUp] 1, [VioletDamageUp] 1, [Vulnerable] 1 얻음\n- 대상을 처치했으면, 이 효과 한 번 더 발동
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=3].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [CantIdentify], [Laceration], [Combustion], [BeforeAttack], [EndSkill], [ThatIsRhythm], [CrimsonDamageUp], [ScarletDamageUp], [VioletDamageUp], [Vulnerable]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [ThatIsRhythm] = 리듬 / Rhythm; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up; [ScarletDamageUp] = 색욕 피해량 증가 / Lust DMG Up …
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max <style="highlight">8</style>)\nDeal more damage based on missing HP on self (max <style="highlight">15</style>%)\nDeal -50% damage against sub-targets\n[BeforeAttack] Gain Atk Weight equal to (highest Reson. / 2) (max 2; rounded down)\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -6)\n[EndSkill] Heal <style="highlight">12</style> SP for 4 other allies with the least SP\n[EndSkill] All allies gain 2 [ThatIsRhythm], 1 [CrimsonDamageUp], 1 [ScarletDamageUp], 1 [VioletDamageUp], 1 [Vulnerable] next turn\n- If target was killed, activate the effect above once more
   PL:
1028. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] <style="highlight">1 ~ 2</style> 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 1011 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n메인 타겟의 [Laceration]과 [Combustion]의 합 2당, 합 위력 +1 (최대 <style="highlight">10</style>)\n자신의 잃은 체력 비율만큼 <noparse>피해량 증가</noparse> (최대 <style="highlight">20</style>%)\n서브 타겟에게 가하는 피해량 -50%\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -6)\n[EndSkill] 정신력이 가장 낮은 아군 4명의 정신력 <style="highlight">15</style> 회복\n[EndSkill] 모든 아군이 다음 턴에 [ThatIsRhythm] 2, [CrimsonDamageUp] 1, [ScarletDamageUp] 1, [VioletDamageUp] 1, [Vulnerable] 1 얻음\n- 대상을 처치했으면, 이 효과 한 번 더 발동
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=4].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [CantIdentify], [Laceration], [Combustion], [BeforeAttack], [EndSkill], [ThatIsRhythm], [CrimsonDamageUp], [ScarletDamageUp], [VioletDamageUp], [Vulnerable]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [ThatIsRhythm] = 리듬 / Rhythm; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up; [ScarletDamageUp] = 색욕 피해량 증가 / Lust DMG Up …
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 2 ([Laceration] + [Combustion]) on the main target (max <style="highlight">10</style>)\nDeal more damage based on missing HP on self (max <style="highlight">20</style>%)\nDeal -50% damage against sub-targets\n[BeforeAttack] Gain Atk Weight equal to (highest Reson. / 2) (max 2; rounded down)\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -6)\n[EndSkill] Heal <style="highlight">15</style> SP for 4 other allies with the least SP\n[EndSkill] All allies gain 2 [ThatIsRhythm], 1 [CrimsonDamageUp], 1 [ScarletDamageUp], 1 [VioletDamageUp], 1 [Vulnerable] next turn\n- If target was killed, activate the effect above once more
   PL:
1030. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 무작위 아군 1명이 다음 턴에 [ThatIsRhythm] 1 ~ <style="highlight">3</style> 얻음 (코인당 1회)
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1031. [Pasywka E.G.O — nazwa] 그건, 리듬이었어요
   źródło: Passive_Ego.json :: dataList[id=2100911].name
   limit: do 40 znaków
   EN: That... was Indeed a Rhythm
   PL: To… był naprawdę rytm
1032. [Pasywka E.G.O — opis] 턴 시작 시 [ThatIsRhythm] 2 얻음\n\n대상 처치 시 자신의 체력을 최대 체력의 5%만큼 회복하고, 자신의 정신력 5 회복 (턴당 1회)\n- E.G.O 스킬 - 하모니로 처치했으면 위 효과가 2배로 적용됨\n\n이번 턴에 자신의 정신력이 감소했으면, 턴 종료 시 자신의 정신력을 (4 + 적 전체의 [Combustion]과 [Laceration] 위력의 합 / 10)만큼 회복 (최대 10, 소수점 버림)
   źródło: Passive_Ego.json :: dataList[id=2100911].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [ThatIsRhythm], [Combustion], [Laceration]
   znaczenie tagów: [ThatIsRhythm] = 리듬 / Rhythm; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: Turn Start: Gain 2 [ThatIsRhythm]\n\nOn Target Kill: This unit heals 5% HP and 5 SP (once per turn)\n- If target was killed by E.G.O Skill - Harmony, double the amount this effect heals\n\nTurn End: If this unit lost SP this turn, heal (4 + sum of [Combustion] and [Laceration] on all enemies / 10) SP (max 10; rounded down)
   PL:
1033. [Głos E.G.O [battle_awaken_21009_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Głos E.G.O [battle_awaken_21009_1] (E.G.O Activation)] 잠시, 아파도, 참아주세요…! 장담할게요, 사람만큼 훌륭한 음악을 만들어주는 건… 없어요!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I know it hurts, but please, stop struggling...!\nI promise, nothing could make as fascinating music as a human can...\nNothing!
   PL: Proszę chwilę wytrzymać, choć boli…!\nZapewniam, nic nie tworzy tak wspaniałej muzyki jak człowiek… nic!
1035. [Głos E.G.O [battle_awaken_21009_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_2].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Głos E.G.O [battle_awaken_21009_2] (E.G.O Activation)] 잠시, 아파도, 참아주세요…!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_2].dlg
   limit: do 120 znaków
   EN: I know it hurts, but please, stop struggling...!
   PL: Proszę chwilę wytrzymać, choć boli…!
1037. [Głos E.G.O [battle_awaken_21009_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_3].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Głos E.G.O [battle_awaken_21009_3] (E.G.O Activation)] 장담할게요, 사람만큼 훌륭한 음악을 만들어주는 건… 없어요!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_awaken_21009_3].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I promise, nothing could make as fascinating music as a human can...\nNothing!
   PL: Zapewniam, nic nie tworzy tak wspaniałej muzyki\njak człowiek… nic!
1039. [Głos E.G.O [battle_erosion_21009_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Głos E.G.O [battle_erosion_21009_1] (E.G.O Corrosion)] 이리, 좀 더 가까이… 하핫, 그래! 그 비명이 만들어주는 9화음! 최상의… 하모니야.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This way, just a little closer... Hahah! Perfect!\nThat scream, weaving into a ninth chord! Such wondrous... harmony.
   PL: Bliżej, jeszcze trochę… Ha, ha, tak! Akord nonowy z tego krzyku!\nNajwspanialsza… harmonia.
1041. [Głos E.G.O [battle_erosion_21009_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_2].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Głos E.G.O [battle_erosion_21009_2] (E.G.O Corrosion)] 이리, 좀 더 가까이…
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_2].dlg
   limit: do 120 znaków
   EN: This way, just a little closer...
   PL: Bliżej, jeszcze trochę…
1043. [Głos E.G.O [battle_erosion_21009_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_3].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Głos E.G.O [battle_erosion_21009_3] (E.G.O Corrosion)] 하핫, 그래! 그 비명이 만들어주는 9화음!
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_3].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hahah! Perfect!\nThat scream, weaving into a ninth chord!
   PL: Ha, ha, tak!\nAkord nonowy z tego krzyku!
1045. [Głos E.G.O [battle_erosion_21009_4] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_4].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Głos E.G.O [battle_erosion_21009_4] (E.G.O Corrosion)] 최상의… 하모니야.
   źródło: EGOVoiceDig/Voice_EGO_Sinclair_10.json :: dataList[id=battle_erosion_21009_4].dlg
   limit: do 120 znaków
   EN: Such wondrous... harmony.
   PL: Najwspanialsza… harmonia.

## E.G.O [21101] To Páthos Máthos (토 파토스 마토스) — Outis
- postać: Outis (오티스) · ID E.G.O: `21101`

1047. [Karta E.G.O — nazwa] 토 파토스 마토스
   źródło: Egos-a1c9p3.json :: dataList[id=211011].name
   limit: do 40 znaków
   EN: To Páthos Máthos
   PL: To Páthos Máthos
1048. [Karta E.G.O — opis] 오티스 연출 전용 EGO 장비
   źródło: Egos-a1c9p3.json :: dataList[id=211011].desc
   limit: do 120 znaków
   EN: Outis's Battle Cinematic Exclusive E.G.O
   PL:
1049. [Karta E.G.O — nazwa] 토 파토스 마토스
   źródło: Egos.json :: dataList[id=21101].name
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Karta E.G.O — opis] 오티스의 기본 EGO 장비
   źródło: Egos.json :: dataList[id=21101].desc
   limit: do 120 znaków
   EN: Outis’s Base E.G.O
   PL:
1051. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 토 파토스 마토스
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=1].name ; dataList[id=2110111].levelList[level=3].name ; dataList[id=2110111].levelList[level=4].name
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 오티스
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=1].abName ; dataList[id=2110111].levelList[level=3].abName ; dataList[id=2110111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Outis
   PL:
1053. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 체력이 50%미만일 때 피해량+10%
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has less than 50% HP, deal +10% damage
   PL:
1054. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL:
1055. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] 대상의 체력이 50%미만일 때 피해량+30%
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=3].desc ; dataList[id=2110111].levelList[level=4].desc
   limit: do 120 znaków
   EN: If target has less than 50% HP, deal +30% damage
   PL:
1056. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 4 부여
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL:
1057. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EnemyKill] 무작위 아군 1명에게 피해량 증가 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [AttackDmgUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EnemyKill] Give 1 [AttackDmgUp] to a random ally
   PL:
1058. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — nazwa] 토 파토스 마토스
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2110112].levelList[level=4].name
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — źródło (Anomalia)] 오티스
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2110112].levelList[level=4].abName
   (powtórzenie elementu 1052 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 체력이 50%미만일 때 피해량 +30%
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2110112].levelList[level=4].desc
   limit: do 120 znaków
   EN: If target’s HP is below 50%, deal +30% damage
   PL:
1061. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2110112].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL:
1062. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EnemyKill] 무작위 아군 1명에게 [AttackDmgUp] 1 부여
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2110112].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [AttackDmgUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EnemyKill] Apply 1 [AttackDmgUp] to a random ally
   PL:
1063. [Pasywka E.G.O — nazwa] 완벽한 전술
   źródło: Passive_Ego.json :: dataList[id=2110111].name
   limit: do 40 znaków
   EN: Tactical Perfection
   PL: Taktyczna perfekcja
1064. [Pasywka E.G.O — opis] 매 턴마다 한번도 피격 당하지 않을 경우, 다음 턴에 피해량 증가 1을 얻음 (최대 3회 중첩 가능)
   źródło: Passive_Ego.json :: dataList[id=2110111].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain 1 [AttackDmgUp] next turn if this unit isn't hit during a turn. Gain 1 more [AttackDmgUp] with every consecutive turn this unit isn't hit (max 3)
   PL:
1065. [Głos E.G.O [battle_awaken_21101_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21101_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1066. [Głos E.G.O [battle_awaken_21101_1] (E.G.O Activation)] 여행엔 목적이 있었지…
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21101_1].dlg
   limit: do 120 znaków
   EN: The odyssey had a purpose…
   PL: Podróż miała swój cel…

## E.G.O [21102] Ebony Stem (검은줄기) — Outis
- postać: Outis (오티스) · ID E.G.O: `21102`

1067. [Karta E.G.O — nazwa] 검은줄기
   źródło: Egos.json :: dataList[id=21102].name
   limit: do 40 znaków
   EN: Ebony Stem
   PL: Czarna Łodyga
1068. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21102].desc
   limit: do 120 znaków
   EN: Outis’s E.G.O Gear
   PL:
1069. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 검은줄기
   źródło: Skills_Ego.json :: dataList[id=2110211].levelList[level=1].name ; dataList[id=2110211].levelList[level=3].name
   (powtórzenie elementu 1067 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 흑단여왕의 사과
   źródło: Skills_Ego.json :: dataList[id=2110211].levelList[level=1].abName ; dataList[id=2110211].levelList[level=3].abName
   limit: do 40 znaków
   EN: Ebony Queen's Apple
   PL:
1071. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110211].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1054 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1072. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110211].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110211].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 2 [Laceration]
   PL:
1073. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 탐식 취약 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110211].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Gluttony Fragility
   PL:
1074. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 검은줄기
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=1].name ; dataList[id=2110221].levelList[level=3].name
   (powtórzenie elementu 1067 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1075. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 흑단여왕의 사과
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=1].abName ; dataList[id=2110221].levelList[level=3].abName
   (powtórzenie elementu 1070 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1076. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=1].desc ; dataList[id=2110221].levelList[level=3].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1077. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 835 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1078. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 3 [Laceration]
   PL:
1079. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL:
1080. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL:
1081. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 탐식 취약 3 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Gluttony Fragility
   PL:
1082. [Pasywka E.G.O — nazwa] 불신의 줄기
   źródło: Passive_Ego.json :: dataList[id=2110211].name
   limit: do 40 znaków
   EN: Stem of Distrust
   PL: Łodyga nieufności
1083. [Pasywka E.G.O — opis] 매 턴마다 관통 피해량 증가 1을 얻음\n앞면 적중 시 다음 턴에 속박 1 부여, 파열 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2110211].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [PenetrateDamageUp], [Binding], [Burst]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [Binding] = 속박 / Bind; [Burst] = 파열 / Rupture
   EN: Gain 1 [PenetrateDamageUp] every turn\nHeads Hit: Inflict 1 [Binding] and +1 [Burst] Count next turn
   PL:
1084. [Głos E.G.O [battle_erosion_21102_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21102_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Głos E.G.O [battle_erosion_21102_1] (E.G.O Corrosion)] 조금만 더…
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21102_1].dlg
   limit: do 120 znaków
   EN: Just a little more…
   PL: Jeszcze trochę…
1086. [Głos E.G.O [battle_awaken_21102_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21102_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1087. [Głos E.G.O [battle_awaken_21102_1] (E.G.O Activation)] 승리를 위해서라면…
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21102_1].dlg
   limit: do 120 znaków
   EN: If this is to seize victory…
   PL: Jeśli to dla zwycięstwa…

## E.G.O [21103] Ya Śūnyatā Tad Rūpam (공즉시색) — Outis
- postać: Outis (오티스) · ID E.G.O: `21103`

1088. [Karta E.G.O — nazwa] 공즉시색
   źródło: Egos.json :: dataList[id=21103].name
   limit: do 40 znaków
   EN: Ya Śūnyatā Tad Rūpam
   PL: Pustka jest formą
1089. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21103].desc
   (powtórzenie elementu 1068 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1090. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 공즉시색
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=1].name ; dataList[id=2110311].levelList[level=3].name
   (powtórzenie elementu 1088 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1091. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 나는 비워내느니
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=1].abName ; dataList[id=2110311].levelList[level=3].abName
   limit: do 40 znaków
   EN: My Form Empties
   PL:
1092. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 정신력 12 회복
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 12 SP
   PL:
1093. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 색욕 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Lust Fragility
   PL:
1094. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 정신력 18 회복\n[EndSkill] 본인 제외 무작위 아군 2명에게 공격 위력 증가 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EndSkill] Heal 18 SP\n[EndSkill] Apply 1 [Enhancement] to 2 random other allies
   PL:
1095. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 색욕 취약 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Lust Fragility
   PL:
1096. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 공즉시색
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].name ; dataList[id=2110321].levelList[level=3].name
   (powtórzenie elementu 1088 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1097. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 나는 비워내느니
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].abName ; dataList[id=2110321].levelList[level=3].abName
   (powtórzenie elementu 1091 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1098. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1099. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 색욕 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1093 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1100. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackTail] Inflict 1 [Vulnerable]
   PL:
1101. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 취약 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackTail] Gain 1 [Vulnerable]
   PL:
1102. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 본인 제외 무작위 아군 2명에게 공격 위력 증가 1 부여
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Apply 1 [Enhancement] to 2 random other allies
   PL:
1103. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 색욕 취약 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1095 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1104. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL:
1105. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 취약 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2110321].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackTail] Gain 2 [Vulnerable]
   PL:
1106. [Pasywka E.G.O — nazwa] 비워냄
   źródło: Passive_Ego.json :: dataList[id=2110311].name
   limit: do 40 znaków
   EN: Emptying
   PL: Opróżnienie
1107. [Pasywka E.G.O — opis] 매 턴마다 색욕 피해량 증가 1을 얻음. 자신의 정신력이 0 미만이면 추가로 1을 더 얻음
   źródło: Passive_Ego.json :: dataList[id=2110311].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [ScarletDamageUp]
   znaczenie tagów: [ScarletDamageUp] = 색욕 피해량 증가 / Lust DMG Up
   EN: Gain 1 [ScarletDamageUp] every turn\nGain 1 more when this unit has less than 0 SP
   PL:
1108. [Głos E.G.O [battle_awaken_21103_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21103_1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1109. [Głos E.G.O [battle_awaken_21103_1] (E.G.O Activation)] 모든 업은 다시 돌아와, 네 머리 위에 내려질 것이다.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21103_1].dlg
   limit: do 120 znaków
   EN: Karma shall find its way back to you, and rest atop your head.
   PL: Cała karma powróci i spadnie ci na głowę.
1110. [Głos E.G.O [battle_erosion_21103_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21103_1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1111. [Głos E.G.O [battle_erosion_21103_1] (E.G.O Corrosion)] 고요해져라… 처음부터 어떤 번민도 없던 것처럼…
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21103_1].dlg
   limit: do 120 znaków
   EN: Fall silent… As if there were no suffering in the first place…
   PL: Ucichnij… jakby od początku nie było żadnej udręki…
