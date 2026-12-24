# E.G.O Grzeszników — karty, Przebudzenie, Korozja, pasywki i kwestie — Limbus Company

Każde E.G.O zgrupowane razem: nazwa i opis ekwipunku, umiejętność Przebudzenia (Awakening), umiejętność Korozji (Corrosion), pasywka oraz kwestie głosowe.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## E.G.O [20608] Tears of the Tarnished Blood [汚血泣淚] (오혈읍루 [汚血泣淚]) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20608`

1. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 시[汚血泣淚 - 始]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].name ; dataList[id=2060811].levelList[level=3].name ; dataList[id=2060811].levelList[level=4].name
   limit: do 70 znaków
   EN: Tears of the Tarnished Blood - Inception [汚血泣淚 - 始]
   PL: Łzy Skażonej Krwi - Początek
2. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 종[汚血泣淚 - 終]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].name ; dataList[id=2060812].levelList[level=3].name ; dataList[id=2060812].levelList[level=4].name
   limit: do 70 znaków
   EN: Tears of the Tarnished Blood - The End [汚血泣淚 - 終]
   PL: Łzy Skażonej Krwi - Koniec
3. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 시[汚血泣淚 - 始]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].name ; dataList[id=2060821].levelList[level=3].name ; dataList[id=2060821].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Pasywka E.G.O — nazwa] 읍루[泣淚]
   źródło: Passive_Ego.json :: dataList[id=2060811].name
   limit: do 40 znaków
   EN: Crying Tears [泣淚]
   PL: Ronienie Łez

## E.G.O [20811] Tears of the Tarnished Blood [汚血泣淚] (오혈읍루 [汚血泣淚]) — Ishmael
- postać: Ishmael (이스마엘) · ID E.G.O: `20811`

5. [Karta E.G.O — nazwa] 오혈읍루 [汚血泣淚]
   źródło: Egos.json :: dataList[id=20811].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi
6. [Karta E.G.O — opis] 이스마엘 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20811].desc
   limit: do 120 znaków
   EN: Ishmael’s E.G.O Gear
   PL: E.G.O: Ishmael
7. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].name ; dataList[id=2081111].levelList[level=3].name ; dataList[id=2081111].levelList[level=4].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi
8. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].abName ; dataList[id=2081111].levelList[level=3].abName ; dataList[id=2081111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Yinglong
   PL: Yinglong
9. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności -10, a wymagane zasoby E.G.O: Obżarstwo -2, Przygnębienie -2, Zazdrość -2\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: moc końcowa +2\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
10. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
11. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
12. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnStartCoin] 자신에게 [YesdragonHarpoon]이 있으면, 이 코인 최종 위력 +3
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [YesdragonHarpoon]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]
   EN: [OnStartCoin] If this unit has [YesdragonHarpoon], this Coin gains Final Power +3
   PL: [OnStartCoin] Z efektem [YesdragonHarpoon]: moc końcowa tej monety +3
14. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +30% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +30% damage (cannot be Staggered or defeated due to this effect)
   PL: [OnStartCoin] Zużywa 10% maks. HP, by zyskać obrażenia +30% (liczą się obrażenia Tarczy. Nie powoduje przełamania ani śmierci)
15. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
16. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n<style="highlight">[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10% (집중 전투면, 부위로 판정)</style>\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n<style="highlight">[BeforeAttack] Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności -10, a wymagane zasoby E.G.O: Obżarstwo -2, Przygnębienie -2, Zazdrość -2\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: moc końcowa +2\n<style="highlight">[BeforeAttack] Obrażenia +10% za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)</style>\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
17. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
18. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)<style="highlight"></style>
19. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ShamrockTakeDamageUp], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ShamrockTakeDamageUp] = 탐식 취약 / Gluttony Fragility; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ShamrockTakeDamageUp] and 1 [AttackDmgDown] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1</style>
20. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnStartCoin] 자신에게 [YesdragonHarpoon]이 있으면, 이 코인 최종 위력 +3<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [YesdragonHarpoon]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]
   EN: [OnStartCoin] If this unit has [YesdragonHarpoon], this Coin gains Final Power +3<style="highlight"></style>
   PL: [OnStartCoin] Z efektem [YesdragonHarpoon]: moc końcowa tej monety +3<style="highlight"></style>
22. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +30% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +30% damage (cannot be Staggered or defeated due to this effect)<style="highlight"></style>
   PL: [OnStartCoin] Zużywa 10% maks. HP, by zyskać obrażenia +30% (liczą się obrażenia Tarczy. Nie powoduje przełamania ani śmierci)<style="highlight"></style>
23. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
24. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 5 — opis] <style="highlight">[OnSucceedAttack] [YesdragonBlood] 5 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [YesdragonBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [YesdragonBlood] = 오혈루 / Tarnished Bloodtears
   EN: <style="highlight">[OnSucceedAttack] Inflict 5 [YesdragonBlood]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [YesdragonBlood] 5</style>
25. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">15</style>% (집중 전투면, 부위로 판정)\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n[BeforeAttack] Deal +<style="highlight">15%</style> damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności -10, a wymagane zasoby E.G.O: Obżarstwo -2, Przygnębienie -2, Zazdrość -2\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: moc końcowa +2\n[BeforeAttack] Obrażenia +<style="highlight">15</style>% za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
26. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ShamrockTakeDamageUp], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ShamrockTakeDamageUp] = 탐식 취약 / Gluttony Fragility; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [OnSucceedAttack] Inflict 1 [ShamrockTakeDamageUp] and 1 [AttackDmgDown] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1<style="highlight"></style>
27. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">크리티컬 피해량 +50%</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">Deal +50% Damage on Critical Hit</style>
   PL: <style="highlight">Obrażenia krytyczne +50%</style>
28. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnStartCoin] 자신에게 [YesdragonHarpoon]이 있으면, 이 코인 최종 위력 +3<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 4 — opis] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +<style="highlight">50</style>% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +<style="highlight">50</style>% damage (cannot be Staggered or defeated due to this effect)
   PL: [OnStartCoin] Zużywa 10% maks. HP, by zyskać obrażenia +<style="highlight">50</style>% (liczą się obrażenia Tarczy. Nie powoduje przełamania ani śmierci)
30. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 5 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#4].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 6 — opis] [OnSucceedAttack] [YesdragonBlood] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [YesdragonBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [YesdragonBlood] = 오혈루 / Tarnished Bloodtears
   EN: [OnSucceedAttack] Inflict 5 [YesdragonBlood]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [YesdragonBlood] 5<style="highlight"></style>
32. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].name ; dataList[id=2081121].levelList[level=3].name ; dataList[id=2081121].levelList[level=4].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].abName ; dataList[id=2081121].levelList[level=3].abName ; dataList[id=2081121].levelList[level=4].abName
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WinDuel], [Burst], [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WinDuel] Wszystkie cele: [Burst] (licznik +1)\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: waga ataku tej umiejętności +3, moc końcowa +2\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1
35. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
37. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인 최종 위력 +5
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin gains Final Power +5
   PL: Moc końcowa tej monety +5
41. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnStartCoin] 자신의 현재 체력의 51%를 소모 (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)\n- [OnSucceedAttack] 이 코인 최종 피해량의 (소모한 체력 / 10)%만큼 탐식 피해 (최대 20%)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [OnStartCoin], [OnSucceedAttack]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnStartCoin] Consume 51% of this unit's current HP (including Shield HP; cannot be Staggered or defeated due to this effect)\n- [OnSucceedAttack] Deal Gluttony damage equal to (HP consumed / 10)% of this Coin's final damage (max 20%)
   PL: [OnStartCoin] Zużywa 51% obecnego HP (liczą się obrażenia Tarczy. Nie powoduje przełamania ani śmierci)\n- [OnSucceedAttack] Obrażenia od Obżarstwa równe (zużyte HP / 10)% końcowych obrażeń tej monety (maks. 20%)
42. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n<style="highlight">[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10% (집중 전투면, 부위로 판정)</style>\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WinDuel], [Burst], [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n<style="highlight">[BeforeAttack] Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WinDuel] Wszystkie cele: [Burst] (licznik +1)\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: waga ataku tej umiejętności +3, moc końcowa +2\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n<style="highlight">[BeforeAttack] Obrażenia +10% za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)</style>\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1
44. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
47. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2081121].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] 이 코인 최종 위력 +5<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: This Coin gains Final Power +5<style="highlight"></style>
   PL: Moc końcowa tej monety +5<style="highlight"></style>
51. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnStartCoin] 자신의 현재 체력의 51%를 소모 (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)\n- [OnSucceedAttack] 이 코인 최종 피해량의 (소모한 체력 / 10)%만큼 탐식 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin], [OnSucceedAttack]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnStartCoin] Consume 51% of this unit's current HP (including Shield HP; cannot be Staggered or defeated due to this effect)\n- [OnSucceedAttack] Deal Gluttony damage equal to (HP consumed / 10)% of this Coin's final damage (max 20%)<style="highlight"></style>
   PL: [OnStartCoin] Zużywa 51% obecnego HP (liczą się obrażenia Tarczy. Nie powoduje przełamania ani śmierci)\n- [OnSucceedAttack] Obrażenia od Obżarstwa równe (zużyte HP / 10)% końcowych obrażeń tej monety (maks. 20%)<style="highlight"></style>
52. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 5 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [AttackUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [AttackUp] 1 (1 raz na turę)</style>
54. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 6 — opis] <style="highlight">[OnSucceedAttack] [YesdragonBlood] 5 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#5].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">15</style>% (집중 전투면, 부위로 판정)\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WinDuel], [Burst], [BeforeAttack], [Breath], [YesdragonHarpoon], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [YesdragonHarpoon] = 매화첨-춘[埋花櫼-春] / Flower-burying Wedge - Spring [埋花櫼-春]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n[BeforeAttack] Deal +<style="highlight">15</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WinDuel] Wszystkie cele: [Burst] (licznik +1)\n[BeforeAttack] Zyskuje: [Breath] 5\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Z efektem [YesdragonHarpoon]: waga ataku tej umiejętności +3, moc końcowa +2\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n[BeforeAttack] Obrażenia +<style="highlight">15</style>% za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[EndSkill] Zyskuje: [YesdragonHarpoon] 1
56. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">크리티컬 피해량 +50%</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnStartCoin] 자신의 현재 체력의 51%를 소모 (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)\n- [OnSucceedAttack] 이 코인 최종 피해량의 (소모한 체력 / 10)%만큼 탐식 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 5 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 6 — opis] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] Gain 1 [AttackUp] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackUp] 1 (1 raz na turę)<style="highlight"></style>
61. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 7 — opis] [OnSucceedAttack] [YesdragonBlood] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#6].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Pasywka E.G.O — nazwa] 읍루[泣淚]
   źródło: Passive_Ego.json :: dataList[id=2081111].name
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Pasywka E.G.O — opis] [AlwaysUseEGOPassive2081131]\n기본 스킬 사용시, [Breath] 위력 2, [Breath] 횟수 2 얻음\n자신이 대기 해제 또는 복귀할 때 정신력 15 회복, [Breath] 위력 4, [Breath] 횟수 2 얻음\n자신이 전투에 처음 등장할 때, 정신력이 가장 낮은 <H사> 소속 아군 인격 3명의 정신력 15 회복\n\n[WhenUseEGOPassive]\n자신이 [PersonalityBreath]이면, 턴 시작시 자신의 [Breath] 횟수 1 증가\n자신을 제외한 아군이 대기 해제 또는 복귀할 때 대상에게 [Breath] 위력 4, [Breath] 횟수 2 부여\n- 대상이 <H사> 소속이면 [ParryingResultUp] 2 부여\n\n[Burst]을 보유한 대상에게 기본 스킬 적중시, [Breath] 횟수 1 얻음 (스킬당 1회)
   źródło: Passive_Ego.json :: dataList[id=2081111].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n, [AlwaysUseEGOPassive2081131], [Breath], [WhenUseEGOPassive], [PersonalityBreath], [ParryingResultUp], [Burst]
   znaczenie tagów: [AlwaysUseEGOPassive2081131] = [가주 후보 이스마엘 전용 상시 효과] / [Always Active - Family Hierarch Candidate Ishmael Exclusive Effect]; [Breath] = 호흡 / Poise; [WhenUseEGOPassive] = [사용 효과] / [Effect on Use]; [PersonalityBreath] = 호흡 인격 / Poise ID; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Burst] = 파열 / Rupture
   EN: [AlwaysUseEGOPassive2081131]\nOn Base Skill Use, gain 2 [Breath] Potency and +2 [Breath] Count\nWhen this unit Substitutes in or Returns, heal 15 SP and gain 4 [Breath] Potency and +2 [Breath] Count\nWhen this unit enters the Encounter for the first time, 3 allied <H Corp.> Identities that have the lowest SP heal 15 SP\n\n[WhenUseEGOPassive]\nIf this unit is a [PersonalityBreath], gain +1 [Breath] Count at Turn Start\nWhen other allies Substitute in or Return, apply 4 [Breath] Potency and +2 [Breath] Count\n- If the said allies are <H Corp.> units, apply 2 [ParryingResultUp]\n\nOn Base Skill Hit against targets that have [Burst], gain +1 [Breath] Count (once per Skill)
   PL: [AlwaysUseEGOPassive2081131]\nPrzy użyciu umiejętności bazowej zyskuje: [Breath] (moc 2, licznik 2)\nPo wyjściu z rezerwy lub powrocie odzyskuje 15 pkt Poczytalności i zyskuje: [Breath] (moc 4, licznik 2)\nPrzy pierwszym pojawieniu się w walce 3 sojusznicze Tożsamości <H Corp.> z najniższą Poczytalnością odzyskują 15 pkt Poczytalności\n\n[WhenUseEGOPassive]\nJeśli to [PersonalityBreath], na początku tury: [Breath] (licznik +1)\nGdy inny sojusznik wychodzi z rezerwy lub wraca, nakłada na niego: [Breath] (moc 4, licznik 2)\n- Jeśli należy do <H Corp.>, nakłada: [ParryingResultUp] 2\n\nPo trafieniu umiejętnością bazową celu z efektem [Burst] zyskuje: [Breath] (licznik +1) (1 raz na umiejętność)
64. [Pasywka E.G.O — podsumowanie] [Breath] 얻음
   źródło: Passive_Ego.json :: dataList[id=2081111].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Gain [Breath]
   PL: Zyskuje: [Breath]
