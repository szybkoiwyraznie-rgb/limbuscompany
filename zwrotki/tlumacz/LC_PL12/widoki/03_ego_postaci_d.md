# E.G.O Grzeszników — karty, Przebudzenie, Korozja, pasywki i kwestie (część d) — Limbus Company

Każde E.G.O zgrupowane razem: nazwa i opis ekwipunku, umiejętność Przebudzenia (Awakening), umiejętność Korozji (Corrosion), pasywka oraz kwestie głosowe.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## E.G.O [21104] Sunshower (여우비) — Outis
- postać: Outis (오티스) · ID E.G.O: `21104`

1. [Karta E.G.O — nazwa] 여우비
   źródło: Egos.json :: dataList[id=21104].name
   limit: do 40 znaków
   EN: Sunshower
   PL: Ślepy Deszcz
2. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21104].desc
   limit: do 120 znaków
   EN: Outis’s E.G.O Gear
   PL: E.G.O: Outis
3. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 여우비
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=1].name ; dataList[id=2110411].levelList[level=3].name ; dataList[id=2110411].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 떠돌이 여우
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=1].abName ; dataList[id=2110411].levelList[level=3].abName ; dataList[id=2110411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Drifting Fox
   PL: Włóczęga Lis
5. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 호흡 횟수 4 증가
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Breath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise
   EN: [BeforeAttack] Gain +4 [Breath] Count
   PL: [BeforeAttack] Zyskuje: Oddech (licznik +4)
6. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
7. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]
   PL: [CriticalOnSucceedAttack] Wywołuje: Wybuch Drżenia
8. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 호흡 횟수 6 증가
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Breath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise
   EN: [BeforeAttack] Gain +6 [Breath] Count
   PL: [BeforeAttack] Zyskuje: Oddech (licznik +6)
9. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 4
10. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 진동 폭발. 침잠 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; Inflict +2 [Sinking] Count
   PL: [CriticalOnSucceedAttack] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +2)
12. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 호흡 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Breath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise
   EN: [BeforeAttack] Gain +7 [Breath] Count
   PL: [BeforeAttack] Zyskuje: Oddech (licznik +7)
13. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 6 부여
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 6 [Sinking]
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 6
14. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 3
15. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 진동 폭발. 침잠 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2110411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; Inflict +3 [Sinking] Count
   PL: [CriticalOnSucceedAttack] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +3)
16. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 여우비
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=1].name ; dataList[id=2110421].levelList[level=3].name ; dataList[id=2110421].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 떠돌이 여우
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=1].abName ; dataList[id=2110421].levelList[level=3].abName ; dataList[id=2110421].levelList[level=4].abName
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n[BeforeAttack] 호흡 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Breath]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise
   EN: [CantIdentify]\nTargets the unit with the least HP\n[BeforeAttack] Gain +5 [Breath] Count
   PL: [CantIdentify]\nAtakuje cel z najniższym HP\n[BeforeAttack] Zyskuje: Oddech (licznik +5)
19. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격\n[BeforeAttack] 호흡 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=3].desc ; dataList[id=2110421].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Breath]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise
   EN: [CantIdentify]\nTargets the unit with the least HP\n[BeforeAttack] Gain +7 [Breath] Count
   PL: [CantIdentify]\nAtakuje cel z najniższym HP\n[BeforeAttack] Zyskuje: Oddech (licznik +7)
22. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 파열 4 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 4
24. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] 진동 폭발. 침잠 횟수, 파열 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Sinking], [Burst]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Sinking] = 침잠 / Sinking; [Burst] = 파열 / Rupture
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; Inflict +2 [Sinking] Count and [Burst] Count
   PL: [CriticalOnSucceedAttack] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +2), Rozerwanie (licznik +2)
26. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 6 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 파열 6 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 6 [Burst]
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 6
28. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] 진동 폭발. 침잠 횟수, 파열 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2110421].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Sinking], [Burst]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Sinking] = 침잠 / Sinking; [Burst] = 파열 / Rupture
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; Inflict +3 [Sinking] Count and [Burst] Count
   PL: [CriticalOnSucceedAttack] Wywołuje: Wybuch Drżenia. Nakłada: Zatonięcie (licznik +3), Rozerwanie (licznik +3)
30. [Pasywka E.G.O — nazwa] 사냥의 호흡
   źródło: Passive_Ego.json :: dataList[id=2110411].name
   limit: do 40 znaków
   EN: Breath of the Hunt
   PL: Oddech łowów
31. [Pasywka E.G.O — opis] 합 종료 시 호흡 2를 얻음\n흐트러짐 상태가 되면 보호 2를 얻고, 흐트러짐 상태에서 돌아올 때 호흡 5를 얻음
   źródło: Passive_Ego.json :: dataList[id=2110411].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Protection]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Protection] = 보호 / Protection
   EN: After a clash, gain 2 [Breath]\nWhen staggered, gain 2 [Protection]; when recovering from stagger, gain 5 [Breath]
   PL: Po starciu zyskuje: Oddech 2\nW stanie przełamania zyskuje: Ochrona 2; po wyjściu z niego: Oddech 5
32. [Głos E.G.O [battle_awaken_21104_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21104_1].desc
   limit: do 120 znaków
   EN: E.G.O Activation
   PL: Aktywacja E.G.O
33. [Głos E.G.O [battle_awaken_21104_1] (E.G.O Activation)] 쓸데 없는 관심은… 필요 없다!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21104_1].dlg
   limit: do 120 znaków
   EN: I don't need... any pointless attention!
   PL: Obejdzie się… bez zbędnej troski!
34. [Głos E.G.O [battle_erosion_21104_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21104_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
35. [Głos E.G.O [battle_erosion_21104_1] (E.G.O Corrosion)] 이번에는, 떠나지 마라…
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21104_1].dlg
   limit: do 120 znaków
   EN: Don't—leave me this time...
   PL: Tym razem… nie odchodź…

## E.G.O [21105] Holiday (홀리데이) — Outis
- postać: Outis (오티스) · ID E.G.O: `21105`

36. [Karta E.G.O — nazwa] 홀리데이
   źródło: Egos.json :: dataList[id=21105].name
   limit: do 40 znaków
   EN: Holiday
   PL: Holiday
37. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21105].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 홀리데이
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].name ; dataList[id=2110511].levelList[level=3].name ; dataList[id=2110511].levelList[level=4].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 산돌프
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].abName ; dataList[id=2110511].levelList[level=3].abName ; dataList[id=2110511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sandolph
   PL: Sandolph
40. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
41. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 2명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 2 allies with the least SP
   PL: [EndSkill] Nakłada na 2 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1
42. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 2명의 정신력 20 회복
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 20 SP for 2 allies with the least SP
   PL: [EndSkill] 2 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności
43. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 3명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 3 allies with the least SP
   PL: [EndSkill] Nakłada na 3 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1
44. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 3명의 정신력 20 회복
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 20 SP for 3 allies with the least SP
   PL: [EndSkill] 3 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności
45. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 4명에게 가장 높은 공명 속성의 피해량 증가를 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Apply 1 'Damage Up' for the Affinity with the highest Resonance count to 4 allies with the least SP
   PL: [EndSkill] Nakłada na 4 sojuszników z najniższą obecnie Poczytalnością: Wzrost Obrażeń od typu o najwyższym rezonansie 1
46. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EndSkill] 현재 정신력이 가장 낮은 아군 4명의 정신력 20 회복
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 20 SP for 4 allies with the least SP
   PL: [EndSkill] 4 sojuszników z najniższą obecnie Poczytalnością odzyskuje 20 pkt Poczytalności
47. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 홀리데이
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].name ; dataList[id=2110521].levelList[level=3].name ; dataList[id=2110521].levelList[level=4].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 산돌프
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].abName ; dataList[id=2110521].levelList[level=3].abName ; dataList[id=2110521].levelList[level=4].abName
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 체력이 최대 체력의 10%만큼 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].desc ; dataList[id=2110521].levelList[level=3].desc ; dataList[id=2110521].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] This unit loses 10% HP
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] HP -10% maks. HP
50. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 10 피해
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 10 SP
   PL: [OnSucceedAttack] Zadaje celowi 10 pkt obrażeń Poczytalności
51. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 가장 높은 공명 속성의 취약을 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Inflict 1 Fragility to the Affinity with the highest Resonance count
   PL: [OnSucceedAttackTail] Nakłada: Podatność na typ o najwyższym rezonansie 1
53. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 가장 높은 공명 속성의 취약을 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Inflict 2 Fragility for the Affinity with the highest Resonance count
   PL: [OnSucceedAttackTail] Nakłada: Podatność na typ o najwyższym rezonansie 2
54. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [EndSkillTail] 가장 높은 공명 속성의 피해량 증가를 1 얻음
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]
   EN: [EndSkillTail] Gain 1 'Damage Up' to the Affinity with the highest Resonance count
   PL: [EndSkillTail] Zyskuje: Wzrost Obrażeń od typu o najwyższym rezonansie 1
55. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 가장 높은 공명 속성의 취약을 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragility for the Affinity with the highest Resonance count
   PL: [OnSucceedAttack] Nakłada: Podatność na typ o najwyższym rezonansie 2
56. [Pasywka E.G.O — nazwa] 평등한 선물
   źródło: Passive_Ego.json :: dataList[id=2110511].name
   limit: do 40 znaków
   EN: Fair Presents
   PL: Sprawiedliwe prezenty
57. [Pasywka E.G.O — opis] 자신을 제외한 아군에게 스킬, 코인 효과로 긍정적인 버프를 부여할 때 무작위 적 1명에게 화상, 출혈, 진동, 파열, 침잠 중 무작위 효과 1개의 위력 1 부여 (턴 당 최대 5회 발동. 적 1명 당 최대 5회 부여 가능, 환상체의 경우 무작위 부위에 부여됨.)
   źródło: Passive_Ego.json :: dataList[id=2110511].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: When applying positive effects to other allies with Skill effects or Coin effects, randomly select one of the following effects: [Combustion], [Laceration], [Vibration], [Burst], or [Sinking].\nThen, inflict 1 Potency of the selected effect to 1 random enemy. (Activates 5 times per Turn. Can be applied up to 5 times per enemy. For abnormalities, applied to a random Part.)
   PL: Gdy efektem umiejętności lub monety nakłada na innego sojusznika pozytywne wzmocnienie, nakłada na 1 losowego wroga moc 1 losowego efektu: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (maks. 5 razy na turę; maks. 5 razy na wroga; u Anomalii: na losową część).
58. [Głos E.G.O [battle_awaken_21105_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21105_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Głos E.G.O [battle_awaken_21105_1] (E.G.O Activation)] 네 놈의 덧없는 분노를 담아… 이 선물을 퍼부어주도록 하지.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21105_1].dlg
   limit: do 120 znaków
   EN: I'll stuff your futile wrath in this gift sack... and hurl it right back at your face.
   PL: Zapakuję twój marny gniew… i obrzucę cię tym prezentem.
60. [Głos E.G.O [battle_erosion_21105_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21105_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Głos E.G.O [battle_erosion_21105_1] (E.G.O Corrosion)] 우는 아이도… 선물을… 줬으면서…!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21105_1].dlg
   limit: do 120 znaków
   EN: Even crying, pouting kids... got the presents...!
   PL: Nawet płaczące dzieci… dostały prezenty…!

## E.G.O [21106] Binds (구속) — Outis
- postać: Outis (오티스) · ID E.G.O: `21106`

62. [Karta E.G.O — nazwa] 구속
   źródło: Egos.json :: dataList[id=21106].name
   limit: do 40 znaków
   EN: Binds
   PL: Więzy
63. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21106].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 구속
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].name ; dataList[id=2110611].levelList[level=3].name ; dataList[id=2110611].levelList[level=4].name
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 묶인 왕
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].abName ; dataList[id=2110611].levelList[level=3].abName ; dataList[id=2110611].levelList[level=4].abName
   limit: do 40 znaków
   EN: The King in Binds
   PL: Spętany Król
66. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: [BeforeAttack] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
67. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
68. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationCrack]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2110611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationCrack], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationCrack] = 진동 - 균열 / Tremor - Fracture; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationCrack]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCrack])
69. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2110611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110611].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]
70. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 50% 증가\n[EndSkill] 3턴 동안 턴 종료 시 정신력 9 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=3].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [VibrationExplosion], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50%\n[EndSkill] For 3 turns, lose 9 SP at Turn End
   PL: [BeforeAttack] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)\nPrzy [VibrationExplosion] obrażenia przełamania +50%\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -9
71. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
72. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 100% 증가\n[EndSkill] 3턴 동안 턴 종료 시 정신력 8 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [VibrationExplosion], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 100%\n[EndSkill] For 3 turns, lose 8 SP at Turn End
   PL: [BeforeAttack] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)\nPrzy [VibrationExplosion] obrażenia przełamania +100%\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -8
73. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 6 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 6 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 6
74. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 구속
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].name ; dataList[id=2110621].levelList[level=3].name ; dataList[id=2110621].levelList[level=4].name
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 묶인 왕
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].abName ; dataList[id=2110621].levelList[level=3].abName ; dataList[id=2110621].levelList[level=4].abName
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)
77. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110621].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
79. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationCrack]로 [Switch_Vibration]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2110621].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 50% 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=3].desc ; dataList[id=2110621].levelList[level=4].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [VibrationExplosion]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50%
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o (wyższy z rezonansów Pychy i Lenistwa - 2) (maks. 2)\nPrzy [VibrationExplosion] obrażenia przełamania +50%
82. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttackTail] [VibrationExplosion]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttackTail] Trigger [VibrationExplosion]
   PL: [OnSucceedAttackTail] Wywołuje: [VibrationExplosion]
84. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion]<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=3].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]<style="highlight"></style>
85. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 6 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
87. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttackTail] [VibrationExplosion]<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackTail], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttackTail] Trigger [VibrationExplosion]<style="highlight"></style>
   PL: [OnSucceedAttackTail] Wywołuje: [VibrationExplosion]<style="highlight"></style>
88. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=4].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Pasywka E.G.O — nazwa] 성대한 환대
   źródło: Passive_Ego.json :: dataList[id=2110611].name
   limit: do 40 znaków
   EN: Grand Welcome
   PL: Wystawne Powitanie
90. [Pasywka E.G.O — opis] 자신의 공격 종료 시 대상이 흐트러짐 상태가 되었거나 사망하였으면, 오만 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 1종 +1 (턴 당 최대 3회 발동)
   źródło: Passive_Ego.json :: dataList[id=2110611].desc
   limit: do 220 znaków
   EN: Attack End: If the target this unit attacked is Staggered or defeated, gain +1 Pride E.G.O resource and +1 E.G.O resource for 1 other random Affinity (3 times per turn)
   PL: Po własnym ataku, jeśli cel został przełamany lub zginął: zasoby E.G.O Pychy +1 i losowego innego typu +1 (maks. 3 razy na turę)
91. [Głos E.G.O [battle_awaken_21106_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21106_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Głos E.G.O [battle_awaken_21106_1] (E.G.O Activation)] 지겹군… 이 몸이 직접 손봐야겠느냐?
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21106_1].dlg
   limit: do 120 znaków
   EN: How insipid... Must I deal with it myself?
   PL: Nużące… Czyżbym musiała zająć się tym osobiście?
93. [Głos E.G.O [battle_erosion_21106_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21106_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
94. [Głos E.G.O [battle_erosion_21106_1] (E.G.O Corrosion)] 감히… 권위에 도전하는가?!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21106_1].dlg
   limit: do 120 znaków
   EN: You dare... challenge my authority?!
   PL: Śmiesz… podważać moją władzę?!

## E.G.O [21107] Dimension Shredder (차원찢개) — Outis
- postać: Outis (오티스) · ID E.G.O: `21107`

95. [Karta E.G.O — nazwa] 차원찢개
   źródło: Egos.json :: dataList[id=21107].name
   limit: do 40 znaków
   EN: Dimension Shredder
   PL: Rozdzieracz Wymiarów
96. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21107].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 차원찢개
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].name ; dataList[id=2110711].levelList[level=3].name ; dataList[id=2110711].levelList[level=4].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 길 잃은 승객
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].abName ; dataList[id=2110711].levelList[level=3].abName ; dataList[id=2110711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer
99. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 1 증가\n[BeforeAttack] 보유한 [Charge] 횟수가 10 미만일 때, 최대 체력의 15%만큼 체력을 소모하여 [Charge] 횟수를 10 얻음 (이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +1% (최대 10%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[BeforeAttack] At less than 10 [Charge] Count, consume 15% HP to gain +10 [Charge] Count (this damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +1% damage for every [Charge] Count consumed (max 10%)
   PL: [BeforeAttack] Przy najwyższym rezonansie co najmniej 4: waga ataku +1\n[BeforeAttack] Gdy [Charge] ma licznik poniżej 10, traci HP równe 15% maks. HP i zyskuje: [Charge] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +1% za punkt efektu [Charge] (maks. 10%)
100. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 1)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict ([Charge] - 1) [DimensionRift] (max 1)
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] o wartości ([Charge] - 1) (maks. 1)
101. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Charge]만큼 다음 턴에 [Agility] 1, [ChargeLoad] 1 얻음 (한 스킬당 최대 1)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge], [Agility], [ChargeLoad]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste; [ChargeLoad] = 부하 / Load
   EN: [OnSucceedAttack] Gain 1 [Agility] and 1 [ChargeLoad] next turn for every [Charge] (max 1 of each per Skill)
   PL: [OnSucceedAttack] Za wartość [Charge] zyskuje na następną turę: [Agility] 1, [ChargeLoad] 1 (maks. 1/umiejętność)
102. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [EnemyKill] [Charge] 횟수 2 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Charge]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Charge] = 충전 / Charge
   EN: [EnemyKill] Gain +2 [Charge] Count
   PL: [EnemyKill] Zyskuje: [Charge] (licznik +2)
103. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 최대 공명이 <style="highlight">3</style> 이상이면, 공격 가중치 1 증가\n[BeforeAttack] 보유한 [Charge] 횟수가 10 미만일 때, 최대 체력의 15%만큼 체력을 소모하여 [Charge] 횟수를 10 얻음 (이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +1% (최대 <style="highlight">20</style>%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] At <style="highlight">3</style>+ highest Reson., gain +1 Atk Weight\n[BeforeAttack] At less than 10 [Charge] Count, consume 15% HP to gain +10 [Charge] Count (this damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +1% damage for every [Charge] Count consumed (max <style="highlight">20</style>%)
   PL: [BeforeAttack] Przy najwyższym rezonansie co najmniej <style="highlight">3</style>: waga ataku +1\n[BeforeAttack] Gdy [Charge] ma licznik poniżej 10, traci HP równe 15% maks. HP i zyskuje: [Charge] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +1% za punkt efektu [Charge] (maks. <style="highlight">20</style>%)
104. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 <style="highlight">2</style>)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict ([Charge] - 1) [DimensionRift] (max <style="highlight">2</style>)
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] o wartości ([Charge] - 1) (maks. <style="highlight">2</style>)
105. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Charge]만큼 다음 턴에 [Agility] 1, [ChargeLoad] 1 얻음 (한 스킬당 최대 <style="highlight">2</style>)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [Agility], [ChargeLoad]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste; [ChargeLoad] = 부하 / Load
   EN: [OnSucceedAttack] Gain 1 [Agility] and 1 [ChargeLoad] next turn for every [Charge] (max <style="highlight">2</style> of each per Skill)
   PL: [OnSucceedAttack] Za wartość [Charge] zyskuje na następną turę: [Agility] 1, [ChargeLoad] 1 (maks. <style="highlight">2</style>/umiejętność)
106. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [EnemyKill] [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110711].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill], [Charge]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Charge] = 충전 / Charge
   EN: [EnemyKill] Gain +2 [Charge] Count<style="highlight"></style>
   PL: [EnemyKill] Zyskuje: [Charge] (licznik +2)<style="highlight"></style>
107. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] <style="highlight">(최대 공명 수 - 2)만큼</style> 공격 가중치 증가 <style="highlight">(최대 2)</style>\n[BeforeAttack] 보유한 [Charge] 횟수가 10 미만일 때, 최대 체력의 <style="highlight">10</style>%만큼 체력을 소모하여 [Charge] 횟수를 10 얻음 (이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +1% (최대 <style="highlight">30</style>%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain <style="highlight">(highest Reson. - 2)</style> Atk Weight <style="highlight">(max 2)</style>\n[BeforeAttack] At less than 10 [Charge] Count, consume <style="highlight">10</style>% HP to gain +10 [Charge] Count (this damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +1% damage for every [Charge] Count consumed (max <style="highlight">30</style>%)
   PL: [BeforeAttack] Waga ataku +<style="highlight">(najwyższy rezonans - 2)</style> <style="highlight">(maks. 2)</style>\n[BeforeAttack] Gdy [Charge] ma licznik poniżej 10, traci HP równe <style="highlight">10</style>% maks. HP i zyskuje: [Charge] (licznik +10) (nie obniża HP do 0; zaokrągla w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +1% za punkt efektu [Charge] (maks. <style="highlight">30</style>%)
108. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 2)<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict ([Charge] - 1) [DimensionRift] (max 2)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] o wartości ([Charge] - 1) (maks. 2)<style="highlight"></style>
109. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Charge]만큼 다음 턴에 [Agility] 1, [ChargeLoad] 1 얻음 (한 스킬당 최대 <style="highlight">3</style>)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110711].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [Agility], [ChargeLoad]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste; [ChargeLoad] = 부하 / Load
   EN: [OnSucceedAttack] Gain 1 [Agility] and 1 [ChargeLoad] next turn for every [Charge] (max <style="highlight">3</style> of each per Skill)
   PL: [OnSucceedAttack] Za wartość [Charge] zyskuje na następną turę: [Agility] 1, [ChargeLoad] 1 (maks. <style="highlight">3</style>/umiejętność)
110. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 차원찢개
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].name ; dataList[id=2110721].levelList[level=3].name ; dataList[id=2110721].levelList[level=4].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 길 잃은 승객
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].abName ; dataList[id=2110721].levelList[level=3].abName ; dataList[id=2110721].levelList[level=4].abName
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 1 증가\n[BeforeAttack] 보유한 [Charge] 횟수가 최대치 미만일 때, 최대 체력의 (부족한 [Charge] 횟수 X 1.5)%만큼 체력을 소모하여 [Charge] 횟수를 최대치까지 얻음 (최대 [Charge] 횟수 획득량 : 30.  이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +2% (최대 20%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[BeforeAttack] At less than maximum [Charge] Count, consume (missing [Charge] Count x 1.5)% HP to gain up to max [Charge] Count (max [Charge] Count obtainable from this effect: 30. This damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +2% damage for every [Charge] Count consumed (max 20%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie co najmniej 4: waga ataku +1\n[BeforeAttack] Jeśli [Charge] ma licznik poniżej maksimum, traci HP równe (brakujący licznik [Charge] x 1,5)% maks. HP i zyskuje: [Charge] (licznik do maksimum) (maks. zysk efektu [Charge]: 30. Te obrażenia nie obniżają HP do 0; z zaokrągleniem w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +2% za punkt efektu [Charge] (maks. 20%)
113. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 2)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict ([Charge] - 1) [DimensionRift] (max 2)
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] o wartości ([Charge] - 1) (maks. 2)
114. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Charge]만큼 다음 턴에 [Agility] 1, [ChargeLoad] 1 얻음 (한 스킬당 최대 2)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110721].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge], [Agility], [ChargeLoad]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste; [ChargeLoad] = 부하 / Load
   EN: [OnSucceedAttack] Gain 1 [Agility] and 1 [ChargeLoad] next turn for every [Charge] (max 2 of each per Skill)
   PL: [OnSucceedAttack] Za wartość [Charge] zyskuje na następną turę: [Agility] 1, [ChargeLoad] 1 (maks. 2/umiejętność)
115. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [EnemyKill] [Charge] 횟수 2 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 1 증가\n[BeforeAttack] 보유한 [Charge] 횟수가 최대치 미만일 때, 최대 체력의 (부족한 [Charge] 횟수 X <style="highlight">1.2</style>)%만큼 체력을 소모하여 [Charge] 횟수를 최대치까지 얻음 (최대 [Charge] 횟수 획득량 : 30.  이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +2% (최대 <style="highlight">40</style>%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[BeforeAttack] At less than maximum [Charge] Count, consume (missing [Charge] Count x <style="highlight">1.2</style>)% HP to gain up to max [Charge] Count (max [Charge] Count obtainable from this effect: 30. This damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +2% damage for every [Charge] Count consumed (max <style="highlight">40</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie co najmniej 4: waga ataku +1\n[BeforeAttack] Jeśli [Charge] ma licznik poniżej maksimum, traci HP równe (brakujący licznik [Charge] x <style="highlight">1,2</style>)% maks. HP i zyskuje: [Charge] (licznik do maksimum) (maks. zysk efektu [Charge]: 30. Te obrażenia nie obniżają HP do 0; z zaokrągleniem w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +2% za punkt efektu [Charge] (maks. <style="highlight">40</style>%)
117. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 2)<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [EnemyKill] [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110721].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] <style="highlight">(최대 공명 수 - 2)만큼</style> 공격 가중치 증가 <style="highlight">(최대 2)</style>\n[BeforeAttack] 보유한 [Charge] 횟수가 최대치 미만일 때, 최대 체력의 <style="highlight">(부족한 [Charge] 횟수)%</style>만큼 체력을 소모하여 [Charge] 횟수를 최대치까지 얻음 (최대 [Charge] 횟수 획득량 : 30.  이 피해로 체력이 0이 되지않음, 소수점 버림)\n[BeforeAttack] [Charge] 횟수를 최대 40 소모하여 소모한 [Charge] 횟수당 피해량 +2% (최대 <style="highlight">60</style>%)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain <style="highlight">(highest Reson. - 2)</style> Atk Weight <style="highlight">(max 2)</style>\n[BeforeAttack] At less than maximum [Charge] Count, consume <style="highlight">(missing [Charge] Count)%</style> HP to gain up to max [Charge] Count (max [Charge] Count obtainable from this effect: 30. This damage does not reduce this unit's HP to 0; rounded down)\n[BeforeAttack] Consume up to 40 [Charge] Count and deal +2% damage for every [Charge] Count consumed (max <style="highlight">60</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o <style="highlight">(najwyższy rezonans - 2)</style> <style="highlight">(maks. 2)</style>\n[BeforeAttack] Jeśli [Charge] ma licznik poniżej maksimum, traci HP równe <style="highlight">(brakujący licznik [Charge])%</style> maks. HP i zyskuje: [Charge] (licznik do maksimum) (maks. zysk efektu [Charge]: 30. Nie obniża HP do 0; zaokrągla w dół)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 40); obrażenia +2% za punkt efektu [Charge] (maks. <style="highlight">60</style>%)
120. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] ([Charge] - 1)만큼 [DimensionRift] 부여 (최대 <style="highlight">4</style>)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict ([Charge] - 1) [DimensionRift] (max <style="highlight">4</style>)
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] o wartości ([Charge] - 1) (maks. <style="highlight">4</style>)
121. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Charge]만큼 다음 턴에 [Agility] 1, [ChargeLoad] 1 얻음 (한 스킬당 최대 <style="highlight">3</style>)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Pasywka E.G.O — nazwa] 헤메이는 자
   źródło: Passive_Ego.json :: dataList[id=2110711].name
   limit: do 40 znaków
   EN: Rambling Man
   PL: Błądzący
123. [Pasywka E.G.O — opis] [Charge] 횟수 최대치 +5\n([Charge] - 1)당 [Charge] 횟수를 소모하는 스킬의 피해량 +2% (최대 10%)
   źródło: Passive_Ego.json :: dataList[id=2110711].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Max [Charge] Count +5\nSkills that consume [Charge] Count deal +2% damage for every ([Charge] - 1) (max 10%)
   PL: Maks. licznik efektu [Charge] +5\nUmiejętności zużywające [Charge] (licznik) zadają +2% obrażeń za każdy punkt ([Charge] - 1) (maks. 10%)
124. [Pasywka E.G.O — podsumowanie] [Charge] 횟수를 소모하는 스킬의 피해량이 증가
   źródło: Passive_Ego.json :: dataList[id=2110711].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Skills that consume [Charge] Count deal more damage
   PL: Większe obrażenia umiejętności zużywających [Charge] (licznik)
125. [Głos E.G.O [battle_awaken_21107_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21107_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Głos E.G.O [battle_awaken_21107_1] (E.G.O Activation)] 눈을 떼지 마라. 한순간이라도 놓친다면, 영원히 방황할테니.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21107_1].dlg
   limit: do 120 znaków
   EN: Do not avert your eyes even for a moment, lest you be ensnared in an eternal wandering.
   PL: Nie odrywaj wzroku. Jeśli przegapisz choć chwilę, będziesz błądzić wiecznie.
127. [Głos E.G.O [battle_erosion_21107_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21107_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Głos E.G.O [battle_erosion_21107_1] (E.G.O Corrosion)] 어떤 문을 열어도… 보이질 않는군… 길은… 내 길은…!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21107_1].dlg
   limit: do 130 znaków
   EN: It's not there... not behind any of these doors... My path remains in shadows... my path is...!
   PL: Którekolwiek drzwi otworzę… nie widać… drogi… mojej drogi…!

## E.G.O [21108] Magic Bullet (마탄) — Outis
- postać: Outis (오티스) · ID E.G.O: `21108`

129. [Karta E.G.O — nazwa] 마탄
   źródło: Egos.json :: dataList[id=21108].name
   limit: do 40 znaków
   EN: Magic Bullet
   PL: Zaczarowana Kula
130. [Karta E.G.O — opis] 오티스의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21108].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 마탄
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=1].name ; dataList[id=2110811].levelList[level=3].name ; dataList[id=2110811].levelList[level=4].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 마탄의 사수
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=1].abName ; dataList[id=2110811].levelList[level=3].abName ; dataList[id=2110811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Der Freischütz
   PL: Strzelec Zaczarowanej Kuli
133. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 [Combustion] 수치 3당 피해량 +1% (최대 10%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 적에게 [DarkFlame] 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet; [FreishutzOutisEgoBullet_5th] = 다섯번째 마탄 / The Fifth Magic Bullet …
   EN: Deal +1% damage for every 3 [Combustion] on target (max 10%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict 2 [DarkFlame] against all enemies that have [Combustion]
   PL: Obrażenia +1% za każde 3 punkty efektu [Combustion] celu (maks. 10%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Combustion]: [DarkFlame] 2
134. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [FreischutzShotCount]만큼 [Combustion] 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FreischutzShotCount], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FreischutzShotCount] = 마탄 / Magic Bullet; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] equal to [FreischutzShotCount]
   PL: [OnSucceedAttack] Nakłada: [Combustion] o wartości efektu [FreischutzShotCount]
135. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [FreischutzShotCount]만큼 [DarkFlame] 부여 (턴 당 대상 1명마다 최대 1회 부여)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110811].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2110811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FreischutzShotCount], [DarkFlame]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FreischutzShotCount] = 마탄 / Magic Bullet; [DarkFlame] = 흑염 / Dark Flame
   EN: [OnSucceedAttack] Inflict [DarkFlame] equal to [FreischutzShotCount] (once per turn for each unit)
   PL: [OnSucceedAttack] Nakłada: [DarkFlame] o wartości [FreischutzShotCount] (maks. 1 raz na turę na każdy cel)
136. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 대상의 [Combustion] 수치 3당 피해량 +<style="highlight">2</style>% (최대 <style="highlight">20</style>%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 적에게 [DarkFlame] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=3].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet; [FreishutzOutisEgoBullet_5th] = 다섯번째 마탄 / The Fifth Magic Bullet …
   EN: Deal +<style="highlight">2</style>% damage for every 3 [Combustion] on target (max <style="highlight">20</style>%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict <style="highlight">3</style> [DarkFlame] against all enemies that have [Combustion]
   PL: Obrażenia +<style="highlight">2</style>% za każde 3 punkty efektu [Combustion] celu (maks. <style="highlight">20</style>%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Combustion]: [DarkFlame] <style="highlight">3</style>
137. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 [Combustion] 수치 3당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">30</style>%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 적에게 [DarkFlame] <style="highlight">4</style> 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110811].levelList[level=4].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet; [FreishutzOutisEgoBullet_5th] = 다섯번째 마탄 / The Fifth Magic Bullet …
   EN: Deal +<style="highlight">3</style>% damage for every 3 [Combustion] on target (max <style="highlight">30</style>%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict <style="highlight">4</style> [DarkFlame] against all enemies that have [Combustion]
   PL: Obrażenia +<style="highlight">3</style>% za każde 3 punkty efektu [Combustion] celu (maks. <style="highlight">30</style>%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkich wrogów z efektem [Combustion]: [DarkFlame] <style="highlight">4</style>
138. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 마탄
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=1].name ; dataList[id=2110821].levelList[level=3].name ; dataList[id=2110821].levelList[level=4].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 마탄의 사수
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=1].abName ; dataList[id=2110821].levelList[level=3].abName ; dataList[id=2110821].levelList[level=4].abName
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 [Combustion] 수치 3당 피해량 +1% (최대 10%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 대상에게 [DarkFlame] 3 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=1].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet …
   EN: [CantIdentify]\nTargets randomly\nDeal +1% damage for every 3 [Combustion] on target (max 10%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict 3 [DarkFlame] against all enemies that have [Combustion]
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +1% za każde 3 punkty efektu [Combustion] celu (maks. 10%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Combustion]: [DarkFlame] 3
141. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [FreischutzShotCount]만큼 [Combustion] 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [FreischutzShotCount]만큼 [DarkFlame] 부여 (턴 당 대상 1명마다 최대 1회 부여)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 [Combustion] 수치 3당 피해량 +<style="highlight">2</style>% (최대 <style="highlight">20</style>%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 대상에게 [DarkFlame] <style="highlight">5</style> 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=3].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet …
   EN: [CantIdentify]\nTargets randomly\nDeal +<style="highlight">2</style>% damage for every 3 [Combustion] on target (max <style="highlight">20</style>%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict <style="highlight">5</style> [DarkFlame] against all enemies that have [Combustion]
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +<style="highlight">2</style>% za każde 3 punkty efektu [Combustion] celu (maks. <style="highlight">20</style>%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Combustion]: [DarkFlame] <style="highlight">5</style>
144. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] ([FreischutzShotCount] / 3)만큼 [Combustion] 횟수 증가 (소수점 버림)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FreischutzShotCount], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FreischutzShotCount] = 마탄 / Magic Bullet; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +([FreischutzShotCount] / 3) [Combustion] Count (rounded down)
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +([FreischutzShotCount] / 3)) (z zaokrągleniem w dół)
145. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [FreischutzShotCount]만큼 [DarkFlame] 부여 (턴 당 대상 1명마다 최대 1회 부여)<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110821].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [FreischutzShotCount], [DarkFlame]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FreischutzShotCount] = 마탄 / Magic Bullet; [DarkFlame] = 흑염 / Dark Flame
   EN: [OnSucceedAttack] Inflict [DarkFlame] equal to [FreischutzShotCount] (once per turn for each unit)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [DarkFlame] o wartości [FreischutzShotCount] (maks. 1 raz na turę na każdy cel)<style="highlight"></style>
146. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 [Combustion] 수치 3당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">30</style>%)\n[BeforeAttack] [FreischutzShotCount]이 0이면, [FreischutzShotCount] 1 얻음.\n- [FreischutzShotCount] 수치에 따라 발사할 탄환이 정해짐\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] 최대 공명 수만큼 [FreischutzShotCount]을 얻음 (최소 1, 최대 4)\n[EndSkill] 메인 타겟이 사망했으면, [Combustion]이 있는 모든 대상에게 [DarkFlame] <style="highlight">7</style> 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=4].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Combustion], [BeforeAttack], [FreischutzShotCount], [FreishutzOutisEgoBullet_1st], [FreishutzOutisEgoBullet_2nd], [FreishutzOutisEgoBullet_3rd], [FreishutzOutisEgoBullet_4th], [FreishutzOutisEgoBullet_5th], [FreishutzOutisEgoBullet_6th], [FreishutzOutisEgoBullet_7th], [EndSkill], [DarkFlame]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FreischutzShotCount] = 마탄 / Magic Bullet; [FreishutzOutisEgoBullet_1st] = 첫번째 마탄 / The First Magic Bullet; [FreishutzOutisEgoBullet_2nd] = 두번째 마탄 / The Second Magic Bullet; [FreishutzOutisEgoBullet_3rd] = 세번째 마탄 / The Third Magic Bullet; [FreishutzOutisEgoBullet_4th] = 네번째 마탄 / The Fourth Magic Bullet …
   EN: [CantIdentify]\nTargets randomly\nDeal +<style="highlight">3</style>% damage for every 3 [Combustion] on target (max <style="highlight">30</style>%)\n[BeforeAttack] At 0 [FreischutzShotCount], gain 1 [FreischutzShotCount].\n- [FreischutzShotCount] value determines the bullet to fire.\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Gain [FreischutzShotCount] equal to the highest Reson. (min. 1, max 4)\n[EndSkill] If the main target is defeated, inflict <style="highlight">7</style> [DarkFlame] against all enemies that have [Combustion]
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +<style="highlight">3</style>% za każde 3 punkty efektu [Combustion] celu (maks. <style="highlight">30</style>%)\n[BeforeAttack] Jeśli [FreischutzShotCount] wynosi 0, zyskuje: [FreischutzShotCount] 1.\n- Wartość efektu [FreischutzShotCount] wyznacza wystrzeliwany pocisk\n· [FreishutzOutisEgoBullet_1st]\n· [FreishutzOutisEgoBullet_2nd]\n· [FreishutzOutisEgoBullet_3rd]\n· [FreishutzOutisEgoBullet_4th]\n· [FreishutzOutisEgoBullet_5th]\n· [FreishutzOutisEgoBullet_6th]\n· [FreishutzOutisEgoBullet_7th]\n[EndSkill] Zyskuje efekt [FreischutzShotCount] o wartości równej najwyższemu rezonansowi (min. 1, maks. 4)\n[EndSkill] Jeśli główny cel zginął, nakłada na wszystkie cele z efektem [Combustion]: [DarkFlame] <style="highlight">7</style>
147. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] ([FreischutzShotCount] / <style="highlight">2</style>)만큼 [Combustion] 횟수 증가 (소수점 버림)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [FreischutzShotCount], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FreischutzShotCount] = 마탄 / Magic Bullet; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +([FreischutzShotCount] / <style="highlight">2</style>) [Combustion] Count (rounded down)
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +([FreischutzShotCount] / <style="highlight">2</style>)) (zaokrągla w dół)
148. [Pasywka E.G.O — nazwa] 일곱 개의 탄환
   źródło: Passive_Ego.json :: dataList[id=2110811].name
   limit: do 40 znaków
   EN: Seven Bullets
   PL: Siedem kul
149. [Pasywka E.G.O — opis] 기본 공격 스킬로 적중 시, 자신의 ([FreischutzShotCount] / 3)만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 로보토미 E.G.O:: 마탄[TabExplain] 오티스 인격인 경우, 대신 자신의 [FreischutzShotCount]만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 대상의 [Combustion] 위력이 30 이상이면, 위 효과를 대신하여 [DarkFlame] 1 부여 (턴 당 최대 2회 부여)
   źródło: Passive_Ego.json :: dataList[id=2110811].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [FreischutzShotCount], [Combustion], [TabExplain], [DarkFlame]
   znaczenie tagów: [FreischutzShotCount] = 마탄 / Magic Bullet; [Combustion] = 화상 / Burn; [DarkFlame] = 흑염 / Dark Flame
   EN: - On Hit with Base Attack Skills: inflict ([FreischutzShotCount] / 3) [Combustion] (3 times per turn)\n- For Lobotomy E.G.O::Magic Bullet[TabExplain] Outis Identity, inflict ([FreischutzShotCount]) [Combustion] instead (3 times per turn)\n- If the target has 30+ [Combustion], inflict 1 [DarkFlame] instead of the above effect (2 times per turn)
   PL: Przy trafieniu podstawową umiejętnością ataku nakłada: [Combustion] o wartości ([FreischutzShotCount] / 3) (maks. 3 razy na turę)\n- Tożsamość Outis Lobotomy E.G.O::Zaczarowana Kula[TabExplain] nakłada zamiast tego: [Combustion] o wartości efektu [FreischutzShotCount] (maks. 3 razy na turę)\n- Jeśli [Combustion] celu ma moc co najmniej 30, zamiast powyższego efektu nakłada: [DarkFlame] 1 (maks. 2 razy na turę)
150. [Głos E.G.O [battle_awaken_21108_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Głos E.G.O [battle_awaken_21108_1] (E.G.O Activation)] 역시 네놈 말대로 어떤 사람이라도 맞출 수 있는 마법의 탄환이로군.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_1].dlg
   limit: do 120 znaków
   EN: It really is as you say; this is a magic bullet that will never miss.
   PL: Rzeczywiście, jak mówiłeś. Zaczarowana kula, która trafi każdego.
152. [Głos E.G.O [battle_awaken_21108_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_2].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Głos E.G.O [battle_awaken_21108_2] (E.G.O Activation)] 내 탄환이 향하는 곳은 언제나 같다. 필연적으로. 조금의 우연도 없이.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_2].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My bullet inevitably flies in the same direction, its trajectory preordained.\nThere are no coincidences.
   PL: Moja kula zawsze leci w to samo miejsce. Nieuchronnie.\nBez krzty przypadku.
154. [Głos E.G.O [battle_awaken_21108_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_3].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Głos E.G.O [battle_awaken_21108_3] (E.G.O Activation)] 여기까지 쏜 이상, 돌아갈 수 없는 거다. 방아쇠를 당겨 도착할 곳이 지옥 뿐이라 해도.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_3].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's no going back when I've already come this far by firing the bullet.\nEven if this road I walk is an inevitable path to inferno.
   PL: Skoro strzeliłam aż tutaj, nie ma odwrotu.\nNawet jeśli po pociągnięciu spustu dotrę tylko do piekła.
156. [Głos E.G.O [battle_awaken_21108_4] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_4].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Głos E.G.O [battle_awaken_21108_4] (E.G.O Activation)] 내게 자비를 구하지 마라. 내 앞에는 무엇도 남지 않을 테니.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_4].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do not seek my mercy, for only desolation awaits\nthose who stand in my path.
   PL: Nie proś mnie o litość.\nPrzede mną nie zostanie nic.
