# E.G.O Grzeszników — karty, Przebudzenie, Korozja, pasywki i kwestie — Limbus Company

Każde E.G.O zgrupowane razem: nazwa i opis ekwipunku, umiejętność Przebudzenia (Awakening), umiejętność Korozji (Corrosion), pasywka oraz kwestie głosowe.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## E.G.O [20311] TV Special: Christmas Shift (특별 편성 : 크리스마스의 노동) — Don Quixote
- postać: Don Quixote (돈키호테) · ID E.G.O: `20311`

1. [Karta E.G.O — nazwa] 특별 편성 : 크리스마스의 노동
   źródło: Egos.json :: dataList[id=20311].name
   limit: do 40 znaków
   EN: TV Special: Christmas Shift
   PL: Wydanie Specjalne: Praca w Święta
2. [Karta E.G.O — opis] 돈키호테의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20311].desc
   limit: do 120 znaków
   EN: Don Quixote’s E.G.O Gear
   PL: E.G.O: Don Quixote
3. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 특별 편성 : 크리스마스의 노동
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].name ; dataList[id=2031111].levelList[level=3].name ; dataList[id=2031111].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 열번째 순록
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].abName ; dataList[id=2031111].levelList[level=3].abName ; dataList[id=2031111].levelList[level=4].abName
   limit: do 40 znaków
   EN: The Tenth Reindeer
   PL: Dziesiąty renifer
5. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 편성 순서가 가장 빠른 아군 인격 (최대 공명 수)명의 [Breath] 횟수 4 증가\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Breath], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: [BeforeAttack] (highest Reson.) allied Identities with the earliest Deployment Orders gain +4 [Breath] Count\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: [BeforeAttack] (najwyższy rezonans) sojuszniczych Tożsamości najwcześniejszych w składzie: [Breath] (licznik +4)\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich wrogów, których można namierzyć: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
6. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
7. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2031111].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2031111].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
8. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x 5)% (최대 40%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   EN: Deal +(# of cumulative turns this unit spent on the field x 5)% damage to the main target (max 40%)
   PL: Obrażenia zadawane głównemu celowi +(łączna liczba tur tej jednostki na polu walki x 5)% (maks. 40%)
9. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2031111].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2031111].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
10. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [IndigoTakeDamageUp] 1, [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2031111].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2031111].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [IndigoTakeDamageUp], [AmberTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IndigoTakeDamageUp] = 오만 취약 / Pride Fragility; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [OnSucceedAttack] Inflict 1 [IndigoTakeDamageUp] and 1 [AmberTakeDamageUp] this turn and next turn
   PL: [OnSucceedAttack] Nakłada w tej i następnej turze: [IndigoTakeDamageUp] 1, [AmberTakeDamageUp] 1
11. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">자신의 [Breath] 위력과 모든 공격 대상의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 3)</style>\n\n[BeforeAttack] 편성 순서가 가장 빠른 아군 인격 (최대 공명 수)명의 [Breath] 횟수 4 증가\n<style="highlight">[BeforeAttack] (자신이 전장에 있던 누적 턴 수)만큼 [Breath] 얻음 (최대 10)</style>\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Vibration], [BeforeAttack], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: <style="highlight">Clash Power +1 for every 6 ([Breath] Potency on self + total sum of [Vibration] Potency on all targets) (max 3)</style>\n\n[BeforeAttack] (highest Reson.) allied Identities with the earliest Deployment Orders gain +4 [Breath] Count\n<style="highlight">[BeforeAttack] Gain (# of cumulative turns this unit spent on the field) [Breath] (max 10)</style>\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: <style="highlight">Siła starcia +1 za każde 6 sumy mocy efektu [Breath] na sobie i mocy efektu [Vibration] wszystkich celów (maks. 3)</style>\n\n[BeforeAttack] (najwyższy rezonans) sojuszniczych Tożsamości najwcześniejszych w składzie: [Breath] (licznik +4)\n<style="highlight">[BeforeAttack] Zyskuje: [Breath] równy łącznej liczbie tur tej jednostki na polu walki (maks. 10)</style>\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich wrogów, których można namierzyć: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
12. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +<style="highlight">2</style>)
13. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 1 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x <style="highlight">10</style>)% (최대 <style="highlight">80</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +(# of cumulative turns this unit spent on the field <style="highlight">x 10</style>)% damage to the main target (max <style="highlight">80</style>%)
   PL: Obrażenia w główny cel +(suma tur na polu walki x <style="highlight">10</style>)% (maks. <style="highlight">80</style>%)
14. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 자신의 [Breath] 위력과 모든 공격 대상의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">4</style>)\n\n[BeforeAttack] 편성 순서가 가장 빠른 아군 인격 (<style="highlight">3 +</style> 최대 공명 수)명의 [Breath] 횟수 4 증가\n[BeforeAttack] (<style="highlight">4 +</style> 자신이 전장에 있던 누적 턴 수)만큼 [Breath] 얻음 (최대 10)\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Vibration], [BeforeAttack], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: Clash Power +1 for every 6 ([Breath] Potency on self + total sum of [Vibration] Potency on all targets) (max <style="highlight">4</style>)\n\n[BeforeAttack] (<style="highlight">3 +</style> highest Reson.) allied Identities with the earliest Deployment Orders gain +4 [Breath] Count\n[BeforeAttack] Gain (<style="highlight">4 +</style> # of cumulative turns this unit spent on the field) [Breath] (max 10)\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: Siła starcia +1 za każde 6 sumy mocy efektu [Breath] na sobie i mocy efektu [Vibration] wszystkich celów (maks. <style="highlight">4</style>)\n\n[BeforeAttack] (<style="highlight">3 +</style> najwyższy rezonans) sojuszniczych Tożsamości najwcześniejszych w składzie: [Breath] (licznik +4)\n[BeforeAttack] Zyskuje: [Breath] równy (<style="highlight">4 +</style> łączna liczba tur na polu walki) (maks. 10)\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich wrogów, których można namierzyć: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
15. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">+3</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +<style="highlight">3</style>)
16. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 1 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x <style="highlight">20</style>)% (최대 <style="highlight">120</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031111].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +(# of cumulative turns this unit spent on the field <style="highlight">x 20</style>)% damage to the main target (max <style="highlight">120</style>%)
   PL: Obrażenia w główny cel +(suma tur na polu walki x <style="highlight">20</style>)% (maks. <style="highlight">120</style>%)
17. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 특별 편성 : 크리스마스의 노동
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].name ; dataList[id=2031121].levelList[level=3].name ; dataList[id=2031121].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 열번째 순록
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].abName ; dataList[id=2031121].levelList[level=3].abName ; dataList[id=2031121].levelList[level=4].abName
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 모든 아군 인격의 [Breath] 횟수 4 증가\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Breath], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] All allied Identities gain +4 [Breath] Count\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Moc bazowa -4 za każdą pękniętą monetę (maks. -12)\n[BeforeAttack] Wszystkie sojusznicze Tożsamości: [Breath] (licznik +4)\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich wrogów, których można namierzyć: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
20. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2031121].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2031121].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
21. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2031121].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2031121].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2031121].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2031121].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2031121].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2031121].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x 5)% (최대 40%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2031121].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2031121].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [OvertimePayDonQuixote] 1 부여
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#2].coindescs[#3].desc ; dataList[id=2031121].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2031121].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [OvertimePayDonQuixote]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: [UnBrokenCoinOnSucceedAttack] Apply 1 [OvertimePayDonQuixote]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [OvertimePayDonQuixote] 1
28. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 이번 턴과 다음 턴에 [IndigoTakeDamageUp] 1, [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=1].coinlist[#2].coindescs[#4].desc ; dataList[id=2031121].levelList[level=3].coinlist[#2].coindescs[#4].desc ; dataList[id=2031121].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [IndigoTakeDamageUp], [AmberTakeDamageUp]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [IndigoTakeDamageUp] = 오만 취약 / Pride Fragility; [AmberTakeDamageUp] = 나태 취약 / Sloth Fragility
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [IndigoTakeDamageUp] and 1 [AmberTakeDamageUp] this turn and next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada w tej i następnej turze: [IndigoTakeDamageUp] 1, [AmberTakeDamageUp] 1
29. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [Breath] 위력과 모든 공격 대상의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 3)</style>\n\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 모든 아군 인격의 [Breath] 횟수 4 증가\n<style="highlight">[BeforeAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하고, 피해량 +20%</style>\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=3].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Vibration], [BeforeAttack], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Clash Power +1 for every 6 ([Breath] Potency on self + total sum of [Vibration] Potency on all targets) (max 3)</style>\n\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] All allied Identities gain +4 [Breath] Count\n<style="highlight">[BeforeAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency to deal +20% damage</style>\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Siła starcia +1 za każde 6 sumy mocy efektu [Breath] na sobie i mocy efektu [Vibration] wszystkich celów (maks. 3)</style>\n\n[BeforeAttack] Moc bazowa -4 za każdą pękniętą monetę (maks. -12)\n[BeforeAttack] Wszystkie sojusznicze Tożsamości: [Breath] (licznik +4)\n<style="highlight">[BeforeAttack] Jeśli moc efektu [Breath] na sobie wynosi co najmniej 30, zużywa 10 mocy [Breath]: obrażenia +20%</style>\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich namierzalnych wrogów: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
30. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 2 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x <style="highlight">10</style>)% (최대 <style="highlight">80</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 위력과 모든 공격 대상의 [Vibration] 위력의 합 6당, 합 위력 +1 (최대 <style="highlight">4</style>)\n\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -12)\n[BeforeAttack] 모든 아군 인격의 [Breath] 횟수 4 증가\n[BeforeAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하고, 피해량 +20%\n\n[EndSkill] 모든 아군 인격과 대상 지정 가능한 모든 적에게 [OvertimePayDonQuixote] 2 부여 (집중 전투면, 부위로 판정)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=4].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Vibration], [BeforeAttack], [EndSkill], [OvertimePayDonQuixote]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium
   EN: [CantIdentify]\nTargets randomly\nClash Power +1 for every 6 ([Breath] Potency on self + total sum of [Vibration] Potency on all targets) (max <style="highlight">4</style>)\n\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -12)\n[BeforeAttack] All allied Identities gain +4 [Breath] Count\n[BeforeAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency to deal +20% damage\n\n[EndSkill] Apply 2 [OvertimePayDonQuixote] on all allied Identities and all targetable enemies (in Focused Encounters, Parts)
   PL: [CantIdentify]\nAtakuje losowy cel\nSiła starcia +1 za każde 6 sumy mocy efektu [Breath] na sobie i mocy efektu [Vibration] wszystkich celów (maks. <style="highlight">4</style>)\n\n[BeforeAttack] Moc bazowa -4 za każdą pękniętą monetę (maks. -12)\n[BeforeAttack] Wszystkie sojusznicze Tożsamości: [Breath] (licznik +4)\n[BeforeAttack] Jeśli moc efektu [Breath] na sobie wynosi co najmniej 30, zużywa 10 mocy [Breath]: obrażenia +20%\n\n[EndSkill] Nakłada na wszystkie sojusznicze Tożsamości i wszystkich wrogów, których można namierzyć: [OvertimePayDonQuixote] 2 (w skupionej walce: na części)
33. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 2 — opis] 메인 타겟에게 가하는 피해량 +(자신이 전장에 있던 누적 턴 수 x <style="highlight">20</style>)% (최대 <style="highlight">120</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031121].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Pasywka E.G.O — nazwa] 야근에 필요한 습관적 되새김질
   źródło: Passive_Ego.json :: dataList[id=2031111].name
   limit: do 80 znaków
   EN: Compulsory Habitual Rumination for Late Night Overtime
   PL: Nawykowe Przeżuwanie Niezbędne w Nadgodzinach