65. [Głos E.G.O [battle_awaken_20811_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_1].desc
   limit: do 120 znaków
   EN: E.G.O Activation
   PL: Aktywacja E.G.O
66. [Głos E.G.O [battle_awaken_20811_1] (E.G.O Activation)] 더러운 피를 머금어 줄 구름 한 점 없으니. 사무친 죄, 이 손으로 고이 거두어, 응당 향할 곳으로 쏟아낼게요.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If no cloud will harbor this tarnished blood,\nI shall gather in my tender hands the sins that pierce to the marrows...\nAnd pour them forth to destinations deserving.
   PL: Nie ma ani jednej chmurki, co wchłonęłaby skażoną krew.\nWinę, co wrosła w serce, tą ręką ostrożnie zbiorę i wyleję tam, gdzie jej miejsce.
67. [Głos E.G.O [battle_awaken_20811_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Głos E.G.O [battle_awaken_20811_2] (E.G.O Activation)] 더러운 피를 머금어 줄 구름 한 점 없으니.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_2].dlg
   limit: do 120 znaków
   EN: If no cloud will harbor this tarnished blood,
   PL: Nie ma ani jednej chmurki, co wchłonęłaby skażoną krew.
69. [Głos E.G.O [battle_awaken_20811_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_3].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Głos E.G.O [battle_awaken_20811_3] (E.G.O Activation)] 사무친 죄, 이 손으로 고이 거두어, 응당 향할 곳으로 쏟아낼게요.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_awaken_20811_3].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I shall gather in my tender hands the sins that pierce to the marrows...\nAnd pour them forth to destinations deserving.
   PL: Winę, co wrosła w serce, tą ręką ostrożnie zbiorę\ni wyleję tam, gdzie jej miejsce.
71. [Głos E.G.O [battle_erosion_20811_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
72. [Głos E.G.O [battle_erosion_20811_1] (E.G.O Corrosion)] 이 한몸 기꺼이 더렵혔건만,
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_1].dlg
   limit: do 120 znaków
   EN: Willingly did I tarnish this body of mine,
   PL: Chętnie zbrukałam to jedno ciało,
73. [Głos E.G.O [battle_erosion_20811_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Głos E.G.O [battle_erosion_20811_2] (E.G.O Corrosion)] 이토록 드넓은 하늘에 누울 자리 하나 내어주지 않으니.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yet the heavens, for all their vastness,\ndeny me even a place to rest.
   PL: lecz to tak bezkresne niebo\nnie da mi ani skrawka, na którym mogłabym spocząć.
75. [Głos E.G.O [battle_erosion_20811_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_3].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Głos E.G.O [battle_erosion_20811_3] (E.G.O Corrosion)] 오르지 못할 모든 죄를 긁어모아 함께 떨어질 수 밖에…
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_erosion_20811_3].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thus I rake together the earthbound sins...\nand share in their fall.
   PL: Zgarnę więc wszystkie winy, które nie zdołają wzlecieć,\ni spadnę razem z nimi…

## E.G.O [21008] Tears of the Tarnished Blood [汚血泣淚] (오혈읍루 [汚血泣淚]) — Sinclair
- postać: Sinclair (싱클레어) · ID E.G.O: `21008`

77. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].name ; dataList[id=2100811].levelList[level=3].name ; dataList[id=2100811].levelList[level=4].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].name ; dataList[id=2100821].levelList[level=3].name ; dataList[id=2100821].levelList[level=4].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Pasywka E.G.O — nazwa] 읍루[泣淚]
   źródło: Passive_Ego.json :: dataList[id=2100811].name
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## E.G.O (dodatkowe): Passive_Ego
- plik gry: `Passive_Ego.json`

80. [E.G.O (dodatkowe) [50009] — nazwa] 용루성도[龍淚成濤]
   źródło: Passive_Ego.json :: dataList[id=50009].name
   limit: do 50 znaków
   EN: Tides Born of Dragon's Tears [龍淚成濤]
   PL: Fale zrodzone ze smoczych łez