158. [Głos E.G.O [battle_awaken_21108_5] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_5].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Głos E.G.O [battle_awaken_21108_5] (E.G.O Activation)] 흔들리는 일 따위 없이. 가로 막는 모든 것을 침묵시키고, 지평선을 따라 나아가라.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_5].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remain unshaken. Grant silence to all that stands before you.\nFollow the land horizon.
   PL: Bez wahania. Ucisz wszystko, co staje na drodze,\ni ruszaj wzdłuż lądowego horyzontu.
160. [Głos E.G.O [battle_awaken_21108_6] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_6].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Głos E.G.O [battle_awaken_21108_6] (E.G.O Activation)] 낙망한 마음은 검게 타올라 사라지지도 않는군. 그저 시리도록 범람할 뿐.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_6].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The despairing heart is burnt black, never to fade away.\nOnly the shearing cold floods within.
   PL: Zrozpaczone serce płonie na czarno, a jednak nie znika.\nTylko wzbiera przenikliwym chłodem.
162. [Głos E.G.O [battle_awaken_21108_7] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_7].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Głos E.G.O [battle_awaken_21108_7] (E.G.O Activation)] 바란 것이 절망이었다 해도, 탄환이 향할 곳은… 정해져 있지!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21108_7].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though it was despair that I sought, the bullet's trajectory...\n... is predetermined!
   PL: Choćbym pragnęła rozpaczy, cel kuli…\njest przesądzony!
164. [Głos E.G.O [battle_erosion_21108_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Głos E.G.O [battle_erosion_21108_1] (E.G.O Corrosion)] 쏘아진 것은 어떤 사람이라도 맞출 수 있는 마법의 탄환이었지.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_1].dlg
   limit: do 120 znaków
   EN: A bullet was fired, a magic bullet that will never miss.
   PL: Wystrzelono zaczarowaną kulę, która trafi każdego.
166. [Głos E.G.O [battle_erosion_21108_2] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_2].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Głos E.G.O [battle_erosion_21108_2] (E.G.O Corrosion)] 운명을 받아들여라. 이 탄환이 빗나가는 일은 없을테니.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_2].dlg
   limit: do 120 znaków
   EN: Welcome this fate, for this bullet's flight will always strike true.
   PL: Przyjmij swój los. Ta kula nie chybi.
168. [Głos E.G.O [battle_erosion_21108_3] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_3].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Głos E.G.O [battle_erosion_21108_3] (E.G.O Corrosion)] 이 탄환이 있다면, 무엇이든 할 수 있을 것만 같았지.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_3].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As long as this bullet has been in my possession,\nI have been overcome with an extreme sense of omnipotence.
   PL: Mając tę kulę,\nczułam, że mogę wszystko.
170. [Głos E.G.O [battle_erosion_21108_4] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_4].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Głos E.G.O [battle_erosion_21108_4] (E.G.O Corrosion)] 정의도, 악의도 없이, 그저 내키는 대로 쏘아댈 뿐.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_4].dlg
   limit: do 120 znaków
   EN: No justice, no malice. Only a finger that pulls the trigger.
   PL: Bez sprawiedliwości i bez złej woli. Po prostu strzelać, jak popadnie.
172. [Głos E.G.O [battle_erosion_21108_5] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_5].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Głos E.G.O [battle_erosion_21108_5] (E.G.O Corrosion)] 변하는 일 따위 없이. 수평선을 따라 모두 꿰뚫어라.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_5].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remain immutable. Follow the sea horizon;\nweave the bullet through them all.
   PL: Bez żadnej zmiany. Wzdłuż morskiego horyzontu\nprzeszyć wszystkich.
174. [Głos E.G.O [battle_erosion_21108_6] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_6].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Głos E.G.O [battle_erosion_21108_6] (E.G.O Corrosion)] 마침내, 나는 이 지옥에 홀로 남겠군.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_6].dlg
   limit: do 120 znaków
   EN: I'll be left alone in this inferno at the end of the road.
   PL: W końcu zostanę w tym piekle sama.
176. [Głos E.G.O [battle_erosion_21108_7] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_7].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Głos E.G.O [battle_erosion_21108_7] (E.G.O Corrosion)] 내게 나아갈 의지가 없다 해도, 탄환은… 앞으로 나아간다. 영원히.
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21108_7].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though I may lack the will to move forward...\n... the bullet's forward-momentum cannot be stopped.
   PL: Choćbym nie miała woli, by iść naprzód, kula…\nleci naprzód. Na zawsze.

## E.G.O [21109] I'll Go fer Scissors. How 'Bout You? (난 가위를 낼게, 너는?) — Outis
- postać: Outis (오티스) · ID E.G.O: `21109`

178. [Karta E.G.O — nazwa] 난 가위를 낼게, 너는?
   źródło: Egos.json :: dataList[id=21109].name
   limit: do 50 znaków
   EN: I'll Go fer Scissors. How 'Bout You?
   PL: Ja pokażę nożyce, a ty?
179. [Karta E.G.O — opis] 오티스 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21109].desc
   limit: do 120 znaków
   EN: Outis’s E.G.O Gear
   PL: E.G.O: Outis
180. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 난 가위를 낼게, 너는?
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].name ; dataList[id=2110911].levelList[level=3].name ; dataList[id=2110911].levelList[level=4].name
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 놀아줄래
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].abName ; dataList[id=2110911].levelList[level=3].abName ; dataList[id=2110911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Will You Play?
   PL: Pobawisz się ze mną?
182. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 4)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 20)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [WinDuel], [DefeatDuel]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 4)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 20)
   PL: Przy ataku jednostronnym efekt [UnBrokenCoinOnSucceedAttack] tej umiejętności nie działa\n[WinDuel] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 4)\n[DefeatDuel] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 20)
183. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
184. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 각자의 최대 체력 6%만큼 회복 (스킬당 1회)\n- 자신을 제외한 질투 속성인 기본 공격 스킬을 보유하지 않은 아군은 회복 대상이 되지 않음
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal 2 allies with the lowest HP percentage by 6% of their max HP (once per Skill)\n- Ignores allies without Envy Base Attack Skills when choosing targets for healing (excluding this unit)
   PL: [UnBrokenCoinOnSucceedAttack] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 6% swoich maks. HP (1 raz na umiejętność)\n- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni
185. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — podsumowanie] [UnBrokenCoinOnSucceedAttack] 체력 회복
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].coinlist[#0].coindescs[#1].summary ; dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#1].summary ; dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal HP
   PL: [UnBrokenCoinOnSucceedAttack] Leczenie HP
186. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NiddleEGO] 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NiddleEGO]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddleEGO] = 바늘 / Needle
   EN: [OnSucceedAttack] Inflict 2 [NiddleEGO]
   PL: [OnSucceedAttack] Nakłada: [NiddleEGO] 2
187. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [NailPersonality] 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 1 [NailPersonality]
   PL: [OnSucceedAttack] Nakłada: [NailPersonality] 1
188. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 5)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 25)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=3].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [WinDuel], [DefeatDuel]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 5)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 25)
   PL: Przy ataku jednostronnym efekt [UnBrokenCoinOnSucceedAttack] tej umiejętności nie działa\n[WinDuel] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 5)\n[DefeatDuel] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 25)
189. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 각자의 최대 체력 8%만큼 회복 (스킬당 1회)\n- 자신을 제외한 질투 속성인 기본 공격 스킬을 보유하지 않은 아군은 회복 대상이 되지 않음
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal 2 allies with the lowest HP percentage by 8% of their max HP (once per Skill)\n- Ignores allies without Envy Base Attack Skills when choosing targets for healing (excluding this unit)
   PL: [UnBrokenCoinOnSucceedAttack] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 8% swoich maks. HP (1 raz na umiejętność)\n- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni
190. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Curse] 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 1 [Curse]
   PL: [OnSucceedAttack] Nakłada: [Curse] 1
191. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [NailPersonality] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NailPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NailPersonality] = 못 / Nails
   EN: [OnSucceedAttack] Inflict 1 [NailPersonality]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [NailPersonality] 1<style="highlight"></style>
192. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 일방 공격 시 이 스킬의 [UnBrokenCoinOnSucceedAttack] 효과가 발동하지 않음\n[WinDuel] 질투 공명 수만큼 질투 E.G.O 자원을 소모하고 소모한 자원 1당, 제일 적은 E.G.O 자원을 1씩 나누어 얻음 (최대 소모량 6)\n[DefeatDuel] 최종 위력이 4 감소하는 대신 (질투 공명 수 x 5)만큼 보호막 얻음 (최대 30)
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=4].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [WinDuel], [DefeatDuel]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: On Unopposed Attack: Does not activate this skill's [UnBrokenCoinOnSucceedAttack] effects\n[WinDuel] Consume Envy E.G.O resource by Envy Reson., and for every Envy E.G.O resource consumed, gain 1 E.G.O resource each for the least-owned Affinities (max consumable Envy resource: 6)\n[DefeatDuel] Final Power -4 and gain Shield equal to (Envy Reson. x 5) (max 30)
   PL: Przy ataku jednostronnym efekt [UnBrokenCoinOnSucceedAttack] tej umiejętności nie działa\n[WinDuel] Zużywa zasoby E.G.O Zazdrości w liczbie równej jej rezonansowi i za każdy zużyty zyskuje po 1 z najsłabiej zgromadzonych zasobów E.G.O (maks. zużycie: 6)\n[DefeatDuel] Moc końcowa -4, ale zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 30)
193. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 현재 체력 비율이 가장 낮은 아군 2명의 체력을 각자의 최대 체력 10%만큼 회복 (스킬당 1회)\n- 자신을 제외한 질투 속성인 기본 공격 스킬을 보유하지 않은 아군은 회복 대상이 되지 않음
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110911].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal 2 allies with the lowest HP percentage by 10% of their max HP (once per Skill)\n- Ignores allies without Envy Base Attack Skills when choosing targets for healing (excluding this unit)
   PL: [UnBrokenCoinOnSucceedAttack] 2 sojuszników z najniższym obecnie procentem HP odzyskuje HP równe 10% swoich maks. HP (1 raz na umiejętność)\n- Sojusznicy (poza sobą) bez podstawowej umiejętności ataku typu Zazdrość nie są leczeni
194. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 난 가위를 낼게, 너는?
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].name ; dataList[id=2110921].levelList[level=3].name ; dataList[id=2110921].levelList[level=4].name
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 놀아줄래
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].abName ; dataList[id=2110921].levelList[level=3].abName ; dataList[id=2110921].levelList[level=4].abName
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n질투 공명 수가 2 이상이면, 최종 위력 +1\n[WinDuel] 질투 공명 수 2당, 공격 가중치 +1 (최대 2)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 20)\n[DefeatDuel] 이 스킬의 [NiddleEGO], [NailPersonality] 부여량 +1
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WinDuel], [DefeatDuel], [NiddleEGO], [NailPersonality]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [NiddleEGO] = 바늘 / Needle; [NailPersonality] = 못 / Nails
   EN: [CantIdentify]\nTargets randomly\nAt 2+ Envy Reson., Final Power +1\n[WinDuel] Atk Weight +1 for every 2 Envy Reson. (max 2)\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max 20)\n[DefeatDuel] This Skill inflicts +1 more [NiddleEGO] and [NailPersonality]
   PL: [CantIdentify]\nAtakuje losowy cel\nPrzy rezonansie Zazdrości 2 lub wyższym: moc końcowa +1\n[WinDuel] Waga ataku +1 za każde 2 rezonansu Zazdrości (maks. 2)\n[DefeatDuel] Zyskuje Tarczę równą (rezonans Zazdrości x 5) (maks. 20)\n[DefeatDuel] Ta umiejętność nakłada: [NiddleEGO], [NailPersonality] w ilości +1
197. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NiddleEGO] 3 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110921].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2110921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NiddleEGO]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddleEGO] = 바늘 / Needle
   EN: [OnSucceedAttack] Inflict 3 [NiddleEGO]
   PL: [OnSucceedAttack] Nakłada: [NiddleEGO] 3
199. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2110921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2110921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2110921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2110921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [NailPersonality] 1 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2110921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2110921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 187 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n질투 공명 수 2<style="highlight">당</style>, 최종 위력 +1 <style="highlight">(최대 2)</style>\n[WinDuel] 질투 공명 수 2당, 공격 가중치 +1 (최대 2)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">25</style>)\n[DefeatDuel] 이 스킬의 [NiddleEGO], <style="highlight">[Curse]</style>, [NailPersonality] 부여량 +1
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=3].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WinDuel], [DefeatDuel], [NiddleEGO], [Curse], [NailPersonality]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [NiddleEGO] = 바늘 / Needle; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Final Power +1 for every 2 Envy Reson. (max 2)</style>\n[WinDuel] Atk Weight +1 for every 2 Envy Reson. (max 2)\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max <style="highlight">25</style>)\n[DefeatDuel] This Skill inflicts +1 more [NiddleEGO], <style="highlight">[Curse]</style>, and [NailPersonality]
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc końcowa +1 <style="highlight">za każde</style> 2 rez. Zazdrości <style="highlight">(maks. 2)</style>\n[WinDuel] Waga ataku +1 za każde 2 rez. Zazdrości (maks. 2)\n[DefeatDuel] Tarcza: (rez. Zazdrości x 5) (maks. <style="highlight">25</style>)\n[DefeatDuel] Ta umiejętność nakłada +1: [NiddleEGO], <style="highlight">[Curse]</style>, [NailPersonality]
203. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Curse] 2 부여
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2110921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 2 [Curse]
   PL: [OnSucceedAttack] Nakłada: [Curse] 2
204. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n질투 공명 수 2당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WinDuel] 질투 공명 수 2당, 공격 가중치 +1 (최대 2)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">30</style>)\n[DefeatDuel] 이 스킬의 [NiddleEGO], [Curse], [NailPersonality] 부여량 +1<style="highlight"></style>
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110921].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WinDuel], [DefeatDuel], [NiddleEGO], [Curse], [NailPersonality]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [NiddleEGO] = 바늘 / Needle; [Curse] = 저주 / Curse; [NailPersonality] = 못 / Nails
   EN: [CantIdentify]\nTargets randomly\nFinal Power +1 for every 2 Envy Reson. (max <style="highlight">3</style>)\n[WinDuel] Atk Weight +1 for every 2 Envy Reson. (max 2)\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max <style="highlight">30</style>)\n[DefeatDuel] This Skill inflicts +1 more [NiddleEGO], [Curse], and [NailPersonality]<style="highlight"></style>
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc końcowa +1 za każde 2 rez. Zazdrości (maks. <style="highlight">3</style>)\n[WinDuel] Waga ataku +1 za każde 2 rez. Zazdrości (maks. 2)\n[DefeatDuel] Tarcza: (rez. Zazdrości x 5) (maks. <style="highlight">30</style>)\n[DefeatDuel] Ta umiejętność nakłada +1: [NiddleEGO], [Curse], [NailPersonality]<style="highlight"></style>
205. [Pasywka E.G.O — nazwa] 저주벌칙
   źródło: Passive_Ego.json :: dataList[id=2110911].name
   limit: do 40 znaków
   EN: Loser's Penalty: Voodoo
   PL: Kara dla przegranego: klątwa
206. [Pasywka E.G.O — opis] 합 승리 시, 대상에게 4만큼 질투 피해를 입힘\n- 대상의 체력이 33%미만이거나 자신의 체력이 33% 미만이면, 다음 턴에 [ResultReduction] 1 부여 (턴당 1회)\n- E.G.O 기프트 <noparse>저주</noparse> 인형이 발동한 턴에는 이 패시브 효과로 [ResultReduction]를 부여하지 않음
   źródło: Passive_Ego.json :: dataList[id=2110911].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [ResultReduction]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down
   EN: On Clash Win, deal 4 Envy damage to target\n- At less than 33% HP, or if target has less than 33% HP, inflict 1 [ResultReduction] next turn (once per turn)\n- This Passive's effect does not inflict [ResultReduction] in the same turn the E.G.O Gift <noparse>Voodoo Doll</noparse> activated
   PL: Po wygranym starciu zadaje celowi 4 pkt obrażeń od Zazdrości\n- Jeśli HP celu lub własne HP jest poniżej 33%, nakłada na następną turę: [ResultReduction] 1 (1 raz na turę)\n- W turze, w której zadziałał E.G.O Gift Laleczka <noparse>Klątwy</noparse>, ta pasywka nie nakłada: [ResultReduction]
207. [Pasywka E.G.O — podsumowanie] 합 승리 시, 질투 피해를 입힘\n조건 만족 시, 다음 턴에 [ResultReduction] 부여
   źródło: Passive_Ego.json :: dataList[id=2110911].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [ResultReduction]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down
   EN: Clash Win: Deal Envy damage\nIf conditions are met, inflict [ResultReduction] next turn
   PL: Po wygranym starciu zadaje obrażenia od Zazdrości\nPo spełnieniu warunków nakłada na następną turę: [ResultReduction]
208. [Głos E.G.O [battle_awaken_21109_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21109_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Głos E.G.O [battle_awaken_21109_1] (E.G.O Activation)] …믿지 않았군. 나는 분명 가위를 내겠다고 했을 텐데!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_awaken_21109_1].dlg
   limit: do 120 znaków
   EN: ... So you didn't trust me. I told you I'd play scissors!
   PL: …Nie uwierzyłeś. Przecież wyraźnie mówiłam, że pokażę nożyce!
210. [Głos E.G.O [battle_erosion_21109_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21109_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Głos E.G.O [battle_erosion_21109_1] (E.G.O Corrosion)] 가위는 주먹을 이겨. 히히. 그러니까, 너. 졌어!
   źródło: EGOVoiceDig/Voice_EGO_Outis_11.json :: dataList[id=battle_erosion_21109_1].dlg
   limit: do 120 znaków
   EN: Scissors beats rock. Teehee! That means you lose!
   PL: Nożyce biją kamień. Hi, hi. Więc ty. Przegrałeś!

## E.G.O [21201] Suddenly, One Day (어느날 갑자기) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21201`

212. [Karta E.G.O — nazwa] 어느날 갑자기
   źródło: Egos.json :: dataList[id=21201].name
   limit: do 40 znaków
   EN: Suddenly, One Day
   PL: Pewnego dnia, nagle
213. [Karta E.G.O — opis] 그레고르의 기본 EGO 장비
   źródło: Egos.json :: dataList[id=21201].desc
   limit: do 120 znaków
   EN: Gregor’s Base E.G.O
   PL: Bazowe E.G.O: Gregor
214. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 어느날 갑자기
   źródło: Skills_Ego.json :: dataList[id=2120111].levelList[level=1].name ; dataList[id=2120111].levelList[level=3].name ; dataList[id=2120111].levelList[level=4].name
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 그레고르
   źródło: Skills_Ego.json :: dataList[id=2120111].levelList[level=1].abName ; dataList[id=2120111].levelList[level=3].abName ; dataList[id=2120111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Gregor
   PL: Gregor
216. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과 3 부여
   źródło: Skills_Ego.json :: dataList[id=2120111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 3
217. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과 6 부여
   źródło: Skills_Ego.json :: dataList[id=2120111].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 6 of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 6
218. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과 10 부여
   źródło: Skills_Ego.json :: dataList[id=2120111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 10 of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie 10
219. [Pasywka E.G.O — nazwa] 이형발작
   źródło: Passive_Ego.json :: dataList[id=2120111].name
   limit: do 40 znaków
   EN: Uncontrolled Morph
   PL: Niekontrolowana przemiana
220. [Pasywka E.G.O — opis] 턴 시작 시 체력이 25% 미만이면 체력을 15 회복하고, 보호 2를 얻음.\n해당 효과 발동 시 자신을 제외한 무작위 아군과 적 1명의 정신력 감소 효율 +2
   źródło: Passive_Ego.json :: dataList[id=2120111].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [MentalSystemResultDecrease_Typo]
   znaczenie tagów: [Protection] = 보호 / Protection; [MentalSystemResultDecrease_Typo] = 정신력 감소 효율 / SP Loss Efficiency
   EN: Turn Start: At less than 25% HP, heal 15 HP and gain 2 [Protection]\nWhen the above effect activates, inflict +2 [MentalSystemResultDecrease_Typo] on 1 random other ally and 1 random enemy
   PL: Jeśli na początku tury HP jest poniżej 25%, odzyskuje 15 pkt HP i zyskuje: Ochrona 2.\nGdy ten efekt zadziała, 1 losowy inny sojusznik i 1 losowy wróg: Skuteczność Utraty Poczytalności +2
221. [Głos E.G.O [battle_awaken_21201_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21201_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Głos E.G.O [battle_awaken_21201_1] (E.G.O Activation)] 내 팔은… 변해있었어.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21201_1].dlg
   limit: do 120 znaków
   EN: My arm… had changed.
   PL: Moja ręka… zmieniła się.

## E.G.O [21202] Legerdemain (눈속임) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21202`

223. [Karta E.G.O — nazwa] 눈속임
   źródło: Egos.json :: dataList[id=21202].name
   limit: do 40 znaków
   EN: Legerdemain
   PL: Mydlenie Oczu
224. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21202].desc
   limit: do 120 znaków
   EN: Gregor’s E.G.O Gear
   PL: E.G.O: Gregor
225. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 눈속임
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=1].name ; dataList[id=2120211].levelList[level=3].name ; dataList[id=2120211].levelList[level=4].name
   (powtórzenie elementu 223 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 황금빛의 사과
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=1].abName ; dataList[id=2120211].levelList[level=3].abName ; dataList[id=2120211].levelList[level=4].abName
   limit: do 40 znaków
   EN: Golden Apple
   PL: Złote Jabłko
227. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: Drżenie 2
228. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 마비 2 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 2 [Paralysis]
   PL: [OnSucceedAttackHead] Nakłada: Paraliż 2
229. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
230. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: Drżenie 4
231. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 마비 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 4 [Paralysis]
   PL: [OnSucceedAttackHead] Nakłada: Paraliż 4
232. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 6 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 6 [Vibration]
   PL: [OnSucceedAttack] Nakłada: Drżenie 6
233. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 마비 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 4 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: Paraliż 4
234. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 눈속임
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=1].name ; dataList[id=2120221].levelList[level=3].name ; dataList[id=2120221].levelList[level=4].name
   (powtórzenie elementu 223 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 황금빛의 사과
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=1].abName ; dataList[id=2120221].levelList[level=3].abName ; dataList[id=2120221].levelList[level=4].abName
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=1].desc ; dataList[id=2120221].levelList[level=3].desc ; dataList[id=2120221].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly
   PL: [CantIdentify]\nAtakuje losowy cel
237. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2
238. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 마비 2 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120221].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: Krwawienie 4
240. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 마비 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2120221].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 구더기 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Muckworm]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Muckworm] = 구더기 / Maggots
   EN: [OnSucceedAttack] Inflict 4 [Muckworm]
   PL: [OnSucceedAttack] Nakłada: Czerwie 4
242. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 구더기 6 부여
   źródło: Skills_Ego.json :: dataList[id=2120221].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Muckworm]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Muckworm] = 구더기 / Maggots
   EN: [OnSucceedAttack] Inflict 6 [Muckworm]
   PL: [OnSucceedAttack] Nakłada: Czerwie 6
243. [Pasywka E.G.O — nazwa] 구더기
   źródło: Passive_Ego.json :: dataList[id=2120211].name
   limit: do 40 znaków
   EN: Maggots
   PL: Czerwie
244. [Pasywka E.G.O — opis] 공격 적중 시 (탐식 완전 공명 수 x 8)% 확률로 구더기 5 부여
   źródło: Passive_Ego.json :: dataList[id=2120211].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Muckworm]
   znaczenie tagów: [Muckworm] = 구더기 / Maggots
   EN: On Hit, inflict 5 [Muckworm] with a (Gluttony A-Reson. x 8)% chance
   PL: Przy trafieniu atakiem nakłada: Czerwie 5 z szansą (pełny rezonans Obżarstwa x 8)%
245. [Głos E.G.O [battle_awaken_21202_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21202_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Głos E.G.O [battle_awaken_21202_1] (E.G.O Activation)] 이봐. 버틸 자신 있어?
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21202_1].dlg
   limit: do 120 znaków
   EN: Listen, you sure you can stand after this?
   PL: Ej. Pewny jesteś, że wytrzymasz?
247. [Głos E.G.O [battle_erosion_21202_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21202_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Głos E.G.O [battle_erosion_21202_1] (E.G.O Corrosion)] 같이… 썩어가는 거야.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21202_1].dlg
   limit: do 120 znaków
   EN: Together… we are in rot.
   PL: Razem… będziemy gnić.

## E.G.O [21203] Lantern (초롱) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21203`

249. [Karta E.G.O — nazwa] 초롱
   źródło: Egos.json :: dataList[id=21203].name
   limit: do 40 znaków
   EN: Lantern
   PL: Latarnia
250. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21203].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 초롱
   źródło: Skills_Ego.json :: dataList[id=2120311].levelList[level=1].name ; dataList[id=2120311].levelList[level=3].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 요정초롱
   źródło: Skills_Ego.json :: dataList[id=2120311].levelList[level=1].abName ; dataList[id=2120311].levelList[level=3].abName
   limit: do 40 znaków
   EN: Faelantern
   PL: Wróżkowa Latarnia
253. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 40%만큼 자신의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2120311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 40% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 40% zadanych obrażeń
254. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 60%만큼 자신의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2120311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 60% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 60% zadanych obrażeń
255. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 초롱
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].name ; dataList[id=2120321].levelList[level=3].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 요정초롱
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].abName ; dataList[id=2120321].levelList[level=3].abName
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n체력이 가장 많은 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].desc ; dataList[id=2120321].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify] \nTargets the unit with the most HP
   PL: [CantIdentify]\nAtakuje cel z najwyższym HP
258. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 20%만큼 자신의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 20% zadanych obrażeń
259. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 3
260. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 30%만큼 자신의 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 30% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 30% zadanych obrażeń
261. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttackHead] Inflict 5 [Burst]
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 5
262. [Pasywka E.G.O — nazwa] 양분 흡수
   źródło: Passive_Ego.json :: dataList[id=2120311].name
   limit: do 40 znaków
   EN: Nutrient Absorption
   PL: Wchłanianie składników odżywczych
263. [Pasywka E.G.O — opis] 파열이 부여된 적 처치 시 최대 체력의  (탐식 완전 공명 수)% 만큼 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2120311].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: After defeating an enemy that has [Burst], heal (Gluttony A-Reson.)% HP.
   PL: Po zabiciu wroga z efektem Rozerwanie odzyskuje HP równe (pełny rezonans Obżarstwa)% maks. HP
264. [Głos E.G.O [battle_awaken_21203_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21203_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Głos E.G.O [battle_awaken_21203_1] (E.G.O Activation)] 동화 하나 읽어줄까?
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21203_1].dlg
   limit: do 120 znaków
   EN: How’s about I read you a tale?
   PL: Przeczytać ci bajkę?
266. [Głos E.G.O [battle_erosion_21203_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21203_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Głos E.G.O [battle_erosion_21203_1] (E.G.O Corrosion)] 이미 모두가… 홀려버렸어.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21203_1].dlg
   limit: do 120 znaków
   EN: Too late… They’ve all been captivated.
   PL: Już wszyscy… dali się omamić.

## E.G.O [21204] AEDD (AEDD) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21204`

268. [Karta E.G.O — nazwa] AEDD
   źródło: Egos.json :: dataList[id=21204].name
   limit: do 40 znaków
   EN: AEDD
   PL: AEDD
269. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21204].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] AEDD
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=1].name ; dataList[id=2120411].levelList[level=3].name ; dataList[id=2120411].levelList[level=4].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 충격 지네
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=1].abName ; dataList[id=2120411].levelList[level=3].abName ; dataList[id=2120411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Shock Centipede
   PL: Skolopendra Porażająca
272. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 자신의 충전 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain +5 [Charge] Count
   PL: [BeforeAttack] Zyskuje: Ładunek (licznik +5)
273. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 5 부여
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge
   EN: [OnSucceedAttack] Inflict 5 [EmittedCurrent]
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 5
274. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 충전 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain +7 [Charge] Count
   PL: [BeforeAttack] Zyskuje: Ładunek (licznik +7)
275. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 10 부여
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge
   EN: [OnSucceedAttack] Inflict 10 [EmittedCurrent]
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 10
276. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신의 충전 횟수 10 증가
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack], [Charge]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [BeforeAttack] Gain +10 [Charge] Count
   PL: [BeforeAttack] Zyskuje: Ładunek (licznik +10)
277. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 15 부여
   źródło: Skills_Ego.json :: dataList[id=2120411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge
   EN: [OnSucceedAttack] Inflict 15 [EmittedCurrent]
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 15
278. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] AEDD
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=1].name ; dataList[id=2120421].levelList[level=3].name ; dataList[id=2120421].levelList[level=4].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 충격 지네
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=1].abName ; dataList[id=2120421].levelList[level=3].abName ; dataList[id=2120421].levelList[level=4].abName
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n충전을 보유한 무작위 대상 우선 공격\n[BeforeAttack] 자신의 충전 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes units with [Charge]\n[BeforeAttack] Gain +5 [Charge] Count
   PL: [CantIdentify]\nAtakuje najpierw losowy cel z efektem Ładunek\n[BeforeAttack] Zyskuje: Ładunek (licznik +5)
281. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 5 부여. 대상의 충전 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 5 [EmittedCurrent] and +5 [Charge] Count
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 5. Ładunek celu: licznik +5
282. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n충전을 보유한 무작위 대상 우선 공격\n[BeforeAttack] 자신의 충전 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes units with [Charge]\n[BeforeAttack] Gain +7 [Charge] Count
   PL: [CantIdentify]\nAtakuje najpierw losowy cel z efektem Ładunek\n[BeforeAttack] Zyskuje: Ładunek (licznik +7)
283. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 10 부여. 대상의 충전 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 10 [EmittedCurrent] and +5 [Charge] Count
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 10. Ładunek celu: licznik +5
284. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n충전을 보유한 무작위 대상 우선 공격\n[BeforeAttack] 자신의 충전 횟수 10 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nPrioritizes units with [Charge]\n[BeforeAttack] Gain +10 [Charge] Count
   PL: [CantIdentify]\nAtakuje najpierw losowy cel z efektem Ładunek\n[BeforeAttack] Zyskuje: Ładunek (licznik +10)
285. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 방출 전류 15 부여. 대상의 충전 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2120421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EmittedCurrent], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EmittedCurrent] = 방출 전류 / Spark Discharge; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 15 [EmittedCurrent] and +7 [Charge] Count
   PL: [OnSucceedAttack] Nakłada: Wyładowanie Prądu 15. Ładunek celu: licznik +7
286. [Pasywka E.G.O — nazwa] 교류 방출
   źródło: Passive_Ego.json :: dataList[id=2120411].name
   limit: do 40 znaków
   EN: Alternating Discharge
   PL: Wyładowanie przemienne
287. [Pasywka E.G.O — opis] 앞면 적중 시 자신의 충전 횟수 2를 소모하여 충전을 보유한 아군 중 충전 횟수가 가장 낮은 아군 1명의 충전 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2120411].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: On Heads Hit, consume 2 [Charge] Count to apply +1 [Charge] Count on the [Charge]-possessing ally that has the lowest [Charge] Count
   PL: Przy trafieniu orłem zużywa: Ładunek (licznik 2); 1 sojusznik z najniższym licznikiem Ładunku spośród mających ten efekt: licznik Ładunku +1
288. [Głos E.G.O [battle_awaken_21204_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21204_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Głos E.G.O [battle_awaken_21204_1] (E.G.O Activation)] 자, 버텨보라고… 딱 죽을만큼 튀겨질테니까.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21204_1].dlg
   limit: do 120 znaków
   EN: Alright, try enduring this... It'll fry you just enough to kill.
   PL: No, spróbuj wytrzymać… Usmaży cię akurat na śmierć.
290. [Głos E.G.O [battle_erosion_21204_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21204_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Głos E.G.O [battle_erosion_21204_1] (E.G.O Corrosion)] 으흐흐흐흐… 네가 새로운 실험체냐?
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21204_1].dlg
   limit: do 120 znaków
   EN: Muheheheheh... Are you the new test subject?
   PL: Uhuhuhu… Ty jesteś nowym obiektem doświadczalnym?

## E.G.O [21205] Garden of Thorns (가시 화원) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21205`

292. [Karta E.G.O — nazwa] 가시 화원
   źródło: Egos.json :: dataList[id=21205].name
   limit: do 40 znaków
   EN: Garden of Thorns
   PL: Ogród Cierni
293. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21205].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 가시 화원
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=1].name ; dataList[id=2120511].levelList[level=3].name ; dataList[id=2120511].levelList[level=4].name
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 장미 표지판
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=1].abName ; dataList[id=2120511].levelList[level=3].abName ; dataList[id=2120511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sign of Roses
   PL: Znak Róż
296. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 가장 높은 공명이 3 이상이면, 공격 가중치 +1\n[WhenUse] 아군 1 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [WhenUse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]
   EN: [BeforeAttack] At 3+ highest Reson., Atk Weight +1\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (1 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'
   PL: [BeforeAttack] Przy najwyższym rezonansie co najmniej 3: waga ataku +1\n[WhenUse] Nakłada na 1 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1
297. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndSkill] 체력 비율이 가장 낮은 아군 1명의 체력을 최대 체력의 15% 만큼 회복\n- (가장 높은 공명 수 - 2)만큼 회복 대상 증가 (최대 3)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 1 ally with the lowest HP percentage for 15% HP of their max HP\n- Heal (highest Reson. - 2) more allies (max 3)
   PL: [EndSkill] 1 sojusznik z najniższym procentem HP odzyskuje HP równe 15% maks. HP\n- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)
298. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[WhenUse] 아군 2 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 증가를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [WhenUse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]
   EN: [BeforeAttack] Gain (# of highest Reson. - 2) Atk Weight (Max 2)\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (2 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'\n- At 5+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Power Up'
   PL: [BeforeAttack] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)\n[WhenUse] Nakłada na 2 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1\n- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Wzrost Mocy tego typu 1
299. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [EndSkill] 체력 비율이 가장 낮은 아군 2명의 체력을 최대 체력의 18% 만큼 회복\n- (가장 높은 공명 수 - 2)만큼 회복 대상 증가 (최대 3)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 allies with the lowest HP percentages for 18% HP of their max HP\n- Heal (highest Reson. - 2) more allies (max 3)
   PL: [EndSkill] 2 sojuszników z najniższym procentem HP odzyskuje HP równe 18% maks. HP\n- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)
300. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)\n[WhenUse] 아군 4 + (가장 높은 공명 수)명에게 해당 공명 속성의 피해량 증가와 위력 증가를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 피해량 증가를 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 증가를 1 추가 부여\n- 해당 공명이 완전 공명 6 이상이면, 다음 턴에도 동일한 효과 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=4].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [WhenUse]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]
   EN: [BeforeAttack] Gain (# of highest Reson. - 2) Atk Weight (Max 3)\n[WhenUse] Apply 1 '(Corresponding Sin Affinity) Damage Up' and '1 (Corresponding Sin Affinity) Power Up' to (4 + # of highest Reson.) allies.\n- At 4+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Damage Up'\n- At 5+ Corresponding Reson., apply 1 additional '(Corresponding Sin Affinity) Power Up'\n- At 6+ Corresponding A-Reson., apply the above effects next turn as well
   PL: [BeforeAttack] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 3)\n[WhenUse] Nakłada na 4 + (najwyższy rezonans) sojuszników: Wzrost Obrażeń i Wzrost Mocy od typu tego rezonansu 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Wzrost Obrażeń od tego typu 1\n- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Wzrost Mocy tego typu 1\n- Przy pełnym rezonansie tego typu 6 lub wyższym nakłada te same efekty także na następną turę
301. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndSkill] 체력 비율이 가장 낮은 아군 4명의 체력을 최대 체력의 22% 만큼 회복\n- (가장 높은 공명 수 - 2)만큼 회복 대상 증가 (최대 3)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 4 allies with the lowest HP percentages for 22% HP of their max HP\n- Heal (highest Reson. - 2) more allies (max 3)
   PL: [EndSkill] 4 sojuszników z najniższym procentem HP odzyskuje HP równe 22% maks. HP\n- Liczba leczonych rośnie o (najwyższy rezonans - 2) (maks. 3)
302. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 가시 화원
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].name ; dataList[id=2120521].levelList[level=3].name ; dataList[id=2120521].levelList[level=4].name
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 장미 표지판
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].abName ; dataList[id=2120521].levelList[level=3].abName ; dataList[id=2120521].levelList[level=4].abName
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 가장 높은 공명이 3 이상이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 3+ highest Reson., Atk Weight +1
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie co najmniej 3: waga ataku +1
305. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackDmgDown] 1 부여. 다음 턴에 [Binding] 2 부여.
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown]. Inflict 2 [Binding] next turn.
   PL: [OnSucceedAttack] Nakłada: [AttackDmgDown] 1. Nakłada na następną turę: [Binding] 2.
306. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Reson. count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'
   PL: [OnSucceedAttack] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1
307. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 2)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 2)
308. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AttackDmgDown] 1 부여. 다음 턴에 [Binding] 2 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown]. Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada: [AttackDmgDown] 1. Nakłada na następną turę: [Binding] 2
309. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 감소를 1 추가 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Resonance count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'\n- At 5+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Power Down'
   PL: [OnSucceedAttack] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1\n- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Spadek Mocy tego typu 1
310. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Reson. - 2) Atk Weight (max 3)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans - 2) (maks. 3)
311. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 가장 높은 공명 속성의 취약과 위력 감소를 1 부여\n- 해당 공명이 4 이상이면, 해당 속성 취약을 1 추가 부여\n- 해당 공명이 5 이상이면, 해당 속성 위력 감소를 1 추가 부여\n- 해당 공명이 완전 공명 6 이상이면, 다음 턴에도 동일한 효과 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 'Fragility' and 1 'Power Down' for the Sin Affinity with the highest Resonance count\n- At 4+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Fragility'\n- At 5+ Corresponding Reson., inflict 1 additional '(Corresponding Sin Affinity) Power Down'\n- At 6+ Corresponding A-Reson., apply the above effects next turn as well
   PL: [OnSucceedAttack] Nakłada: Podatność i Spadek Mocy od typu o najwyższym rezonansie 1\n- Jeśli ten rezonans wynosi co najmniej 4, nakłada dodatkowo: Podatność na ten typ 1\n- Jeśli ten rezonans wynosi co najmniej 5, nakłada dodatkowo: Spadek Mocy tego typu 1\n- Przy pełnym rezonansie tego typu 6 lub wyższym nakłada te same efekty także na następną turę
312. [Pasywka E.G.O — nazwa] 장미 면류관
   źródło: Passive_Ego.json :: dataList[id=2120511].name
   limit: do 40 znaków
   EN: Crown of Roses
   PL: Korona z róż
313. [Pasywka E.G.O — opis] 턴 시작 시, 무작위 적 1명에게 파열 위력 2 부여.(집중 전투인 경우, 모든 부위에 부여)\n완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 파열 위력 2 부여.
   źródło: Passive_Ego.json :: dataList[id=2120511].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Turn Start: Inflict 2 [Burst] Potency on a random enemy(In Focused Encounters, all parts)\nWhen activating Absolute Resonance, inflict 2 [Burst] Potency on all enemies at Combat Start
   PL: Na początku tury nakłada na 1 losowego wroga: moc Rozerwania 2. (W skupionej walce: na wszystkie części)\nJeśli uruchomiono pełny rezonans, na początku walki nakłada na wszystkich wrogów: moc Rozerwania 2.
314. [Głos E.G.O [battle_awaken_21205_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21205_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Głos E.G.O [battle_awaken_21205_1] (E.G.O Activation)] 선물이라고 할 건 없고… 자! 이걸로 대신하지!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21205_1].dlg
   limit: do 120 znaków
   EN: Can't say I've brought you a gift... Aha! Take this instead!
   PL: Prezentu nie przyniosłem… Masz! Niech będzie to!
316. [Głos E.G.O [battle_erosion_21205_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21205_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Głos E.G.O [battle_erosion_21205_1] (E.G.O Corrosion)] 손 대지마! …이 덩굴을 풀어내려 하지마. 그게… 도우는 거야.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21205_1].dlg
   limit: do 120 znaków
   EN: Hands off! ... Don't try to untangle these brambles. It's... better this way.
   PL: Nie dotykaj! …Nie próbuj rozplątywać tych pnączy. Tak… to jest pomoc.

## E.G.O [21206] Bygone Days (지난 날) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21206`

318. [Karta E.G.O — nazwa] 지난 날
   źródło: Egos.json :: dataList[id=21206].name
   limit: do 40 znaków
   EN: Bygone Days
   PL: Minione Dni
319. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21206].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 지난 날
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120611].levelList[level=1].name ; dataList[id=2120611].levelList[level=3].name ; dataList[id=2120611].levelList[level=4].name
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 어느 날의 초상
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120611].levelList[level=1].abName ; dataList[id=2120611].levelList[level=3].abName ; dataList[id=2120611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Portrait of a Certain Day
   PL: Portret Pewnego Dnia
322. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 자신과 자신을 제외한 정신력이 가장 낮은 아군 2명의 정신력 10 회복\n- 대상이 사망하지 않았다면, 대상의 [Sinking] 횟수를 5 소모하고, 대상의 [Sinking] 위력만큼 회복 대상의 정신력 추가 회복 (최대 회복량 : 20)\n- 대상이 사망했다면, 무작위 적 2명에게 [Sinking] 3 부여 (집중 전투인 경우, 무작위 부위에 부여)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120611].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill], [Sinking]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking
   EN: [EndSkill] Heal 10 SP to self and 2 other allies with the least SP\n- If target survives this attack, consume 5 [Sinking] Count on target, then heal additional SP(to self & affected allies) equal to [Sinking] Potency on target (Max SP heal: 20)\n- If target is defeated, inflict 3 [Sinking] on 2 random enemies (For Focused Encounters, random Parts)
   PL: [EndSkill] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują 10 pkt Poczytalności\n- Jeśli cel przeżył, zużywa: [Sinking] celu (licznik 5); leczeni odzyskują dodatkowo Poczytalność równą mocy [Sinking] celu (maks. 20)\n- Jeśli cel zginął, nakłada na 2 losowych wrogów: [Sinking] 3 (w skupionej walce: na losowe części)
323. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 자신과 자신을 제외한 정신력이 가장 낮은 아군 2명의 정신력 <style="highlight">12</style> 회복\n- 대상이 사망하지 않았다면, 대상의 [Sinking] 횟수를 5 소모하고, 대상의 [Sinking] 위력만큼 회복 대상의 정신력 추가 회복 (최대 회복량 : 20)\n- 대상이 사망했다면, 무작위 적 2명에게 [Sinking] 3, <style="highlight">[Curse] 1</style> 부여 (집중 전투인 경우, 무작위 부위에 부여)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120611].levelList[level=3].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [Sinking], [Curse]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking; [Curse] = 저주 / Curse
   EN: [EndSkill] Heal <style="highlight">12</style> SP to self and 2 other allies with the least SP\n- If target survives this attack, consume 5 [Sinking] Count on target, then heal additional SP(to self & affected allies) equal to [Sinking] Potency on target (Max SP heal: 20)\n- If target is defeated, inflict 3 [Sinking] and <style="highlight">1 [Curse]</style> on 2 random enemies (For Focused Encounters, random Parts)
   PL: [EndSkill] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują <style="highlight">12</style> pkt Poczytalności\n- Jeśli cel przeżył, zużywa: [Sinking] celu (licznik 5); leczeni odzyskują dodatkowo Poczytalność równą mocy [Sinking] celu (maks. 20)\n- Jeśli cel zginął, nakłada na 2 losowych wrogów: [Sinking] 3, <style="highlight">[Curse] 1</style> (w skupionej walce: na losowe części)
324. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 자신과 자신을 제외한 정신력이 가장 낮은 아군 2명의 정신력 <style="highlight">15</style> 회복\n- 대상이 사망하지 않았다면, 대상의 [Sinking] 횟수를 <style="highlight">3</style> 소모하고, 대상의 [Sinking] 위력만큼 회복 대상의 정신력 추가 회복 (최대 회복량 : 20)\n- 대상이 사망했다면, 무작위 적 <style="highlight">3</style> 명에게 [Sinking] 3, [Curse] 1 부여 (집중 전투인 경우, 무작위 부위에 부여)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120611].levelList[level=4].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [Sinking], [Curse]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Sinking] = 침잠 / Sinking; [Curse] = 저주 / Curse
   EN: [EndSkill] Heal <style="highlight">15</style> SP to self and 2 other allies with the least SP\n- If target survives this attack, consume <style="highlight">3</style> [Sinking] Count on target, then heal additional SP(to self & affected allies) equal to [Sinking] Potency on target (Max SP heal: 20)\n- If target is defeated, inflict 3 [Sinking] and 1 [Curse] on <style="highlight">3</style> random enemies (For Focused Encounters, random Parts)
   PL: [EndSkill] Ta jednostka i 2 innych sojuszników z najniższą Poczytalnością odzyskują <style="highlight">15</style> pkt Poczytalności\n- Jeśli cel przeżył, zużywa: [Sinking] celu (licznik <style="highlight">3</style>); leczeni odzyskują dodatkowo Poczytalność równą mocy [Sinking] celu (maks. 20)\n- Jeśli cel zginął, nakłada na <style="highlight">3</style> losowych wrogów: [Sinking] 3, [Curse] 1 (w skupionej walce: na losowe części)
325. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 지난 날
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].name ; dataList[id=2120621].levelList[level=3].name ; dataList[id=2120621].levelList[level=4].name
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 어느 날의 초상
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].abName ; dataList[id=2120621].levelList[level=3].abName ; dataList[id=2120621].levelList[level=4].abName
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].desc ; dataList[id=2120621].levelList[level=3].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명이 3 이상이면 추가 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. At 3+ Gloom Reson., inflict 1 additional [AzureTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [AzureTakeDamageUp] 2. Przy rezonansie Przygnębienia 3 lub wyższym dodatkowo 1
329. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2120621].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2120621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
330. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Curse] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명 3 당 추가 1 부여 (최대 2)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. Inflict 1 additional [AzureTakeDamageUp] for every 3 Gloom Reson. (max 2)
   PL: [OnSucceedAttack] Nakłada: [AzureTakeDamageUp] 2. Dodatkowo 1 za każde 3 rezonansu Przygnębienia (maks. 2)
332. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Curse] 2 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상에게 [Curse]가 있으면 피해량 +50%
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Curse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Curse] = 저주 / Curse
   EN: [CantIdentify]\nTargets randomly\nIf target has [Curse], deal +50% damage
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli cel ma efekt [Curse]: obrażenia +50%
334. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명 2 당 추가 1 부여 (최대 2)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. Inflict 1 additional [AzureTakeDamageUp] for every 2 Gloom Reson. (max 2)
   PL: [OnSucceedAttack] Nakłada: [AzureTakeDamageUp] 2. Dodatkowo 1 za każde 2 rezonansu Przygnębienia (maks. 2)
335. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Curse] 3 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Curse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Curse] = 저주 / Curse
   EN: [OnSucceedAttack] Inflict 3 [Curse]
   PL: [OnSucceedAttack] Nakłada: [Curse] 3
336. [Pasywka E.G.O — nazwa] 되돌릴 수 있다면...
   źródło: Passive_Ego.json :: dataList[id=2120611].name
   limit: do 40 znaków
   EN: If I Could Go Back...
   PL: Gdybym mógł cofnąć czas…
337. [Pasywka E.G.O — opis] 자신의 공격 종료 시 대상이 사망한 경우, 가장 수량이 적은 E.G.O. 자원 1개 획득.\n대상의 ([Sinking] 위력 + 횟수) 5 당 추가로 1개 획득 (최대 3)\n(가장 수량이 적은 E.G.O 자원이 2개 이상이면, 부족한 자원 중 무작위로 획득)
   źródło: Passive_Ego.json :: dataList[id=2120611].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Attack End: If the target is defeated after this unit's attack, gain 1 E.G.O resource for the least-owned E.G.O resource.\nGain 1 additional E.G.O resource for every 5 ([Sinking] Potency + Count) (max 3)\n(If there are 2 or more "least-owned E.G.O resource", select 1 of those Affinities at random to gain an E.G.O resource)
   PL: Jeśli po własnym ataku cel zginął, zyskuje 1 z najsłabiej zgromadzonych zasobów E.G.O.\nZa każde 5 punktów ([Sinking]: moc + licznik) celu zyskuje o 1 więcej (maks. 3)\n(Jeśli najsłabiej zgromadzonych zasobów E.G.O jest co najmniej 2, wybiera spośród nich losowo)
338. [Głos E.G.O [battle_awaken_21206_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21206_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Głos E.G.O [battle_awaken_21206_1] (E.G.O Activation)] 저택을… 안내해주지…
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21206_1].dlg
   limit: do 120 znaków
   EN: Allow me... to introduce you to this manor...
   PL: Oprowadzę cię… po rezydencji…
340. [Głos E.G.O [battle_erosion_21206_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21206_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Głos E.G.O [battle_erosion_21206_1] (E.G.O Corrosion)] 버틀러들… 집사들은 어디 있는거지? 네놈이 알고 있잖아… 당장 안내해!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21206_1].dlg
   limit: do 120 znaków
   EN: Butlers... Where are the stewards of this house? You must know... Lead me to them, now!
   PL: Lokaje… gdzie są kamerdynerzy? Ty przecież wiesz… prowadź natychmiast!

## E.G.O [21207] Solemn Lament (엄숙한 애도) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21207`

342. [Karta E.G.O — nazwa] 엄숙한 애도
   źródło: Egos.json :: dataList[id=21207].name
   limit: do 40 znaków
   EN: Solemn Lament
   PL: Uroczysta Żałoba
343. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21207].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 엄숙한 애도
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].name ; dataList[id=2120711].levelList[level=3].name ; dataList[id=2120711].levelList[level=4].name
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 죽은 나비들의 장례
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].abName ; dataList[id=2120711].levelList[level=3].abName ; dataList[id=2120711].levelList[level=4].abName
   limit: do 50 znaków
   EN: Funeral of the Dead Butterflies
   PL: Pogrzeb Martwych Motyli
346. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상에게 적중함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n, [SinkingWhite]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always targets the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze trafia w główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia monety dotyczą tylko celu wybranego jak wyżej.\nGdy ta umiejętność nakłada efekt [SinkingWhite], z szansą na orła nakłada Martwe Motyle. W przeciwnym razie nakłada Żywe Motyle. (Osobny rzut za każdy punkt [SinkingWhite])
347. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 무작위 [SinkingWhite] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2120711].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 1 random [SinkingWhite]
   PL: [OnSucceedAttack] Nakłada losowo: [SinkingWhite] 1
348. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 무작위 [SinkingWhite] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2120711].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2120711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 무작위 [SinkingWhite] 1 ~ 2부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 1~2 random [SinkingWhite]
   PL: [OnSucceedAttack] Nakłada losowo: [SinkingWhite] 1 ~ 2
350. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 2 ~ 6 감소
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lose 2~6 SP
   PL: [OnSucceedAttack] Poczytalność -2 ~ 6
351. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력이 0 이상이면, 이 코인 재사용 (스킬 당 최대 5회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] At 0+ SP, Reuse this Coin (5 times max per Skill)
   PL: [OnSucceedAttack] Jeśli własna Poczytalność wynosi co najmniej 0, ponowne użycie tej monety (maks. 5 na umiejętność)
352. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상에게 적중함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)\n<style="highlight">[EndSkill] (적중한 3코인 수 x 2)만큼 정신력 회복</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=3].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SinkingWhite], [EndSkill]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always targets the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n<style="highlight">[EndSkill] Heal (# of Coin 3 hits x 2) SP</style>
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze trafia w główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia monety dotyczą tylko celu wybranego jak wyżej.\nGdy ta umiejętność nakłada efekt [SinkingWhite], z szansą na orła nakłada Martwe Motyle. W przeciwnym razie nakłada Żywe Motyle. (Osobny rzut za każdy punkt [SinkingWhite])\n<style="highlight">[EndSkill] Odzyskuje Poczytalność równą (liczba trafień 3. monetą x 2)</style>
353. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 무작위 [SinkingWhite] 1 ~ 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2120711].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 1~2 random [SinkingWhite]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada losowo: [SinkingWhite] 1 ~ 2<style="highlight"></style>
354. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 2 ~ 6 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2120711].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lose 2~6 SP<style="highlight"></style>
   PL: [OnSucceedAttack] Poczytalność -2 ~ 6<style="highlight"></style>
355. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력이 0 이상이면, 이 코인 재사용 (스킬 당 최대 5회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2120711].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] At 0+ SP, Reuse this Coin (5 times max per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli własna Poczytalność wynosi co najmniej 0, ponowne użycie tej monety (maks. 5 na umiejętność)<style="highlight"></style>
356. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격.\n- 첫 코인은 반드시 메인 공격 대상에게 적중함.\n- 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨.\n이 스킬의 효과로 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. ([SinkingWhite] 1당 개별 판정)\n[EndSkill] <style="highlight">(적중한 3코인 수 x 3)</style>만큼 정신력 회복
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120711].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SinkingWhite], [EndSkill]
   znaczenie tagów: [SinkingWhite] = 나비 / Butterfly; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When this Skill flips Coins, each Coin flips against a random enemy among its targets.\n- The first Coin always targets the main target\n- All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n[EndSkill] Heal <style="highlight">(# of Coin 3 hits x 3)</style> SP
   PL: Przy rzucie monetami tej umiejętności atakuje losowo wybrany jeden z celów ataku.\n- Pierwsza moneta zawsze trafia w główny cel.\n- Wszystkie efekty przy trafieniu i obrażenia monety dotyczą tylko celu wybranego jak wyżej.\nGdy ta umiejętność nakłada efekt [SinkingWhite], z szansą na orła nakłada Martwe Motyle. W przeciwnym razie nakłada Żywe Motyle. (Osobny rzut za każdy punkt [SinkingWhite])\n[EndSkill] Odzyskuje Poczytalność równą <style="highlight">(liczba trafień 3. monetą x 3)</style>
357. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 엄숙한 애도
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=1].name ; dataList[id=2120721].levelList[level=3].name ; dataList[id=2120721].levelList[level=4].name
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 죽은 나비들의 장례
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=1].abName ; dataList[id=2120721].levelList[level=3].abName ; dataList[id=2120721].levelList[level=4].abName
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 정신력이 0 미만이면, 정신력이 낮을수록 피해량이 증가 (최대 45%)\n정신력이 없는 대상에게는 [Sinking] 2당 피해량 1% 증가 (최대 45%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Sinking]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking
   EN: [CantIdentify]\nTargets randomly\nIf target has less than 0 SP, deal more damage the further their SP value is from 0 (+1% damage for every missing SP, max 45%)\nFor targets that are Non-SP Units, deal +1% damage for every 2 [Sinking] on target (max 45%)
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)\nPrzeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Sinking] (maks. 45%)
360. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SinkingWhite](산나비) 4 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 4 [SinkingWhite](The Living)
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Żywe Motyle) 4
361. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [SinkingWhite](죽은나비) 4 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 4 [SinkingWhite](The Departed)
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Martwe Motyle) 4
362. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 정신력이 0 미만이면, 정신력이 낮을수록 피해량이 증가 (최대 45%)\n정신력이 없는 대상에게는 [Sinking] 2당 피해량 1% 증가 (최대 45%)\n<style="highlight">[EnemyKill] 정신력 5 회복</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=3].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Sinking], [EnemyKill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [CantIdentify]\nTargets randomly\nIf target has less than 0 SP, deal more damage the further their SP value is from 0 (+1% damage for every missing SP, max 45%)\nFor targets that are Non-SP Units, deal +1% damage for every 2 [Sinking] on target (max 45%)\n<style="highlight">[EnemyKill] Heal 5 SP</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)\nPrzeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Sinking] (maks. 45%)\n<style="highlight">[EnemyKill] Odzyskuje 5 pkt Poczytalności</style>
363. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SinkingWhite](산나비) 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 4 [SinkingWhite](The Living)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Żywe Motyle) 4<style="highlight"></style>
364. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [SinkingWhite](죽은나비) 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 4 [SinkingWhite](The Departed)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Martwe Motyle) 4<style="highlight"></style>
365. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 횟수 3 증가</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict +3 [Sinking] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Sinking] (licznik +3)</style>
366. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 정신력이 0 미만이면, 정신력이 낮을수록 피해량이 증가 (최대 45%)\n정신력이 없는 대상에게는 [Sinking] 2당 피해량 1% 증가 (최대 45%)\n[EnemyKill] 정신력 5 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Sinking], [EnemyKill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [CantIdentify]\nTargets randomly\nIf target has less than 0 SP, deal more damage the further their SP value is from 0 (+1% damage for every missing SP, max 45%)\nFor targets that are Non-SP Units, deal +1% damage for every 2 [Sinking] on target (max 45%)\n[EnemyKill] Heal 5 SP<style="highlight"></style>
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli Poczytalność celu jest poniżej 0, im niższa, tym większe obrażenia (maks. 45%)\nPrzeciw celom bez Poczytalności obrażenia +1% za każde 2 punkty efektu [Sinking] (maks. 45%)\n[EnemyKill] Odzyskuje 5 pkt Poczytalności<style="highlight"></style>
367. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SinkingWhite](산나비) 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 5 [SinkingWhite](The Living)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Żywe Motyle) 5<style="highlight"></style>
368. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [SinkingWhite](죽은나비) 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: [OnSucceedAttack] Inflict 5 [SinkingWhite](The Departed)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SinkingWhite](Martwe Motyle) 5<style="highlight"></style>
369. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)<style="highlight"></style>
370. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] <style="highlight">[OnSucceedAttack] 대상의 체력이 50% 이하면, 대상의 모든 [SinkingWhite]만큼 우울 피해\n- 산나비와 죽은나비의 합으로 계산</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [SinkingWhite]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SinkingWhite] = 나비 / Butterfly
   EN: <style="highlight">[OnSucceedAttack] If target has 50%- HP, inflict Gloom Damage equal to "All" [SinkingWhite] values on target\n- "All" = the sum of both The Living and The Departed on target</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli HP celu wynosi 50% lub mniej, zadaje obrażenia od Przygnębienia równe wszystkim [SinkingWhite] celu\n- Liczone jako suma Żywych i Martwych Motyli</style>
371. [Pasywka E.G.O — nazwa] 애도
   źródło: Passive_Ego.json :: dataList[id=2120711].name
   limit: do 40 znaków
   EN: Lament
   PL: Żałoba
372. [Pasywka E.G.O — opis] 턴 종료시 자신이 부정적인 효과를 보유하고 있으면, 다음 턴에 [Enhancement] 1 얻음\n패닉 상태인 대상이나 E.G.O 침식 상태인 대상을 공격할 때, 피해량 + 15%
   źródło: Passive_Ego.json :: dataList[id=2120711].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn End: if this unit has a negative effect, gain 1 [Enhancement] next turn\nWhen attacking targets that are either in Panic or in E.G.O Corrosion: deal +15% damage
   PL: Jeśli na koniec tury ma negatywny efekt, zyskuje na następną turę: [Enhancement] 1\nPrzy ataku na cel w stanie Paniki lub Korozji E.G.O obrażenia +15%
373. [Głos E.G.O [battle_awaken_21207_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21207_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Głos E.G.O [battle_awaken_21207_1] (E.G.O Activation)] 가엾고 슬픈 아이들이군… 그저, 애도를 표할 수 밖에.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21207_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What unfortunate, tragic children... \nI can do nothing but mourn for them.
   PL: Biedne, smutne dzieci…\nmogę tylko złożyć wyrazy żalu.
375. [Głos E.G.O [battle_erosion_21207_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21207_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Głos E.G.O [battle_erosion_21207_1] (E.G.O Corrosion)] 그 믿음은 헛된 바람일 뿐이지 않나… 내려놓고, 그저 편히 잠들자.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21207_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That faith is just a hollow wish, isn't it...?\nLet it go, and sink gentle into the deep, restful night.
   PL: Ta wiara to tylko próżne pragnienie, prawda…?\nOdpuść i po prostu zaśnijmy spokojnie.

## E.G.O [21208] Christmas Nightmare (크리스마스 악몽) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21208`

377. [Karta E.G.O — nazwa] 크리스마스 악몽
   źródło: Egos.json :: dataList[id=21208].name
   limit: do 40 znaków
   EN: Christmas Nightmare
   PL: Świąteczny Koszmar
378. [Karta E.G.O — opis] 그레고르의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21208].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 크리스마스 악몽
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].name ; dataList[id=2120811].levelList[level=3].name ; dataList[id=2120811].levelList[level=4].name
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 아늑한 침대
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].abName ; dataList[id=2120811].levelList[level=3].abName ; dataList[id=2120811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Cozy Bed
   PL: Przytulne Łóżko
381. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 10 회복하고 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EndSkill] At max HP, heal 10 SP at Turn End and gain 1 [Enhancement] next turn
   PL: [EndSkill] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1
382. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2120811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2120811].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2120811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
384. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
385. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] next turn
   PL: [OnSucceedAttack] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Reduction] 1
386. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)</style>\n[EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 10 회복하고 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=3].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: <style="highlight">If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)</style>\n[EndSkill] At max HP, heal 10 SP at Turn End and gain 1 [Enhancement] next turn
   PL: <style="highlight">Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)</style>\n[EndSkill] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1
387. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 잃은 체력의 (2 + 최대 공명 수)% 만큼 회복 (스킬 당 최대 30%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal (2 + highest Reson.)% of the missing HP on self (max 30% per Skill)
   PL: [OnSucceedAttack] Odzyskuje (2 + najwyższy rezonans)% utraconego HP (maks. 30% na umiejętność)
388. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2120811].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4<style="highlight"></style>
389. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Reduction] 1<style="highlight"></style>
390. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)\n[EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 <style="highlight">15</style> 회복하고 다음 턴에 [Enhancement] 1 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndSkill], [Enhancement]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)\n[EndSkill] At max HP, heal <style="highlight">15</style> SP at Turn End and gain 1 [Enhancement] next turn<style="highlight"></style>
   PL: Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)\n[EndSkill] Przy pełnym HP na koniec tury +<style="highlight">15</style> pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1<style="highlight"></style>
391. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 잃은 체력의 (<style="highlight">3</style> + 최대 공명 수)% 만큼 회복 (스킬 당 최대 30%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal (<style="highlight">3</style> + highest Reson.)% of the missing HP on self (max 30% per Skill)
   PL: [OnSucceedAttack] Odzyskuje (<style="highlight">3</style> + najwyższy rezonans)% utraconego HP (maks. 30%/umiejętność)
392. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 1</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Reduction], [TabExplain]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Reduction] 1, <style="highlight">Podatność na typ o najwyższym rezonansie 1</style>
393. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 크리스마스 악몽
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].name ; dataList[id=2120821].levelList[level=3].name ; dataList[id=2120821].levelList[level=4].name
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 아늑한 침대
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].abName ; dataList[id=2120821].levelList[level=3].abName ; dataList[id=2120821].levelList[level=4].abName
   (powtórzenie elementu 380 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 체력 10 회복\n[EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 10 회복하고 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [EndSkill], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Heal 10 HP on self\n[EndSkill] At max HP, heal 10 SP at Turn End and gain 1 [Enhancement] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Odzyskuje 10 pkt HP\n[EndSkill] Przy pełnym HP na koniec tury +10 pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1
396. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2120821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2120821].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2120821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)</style>\n[BeforeAttack] 자신의 체력 10 회복\n[EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 <style="highlight">15</style> 회복하고 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=3].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [EndSkill], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)</style>\n[BeforeAttack] Heal 10 HP on self\n[EndSkill] At max HP, heal <style="highlight">15</style> SP at Turn End and gain 1 [Enhancement] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Poczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)</style>\n[BeforeAttack] Odzyskuje 10 pkt HP\n[EndSkill] Przy pełnym HP na koniec tury +<style="highlight">15</style> pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1
401. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 잃은 체력의 (2 + 최대 공명 수)% 만큼 회복 (스킬 당 최대 30%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal (2 + highest Reson.)% of the missing HP (max 30% per Skill)
   PL: [OnSucceedAttack] Odzyskuje (2 + najwyższy rezonans)% utraconego HP (maks. 30% na umiejętność)
402. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2120821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=3].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)\n[BeforeAttack] 자신의 체력 10 회복\n[EndSkill] 자신의 체력이 최대치면, 턴 종료시 정신력을 <style="highlight">20</style> 회복하고 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [EndSkill], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nTargets randomly\nIf target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)\n[BeforeAttack] Heal 10 HP on self\n[EndSkill] At max HP, heal <style="highlight">20</style> SP at Turn End and gain 1 [Enhancement] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nPoczytalność celu poniżej 0: obrażenia +1% za pkt poniżej 0 (maks. 45%)\n[BeforeAttack] Odzyskuje 10 pkt HP\n[EndSkill] Przy pełnym HP na koniec tury +<style="highlight">20</style> pkt Poczytalności; na następną turę zyskuje: [Enhancement] 1
405. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 잃은 체력의 (<style="highlight">3</style> + 최대 공명 수)% 만큼 회복 (스킬 당 최대 30%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Reduction], [TabExplain]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and 2 Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] Cel w przełamaniu, niskim morale lub Panice: nakłada na następną turę: [Reduction] 1, <style="highlight">Podatność na typ o najwyższym rezonansie 2</style>
407. [Pasywka E.G.O — nazwa] 잠들지 못하는 밤
   źródło: Passive_Ego.json :: dataList[id=2120811].name
   limit: do 40 znaków
   EN: Insomniac Night
   PL: Bezsenna noc