36. [Pasywka E.G.O — opis] 전투 시작 시 자신과 같은 소속이면서, 편성 순서가 가장 빠른 아군 인격 3명이 아래 효과 얻음\n- [Breath] 위력 2, [Breath] 횟수 1, 각자 최대 체력의 10%만큼 보호막 얻음\n- 최대 공명 수가 3 이상이면, [OvertimePayDonQuixote] 1, [IndigoResultUp] 1 얻음\n- 이번 전투에서 처음으로 흐트러지면, 자신의 최대 체력의 40%만큼 보호막 얻음 (강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2031111].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [OvertimePayDonQuixote], [IndigoResultUp]
   znaczenie tagów: [Breath] = 호흡 / Poise; [OvertimePayDonQuixote] = 휴일근로수당 / Holiday Shift Premium; [IndigoResultUp] = 오만 위력 증가 / Pride Power Up
   EN: Combat Start: 3 allied Identities with the earliest Deployment Order that share a Trait Keyword with this unit gain the following effects:\n- Gain 2 [Breath] Potency, +1 [Breath] Count, and Shield equal to 10% of their respective max HP\n- At 3+ highest Reson., gain 1 [OvertimePayDonQuixote] and 1 [IndigoResultUp]\n- When Staggered for the first time in this Encounter, gain Shield equal to 40% of its max HP (excluding forced Staggers)
   PL: Na początku walki 3 sojusznicze Tożsamości z tej samej frakcji, najwcześniejsze w składzie, zyskują:\n- [Breath] (moc 2, licznik +1) i Tarczę równą 10% maks. HP każdej\n- Przy najwyższym rezonansie co najmniej 3: [OvertimePayDonQuixote] 1, [IndigoResultUp] 1\n- Przy pierwszym przełamaniu w tej walce: Tarcza równa 40% maks. HP (nie dotyczy przełamania wymuszonego)