81. [E.G.O (dodatkowe) [50009] — opis] '오혈읍루' E.G.O를 장착한 인원이 일정 수 이상이면 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n(2) <통치하는 자>, <보필하는 자> 인격 기본 스킬 합 위력 +1\n<통치하는 자> 또는 <보필하는 자> 인격이 전투에서 체력이 흐트러짐 구간 이하가 되면, 흐트러지지 않고 [YesdragonEnhance] 1 을 얻은 후 자신의 현재 체력보다 높은 흐트러짐 구간 제거  (전투당 1회, 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=50009].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonEnhance]
   znaczenie tagów: [YesdragonEnhance] = 용취[龍取] / Dragon's Claim [龍取]
   EN: Activate the following effects based on the number of units who have "<noparse>Tears</noparse> of the Tarnished Blood" E.G.O equipped (includes Identities not on the field)\n\n(2) The following applies only to Identities who have either <Those Who Govern> or <Those Who Attend> Trait Keywords:\n- Base Skills gain Clash Power +1\n- When the relevant Identity's HP drops to or below its Stagger Threshold, instead of becoming Staggered, it gains 1 [YesdragonEnhance] and removes the Stagger Threshold above its current HP (once per Encounter; excluding forced Staggers)
   PL: Gdy E.G.O ‘Łzy Skażonej Krwi’ założy określona liczba osób, działa poniższy efekt (liczą się także Tożsamości niebiorące udziału w walce)\n\n(2) Siła starcia podstawowych umiejętności Tożsamości <Władający> i <Wspierający> +1\nGdy HP Tożsamości <Władający> lub <Wspierający> spadnie w walce do progu przełamania lub niżej, nie zostaje przełamana, zyskuje: [YesdragonEnhance] 1 i usuwa progi przełamania powyżej obecnego HP (1 raz na walkę, z wyłączeniem wymuszonego przełamania)
82. [E.G.O (dodatkowe) [50010] — nazwa] 용루성도[龍淚成濤]
   źródło: Passive_Ego.json :: dataList[id=50010].name
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [E.G.O (dodatkowe) [50010] — opis] (3) <통치하는 자>, <보필하는 자> 인격 기본 스킬 최종 위력 +1\n\n시너지 (2) 효과의 흐트러짐 해제 효과의 전투당 횟수 제한 +1\n\n모든 <통치하는 자> 또는 <보필하는 자> 인격이 (시너지 (2)의 효과로 흐트러짐을 방지한 횟수 + 전투에서 흐트러진 횟수) 총합 3회마다 모든 <통치하는 자>, <보필하는 자> 인격이 [YesdragonEnhance] 1 얻음 (강제 흐트러짐 제외. 대기 인원 포함)\n\n자신이 <동부> 인격이면, 자신이 사용하는 '오혈읍루' E.G.O 스킬의 공격 시작 전 [YesdragonEnhanceHead] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=50010].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonEnhance], [YesdragonEnhanceHead]
   znaczenie tagów: [YesdragonEnhance] = 용취[龍取] / Dragon's Claim [龍取]; [YesdragonEnhanceHead] = 혈혈단신-군[孑孑單身-君] / Lonesome Stand - Lord [孑孑單身-君]
   EN: (3) <Those Who Govern> and <Those Who Attend> Identities' Base Skills gain Final Power +1\n\nSynergy (2)'s Per-Encounter Stagger recovery Cap +1\n\nThe following applies to and counts only Identities who have <Those Who Govern> or <Those Who Attend> Trait Keywords:\nFor every 3 total sum of (Staggers prevented via Synergy (2) + Staggers suffered), gain 1 [YesdragonEnhance] (excluding forced Staggers; including Backup Identities)\n\nIf this Identity has the <East> Trait Keyword, Before Attack of the "<noparse>Tears</noparse> of the Tarnished Blood" E.G.O Skill this unit uses, gain 1 [YesdragonEnhanceHead]
   PL: (3) Moc końcowa podstawowych umiejętności Tożsamości <Władający> i <Wspierający> +1\n\nLimit na walkę dla zniesienia przełamania z efektu synergii (2) +1\n\nZa każde łącznie 3 (przełamania powstrzymane efektem synergii (2) + przełamania w walce) wśród wszystkich Tożsamości <Władający> lub <Wspierający> wszystkie Tożsamości <Władający>, <Wspierający> zyskują: [YesdragonEnhance] 1 (bez wymuszonego przełamania; liczy się rezerwa)\n\nTożsamość <Wschód> przed atakiem umiejętnością własnego E.G.O ‘Łzy Skażonej Krwi’ zyskuje: [YesdragonEnhanceHead] 1