408. [Pasywka E.G.O — opis] 전투 시작시 흐트러짐, 사기저하, 패닉 상태인 적의 수만큼 모든 적에게 각각 [AttackDown] 1 또는 [DefenseDown] 1 부여. (턴 당 최대 2회)\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2120811].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [AttackDown], [DefenseDown]
   znaczenie tagów: [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Combat Start: against all enemies, inflict 1 [AttackDown] or 1 [DefenseDown] to all enemies (# of enemies in Staggered, Low Morale, or Panic states) times. (2 times per turn)\n- Effect does not stack with E.G.O Gifts with the same effect.
   PL: Na początku walki nakłada na wszystkich wrogów: [AttackDown] 1 lub [DefenseDown] 1, tyle razy, ilu wrogów jest w stanie przełamania, niskiego morale lub Paniki. (maks. 2 razy na turę)\n- Nie sumuje się z E.G.O Giftami o takim samym efekcie.
409. [Głos E.G.O [battle_awaken_21208_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21208_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Głos E.G.O [battle_awaken_21208_1] (E.G.O Activation)] 괴물을 봤다고…? 혹시, 이런 모습이던가?!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21208_1].dlg
   limit: do 120 znaków
   EN: You saw a monster, huh...? Did it look anything like <i>this</i>, by any chance?!
   PL: Mówisz, że widziałeś potwora…? Czy przypadkiem nie wyglądał tak?!
411. [Głos E.G.O [battle_erosion_21208_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21208_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Głos E.G.O [battle_erosion_21208_1] (E.G.O Corrosion)] 두려움, 공포, 불안. 어두운 침대 밑에는… 괴물이 살고 있지!!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21208_1].dlg
   limit: do 120 znaków
   EN: Fear, horror, and anxiety. In the shadow beneath your bed lies... a monster!!
   PL: Strach, groza, niepokój. Pod ciemnym łóżkiem… mieszka potwór!!

## E.G.O [21209] Unbrilliant Glory (눈부시지 않은 영광) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21209`

413. [Karta E.G.O — nazwa] 눈부시지 않은 영광
   źródło: Egos.json :: dataList[id=21209].name
   limit: do 40 znaków
   EN: Unbrilliant Glory
   PL: Nieolśniewająca Chwała
414. [Karta E.G.O — opis] 그레고르 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21209].desc
   limit: do 120 znaków
   EN: Gregor’s E.G.O Gear
   PL: E.G.O: Gregor
415. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 눈부시지 않은 영광 - 유수(流水)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=1].name ; dataList[id=2120911].levelList[level=3].name ; dataList[id=2120911].levelList[level=4].name
   limit: do 40 znaków
   EN: Unbrilliant Glory - Flowing
   PL: Nieolśniewająca Chwała - Nurt
416. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 무에나
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=1].abName ; dataList[id=2120911].levelList[level=3].abName ; dataList[id=2120911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Młynar
   PL: Młynar
417. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] 1 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [MlynarWaiting], [EndSkill], [AttackUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain 1 [AttackUp] next turn
   PL: [CantDuel]\nPrzy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1\nJeśli [MlynarWaiting] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask\nTa umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndSkill] Odzyskuje 25 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AttackUp] 1
418. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] <style="highlight">2</style> 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=3].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [MlynarWaiting], [EndSkill], [AttackUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain <style="highlight">2</style> [AttackUp] next turn
   PL: [CantDuel]\nPrzy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1\nJeśli [MlynarWaiting] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask\nTa umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndSkill] Odzyskuje 25 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AttackUp] <style="highlight">2</style>
419. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [CantDuel]\n전투에서 처음 사용시 필요한 E.G.O 자원이 분노 1, 나태 2, 오만 1 감소\n[MlynarWaiting]이 1 이상이면, 눈부시지 않은 영광 - 광휘(光輝)로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndSkill] 정신력 25 회복\n[EndSkill] 다음 턴에 [AttackUp] 2, <style="highlight">[AttackDmgUp] 1</style> 얻음
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120911].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [MlynarWaiting], [EndSkill], [AttackUp], [AttackDmgUp]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 1 fewer Wrath, 2 fewer Sloth, and 1 fewer Pride E.G.O resources.\nAt 1+ [MlynarWaiting], activate <noparse>Unbrilliant Glory - Incandescence</noparse> instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndSkill] Heal 25 SP\n[EndSkill] Gain 2 [AttackUp] <style="highlight">and 1 [AttackDmgUp]</style> next turn
   PL: [CantDuel]\nPrzy pierwszym użyciu w walce potrzebne zasoby E.G.O: Gniew -1, Lenistwo -2, Pycha -1\nJeśli [MlynarWaiting] wynosi co najmniej 1, aktywuje się Nieolśniewająca Chwała - Blask\nTa umiejętność nie trafia wrogów, nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndSkill] Odzyskuje 25 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AttackUp] 2, <style="highlight">[AttackDmgUp] 1</style>
420. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 눈부시지 않은 영광 - 광휘(光輝)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].name ; dataList[id=2120912].levelList[level=3].name ; dataList[id=2120912].levelList[level=4].name
   limit: do 50 znaków
   EN: Unbrilliant Glory - Incandescence
   PL: Nieolśniewająca Chwała - Blask
421. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 무에나
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].abName ; dataList[id=2120912].levelList[level=3].abName ; dataList[id=2120912].levelList[level=4].abName
   (powtórzenie elementu 416 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +50%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [MlynarWaiting], [WhenUse], [BeforeAttack], [DefenseUp], [Protection], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor …
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +50% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\nJeśli [MlynarWaiting] wynosi 40, może podjąć starcie\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)\n- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia 4. używanej monety +50%, zyskuje: [Protection] 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +5% za każde 8 sumy [Combustion] i [Vibration] głównego celu (maks. 25%)\n[EndSkill] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność nie zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)
423. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] (소모한 [MlynarWaiting] 수치 / 10) - 1만큼 이 코인 재사용 (최대 3회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MlynarWaiting]
   znaczenie tagów: [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard
   EN: Reuse this Coin (([MlynarWaiting] Stack consumed / 10) - 1) times (3 times max)
   PL: Ponowne użycie tej monety (zużyta wartość [MlynarWaiting] / 10) - 1 razy (maks. 3 razy)
425. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
426. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
427. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 마지막에 사용하는 코인이고, 대상의 [Vibration] 위력이 15 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] If this is the final Coin, and if target has 15+ [Vibration] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli to ostatnia używana moneta, a [Vibration] celu ma moc co najmniej 15, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
428. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 6 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인을 4회 사용했으면, 대상의 [Vibration]만큼 나태 피해를 줌 (최대 5)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].coinlist[#0].coindescs[#5].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] If this Coin was used 4 times, deal Sloth damage equal to [Vibration] on target (max 5)
   PL: [UnBrokenCoinOnSucceedAttack] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Vibration] celu (maks. 5)
429. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +<style="highlight">80</style>%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [MlynarWaiting], [WhenUse], [BeforeAttack], [DefenseUp], [Protection], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor …
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +<style="highlight">80</style>% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\nJeśli [MlynarWaiting] wynosi 40, może podjąć starcie\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)\n- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia 4. używanej monety +<style="highlight">80</style>%, zyskuje: [Protection] 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +5% za każde 8 sumy [Combustion] i [Vibration] głównego celu (maks. 25%)\n[EndSkill] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność nie zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)
430. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] (소모한 [MlynarWaiting] 수치 / 10) - 1만큼 이 코인 재사용 (최대 3회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [MlynarWaiting]
   znaczenie tagów: [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard
   EN: Reuse this Coin (([MlynarWaiting] Stack consumed / 10) - 1) times (3 times max)<style="highlight"></style>
   PL: Ponowne użycie tej monety (zużyta wartość [MlynarWaiting] / 10) - 1 razy (maks. 3 razy)<style="highlight"></style>
431. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnStartCoin] 이 코인이 파괴되지 않았고, 공격 대상이 3명 이상이면, 마지막에 사용할 코인의 피해량 +10% (집중 전투인 경우, 부위를 대상 1명으로 취급)</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: <style="highlight">[OnStartCoin] If this Coin isn't Cracked, and if it targets 3+ enemies, the final Coin to be used deals +10% damage (for Focused Encounters, each Part counts as 1 target)</style>
   PL: <style="highlight">[OnStartCoin] Jeśli ta moneta nie jest zniszczona, a celów ataku jest co najmniej 3, obrażenia ostatniej używanej monety +10% (w skupionej walce każda część liczy się jako 1 cel)</style>
432. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1<style="highlight"></style>
433. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [Vibration] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1<style="highlight"></style>
434. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 6 — opis] [UnBrokenCoinOnSucceedAttack] 마지막에 사용하는 코인이고, 대상의 [Vibration] 위력이 15 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#5].desc ; dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#5].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] If this is the final Coin, and if target has 15+ [Vibration] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli to ostatnia używana moneta, a [Vibration] celu ma moc co najmniej 15, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
435. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 7 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인을 4회 사용했으면, 대상의 [Vibration]만큼 나태 피해를 줌 (최대 5)<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].coinlist[#0].coindescs[#6].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] If this Coin was used 4 times, deal Sloth damage equal to [Vibration] on target (max 5)<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Vibration] celu (maks. 5)<style="highlight"></style>
436. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +<style="highlight">100</style>%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=4].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [MlynarWaiting], [WhenUse], [BeforeAttack], [DefenseUp], [Protection], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor …
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +<style="highlight">100</style>% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\nJeśli [MlynarWaiting] wynosi 40, może podjąć starcie\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40, do końca tej umiejętności obrażenia nie powodują przełamania, a siła starcia +20\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zwraca po 1 zużytym zasobie E.G.O: (zużyta wartość / 20) razy (kolejno Pycha, Gniew)\n- Waga ataku rośnie o (zużyta wartość / 10) (maks. 4)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia 4. używanej monety +<style="highlight">100</style>%, zyskuje: [Protection] 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +5% za każde 8 sumy [Combustion] i [Vibration] głównego celu (maks. 25%)\n[EndSkill] Odzyskuje 5 pkt Poczytalności za każdy cel przełamany lub zabity obrażeniami tej umiejętności (maks. 25)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność nie zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +4 (1 raz na turę)
437. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnStartCoin] 이 코인이 파괴되지 않았고, 공격 대상이 3명 이상이면, 마지막에 사용할 코인의 피해량 +<style="highlight">20</style>% (집중 전투인 경우, 부위를 대상 1명으로 취급)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] If this Coin isn't Cracked, and if it targets 3+ enemies, the final Coin to be used deals +<style="highlight">20</style>% damage (for Focused Encounters, each Part counts as 1 target)
   PL: [OnStartCoin] Jeśli ta moneta nie jest zniszczona, a celów ataku jest co najmniej 3, obrażenia ostatniej używanej monety +<style="highlight">20</style>% (w skupionej walce każda część liczy się jako 1 cel)
438. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 7 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인을 4회 사용했으면, 대상의 [Vibration]만큼 나태 피해를 줌 (최대 <style="highlight">10</style>)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=4].coinlist[#0].coindescs[#6].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] If this Coin was used 4 times, deal Sloth damage equal to [Vibration] on target (max <style="highlight">10</style>)
   PL: [UnBrokenCoinOnSucceedAttack] Po 4 użyciach tej monety zadaje obrażenia od Lenistwa równe wartości [Vibration] celu (maks. <style="highlight">10</style>)
439. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 눈부시지 않은 영광 - 유수(流水)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].name ; dataList[id=2120921].levelList[level=3].name ; dataList[id=2120921].levelList[level=4].name
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 무에나
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].abName ; dataList[id=2120921].levelList[level=3].abName ; dataList[id=2120921].levelList[level=4].abName
   (powtórzenie elementu 416 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] [MlynarWaiting]이 40이면, 기본 위력 +1\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 마지막 코인의 피해량 +110%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 6 당 피해량 +3% (최대 15%)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -16)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 8 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [MlynarWaiting], [BeforeAttack], [DefenseUp], [Protection], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor …
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] At 40 [MlynarWaiting], Base Power +1\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- Gain (Stack consumed / 10) [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the final Coin deals +110% damage and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +3% damage for every 6 ([Combustion] + [Vibration]) on the main target (max 15%)\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -16)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If 40 [MlynarWaiting] was consumed by this Skill, the leftmost Skill Slot on the Dashboard gains +8 [Aggro] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40: moc bazowa +1\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia ostatniej monety +110%, zyskuje: [Protection] 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +3% za każde 6 sumy [Combustion] i [Vibration] głównego celu (maks. 15%)\n[BeforeAttack] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)
442. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2120921].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2120921].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2120921].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2120921].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
447. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 4, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Vibration] 위력이 15 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=1].coinlist[#3].coindescs[#3].desc ; dataList[id=2120921].levelList[level=3].coinlist[#3].coindescs[#3].desc ; dataList[id=2120921].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] If target has 15+ [Vibration] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli [Vibration] celu ma moc co najmniej 15, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
449. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">공격 대상이 3명 이상일 때, 1~3코인이 파괴되지 않고 적중시 마지막 코인의 피해량 +25% (코인당 1회 발동, 집중 전투인 경우, 부위를 대상 1명으로 취급)</style>\n[WhenUse] [MlynarWaiting]이 40이면, 기본 위력 +1\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 마지막 코인의 피해량 +<style="highlight">130</style>%, 보호 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 6 당 피해량 +3% (최대 15%)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -16)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 8 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=3].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [MlynarWaiting], [BeforeAttack], [DefenseUp], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro], [Protection]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">When attacking 3+ targets: If the Coins 1~3 hit without Cracking, the final Coin deals +25% damage (once per Coin; in Focused Encounters, each Part counts as 1 target)</style>\n[WhenUse] At 40 [MlynarWaiting], Base Power +1\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- Gain (Stack consumed / 10) [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the final Coin deals +<style="highlight">130</style>% damage and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +3% damage for every 6 ([Combustion] + [Vibration]) on the main target (max 15%)\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -16)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If 40 [MlynarWaiting] was consumed by this Skill, the leftmost Skill Slot on the Dashboard gains +8 [Aggro] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Przy co najmniej 3 celach ataku: gdy monety 1-3 trafią całe, obrażenia ostatniej monety +25% (1 raz na monetę; w skupionej walce każda część liczy się jako 1 cel)</style>\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40: moc bazowa +1\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia ostatniej monety +<style="highlight">130</style>%, zyskuje: Ochrona 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +3% za każde 6 sumy [Combustion] i [Vibration] głównego celu (maks. 15%)\n[BeforeAttack] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)
450. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=2120921].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5<style="highlight"></style>
451. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Vibration] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=2120921].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5<style="highlight"></style>
452. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n공격 대상이 3명 이상일 때, 1~3코인이 파괴되지 않고 적중시 마지막 코인의 피해량 +<style="highlight">30</style>% (코인당 1회 발동, 집중 전투인 경우, 부위를 대상 1명으로 취급)\n[WhenUse] [MlynarWaiting]이 40이면, 기본 위력 +1\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 마지막 코인의 피해량 +<style="highlight">160</style>%, 보호 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 6 당 피해량 +3% (최대 15%)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -4 (최대 -16)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 8 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=4].desc
   limit: do 1080 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [MlynarWaiting], [BeforeAttack], [DefenseUp], [Combustion], [Vibration], [EndSkill], [EndBattle], [Aggro], [Protection]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [CantIdentify]\nTargets randomly\nIf there are 3+ targets: If the Coins 1~3 hit without Cracking, the final Coin deals +<style="highlight">30</style>% damage (once per Coin; in Focused Encounters, each Part counts as 1 target)\n[WhenUse] At 40 [MlynarWaiting], Base Power +1\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- Gain (Stack consumed / 10) [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the final Coin deals +<style="highlight">160</style>% damage and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +3% damage for every 6 ([Combustion] + [Vibration]) on the main target (max 15%)\n[BeforeAttack] Base Power -4 for every Cracked Coin (max -16)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If 40 [MlynarWaiting] was consumed by this Skill, the leftmost Skill Slot on the Dashboard gains +8 [Aggro] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\nPrzy co najmniej 3 celach ataku: gdy monety 1-3 trafią całe, obrażenia ostatniej monety +<style="highlight">30</style>% (1 raz na monetę; w skupionej walce każda część liczy się jako 1 cel)\n[WhenUse] Jeśli [MlynarWaiting] wynosi 40: moc bazowa +1\n\n[BeforeAttack] Zużywa cały efekt [MlynarWaiting] i stosuje poniższe (wszystkie wartości z zaokrągleniem w dół)\n- Zyskuje: [DefenseUp] (zużyta wartość / 10) (1 raz na turę)\n- Po zużyciu 40: obrażenia ostatniej monety +<style="highlight">160</style>%, zyskuje: Ochrona 2 (1 raz na turę)\n\n[BeforeAttack] Obrażenia +3% za każde 6 sumy [Combustion] i [Vibration] głównego celu (maks. 15%)\n[BeforeAttack] Moc bazowa -4 za każdą zniszczoną monetę (maks. -16)\n[EndSkill] Zyskuje: [MlynarWaiting] 1\n[EndBattle] Jeśli ta umiejętność zużyła 40 efektu [MlynarWaiting], w następnej turze [Aggro] skrajnie lewego slotu umiejętności na panelu sterowania +8 (1 raz na turę)
453. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
454. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120921].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Pasywka E.G.O — nazwa] 협객
   źródło: Passive_Ego.json :: dataList[id=2120911].name
   limit: do 40 znaków
   EN: Wanderer
   PL: Rycerski wojownik
458. [Pasywka E.G.O — opis] 아래 조건 만족 시 [MlynarWaiting] 얻음\n- 자신의 체력 피해 3 당 1 얻음\n- 자신의 보호막 피해 5 당 1 얻음\n- 본인을 제외한 아군이 흐트러지면, 한 명당 10 얻음\n- 본인을 제외한 아군이 사망하면, 한 명당 20 얻음\n\n턴 시작 시 피해로 인한 흐트러짐 상태일 때, [MlynarWaiting]이 40이면, 해당 턴 동안 모든 내성을 2로 고정하고 자신의 흐트러짐을 해제 (전투당 1회, 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2120911].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [MlynarWaiting]
   znaczenie tagów: [MlynarWaiting] = 칼집 속 사람 / Man in Scabbard
   EN: Gain [MlynarWaiting] when meeting one of the following conditions:\n- Gain 1 for every 3 HP damage taken\n- Gain 1 for every 5 Shield HP damage taken\n- Gain 10 per Staggered ally when other allies become Staggered\n- Gain 20 per dead ally when other allies are killed\n\nTurn Start: if this unit is Staggered due to damage, and if this unit has 40+ [MlynarWaiting], fix all of this unit's Resistance values to 2 for the turn and recover from Stagger (once per Encounter; excluding forced Staggers)
   PL: Zyskuje: [MlynarWaiting], gdy spełniony jest warunek poniżej\n- 1 za każde 3 pkt otrzymanych obrażeń HP\n- 1 za każde 5 pkt obrażeń Tarczy\n- 10 za każdego przełamanego sojusznika (poza sobą)\n- 20 za każdego poległego sojusznika (poza sobą)\n\nJeśli na początku tury jest w stanie przełamania od obrażeń, a [MlynarWaiting] wynosi 40, na tę turę wszystkie odporności zostają ustawione na 2 i jednostka wychodzi z przełamania (1 raz na walkę; nie dotyczy wymuszonego przełamania)
459. [Głos E.G.O [battle_awaken_21209_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Głos E.G.O [battle_awaken_21209_1] (E.G.O Activation)] 눈부시지 않다고 두려워하진 말아.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_1].dlg
   limit: do 120 znaków
   EN: Don’t fear the absence of brilliance.
   PL: Nie bój się tego, że nie olśniewa.