37. [Głos E.G.O [battle_awaken_20311_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_1].desc
   limit: do 120 znaków
   EN: E.G.O Activation
   PL: Aktywacja E.G.O
38. [Głos E.G.O [battle_awaken_20311_1] (E.G.O Activation)] 후우…! 바쁘다, 바빠! 오옷, 저것도 선물 포장인가? 이렇게, 저렇게…! 자, 완성!
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Phew...! I'faith, what an unrelentingly busy day it is! Ah, is that yet another gift to box?\nA wrapping here, a ribbon there...! And lo, 'tis done!
   PL: Fuu…! Roboty huk, huk roboty! Ooo, czyżby i to było pakowaniem prezentu? Tak o, i tak o…! Proszę, gotowe!
39. [Głos E.G.O [battle_awaken_20311_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_2].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Głos E.G.O [battle_awaken_20311_2] (E.G.O Activation)] 후우…! 바쁘다, 바빠! 오옷, 저것도 선물 포장인가?
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Phew...! I'faith, what an unrelentingly busy day it is!\nAh, is that yet another gift to box?
   PL: Fuu…! Roboty huk, huk roboty! Ooo, czyżby i to było pakowaniem prezentu?
41. [Głos E.G.O [battle_awaken_20311_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_3].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Głos E.G.O [battle_awaken_20311_3] (E.G.O Activation)] 이렇게, 저렇게…! 자, 완성!
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_awaken_20311_3].dlg
   limit: do 120 znaków
   EN: A wrapping here, a ribbon there...! And lo, 'tis done!
   PL: Tak o, i tak o…! Proszę, gotowe!