461. [Głos E.G.O [battle_awaken_21209_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_2].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Głos E.G.O [battle_awaken_21209_2] (E.G.O Activation)] 이 검은!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_2].dlg
   limit: do 120 znaków
   EN: Rest assured... this sword!
   PL: Ten miecz!
463. [Głos E.G.O [battle_awaken_21209_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_3].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Głos E.G.O [battle_awaken_21209_3] (E.G.O Activation)] 이 명예는!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_3].dlg
   limit: do 120 znaków
   EN: This honor!
   PL: Ten honor!
465. [Głos E.G.O [battle_awaken_21209_4] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_4].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Głos E.G.O [battle_awaken_21209_4] (E.G.O Activation)] 이 영광은!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_4].dlg
   limit: do 120 znaków
   EN: And this glory!
   PL: Ta chwała!
467. [Głos E.G.O [battle_awaken_21209_5] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_5].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Głos E.G.O [battle_awaken_21209_5] (E.G.O Activation)] …빛바래지 않을 테니.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21209_5].dlg
   limit: do 120 znaków
   EN: ... Won't be tarnished.
   PL: …nie wyblakną.
469. [Głos E.G.O [battle_erosion_21209_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Głos E.G.O [battle_erosion_21209_1] (E.G.O Corrosion)] 그리워할 가치 없는 이 시대에,
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_1].dlg
   limit: do 120 znaków
   EN: In this age, this dream,
   PL: W tej epoce niewartej tęsknoty,
471. [Głos E.G.O [battle_erosion_21209_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_2].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Głos E.G.O [battle_erosion_21209_2] (E.G.O Corrosion)] 꿈에,
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_2].dlg
   limit: do 120 znaków
   EN: and this false glory,
   PL: w śnie,
473. [Głos E.G.O [battle_erosion_21209_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_3].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Głos E.G.O [battle_erosion_21209_3] (E.G.O Corrosion)] 허명에.
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_3].dlg
   limit: do 120 znaków
   EN: devoid of anything to get nostalgic over…
   PL: w pustej sławie.
475. [Głos E.G.O [battle_erosion_21209_4] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_4].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Głos E.G.O [battle_erosion_21209_4] (E.G.O Corrosion)] 빛이 난들 눈이 부시진 않겠지…
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21209_4].dlg
   limit: do 120 znaków
   EN: even brilliant lights won't hurt their eyes...
   PL: choćby zabłysło światło, nikogo nie oślepi…

## E.G.O [21210] Move-in Reg. (입주 신고) — Gregor
- postać: Gregor (그레고르) · ID E.G.O: `21210`

477. [Karta E.G.O — nazwa] 입주 신고
   źródło: Egos.json :: dataList[id=21210].name
   limit: do 40 znaków
   EN: Move-in Reg.
   PL: Zameldowanie
478. [Karta E.G.O — opis] 그레고르 전용 EGO 장비
   źródło: Egos.json :: dataList[id=21210].desc
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 입주 신고
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].name ; dataList[id=2121011].levelList[level=3].name ; dataList[id=2121011].levelList[level=4].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] Kqe-1j-23
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].abName ; dataList[id=2121011].levelList[level=3].abName ; dataList[id=2121011].levelList[level=4].abName
   limit: do 40 znaków
   EN: Kqe-1j-23
   PL: Kqe-1j-23
481. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (자신의 [Charge] 위력 - 1)만큼 이 스킬로 부여하는 [Combustion] <noparse>위력 증가</noparse> (최대 2)\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 15 소모하여, 소모한 충전 횟수당 피해량 +1% (최대 15%)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Combustion], [Charge], [BeforeAttack]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Gain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] This Skill inflicts +([Charge] Potency on self - 1) more [Combustion] Potency (max 2)\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n[BeforeAttack] Consume up to 15 [Charge] Count and deal +1% damage for every [Charge] Count consumed (max 15%)
   PL: Moc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Moc efektu [Combustion] nakładanego tą umiejętnością <noparse>rośnie</noparse> o (moc efektu [Charge] na sobie - 1) (maks. 2)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 1)) (maks. 7)\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 15); obrażenia +1% za każdy zużyty punkt licznika (maks. 15%)
482. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 425 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [IDMicroChip]이나 [Binding]이 있으면, [Combustion] 횟수 2 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2121011].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2121011].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [IDMicroChip], [Binding], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip; [Binding] = 속박 / Bind; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has [IDMicroChip] or [Binding],  inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Jeśli cel ma efekt [IDMicroChip] lub [Binding], nakłada: [Combustion] (licznik +2)
484. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [IDMicroChip] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [IDMicroChip]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip
   EN: [OnSucceedAttack] Inflict 1 [IDMicroChip]
   PL: [OnSucceedAttack] Nakłada: [IDMicroChip] 1
485. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
486. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (자신의 [Charge] 위력 - 1)만큼 이 스킬로 부여하는 [Combustion] <noparse>위력 증가</noparse> (최대 2)\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n<style="highlight">- 자신의 [Charge] 횟수가 3 이하면, 추가로 3 증가</style>\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 15 소모하여, 소모한 충전 횟수당 피해량 +<style="highlight">2</style>% (최대 <style="highlight">30</style>%)\n<style="highlight">[EndSkill] 공격 시작 전 효과로 [Charge] 횟수를 15 소모했으면, 자신의 [Charge] 횟수 5 증가</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=3].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [Combustion], [Charge], [BeforeAttack], [EndSkill]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Gain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] This Skill inflicts +([Charge] Potency on self - 1) more [Combustion] Potency (max 2)\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n<style="highlight">- At 3 or fewer [Charge] Count, gain 3 more [Charge] Count</style>\n[BeforeAttack] Consume up to 15 [Charge] Count and deal +<style="highlight">2</style>% damage for every [Charge] Count consumed (max <style="highlight">30</style>%)\n<style="highlight">[EndSkill] If the Before Attack effects consumed 15 [Charge] Count, gain +5 [Charge] Count</style>
   PL: Moc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Moc efektu [Combustion] nakładanego tą umiejętnością <noparse>rośnie</noparse> o (moc efektu [Charge] na sobie - 1) (maks. 2)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 1)) (maks. 7)\n<style="highlight">- Jeśli [Charge] na sobie ma licznik 3 lub mniej, dodatkowo licznik +3</style>\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 15); obrażenia +<style="highlight">2</style>% za każdy zużyty punkt licznika (maks. <style="highlight">30</style>%)\n<style="highlight">[EndSkill] Jeśli efekt sprzed ataku zużył 15 pkt licznika, zyskuje: [Charge] (licznik +5)</style>
487. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">2</style>
488. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttack] Gain +2 [Charge] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [Charge] (licznik +2)</style>
489. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [IDMicroChip] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [IDMicroChip]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip
   EN: [OnSucceedAttack] Inflict 1 [IDMicroChip]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [IDMicroChip] 1<style="highlight"></style>
490. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2121011].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1<style="highlight"></style>
491. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (자신의 [Charge] 위력 - 1)만큼 이 스킬로 부여하는 [Combustion] <noparse>위력 증가</noparse> (최대 2)\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 자신의 [Charge] 횟수가 3 이하면, 추가로 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 15 소모하여, 소모한 충전 횟수당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">45</style>%)\n[EndSkill] 공격 시작 전 효과로 [Charge] 횟수를 15 소모했으면, 자신의 [Charge] 횟수 5 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=4].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [Combustion], [Charge], [BeforeAttack], [EndSkill]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Gain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] This Skill inflicts +([Charge] Potency on self - 1) more [Combustion] Potency (max 2)\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 3 or fewer [Charge] Count, gain 3 more [Charge] Count\n[BeforeAttack] Consume up to 15 [Charge] Count and deal +<style="highlight">3</style>% damage for every [Charge] Count consumed (max <style="highlight">45</style>%)\n[EndSkill] If the Before Attack effects consumed 15 [Charge] Count, gain +5 [Charge] Count
   PL: Moc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Moc efektu [Combustion] nakładanego tą umiejętnością <noparse>rośnie</noparse> o (moc efektu [Charge] na sobie - 1) (maks. 2)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 1)) (maks. 7)\n- Jeśli [Charge] na sobie ma licznik 3 lub mniej, dodatkowo licznik +3\n[BeforeAttack] Zużywa: [Charge] (licznik maks. 15); obrażenia +<style="highlight">3</style>% za każdy zużyty punkt licznika (maks. <style="highlight">45</style>%)\n[EndSkill] Jeśli efekt sprzed ataku zużył 15 pkt licznika, zyskuje: [Charge] (licznik +5)
492. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">3</style>
493. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)<style="highlight"></style>
494. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [IDMicroChip] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121011].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [IDMicroChip]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IDMicroChip] = 주민등록 마이크로칩 / Resident Reg. Microchip
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [IDMicroChip]
   PL: [OnSucceedAttack] Nakłada: [IDMicroChip] <style="highlight">2</style>
495. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 입주 신고
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].name ; dataList[id=2121021].levelList[level=3].name ; dataList[id=2121021].levelList[level=4].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] Kqe-1j-23
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].abName ; dataList[id=2121021].levelList[level=3].abName ; dataList[id=2121021].levelList[level=4].abName
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (최대 공명 수 + 3)만큼 자신의 [Charge] 횟수 증가 (최대 10)\n[BeforeAttack] 피해량 + (자신의 [Charge] 위력 + 횟수 - 1)% (최대 20%)\n[EnemyKill] 자신의 [Charge] 횟수 4 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Combustion], [Charge], [BeforeAttack], [EnemyKill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [CantIdentify]\nTargets randomly\nGain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] Gain +(highest Reson. + 3) [Charge] Count (max 10)\n[BeforeAttack] Deal +([Charge] Potency + Count - 1)% damage (max 20%)\n[EnemyKill] Gain +4 [Charge] Count
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 3)) (maks. 10)\n[BeforeAttack] Obrażenia +(moc + licznik efektu [Charge] na sobie - 1)% (maks. 20%)\n[EnemyKill] Zyskuje: [Charge] (licznik +4)
498. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
499. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [IDMicroChip] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2121021].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2121021].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2121021].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (최대 공명 수 + 3)만큼 자신의 [Charge] 횟수 증가 (최대 10)\n[BeforeAttack] 피해량 + (자신의 [Charge] 위력 + 횟수 - 1) x <style="highlight">2</style>% (최대 <style="highlight">40</style>%)\n[EnemyKill]\n- 자신의 [Charge] 횟수 4 증가\n<style="highlight">- 다음 턴에 [AttackDmgUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Combustion], [Charge], [BeforeAttack], [EnemyKill], [AttackDmgUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EnemyKill] = [적 처치 시] / [On Kill]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantIdentify]\nTargets randomly\nGain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] Gain +(highest Reson. + 3) [Charge] Count (max 10)\n[BeforeAttack] Deal +(([Charge] Potency + Count - 1) x <style="highlight">2</style>)% damage (max <style="highlight">40</style>%)\n[EnemyKill]\n- Gain +4 [Charge] Count\n<style="highlight">- Gain 1 [AttackDmgUp] next turn (once per turn)</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 3)) (maks. 10)\n[BeforeAttack] Obrażenia +(moc + licznik efektu [Charge] na sobie - 1) x <style="highlight">2</style>% (maks. <style="highlight">40</style>%)\n[EnemyKill]\n- Zyskuje: [Charge] (licznik +4)\n<style="highlight">- Zyskuje na następną turę: [AttackDmgUp] 1 (1 raz na turę)</style>
502. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +<style="highlight">2</style>)
503. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] <style="highlight">[OnStartCoin] 자신의 [Charge] 횟수 최대 8 소모</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnStartCoin] Consume up to 8 [Charge] Count</style>
   PL: <style="highlight">[OnStartCoin] Zużywa: [Charge] (licznik maks. 8)</style>
504. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 이 코인에서 [Charge] 횟수를 소모했으면, 이 코인 최종 피해량의 (소모한 충전 횟수 x 5)%만큼 질투 피해 (최소 5%, 최대 40%)</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttack] If this Coin consumed [Charge] Count, deal Envy damage equal to ([Charge] Count consumed x 5)% of this Coin's final damage (min 5%, max 40%)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ta moneta zużyła licznik efektu [Charge], zadaje obrażenia od Zazdrości równe (zużyty licznik x 5)% jej obrażeń końcowych (min. 5%, maks. 40%)</style>
505. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n아래 조건 만족 시 코인 위력 +1 (최대 3)\n- 메인 타겟의 [Combustion] 위력 6당\n- (자신의 [Charge] 위력 - 1)만큼\n[BeforeAttack] (최대 공명 수 + 3)만큼 자신의 [Charge] 횟수 증가 (최대 10)\n[BeforeAttack] 피해량 + (자신의 [Charge] 위력 + 횟수 - 1) x <style="highlight">3</style>% (최대 <style="highlight">60</style>%)\n[EnemyKill]\n- 자신의 [Charge] 횟수 4 증가\n- 다음 턴에 [AttackDmgUp] 1 얻음 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Combustion], [Charge], [BeforeAttack], [EnemyKill], [AttackDmgUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Combustion] = 화상 / Burn; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EnemyKill] = [적 처치 시] / [On Kill]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantIdentify]\nTargets randomly\nGain Coin Power based on the following conditions (max 3):\n- Coin Power +1 for every 6 [Combustion] Potency on the main target\n- Gain Coin Power equal to ([Charge] Potency on self - 1)\n[BeforeAttack] Gain +(highest Reson. + 3) [Charge] Count (max 10)\n[BeforeAttack] Deal +(([Charge] Potency + Count - 1) x <style="highlight">3</style>)% damage (max <style="highlight">60</style>%)\n[EnemyKill]\n- Gain +4 [Charge] Count\n- Gain 1 [AttackDmgUp] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc monety +1 za spełnione warunki (maks. 3):\n- za każde 6 mocy efektu [Combustion] głównego celu\n- tyle razy, ile wynosi (moc efektu [Charge] na sobie - 1)\n[BeforeAttack] Zyskuje: [Charge] (licznik +(najwyższy rezonans + 3)) (maks. 10)\n[BeforeAttack] Obrażenia +(moc + licznik efektu [Charge] na sobie - 1) x <style="highlight">3</style>% (maks. <style="highlight">60</style>%)\n[EnemyKill]\n- Zyskuje: [Charge] (licznik +4)\n- Zyskuje na następną turę: [AttackDmgUp] 1 (1 raz na turę)
506. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">+3</style> [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +<style="highlight">3</style>)
507. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [IDMicroChip] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnStartCoin] 자신의 [Charge] 횟수 최대 8 소모<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Consume up to 8 [Charge] Count<style="highlight"></style>
   PL: [OnStartCoin] Zużywa: [Charge] (licznik maks. 8)<style="highlight"></style>
509. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이 코인에서 [Charge] 횟수를 소모했으면, 이 코인 최종 피해량의 (소모한 충전 횟수 x 5)%만큼 질투 피해 (최소 5%, 최대 40%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2121021].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] If this Coin consumed [Charge] Count, deal Envy damage equal to ([Charge] Count consumed x 5)% of this Coin's final damage (min 5%, max 40%)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli ta moneta zużyła licznik efektu [Charge], zadaje obrażenia od Zazdrości równe (zużyty licznik x 5)% jej obrażeń końcowych (min. 5%, maks. 40%)<style="highlight"></style>
510. [Pasywka E.G.O — nazwa] 전입 신고 처리
   źródło: Passive_Ego.json :: dataList[id=2121011].name
   limit: do 40 znaków
   EN: Processing Transfer Reg
   PL: Rozpatrzenie zgłoszenia meldunkowego
511. [Pasywka E.G.O — opis] 최대 공명 수가 3 이상이면, 스킬 적중 시 메인 타겟에게 다음 턴에 [Binding] 1 부여 (턴당 1회)\n\n자신의 [Charge] 위력이 3 이상이면, 자신이 [Charge] 횟수를 얻거나 소모하는 기본 스킬 및 적에게 [Combustion] 위력 또는 횟수를 부여하는 기본 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=2121011].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Charge], [Combustion]
   znaczenie tagów: [Binding] = 속박 / Bind; [Charge] = 충전 / Charge; [Combustion] = 화상 / Burn
   EN: At 3+ highest Reson.: On Hit using a Skill, inflict 1 [Binding] next turn on the main target (once per turn)\n\nAt 3+ [Charge] Potency, the following Base Skills deal +10% damage:\n- Base Skills that gain or consume [Charge] Count\n- Base Skills that inflict [Combustion] Potency or Count on the enemy
   PL: Przy najwyższym rezonansie co najmniej 3: trafienie umiejętnością nakłada na główny cel na następną turę: [Binding] 1 (1 raz na turę)\n\nJeśli moc efektu [Charge] na sobie wynosi co najmniej 3: obrażenia +10% dla umiejętności bazowych, które zyskują lub zużywają licznik efektu [Charge], oraz tych, które nakładają na wrogów moc lub licznik efektu [Combustion]
512. [Głos E.G.O [battle_awaken_21210_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21210_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Głos E.G.O [battle_awaken_21210_1] (E.G.O Activation)] …하! 좋아, 제대로 뽑혔군! 협조하지 않는 견학생은…! 규칙 A62GBFE1을 집행한다!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_awaken_21210_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Hah! Clawed out a real catch! Now, any tourists who refuse to cooperate...\nwill be processed under Rule A62GBFE1!
   PL: …Ha! Dobra, porządnie wyciągnięty! Zwiedzający, który nie współpracuje…!\nEgzekwuję przepis A62GBFE1!
514. [Głos E.G.O [battle_erosion_21210_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21210_1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Głos E.G.O [battle_erosion_21210_1] (E.G.O Corrosion)] 관리자 호출… 실패, 실패. 재부팅… 거절됨, 거절됨! 포획 절차를 계속, 계속! 계속 수행해!!!
   źródło: EGOVoiceDig/Voice_EGO_Gregor_12.json :: dataList[id=battle_erosion_21210_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Calling Administrator... FAILED, FAILED. Rebooting... DENIED, DENIED!\nCapture Protocol... CONTINUE, CONTINUE! CONTINUE PROTOCOL EXECUTION!!
   PL: Wezwanie administratora… nieudane, nieudane. Restart… odmowa, odmowa!\nKontynuować procedurę schwytania, kontynuować! Kontynuować!!!

## E.G.O (dodatkowe): Passive_Ego
- plik gry: `Passive_Ego.json`

516. [E.G.O (dodatkowe) [50001] — nazwa] 매지컬 아르카나
   źródło: Passive_Ego.json :: dataList[id=50001].name
   limit: do 40 znaków
   EN: Magical Arcana
   PL: Magical Arcana
517. [E.G.O (dodatkowe) [50001] — opis] 마법소녀 인격 또는 마법소녀 E.G.O 출격 인원 수가 일정 수 이상이면 아래 효과 발동 (인격, E.G.O 중복 적용 가능)\n(2) 아군 마법소녀 인격 또는 마법소녀 E.G.O의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Activate the following effects based on the number of "Magical Girl" Identities or "Magical Girl" E.G.O on the field (Identities and E.G.O are counted together)\n(2) Allied "Magical Girl" Identity's or allied "Magical Girl" E.G.O's Skills deal +10% damage
   PL: Gdy wystawiono odpowiednio dużo Tożsamości lub E.G.O Magicznych Dziewczyn, działa poniższy efekt (liczą się łącznie)\n(2) Obrażenia umiejętności sojuszniczych Tożsamości i E.G.O Magicznych Dziewczyn +10%
518. [E.G.O (dodatkowe) [50001] — podsumowanie] (2) 마법소녀 인격, EGO의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].summary
   limit: do 120 znaków
   EN: (2) Magical Girl Identities / E.G.O deal +10% damage using Skills
   PL: (2) Obrażenia umiejętności Tożsamości i E.G.O Magicznych Dziewczyn +10%
519. [E.G.O (dodatkowe) [50002] — nazwa] 매지컬 아르카나
   źródło: Passive_Ego.json :: dataList[id=50002].name
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [E.G.O (dodatkowe) [50002] — opis] (3) 모든 아군의 빼기 코인 스킬 피해량 +10%\n'눈물로 벼려낸 검' E.G.O 스킬로 메인 타겟인 적에게 공격 종료시, [DespairKnightEGOAlly] 1 부여 (턴당 1회)
   źródło: Passive_Ego.json :: dataList[id=50002].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [DespairKnightEGOAlly]
   znaczenie tagów: [DespairKnightEGOAlly] = 잊혀진 기사의 검 / Sword of a Forgotten Knight
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAt Attack End against the enemy main target of "The Sword Sharpened with Tears" E.G.O Skill, inflict 1 [DespairKnightEGOAlly] (once per turn)
   PL: (3) Obrażenia umiejętności z monetami ujemnymi wszystkich sojuszników +10%\nPo ataku umiejętnością E.G.O ‘Miecz Hartowany Łzami’ nakłada na wroga będącego głównym celem: [DespairKnightEGOAlly] 1 (1 raz na turę)
521. [E.G.O (dodatkowe) [50002] — podsumowanie] (3) 모든 아군 빼기 코인 스킬 피해량 +10%, '눈물로 벼려낸 검' 공격 종료시, [DespairKnightEGOAlly] 1 부여
   źródło: Passive_Ego.json :: dataList[id=50002].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [DespairKnightEGOAlly]
   znaczenie tagów: [DespairKnightEGOAlly] = 잊혀진 기사의 검 / Sword of a Forgotten Knight
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAttack End of "The Sword Sharpened with Tears": Inflict 1 [DespairKnightEGOAlly]
   PL: (3) Sojusznicy: obrażenia umiejętności z monetami ujemnymi +10%; po ataku ‘Mieczem Hartowanym Łzami’ nakłada: [DespairKnightEGOAlly] 1

## E.G.O (dodatkowe): EGOVoiceDig/Voice_EGO_Common_998
- plik gry: `EGOVoiceDig/Voice_EGO_Common_998.json`

522. [E.G.O (dodatkowe) [battle_awaken_201011_1] — kwestia] 기회의 찰나를 유예하겠소…!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_201011_1].dlg
   limit: do 120 znaków
   EN: Defer I shall, this glimpse of an opportunity...!
   PL: Chwilę sposobności… odroczę…!
523. [E.G.O (dodatkowe) [battle_awaken_203011_1] — kwestia] 특색 나리를 보좌할 절호의 기회! 가자아! 로시난테!!!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_203011_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Tis our chance to serve as a squire to the Color Fixer!\nLet us sally forth, Rocinante!!!
   PL: Oto sposobność, by służyć mości Barwnemu Fikserowi!\nNaprzó-ód! Rosynancie!!!
524. [E.G.O (dodatkowe) [battle_awaken_203011_2] — kwestia] 특색 나리를 보좌할 절호의 기회! 가자아! 로시난테!!!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_203011_2].dlg
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [E.G.O (dodatkowe) [battle_awaken_206011_1] — kwestia] 지옥의 불구덩이도, 씻어낸다면 결국 사그러지기 마련이죠.
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_206011_1].dlg
   limit: do 120 znaków
   EN: A coursing river will wash away even the fires of hell.
   PL: Nawet piekielne ognie gasną w końcu, gdy je zmyć.
526. [E.G.O (dodatkowe) [battle_awaken_206011_2] — kwestia] 지옥의 불구덩이도, 씻어낸다면 결국 사그러지기 마련이죠.
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_206011_2].dlg
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [E.G.O (dodatkowe) [battle_awaken_205011_1] — kwestia] 속박했습니다. 짧지만 전투의 효율을 낮출 것입니다, 관리자 님.
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_205011_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I have bound the enemy, Manager. This maneuver will,\nalbeit briefly, reduce their combat effectiveness.
   PL: Związałem przeciwnika. Na krótko obniży to\njego skuteczność bojową, Kierowniku.
528. [E.G.O (dodatkowe) [battle_awaken_211011_1] — kwestia] 이것으로 마무리 짓겠습니다, 관리자 님. 영거리 격발!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=battle_awaken_211011_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'll put an end to this here, Executive Manager.\nPoint-blank fire!
   PL: Tym to zakończę, Kierowniku.\nStrzał z przyłożenia!
529. [E.G.O (dodatkowe) [9SV-EGO-01] — kwestia] 이제 정신 좀 차리라고… 아저씨!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=9SV-EGO-01].dlg
   limit: do 120 znaków
   EN: C'mon, Stubbles... Snap out of it!
   PL: Ocknij się wreszcie… stary!
530. [E.G.O (dodatkowe) [9SV-EGO-02] — kwestia] 그렉, 잠깐만 얼어있어!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=9SV-EGO-02].dlg
   limit: do 120 znaków
   EN: Stay frozen for a while, Greg!
   PL: Greg, zamarznij na chwilkę!
531. [E.G.O (dodatkowe) [9SV-EGO-04] — kwestia] 파우스트가… 틈을 만들겠습니다.
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=9SV-EGO-04].dlg
   limit: do 120 znaków
   EN: Faust will... make an opening.
   PL: Faust… zrobi wyłom.
532. [E.G.O (dodatkowe) [9SV-EGO-05] — kwestia] 싱클레어 씨… 뒤는, 맡길게요…!
   źródło: EGOVoiceDig/Voice_EGO_Common_998.json :: dataList[id=9SV-EGO-05].dlg
   limit: do 120 znaków
   EN: Sinclair... I'll leave the rest to you...!
   PL: Sinclair… resztę zostawiam tobie…!

## E.G.O (dodatkowe): EGOVoiceDig/Voice_EGO_Enemy_999
- plik gry: `EGOVoiceDig/Voice_EGO_Enemy_999.json`

533. [E.G.O (dodatkowe) [battle_8099_s4_1-02] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s4_1-02].desc
   limit: do 120 znaków
   EN: Skill Activation
   PL: Użycie umiejętności
534. [E.G.O (dodatkowe) [battle_8099_s4_1-02] — kwestia] 장난이 길었군.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s4_1-02].dlg
   limit: do 120 znaków
   EN: Enough games.
   PL: Dość tych zabaw.
535. [E.G.O (dodatkowe) [battle_8099_s2_2-01] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s2_2-01].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [E.G.O (dodatkowe) [battle_8099_s2_2-01] — kwestia] 전원,
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s2_2-01].dlg
   limit: do 120 znaków
   EN: Complete and total...
   PL: Wszystkich…
537. [E.G.O (dodatkowe) [battle_8099_s2_2-02] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s2_2-02].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [E.G.O (dodatkowe) [battle_8099_s2_2-02] — kwestia] 처형이다!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8099_s2_2-02].dlg
   limit: do 120 znaków
   EN: Extermination!
   PL: …stracić!
539. [E.G.O (dodatkowe) [battle_ak_8105_1-02] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_ak_8105_1-02].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [E.G.O (dodatkowe) [battle_ak_8105_1-02] — kwestia] 나는 호수를 몬다… 이 도시를 몬다…\n나는 이것의 심장을 움켜쥐어 악의 뿌리를 끊어낼 것이니…!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_ak_8105_1-02].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I am the Captain of this Lake... of the City...\nI shall seize this beast's heart and sever the evil from its roots!
   PL: Ja steruję Jeziorem… steruję tym Miastem…\nChwycę serce tej bestii i wyrwę zło z korzeniem…!
541. [E.G.O (dodatkowe) [battle_selection1_8105_1] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_selection1_8105_1].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [E.G.O (dodatkowe) [battle_selection1_8105_1] — kwestia] 그래, 내 심장을 부수고… 내 머리에 구멍을 뚫어라, 이스마엘…!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_selection1_8105_1].dlg
   limit: do 120 znaków
   EN: Yes... Break my heart open and impale my skull, Ishmael!
   PL: Tak… roztrzaskaj mi serce… i przebij czaszkę, Ishmael…!
543. [E.G.O (dodatkowe) [battle_selection2_8105_1] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_selection2_8105_1].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [E.G.O (dodatkowe) [battle_selection2_8105_1] — kwestia] 에이해브는 영원히, 에이해브다…!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_selection2_8105_1].dlg
   limit: do 120 znaków
   EN: Once an Ahab... shall be Ahab evermore...!
   PL: Ahab na wieki… pozostanie Ahab…!
545. [E.G.O (dodatkowe) [battle_sacrifice_8106_1] — opis] 페이즈 시작
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_sacrifice_8106_1].desc
   limit: do 120 znaków
   EN: Phase Start
   PL: Początek fazy
546. [E.G.O (dodatkowe) [battle_sacrifice_8106_1] — kwestia] 자, 너를 깎아 내라!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_sacrifice_8106_1].dlg
   limit: do 120 znaków
   EN: Now, carve yourself in my stead!
   PL: Dalej, oddaj cząstkę siebie!
547. [E.G.O (dodatkowe) [battle_sacrifice_8106_2] — opis] 페이즈 시작
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_sacrifice_8106_2].desc
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [E.G.O (dodatkowe) [battle_sacrifice_8106_2] — kwestia] 때가 왔다, 선원들이여!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_sacrifice_8106_2].dlg
   limit: do 120 znaków
   EN: The time is finally upon us, my dear crew!
   PL: Nadszedł czas, załogo!
549. [E.G.O (dodatkowe) [battle_order_attack_8106] — opis] 원호공격
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_order_attack_8106].desc
   limit: do 120 znaków
   EN: Assist Attack
   PL: Atak Wspierający
550. [E.G.O (dodatkowe) [battle_order_attack_8106] — kwestia] 엄호해라!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_order_attack_8106].dlg
   limit: do 120 znaków
   EN: Cover me!
   PL: Osłaniać mnie!
551. [E.G.O (dodatkowe) [battle_order_defence_8106] — opis] 원호방어
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_order_defence_8106].desc
   limit: do 120 znaków
   EN: Assist Defense
   PL: Osłanianie
552. [E.G.O (dodatkowe) [battle_order_defence_8106] — kwestia] 자, 막아내라!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_order_defence_8106].dlg
   limit: do 120 znaków
   EN: Defend me now!
   PL: Dalej, odeprzeć ich!
553. [E.G.O (dodatkowe) [battle_entry_10001_1] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_1].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [E.G.O (dodatkowe) [battle_entry_10001_1] — kwestia] 길이 보이지 않을 때, 어디로 어떻게 나아가야 할지 모를 때…
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you lose sight of your path,\nwhen you no longer know which road to take...
   PL: Kiedy nie widać drogi,\nkiedy nie wiadomo, dokąd i jak iść…
555. [E.G.O (dodatkowe) [battle_entry_10001_2] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_2].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [E.G.O (dodatkowe) [battle_entry_10001_2] — kwestia] 그래서 길잡이가 있는 겁니다,
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_2].dlg
   limit: do 120 znaków
   EN: The guide shall show you the way,
   PL: Po to właśnie jest przewodnik,
557. [E.G.O (dodatkowe) [battle_entry_10001_3] — opis] 스킬 발동
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_3].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [E.G.O (dodatkowe) [battle_entry_10001_3] — kwestia] 단테.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_entry_10001_3].dlg
   limit: do 120 znaków
   EN: Dante.
   PL: Dante.
559. [E.G.O (dodatkowe) [battle_8173_phaseclear_2] — kwestia] 역겹군.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phaseclear_2].dlg
   limit: do 120 znaków
   EN: How revolting.
   PL: Obrzydliwe.
560. [E.G.O (dodatkowe) [battle_8173_phaseclear_3] — kwestia] 우리에게 안식은 없다.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phaseclear_3].dlg
   limit: do 120 znaków
   EN: No repose shall await us.
   PL: Nie ma dla nas wytchnienia.
561. [E.G.O (dodatkowe) [battle_8173_kill_1] — kwestia] 아니, 너는 더 고통스러워야 해!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_kill_1].dlg
   limit: do 120 znaków
   EN: No, you must suffer more!
   PL: Nie, musisz cierpieć bardziej!
562. [E.G.O (dodatkowe) [battle_8173_kill_2] — kwestia] 우리는 숨을 쉴 자격조차 없지.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_kill_2].dlg
   limit: do 120 znaków
   EN: We do not even deserve to breathe this air.
   PL: Nie zasługujemy nawet na oddech.
563. [E.G.O (dodatkowe) [battle_8173_kill_3] — kwestia] 눈을 감아라, 비참하게.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_kill_3].dlg
   limit: do 120 znaków
   EN: Embrace this wretched death.
   PL: Zamknij oczy w nędzy.
564. [E.G.O (dodatkowe) [battle_8173_skill_1] — kwestia] 파멸의 순간이지.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_skill_1].dlg
   limit: do 120 znaków
   EN: The moment of ruin is nigh.
   PL: Oto chwila zagłady.
565. [E.G.O (dodatkowe) [battle_8173_skill_2] — kwestia] 모두가 고통의 밑바닥 속에서 몸부림치기를!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_skill_2].dlg
   limit: do 120 znaków
   EN: Let all writhe in the deepest chasm of suffering!
   PL: Niech wszyscy wiją się na samym dnie cierpienia!
566. [E.G.O (dodatkowe) [battle_8173_phase_1_1] — kwestia] 어디에 있지...? 내게로 와, 캐서린!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phase_1_1].dlg
   limit: do 120 znaków
   EN: Where are you...? Come to my embrace, Catherine!
   PL: Gdzie jesteś…? Przyjdź do mnie, Catherine!
567. [E.G.O (dodatkowe) [battle_8173_phase_1_2] — kwestia] 히스클리프!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phase_1_2].dlg
   limit: do 120 znaków
   EN: Heathcliff!
   PL: Heathcliff!
568. [E.G.O (dodatkowe) [battle_8173_phase_1_3] — kwestia] 어딘가에... 네 목소리가 들려. 아아 제발...
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phase_1_3].dlg
   limit: do 120 znaków
   EN: Where... where are... I can hear your voice. Oh, please...
   PL: Gdzieś… słyszę twój głos. Ach, błagam…
569. [E.G.O (dodatkowe) [battle_8173_phase_2] — kwestia] 부디 고통 속에서 깨어나길, 나의 캐서린.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phase_2].dlg
   limit: do 120 znaków
   EN: May you wake in torment, my dear Catherine.
   PL: Obyś obudziła się w męce, moja Catherine.
570. [E.G.O (dodatkowe) [battle_8173_phase_3] — kwestia] 부탁이야, 캐서린. 차라리 내 앞에 나타나서... 나를 찢어놓아줘.\n나는 네 눈을 보면서 죽어갈테니.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=battle_8173_phase_3].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Please, Catherine. Appear before me and tear me asunder.\nLet me see your eyes as I expire.
   PL: Błagam, Catherine. Ukaż mi się… i rozszarp mnie.\nBędę umierał, patrząc ci w oczy.
571. [E.G.O (dodatkowe) [7SV-016] — kwestia] 이제 그만 달리는 걸 멈추렴.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-016].dlg
   limit: do 120 znaków
   EN: You can stop galloping onward, now.
   PL: Przestań już gnać, dziecino.
572. [E.G.O (dodatkowe) [7SV-017] — kwestia] 이 연약한 자들과 무슨 모험을 떠나겠다는 거니.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-017].dlg
   limit: do 120 znaków
   EN: What adventure could you possibly embark on, with such frail souls?
   PL: Na jakąż to przygodę chcesz ruszyć z tymi słabeuszami?
573. [E.G.O (dodatkowe) [S703V-1312] — kwestia] 내 이름은… 키호테!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=S703V-1312].dlg
   limit: do 120 znaków
   EN: My name... is Quixote!
   PL: Imię me… Quixote!
574. [E.G.O (dodatkowe) [S703V-1313] — kwestia] 돈키호테! 이 창으로, 그 허황되고 유치한 꿈을… 끝내겠다!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=S703V-1313].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I, Don Quixote, declare upon my honor:\nthis lance shall end that hollow, juvenile dream!
   PL: Don Quixote! Tą kopią…\npołożę kres temu próżnemu, dziecinnemu snowi!
575. [E.G.O (dodatkowe) [S703V-1314] — kwestia] 내 이름은 산초!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=S703V-1314].dlg
   limit: do 120 znaków
   EN: My name is Sancho!
   PL: Nazywam się Sancho!
576. [E.G.O (dodatkowe) [S703V-1314-1] — kwestia] 이 창으로 곪아 썩은 나태한 꿈을 끝내겠습니다!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=S703V-1314-1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: And I, Sancho, declare upon my honor:\nthis lance shall end that festering, slothful dream!
   PL: Tą kopią położę kres\ntemu zgniłemu, gnuśnemu snowi!
577. [E.G.O (dodatkowe) [7SV-104-01] — kwestia] 꿈에 닿을 수 없더라도…
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-104-01].dlg
   limit: do 120 znaków
   EN: No matter how impossible it may be...
   PL: Choćbym nie dosięgła marzenia…
578. [E.G.O (dodatkowe) [7SV-104-02] — kwestia] 닿을 때까지…
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-104-02].dlg
   limit: do 120 znaków
   EN: Until I reach that dream...
   PL: Dopóki go nie dosięgnę…
579. [E.G.O (dodatkowe) [7SV-104-03] — kwestia] 저는 달려 나가겠습니…
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-104-03].dlg
   limit: do 120 znaków
   EN: I'll keep pushing to the—
   PL: Będę gnać naprzó-
580. [E.G.O (dodatkowe) [7SV-104-04] — kwestia] 아니… 이 몸은 끝까지 달려나가겠소!!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=7SV-104-04].dlg
   limit: do 120 znaków
   EN: Nay... I shall gallop ever-onward, unbroken, unrelenting to the end!!
   PL: Nie… ta oto rycerka będzie gnać aż do końca!!
581. [E.G.O (dodatkowe) [8SV-033] — kwestia] 나를 여기까지 몬 것도 징한 일이다.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=8SV-033].dlg
   limit: do 120 znaków
   EN: I'll be frank, y'all. Real impressed that you even pushed me this far.
   PL: Żeby mnie aż tu dopchać, to nie byle co, ady.
582. [E.G.O (dodatkowe) [8SV-033-1] — kwestia] 근디 요시히데야…
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=8SV-033-1].dlg
   limit: do 120 znaków
   EN: But... Yoshihide...
   PL: Ino, Yoshihide…
583. [E.G.O (dodatkowe) [8SV-033-2] — kwestia] 이길라믄 그 칼을 싸게싸게 뽑았어야제!
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=8SV-033-2].dlg
   limit: do 120 znaków
   EN: ...Ya darn sure oughta've unsheathed that sword if ya really wanted to win!
   PL: Kto chce wygrać, ten miecz dobywa migiem, przeca!
584. [E.G.O (dodatkowe) [8SV-043] — kwestia] 영광으로 여기거라. 이 환의 힘을 목도하는 것은 너희가 처음이니.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=8SV-043].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Be honored in my presence, for you... \n... are the first to witness the power of this Bolus.
   PL: Poczytajcie to sobie za zaszczyt. Jesteście pierwszymi,\nktórzy ujrzą moc tej pigułki.
585. [E.G.O (dodatkowe) [HONGLU_EMOTION_HAPPY] — kwestia] 기쁨
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=HONGLU_EMOTION_HAPPY].dlg
   limit: do 120 znaków
   EN: Happiness
   PL: Radość
586. [E.G.O (dodatkowe) [HONGLU_EMOTION_ANGRY] — kwestia] 분노
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=HONGLU_EMOTION_ANGRY].dlg
   limit: do 120 znaków
   EN: Wrath
   PL: Gniew
587. [E.G.O (dodatkowe) [HONGLU_EMOTION_SAD] — kwestia] 슬픔
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=HONGLU_EMOTION_SAD].dlg
   limit: do 120 znaków
   EN: Sorrow
   PL: Smutek
588. [E.G.O (dodatkowe) [HONGLU_EMOTION_JOY] — kwestia] 즐거움
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=HONGLU_EMOTION_JOY].dlg
   limit: do 120 znaków
   EN: Joy
   PL: Uciecha
589. [E.G.O (dodatkowe) [9SV-BAT14-02-1] — kwestia] 애타게 기다렸고
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT14-02-1].dlg
   limit: do 120 znaków
   EN: Anxiously I have awaited
   PL: Czekając z utęsknieniem,
590. [E.G.O (dodatkowe) [9SV-BAT14-02-2] — kwestia] 절실히 기대했으며
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT14-02-2].dlg
   limit: do 120 znaków
   EN: Desperately I have hoped
   PL: pragnąc rozpaczliwie,
591. [E.G.O (dodatkowe) [9SV-BAT14-02-3] — kwestia] 헤아릴 수 없이 원망했으니
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT14-02-3].dlg
   limit: do 120 znaków
   EN: Beyond all reckoning, I have blamed
   PL: przeklinając bez miary,
592. [E.G.O (dodatkowe) [9SV-BAT14-02-4] — kwestia] 이 순간조차, 베어내리라.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT14-02-4].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: And so, this moment, too...\nshall be severed.
   PL: i tę chwilę…\nprzetnę.
593. [E.G.O (dodatkowe) [9SV-BAT2-07-07] — kwestia] 붉은 점.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT2-07-07].dlg
   limit: do 120 znaków
   EN: Crimson Point.
   PL: Szkarłatny punkt.
594. [E.G.O (dodatkowe) [9SV-BAT1-13] — kwestia] …베어내겠습니다.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=9SV-BAT1-13].dlg
   limit: do 120 znaków
   EN: ... I will cut him down.
   PL: …Zetnę go.
595. [E.G.O (dodatkowe) [10SV-067] — kwestia] 가시질 않는 의문들이 있다. 하지만… 누군가에게 질문을 던져선 안 돼.
   źródło: EGOVoiceDig/Voice_EGO_Enemy_999.json :: dataList[id=10SV-067].dlg
   limit: do 120 znaków
   EN: (brak wersji angielskiej)
   PL: Są pytania, które nie dają spokoju. Ale… nie wolno ich nikomu zadawać.

## E.G.O (dodatkowe): EGOVoiceDig/Voice_EGO_Ishmael_8
- plik gry: `EGOVoiceDig/Voice_EGO_Ishmael_8.json`

596. [E.G.O (dodatkowe) [battle_special_1] — opis] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_special_1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [E.G.O (dodatkowe) [battle_special_1] — kwestia] 내가 모는 배가 좀 흔들릴 테니 다들 꽉 잡아!
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_special_1].dlg
   limit: do 120 znaków
   EN: This is going to be one bumpy voyage. Everyone, hold on to something!
   PL: Mój statek trochę pobuja, więc trzymajcie się mocno!
598. [E.G.O (dodatkowe) [battle_special_2] — opis] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_special_2].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [E.G.O (dodatkowe) [battle_special_2] — kwestia] 바라고 있어, 내가 가고 싶은 방향.
   źródło: EGOVoiceDig/Voice_EGO_Ishmael_8.json :: dataList[id=battle_special_2].dlg
   limit: do 120 znaków
   EN: Chart your own way. Your path. That is my wish.
   PL: Pragnę płynąć tam, dokąd sama chcę.