43. [Głos E.G.O [battle_erosion_20311_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
44. [Głos E.G.O [battle_erosion_20311_1] (E.G.O Corrosion)] 켁… 야근… 컥… 싫…
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_1].dlg
   limit: do 120 znaków
   EN: Kegh... Yay... *choke* no... more... overtime...
   PL: Khe… nadgodziny… kh… nie cier…
45. [Głos E.G.O [battle_erosion_20311_1-01] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_1-01].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Głos E.G.O [battle_erosion_20311_1-01] (E.G.O Corrosion)] …왜, 왜! 죽으면 휴일에 쉴 수 있었는데!!!
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_1-01].dlg
   limit: do 120 znaków
   EN: ... Fie! FIE!! I could have perished and taken time off this holiday!!!
   PL: …Czemu, czemu! Gdybym umarła, mogłabym odpocząć w święto!!!
47. [Głos E.G.O [battle_erosion_20311_2] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_2].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Głos E.G.O [battle_erosion_20311_2] (E.G.O Corrosion)] 켁… 야근… 컥… 싫…
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_2].dlg
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Głos E.G.O [battle_erosion_20311_2-01] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_2-01].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Głos E.G.O [battle_erosion_20311_2-01] (E.G.O Corrosion)] …왜, 왜! 죽으면 휴일에 쉴 수 있었는데!!!
   źródło: EGOVoiceDig/Voice_EGO_DonQuixote_3.json :: dataList[id=battle_erosion_20311_2-01].dlg
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## E.G.O [20510] Hollow (구멍) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20510`

51. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] 이 코인은 메인 타겟만 공격함
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin attacks only the main target
   PL: Ta moneta atakuje tylko główny cel
52. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] 이 코인은 메인 타겟만 공격함<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: This Coin attacks only the main target
   PL: Ta moneta atakuje tylko główny cel<style="highlight"></style>

## E.G.O [21207] Solemn Lament (엄숙한 애도) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21207`

53. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상을 공격함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n, [SinkingWhite]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always attacks the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze atakuje główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia danej monety dotyczą tylko wybranego wyżej celu.\nGdy efekt tej umiejętności nakłada [SinkingWhite], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl. (Osobny rzut za każdy punkt [SinkingWhite])
54. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상을 공격함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)\n<style="highlight">[EndSkill] (적중한 3코인 수 x 2)만큼 정신력 회복</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=3].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SinkingWhite], [EndSkill]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always attacks the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n<style="highlight">[EndSkill] Heal (# of Coin 3 hits x 2) SP</style>
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze atakuje główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia danej monety dotyczą tylko wybranego wyżej celu.\nGdy efekt tej umiejętności nakłada [SinkingWhite], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl. (Osobny rzut za każdy punkt [SinkingWhite])\n<style="highlight">[EndSkill] Odzyskuje Poczytalność równą (liczba trafień monetą 3 x 2)</style>
55. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상을 공격함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)\n[EndSkill] <style="highlight">(적중한 3코인 수 x 3)</style>만큼 정신력 회복
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SinkingWhite], [EndSkill]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always attacks the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n[EndSkill] Heal <style="highlight">(# of Coin 3 hits x 3)</style> SP
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze atakuje główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia danej monety dotyczą tylko wybranego wyżej celu.\nGdy efekt tej umiejętności nakłada [SinkingWhite], z szansą równą szansie na orła nakłada Martwy Motyl, w przeciwnym razie Żywy Motyl. (Osobny rzut za każdy punkt [SinkingWhite])\n[EndSkill] Odzyskuje Poczytalność równą <style="highlight">(liczba trafień monetą 3 x 3)</style>

## E.G.O (dodatkowe): Passive_Ego
- plik gry: `Passive_Ego.json`

56. [E.G.O (dodatkowe) [50011] — nazwa] 성탄절 선물과 크리스마스 트리와 우는 아이
   źródło: Passive_Ego.json :: dataList[id=50011].name
   limit: do 70 znaków
   EN: Holiday Gifts, Christmas Trees, and a Bawling Child
   PL: Świąteczne prezenty, choinka i płaczące dziecko
57. [E.G.O (dodatkowe) [50011] — opis] [SynergyActivationConditions]\n[SynergyActivationConditions_OvertimeReindeer]을 만족한 홀리데이 E.G.O, 크리스마스 악몽 E.G.O, 특별 편성 : 크리스마스의 노동 E.G.O가 편성된 수에 따라 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n[SynergyActivationEffect]\n(2)\n[SynergyActivationConditions_OvertimeReindeer]을 만족한 E.G.O 스킬이 편성된 수 1당, 해당 E.G.O 스킬로 메인 타겟에게 가하는 피해량 +(40/코인 수)% (최대 (200/코인 수)%, 소수점 버림)
   źródło: Passive_Ego.json :: dataList[id=50011].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [SynergyActivationConditions], [SynergyActivationConditions_OvertimeReindeer], [SynergyActivationEffect]
   znaczenie tagów: [SynergyActivationConditions] = [발동 조건] / [Activation Conditions]; [SynergyActivationConditions_OvertimeReindeer] = 시너지 발동 조건 / Synergy Activation Condition; [SynergyActivationEffect] = [발동 효과] / [Activation Effects]
   EN: [SynergyActivationConditions]\nActivate the following effects based on the number of equipped Holiday E.G.O, Christmas Nightmare E.G.O, and TV Special: Christmas Shift E.G.O that meet the conditions stipulated in [SynergyActivationConditions_OvertimeReindeer] (includes Identities not on the field)\n\n[SynergyActivationEffect]\n(2)\nFor every equipped E.G.O that meets the [SynergyActivationConditions_OvertimeReindeer], their respective E.G.O Skills deal +(40 / # of Coins)% damage on the main target (max +(200 / # of Coins)% damage; rounded down)
   PL: [SynergyActivationConditions]\nPoniższe efekty zależą od liczby wystawionych E.G.O Holiday, E.G.O Świąteczny Koszmar i E.G.O Wydanie specjalne: Praca w Święta spełniających [SynergyActivationConditions_OvertimeReindeer] (także Tożsamości niebiorące udziału w walce)\n\n[SynergyActivationEffect]\n(2)\nZa każde wystawione E.G.O spełniające [SynergyActivationConditions_OvertimeReindeer] obrażenia zadawane głównemu celowi jego umiejętnością E.G.O +(40/liczba monet)% (maks. (200/liczba monet)%, z zaokrągleniem w dół)
58. [E.G.O (dodatkowe) [50011] — podsumowanie] (2) [SynergyActivationConditions_OvertimeReindeer]을 만족한 E.G.O 스킬 피해량 증가[TabExplain]
   źródło: Passive_Ego.json :: dataList[id=50011].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [SynergyActivationConditions_OvertimeReindeer], [TabExplain]
   znaczenie tagów: [SynergyActivationConditions_OvertimeReindeer] = 시너지 발동 조건 / Synergy Activation Condition
   EN: (2) E.G.O Skills that meet the [SynergyActivationConditions_OvertimeReindeer] deal more damage
   PL: (2) Większe obrażenia umiejętności E.G.O spełniających [SynergyActivationConditions_OvertimeReindeer][TabExplain]
59. [E.G.O (dodatkowe) [50012] — nazwa] 성탄절 선물과 크리스마스 트리와 우는 아이
   źródło: Passive_Ego.json :: dataList[id=50012].name
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [E.G.O (dodatkowe) [50012] — opis] (3)\n[SynergyActivationConditions_OvertimeReindeer]을 만족한 E.G.O 스킬 공격 종료 시 해당 스킬을 사용한 아군 인격이 다음 턴 시작 시 [ChristmasGiftBox] 1 얻음 (인격별 턴당 1회)\n\n턴 시작 시 아군에게 [ChristmasGiftBox]가 있으면, 대상 지정 가능한 최대 체력이 가장 높은 적 1명에게 [ChristmasCryingChild] 부여 (턴당 1회, 집중 전투면, 부위로 판정)
   źródło: Passive_Ego.json :: dataList[id=50012].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [SynergyActivationConditions_OvertimeReindeer], [ChristmasGiftBox], [ChristmasCryingChild]
   znaczenie tagów: [SynergyActivationConditions_OvertimeReindeer] = 시너지 발동 조건 / Synergy Activation Condition; [ChristmasGiftBox] = 선물 상자 / Gift Box; [ChristmasCryingChild] = 울보 / Crybaby
   EN: (3)\nAt Attack End of an E.G.O Skill that meets the [SynergyActivationConditions_OvertimeReindeer], the allied Identity that used the said Skill gains 1 [ChristmasGiftBox] at the next Turn Start (once per turn per Identity)\n\nTurn Start: If an ally has [ChristmasGiftBox], inflict 1 [ChristmasCryingChild] on 1 targetable enemy that has the highest max HP (once per turn; in Focused Encounters, the part)
   PL: (3)\nPo ataku umiejętnością E.G.O spełniającą [SynergyActivationConditions_OvertimeReindeer] sojusznicza Tożsamość, która jej użyła, na początku następnej tury zyskuje: [ChristmasGiftBox] 1 (1 raz na turę na Tożsamość)\n\nJeśli na początku tury sojusznik ma efekt [ChristmasGiftBox], nakłada na 1 wroga z najwyższym maks. HP, którego można namierzyć: [ChristmasCryingChild] (1 raz na turę, w skupionej walce: na część)
61. [E.G.O (dodatkowe) [50012] — podsumowanie] (3) [SynergyActivationConditions_OvertimeReindeer]을 만족한 E.G.O 스킬 공격 종료 시 다음 턴 시작 시 사용한 아군 인격에게 [ChristmasGiftBox] 부여, 턴 시작 시 아군에게 [ChristmasGiftBox]가 있으면 최대 체력이 가장 높은 적 1명에게 [ChristmasCryingChild] 부여
   źródło: Passive_Ego.json :: dataList[id=50012].summary
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: [SynergyActivationConditions_OvertimeReindeer], [ChristmasGiftBox], [ChristmasCryingChild]
   znaczenie tagów: [SynergyActivationConditions_OvertimeReindeer] = 시너지 발동 조건 / Synergy Activation Condition; [ChristmasGiftBox] = 선물 상자 / Gift Box; [ChristmasCryingChild] = 울보 / Crybaby
   EN: (3) At Attack End of an E.G.O Skill that meets the [SynergyActivationConditions_OvertimeReindeer], apply [ChristmasGiftBox] at the next Turn Start on the allied unit who used the said Skill. If an ally has [ChristmasGiftBox] at Turn Start, inflict [ChristmasCryingChild] on 1 enemy that has the highest max HP
   PL: (3) Po ataku umiejętnością E.G.O spełniającą [SynergyActivationConditions_OvertimeReindeer] użytkownik na początku następnej tury zyskuje: [ChristmasGiftBox]; jeśli na początku tury sojusznik ma efekt [ChristmasGiftBox], wróg z najwyższym maks. HP zyskuje: [ChristmasCryingChild]
62. [E.G.O (dodatkowe) [50013] — nazwa] 성탄절 선물과 크리스마스 트리와 우는 아이
   źródło: Passive_Ego.json :: dataList[id=50013].name
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [E.G.O (dodatkowe) [50013] — opis] (5)\n시너지 (3)의 효과로 얻는 [ChristmasGiftBox]를 1 대신 2 얻음\n\n[ChristmasGiftBox]가 있는 아군 인격이 [ChristmasCryingChild]가 있는 대상에게 스킬 3(E.G.O 스킬 포함)으로 가하는 피해량 +(60/코인 수)% (소수점 버림)\n- 해당 아군이 [PersonalityVibration], [PersonalitySinking], [PersonalityBreath] 중 하나라도 만족하면, 대신 피해량 +(120/코인 수)% (소수점 버림)\n\n[SynergyActivationConditions_OvertimeReindeer]을 만족한 E.G.O 각성 스킬을 전투에서 처음 사용 시 정신력 소모량과 필요한 E.G.O 자원이 절반으로 감소됨 (소수점 버림)
   źródło: Passive_Ego.json :: dataList[id=50013].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n, [ChristmasGiftBox], [ChristmasCryingChild], [PersonalityVibration], [PersonalitySinking], [PersonalityBreath], [SynergyActivationConditions_OvertimeReindeer]
   znaczenie tagów: [ChristmasGiftBox] = 선물 상자 / Gift Box; [ChristmasCryingChild] = 울보 / Crybaby; [PersonalityVibration] = 진동 인격 / Tremor ID; [PersonalitySinking] = 침잠 인격 / Sinking ID; [PersonalityBreath] = 호흡 인격 / Poise ID; [SynergyActivationConditions_OvertimeReindeer] = 시너지 발동 조건 / Synergy Activation Condition
   EN: (5)\nSynergy (3) effects give 2 [ChristmasGiftBox] instead of 1\n\nAllied Identities that have [ChristmasGiftBox], using Skill 3 (including E.G.O Skills), deal +(60 / # of Coins)% damage against targets that have [ChristmasCryingChild] (rounded down)\n- If the said Identity is either a [PersonalityVibration], [PersonalitySinking], or [PersonalityBreath], deal +(120 / # of Coins)% damage instead (rounded down)\n\nHalve the amount of SP and E.G.O resources consumed when using an Awakening Skill of an E.G.O that meets the [SynergyActivationConditions_OvertimeReindeer] for the first time in an Encounter (rounded down)
   PL: (5)\nSynergia (3) daje [ChristmasGiftBox] 2 zamiast 1\n\nObrażenia zadawane umiejętnością 3 (także E.G.O) przez sojuszniczą Tożsamość z efektem [ChristmasGiftBox] celom z efektem [ChristmasCryingChild] +(60/liczba monet)% (z zaokrągleniem w dół)\n- Jeśli ta Tożsamość to [PersonalityVibration], [PersonalitySinking] lub [PersonalityBreath], zamiast tego +(120/liczba monet)% (z zaokrągleniem w dół)\n\nPrzy pierwszym w walce użyciu umiejętności Przebudzenia E.G.O spełniającej [SynergyActivationConditions_OvertimeReindeer] zużycie Poczytalności i potrzebne zasoby E.G.O są o połowę mniejsze (z zaokrągleniem w dół)
64. [E.G.O (dodatkowe) [50013] — podsumowanie] (5) [ChristmasCryingChild]가 있는 대상에게 스킬 3(E.G.O 스킬 포함)으로 가하는 피해량 증가[TabExplain], 처음 사용하는 E.G.O 각성 스킬의 정신력 소모량과 필요한 E.G.O 자원 절반 감소
   źródło: Passive_Ego.json :: dataList[id=50013].summary
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: [ChristmasCryingChild], [TabExplain]
   znaczenie tagów: [ChristmasCryingChild] = 울보 / Crybaby
   EN: (5) Deal more damage using Skill 3 (including E.G.O Skills) against targets that have [ChristmasCryingChild]; when using an E.G.O Awakening Skill for the first time in an Encounter, halve the amount of SP and E.G.O resources consumed
   PL: (5) Większe obrażenia umiejętności 3 (także E.G.O) przeciw celom z efektem [ChristmasCryingChild][TabExplain]; przy pierwszym użyciu Przebudzenia E.G.O koszt Poczytalności i zasobów mniejszy o połowę
