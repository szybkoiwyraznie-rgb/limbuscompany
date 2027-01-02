# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część r) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Enemy_Mirror7-extreme
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Enemy_Mirror7-extreme.json`

1. [Umiejętność wroga [7104701] (ulepszenie 1) — nazwa] 돌격
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104701].levelList[level=1].name
   limit: do 40 znaków
   EN: Raid
   PL: Szturm
2. [Umiejętność wroga [7104701] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 3+ [Vibration], Coin Power +1
   PL: [WhenUse] Jeśli [Vibration] celu wynosi co najmniej 3: moc monety +1
3. [Umiejętność wroga [7104701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
4. [Umiejętność wroga [7104701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Umiejętność wroga [7104701] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104701].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
6. [Umiejętność wroga [7104702] (ulepszenie 1) — nazwa] 표적 무력화
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104702].levelList[level=1].name
   limit: do 40 znaków
   EN: Neutralize Target
   PL: Obezwładnienie Celu
7. [Umiejętność wroga [7104702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104702].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Umiejętność wroga [7104702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
9. [Umiejętność wroga [7104702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
10. [Umiejętność wroga [7104703] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104703].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate HP Bullet
   PL: Aktywacja Pocisków HP
11. [Umiejętność wroga [7104703] (ulepszenie 1) — opis] [WhenUse] 체력 20 회복
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 20 HP
   PL: [WhenUse] Odzyskuje 20 pkt HP
12. [Umiejętność wroga [7104704] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104704].levelList[level=1].name
   limit: do 40 znaków
   EN: Takedown
   PL: Pacyfikacja
13. [Umiejętność wroga [7104704] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 4 이상이면, 기본 위력 +2
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 4+ [Vibration], Base Power +2
   PL: [WhenUse] Jeśli [Vibration] celu wynosi co najmniej 4: moc bazowa +2
14. [Umiejętność wroga [7104704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
15. [Umiejętność wroga [7104801] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104801].levelList[level=1].name
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność wroga [7104801] (ulepszenie 1) — opis] [WhenUse] 체력 20 회복
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104801].levelList[level=1].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [7104802] (ulepszenie 1) — nazwa] 방호
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104802].levelList[level=1].name
   limit: do 40 znaków
   EN: Shelter
   PL: Osłona
18. [Umiejętność wroga [7104802] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 [ResultEnhancement] 1 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [ResultEnhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [WinDuel] Apply 1 [ResultEnhancement] to 2 random allies next turn
   PL: [WinDuel] Nakłada na 2 losowych sojuszników na następną turę: [ResultEnhancement] 1
19. [Umiejętność wroga [7104803] (ulepszenie 1) — nazwa] 엄호
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104803].levelList[level=1].name
   limit: do 40 znaków
   EN: Cover
   PL: Osłona
20. [Umiejętność wroga [7104803] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Apply 2 [Protection] to 2 random other allies next turn
   PL: [WhenUse] Nakłada na 2 losowych sojuszników (poza sobą) na następną turę: [Protection] 2
21. [Umiejętność wroga [7104803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 1
22. [Umiejętność wroga [7104901] (ulepszenie 1) — nazwa] 출입 금지
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104901].levelList[level=1].name
   limit: do 40 znaków
   EN: Do Not Enter
   PL: Wstęp Wzbroniony
23. [Umiejętność wroga [7104901] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 4 이상이면, 기본 위력 +2
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 4+ [Burst], Base Power +2
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 4: moc bazowa +2
24. [Umiejętność wroga [7104901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
25. [Umiejętność wroga [7104902] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104902].levelList[level=1].name
   limit: do 40 znaków
   EN: Subdue
   PL: Pacyfikacja
26. [Umiejętność wroga [7104902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 3당, 코인 위력 +1 (최대 2)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Coin Power +1 for every 3 [Burst] on target (max 2)
   PL: [WhenUse] Moc monety +1 za każde 3 pkt efektu [Burst] celu (maks. 2)
27. [Umiejętność wroga [7104902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
28. [Umiejętność wroga [7104902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
29. [Umiejętność wroga [7104903] (ulepszenie 1) — nazwa] 출입 차단
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104903].levelList[level=1].name
   limit: do 40 znaków
   EN: Forbid Entry
   PL: Odcięcie Wejścia
30. [Umiejętność wroga [7104903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 3당, 코인 위력 +1 (최대 2)\n[DefeatDuel] 체력 10 회복
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 3 [Burst] on target (max 2)\n[DefeatDuel] Heal 10 HP
   PL: [WhenUse] Moc monety +1 za każde 3 pkt efektu [Burst] celu (maks. 2)\n[DefeatDuel] Odzyskuje 10 pkt HP
31. [Umiejętność wroga [7104903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
32. [Umiejętność wroga [7104903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] x [Burst] 횟수만큼 체력 피해. 대상의 [Burst] 전부 소모
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7104903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal ([Burst] x [Burst] Count) HP damage, then consume all [Burst] on target
   PL: [OnSucceedAttack] Obrażenia HP równe [Burst] x licznik [Burst]. Zużywa cały efekt [Burst] celu
33. [Umiejętność wroga [7105001] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105001].levelList[level=1].name
   limit: do 40 znaków
   EN: Suspicious Individuals
   PL: Wykryto OPZ
34. [Umiejętność wroga [7105001] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 기본 위력 +2
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 3+ [Burst], Base Power +2
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 3: moc bazowa +2
35. [Umiejętność wroga [7105001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [7105002] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105002].levelList[level=1].name
   limit: do 40 znaków
   EN: Restrain
   PL: Obezwładnienie
37. [Umiejętność wroga [7105002] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 기본 위력 +2
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105002].levelList[level=1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [7105002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [7105002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [7105003] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].name
   limit: do 40 znaków
   EN: No Trespassing
   PL: Blokada OPZ
41. [Umiejętność wroga [7105003] (ulepszenie 1) — opis] [Burst]이 가장 많은 대상 우선 공격\n[WhenUse] 대상에게 [Burst]이 있다면, 코인 위력 +1
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [WhenUse]
   znaczenie tagów: [Burst] = 파열 / Rupture; [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes targets that have the most [Burst]\n[WhenUse] If target has [Burst], Coin Power +1
   PL: Atakuje najpierw cel z największą wartością [Burst]\n[WhenUse] Jeśli cel ma efekt [Burst]: moc monety +1
42. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 2, efekt 1 — opis] 1코인이 앞면이면 피해량 +10%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 1 lands Heads, deal +10% damage
   PL: Jeśli moneta 1 wypadnie orłem: obrażenia +10%
44. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
45. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 3, efekt 1 — opis] 2코인이 앞면이면 피해량 +10%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 2 lands Heads, deal +10% damage
   PL: Jeśli moneta 2 wypadnie orłem: obrażenia +10%
46. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 4, efekt 1 — opis] 2, 3코인이 앞면이면 피해량 +30%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coins 2 & 3 land Heads, deal +30% damage
   PL: Jeśli monety 2 i 3 wypadną orłem: obrażenia +30%
48. [Umiejętność wroga [7105003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] x [Burst] 횟수만큼 체력 피해. 대상의 [Burst] 전부 소모
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [7105101] (ulepszenie 1) — nazwa] 기이
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105101].levelList[level=1].name
   limit: do 40 znaków
   EN: Kii
   PL: Kii
50. [Umiejętność wroga [7105101] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Clash Power +2 for every type of negative effect on target (max 6)
   PL: [WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)
51. [Umiejętność wroga [7105101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +5 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +5)
52. [Umiejętność wroga [7105102] (ulepszenie 1) — nazwa] 기이익
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105102].levelList[level=1].name
   limit: do 40 znaków
   EN: Kiih
   PL: Kiiik
53. [Umiejętność wroga [7105102] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105102].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [7105102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [7105102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [7105103] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105103].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Obrona
57. [Umiejętność wroga [7105103] (ulepszenie 1) — opis] [StartBattle] 이번 턴 동안 (자신의 잃은 체력 / 10) 만큼 보호막 얻음
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] For this turn, gain (missing HP on self / 10) Shield
   PL: [StartBattle] W tej turze zyskuje Tarczę o wartości (utracone HP / 10)
58. [Umiejętność wroga [7105201] (ulepszenie 1) — nazwa] 기이익
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105201].levelList[level=1].name
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność wroga [7105201] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105201].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [7105201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 6 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 6
61. [Umiejętność wroga [7105202] (ulepszenie 1) — nazwa] 기이이익
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105202].levelList[level=1].name
   limit: do 40 znaków
   EN: Kiieeh
   PL: Kiiiik
62. [Umiejętność wroga [7105202] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105202].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Umiejętność wroga [7105202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Umiejętność wroga [7105202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [7105203] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105203].levelList[level=1].name
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [7105203] (ulepszenie 1) — opis] [StartBattle] 이번 턴 동안 (자신의 잃은 체력 / 10) 만큼 보호막 얻음
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105203].levelList[level=1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Umiejętność wroga [7105301] (ulepszenie 1) — nazwa] 기긱!
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105301].levelList[level=1].name
   limit: do 40 znaków
   EN: Kigik!
   PL: Kigik!
68. [Umiejętność wroga [7105301] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105301].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Umiejętność wroga [7105301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
70. [Umiejętność wroga [7105302] (ulepszenie 1) — nazwa] 기익!
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105302].levelList[level=1].name
   limit: do 40 znaków
   EN: Kieek!
   PL: Kiik!
71. [Umiejętność wroga [7105302] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105302].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [7105302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
73. [Umiejętność wroga [7105302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 2 부여, [Laceration] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown] and +5 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 2, [Laceration] (licznik +5)
74. [Umiejętność wroga [7105303] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105303].levelList[level=1].name
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Umiejętność wroga [7105303] (ulepszenie 1) — opis] [StartBattle] 이번 턴 동안 (자신의 잃은 체력 / 10) 만큼 보호막 얻음
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105303].levelList[level=1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Umiejętność wroga [7105401] (ulepszenie 1) — nazwa] 기긱이긱
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105401].levelList[level=1].name
   limit: do 40 znaków
   EN: Kigigiik
   PL: Kigigiik
77. [Umiejętność wroga [7105401] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +1\n[WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105401].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: If this unit did not take damage in the previous turn, Coin Power +1\n[WhenUse] Clash Power +2 for every type of negative effect on target (max 6)
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +1\n[WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)
78. [Umiejętność wroga [7105401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
79. [Umiejętność wroga [7105401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
80. [Umiejętność wroga [7105402] (ulepszenie 1) — nazwa] 기긱이긱
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105402].levelList[level=1].name
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Umiejętność wroga [7105402] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105402].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Umiejętność wroga [7105402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność wroga [7105402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1, [DefenseDown] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [Binding] and 2 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1, [DefenseDown] 2
84. [Umiejętność wroga [7105403] (ulepszenie 1) — nazwa] 기이긱기
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105403].levelList[level=1].name
   limit: do 40 znaków
   EN: Kieegikhik
   PL: Kiigigik
85. [Umiejętność wroga [7105403] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)\n[WhenUse] [Protection] 2 얻음\n[WinDuel] [Vibration] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105403].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Protection], [WinDuel], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [WinDuel] = [합 승리시] / [Clash Win]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Clash Power +2 for every type of negative effect on target (max 6)\n[WhenUse] Gain 2 [Protection]\n[WinDuel] Inflict 5 [Vibration]
   PL: [WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)\n[WhenUse] Zyskuje: [Protection] 2\n[WinDuel] Nakłada: [Vibration] 5
86. [Umiejętność wroga [7105403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
87. [Umiejętność wroga [7105403] (ulepszenie 1) — moneta 1, efekt 2 — opis] - [VibrationExplosion]이 적중했으면, [Laceration], [Vibration], [Burst] 위력 중 무작위로 10 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [Laceration], [Vibration], [Burst]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture
   EN: - If [VibrationExplosion] is triggered, inflict 10 Potency of a random status effect, chosen from [Laceration], [Vibration], and [Burst]
   PL: - Po trafieniu efektem [VibrationExplosion] nakłada losowo 10 mocy: [Laceration], [Vibration], [Burst]
88. [Umiejętność wroga [7105404] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105404].levelList[level=1].name
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Umiejętność wroga [7105404] (ulepszenie 1) — opis] [StartBattle] 이번 턴 동안 (자신의 잃은 체력 / 10) 만큼 보호막 얻음
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105404].levelList[level=1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Umiejętność wroga [7105501] (ulepszenie 1) — nazwa] 돌격
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105501].levelList[level=1].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Umiejętność wroga [7105501] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105501].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [7105501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
93. [Umiejętność wroga [7105501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
94. [Umiejętność wroga [7105501] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [7105502] (ulepszenie 1) — nazwa] 표적 무력화
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105502].levelList[level=1].name
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność wroga [7105502] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105502].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność wroga [7105502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność wroga [7105502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Umiejętność wroga [7105502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]이 10 이상이면, [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] If target has 10+ [Sinking], inflict 5 [Sinking] next turn
   PL: [OnSucceedAttack] Jeśli [Sinking] celu wynosi co najmniej 10, nakłada: [Sinking] 5
100. [Umiejętność wroga [7105503] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105503].levelList[level=1].name
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność wroga [7105503] (ulepszenie 1) — opis] [WhenUse] 잃은 체력의 5%만큼 회복 (최대 150, 턴당 1회)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 5% of missing HP (once per turn; max 150)
   PL: [WhenUse] Odzyskuje 5% utraconego HP (maks. 150, 1 raz na turę)
102. [Umiejętność wroga [7105601] (ulepszenie 1) — nazwa] 방호
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105601].levelList[level=1].name
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [7105601] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)\n[WhenUse] 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105601].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Clash Power +2 for every type of negative effect on target (max 6)\n[WhenUse] Apply 2 [Protection] to 2 random allies next turn
   PL: [WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)\n[WhenUse] Nakłada na 2 losowych sojuszników na następną turę: [Protection] 2
104. [Umiejętność wroga [7105601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +5 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +5)
105. [Umiejętność wroga [7105602] (ulepszenie 1) — nazwa] 저지
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105602].levelList[level=1].name
   limit: do 40 znaków
   EN: Blockade
   PL: Zapora
106. [Umiejętność wroga [7105602] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105602].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Umiejętność wroga [7105602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Umiejętność wroga [7105602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [7105603] (ulepszenie 1) — nazwa] 엄호
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105603].levelList[level=1].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [7105603] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)\n[WinDuel] 자신을 제외한 무작위 아군 1명에게 다음 턴에 [AmberDamageUp] 1, [ShamrockDamageUp] 1 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105603].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WinDuel], [AmberDamageUp], [ShamrockDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [AmberDamageUp] = 나태 피해량 증가 / Sloth DMG Up; [ShamrockDamageUp] = 탐식 피해량 증가 / Gluttony DMG Up
   EN: [WhenUse] Clash Power +2 for every type of negative effect on target (max 6)\n[WinDuel] Apply 1 [AmberDamageUp] and 1 [ShamrockDamageUp] to a random other ally next turn
   PL: [WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)\n[WinDuel] Nakłada na 1 losowego sojusznika (poza sobą) na następną turę: [AmberDamageUp] 1, [ShamrockDamageUp] 1
111. [Umiejętność wroga [7105603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
112. [Umiejętność wroga [7105701] (ulepszenie 1) — nazwa] 출입 금지
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105701].levelList[level=1].name
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Umiejętność wroga [7105701] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105701].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [7105701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Umiejętność wroga [7105702] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105702].levelList[level=1].name
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Umiejętność wroga [7105702] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105702].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność wroga [7105702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [7105702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność wroga [7105703] (ulepszenie 1) — nazwa] 출입 차단
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105703].levelList[level=1].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [7105703] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)\n[DefeatDuel] 잃은 체력의 5%만큼 회복 (최대 100, 턴당 1회)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105703].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Clash Power +2 for every type of negative effect on target (max 6)\n[DefeatDuel] Heal 5% of missing HP (once per turn; max 100)
   PL: [WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)\n[DefeatDuel] Odzyskuje 5% utraconego HP (maks. 100, 1 raz na turę)
121. [Umiejętność wroga [7105703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność wroga [7105703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 피해. 대상의 [Sinking] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Gloom damage equal to [Sinking] Potency on target and reduce target's [Sinking] Count by 1
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe mocy efektu [Sinking] celu. [Sinking] celu: licznik -1
123. [Umiejętność wroga [7105801] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105801].levelList[level=1].name
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [7105801] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105801].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [7105801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność wroga [7105802] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105802].levelList[level=1].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność wroga [7105802] (ulepszenie 1) — opis] [WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105802].levelList[level=1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [7105802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 5 증가
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [7105802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność wroga [7105803] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].name
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Umiejętność wroga [7105803] (ulepszenie 1) — opis] [Sinking]이 가장 많은 대상 우선 공격\n[WhenUse] 대상에게 [Sinking]이 있다면, 기본 위력 +2\n[WhenUse] 대상의 부정적인 효과 종류 당 합 위력 +2 (최대 6)\n[DefeatDuel] 잃은 체력의 5%만큼 회복 (최대 100, 턴당 1회)
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse], [DefeatDuel]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the unit that has the most [Sinking]\n[WhenUse] If target has [Sinking], Base Power +2\n[WhenUse] Clash Power +2 for every type of negative effect on target (max 6)\n[DefeatDuel] Heal 5% of missing HP (once per turn; max 100)
   PL: Atakuje najpierw cel z największą wartością [Sinking]\n[WhenUse] Jeśli cel ma efekt [Sinking]: moc bazowa +2\n[WhenUse] Siła starcia +2 za każdy rodzaj negatywnego efektu celu (maks. 6)\n[DefeatDuel] Odzyskuje 5% utraconego HP (maks. 100, 1 raz na turę)
132. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 2, efekt 1 — opis] 1코인이 앞면이면 피해량 +10%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 3, efekt 1 — opis] 2코인이 앞면이면 피해량 +10%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 4, efekt 1 — opis] 2, 3코인이 앞면이면 피해량 +30%
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [7105803] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력 x [Sinking] 횟수만큼 우울 피해. 대상의 [Sinking] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Gloom damage equal to ([Sinking] Potency x [Sinking] Count) on target and reduce target's [Sinking] Count by 1
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe mocy x licznikowi efektu [Sinking] celu. [Sinking] celu: licznik -1

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Tutorial
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Tutorial.json`

139. [Umiejętność wroga [9900401] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9900401].levelList[level=1].name
   limit: do 40 znaków
   EN: Weak Blow
   PL: Słaby Cios
140. [Umiejętność wroga [9900501] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9900501].levelList[level=1].name
   limit: do 40 znaków
   EN: Clumsy Chop
   PL: Nieporadne Cięcie
141. [Umiejętność wroga [9900601] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9900601].levelList[level=1].name
   limit: do 40 znaków
   EN: Clunky Stab
   PL: Niezgrabne Dźgnięcie
142. [Umiejętność wroga [9900701] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9900701].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność wroga [9900801] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9900801].levelList[level=1].name
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność wroga [9900901] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9900901].levelList[level=1].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność wroga [9901001] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9901001].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [Umiejętność wroga [9901101] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9901101].levelList[level=1].name
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Umiejętność wroga [9901201] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9901201].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność wroga [9901301] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9901301].levelList[level=1].name
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [9901401] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9901401].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność wroga [9901501] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9901501].levelList[level=1].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Umiejętność wroga [9901601] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9901601].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [9901701] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9901701].levelList[level=1].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność wroga [9901801] (ulepszenie 1) — nazwa] 타격
   źródło: Skills_Tutorial.json :: dataList[id=9901801].levelList[level=1].name
   limit: do 40 znaków
   EN: Hit
   PL: Okładanie
154. [Umiejętność wroga [9901802] (ulepszenie 1) — nazwa] 묵직한 일격
   źródło: Skills_Tutorial.json :: dataList[id=9901802].levelList[level=1].name
   limit: do 40 znaków
   EN: Heavy Strike
   PL: Ciężkie Uderzenie
155. [Umiejętność wroga [9901803] (ulepszenie 1) — nazwa] 막기
   źródło: Skills_Tutorial.json :: dataList[id=9901803].levelList[level=1].name
   limit: do 40 znaków
   EN: Block
   PL: Blok
156. [Umiejętność wroga [9901901] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9901901].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność wroga [9902001] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9902001].levelList[level=1].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność wroga [9902101] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9902101].levelList[level=1].name
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [9902201] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Tutorial.json :: dataList[id=9902201].levelList[level=1].name
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność wroga [9902301] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Tutorial.json :: dataList[id=9902301].levelList[level=1].name
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [9902401] (ulepszenie 1) — nazwa] 묵직한 타격
   źródło: Skills_Tutorial.json :: dataList[id=9902401].levelList[level=1].name
   limit: do 40 znaków
   EN: Heavy Hit
   PL: Ciężkie Uderzenie
162. [Umiejętność wroga [9902501] (ulepszenie 1) — nazwa] 타격
   źródło: Skills_Tutorial.json :: dataList[id=9902501].levelList[level=1].name
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [9902601] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Tutorial.json :: dataList[id=9902601].levelList[level=1].name
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [podstawowe] Pasywka wroga: Passives_Abnormality-mr7-extreme
- plik gry: `Passives_Abnormality-mr7-extreme.json`

164. [[podstawowe] Pasywka wroga [139001] — nazwa] 피의 축제 개막
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139001].name
   limit: do 40 znaków
   EN: Let the Blood Festival Flow
   PL: Początek Święta Krwi
165. [[podstawowe] Pasywka wroga [139001] — opis] 종말 토우를 전부 잡으면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139001].desc
   limit: do 120 znaków
   EN: The battle proceeds to the next phase after all the Clay Dolls are defeated
   PL: Po pokonaniu wszystkich Glinianych Lalek Zagłady zmienia się faza
166. [[podstawowe] Pasywka wroga [139003] — nazwa] 불의 축제 개막
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139003].name
   limit: do 40 znaków
   EN: Let the Fire Festival Ignite
   PL: Początek Święta Ognia
167. [[podstawowe] Pasywka wroga [139003] — opis] 팔이 전부 파괴되거나, 본체의 체력이 70% 이하로 내려가면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139003].desc
   limit: do 140 znaków
   EN: If both Arms are destroyed or the main body’s HP is brought to 70%, the battle proceeds to the next phase
   PL: Gdy zostaną zniszczone wszystkie ramiona lub HP Korpusu spadnie do 70% lub mniej, zmienia się faza
168. [[podstawowe] Pasywka wroga [139004] — nazwa] 열기
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139004].name
   limit: do 40 znaków
   EN: Frenzy
   PL: Żar
169. [[podstawowe] Pasywka wroga [139004] — opis] 3페이즈 동안 매 턴마다 모든 적에게 [Combustion] 7을 부여함
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139004].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: During phase 3, inflict 7 [Combustion] on all enemies every turn
   PL: W 3. fazie co turę nakłada na wszystkich wrogów: [Combustion] 7
170. [[podstawowe] Pasywka wroga [139006] — nazwa] 별의 축제 개막
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139006].name
   limit: do 40 znaków
   EN: Let the Star Festival Fall
   PL: Początek Święta Gwiazd
171. [[podstawowe] Pasywka wroga [139006] — opis] 본체의 체력이 25% 이하가 되면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139006].desc
   limit: do 120 znaków
   EN: When the Core HP is brought to 25% or lower, the battle proceeds to the next phase
   PL: Gdy HP Korpusu spadnie do 25% lub mniej, zmienia się faza
172. [[podstawowe] Pasywka wroga [139101] — nazwa] 우상 숭배
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139101].name
   limit: do 40 znaków
   EN: Idolatry
   PL: Bałwochwalstwo
173. [[podstawowe] Pasywka wroga [139101] — opis] 체력이 0이 되면 사망하지 않고, 행동, 타겟팅 불가 상태가 됨\n종말 달력 제압 시 함께 제압됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139101].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Does not die at 0 HP; instead, remains on the stage as an immobile and untargetable unit.\nSuppressed when the Doomsday Calendar is suppressed
   PL: Przy HP równym 0 nie ginie, lecz nie może działać ani być celem\nZostaje pokonany wraz z Kalendarzem Zagłady
174. [[podstawowe] Pasywka wroga [139301] — nazwa] 돌아오는 과거
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139301].name
   limit: do 40 znaków
   EN: Returning Past
   PL: Powracająca Przeszłość
175. [[podstawowe] Pasywka wroga [139301] — opis] [AccumulatedPastMirror]가 50 이상이면, 본체 체력이 80% 이하일 때 턴 종료 시 [AccumulatedPastMirror]를 50 소모하여 본체 체력을 200 회복함
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139301].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [AccumulatedPastMirror]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past
   EN: At 50+ [AccumulatedPastMirror], and if Core HP is at 80%-, the Core heals 200 HP by consuming 50 [AccumulatedPastMirror] at Turn End
   PL: Jeśli [AccumulatedPastMirror] wynosi co najmniej 50, na koniec tury przy HP Korpusu 80% lub mniej zużywa: [AccumulatedPastMirror] 50, by odzyskać 200 pkt HP Korpusu
176. [[podstawowe] Pasywka wroga [139302] — nazwa] 소실된 과거
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139302].name
   limit: do 40 znaków
   EN: Misplaced Past
   PL: Utracona Przeszłość
177. [[podstawowe] Pasywka wroga [139302] — opis] 몸통 부위 파괴 시, [AccumulatedPastMirror] 전부 소모\n몸통 부위 파괴 시, 다음 턴부터 이번 전투동안 몸통 부위가 모든 속성과 공격 유형에 대하여 내성(0.5)이 됨
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139302].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPastMirror]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past
   EN: When the Body is broken, consume all [AccumulatedPastMirror]\nWhen the Body is broken, starting next turn, all Attack Types and Affinities become Ineffective(0.5) for the rest of the Encounter
   PL: Po zniszczeniu Tułowia zużywa cały efekt [AccumulatedPastMirror]\nPo zniszczeniu Tułowia od następnej tury do końca walki ma on odporność (0,5) na wszystkie typy
178. [[podstawowe] Pasywka wroga [139303] — nazwa] 파괴된 배연 기관
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139303].name
   limit: do 40 znaków
   EN: Broken Exhaust Port
   PL: Zniszczony Wylot Spalin
179. [[podstawowe] Pasywka wroga [139303] — opis] 증기총 부위 파괴 시, 모든 부위의 [Breath] 전부 소모\n증기총 부위가 파괴된 이후, [Breath]을 얻을 때마다 [Vulnerable]을 [Breath]만큼 얻음.\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 [Breath] 1을 잃음
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139303].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Vulnerable]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vulnerable] = 취약 / Fragile
   EN: When Steam Blaster is broken, completely lose [Breath] on all parts\nOnce Steam Blaster is broken, every time this unit gains [Breath], gain [Vulnerable] for every [Breath] gained\nOnce Steam Blaster is broken, lose 1 [Breath] On Use of an Attack Skill
   PL: Po zniszczeniu Parowego Miotacza zużywa efekt [Breath] wszystkich części\nPotem przy każdym zyskaniu [Breath] zyskuje: [Vulnerable] (tyle co [Breath]).\nPotem przy każdej umiejętności ataku traci: [Breath] 1
180. [[podstawowe] Pasywka wroga [139304] — nazwa] 새어나오는 증기
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139304].name
   limit: do 40 znaków
   EN: Leaking Steam
   PL: Ulatniająca się Para
181. [[podstawowe] Pasywka wroga [139304] — opis] 증기총 부위 피격 시, [Breath]과 [Breath] 횟수 1 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139304].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When Steam Blaster is hit, lose 1 [Breath] and 1 [Breath] Count
   PL: Po trafieniu w Parowy Miotacz: [Breath] -1, licznik [Breath] -1
182. [[podstawowe] Pasywka wroga [139305] — nazwa] 메트로놈
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139305].name
   limit: do 40 znaków
   EN: Metronome
   PL: Metronom
183. [[podstawowe] Pasywka wroga [139305] — opis] [AccumulatedPastMirror]가 홀수이면 [Vulnerable]과 [AttackDmgUp]를 3 얻음\n짝수이면, [Protection]와 [AttackDmgDown]를 3 얻음
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139305].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPastMirror], [Vulnerable], [AttackDmgUp], [Protection], [AttackDmgDown]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past; [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: If the [AccumulatedPastMirror] is an odd number, gain 3 [Vulnerable] and [AttackDmgUp]\nIf it is an even number, gain 3 [Protection] and [AttackDmgDown]
   PL: Gdy [AccumulatedPastMirror] jest nieparzysta, zyskuje: [Vulnerable] 3, [AttackDmgUp] 3\nGdy parzysta: [Protection] 3, [AttackDmgDown] 3
184. [[podstawowe] Pasywka wroga [139401] — nazwa] 행복해진 닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139401].name
   limit: do 40 znaków
   EN: Vigorous Volaille
   PL: Szczęśliwy Kurczak
185. [[podstawowe] Pasywka wroga [139401] — opis] 턴 종료 시, 전투에 참여중인 (생닭 수 x 5)만큼 체력 회복
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139401].desc
   limit: do 120 znaków
   EN: Turn End: Heal 5 HP for every Raw Chicken on the field
   PL: Na koniec tury odzyskuje HP równe (liczba surowych kurczaków w walce x 5)
186. [[podstawowe] Pasywka wroga [139402] — nazwa] 우울해진 닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139402].name
   limit: do 40 znaków
   EN: Gloomy Gallus
   PL: Przygnębiony Kurczak
187. [[podstawowe] Pasywka wroga [139402] — opis] 턴 종료 시, 전투에 참여중인 (생닭 수 x 5)만큼 모든 적에게 정신력 피해
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139402].desc
   limit: do 120 znaków
   EN: Turn End: Deal 5 SP damage to all enemies for every Raw Chicken on the field
   PL: Na koniec tury zadaje wszystkim wrogom obrażenia Poczytalności równe (surowe kurczaki w walce x 5)
188. [[podstawowe] Pasywka wroga [139403] — nazwa] 취약해진 닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139403].name
   limit: do 40 znaków
   EN: Fragile Fowl
   PL: Kruchy Kurczak
189. [[podstawowe] Pasywka wroga [139403] — opis] 부위 파괴 시, 매 턴마다 부위 파괴 턴까지 죽은 생닭 수만큼 [Vulnerable]을 얻음
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139403].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: When a Part breaks, gain 1 [Vulnerable] every turn for every Raw Chicken that died before that Part was broken
   PL: Po zniszczeniu części co turę zyskuje: [Vulnerable] równe liczbie surowych kurczaków poległych do tego momentu
190. [[podstawowe] Pasywka wroga [139404] — nazwa] 강해진 닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139404].name
   limit: do 40 znaków
   EN: Powerful Poussin
   PL: Silny Kurczak
191. [[podstawowe] Pasywka wroga [139404] — opis] 부위 파괴 상태가 아니라면, 매 턴마다 살아있는 닭만큼 [AttackDmgUp]를 얻음
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139404].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If the Part isn’t broken, gain 1 [AttackDmgUp] every turn for every surviving Raw Chicken
   PL: Dopóki część nie jest zniszczona, co turę zyskuje: [AttackDmgUp] równe liczbie żywych kurcząt
192. [[podstawowe] Pasywka wroga [139501] — nazwa] 걸어다니는 봉이닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139501].name
   limit: do 40 znaków
   EN: Bongy Chicken Struts
   PL: Spacerujący Kurczak Bongi
193. [[podstawowe] Pasywka wroga [139501] — opis] 턴 종료 시, 무작위 적 1명에게 3만큼 정신력 피해
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139501].desc
   limit: do 120 znaków
   EN: Turn End: Deal 3 SP damage to a random enemy
   PL: Na koniec tury zadaje 1 losowemu wrogowi 3 pkt obrażeń Poczytalności
194. [[podstawowe] Pasywka wroga [139701] — nazwa] 힘이 쑥쑥 봉이닭
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139701].name
   limit: do 40 znaków
   EN: Bongy Chicken Beefs Up
   PL: Kurczak Bongi Nabiera Sił
195. [[podstawowe] Pasywka wroga [139701] — opis] 턴 종료 시, 다음 턴에 자신 포함 모든 아군에게 [AttackDmgUp] 2, [Protection] 2 부여
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139701].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Protection]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection
   EN: Turn End: Apply 2 [AttackDmgUp] and 2 [Protection] to all allies next turn, including this unit
   PL: Na koniec tury nakłada na następną turę na wszystkich sojuszników (z sobą): [AttackDmgUp] 2, [Protection] 2
196. [[podstawowe] Pasywka wroga [141001] — nazwa] 피주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141001].name
   limit: do 40 znaków
   EN: Blood Sac
   PL: Bukłak Krwi
197. [[podstawowe] Pasywka wroga [141001] — opis] [BloodPocket]가 있으면, 몸통의 분노 내성 -50%, 우울 내성 +50%
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141001].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [BloodPocket]
   znaczenie tagów: [BloodPocket] = 피주머니 / Blood Sac
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -50%\n- The Body's Gloom Resist. +50%
   PL: Jeśli ma efekt [BloodPocket]: odporność Tułowia na Gniew -50%, na Przygnębienie +50%
198. [[podstawowe] Pasywka wroga [141002] — nazwa] 물주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141002].name
   limit: do 40 znaków
   EN: Fluid Sac
   PL: Wodny Pęcherz
199. [[podstawowe] Pasywka wroga [141002] — opis] [WaterPocket]가 있으면, (수치 x 20)만큼 본체 체력 회복
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WaterPocket]
   znaczenie tagów: [WaterPocket] = 물주머니 / Fluid Sac
   EN: If this unit has [WaterPocket], heal its Core by (Stack x 20)
   PL: Jeśli ma efekt [WaterPocket], odzyskuje HP Korpusu równe (wartość x 20)
200. [[podstawowe] Pasywka wroga [141003] — nazwa] 찢어진 피주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141003].name
   limit: do 40 znaków
   EN: Ruptured Blood Sac
   PL: Rozdarty Bukłak Krwi
201. [[podstawowe] Pasywka wroga [141003] — opis] 몸통 부위가 파괴되었으면, 이후 합 승리 시 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141003].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Once the Body is broken, on Clash Win, activate the enemy's [Laceration] once and reduce [Laceration] Count by 1
   PL: Po zniszczeniu Tułowia każde wygrane starcie wywołuje efekt [Laceration] wroga (1 raz). [Laceration]: licznik -1
202. [[podstawowe] Pasywka wroga [141004] — nazwa] 찰박거림
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141004].name
   limit: do 40 znaków
   EN: Splash Around
   PL: Pluskanie
203. [[podstawowe] Pasywka wroga [141004] — opis] 같은 물리 속성의 스킬로 합을 진행한 대상에게 [PlayingWithWaterTogetherMirror]을 1 부여함 (스킬당 1회, 턴당 3회)\n- 해당 스킬이 타격일 경우 대신 [PlayingWithWaterTogetherMirror]을 2 부여함
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141004].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [PlayingWithWaterTogetherMirror]
   znaczenie tagów: [PlayingWithWaterTogetherMirror] = 찰박찰박 / Splish Splash
   EN: Apply 1 [PlayingWithWaterTogetherMirror] on the target that Clashed against this unit's Skill using a Skill that has the same Attack Type as this unit's (once per Skill, 3 times per turn)\n- If it was a Blunt Skill, apply 2 [PlayingWithWaterTogetherMirror] instead
   PL: Po starciu umiejętnością tego samego typu nakłada na cel: [PlayingWithWaterTogetherMirror] 1 (1/umiejętność, 3/turę)\n- Przy Uderzeniu zamiast tego: 2
204. [[podstawowe] Pasywka wroga [141101] — nazwa] 물주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141101].name
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [[podstawowe] Pasywka wroga [141101] — opis] [WaterPocket]가 있으면, (수치 x 30)만큼 본체 체력 회복
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WaterPocket]
   znaczenie tagów: [WaterPocket] = 물주머니 / Fluid Sac
   EN: If this unit has [WaterPocket], heal its Core by (Stack x 30)
   PL: Jeśli ma efekt [WaterPocket], odzyskuje HP Korpusu równe (wartość x 30)
206. [[podstawowe] Pasywka wroga [141102] — nazwa] 찢어진 피주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141102].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [[podstawowe] Pasywka wroga [141102] — opis] 몸통 부위가 파괴되었으면, 이후 합 승리 시 적의 [Laceration]을 2회 발동시키고, [Laceration] 횟수 2 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141102].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Once the Body is broken, on Clash Win, activate the enemy's [Laceration] twice and reduce [Laceration] Count by 2
   PL: Po zniszczeniu Tułowia każde wygrane starcie wywołuje efekt [Laceration] wroga (2 razy). [Laceration]: licznik -2
208. [[podstawowe] Pasywka wroga [141201] — nazwa] 피주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141201].name
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [[podstawowe] Pasywka wroga [141201] — opis] [BloodPocket]가 있으면, 몸통의 분노 내성 -35%, 우울 내성 +35%
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141201].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [BloodPocket]
   znaczenie tagów: [BloodPocket] = 피주머니 / Blood Sac
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -35%\n- The Body's Gloom Resist. +35%
   PL: Jeśli ma efekt [BloodPocket]: odporność Tułowia na Gniew -35%, na Przygnębienie +35%
210. [[podstawowe] Pasywka wroga [141202] — nazwa] 물주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141202].name
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [[podstawowe] Pasywka wroga [141202] — opis] [WaterPocket]가 있으면, (수치 x 35)만큼 본체 체력 회복
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WaterPocket]
   znaczenie tagów: [WaterPocket] = 물주머니 / Fluid Sac
   EN: If this unit has [WaterPocket], heal its Core by (Stack x 35)
   PL: Jeśli ma efekt [WaterPocket], odzyskuje HP Korpusu równe (wartość x 35)
212. [[podstawowe] Pasywka wroga [141203] — nazwa] 찢어진 피주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141203].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [[podstawowe] Pasywka wroga [141203] — opis] 몸통 부위가 파괴되었으면, 이후 합 승리 시 적의 [Laceration]을 3회 발동시키고, [Laceration] 횟수 3 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141203].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Once the Body is broken, on Clash Win, activate the enemy's [Laceration] thrice and reduce [Laceration] Count by 3
   PL: Po zniszczeniu Tułowia każde wygrane starcie wywołuje efekt [Laceration] wroga (3 razy). [Laceration]: licznik -3
214. [[podstawowe] Pasywka wroga [141204] — nazwa] 찰박찰박찰박
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141204].name
   limit: do 40 znaków
   EN: SplishSplashSplish
   PL: Plusk-plusk-plusk
215. [[podstawowe] Pasywka wroga [141204] — opis] 대상에게 [PlayingWithWaterTogetherMirror]이 없으면, 아래 효과 적용\n- 가하는 피해량 +80%\n- 자신의 스킬 중 마지막 코인 적중시 [VibrationExplosion] 1회. [Vibration] 횟수 1 감소\n\n대상에게 [PlayingWithWaterTogetherMirror]이 있으면, 아래 효과 적용\n- 가하는 피해량 -50%\n- 대상의 [PlayingWithWaterTogetherMirror] 당 받는 피해량 +10% (최대 100%)\n\n[PlayingWithWaterTogetherMirror]을 보유한 대상이 없다면, 아래 효과 적용\n- 자신의 스킬 적중시 [Laceration] 5 부여\n- 자신의 스킬 중 마지막 코인 적중시 대상의 [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141204].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [PlayingWithWaterTogetherMirror], [VibrationExplosion], [Vibration], [Laceration]
   znaczenie tagów: [PlayingWithWaterTogetherMirror] = 찰박찰박 / Splish Splash; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Laceration] = 출혈 / Bleed
   EN: If target does not have [PlayingWithWaterTogetherMirror], gain the following effects:\n- Deal +80% damage\n- On Hit using a Skill's final Coin, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n\nIf target has [PlayingWithWaterTogetherMirror], gain the following effects:\n- Deal -50% damage\n- Take +10% damage for every [PlayingWithWaterTogetherMirror] Stack on target (max 100%)\n\nIf no one has [PlayingWithWaterTogetherMirror], gain the following effects:\n- On Hit using a Skill, inflict 5 [Laceration]\n- On Hit using a Skill's final Coin, activate [Laceration] once; then, reduce target's [Laceration] Count by 1
   PL: Jeśli cel nie ma efektu [PlayingWithWaterTogetherMirror]:\n- Zadawane obrażenia +80%\n- Ostatnia moneta umiejętności: [VibrationExplosion] (1 raz). [Vibration]: licznik -1\n\nJeśli cel ma efekt [PlayingWithWaterTogetherMirror]:\n- Zadawane obrażenia -50%\n- Otrzymywane obrażenia +10% za każdy punkt efektu [PlayingWithWaterTogetherMirror] celu (maks. 100%)\n\nJeśli nikt nie ma efektu [PlayingWithWaterTogetherMirror]:\n- Trafienie umiejętnością nakłada: [Laceration] 5\n- Ostatnia moneta: wywołuje [Laceration] celu (1 raz). [Laceration]: licznik -1

## [podstawowe] Pasywka wroga: Passives_Abnormality
- plik gry: `Passives_Abnormality.json`

216. [[podstawowe] Pasywka wroga [800101] — nazwa] 사과의 황홀기
   źródło: Passives_Abnormality.json :: dataList[id=800101].name
   limit: do 40 znaków
   EN: An Apple’s Twilight
   PL: Ekstaza Jabłka
217. [[podstawowe] Pasywka wroga [800101] — opis] 열매가 파괴되면 모든 부위가 취약 2를 얻음.\n파괴된 열매는 1턴 후 재생됨.
   źródło: Passives_Abnormality.json :: dataList[id=800101].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Fruit is destroyed, all parts are inflicted with 2 Fragile.\nThe Fruit regenerates after 1 turn.
   PL: Po zniszczeniu owocu wszystkie części zyskują Podatność 2.\nZniszczony owoc odrasta po 1 turze.
218. [[podstawowe] Pasywka wroga [800101] — podsumowanie] 열매가 파괴되면 모든 부위가 취약 2를 얻음
   źródło: Passives_Abnormality.json :: dataList[id=800101].summary
   limit: do 120 znaków
   EN: When the Fruit is destroyed, apply 2 Fragile to all parts
   PL: Po zniszczeniu owocu wszystkie części zyskują Podatność 2
219. [[podstawowe] Pasywka wroga [800102] — nazwa] 나오면 안되는 패시브1
   źródło: Passives_Abnormality.json :: dataList[id=800102].name
   limit: do 40 znaków
   EN: NOT FOR DISPLAY1
   PL: NIE DO WYŚWIETLANIA 1
220. [[podstawowe] Pasywka wroga [800102] — opis] 머리가 한 번 재생된 후, 머리의 체력을 50% 미만으로 만들면 선택지가 등장한다.
   źródło: Passives_Abnormality.json :: dataList[id=800102].desc
   limit: do 120 znaków
   EN: After the head regenerates once, bringing the head’s HP to 50% initiates a choice prompt.
   PL: Gdy po jednokrotnym odrośnięciu głowy jej HP spadnie poniżej 50%, pojawia się wybór.
221. [[podstawowe] Pasywka wroga [800103] — nazwa] 나오면 안되는 패시브2
   źródło: Passives_Abnormality.json :: dataList[id=800103].name
   limit: do 40 znaków
   EN: NOT FOR DISPLAY2
   PL: NIE DO WYŚWIETLANIA 2
222. [[podstawowe] Pasywka wroga [800103] — opis] 3턴 시작 시 녹색 줄기 효과를 제거할 수 있는 선택지가 등장한다.
   źródło: Passives_Abnormality.json :: dataList[id=800103].desc
   limit: do 130 znaków
   EN: At the start of Turn 3, a choice prompt where you can remove the Green Stem effect is initiated.
   PL: Na początku 3. tury pojawia się wybór pozwalający usunąć efekt zielonej łodygi.
223. [[podstawowe] Pasywka wroga [800104] — nazwa] 휘감는 뿌리
   źródło: Passives_Abnormality.json :: dataList[id=800104].name
   limit: do 40 znaków
   EN: Entangling Roots
   PL: Oplatające Korzenie
224. [[podstawowe] Pasywka wroga [800104] — opis] 뿌리가 파괴되기 전까지 턴 시작 시 모든 적에게 속박 1을 부여함.
   źródło: Passives_Abnormality.json :: dataList[id=800104].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, inflict 1 Bind on all enemies.\nThis lasts until the Roots have been broken.
   PL: Dopóki Korzenie nie zostaną zniszczone, na początku tury nakłada na wszystkich wrogów Spętanie 1.
225. [[podstawowe] Pasywka wroga [800104] — podsumowanie] 뿌리가 파괴되기 전까지 모든 적에게 속박 1을 부여
   źródło: Passives_Abnormality.json :: dataList[id=800104].summary
   limit: do 120 znaków
   EN: Inflict 1 Bind on all enemies until Roots are broken
   PL: Dopóki Korzenie istnieją, nakłada na wszystkich wrogów Spętanie 1
226. [[podstawowe] Pasywka wroga [800105] — nazwa] 단 하나의 뿌리
   źródło: Passives_Abnormality.json :: dataList[id=800105].name
   limit: do 40 znaków
   EN: One Sole Root
   PL: Jedyny Korzeń
227. [[podstawowe] Pasywka wroga [800105] — opis] 파괴되지 않은 팔의 수만큼 뿌리가 공격 위력 증가 2를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=800105].desc
   limit: do 120 znaków
   EN: The Roots gain 2 Attack Power Up for each intact Arm.
   PL: Korzenie zyskują Wzrost Mocy Ataku 2 za każde niezniszczone ramię.
228. [[podstawowe] Pasywka wroga [800201] — nazwa] 피의 축제 개막
   źródło: Passives_Abnormality.json :: dataList[id=800201].name
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [[podstawowe] Pasywka wroga [800201] — opis] 종말 토우를 전부 잡으면 페이즈가 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=800201].desc
   limit: do 120 znaków
   EN: The battle proceeds to the next phase after all the Clay Dolls are defeated.
   PL: Po pokonaniu wszystkich Glinianych Lalek Zagłady zmienia się faza.
230. [[podstawowe] Pasywka wroga [800202] — nazwa] 나오면 안됨
   źródło: Passives_Abnormality.json :: dataList[id=800202].name
   limit: do 40 znaków
   EN: DON'T LET THE KIDS READ THIS
   PL: NIE POKAZYWAĆ
231. [[podstawowe] Pasywka wroga [800202] — opis] 2페이즈 2턴 시작 시 선택지 1 등장
   źródło: Passives_Abnormality.json :: dataList[id=800202].desc
   limit: do 120 znaków
   EN: At the start of turn 2 in phase 2, choice prompt 1 is initiated.
   PL: Na początku 2. tury 2. fazy pojawia się wybór 1
232. [[podstawowe] Pasywka wroga [800203] — nazwa] 불의 축제 개막
   źródło: Passives_Abnormality.json :: dataList[id=800203].name
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [[podstawowe] Pasywka wroga [800203] — opis] 팔이 전부 파괴되거나, 본체의 체력이 70% 이하로 내려가면 페이즈가 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=800203].desc
   limit: do 140 znaków
   EN: If both Arms are destroyed or the main body’s HP is brought to 70%, the battle proceeds to the next phase.
   PL: Gdy zostaną zniszczone wszystkie ramiona lub HP Korpusu spadnie do 70% lub mniej, zmienia się faza.
234. [[podstawowe] Pasywka wroga [800204] — nazwa] 열기
   źródło: Passives_Abnormality.json :: dataList[id=800204].name
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [[podstawowe] Pasywka wroga [800204] — opis] 3페이즈동안 매 턴마다 모든 적에게 화상 3을 부여한다.
   źródło: Passives_Abnormality.json :: dataList[id=800204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During Phase 3\nAt the start of the turn, inflict 3 Burn on all enemies.
   PL: W 3. fazie co turę nakłada na wszystkich wrogów Oparzenie 3.
236. [[podstawowe] Pasywka wroga [800205] — nazwa] 나오면 안됨
   źródło: Passives_Abnormality.json :: dataList[id=800205].name
   limit: do 40 znaków
   EN: NOT FOR DISPLAY
   PL: NIE POKAZYWAĆ
237. [[podstawowe] Pasywka wroga [800205] — opis] 체력이 최대 체력의 60% 이하가 되면 선택지 2 등장
   źródło: Passives_Abnormality.json :: dataList[id=800205].desc
   limit: do 120 znaków
   EN: When HP is brought to 60%, choice prompt 2 is initiated.
   PL: Gdy HP spadnie do 60% maks. HP lub mniej, pojawia się wybór 2
238. [[podstawowe] Pasywka wroga [800206] — nazwa] 별의 축제 개막
   źródło: Passives_Abnormality.json :: dataList[id=800206].name
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [[podstawowe] Pasywka wroga [800206] — opis] 본체의 체력이 25% 이하가 되면 페이즈가 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=800206].desc
   limit: do 120 znaków
   EN: When HP is brought to 25%, the battle proceeds to the next phase.
   PL: Gdy HP Korpusu spadnie do 25% lub mniej, zmienia się faza.
240. [[podstawowe] Pasywka wroga [800207] — nazwa] 나오면 안됨
   źródło: Passives_Abnormality.json :: dataList[id=800207].name
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [[podstawowe] Pasywka wroga [800207] — opis] 4페이즈 2번째 턴에 선택지 3 등장
   źródło: Passives_Abnormality.json :: dataList[id=800207].desc
   limit: do 120 znaków
   EN: At the start of turn 2 in phase 4, choice prompt 3 is initiated.
   PL: W 2. turze 4. fazy pojawia się wybór 3
242. [[podstawowe] Pasywka wroga [800301] — nazwa] 우상 숭배
   źródło: Passives_Abnormality.json :: dataList[id=800301].name
   (powtórzenie elementu 172 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [[podstawowe] Pasywka wroga [800301] — opis] 체력이 0이 되면 사망하지 않고, 행동, 타겟팅 불가 상태가 된다.\n종말 달력 제압 시 함께 제압된다.
   źródło: Passives_Abnormality.json :: dataList[id=800301].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Does not die at 0 HP; instead, remains on the stage as an immobile and untargetable unit.\nSuppressed when the Doomsday Calendar is suppressed.
   PL: Przy HP równym 0 nie ginie, lecz nie może działać ani być celem.\nZostaje pokonany wraz z Kalendarzem Zagłady.
244. [[podstawowe] Pasywka wroga [800801] — nazwa] 조각난 황금
   źródło: Passives_Abnormality.json :: dataList[id=800801].name
   limit: do 40 znaków
   EN: Cracked Gold
   PL: Pęknięte Złoto
245. [[podstawowe] Pasywka wroga [800801] — opis] 매 턴마다 황금빛 수치에 비례하여 체력을 회복한다.
   źródło: Passives_Abnormality.json :: dataList[id=800801].desc
   limit: do 120 znaków
   EN: Heals HP every turn based on the amount of Golden Sheen.
   PL: Co turę odzyskuje HP proporcjonalnie do wartości Złotego Blasku.
246. [[podstawowe] Pasywka wroga [800902] — nazwa] 파괴된 중추
   źródło: Passives_Abnormality.json :: dataList[id=800902].name
   limit: do 40 znaków
   EN: Frail Core
   PL: Zniszczony Rdzeń
247. [[podstawowe] Pasywka wroga [800902] — opis] 머리가 파괴 당하면 다음 턴 동안 모든 부위가 행동하지 않는다. 파괴된 머리는 1턴 후 재생된다.
   źródło: Passives_Abnormality.json :: dataList[id=800902].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Head is destroyed, all parts are inflicted with Immobilize next turn.\nThe Head regenerates after 1 turn.
   PL: Po zniszczeniu głowy żadna część nie działa przez następną turę. Zniszczona głowa odrasta po 1 turze.
248. [[podstawowe] Pasywka wroga [800903] — nazwa] 허물어진 사과
   źródło: Passives_Abnormality.json :: dataList[id=800903].name
   limit: do 40 znaków
   EN: Rotting Apple
   PL: Gnijące Jabłko
249. [[podstawowe] Pasywka wroga [800903] — opis] 몸통이 파괴 당하면 다음 턴 부터 모든 부위가 공격 위력 감소 2를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=800903].desc
   limit: do 120 znaków
   EN: After the body is destroyed, all parts are inflicted with 2 Attack Power Down every turn.
   PL: Po zniszczeniu tułowia od następnej tury wszystkie części zyskują Spadek Mocy Ataku 2.
250. [[podstawowe] Pasywka wroga [800904] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality.json :: dataList[id=800904].name
   limit: do 40 znaków
   EN: NOT FOR DISPLAY
   PL: Nic Tu nie Ma
251. [[podstawowe] Pasywka wroga [800904] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality.json :: dataList[id=800904].desc
   (powtórzenie elementu 250 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [[podstawowe] Pasywka wroga [801001] — nazwa] 강화 공장 가동
   źródło: Passives_Abnormality.json :: dataList[id=801001].name
   limit: do 40 znaków
   EN: Upgrade Factory at Work
   PL: Fabryka Ulepszeń w Ruchu
253. [[podstawowe] Pasywka wroga [801001] — opis] 사망 시 다음 턴에 시술을 1 얻고, 부활한다.
   źródło: Passives_Abnormality.json :: dataList[id=801001].desc
   limit: do 120 znaków
   EN: When this unit is defeated, it revives the next turn and gains 1 Surgery.
   PL: Po śmierci w następnej turze zyskuje Zabieg 1 i ożywa.
254. [[podstawowe] Pasywka wroga [801002] — nazwa] 당신은 강해져야합니다
   źródło: Passives_Abnormality.json :: dataList[id=801002].name
   limit: do 40 znaków
   EN: You Must Become Strong
   PL: Musisz Stać się Silny
255. [[podstawowe] Pasywka wroga [801002] — opis] 매 턴마다 보호 1을 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=801002].desc
   limit: do 120 znaków
   EN: At the start of the turn, gain 1 Protection.
   PL: Co turę zyskuje Ochronę 1.
256. [[podstawowe] Pasywka wroga [801201] — nazwa] 당신은 강해져야합니다
   źródło: Passives_Abnormality.json :: dataList[id=801201].name
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [[podstawowe] Pasywka wroga [801201] — opis] 매 턴마다 보호 2를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=801201].desc
   limit: do 120 znaków
   EN: At the start of the turn, gain 2 Protection.
   PL: Co turę zyskuje Ochronę 2.
258. [[podstawowe] Pasywka wroga [801301] — nazwa] 흔들리는 욕망
   źródło: Passives_Abnormality.json :: dataList[id=801301].name
   limit: do 40 znaków
   EN: Wavering Desires
   PL: Chwiejne Pragnienia
259. [[podstawowe] Pasywka wroga [801301] — opis] 탐욕 상태가 되면 취약 2, 속박 10를 얻고, 스킬 슬롯이 1 증가하며, 스킬 패턴이 변경됨.
   źródło: Passives_Abnormality.json :: dataList[id=801301].desc
   limit: do 130 znaków
   EN: While Desirous, the unit gains 2 Fragile and 10 Bind, gains 1 skill slot, and changes behavior.
   PL: W stanie Chciwości zyskuje Podatność 2 i Spętanie 10, zyskuje 1 slot umiejętności i zmienia układ umiejętności.
260. [[podstawowe] Pasywka wroga [801302] — nazwa] 옭아매는 욕망
   źródło: Passives_Abnormality.json :: dataList[id=801302].name
   limit: do 40 znaków
   EN: Ensnaring Desires
   PL: Pętające Pragnienia
261. [[podstawowe] Pasywka wroga [801302] — opis] 체력이 30% 감소할 때마다 탐욕 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=801302].desc
   limit: do 120 znaków
   EN: The unit becomes Desirous every time it loses 30% of its HP.
   PL: Po każdej utracie 30% HP wpada w stan Chciwości.
262. [[podstawowe] Pasywka wroga [801904] — nazwa] 살갗을 에는 두려움
   źródło: Passives_Abnormality.json :: dataList[id=801904].name
   limit: do 40 znaków
   EN: Shuddering Terror
   PL: Strach Przenikający do Kości
263. [[podstawowe] Pasywka wroga [801904] — opis] 이번 웨이브동안 사망한 아군 수만큼 보호를 얻는다. (최대 5)
   źródło: Passives_Abnormality.json :: dataList[id=801904].desc
   limit: do 120 znaków
   EN: Gain 1 Protection for every ally that died this wave. (Max 5.)
   PL: Zyskuje Ochronę równą liczbie sojuszników poległych w tej fali. (maks. 5)
264. [[podstawowe] Pasywka wroga [802401] — nazwa] 맥동하는 팔
   źródło: Passives_Abnormality.json :: dataList[id=802401].name
   limit: do 40 znaków
   EN: Pulsating Arms
   PL: Pulsujące Ramiona
265. [[podstawowe] Pasywka wroga [802401] — opis] 턴 시작 시 본능만큼 공격 위력 증가와 보호를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=802401].desc
   limit: do 120 znaków
   EN: At the start of the turn, gain Attack Power Up and Protection by the Count of Instincts.
   PL: Na początku tury zyskuje Wzrost Mocy Ataku i Ochronę równe Instynktowi.
266. [[podstawowe] Pasywka wroga [802402] — nazwa] 훼손당한 팔
   źródło: Passives_Abnormality.json :: dataList[id=802402].name
   limit: do 40 znaków
   EN: Damaged Arms
   PL: Okaleczone Ramiona
267. [[podstawowe] Pasywka wroga [802402] — opis] 공격으로 피해를 1 이상 받으면 본능을 1 잃는다.
   źródło: Passives_Abnormality.json :: dataList[id=802402].desc
   limit: do 120 znaków
   EN: Lose 1 Instincts whenever the unit takes damage from attacks.
   PL: Po otrzymaniu co najmniej 1 pkt obrażeń z ataku traci Instynkt 1.
268. [[podstawowe] Pasywka wroga [802403] — nazwa] 껍데기 회복
   źródło: Passives_Abnormality.json :: dataList[id=802403].name
   limit: do 40 znaków
   EN: Regenerating Shell
   PL: Odrastająca Skorupa
269. [[podstawowe] Pasywka wroga [802403] — opis] 한 턴동안 공격으로 피해를 받지 않으면, 턴 종료 시 체력을 5% 회복하고, 본능을 1 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=802403].desc
   limit: do 160 znaków
   EN: At the end of the turn, if the unit didn’t take any damage from attacks during the turn, heal 5% HP and gain 1 Instincts.
   PL: Po turze bez obrażeń od ataków na koniec tury odzyskuje 5% HP i zyskuje Instynkt 1.
270. [[podstawowe] Pasywka wroga [802404] — nazwa] 광기에 찬 눈동자
   źródło: Passives_Abnormality.json :: dataList[id=802404].name
   limit: do 40 znaków
   EN: Frantic Eyes
   PL: Oczy Pełne Szału
271. [[podstawowe] Pasywka wroga [802404] — opis] 본능이 4 이상이면 공격적으로, 4 미만이면 방어적으로 스킬 패턴이 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=802404].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Behavior depends on the Count of Instincts.\nUses aggressive skills at +4 Instincts, and becomes defensive at 3 or less.
   PL: Przy Instynkcie co najmniej 4 układ umiejętności jest agresywny, poniżej 4 obronny.
272. [[podstawowe] Pasywka wroga [802501] — nazwa] 팽창된 공격성
   źródło: Passives_Abnormality.json :: dataList[id=802501].name
   limit: do 40 znaków
   EN: Amplified Aggression
   PL: Wzbierająca Agresja
273. [[podstawowe] Pasywka wroga [802501] — opis] 피격 시 본능 1을 얻는다. 턴 종료 시 본능이 4 이상이면 광란 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=802501].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit by an attack, gain 1 Instincts.\nIf the unit has +4 Instincts at the end of the turn, enter a state of Frenzy.
   PL: Po przyjęciu ciosu zyskuje Instynkt 1. Jeśli na koniec tury Instynkt wynosi co najmniej 4, wpada w Furię.
274. [[podstawowe] Pasywka wroga [802502] — nazwa] 광란
   źródło: Passives_Abnormality.json :: dataList[id=802502].name
   limit: do 40 znaków
   EN: Frenzy
   PL: Szał
275. [[podstawowe] Pasywka wroga [802502] — opis] 광란 상태가 되면 공격 위력 증가, 취약 3을 얻고, 스킬 패턴이 변경되며, 피격 시 본능을 얻지 않는다.
   źródło: Passives_Abnormality.json :: dataList[id=802502].desc
   limit: do 180 znaków
   EN: In the Frenzy state, the unit gains 3 Attack Power Up and 3 Fragile, changes behavior, and does not gain Instincts from being attacked.
   PL: W stanie Furii zyskuje Wzrost Mocy Ataku i Podatność 3, zmienia układ umiejętności i po ciosie nie zyskuje Instynktu.
276. [[podstawowe] Pasywka wroga [802503] — nazwa] 일렁이는 분노
   źródło: Passives_Abnormality.json :: dataList[id=802503].name
   limit: do 40 znaków
   EN: Shimmering Rage
   PL: Falujący Gniew
277. [[podstawowe] Pasywka wroga [802503] — opis] 체력이 50% 미만이면 매 턴마다 광란 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=802503].desc
   limit: do 120 znaków
   EN: At less than 50% HP, enters Frenzy every turn.
   PL: Przy HP poniżej 50% co turę wpada w Furię.
278. [[podstawowe] Pasywka wroga [802701] — nazwa] 팽창된 공격성
   źródło: Passives_Abnormality.json :: dataList[id=802701].name
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [[podstawowe] Pasywka wroga [802701] — opis] 피격 시 본능 1을 얻는다. 턴 종료 시 본능이 4 이상이면 광란 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=802701].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [[podstawowe] Pasywka wroga [802702] — nazwa] 광란
   źródło: Passives_Abnormality.json :: dataList[id=802702].name
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [[podstawowe] Pasywka wroga [802702] — opis] 광란 상태가 되면 공격 위력 증가, 취약 3을 얻고, 스킬 패턴이 변경되며, 피격 시 본능을 얻지 않는다.
   źródło: Passives_Abnormality.json :: dataList[id=802702].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [[podstawowe] Pasywka wroga [802801] — nazwa] 썩어가는 피부
   źródło: Passives_Abnormality.json :: dataList[id=802801].name
   limit: do 40 znaków
   EN: Rotting Skin
   PL: Gnijąca Skóra
283. [[podstawowe] Pasywka wroga [802801] — opis] 턴 시작 시 체력이 50% 미만이면, 피격 시 공격자에게 독 3을 부여한다.
   źródło: Passives_Abnormality.json :: dataList[id=802801].desc
   limit: do 120 znaków
   EN: At the start of the turn, if at less than 50% HP, inflict 3 Poison when attacked.
   PL: Jeśli na początku tury HP jest poniżej 50%, po przyjęciu ciosu nakłada na atakującego Truciznę 3.
284. [[podstawowe] Pasywka wroga [802802] — nazwa] 허물 벗기
   źródło: Passives_Abnormality.json :: dataList[id=802802].name
   limit: do 40 znaków
   EN: Molt
   PL: Linienie
285. [[podstawowe] Pasywka wroga [802802] — opis] 파괴 후 1턴 뒤 다른 팔이 파괴되지 않았으면, 해당 팔과 동일한 체력으로 팔이 재생된다.
   źródło: Passives_Abnormality.json :: dataList[id=802802].desc
   limit: do 180 znaków
   EN: After this part is broken, if the other arm is not broken at the end of the following turn, this part regenerates with the same HP as it.
   PL: Jeśli 1 turę po zniszczeniu drugie ramię nie jest zniszczone, odrasta z takim samym HP jak ono.
286. [[podstawowe] Pasywka wroga [802803] — nazwa] 고통의 몸부림
   źródło: Passives_Abnormality.json :: dataList[id=802803].name
   limit: do 40 znaków
   EN: Pained Writhing
   PL: Wijąc się z Bólu
287. [[podstawowe] Pasywka wroga [802803] — opis] 양 팔이 파괴되면 매 턴마다 취약 5를 얻고, 모든 적에게 독 10을 부여한다.
   źródło: Passives_Abnormality.json :: dataList[id=802803].desc
   limit: do 140 znaków
   EN: When both arms are broken, the unit gains 5 Fragile and inflicts 10 Poison on all enemies every turn.
   PL: Po zniszczeniu obu ramion co turę zyskuje Podatność 5 i nakłada na wszystkich wrogów Truciznę 10.
288. [[podstawowe] Pasywka wroga [802804] — nazwa] 꿈틀거리는 본능
   źródło: Passives_Abnormality.json :: dataList[id=802804].name
   limit: do 40 znaków
   EN: Wriggling Instincts
   PL: Wijący się Instynkt
289. [[podstawowe] Pasywka wroga [802804] — opis] 본능 수치가 4 이상이면 공격적으로, 0이면 방어적으로 스킬 패턴이 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=802804].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Behavior depends on the Count of Instincts.\nUses aggressive skills at +4 Instincts, and becomes defensive at 0.
   PL: Przy wartości Instynktu co najmniej 4 układ umiejętności jest agresywny, przy 0 obronny.
290. [[podstawowe] Pasywka wroga [803302] — nazwa] 잘려나간 팔
   źródło: Passives_Abnormality.json :: dataList[id=803302].name
   limit: do 40 znaków
   EN: Severed Arm
   PL: Odcięte Ramię
291. [[podstawowe] Pasywka wroga [803302] — opis] 팔이 파괴되면 매 턴 시작 시 취약 5를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=803302].desc
   limit: do 120 znaków
   EN: When the arm is broken, the unit gains 5 Fragile every turn.
   PL: Po zniszczeniu ramienia na początku każdej tury zyskuje Podatność 5.
292. [[podstawowe] Pasywka wroga [802901] — nazwa] 휘파람의 공포
   źródło: Passives_Abnormality.json :: dataList[id=802901].name
   limit: do 40 znaków
   EN: Fearsome Whistles
   PL: Groza Gwizdania
293. [[podstawowe] Pasywka wroga [802901] — opis] 어느 표지가 3 미만이면 싱클레어가 매 턴마다 속박 1, 마비 1을 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=802901].desc
   limit: do 140 znaków
   EN: If you have collected less than 3 of A Sign, Sinclair is inflicted with 1 Bind and Paralyze every turn.
   PL: Jeśli Pewien Znak jest poniżej 3, Sinclair co turę zyskuje Spętanie 1 i Paraliż 1.
294. [[podstawowe] Pasywka wroga [802902] — nazwa] 공포를 이기는 용기
   źródło: Passives_Abnormality.json :: dataList[id=802902].name
   limit: do 40 znaków
   EN: Courage to Triumph Fear
   PL: Odwaga Silniejsza od Strachu
295. [[podstawowe] Pasywka wroga [802902] — opis] 어느 표지가 3 이상이면 싱클레어가 매 턴마다 공격 위력 증가 1, 보호 2를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=802902].desc
   limit: do 140 znaków
   EN: If you have collected 3 or more of A Sign, Sinclair gains 1 Attack Power Up and 2 Protection every turn.
   PL: Jeśli Pewien Znak wynosi co najmniej 3, Sinclair co turę zyskuje Wzrost Mocy Ataku 1 i Ochronę 2.
296. [[podstawowe] Pasywka wroga [802903] — nazwa] 고통을 받아들여야 해!
   źródło: Passives_Abnormality.json :: dataList[id=802903].name
   limit: do 40 znaków
   EN: You Must Accept the Pain!
   PL: Trzeba przyjąć ból!
297. [[podstawowe] Pasywka wroga [802903] — opis] 턴 시작 시 파괴되지 않은 부위가 출혈 또는 화상 상태면, 최대 체력의 15%만큼 체력을 회복하고, 공격 위력 증가 3을 얻는다. 어느 표지의 개수에 비례하여 회복량과 위력 증가 값이 최대 0까지 감소한다.
   źródło: Passives_Abnormality.json :: dataList[id=802903].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, if the unbroken part has Bleed or Burn, heal 15% of Max HP and gain 3 Attack Power Up.\nThe healing and status effects gained are decreased based on the number of A Sign, down to 0.
   PL: Na początku tury, jeśli niezniszczona część ma Krwawienie lub Oparzenie, odzyskuje 15% maks. HP i zyskuje Wzrost Mocy Ataku 3. Leczenie i wzrost mocy maleją proporcjonalnie do liczby Pewnych Znaków, nawet do 0.
298. [[podstawowe] Pasywka wroga [802904] — nazwa] 처단의 환희
   źródło: Passives_Abnormality.json :: dataList[id=802904].name
   limit: do 40 znaków
   EN: Bliss of Execution
   PL: Rozkosz Egzekucji
299. [[podstawowe] Pasywka wroga [802904] — opis] 적을 처치하면 다음 턴 시작 시 신속 2, 피해량 증가 5를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=802904].desc
   limit: do 120 znaków
   EN: After defeating an enemy, gain 2 Haste and 5 Damage Up next turn.
   PL: Po pokonaniu wroga na początku następnej tury zyskuje Przyspieszenie 2 i Wzrost Obrażeń 5.
300. [[podstawowe] Pasywka wroga [803001] — nazwa] 넘치는 희열
   źródło: Passives_Abnormality.json :: dataList[id=803001].name
   limit: do 40 znaków
   EN: Overflowing Ecstasy
   PL: Przelewająca się Euforia
301. [[podstawowe] Pasywka wroga [803001] — opis] 3턴부터 2턴마다 희열 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=803001].desc
   limit: do 120 znaków
   EN: Starting with Turn 3, becomes Ecstatic every 2 turns.
   PL: Od 3. tury co 2 tury wpada w Ekstazę.
302. [[podstawowe] Pasywka wroga [803002] — nazwa] 피어난 순수
   źródło: Passives_Abnormality.json :: dataList[id=803002].name
   limit: do 40 znaków
   EN: Blooming Purity
   PL: Rozkwitła Czystość
303. [[podstawowe] Pasywka wroga [803002] — opis] 크로머의 본체 체력이 50% 미만이 되면 남은 턴동안 순수 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=803002].desc
   limit: do 120 znaków
   EN: If Kromer’s main body is brought to 50% HP, she gains Purity for the remaining turns.
   PL: Gdy HP Korpusu Kromer spadnie poniżej 50%, pozostaje w stanie Czystości do końca walki.
304. [[podstawowe] Pasywka wroga [803003] — nazwa] 무결한 육체
   źródło: Passives_Abnormality.json :: dataList[id=803003].name
   limit: do 40 znaków
   EN: Flawless Flesh
   PL: Nieskazitelne Ciało
305. [[podstawowe] Pasywka wroga [803003] — opis] 팔 파괴 시 해당 부위가 공격 위력 감소 2를 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=803003].desc
   limit: do 120 znaków
   EN: When the arm is broken, the part is inflicted with 2 Attack Power Down.
   PL: Po zniszczeniu ramienia ta część zyskuje Spadek Mocy Ataku 2.
306. [[podstawowe] Pasywka wroga [803101] — nazwa] 피주머니
   źródło: Passives_Abnormality.json :: dataList[id=803101].name
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [[podstawowe] Pasywka wroga [803101] — opis] 분노 내성이 상승한다.\n우울 내성이 하락한다.
   źródło: Passives_Abnormality.json :: dataList[id=803101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Wrath Resistance increases.\nGloom Resistance decreases.
   PL: Odporność na Gniew rośnie.\nOdporność na Przygnębienie spada.
308. [[podstawowe] Pasywka wroga [803102] — nazwa] 물주머니
   źródło: Passives_Abnormality.json :: dataList[id=803102].name
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [[podstawowe] Pasywka wroga [803102] — opis] 물주머니가 지속될수록 본체 체력을 (수치 * 20) 만큼 회복한다.
   źródło: Passives_Abnormality.json :: dataList[id=803102].desc
   limit: do 120 znaków
   EN: While the Fluid Sac status is active, the Core heals (20 * Fluid Sac Count) HP.
   PL: Dopóki trwa Bukłak Płynu, odzyskuje HP Korpusu równe (wartość x 20).
310. [[podstawowe] Pasywka wroga [803103] — nazwa] 끓어오르는 피
   źródło: Passives_Abnormality.json :: dataList[id=803103].name
   limit: do 40 znaków
   EN: Boiling Blood
   PL: Wrząca Krew
311. [[podstawowe] Pasywka wroga [803103] — opis] 피주머니 상태에서, 몸통 부위 파괴당하면 모든 적에게 20의 고정 피해를 준다.
   źródło: Passives_Abnormality.json :: dataList[id=803103].desc
   limit: do 120 znaków
   EN: If the body is broken while Blood Sac is active, all enemies take 20 fixed damage.
   PL: W stanie Bukłaka Krwi po zniszczeniu Tułowia zadaje wszystkim wrogom 20 pkt stałych obrażeń.
312. [[podstawowe] Pasywka wroga [803201] — nazwa] 피뢰침
   źródło: Passives_Abnormality.json :: dataList[id=803201].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
313. [[podstawowe] Pasywka wroga [803201] — opis] 전봇대 피격 시, 이번 턴에 감전 2 부여.\n가지고 있는 번개가 5 이상이면, 다음 턴부터 부위마다 피격 시 이번 턴에 감전 3 부여.\n(번개가 0이 되기전까지 지속)\n나태 속성 공격에 피격 시 상대에게 원래 감전 부여가 절반으로 감소. (올림)
   źródło: Passives_Abnormality.json :: dataList[id=803201].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Telephone Pole is hit, inflict 2 Shock on the attacker this turn.\nAt 5+ Lightning, all Parts will inflict 3 Shock on the attacker, starting next turn.\n(Lasts until Lightning reaches 0.)\nWhen hit by a Sloth attack, the amount of Shock inflicted is halved. (Rounded up.)
   PL: Po trafieniu w słup: w tej turze Porażenie 2.\nGdy Błyskawica to co najmniej 5, od następnej tury po trafieniu w część: Porażenie 3 w tej turze.\n(Do spadku Błyskawicy do 0)\nTrafienie atakiem typu Lenistwo zmniejsza o połowę nakładane w ten sposób Porażenie. (z zaokrągleniem w górę)
314. [[podstawowe] Pasywka wroga [803202] — nazwa] 번개
   źródło: Passives_Abnormality.json :: dataList[id=803202].name
   limit: do 40 znaków
   EN: Lightning
   PL: Błyskawica
315. [[podstawowe] Pasywka wroga [803202] — opis] 전봇대가 부숴지지 않았을 때, 공격 종료 시 번개 1 얻는다. 전봇대 피격 시마다, 번개 1 소모.
   źródło: Passives_Abnormality.json :: dataList[id=803202].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While the telephone pole isn’t broken, gain 1 Lightning after an attack.\nWhenever the telephone pole is hit by an attack, lose 1 Lightning.
   PL: Jeśli słup nie jest zniszczony, po ataku zyskuje Błyskawicę 1. Po każdym trafieniu w słup zużywa Błyskawicę 1.
316. [[podstawowe] Pasywka wroga [803203] — nazwa] 부서지는 파편
   źródło: Passives_Abnormality.json :: dataList[id=803203].name
   limit: do 40 znaków
   EN: Breaking Pieces
   PL: Kruszące się Odłamki
317. [[podstawowe] Pasywka wroga [803203] — opis] 전봇대가 흐트러지거나 부위 파괴되었을 때, 번개가 0이 됨. 해당 턴동안 골목파수견의 공격 스킬이 전부 취소된다.
   źródło: Passives_Abnormality.json :: dataList[id=803203].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the telephone pole is Staggered or Broken, lose all Lightning.\nAll attacks of Alleyway Watchdog will then be canceled for the turn.
   PL: Po przełamaniu lub zniszczeniu Słupa Telegraficznego Błyskawica spada do 0. W tej turze wszystkie umiejętności ataku Zaułkowego Psa Stróżującego zostają anulowane.
318. [[podstawowe] Pasywka wroga [803401] — nazwa] 걸어다니는 봉이닭
   źródło: Passives_Abnormality.json :: dataList[id=803401].name
   (powtórzenie elementu 192 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [[podstawowe] Pasywka wroga [803401] — opis] 턴 종료 시, 무작위 적 1명에게 3만큼 정신력 피해.
   źródło: Passives_Abnormality.json :: dataList[id=803401].desc
   limit: do 120 znaków
   EN: At the end of the turn, deal 3 SP damage to a random enemy.
   PL: Na koniec tury zadaje 1 losowemu wrogowi 3 pkt obrażeń Poczytalności.
320. [[podstawowe] Pasywka wroga [803701] — nazwa] 힘이 쑥쑥 봉이닭
   źródło: Passives_Abnormality.json :: dataList[id=803701].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [[podstawowe] Pasywka wroga [803701] — opis] 턴 종료 시, 다음 턴에 자신 포함 모든 아군에게 피해량 증가 2, 보호 2 부여.
   źródło: Passives_Abnormality.json :: dataList[id=803701].desc
   limit: do 120 znaków
   EN: At the end of the turn, apply 2 Damage Up and 2 Protection to all allies next turn.
   PL: Na koniec tury nakłada na następną turę na wszystkich sojuszników (z sobą) Wzrost Obrażeń 2 i Ochronę 2.
322. [[podstawowe] Pasywka wroga [803901] — nazwa] 행복해진 닭
   źródło: Passives_Abnormality.json :: dataList[id=803901].name
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [[podstawowe] Pasywka wroga [803901] — opis] 턴 종료 시, 전투에 참여중인 (생닭 수 * 5)만큼 체력 회복.
   źródło: Passives_Abnormality.json :: dataList[id=803901].desc
   limit: do 120 znaków
   EN: At the end of the turn, heal 5 HP for each Raw Chicken in battle.
   PL: Na koniec tury odzyskuje HP równe (liczba surowych kurczaków w walce x 5).
324. [[podstawowe] Pasywka wroga [803902] — nazwa] 우울해진 닭
   źródło: Passives_Abnormality.json :: dataList[id=803902].name
   (powtórzenie elementu 186 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [[podstawowe] Pasywka wroga [803902] — opis] 턴 종료 시, 전투에 참여중인 (생닭 수 * 5)만큼 모든 적에게 정신력 피해.
   źródło: Passives_Abnormality.json :: dataList[id=803902].desc
   limit: do 120 znaków
   EN: At the end of the turn, deal 5 SP damage to all enemies for each Raw Chicken in battle.
   PL: Na koniec tury zadaje wszystkim wrogom obrażenia Poczytalności równe (surowe kurczaki w walce x 5).
326. [[podstawowe] Pasywka wroga [803903] — nazwa] 취약해진 닭
   źródło: Passives_Abnormality.json :: dataList[id=803903].name
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [[podstawowe] Pasywka wroga [803903] — opis] 부위 파괴 시, 매 턴마다 부위 파괴 턴까지 죽은 생닭 수만큼 취약을 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=803903].desc
   limit: do 140 znaków
   EN: When a Part breaks, gain 1 Fragile every turn for each Raw Chicken that died before the Part was broken.
   PL: Po zniszczeniu części co turę zyskuje Podatność równą liczbie surowych kurczaków poległych do tego momentu.
328. [[podstawowe] Pasywka wroga [803904] — nazwa] 강해진 닭
   źródło: Passives_Abnormality.json :: dataList[id=803904].name
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [[podstawowe] Pasywka wroga [803904] — opis] 부위 파괴 상태가 아니라면, 매 턴마다 살아있는 닭만큼 피해량 증가를 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=803904].desc
   limit: do 120 znaków
   EN: If the Part isn’t broken, gain 1 Damage Up for each living Raw Chicken.
   PL: Dopóki część nie jest zniszczona, co turę zyskuje Wzrost Obrażeń równy liczbie żywych kurcząt.
330. [[podstawowe] Pasywka wroga [804101] — nazwa] 팽창하는 슬픔
   źródło: Passives_Abnormality.json :: dataList[id=804101].name
   limit: do 40 znaków
   EN: Expanding Sorrow
   PL: Wzbierający Smutek
331. [[podstawowe] Pasywka wroga [804101] — opis] 턴 종료 시 해소되지 않은 슬픔 이 3 이상 있으면, 다음 턴에 머리가 생성되고 스킬 패턴이 변경된다.
   źródło: Passives_Abnormality.json :: dataList[id=804101].desc
   limit: do 150 znaków
   EN: At the end of the turn, if the unit has 3+ Unresolved Sorrow, generates a head next turn and changes behavior.
   PL: Jeśli na koniec tury Niewygasły Smutek wynosi co najmniej 3, w następnej turze powstaje głowa i zmienia się układ umiejętności.
332. [[podstawowe] Pasywka wroga [804102] — nazwa] 헤어나올 수 없는 슬픔
   źródło: Passives_Abnormality.json :: dataList[id=804102].name
   limit: do 40 znaków
   EN: Inconsolable Sorrow
   PL: Smutek bez Wyjścia
333. [[podstawowe] Pasywka wroga [804102] — opis] 턴 종료 시 해소되지 않은 슬픔 이 3 이상 있을 때, 머리가 파괴되어 있는 경우, 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=804102].desc
   limit: do 150 znaków
   EN: At the end of the turn, if the unit has 3+ Unresolved Sorrow and the head is broken, becomes staggered next turn.
   PL: Jeśli na koniec tury Niewygasły Smutek to co najmniej 3, a głowa jest zniszczona, w następnej turze wpada w przełamanie.
334. [[podstawowe] Pasywka wroga [804103] — nazwa] 무력화
   źródło: Passives_Abnormality.json :: dataList[id=804103].name
   limit: do 40 znaków
   EN: Taken by the Horns
   PL: Przyduszenie
335. [[podstawowe] Pasywka wroga [804103] — opis] 머리가 흐트러짐 상태가 되면, 다음 턴에 모든 부위가 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=804103].desc
   limit: do 120 znaków
   EN: When the head is staggered, all parts become staggered next turn.
   PL: Gdy głowa zostaje przełamana, w następnej turze przełamane są wszystkie części.
336. [[podstawowe] Pasywka wroga [804104] — nazwa] 완전 무력화
   źródło: Passives_Abnormality.json :: dataList[id=804104].name
   limit: do 40 znaków
   EN: Downed by the Horns
   PL: Całkowite Obezwładnienie
337. [[podstawowe] Pasywka wroga [804104] — opis] 머리가 파괴되면 다음 턴에 모든 부위가 흐트러짐 상태가 된다. 이후 이번 전투 동안 모든 부위가 공격 위력 감소 3을 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=804104].desc
   limit: do 190 znaków
   EN: When the head is broken, all parts become staggered next turn. Afterwards, all parts have 3 Attack Power Down for the duration of the battle.
   PL: Po zniszczeniu głowy w następnej turze przełamane są wszystkie części. Potem do końca walki wszystkie części mają Spadek Mocy Ataku 3.
338. [[podstawowe] Pasywka wroga [804501] — nazwa] 살아있는 신경
   źródło: Passives_Abnormality.json :: dataList[id=804501].name
   limit: do 40 znaków
   EN: Living Nerves
   PL: Żywe Nerwy
339. [[podstawowe] Pasywka wroga [804501] — opis] 죽음을 맞이하면 해당 턴 스킬 전부 취소.\n보유한 자가 충전 2배로 늘어남.
   źródło: Passives_Abnormality.json :: dataList[id=804501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon death, all Skills are cancelled for the turn.\nDoubles currently owned Self-charge.
   PL: Po śmierci anuluje wszystkie umiejętności tej tury.\nPosiadane Samoładowanie podwaja się.
340. [[podstawowe] Pasywka wroga [804502] — nazwa] 움직이는 신경
   źródło: Passives_Abnormality.json :: dataList[id=804502].name
   limit: do 40 znaków
   EN: Motioning Nerves
   PL: Poruszające się Nerwy
341. [[podstawowe] Pasywka wroga [804502] — opis] 죽음을 맞이한 후 공격 스킬당 자가 충전 1 소모.\n가지고 있는 자가 충전을 전부 소모하기 전까지 적을 공격함.
   źródło: Passives_Abnormality.json :: dataList[id=804502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After dying, attack skills spend 1 Self-charge.\nAttacks enemies until Self-charge runs out.
   PL: Po śmierci każda umiejętność ataku zużywa 1 Samoładowania.\nAtakuje wrogów do zużycia całego Samoładowania.
342. [[podstawowe] Pasywka wroga [804503] — nazwa] 끈질긴 생명력
   źródło: Passives_Abnormality.json :: dataList[id=804503].name
   limit: do 40 znaków
   EN: Undying Persistence
   PL: Niezłomna Żywotność
343. [[podstawowe] Pasywka wroga [804503] — opis] 5턴마다 머리 부위 체력만큼 보호막을 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=804503].desc
   limit: do 120 znaków
   EN: Every 5 turns, gains a Shield equal to the head's HP.
   PL: Co 5 tur zyskuje Tarczę równą HP głowy.
344. [[podstawowe] Pasywka wroga [804504] — nazwa] 끊겨버린 생명력
   źródło: Passives_Abnormality.json :: dataList[id=804504].name
   limit: do 40 znaków
   EN: Terminated Persistence
   PL: Przerwana Żywotność
345. [[podstawowe] Pasywka wroga [804504] — opis] 똬리틀기 사용 후 보호막을 전부 소모할 시 자가 충전 소모.\n모든 부위가 다음 턴에 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804504].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After using 'Coil Up', if the Shield is exhausted, spend Self-charge.\nAll parts become staggered next turn.
   PL: Po zużyciu całej Tarczy po użyciu ‘Zwinięcia się w kłębek’ zużywa Samoładowanie.\nWszystkie części w następnej turze zostają przełamane.
346. [[podstawowe] Pasywka wroga [804601] — nazwa] 부서진 우산
   źródło: Passives_Abnormality.json :: dataList[id=804601].name
   limit: do 40 znaków
   EN: Broken Umbrella
   PL: Złamany Parasol
347. [[podstawowe] Pasywka wroga [804601] — opis] 등 부위 파괴 시, 매 턴마다 취약 3 얻음. 파열 2 추가 부여
   źródło: Passives_Abnormality.json :: dataList[id=804601].desc
   limit: do 120 znaków
   EN: After the back is broken, gain 3 Fragile every turn. Inflict +2 Rupture.
   PL: Po zniszczeniu grzbietu co turę zyskuje Podatność 3. Dodatkowo nakłada: Rozerwanie 2
348. [[podstawowe] Pasywka wroga [804602] — nazwa] 다해진 우산
   źródło: Passives_Abnormality.json :: dataList[id=804602].name
   limit: do 40 znaków
   EN: Ragged Umbrella
   PL: Wystrzępiony Parasol
349. [[podstawowe] Pasywka wroga [804602] — opis] 머리 우산 부위 파괴 시, 매 턴마다 공격 레벨 감소 5 얻음, 침잠 2 추가 부여
   źródło: Passives_Abnormality.json :: dataList[id=804602].desc
   limit: do 120 znaków
   EN: After the head umbrella is broken, gain 5 Offense Level Down every turn. Inflict +2 Sinking.
   PL: Po zniszczeniu parasola na głowie co turę zyskuje Spadek Poziomu Ataku 5 i dodatkowo nakłada: Zatonięcie 2
350. [[podstawowe] Pasywka wroga [804603] — nazwa] 마지막 발버둥
   źródło: Passives_Abnormality.json :: dataList[id=804603].name
   limit: do 40 znaków
   EN: Last Struggle
   PL: Ostatnie Podrygi
351. [[podstawowe] Pasywka wroga [804603] — opis] 전체 체력의 15%만큼 남았다면, 매 턴마다 속도 1로 고정. 공격 위력 감소 1 얻음\n새로 소환된 낡은 우산 체력 30% 증가. 매 턴마다 무언가를 찾는 울음소리 사용
   źródło: Passives_Abnormality.json :: dataList[id=804603].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 15% HP, the unit's Speed is fixed at 1, and gains 1 Attack Power Down.\nNewly spawned Old Umbrellas have 30% more HP. Uses 'Cries Seeking Something' every turn.
   PL: Przy HP na poziomie 15% szybkość to zawsze 1. Zyskuje co turę Spadek Mocy Ataku 1\nNowo przywołane Stare Parasole mają +30% HP. Co turę używa ‘Płaczu, który czegoś szuka’
352. [[podstawowe] Pasywka wroga [804701] — nazwa] 옮겨붙는 불씨
   źródło: Passives_Abnormality.json :: dataList[id=804701].name
   limit: do 40 znaków
   EN: Spreading Ember
   PL: Przeskakująca Iskra
353. [[podstawowe] Pasywka wroga [804701] — opis] 턴 종료 시 자신에게 화상이 있다면, 얽혀온 저주 부적을 가지고 있는 모든 대상에게 가지고 있는 화상만큼 다음 턴에 화상 부여
   źródło: Passives_Abnormality.json :: dataList[id=804701].desc
   limit: do 160 znaków
   EN: At the end of the turn, if this unit has Burn, inflict the same amount to all units with Entangled Curse Talisman next turn
   PL: Jeśli na koniec tury ma Oparzenie, nakłada na każdego z Wplątanym Talizmanem Klątwy na następną turę Oparzenie równe własnemu
354. [[podstawowe] Pasywka wroga [804702] — nazwa] 부서진 수단
   źródło: Passives_Abnormality.json :: dataList[id=804702].name
   limit: do 40 znaków
   EN: Broken Means
   PL: Złamane Narzędzie
355. [[podstawowe] Pasywka wroga [804702] — opis] 팔 부위 파괴 시, 팔이 가하는 피해량 - 20%
   źródło: Passives_Abnormality.json :: dataList[id=804702].desc
   limit: do 120 znaków
   EN: When the arm is broken, it deals -20% damage
   PL: Po zniszczeniu ramienia zadawane przez ramię obrażenia -20%
356. [[podstawowe] Pasywka wroga [804801] — nazwa] 취기가 딸꾹!
   źródło: Passives_Abnormality.json :: dataList[id=804801].name
   limit: do 40 znaków
   EN: Booze Makes You Hicc!
   PL: Czkawka po trunku!
357. [[podstawowe] Pasywka wroga [804801] — opis] 취기 5이상인 적에게 "이건 내가 먹어야지!"를 적중시켰다면, 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804801].desc
   limit: do 150 znaków
   EN: After using 'I'll Have This!' on enemies with 5+ Tipsy and successfully landing the attack, become staggered.
   PL: Po trafieniu wroga z Upojeniem co najmniej 5 umiejętnością “To wypiję ja!” wpada w przełamanie.
358. [[podstawowe] Pasywka wroga [804802] — nazwa] 고양되는 내음이죠?
   źródło: Passives_Abnormality.json :: dataList[id=804802].name
   limit: do 40 znaków
   EN: Stimulating Smell, Isn't It?
   PL: Pobudzający zapach, prawda?
359. [[podstawowe] Pasywka wroga [804802] — opis] 내부에서 나는 알 수 없는 내음으로 고양감이 생김.\n웨이브 시작 시 무작위 수감자 한 명에게 고양 5 부여.
   źródło: Passives_Abnormality.json :: dataList[id=804802].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A mysterious smell from within boosts the spirit.\nA random Sinner gains 5 Morale Boost at the start of the wave.
   PL: Nieznana woń z wnętrza wywołuje uniesienie.\nNa początku fali nakłada na 1 losowego Grzesznika Podniesienie Morale 5.
360. [[podstawowe] Pasywka wroga [805201] — nazwa] 버려진 낡은 우산
   źródło: Passives_Abnormality.json :: dataList[id=805201].name
   limit: do 40 znaków
   EN: Old and Abandoned
   PL: Porzucony Stary Parasol
361. [[podstawowe] Pasywka wroga [805201] — opis] 자신이 처치되면 다음 턴에 처치한 수감자 신속 2 얻음.\n떠돌이 여우의 모든 부위에 속박 2 부여. 우산 파편 1 부여.
   źródło: Passives_Abnormality.json :: dataList[id=805201].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit is defeated, the Sinner that defeated it gains 2 Haste next turn.\nAll parts of Drifting Fox are inflicted with 2 Bind and 1 Umbrella Splinters.
   PL: Po śmierci Grzesznik, który dokonał zabicia, zyskuje w następnej turze Przyspieszenie 2.\nNakłada na wszystkie części Włóczęgi Lisa Spętanie 2 i Odłamki Parasola 1.
362. [[podstawowe] Pasywka wroga [804301] — nazwa] 위태로운 정신
   źródło: Passives_Abnormality.json :: dataList[id=804301].name
   limit: do 40 znaków
   EN: Perilous Mind
   PL: Chwiejny Umysł
363. [[podstawowe] Pasywka wroga [804301] — opis] 매 턴 종료 시 정신력이 10 감소
   źródło: Passives_Abnormality.json :: dataList[id=804301].desc
   limit: do 120 znaków
   EN: At the end of each turn, lose 10 SP.
   PL: Na koniec każdej tury Poczytalność spada o 10
364. [[podstawowe] Pasywka wroga [804302] — nazwa] 위태로운 마음
   źródło: Passives_Abnormality.json :: dataList[id=804302].name
   limit: do 40 znaków
   EN: Perilous Heart
   PL: Chwiejne Serce
365. [[podstawowe] Pasywka wroga [804302] — opis] 사기 저하 상태면 공격 위력 증가 2 , 속박 3을 얻음
   źródło: Passives_Abnormality.json :: dataList[id=804302].desc
   limit: do 120 znaków
   EN: While in low morale, gain 2 Attack Power Up and 3 Bind.
   PL: W stanie Niskiego morale zyskuje Wzrost Mocy Ataku 2 i Spętanie 3
366. [[podstawowe] Pasywka wroga [804303] — nazwa] 흐트러진 마음
   źródło: Passives_Abnormality.json :: dataList[id=804303].name
   limit: do 40 znaków
   EN: Faltering Heart
   PL: Rozchwiane Serce
367. [[podstawowe] Pasywka wroga [804303] — opis] 패닉 상태면 흐트러짐 상태가 됨
   źródło: Passives_Abnormality.json :: dataList[id=804303].desc
   limit: do 120 znaków
   EN: In panic, become staggered.
   PL: W stanie paniki wpada w stan przełamania
368. [[podstawowe] Pasywka wroga [804304] — nazwa] 결의
   źródło: Passives_Abnormality.json :: dataList[id=804304].name
   limit: do 40 znaków
   EN: Determination
   PL: Determinacja
369. [[podstawowe] Pasywka wroga [804304] — opis] 패닉 상태에서 돌아온 경우, 정신력을 최대로 회복하고, 신속 2, 공격 위력 증가 2를 얻음
   źródło: Passives_Abnormality.json :: dataList[id=804304].desc
   limit: do 120 znaków
   EN: When recovering from panic, fully heal SP, and gain 2 Haste and 2 Attack Power Up.
   PL: Po wyjściu z Paniki odzyskuje całą Poczytalność i zyskuje Przyspieszenie 2 oraz Wzrost Mocy Ataku 2
370. [[podstawowe] Pasywka wroga [804305] — nazwa] 로보토미 E.G.O
   źródło: Passives_Abnormality.json :: dataList[id=804305].name
   limit: do 40 znaków
   EN: Lobotomy E.G.O
   PL: Lobotomy E.G.O
371. [[podstawowe] Pasywka wroga [804305] — opis] 보호막 체력 1200을 가지고 전투 시작
   źródło: Passives_Abnormality.json :: dataList[id=804305].desc
   limit: do 120 znaków
   EN: Starts the battle with 1200 Shield HP
   PL: Rozpoczyna walkę z 1200 pkt Tarczy
372. [[podstawowe] Pasywka wroga [805301] — nazwa] 마음의 벽
   źródło: Passives_Abnormality.json :: dataList[id=805301].name
   limit: do 40 znaków
   EN: Walled Heart
   PL: Mur Wokół Serca
373. [[podstawowe] Pasywka wroga [805301] — opis] 이 유닛이 파괴될 때마다 동백의 침잠 횟수가 5 증가하고, 모든 수감자의 침잠 2 감소, 모든 수감자가 다음 턴에 보호 1, 공격 위력 증가 2를 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805301].desc
   limit: do 230 znaków
   EN: Whenever this unit is broken, Dongbaek is inflicted with +5 Sinking Count, and all Sinners lose 2 Sinking Count; all Sinners gain 1 Protection and 2 Attack Power Up next turn.
   PL: Po każdym zniszczeniu tej jednostki licznik Zatonięcia Dongbaek +5, Zatonięcie wszystkich Grzeszników -2, a w następnej turze zyskują Ochronę 1 i Wzrost Mocy Ataku 2
374. [[podstawowe] Pasywka wroga [804401] — nazwa] 만발
   źródło: Passives_Abnormality.json :: dataList[id=804401].name
   limit: do 40 znaków
   EN: Into Full Bloom
   PL: Pełny Rozkwit
375. [[podstawowe] Pasywka wroga [804401] — opis] 5턴 시작 시 성장 3을 보유한 곧 피어날 꽃 4개 생성
   źródło: Passives_Abnormality.json :: dataList[id=804401].desc
   limit: do 120 znaków
   EN: At the start of Turn 5, spawn 4 Soon-to-bloom Flowers with 3 Growing
   PL: Na początku 5. tury tworzy 4 Kwiaty Bliskie Rozkwitu ze Wzrostem 3
376. [[podstawowe] Pasywka wroga [804402] — nazwa] 흐드러지는 마음
   źródło: Passives_Abnormality.json :: dataList[id=804402].name
   limit: do 40 znaków
   EN: Flowering Mind
   PL: Bujnie Kwitnące Serce
377. [[podstawowe] Pasywka wroga [804402] — opis] 체력이 50% 이하가 되면 2페이즈로 넘어감. 2페이즈 전까지 체력이 50% 미만으로 감소하지 않음
   źródło: Passives_Abnormality.json :: dataList[id=804402].desc
   limit: do 130 znaków
   EN: When HP drops to 50%, proceeds to the next phase. HP does not go below 50% until the phase changes.
   PL: Gdy HP spadnie do 50% lub mniej, przechodzi w 2. fazę. Przed nią HP nie spada poniżej 50%
378. [[podstawowe] Pasywka wroga [804403] — nazwa] 대결
   źródło: Passives_Abnormality.json :: dataList[id=804403].name
   limit: do 40 znaków
   EN: Dueling
   PL: Pojedynek
379. [[podstawowe] Pasywka wroga [804403] — opis] 체력이 50% 이하가 되면 특정 1명을 지정하는 특수 스킬 사용\n해당 턴 부터 다음 2턴 동안 흐트러짐, 패닉 상태가 되지 않음.\n대결 효과를 보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음\n이상이 대결에서 승리한 경우, 다음 턴에 모든 아군이 피해량 증가 3을 얻음.\n동백이 대결에서 승리한 경우, 정신력을 최대로 회복함.
   źródło: Passives_Abnormality.json :: dataList[id=804403].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When HP falls below 50%, uses a special skill to target 1 unit, then becomes immune to Stagger and Panic for the next 2 turns.\nIf Yi Sang has 'Dueling', Dongbaek gains 1 Attack Power Up.\nIf Yi Sang wins the duel, all allies gain 3 Damage Up next turn.\nIf Dongbaek wins the duel, Dongbaek fully heals SP.
   PL: Gdy HP spadnie do 50% lub mniej, używa specjalnej umiejętności wskazującej 1 konkretny cel\nPrzez tę i 2 następne tury nie ulega przełamaniu ani panice.\nJeśli Yi Sang ma efekt Pojedynek, Dongbaek zyskuje Wzrost Mocy Ataku 1\nGdy Yi Sang wygra pojedynek, w następnej turze wszyscy sojusznicy zyskują Wzrost Obrażeń 3.\nGdy Dongbaek wygra pojedynek, odzyskuje całą Poczytalność.
380. [[podstawowe] Pasywka wroga [804404] — nazwa] 피어남의 대가
   źródło: Passives_Abnormality.json :: dataList[id=804404].name
   limit: do 40 znaków
   EN: Cost of Blooming
   PL: Cena Rozkwitu
381. [[podstawowe] Pasywka wroga [804404] — opis] 찬란한 봄바람 스킬의 합 패배 시 정신력 -10
   źródło: Passives_Abnormality.json :: dataList[id=804404].desc
   limit: do 120 znaków
   EN: If 'Magnificent Spring Breeze' loses in a clash, lose 10 SP
   PL: Po przegranym starciu umiejętności ‘Wspaniały Wiosenny Wiatr’ Poczytalność -10
382. [[podstawowe] Pasywka wroga [805401] — nazwa] 자라나는 꽃
   źródło: Passives_Abnormality.json :: dataList[id=805401].name
   limit: do 40 znaków
   EN: Growing Flower
   PL: Rosnący Kwiat
383. [[podstawowe] Pasywka wroga [805401] — opis] 성장 1을 보유하고 생성됨
   źródło: Passives_Abnormality.json :: dataList[id=805401].desc
   limit: do 120 znaków
   EN: Spawns with 1 Growing
   PL: Powstaje ze Wzrostem 1
384. [[podstawowe] Pasywka wroga [804901] — nazwa] 나오면 안되는 텍스트 (번역 x)
   źródło: Passives_Abnormality.json :: dataList[id=804901].name
   limit: do 40 znaków
   EN: 나오면 안되는 텍스트 (번역 x)
   PL: Tekst Niewyświetlany (bez tłumaczenia)
385. [[podstawowe] Pasywka wroga [804901] — opis] 나오면 안되는 텍스트 (번역 x)
   źródło: Passives_Abnormality.json :: dataList[id=804901].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [[podstawowe] Pasywka wroga [804902] — nazwa] 나오면 안되는 텍스트 (번역 x)
   źródło: Passives_Abnormality.json :: dataList[id=804902].name
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [[podstawowe] Pasywka wroga [804902] — opis] 나오면 안되는 텍스트 (번역 x)
   źródło: Passives_Abnormality.json :: dataList[id=804902].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [[podstawowe] Pasywka wroga [804903] — nazwa] 자기 파괴
   źródło: Passives_Abnormality.json :: dataList[id=804903].name
   limit: do 40 znaków
   EN: Self Destruction
   PL: Samozniszczenie
389. [[podstawowe] Pasywka wroga [804903] — opis] 모든 스킬을 피아식별 없이 사용. 스킬 사용 시마다 최대 체력의 2%만큼 체력을 잃음
   źródło: Passives_Abnormality.json :: dataList[id=804903].desc
   limit: do 120 znaków
   EN: All skills target indiscriminately. With each skill used, this unit loses 2% of Max HP.
   PL: Wszystkich umiejętności używa na oślep. Przy każdej traci 2% maks. HP
390. [[podstawowe] Pasywka wroga [804904] — nazwa] 자기 구제
   źródło: Passives_Abnormality.json :: dataList[id=804904].name
   limit: do 40 znaków
   EN: Self Salvation
   PL: Samoocalenie
391. [[podstawowe] Pasywka wroga [804904] — opis] 체력 회복 효과가 2배로 적용된다.
   źródło: Passives_Abnormality.json :: dataList[id=804904].desc
   limit: do 120 znaków
   EN: HP healing effects heal twice as much.
   PL: Leczenie HP działa podwójnie.
392. [[podstawowe] Pasywka wroga [805601] — nazwa] 빛나는 허영
   źródło: Passives_Abnormality.json :: dataList[id=805601].name
   limit: do 40 znaków
   EN: Radiant Vanity
   PL: Lśniąca Próżność
393. [[podstawowe] Pasywka wroga [805601] — opis] 이 유닛이 살아있으면 턴 시작 시 동랑에게 보호 1, 공격 위력 증가 1을 부여함
   źródło: Passives_Abnormality.json :: dataList[id=805601].desc
   limit: do 140 znaków
   EN: While this unit is present, Dongrang gains 1 Protection and 1 Attack Power Up at the start of each turn.
   PL: Dopóki ta jednostka żyje, na początku tury nakłada na Dongranga Ochronę 1 i Wzrost Mocy Ataku 1
394. [[podstawowe] Pasywka wroga [805602] — nazwa] 간절한 성과
   źródło: Passives_Abnormality.json :: dataList[id=805602].name
   limit: do 40 znaków
   EN: Earnest Accomplishment
   PL: Upragnione Osiągnięcie
395. [[podstawowe] Pasywka wroga [805602] — opis] 이 유닛에 간절한 성과 가 있을 때 아래의 효과가 적용된다.\n- 동랑의 공격으로만 처치 가능.\n- 수감자가 이 유닛의 체력을 1로 만들면, 수감자가 체력을 회복하고 이 유닛이 공허한 영예 를 얻음\n- 동랑이 이 유닛을 처치하면, 동랑이 체력을 회복한 뒤 다음 턴에 강화됨
   źródło: Passives_Abnormality.json :: dataList[id=805602].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While this unit has Earnest Accomplishment, the following effects apply:\n- Can only be defeated with Dongrang's attacks.\n- If a Sinner drops this unit's HP to 1, the Sinner heals HP, and this unit gains Empty Honor.\n- If Dongrang defeats this unit, Dongrang heals HP and powers up next turn.
   PL: Gdy ta jednostka ma Upragnione Osiągnięcie:\n- Może ją zabić tylko atak Dongranga.\n- Gdy Grzesznik obniży jej HP do 1, leczy się, a ta jednostka zyskuje Pusty Zaszczyt\n- Gdy Dongrang ją zabije, leczy się i w następnej turze się wzmacnia
396. [[podstawowe] Pasywka wroga [805603] — nazwa] 공허한 영예
   źródło: Passives_Abnormality.json :: dataList[id=805603].name
   limit: do 40 znaków
   EN: Empty Honor
   PL: Pusty Zaszczyt
397. [[podstawowe] Pasywka wroga [805603] — opis] 이 유닛에 공허한 영예 가 있을 때 아래의 효과가 적용된다.\n- 동랑의 공격으로만 처치 가능.\n- 동랑이 처치하면, 동랑이 체력을 잃은 뒤 공허함 1을 얻고 다음 턴에 약화됨
   źródło: Passives_Abnormality.json :: dataList[id=805603].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While this unit has Empty Honor, the following effects apply:\n- Can only be defeated with Dongrang's attacks.\n- If Dongrang defeats this unit, Dongrang loses HP, gains 1 Emptiness, and is weakened next turn
   PL: Gdy ta jednostka ma Pusty Zaszczyt:\n- Może ją zabić tylko atak Dongranga.\n- Gdy Dongrang ją zabije, traci HP, zyskuje Pustkę 1 i w następnej turze słabnie
398. [[podstawowe] Pasywka wroga [805701] — nazwa] 맺힌 결실
   źródło: Passives_Abnormality.json :: dataList[id=805701].name
   limit: do 40 znaków
   EN: Borne Fruition
   PL: Zawiązany Owoc
399. [[podstawowe] Pasywka wroga [805701] — opis] 이 유닛을 처치한 대상은 체력을 최대 체력의 5%만큼 회복하고, 다음 턴에 신속 1, 공격 위력 증가 1을 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805701].desc
   limit: do 140 znaków
   EN: The unit that defeated this unit heals by 5% of Max HP, and gains 1 Haste and 1 Attack Power Up next turn
   PL: Kto zniszczy tę jednostkę, odzyskuje 5% maks. HP i w następnej turze zyskuje Przyspieszenie 1 i Wzrost Mocy Ataku 1
400. [[podstawowe] Pasywka wroga [805001] — nazwa] 이상을 항하여
   źródło: Passives_Abnormality.json :: dataList[id=805001].name
   limit: do 40 znaków
   EN: Toward the Ideal
   PL: Ku Ideałowi
401. [[podstawowe] Pasywka wroga [805001] — opis] 현재 체력이 최대 체력의 85%, 50%가 될 때마다 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805001].desc
   limit: do 150 znaków
   EN: When the HP is brought to 85% and 50% of Max HP, respectively, spawns 2 Trees of Desires and changes behavior.
   PL: Przy 85% i 50% maks. HP tworzy 2 Drzewa Pragnień i zmienia układ umiejętności
402. [[podstawowe] Pasywka wroga [806001] — nazwa] 빛나는 욕망
   źródło: Passives_Abnormality.json :: dataList[id=806001].name
   limit: do 40 znaków
   EN: Radiant Desire
   PL: Lśniące Pragnienie
403. [[podstawowe] Pasywka wroga [806001] — opis] 이 유닛이 살아있으면 동랑이 턴 시작 시 피해량 증가, 보호 1을 얻음
   źródło: Passives_Abnormality.json :: dataList[id=806001].desc
   limit: do 130 znaków
   EN: While this unit is present, Dongrang gains 1 Damage Up and 1 Protection at the start of each turn.
   PL: Dopóki ta jednostka żyje, Dongrang na początku tury zyskuje Wzrost Obrażeń i Ochronę 1
404. [[podstawowe] Pasywka wroga [805004] — nazwa] 등돌림의 대가
   źródło: Passives_Abnormality.json :: dataList[id=805004].name
   limit: do 40 znaków
   EN: Price of Neglect
   PL: Cena Odwrócenia się
405. [[podstawowe] Pasywka wroga [805004] — opis] 수확의 시간 스킬의 합 패배 시 정신력 -5
   źródło: Passives_Abnormality.json :: dataList[id=805004].desc
   limit: do 120 znaków
   EN: If 'Time of Harvest' loses in a clash, lose 5 SP
   PL: Po przegranym starciu umiejętności ‘Czas Żniw’ Poczytalność -5
406. [[podstawowe] Pasywka wroga [805005] — nazwa] 비릿한 웃음
   źródło: Passives_Abnormality.json :: dataList[id=805005].name
   limit: do 40 znaków
   EN: Bitter Smile
   PL: Gorzki Uśmiech
407. [[podstawowe] Pasywka wroga [805005] — opis] 패닉 상태가 되면, 다음 턴 시작 시 보호 2를 얻고 정신력이 0으로 돌아옴
   źródło: Passives_Abnormality.json :: dataList[id=805005].desc
   limit: do 120 znaków
   EN: When in panic, gain 2 Protection and reset SP to 0 at the start of the next turn.
   PL: W stanie Paniki na początku następnej tury zyskuje Ochronę 2, a Poczytalność wraca do 0
408. [[podstawowe] Pasywka wroga [805006] — nazwa] 비효율적인 판단
   źródło: Passives_Abnormality.json :: dataList[id=805006].name
   limit: do 40 znaków
   EN: Inefficient Judgement
   PL: Nieefektywny Osąd
409. [[podstawowe] Pasywka wroga [805006] — opis] 흐트러짐 상태에서 돌아올 때 공격 위력 증가 1을 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805006].desc
   limit: do 120 znaków
   EN: When recovering from stagger, gain 1 Attack Power Up.
   PL: Po wyjściu z przełamania zyskuje Wzrost Mocy Ataku 1
410. [[podstawowe] Pasywka wroga [805007] — nazwa] 체력 소모
   źródło: Passives_Abnormality.json :: dataList[id=805007].name
   limit: do 40 znaków
   EN: Exhausting Endeavor
   PL: Wyczerpanie Sił
411. [[podstawowe] Pasywka wroga [805007] — opis] 양분이 되어주세요 스킬을 3번 사용하면 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality.json :: dataList[id=805007].desc
   limit: do 120 znaków
   EN: After using the skill Please Be My Nutrient 3 times, become staggered next turn.
   PL: Po 3 użyciach ‘Proszę, zostań moją pożywką’ w następnej turze wpada w przełamanie
412. [[podstawowe] Pasywka wroga [805002] — nazwa] 이상을 항하여
   źródło: Passives_Abnormality.json :: dataList[id=805002].name
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [[podstawowe] Pasywka wroga [805002] — opis] 현재 체력이 최대 체력의 85%가 되면 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805002].desc
   limit: do 120 znaków
   EN: When the HP is brought to 85% of Max HP, spawns 2 Trees of Desires and changes behavior.
   PL: Przy 85% maks. HP tworzy 2 Drzewa Pragnień i zmienia układ umiejętności
414. [[podstawowe] Pasywka wroga [805003] — nazwa] 이상을 항하여
   źródło: Passives_Abnormality.json :: dataList[id=805003].name
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [[podstawowe] Pasywka wroga [805003] — opis] 현재 체력이 최대 체력의 50%가 되면 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805003].desc
   limit: do 120 znaków
   EN: When the HP is brought to 50% of Max HP, spawns 2 Trees of Desires and changes behavior.
   PL: Przy 50% maks. HP tworzy 2 Drzewa Pragnień i zmienia układ umiejętności
416. [[podstawowe] Pasywka wroga [805801] — nazwa] 미끼 요정
   źródło: Passives_Abnormality.json :: dataList[id=805801].name
   limit: do 40 znaków
   EN: Fairy Lure
   PL: Wróżkowa Przynęta
417. [[podstawowe] Pasywka wroga [805801] — opis] 요정 공격 시, 해당 부위 체력만 감소함.
   źródło: Passives_Abnormality.json :: dataList[id=805801].desc
   limit: do 120 znaków
   EN: When the fairy is attacked, only that part loses HP.
   PL: Atak w Wróżkę zmniejsza tylko HP tej części.
418. [[podstawowe] Pasywka wroga [805802] — nazwa] 드러난 밑동
   źródło: Passives_Abnormality.json :: dataList[id=805802].name
   limit: do 40 znaków
   EN: Exposed Base
   PL: Odsłonięta Podstawa
419. [[podstawowe] Pasywka wroga [805802] — opis] 요정 부위 파괴 시, 다음 턴에 뿌리 공격 가능 상태가 됨.\n모든 부위에 다음 턴에 공격 위력 증가 1, 속박 2, 취약 3을 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=805802].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the fairy part is broken, the roots can be attacked next turn.\nAll parts gain 1 Attack Power Up, 2 Bind, and 3 Fragile next turn.
   PL: Po zniszczeniu Wróżki w następnej turze można atakować Korzenie.\nWszystkie części zyskują na następną turę Wzrost Mocy Ataku 1, Spętanie 2 i Podatność 3.
420. [[podstawowe] Pasywka wroga [805803] — nazwa] 여분의 미끼
   źródło: Passives_Abnormality.json :: dataList[id=805803].name
   limit: do 40 znaków
   EN: Spare Lure
   PL: Zapasowa Przynęta
421. [[podstawowe] Pasywka wroga [805803] — opis] 뿌리가 드러난 다음 턴에 요정 다시 생성. (최대 1번)\n뿌리가 3번 드러나거나 파괴된다면 광폭화 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=805803].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The fairy regenerates the turn after the roots are exposed. (One time only)\nAfter the roots are exposed 3 times or destroyed, the unit is enraged.
   PL: W turze po odsłonięciu Korzeni Wróżka powstaje na nowo. (maks. 1 raz)\nPo 3-krotnym odsłonięciu lub zniszczeniu Korzeni wpada w Rozjuszenie.
422. [[podstawowe] Pasywka wroga [805804] — nazwa] 발견되는 취약점
   źródło: Passives_Abnormality.json :: dataList[id=805804].name
   limit: do 40 znaków
   EN: Discovered Weakness
   PL: Odkryty Słaby Punkt
423. [[podstawowe] Pasywka wroga [805804] — opis] 요정이 진동을 가지고 있다면, 위력만큼 턴 종료 시 요정이 피해를 입음 (최대 20)
   źródło: Passives_Abnormality.json :: dataList[id=805804].desc
   limit: do 120 znaków
   EN: If the fairy has Tremor, it takes damage by its Potency at the end of the turn. (Max 20)
   PL: Jeśli Wróżka ma Drżenie, na koniec tury otrzymuje obrażenia równe jego mocy (maks. 20)
424. [[podstawowe] Pasywka wroga [805805] — nazwa] 이어지는 취약점
   źródło: Passives_Abnormality.json :: dataList[id=805805].name
   limit: do 40 znaków
   EN: Connected Weakness
   PL: Powiązany Słaby Punkt
425. [[podstawowe] Pasywka wroga [805805] — opis] 부위에 화상을 가지고 있다면 위력만큼 받는 피해량 증가 (최대 +15%)
   źródło: Passives_Abnormality.json :: dataList[id=805805].desc
   limit: do 120 znaków
   EN: If the part has Burn, it takes more damage based on its Potency. (Max +15%)
   PL: Część z Oparzeniem otrzymuje obrażenia zwiększone o jego moc w procentach (maks. +15%)
426. [[podstawowe] Pasywka wroga [805901] — nazwa] 만들어진 휴식
   źródło: Passives_Abnormality.json :: dataList[id=805901].name
   limit: do 40 znaków
   EN: Manufactured Respite
   PL: Wymuszony Odpoczynek
427. [[podstawowe] Pasywka wroga [805901] — opis] 거대 클로버가 살아있다면, 턴 종료 시 자신의 체력 30 회복
   źródło: Passives_Abnormality.json :: dataList[id=805901].desc
   limit: do 120 znaków
   EN: If the giant clover is present, this unit heals 30 HP at the end of the turn.
   PL: Jeśli Wielka Koniczyna żyje, na koniec tury odzyskuje 30 pkt HP
428. [[podstawowe] Pasywka wroga [805902] — nazwa] 잃어버린 수단
   źródło: Passives_Abnormality.json :: dataList[id=805902].name
   limit: do 40 znaków
   EN: Lost Means
   PL: Utracone Narzędzie
429. [[podstawowe] Pasywka wroga [805902] — opis] 팔 부위 파괴 시, 매 턴마다 공격 위력 감소 2 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805902].desc
   limit: do 120 znaków
   EN: When the arm is broken, the unit gains 2 Attack Power Down every turn.
   PL: Po zniszczeniu ramienia co turę zyskuje Spadek Mocy Ataku 2
430. [[podstawowe] Pasywka wroga [805903] — nazwa] 훼손된 그늘
   źródło: Passives_Abnormality.json :: dataList[id=805903].name
   limit: do 40 znaków
   EN: Damaged Shade
   PL: Zniszczony Cień
431. [[podstawowe] Pasywka wroga [805903] — opis] 머리 부위 파괴 시, 매 턴마다 방어 레벨 감소 4, 취약 1 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805903].desc
   limit: do 120 znaków
   EN: When the head is broken, the unit gains 4 Defense Level Down and 1 Fragile every turn.
   PL: Po zniszczeniu głowy co turę zyskuje Spadek Poziomu Obrony 4 i Podatność 1
432. [[podstawowe] Pasywka wroga [806201] — nazwa] 오염시키는 잎사귀
   źródło: Passives_Abnormality.json :: dataList[id=806201].name
   limit: do 40 znaków
   EN: Contaminating Leaf
   PL: Skażający Liść
433. [[podstawowe] Pasywka wroga [806201] — opis] 매 턴 시작시 키다리 요정에게 회복량 증가 1, 공격 위력 1 증가를 부여함.
   źródło: Passives_Abnormality.json :: dataList[id=806201].desc
   limit: do 120 znaków
   EN: At the start of the turn, give 1 HP Healing Boost and 1 Attack Power Up to Fairy-Long-Legs.
   PL: Na początku każdej tury nakłada na Wróżkę-Długonóżkę wzrost leczenia 1 i Wzrost Mocy Ataku 1.
434. [[podstawowe] Pasywka wroga [80620101] — nazwa] 오염시키는 잎사귀
   źródło: Passives_Abnormality.json :: dataList[id=80620101].name
   (powtórzenie elementu 432 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [[podstawowe] Pasywka wroga [80620101] — opis] 매 턴 시작시 키다리 요정에게 회복량 증가 1, 공격 위력 1 증가를 부여함.
   źródło: Passives_Abnormality.json :: dataList[id=80620101].desc
   (powtórzenie elementu 433 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [[podstawowe] Pasywka wroga [826301] — nazwa] 잠깐의 배부름
   źródło: Passives_Abnormality.json :: dataList[id=826301].name
   limit: do 40 znaków
   EN: Momentary Satiation
   PL: Chwilowa Sytość
437. [[podstawowe] Pasywka wroga [826301] — opis] 턴 종료 시 [PreparedMeat]가 부여된 아군의 체력이 1이면, 해당 캐릭터를 처치하고 다음 턴에 모든 부위가 [Vulnerable] 5, [Reduction], [Disarming] 5를 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=826301].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [PreparedMeat], [Vulnerable], [Reduction], [Disarming]
   znaczenie tagów: [PreparedMeat] = 준비된 고기 / Prepared Meat; [Vulnerable] = 취약 / Fragile; [Reduction] = 공격 위력 감소 / Attack Power Down; [Disarming] = 수비 위력 감소 / Defense Power Down
   EN: Turn End: If the ally with [PreparedMeat] is at 1 HP, kill the ally; then, all Parts gain 5 [Vulnerable], [Reduction], and [Disarming].
   PL: Jeśli na koniec tury sojusznik z efektem [PreparedMeat] ma 1 pkt HP, zabija go, a w następnej turze wszystkie części zyskują: [Vulnerable] 5, [Reduction], [Disarming] 5.
438. [[podstawowe] Pasywka wroga [826302] — nazwa] 광포한 굶주림
   źródło: Passives_Abnormality.json :: dataList[id=826302].name
   limit: do 40 znaków
   EN: Ravening Hunger
   PL: Dziki Głód
439. [[podstawowe] Pasywka wroga [826302] — opis] 턴 시작 시 체력이 25% 이하일 때 아군이 살아있으면, 모든 아군 처치.\n최대 체력의 (처치한 아군 수 x 5)% 만큼 본체의 체력 회복.\n아군이 없는 상태이면, 턴 종료 시 다음 턴에 [Enhancement] 20 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=826302].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn Start: If there are surviving allies at 25%- HP, kill all allies.\nHeal (# of allies killed x 5)% of max Core HP.\nTurn End: If there are no surviving allies, gain 20 [Enhancement] next turn.
   PL: Jeśli na początku tury HP to 25% lub mniej, a żyją sojusznicy, zabija ich wszystkich.\nOdzyskuje (zabici x 5)% maks. HP Korpusu.\nBez sojuszników na koniec tury zyskuje na następną turę: [Enhancement] 20.
440. [[podstawowe] Pasywka wroga [826303] — nazwa] 찢겨진 팔
   źródło: Passives_Abnormality.json :: dataList[id=826303].name
   limit: do 40 znaków
   EN: Torn Arm
   PL: Rozdarte Ramię
441. [[podstawowe] Pasywka wroga [826303] — opis] 팔 부위가 파괴되면, 매 턴 시작 시 몸통 부위가 출혈 5 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=826303].desc
   limit: do 120 znaków
   EN: When an Arm is broken, the Body gains 5 Bleed at every Turn Start.
   PL: Po zniszczeniu ramienia na początku każdej tury Tułów zyskuje Krwawienie 5.
442. [[podstawowe] Pasywka wroga [826304] — nazwa] 식사 접대
   źródło: Passives_Abnormality.json :: dataList[id=826304].name
   limit: do 40 znaków
   EN: Invitation to a Meal
   PL: Zaproszenie na Posiłek
443. [[podstawowe] Pasywka wroga [826304] — opis] 턴 종료 시 모든 수감자의 정신력 10 회복, 모든 속성의 EGO 자원 +1
   źródło: Passives_Abnormality.json :: dataList[id=826304].desc
   limit: do 120 znaków
   EN: Turn End: All Sinners heal 10 SP, and gain +1 E.G.O resource for all Affinities
   PL: Na koniec tury wszyscy Grzesznicy odzyskują 10 pkt Poczytalności, a zasoby E.G.O wszystkich typów +1
444. [[podstawowe] Pasywka wroga [826501] — nazwa] 텅 빈 배
   źródło: Passives_Abnormality.json :: dataList[id=826501].name
   limit: do 40 znaków
   EN: Empty Belly
   PL: Pusty Brzuch
445. [[podstawowe] Pasywka wroga [826501] — opis] 턴 종료 시 [PreparedMeat]가 부여된 아군이 흐트러짐 상태면, 해당 캐릭터를 처치함.
   źródło: Passives_Abnormality.json :: dataList[id=826501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PreparedMeat]
   znaczenie tagów: [PreparedMeat] = 준비된 고기 / Prepared Meat
   EN: Turn End: If the ally with [PreparedMeat] is Staggered, kill the ally.
   PL: Jeśli na koniec tury sojusznik z efektem [PreparedMeat] jest przełamany, zabija go.
446. [[podstawowe] Pasywka wroga [826502] — nazwa] 채워지지 않는 허기
   źródło: Passives_Abnormality.json :: dataList[id=826502].name
   limit: do 40 znaków
   EN: Bottomless Hunger
   PL: Nienasycony Głód
447. [[podstawowe] Pasywka wroga [826502] — opis] 아군 처치 시 본체의 체력 20 회복, 다음 턴에 [Vulnerable] 1 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=826502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: After defeating an ally, heal 20 Core HP; then, gain 1 [Vulnerable] next turn.
   PL: Po zabiciu sojusznika odzyskuje 20 pkt HP Korpusu i zyskuje na następną turę: [Vulnerable] 1.
448. [[podstawowe] Pasywka wroga [826503] — nazwa] 굶주림
   źródło: Passives_Abnormality.json :: dataList[id=826503].name
   limit: do 40 znaków
   EN: Hunger
   PL: Głód
449. [[podstawowe] Pasywka wroga [826503] — opis] 턴 종료 시 준비된 고기가 부여된 아군을 처치하지 못했으면 [Hunger] 1 증가. 체력이 75% 미만이면, 2 증가, 체력이 50% 미만이면, 3 증가.\n턴 시작 시 [PreparedMeat]가 부여된 아군을 처치했으면, [Hunger] 1 감소.
   źródło: Passives_Abnormality.json :: dataList[id=826503].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Hunger], [PreparedMeat]
   znaczenie tagów: [Hunger] = 굶주림 / Hunger; [PreparedMeat] = 준비된 고기 / Prepared Meat
   EN: Turn End: If this unit failed to defeat an ally with Prepared Meat, gain 1 [Hunger]. At 75%- HP, gain 2. At 50%- HP, gain 3.\nTurn Start: If this unit defeated an ally with Prepared Meat, lose 1 [Hunger].
   PL: Jeśli na koniec tury nie zabije sojusznika z Przygotowanym Mięsem: [Hunger] +1. Przy HP poniżej 75%: +2, poniżej 50%: +3.\nJeśli na początku tury sojusznik z efektem [PreparedMeat] został zabity: [Hunger] -1.
450. [[podstawowe] Pasywka wroga [826504] — nazwa] 잠깐의 배부름
   źródło: Passives_Abnormality.json :: dataList[id=826504].name
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [[podstawowe] Pasywka wroga [826504] — opis] 턴 종료 시 [Hunger]이 0이면, 다음 턴에 [AttackDown], [DefenseDown]를 (이번 턴에 처치한 아군 수 x 3)만큼 얻음.
   źródło: Passives_Abnormality.json :: dataList[id=826504].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Hunger], [AttackDown], [DefenseDown]
   znaczenie tagów: [Hunger] = 굶주림 / Hunger; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn End: At 0 [Hunger], gain (allies defeated this turn x 3) [AttackDown] and [DefenseDown].
   PL: Jeśli na koniec tury [Hunger] to 0, zyskuje na następną turę: [AttackDown], [DefenseDown] (zabici w tej turze sojusznicy x 3).
452. [[podstawowe] Pasywka wroga [826505] — nazwa] 광포한 굶주림
   źródło: Passives_Abnormality.json :: dataList[id=826505].name
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
453. [[podstawowe] Pasywka wroga [826505] — opis] 턴 종료 시 [Hunger]이 4이면, 다음 턴에 강한 스킬 패턴으로 변경됨.
   źródło: Passives_Abnormality.json :: dataList[id=826505].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Hunger]
   znaczenie tagów: [Hunger] = 굶주림 / Hunger
   EN: Turn End: At 4 [Hunger], gain a stronger pattern.
   PL: Jeśli na koniec tury [Hunger] wynosi 4, w następnej turze przechodzi na silny układ umiejętności.
454. [[podstawowe] Pasywka wroga [811801] — nazwa] 돌아오는 과거
   źródło: Passives_Abnormality.json :: dataList[id=811801].name
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [[podstawowe] Pasywka wroga [811801] — opis] [AccumulatedPastMirror]가 50 이상이면, 본체 체력이 80% 이하일 때 턴 종료 시 [AccumulatedPastMirror]를 소모하여 본체 체력을 200 회복함.
   źródło: Passives_Abnormality.json :: dataList[id=811801].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [AccumulatedPastMirror]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past
   EN: If at 50+ [AccumulatedPastMirror], and if Core's HP is less than or equal to 80%, Core gains 200 HP by spending 50 [AccumulatedPastMirror] at Turn End
   PL: Jeśli [AccumulatedPastMirror] wynosi co najmniej 50, na koniec tury przy HP Korpusu 80% lub mniej zużywa [AccumulatedPastMirror], by odzyskać 200 pkt HP Korpusu.
456. [[podstawowe] Pasywka wroga [811802] — nazwa] 소실된 과거
   źródło: Passives_Abnormality.json :: dataList[id=811802].name
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [[podstawowe] Pasywka wroga [811802] — opis] 몸통 부위 파괴 시, 축적된 과거 전부 소모.\n몸통 부위 파괴 시, 다음 턴부터 이번 전투동안 몸통 부위가 모든 속성과 공격 유형에 대하여 내성(0.5)이 됨.
   źródło: Passives_Abnormality.json :: dataList[id=811802].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the body is broken, spend all Accumulated Past.\nWhen the body is broken, all Attack Types and Affinities become ineffective(0.5) against the body starting next turn until the end of this encounter.
   PL: Po zniszczeniu Tułowia zużywa całą Nagromadzoną Przeszłość.\nPo zniszczeniu Tułowia od następnej tury do końca walki ma on odporność (0,5) na wszystkie typy.
458. [[podstawowe] Pasywka wroga [811808] — nazwa] 메트로놈
   źródło: Passives_Abnormality.json :: dataList[id=811808].name
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [[podstawowe] Pasywka wroga [811808] — opis] [AccumulatedPastMirror]가 홀수이면 [Vulnerable]과 [AttackDmgUp]를 3 얻음\n짝수이면, [Protection]와 [AttackDmgDown]를 3 얻음
   źródło: Passives_Abnormality.json :: dataList[id=811808].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [[podstawowe] Pasywka wroga [826401] — nazwa] 보살핌
   źródło: Passives_Abnormality.json :: dataList[id=826401].name
   limit: do 40 znaków
   EN: Care
   PL: Opieka
461. [[podstawowe] Pasywka wroga [826401] — opis] 턴 시작 시 최대 체력의 15%만큼 체력 회복
   źródło: Passives_Abnormality.json :: dataList[id=826401].desc
   limit: do 120 znaków
   EN: Turn Start: Heal 15% of max HP
   PL: Na początku tury odzyskuje 15% maks. HP
462. [[podstawowe] Pasywka wroga [826402] — nazwa] 신선도 유지
   źródło: Passives_Abnormality.json :: dataList[id=826402].name
   limit: do 40 znaków
   EN: Keep It Fresh
   PL: Świeżość Przede Wszystkim
463. [[podstawowe] Pasywka wroga [826402] — opis] 체력이 1 미만으로 감소하지 않음
   źródło: Passives_Abnormality.json :: dataList[id=826402].desc
   limit: do 120 znaków
   EN: HP does not drop below 1
   PL: HP nie spada poniżej 1
464. [[podstawowe] Pasywka wroga [124501] — nazwa] 여왕 호위
   źródło: Passives_Abnormality.json :: dataList[id=124501].name
   limit: do 40 znaków
   EN: The Queen's Defenders
   PL: Straż Królowej
465. [[podstawowe] Pasywka wroga [124501] — opis] 자신이 공격을 받을 때 스킬 피해의 70% 만큼 받지 않고 스킬당 랜덤 아군 한명을 지정하여 아군에게 해당 수치만큼 피해를 입힘\n([PreparedMeat]가 있는 아군 우선 적용, 아군이 없을 때 발동하지 않음, 이 피해로 아군이 사망하지 않음)
   źródło: Passives_Abnormality.json :: dataList[id=124501].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [PreparedMeat]
   znaczenie tagów: [PreparedMeat] = 준비된 고기 / Prepared Meat
   EN: When this unit gets attacked, take -70% Skill damage, and transfer that Skill's damage to a random ally.\n(Prioritizes allies with [PreparedMeat]; does not activate if there are no allies; this damage does not kill the affected allies)
   PL: Przy przyjęciu ataku nie otrzymuje 70% obrażeń umiejętności; zamiast tego przyjmuje je 1 losowy sojusznik na umiejętność\n(najpierw sojusznicy z efektem [PreparedMeat]; bez sojuszników nie działa; obrażenia te nie zabijają)

## [podstawowe] Pasywka wroga: Passives_Abnormality91-4
- plik gry: `Passives_Abnormality91-4.json`

466. [[podstawowe] Pasywka wroga [806301] — nazwa] 흉포한 산성 갑각
   źródło: Passives_Abnormality91-4.json :: dataList[id=806301].name
   limit: do 40 znaków
   EN: Ferocious Acidic Crust
   PL: Dziki Kwasowy Pancerz
467. [[podstawowe] Pasywka wroga [806301] — opis] 머리 부위 파괴 시 부위 스킬 최종 위력 -2
   źródło: Passives_Abnormality91-4.json :: dataList[id=806301].desc
   limit: do 120 znaków
   EN: When the head is broken, the part has -2 Skill Final Power
   PL: Po zniszczeniu głowy moc końcowa umiejętności tej części -2
468. [[podstawowe] Pasywka wroga [806302] — nazwa] 탈취한 파열성 소라
   źródło: Passives_Abnormality91-4.json :: dataList[id=806302].name
   limit: do 40 znaków
   EN: Stolen Rupturing Shell
   PL: Skradziona Rozrywająca Muszla
469. [[podstawowe] Pasywka wroga [806302] — opis] 소라 부위 파괴 시 부위 스킬의 최종 위력 -2
   źródło: Passives_Abnormality91-4.json :: dataList[id=806302].desc
   limit: do 120 znaków
   EN: When the shell is broken, the part has -2 Skill Final Power
   PL: Po zniszczeniu muszli moc końcowa umiejętności tej części -2
470. [[podstawowe] Pasywka wroga [806303] — nazwa] 긴급 영양 보급
   źródło: Passives_Abnormality91-4.json :: dataList[id=806303].name
   limit: do 40 znaków
   EN: Emergency Nutrient Supply
   PL: Awaryjne Uzupełnienie Składników
471. [[podstawowe] Pasywka wroga [806303] — opis] 자신의 공격으로 아군 처치 시 체력을 최대 체력의 5%만큼 회복\n턴 종료 시, 이 효과로 체력을 최대 체력의 15%만큼 회복한 경우, 다음 턴에 소라 부위 재생.
   źródło: Passives_Abnormality91-4.json :: dataList[id=806303].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After this unit defeats its ally, heal by 5% of Max HP.\nAt the end of the turn, if this unit has healed 15% of Max HP with the above effect, restore the shell.
   PL: Po zabiciu sojusznika własnym atakiem odzyskuje 5% maks. HP\nJeśli na koniec tury odzyskał tak 15% maks. HP, w następnej turze odtwarza muszlę.
472. [[podstawowe] Pasywka wroga [806304] — nazwa] 게판
   źródło: Passives_Abnormality91-4.json :: dataList[id=806304].name
   limit: do 40 znaków
   EN: A Crab-eat-crab World
   PL: Krab Krabowi Wilkiem
473. [[podstawowe] Pasywka wroga [806304] — opis] 자신이 체력이 70% 미만이면, 마구 마구 찍기, 세게! 찍기, 게거품 스킬이 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Abnormality91-4.json :: dataList[id=806304].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At less than 70% HP, Brutal Pummelling, Powerful! Pummel, and Foaming skills target another ally with the least current HP.\nWhen attacking an ally, heals HP by the damage dealt.\nWhen defeating an ally, heals HP by double the damage dealt.
   PL: Przy HP poniżej 70% ‘Bezładne Walenie’, ‘Mocno! Walnąć’ i ‘Piana z Pyska’ celują w sojusznika o najniższym HP (poza sobą)\nPo ataku na sojusznika odzyskuje HP równe obrażeniom.\nPo zabiciu sojusznika odzyskuje HP równe 2x obrażeń.
474. [[podstawowe] Pasywka wroga [806305] — nazwa] 거대한 위용
   źródło: Passives_Abnormality91-4.json :: dataList[id=806305].name
   limit: do 40 znaków
   EN: Looming Presence
   PL: Przytłaczająca Postura
475. [[podstawowe] Pasywka wroga [806305] — opis] 턴 시작 시 모든 적의 정신력 -10
   źródło: Passives_Abnormality91-4.json :: dataList[id=806305].desc
   limit: do 120 znaków
   EN: Turn Start: All enemies lose 10 SP
   PL: Na początku tury Poczytalność wszystkich wrogów -10

## [podstawowe] Pasywka wroga: Passives_Enemy-mr7-extreme
- plik gry: `Passives_Enemy-mr7-extreme.json`

476. [[podstawowe] Pasywka wroga [7104701] — nazwa] HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7104701].name
   limit: do 40 znaków
   EN: HP Bullets
   PL: Pociski HP
477. [[podstawowe] Pasywka wroga [7104701] — opis] 턴 시작 시 체력 3% 회복\n체력이 50% 미만이면 체력 5% 추가 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7104701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: heal 3% HP\nAt less than 50% HP, heal 5% additional HP
   PL: Na początku tury odzyskuje 3% HP\nPrzy HP poniżej 50% odzyskuje dodatkowo 5% HP
478. [[podstawowe] Pasywka wroga [7105001] — nazwa] 과부하 HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105001].name
   limit: do 40 znaków
   EN: Overloaded HP Bullet
   PL: Przeciążony Pocisk HP
479. [[podstawowe] Pasywka wroga [7105001] — opis] 턴 시작 시, [AttackDmgUp] 2, [Vulnerable] 2 얻음.
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: Gain 2 [AttackDmgUp] and 2 [Vulnerable].
   PL: Na początku tury zyskuje: [AttackDmgUp] 2, [Vulnerable] 2.
480. [[podstawowe] Pasywka wroga [7105002] — nazwa] HP 앰플 주입
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105002].name
   limit: do 40 znaków
   EN: HP Ampule Injection
   PL: Wstrzyknięcie Ampułki HP
481. [[podstawowe] Pasywka wroga [7105002] — opis] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회)
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105002].desc
   limit: do 120 znaków
   EN: Turn Start: if this unit's HP is not at full, heal 25% HP (3 times max)
   PL: Na początku tury, jeśli ma ubytek HP, odzyskuje 25% maks. HP (maks. 3 razy)
482. [[podstawowe] Pasywka wroga [7105101] — nazwa] HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105101].name
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [[podstawowe] Pasywka wroga [7105101] — opis] 턴 시작 시 체력 3% 회복\n체력이 50% 미만이면 체력 5% 추가 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105101].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [[podstawowe] Pasywka wroga [7105102] — nazwa] 탱고 양념장
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105102].name
   limit: do 40 znaków
   EN: Tango Marinade
   PL: Marynata Tango
485. [[podstawowe] Pasywka wroga [7105102] — opis] 대상보다 체력이 높다면, 합 위력 (대상과의 체력 차이 / 50) 만큼 추가 (최대 3)\n합 위력 증가[TabExplain] 효과를 받았으면, 공격 종료 후 [Vulnerable] 1 얻음
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105102].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: If this unit has more HP than the target, gain Clash Power +(HP difference / 50) (max 3)\nIf this unit gained Clash Power from the above effect, gain 1 [Vulnerable] after Attack End
   PL: Gdy ma więcej HP niż cel: siła starcia + (różnica HP / 50) (maks. 3)\nPo efekcie wzrostu siły starcia[TabExplain] po ataku zyskuje: [Vulnerable] 1
486. [[podstawowe] Pasywka wroga [7105501] — nazwa] HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105501].name
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [[podstawowe] Pasywka wroga [7105501] — opis] 턴 시작 시 체력 3% 회복\n체력이 50% 미만이면 체력 5% 추가 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105501].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [[podstawowe] Pasywka wroga [7105502] — nazwa] 흘러오는 우울
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105502].name
   limit: do 40 znaków
   EN: Floods of Sorrow
   PL: Napływ Przygnębienia
489. [[podstawowe] Pasywka wroga [7105502] — opis] 뒷면 적중 시 [Sinking] 3 부여
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: On Tails Hit, inflict 3 [Sinking]
   PL: Przy trafieniu reszką nakłada: [Sinking] 3
490. [[podstawowe] Pasywka wroga [7105503] — nazwa] 넘쳐흐르는 슬픔
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105503].name
   limit: do 40 znaków
   EN: Overflowing Sorrow
   PL: Przelewający się Smutek
491. [[podstawowe] Pasywka wroga [7105503] — opis] 턴 종료 시, 자신의 정신력 5 감소
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105503].desc
   limit: do 120 znaków
   EN: Turn End: Lose 5 SP
   PL: Na koniec tury własna Poczytalność -5
492. [[podstawowe] Pasywka wroga [7105701] — nazwa] 회복 앰플 주입
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105701].name
   limit: do 40 znaków
   EN: Healing Ampule Injection
   PL: Wstrzyknięcie Ampułki Regenerującej
493. [[podstawowe] Pasywka wroga [7105701] — opis] 턴 시작 시 체력 5% 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105701].desc
   limit: do 120 znaków
   EN: Turn Start: Heal 5% HP.
   PL: Na początku tury odzyskuje 5% HP
494. [[podstawowe] Pasywka wroga [7105801] — nazwa] 과부하 HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105801].name
   (powtórzenie elementu 478 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [[podstawowe] Pasywka wroga [7105801] — opis] 턴 시작시, [AttackDmgUp]2, [Vulnerable] 2 얻음
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: Gain 2 [AttackDmgUp] and 2 [Vulnerable]
   PL: Na początku tury zyskuje: [AttackDmgUp] 2, [Vulnerable] 2
496. [[podstawowe] Pasywka wroga [7105802] — nazwa] 긴급 앰플 투약
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105802].name
   limit: do 50 znaków
   EN: Emergency Ampule Administration
   PL: Awaryjne Podanie Ampułki
497. [[podstawowe] Pasywka wroga [7105802] — opis] 체력이 25% 미만이면 전체 체력의 40%까지 회복 (최대 1회)
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105802].desc
   limit: do 120 znaków
   EN: At less than 25% HP, heal up to 40% of max HP (1 time max)
   PL: Przy HP poniżej 25% odzyskuje HP do poziomu 40% maks. HP (maks. 1 raz)

## [podstawowe] Pasywka wroga: Passives_Enemy
- plik gry: `Passives_Enemy.json`

498. [[podstawowe] Pasywka wroga [90001] — nazwa] 벌레 육체
   źródło: Passives_Enemy.json :: dataList[id=90001].name
   limit: do 40 znaków
   EN: Verminous Body
   PL: Robacze Ciało
499. [[podstawowe] Pasywka wroga [90001] — opis] 턴 종료 시 체력 5 회복
   źródło: Passives_Enemy.json :: dataList[id=90001].desc
   limit: do 120 znaków
   EN: At the end of the turn, heal 5 HP.
   PL: Na koniec tury odzyskuje 5 pkt HP
500. [[podstawowe] Pasywka wroga [90002] — nazwa] 영양분 보충
   źródło: Passives_Enemy.json :: dataList[id=90002].name
   limit: do 40 znaków
   EN: Nutritive Reinforcements
   PL: Uzupełnienie Składników
501. [[podstawowe] Pasywka wroga [90002] — opis] 적 처치 시 체력 20 회복, 다음 턴에 수비 위력 증가 5를 얻음
   źródło: Passives_Enemy.json :: dataList[id=90002].desc
   limit: do 120 znaków
   EN: After defeating an enemy, heal 20 HP, and gain 5 Defense Power Up next turn.
   PL: Po zabiciu wroga odzyskuje 20 pkt HP i zyskuje na następną turę Wzrost Mocy Obrony 5
502. [[podstawowe] Pasywka wroga [90003] — nazwa] 날카로운 칼
   źródło: Passives_Enemy.json :: dataList[id=90003].name
   limit: do 40 znaków
   EN: Sharp Edge
   PL: Ostry Nóż
503. [[podstawowe] Pasywka wroga [90003] — opis] 공격 적중 시 출혈 1-2 부여\n턴 시작 시 표적이 있는 캐릭터가 있으면, 해당 캐릭터를 공격함
   źródło: Passives_Enemy.json :: dataList[id=90003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On hit, inflict 1-2 Bleed.\nIf a unit is Marked, attack them first.
   PL: Trafienie atakiem nakłada Krwawienie 1-2\nJeśli na początku tury ktoś ma Oznaczenie, atakuje tę postać
504. [[podstawowe] Pasywka wroga [90004] — nazwa] 사기 하락
   źródło: Passives_Enemy.json :: dataList[id=90004].name
   limit: do 40 znaków
   EN: Weak Morale
   PL: Upadek Morale
505. [[podstawowe] Pasywka wroga [90004] — opis] 아군이 사망할 때마다 영구적으로 취약 1을 얻음
   źródło: Passives_Enemy.json :: dataList[id=90004].desc
   limit: do 120 znaków
   EN: Whenever an ally dies, permanently gain 1 Fragile.
   PL: Po każdej śmierci sojusznika zyskuje na stałe Podatność 1
506. [[podstawowe] Pasywka wroga [90005] — nazwa] 응징
   źródło: Passives_Enemy.json :: dataList[id=90005].name
   limit: do 40 znaków
   EN: Retribution
   PL: Odwet
507. [[podstawowe] Pasywka wroga [90005] — opis] 체력이 50% 이하가 되면 다음 턴에 공격 위력 증가 5를 얻음
   źródło: Passives_Enemy.json :: dataList[id=90005].desc
   limit: do 120 znaków
   EN: When HP drops below 50%, gain 5 Attack Power Up next turn.
   PL: Gdy HP spadnie do 50% lub mniej, w następnej turze zyskuje Wzrost Mocy Ataku 5
508. [[podstawowe] Pasywka wroga [90006] — nazwa] 정신 파동
   źródło: Passives_Enemy.json :: dataList[id=90006].name
   limit: do 40 znaków
   EN: Mind Wave
   PL: Fala Mentalna
509. [[podstawowe] Pasywka wroga [90006] — opis] 공격 적중 시 대상의 정신력 -10
   źródło: Passives_Enemy.json :: dataList[id=90006].desc
   limit: do 120 znaków
   EN: On hit, target loses 10 SP.
   PL: Trafienie atakiem: Poczytalność celu -10
510. [[podstawowe] Pasywka wroga [9000101] — nazwa] 부상당한 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000101].name
   limit: do 40 znaków
   EN: Injured Augmentation
   PL: Ranne Wzmocnione Ciało
511. [[podstawowe] Pasywka wroga [9000101] — opis] 체력이 50% 미만일 때 턴 시작 시 체력 1 회복
   źródło: Passives_Enemy.json :: dataList[id=9000101].desc
   limit: do 120 znaków
   EN: At the start of the turn, if at less than 50% HP, heal 1 HP.
   PL: Przy HP poniżej 50% na początku tury odzyskuje 1 pkt HP
512. [[podstawowe] Pasywka wroga [9000102] — nazwa] 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000102].name
   limit: do 40 znaków
   EN: Augmented Body
   PL: Wzmocnione Ciało
513. [[podstawowe] Pasywka wroga [9000102] — opis] 체력이 50% 미만일 때 턴 시작 시 체력 2 회복
   źródło: Passives_Enemy.json :: dataList[id=9000102].desc
   limit: do 120 znaków
   EN: At the start of the turn, if at less than 50% HP, heal 2 HP.
   PL: Przy HP poniżej 50% na początku tury odzyskuje 2 pkt HP
514. [[podstawowe] Pasywka wroga [9000103] — nazwa] 침식된 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000103].name
   limit: do 40 znaków
   EN: Corroded Augmentation
   PL: Skorodowane Wzmocnione Ciało
515. [[podstawowe] Pasywka wroga [9000103] — opis] 체력이 50% 미만일 때 턴 시작 시 체력 4 회복
   źródło: Passives_Enemy.json :: dataList[id=9000103].desc
   limit: do 120 znaków
   EN: At the start of the turn, if at less than 50% HP, heal 4 HP.
   PL: Przy HP poniżej 50% na początku tury odzyskuje 4 pkt HP
516. [[podstawowe] Pasywka wroga [9100301] — nazwa] 큰형님
   źródło: Passives_Enemy.json :: dataList[id=9100301].name
   limit: do 40 znaków
   EN: Big Boss
   PL: Wielki Szef
517. [[podstawowe] Pasywka wroga [9100301] — opis] 이 캐릭터가 사망하면 모든 아군 정신력 -45
   źródło: Passives_Enemy.json :: dataList[id=9100301].desc
   limit: do 120 znaków
   EN: When this unit is defeated, all its allies lose 45 SP.
   PL: Po śmierci tej postaci Poczytalność wszystkich sojuszników -45
518. [[podstawowe] Pasywka wroga [9100302] — nazwa] 아그들아!
   źródło: Passives_Enemy.json :: dataList[id=9100302].name
   limit: do 40 znaków
   EN: Not Me Boys!
   PL: Chłopaki!
519. [[podstawowe] Pasywka wroga [9100302] — opis] 아군이 사망할 때마다 이 캐릭터의 정신력 -15
   źródło: Passives_Enemy.json :: dataList[id=9100302].desc
   limit: do 120 znaków
   EN: This unit loses 15 SP whenever an ally is defeated.
   PL: Po każdej śmierci sojusznika Poczytalność tej postaci -15
520. [[podstawowe] Pasywka wroga [9100401] — nazwa] 파티 타임
   źródło: Passives_Enemy.json :: dataList[id=9100401].name
   limit: do 40 znaków
   EN: Hora de Fiesta
   PL: Czas na Imprezę
521. [[podstawowe] Pasywka wroga [9100401] — opis] 매 턴마다 자신 포함 모든 아군 정신력 10 회복\n자신의 정신력 20 이상이면 턴 시작 시 공격 위력 증가, 수비 위력 증가 1 얻음
   źródło: Passives_Enemy.json :: dataList[id=9100401].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, all allies heal 10 SP.\nAt 20+ SP, gain 1 Attack Power Up and 1 Defense Power Up at turn start.
   PL: Co turę wszyscy sojusznicy (z sobą) odzyskują 10 pkt Poczytalności\nPrzy Poczytalności 20+ na początku tury zyskuje Wzrost Mocy Ataku i Wzrost Mocy Obrony 1
522. [[podstawowe] Pasywka wroga [9100402] — nazwa] 파티 종료
   źródło: Passives_Enemy.json :: dataList[id=9100402].name
   limit: do 40 znaków
   EN: Se Acabó la Fiesta
   PL: Koniec Imprezy
523. [[podstawowe] Pasywka wroga [9100402] — opis] 이 캐릭터가 사망하면 모든 아군 정신력 -45
   źródło: Passives_Enemy.json :: dataList[id=9100402].desc
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [[podstawowe] Pasywka wroga [9002801] — nazwa] HP탄
   źródło: Passives_Enemy.json :: dataList[id=9002801].name
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [[podstawowe] Pasywka wroga [9002801] — opis] 턴 시작 시 체력 15 회복\n체력이 50%미만이면 체력 15 추가 회복
   źródło: Passives_Enemy.json :: dataList[id=9002801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, heal 15 HP.\nAt less than 50% HP, heal 15 additional HP.
   PL: Na początku tury odzyskuje 15 pkt HP\nPrzy HP poniżej 50% odzyskuje dodatkowo 15 pkt HP
526. [[podstawowe] Pasywka wroga [9003201] — nazwa] 고귀한 희생있도다
   źródło: Passives_Enemy.json :: dataList[id=9003201].name
   limit: do 40 znaków
   EN: Noble be Thy Sacrifice
   PL: Szlachetna to Ofiara
527. [[podstawowe] Pasywka wroga [9003201] — opis] 아군이 사망하면 다음 턴 시작 시 공격 위력 증가 1을 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9003201].desc
   limit: do 120 znaków
   EN: When an ally is defeated, gain 1 Attack Power Up next turn.
   PL: Gdy zginie sojusznik, na początku następnej tury zyskuje Wzrost Mocy Ataku 1.
528. [[podstawowe] Pasywka wroga [9003801] — nazwa] 처단의 기쁨
   źródło: Passives_Enemy.json :: dataList[id=9003801].name
   limit: do 40 znaków
   EN: Joy of Execution
   PL: Radość Egzekucji
529. [[podstawowe] Pasywka wroga [9003801] — opis] 적을 처치하면 다음 턴 시작 시 피해량 증가 2를 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9003801].desc
   limit: do 120 znaków
   EN: After defeating an enemy, gain 2 Damage Up next turn.
   PL: Po zabiciu wroga na początku następnej tury zyskuje Wzrost Obrażeń 2.
530. [[podstawowe] Pasywka wroga [9100501] — nazwa] 쥐는 자의 망치
   źródło: Passives_Enemy.json :: dataList[id=9100501].name
   limit: do 40 znaków
   EN: Hammer of the One Who Grips
   PL: Młot Dzierżącego
531. [[podstawowe] Pasywka wroga [9100501] — opis] 이 캐릭터가 살아있는동안 모든 아군이 턴 시작 시 정신력 10 회복\n이 캐릭터가 사망하면 모든 아군 정신력 -45
   źródło: Passives_Enemy.json :: dataList[id=9100501].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, all allies heal 10 SP.\nWhen this unit is defeated, all its allies lose 45 SP.
   PL: Póki żyje, sojusznicy na początku tury odzyskują 10 pkt Poczytalności\nPo jej śmierci Poczytalność sojuszników -45
532. [[podstawowe] Pasywka wroga [9100601] — nazwa] 집념
   źródło: Passives_Enemy.json :: dataList[id=9100601].name
   limit: do 40 znaków
   EN: Persistence
   PL: Zawziętość
533. [[podstawowe] Pasywka wroga [9100601] — opis] 체력이 50% 미만이 되면, 다음 턴 시작 시 자신에게 부여된 부정적인 효과를 제거하고, 매 턴마다 광신 4, 공격 위력 증가 1, 수비 위력 증가 1을 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9100601].desc
   limit: do 190 znaków
   EN: When HP drops below 50%, remove all negative status effects next turn, and gain 4 Fanatic, 1 Attack Power Up, and 1 Defense Power Up each turn.
   PL: Gdy HP spadnie poniżej 50%, na początku następnej tury usuwa z siebie negatywne efekty i co turę zyskuje: Fanatyzm 4, Wzrost Mocy Ataku 1, Wzrost Mocy Obrony 1.
534. [[podstawowe] Pasywka wroga [9100502] — nazwa] 두드릴지라
   źródło: Passives_Enemy.json :: dataList[id=9100502].name
   limit: do 40 znaków
   EN: Thou Shalt Hammer
   PL: Będziesz Kuć
535. [[podstawowe] Pasywka wroga [9100502] — opis] 자신에게 광신이 있을 때 피해량 +50%
   źródło: Passives_Enemy.json :: dataList[id=9100502].desc
   limit: do 120 znaków
   EN: If this unit is Fanatic, deal +50% damage.
   PL: Gdy ma Fanatyzm: obrażenia +50%
536. [[podstawowe] Pasywka wroga [9004601] — nazwa] 기계 정신
   źródło: Passives_Enemy.json :: dataList[id=9004601].name
   limit: do 40 znaków
   EN: Mechanical Mentality
   PL: Mechaniczny Umysł
537. [[podstawowe] Pasywka wroga [9004601] — opis] 정신력이 0에 고정됨.
   źródło: Passives_Enemy.json :: dataList[id=9004601].desc
   limit: do 120 znaków
   EN: Sanity is fixed at 0.
   PL: Poczytalność stale wynosi 0.
538. [[podstawowe] Pasywka wroga [9004602] — nazwa] 단단한 외피
   źródło: Passives_Enemy.json :: dataList[id=9004602].name
   limit: do 40 znaków
   EN: Solid Exterior
   PL: Twarda Powłoka
539. [[podstawowe] Pasywka wroga [9004602] — opis] <sprite name="Laceration"><color=#f8c200><u><link="Laceration">출혈</color></link></u>과 <sprite name="Combustion"><color=#f8c200><u><link="Combustion">화상</color></link></u>에 입는 피해 반감.
   źródło: Passives_Enemy.json :: dataList[id=9004602].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#f8c200>, <u>, <link="Laceration">, </color>, </link>, </u>, <sprite name="Combustion">, <link="Combustion">
   EN: Take half as much damage from <sprite name="Laceration"><color=#f8c200><u><link="Laceration">Bleed</color></link></u> and <sprite name="Combustion"><color=#f8c200><u><link="Combustion">Burn</color></link></u>.
   PL: Obrażenia od <sprite name="Laceration"><color=#f8c200><u><link="Laceration">Krwawienia</link></u></color> i <sprite name="Combustion"><color=#f8c200><u><link="Combustion">Oparzenia</link></u></color> zmniejszone o połowę.
540. [[podstawowe] Pasywka wroga [9004603] — nazwa] 흔들림 주의
   źródło: Passives_Enemy.json :: dataList[id=9004603].name
   limit: do 40 znaków
   EN: Caution: Unsteady
   PL: Uwaga: Chwiejność
541. [[podstawowe] Pasywka wroga [9004603] — opis] 자신이 받는 진동 폭발에 의한 흐트러짐 손상 +50%
   źródło: Passives_Enemy.json :: dataList[id=9004603].desc
   limit: do 120 znaków
   EN: This unit's stagger threshold rises by 50% more when affected by Tremor Burst
   PL: Otrzymywane obrażenia przełamania od Wybuchu Drżenia +50%
542. [[podstawowe] Pasywka wroga [9004604] — nazwa] 파손 주의
   źródło: Passives_Enemy.json :: dataList[id=9004604].name
   limit: do 40 znaków
   EN: Caution: Delicate
   PL: Uwaga: Kruche
543. [[podstawowe] Pasywka wroga [9004604] — opis] 자신이 받는 <sprite name="Burst"><color=#f8c200><u><link="Burst">파열</color></link></u>에 의한 피해 +30% (소수점 버림)
   źródło: Passives_Enemy.json :: dataList[id=9004604].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Burst">, <color=#f8c200>, <u>, <link="Burst">, </color>, </link>, </u>
   EN: Take +30% damage from <sprite name="Burst"><color=#f8c200><u><link="Burst">Rupture</color></link></u> (Rounded down)
   PL: Obrażenia otrzymywane od <sprite name="Burst"><color=#f8c200><u><link="Burst">Rozerwania</link></u></color> +30% (z zaokrągleniem w dół)
544. [[podstawowe] Pasywka wroga [9004901] — nazwa] 파손 기능 손상
   źródło: Passives_Enemy.json :: dataList[id=9004901].name
   limit: do 40 znaków
   EN: Damageable Disuniter
   PL: Uszkodzona Funkcja Rozrywania
545. [[podstawowe] Pasywka wroga [9004901] — opis] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9004901].desc
   limit: do 120 znaków
   EN: After being staggered, inflict 1 less Rupture and Rupture Count
   PL: Po wpadnięciu w stan przełamania nakładane Rozerwanie i jego licznik -1
546. [[podstawowe] Pasywka wroga [9005001] — nazwa] 흔들림 기능 손상
   źródło: Passives_Enemy.json :: dataList[id=9005001].name
   limit: do 40 znaków
   EN: Damageable Thumper
   PL: Uszkodzona Funkcja Wstrząsów
547. [[podstawowe] Pasywka wroga [9005001] — opis] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9005001].desc
   limit: do 120 znaków
   EN: After being staggered, inflict 1 less Tremor and Tremor Count
   PL: Po wpadnięciu w stan przełamania nakładane Drżenie i jego licznik -1
548. [[podstawowe] Pasywka wroga [9100701] — nazwa] 공격 기능 과열
   źródło: Passives_Enemy.json :: dataList[id=9100701].name
   limit: do 40 znaków
   EN: Overheating Attack Function
   PL: Przegrzana Funkcja Ataku
549. [[podstawowe] Pasywka wroga [9100701] — opis] 자신의 공격으로 흐트러짐 상태를 만들었다면, 다음 턴에 피해량 증가 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9100701].desc
   limit: do 120 znaków
   EN: When staggering a unit with an attack, gain 3 Damage Up next turn.
   PL: Po przełamaniu celu własnym atakiem w następnej turze zyskuje Wzrost Obrażeń 3
550. [[podstawowe] Pasywka wroga [9100702] — nazwa] 파손 기능 완전 손상
   źródło: Passives_Enemy.json :: dataList[id=9100702].name
   limit: do 40 znaków
   EN: Breakable Disuniter
   PL: Zniszczona Funkcja Rozrywania
551. [[podstawowe] Pasywka wroga [9100702] — opis] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100702].desc
   limit: do 120 znaków
   EN: After being staggered, inflict 3 less Rupture and Rupture Count
   PL: Po wpadnięciu w stan przełamania nakładane Rozerwanie i jego licznik -3
552. [[podstawowe] Pasywka wroga [9100703] — nazwa] 흔들림 기능 완전 손상
   źródło: Passives_Enemy.json :: dataList[id=9100703].name
   limit: do 40 znaków
   EN: Breakable Thumper
   PL: Zniszczona Funkcja Wstrząsów
553. [[podstawowe] Pasywka wroga [9100703] — opis] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100703].desc
   limit: do 120 znaków
   EN: After being staggered, inflict 3 less Tremor and Tremor Count
   PL: Po wpadnięciu w stan przełamania nakładane Drżenie i jego licznik -3
554. [[podstawowe] Pasywka wroga [9100801] — nazwa] 스패너 가동
   źródło: Passives_Enemy.json :: dataList[id=9100801].name
   limit: do 40 znaków
   EN: Spanner Up
   PL: Klucz w Ruch
555. [[podstawowe] Pasywka wroga [9100801] — opis] 턴동안 앞면 적중한 코인 수만큼 공진을 얻음. (최대 10)
   źródło: Passives_Enemy.json :: dataList[id=9100801].desc
   limit: do 120 znaków
   EN: Gain Resonant by the number of heads Coins that successfully hit during a turn. (Max 10)
   PL: Zyskuje Współdrganie o wartości równej liczbie monet z orłem, które trafiły w tej turze. (maks. 10)
556. [[podstawowe] Pasywka wroga [9100802] — nazwa] 장미스패너 공방 대표
   źródło: Passives_Enemy.json :: dataList[id=9100802].name
   limit: do 40 znaków
   EN: Rosespanner Workshop Rep
   PL: Szef Warsztatu Różany Klucz
557. [[podstawowe] Pasywka wroga [9100802] — opis] 웨이브동안 죽은 아군 수만큼 진동을 추가 부여
   źródło: Passives_Enemy.json :: dataList[id=9100802].desc
   limit: do 120 znaków
   EN: Inflict more Tremor by the number of allies that have died this wave
   PL: Nakłada dodatkowe Drżenie równe liczbie sojuszników poległych w tej fali
558. [[podstawowe] Pasywka wroga [9100803] — nazwa] 마지막인건가요
   źródło: Passives_Enemy.json :: dataList[id=9100803].name
   limit: do 40 znaków
   EN: Guess I'm the Last
   PL: To już koniec?
559. [[podstawowe] Pasywka wroga [9100803] — opis] 혼자 남으면 매 턴마다 공진 1, 진동 동화 1 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9100803].desc
   limit: do 120 znaków
   EN: When alone, gain 1 Resonant and 1 Tremor Sync every turn.
   PL: Gdy zostaje bez sojuszników, co turę zyskuje: Współdrganie 1, Asymilacja Drżenia 1.
560. [[podstawowe] Pasywka wroga [9100804] — nazwa] 어쩔 수 없네요
   źródło: Passives_Enemy.json :: dataList[id=9100804].name
   limit: do 40 znaków
   EN: I've Got No Choice
   PL: Nie Ma Wyjścia
561. [[podstawowe] Pasywka wroga [9100804] — opis] 혼자 남았을 때, 자신을 마지막으로 공격한 사람을 다음 턴에 지정함.
   źródło: Passives_Enemy.json :: dataList[id=9100804].desc
   limit: do 120 znaków
   EN: When alone, marks the last unit that attacked this character as a target next turn.
   PL: Gdy zostaje bez sojuszników, w następnej turze obiera za cel tego, kto ostatnio go zaatakował.
562. [[podstawowe] Pasywka wroga [9100901] — nazwa] 얽혀오는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100901].name
   limit: do 40 znaków
   EN: Entangling Curse Talisman
   PL: Oplatający Talizman Klątwy
563. [[podstawowe] Pasywka wroga [9100901] — opis] 턴동안 진행한 합만큼 얽혀온 저주 부적을 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9100901].desc
   limit: do 120 znaków
   EN: Gain Entangled Curse Talismans by the number of clashes the unit engaged in during a turn.
   PL: Zyskuje Wplątane Talizmany Klątwy w liczbie równej starciom w tej turze.
564. [[podstawowe] Pasywka wroga [9100902] — nazwa] 옭아매인 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100902].name
   limit: do 40 znaków
   EN: Strangling Curse Talisman
   PL: Dławiący Talizman Klątwy
565. [[podstawowe] Pasywka wroga [9100902] — opis] 얽혀온 저주 부적이 10이라면, 10만큼 흐트러짐 손상. 전부 소멸.
   źródło: Passives_Enemy.json :: dataList[id=9100902].desc
   limit: do 120 znaków
   EN: At 10 Entangled Curse Talismans, raise stagger threshold by 10, then remove the status.
   PL: Gdy Wplątanych Talizmanów Klątwy jest 10, otrzymuje 10 pkt obrażeń przełamania. Wszystkie znikają.
566. [[podstawowe] Pasywka wroga [9100903] — nazwa] 증식하는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100903].name
   limit: do 40 znaków
   EN: Multiplying Curse Talisman
   PL: Mnożący się Talizman Klątwy
567. [[podstawowe] Pasywka wroga [9100903] — opis] 체력이 30%이하일 때, 부여하는 다시 붙여진 저주 부적 +1
   źródło: Passives_Enemy.json :: dataList[id=9100903].desc
   limit: do 120 znaków
   EN: At 30% or less HP, inflict +1 Reattached Curse Talisman
   PL: Przy HP 30% lub niższym nakładany Ponownie Przyklejony Talizman Klątwy +1
568. [[podstawowe] Pasywka wroga [9100904] — nazwa] 침식하는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100904].name
   limit: do 40 znaków
   EN: Encroaching Curse Talisman
   PL: Wżerający się Talizman Klątwy
569. [[podstawowe] Pasywka wroga [9100904] — opis] 체력이 30%이하일 때, 공격 종료 시 대상에게 다시 붙여진 저주 부적이 5이상이라면 다음 턴에 마비 2 부여
   źródło: Passives_Enemy.json :: dataList[id=9100904].desc
   limit: do 160 znaków
   EN: At 30% or less HP, if the target has 5+ Reattached Curse Talisman after an attack is finished, inflict 2 Paralyze next turn.
   PL: Przy HP 30% lub niższym po ataku, jeśli cel ma co najmniej 5 Ponownie Przyklejonych Talizmanów Klątwy, nakłada na następną turę: Paraliż 2
570. [[podstawowe] Pasywka wroga [9006201] — nazwa] 흘러오는 우울
   źródło: Passives_Enemy.json :: dataList[id=9006201].name
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [[podstawowe] Pasywka wroga [9006201] — opis] 뒷면 적중 시 침잠 2 부여
   źródło: Passives_Enemy.json :: dataList[id=9006201].desc
   limit: do 120 znaków
   EN: Tails Coins inflict 2 Sinking
   PL: Przy trafieniu reszką nakłada: Zatonięcie 2
572. [[podstawowe] Pasywka wroga [9006202] — nazwa] 넘쳐흐르는 슬픔
   źródło: Passives_Enemy.json :: dataList[id=9006202].name
   (powtórzenie elementu 490 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [[podstawowe] Pasywka wroga [9006202] — opis] 턴 종료 시, 자신의 정신력 5 감소
   źródło: Passives_Enemy.json :: dataList[id=9006202].desc
   limit: do 120 znaków
   EN: At the end of the turn, lose 5 SP
   PL: Na koniec tury własna Poczytalność -5
574. [[podstawowe] Pasywka wroga [9006101] — nazwa] 취기
   źródło: Passives_Enemy.json :: dataList[id=9006101].name
   limit: do 40 znaków
   EN: Intoxication
   PL: Upojenie
575. [[podstawowe] Pasywka wroga [9006101] — opis] 가지고 있는 고양이 5일 때, 취기를 5 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9006101].desc
   limit: do 120 znaków
   EN: At 5 Morale Boost, gain 5 Tipsy.
   PL: Gdy ma 5 kotów, zyskuje Upojenie 5.
576. [[podstawowe] Pasywka wroga [9006102] — nazwa] 숙취 해소
   źródło: Passives_Enemy.json :: dataList[id=9006102].name
   limit: do 40 znaków
   EN: Hangover Cure
   PL: Lek na Kaca
577. [[podstawowe] Pasywka wroga [9006102] — opis] 가지고 있는 취기가 5일 때, 수비 스킬을 사용함.
   źródło: Passives_Enemy.json :: dataList[id=9006102].desc
   limit: do 120 znaków
   EN: At 5 Tipsy, uses a defense skill.
   PL: Gdy Upojenie wynosi 5, używa umiejętności obronnej.
578. [[podstawowe] Pasywka wroga [9006801] — nazwa] 회복 앰플 주입
   źródło: Passives_Enemy.json :: dataList[id=9006801].name
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [[podstawowe] Pasywka wroga [9006801] — opis] 턴 시작 시 체력 20 회복
   źródło: Passives_Enemy.json :: dataList[id=9006801].desc
   limit: do 120 znaków
   EN: At the start of the turn, heal 20 HP.
   PL: Na początku tury odzyskuje 20 pkt HP
580. [[podstawowe] Pasywka wroga [9006802] — nazwa] 긴급 앰플 투약
   źródło: Passives_Enemy.json :: dataList[id=9006802].name
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [[podstawowe] Pasywka wroga [9006802] — opis] 체력이 25%미만이면 전체 체력의 40%까지 회복 (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9006802].desc
   limit: do 120 znaków
   EN: At less than 25% HP, heal up to 40% of Max HP (One-time only)
   PL: Gdy HP spadnie poniżej 25%, leczy się do 40% maks. HP (maks. 1 raz)
582. [[podstawowe] Pasywka wroga [9007001] — nazwa] 황금 시간
   źródło: Passives_Enemy.json :: dataList[id=9007001].name
   limit: do 40 znaków
   EN: Golden Time
   PL: Złota Godzina
583. [[podstawowe] Pasywka wroga [9007001] — opis] 턴 종료 시 체력이 12% ~ 24%사이로 남았을 때, 전체 체력의 65%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9007001].desc
   limit: do 180 znaków
   EN: At the end of the turn, if the HP is between 12% and 24%, instantly heal up to 65% of Max HP, and recover from stagger. (One-time only)
   PL: Jeśli na koniec tury HP wynosi 12%-24%, natychmiast odzyskuje 65% maks. HP. Wychodzi z przełamania. (maks. 1 raz)
584. [[podstawowe] Pasywka wroga [9007002] — nazwa] 시간 역행 반동
   źródło: Passives_Enemy.json :: dataList[id=9007002].name
   limit: do 40 znaków
   EN: Time Reversion Retroaction
   PL: Odrzut Cofania Czasu
585. [[podstawowe] Pasywka wroga [9007002] — opis] 황금 시간 발동 이후, 턴 종료 시 취약 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9007002].desc
   limit: do 120 znaków
   EN: After activating Golden Time, gain 3 Fragile at turn end.
   PL: Po aktywacji Złotej godziny na koniec tury zyskuje Podatność 3
586. [[podstawowe] Pasywka wroga [9005401] — nazwa] 공포 장치
   źródło: Passives_Enemy.json :: dataList[id=9005401].name
   limit: do 40 znaków
   EN: Terror Device
   PL: Urządzenie Grozy
587. [[podstawowe] Pasywka wroga [9005401] — opis] 아군이 아군에게 공격할 때, 정신력 3 피해
   źródło: Passives_Enemy.json :: dataList[id=9005401].desc
   limit: do 120 znaków
   EN: When an ally attacks another ally, deal 3 SP damage
   PL: Gdy sojusznik atakuje sojusznika, zadaje 3 pkt obrażeń Poczytalności
588. [[podstawowe] Pasywka wroga [9006901] — nazwa] 회복 앰플 주입
   źródło: Passives_Enemy.json :: dataList[id=9006901].name
   (powtórzenie elementu 492 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [[podstawowe] Pasywka wroga [9006901] — opis] 턴 시작 시 체력 20 회복
   źródło: Passives_Enemy.json :: dataList[id=9006901].desc
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [[podstawowe] Pasywka wroga [9006902] — nazwa] 긴급 앰플 투약
   źródło: Passives_Enemy.json :: dataList[id=9006902].name
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [[podstawowe] Pasywka wroga [9006902] — opis] 체력이 25%미만이면 전체 체력의 40%까지 회복 (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9006902].desc
   (powtórzenie elementu 581 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [[podstawowe] Pasywka wroga [9006803] — nazwa] 긴급 앰플 과부하
   źródło: Passives_Enemy.json :: dataList[id=9006803].name
   limit: do 40 znaków
   EN: Emergency Ampule Overdose
   PL: Przeciążenie Ampułką Awaryjną
593. [[podstawowe] Pasywka wroga [9006803] — opis] 체력이 1 이하로 떨어지지 않음.\n턴 시작 시 체력이 60 이하라면, 강화 상태가 된다.
   źródło: Passives_Enemy.json :: dataList[id=9006803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: HP does not drop below 1;\nIf at 60- HP at the start of the turn, enter a powered-up state.
   PL: HP nie spada poniżej 1.\nJeśli na początku tury HP wynosi 60 lub mniej, wchodzi w stan wzmocnienia.

## [podstawowe] Pasywka wroga: Passives_Enemy91-4
- plik gry: `Passives_Enemy91-4.json`

594. [[podstawowe] Pasywka wroga [9007701] — nazwa] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9007701].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [[podstawowe] Pasywka wroga [9007701] — opis] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9007701].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At less than 70% HP, targets another ally with the least current HP.\nWhen attacking an ally, heals HP by the damage dealt.\nWhen defeating an ally, heals HP by double the damage dealt.
   PL: Gdy HP spadnie poniżej 70%, obiera za cel sojusznika (prócz siebie) z najniższym obecnym HP\nAtakując sojusznika, odzyskuje HP równe zadanym obrażeniom.\nZabijając sojusznika, odzyskuje HP równe podwojonym obrażeniom.
596. [[podstawowe] Pasywka wroga [9007801] — nazwa] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9007801].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [[podstawowe] Pasywka wroga [9007801] — opis] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9007801].desc
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [[podstawowe] Pasywka wroga [9007901] — nazwa] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9007901].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [[podstawowe] Pasywka wroga [9007901] — opis] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9007901].desc
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [[podstawowe] Pasywka wroga [9008001] — nazwa] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9008001].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [[podstawowe] Pasywka wroga [9008001] — opis] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9008001].desc
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [[podstawowe] Pasywka wroga [9008101] — nazwa] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9008101].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [[podstawowe] Pasywka wroga [9008101] — opis] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9008101].desc
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [[podstawowe] Pasywka wroga [9008102] — nazwa] 오래된 게딱지 탄
   źródło: Passives_Enemy91-4.json :: dataList[id=9008102].name
   limit: do 40 znaków
   EN: Molted Shell Shot
   PL: Pocisk ze Starej Skorupy
605. [[podstawowe] Pasywka wroga [9008102] — opis] 스테이지 시작 시, 오래된 게딱지 탄을 1 얻음
   źródło: Passives_Enemy91-4.json :: dataList[id=9008102].desc
   limit: do 120 znaków
   EN: Encounter Start: Gain 1 Molted Shell Shot
   PL: Na początku etapu zyskuje 1 Pocisk ze Starej Skorupy

## [podstawowe] Pasywka wroga: Passives_check4
- plik gry: `Passives_check4.json`

606. [[podstawowe] Pasywka wroga [1010311] — nazwa] 냉정
   źródło: Passives_check4.json :: dataList[id=1010311].name
   limit: do 40 znaków
   EN: Poised
   PL: Opanowanie
607. [[podstawowe] Pasywka wroga [1010311] — opis] 합 승리 시 호흡 횟수 1 증가\n호흡 횟수 5당 코인 위력 +1 (최대 3)
   źródło: Passives_check4.json :: dataList[id=1010311].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: On Clash Win, gain +1 [Breath] Count\nCoin Power +1 for every 5 [Breath] Count (max 3)
   PL: Po wygranym starciu: Oddech (licznik +1)\nZa każde 5 punktów licznika Oddechu moc monety +1 (maks. 3)
608. [[podstawowe] Pasywka wroga [1020211] — nazwa] 자가충전
   źródło: Passives_check4.json :: dataList[id=1020211].name
   limit: do 40 znaków
   EN: Self-charging
   PL: Samoładowanie
609. [[podstawowe] Pasywka wroga [1020211] — opis] 공격 종료 시 충전 횟수 1 증가\n공격 종료 시 무작위 아군의 충전 횟수 1 증가
   źródło: Passives_check4.json :: dataList[id=1020211].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain +1 [Charge] Count at Attack End\nA random ally gains +1 [Charge] Count at Attack End
   PL: Po ataku: Ładunek (licznik +1)\nPo ataku licznik Ładunku losowego sojusznika +1
610. [[podstawowe] Pasywka wroga [1050311] — nazwa] 견뎌내기
   źródło: Passives_check4.json :: dataList[id=1050311].name
   limit: do 40 znaków
   EN: Enduring Spirit
   PL: Wytrwałość
611. [[podstawowe] Pasywka wroga [1050311] — opis] 피격 시 충전 횟수 1 증가 (최대 6회)\n합 패배 시 충전 횟수 1 증가 (최대 6회, 피격 시 조건과 별도로 판정)
   źródło: Passives_check4.json :: dataList[id=1050311].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When attacked, gain +1 Charge Count. (Up to 6 times)\nAfter losing a clash, gain +1 Charge Count. (Up 6 times, counted independently of hits taken)
   PL: Po przyjęciu ciosu: licznik Ładunku +1 (maks. 6 razy)\nPo przegranym starciu: licznik Ładunku +1 (maks. 6 razy; sprawdzane osobno od przyjęcia ciosu)
612. [[podstawowe] Pasywka wroga [1070411] — nazwa] 젠장...
   źródło: Passives_check4.json :: dataList[id=1070411].name
   limit: do 40 znaków
   EN: Bugger…
   PL: Cholera…
613. [[podstawowe] Pasywka wroga [1070411] — opis] 아군이 사망하면 다음 턴 시작 시 정신력이 10 감소하고, 타격 위력 증가 1을 얻음\n생존한 N사 광신도가 파티에 자신 포함 4명 이상 있을 때 코인 위력 +1
   źródło: Passives_check4.json :: dataList[id=1070411].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When an ally is defeated, lose 10 SP and gain 1 Blunt Power Up next turn.\nIf 4 or more surviving units in the team, including this unit, are 'N Corp. Fanatics', Coin Power +1.
   PL: Gdy zginie sojusznik, na początku następnej tury Poczytalność -10 i zyskuje Wzrost Mocy Uderzenia 1\nGdy w drużynie żyje co najmniej 4 Fanatyków N Corp. (wliczając tę jednostkę): moc monety +1
614. [[podstawowe] Pasywka wroga [1100211] — nazwa] 살수
   źródło: Passives_check4.json :: dataList[id=1100211].name
   limit: do 40 znaków
   EN: Slayer
   PL: Strumień Wody
615. [[podstawowe] Pasywka wroga [1100211] — opis] 연결한 죄 중 마지막 죄의 마지막 코인의 피해량 +20%\n자신을 제외한 아군의 스킬로 호흡 횟수가 증가할 때 50% 확률로 자신의 호흡 횟수 1 증가
   źródło: Passives_check4.json :: dataList[id=1100211].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The last Coin on the last skill in the chain deals +20% damage.\nWhenever an ally other than this unit gains Poise Count, this unit gains +1 Poise Count at a 50% chance.
   PL: Obrażenia ostatniej monety ostatniego grzechu w łańcuchu +20%\nGdy umiejętność innego sojusznika zwiększa licznik Oddechu, z 50% szans własny licznik Oddechu +1
616. [[podstawowe] Pasywka wroga [1100211] — podsumowanie] 연결한 죄 중 마지막 죄의 마지막 코인의 피해량 +20%. 호흡 횟수 추가 증가
   źródło: Passives_check4.json :: dataList[id=1100211].summary
   limit: do 120 znaków
   EN: The last Coin on the last Skill in the chain deals +20% damage. Gain additional Poise Count
   PL: Obrażenia ostatniej monety ostatniego grzechu w łańcuchu +20%. Dodatkowy licznik Oddechu
617. [[podstawowe] Pasywka wroga [1020411] — nazwa] 휘파람
   źródło: Passives_check4.json :: dataList[id=1020411].name
   limit: do 40 znaków
   EN: Whistles
   PL: Gwizdy
618. [[podstawowe] Pasywka wroga [1020411] — opis] 전투 시작 시 정신력이 가장 낮은 아군 2명의 정신력 15 회복.\n대상이 N사 광신도면 광신 2 부여
   źródło: Passives_check4.json :: dataList[id=1020411].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [AssemblePersonality]
   znaczenie tagów: [AssemblePersonality] = 광신 / Fanatic
   EN: Combat Start: Heal 15 SP for 2 allies that have the lowest SP\nIf the ally is an "N Corp. Fanatic", also apply 2 [AssemblePersonality]
   PL: Na początku walki 2 sojuszników z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.\nJeśli cel jest Fanatykiem N Corp., nakłada: Fanatyzm 2
619. [[podstawowe] Pasywka wroga [1020431] — nazwa] 속삭임
   źródło: Passives_check4.json :: dataList[id=1020431].name
   limit: do 40 znaków
   EN: Whispers
   PL: Szepty
620. [[podstawowe] Pasywka wroga [1020431] — opis] 전투 시작 시 정신력이 가장 낮은 아군 1명의 정신력 15 회복.\n대상이 N사 광신도면 광신 2 부여
   źródło: Passives_check4.json :: dataList[id=1020431].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AssemblePersonality]
   znaczenie tagów: [AssemblePersonality] = 광신 / Fanatic
   EN: Combat Start: Heal 15 SP for 1 ally that has the lowest SP\nIf the ally is an "N Corp. Fanatic", also apply 2 [AssemblePersonality]
   PL: Na początku walki 1 sojusznik z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności.\nJeśli cel jest Fanatykiem N Corp., nakłada: Fanatyzm 2
621. [[podstawowe] Pasywka wroga [1100511] — nazwa] 광염
   źródło: Passives_check4.json :: dataList[id=1100511].name
   limit: do 40 znaków
   EN: Mad Flame
   PL: Szalony Płomień
622. [[podstawowe] Pasywka wroga [1100511] — opis] 합 승리, 적 처치 시 회복하는 정신력 50% 감소\n생존한 N사 광신도가 자신을 포함하여 5명 이상 있을 때, N사 광신도들의 피해량 +10%
   źródło: Passives_check4.json :: dataList[id=1100511].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heal 50% less SP from winning a clash or defeating an enemy.\nIf 5 or more surviving units, including this unit, are 'N Corp. Fanatics', they deal +10% damage.
   PL: Poczytalność odzyskiwana po wygranym starciu i zabiciu wroga -50%\nGdy żyje co najmniej 5 Fanatyków N Corp. (wliczając tę jednostkę), obrażenia Fanatyków N Corp. +10%
623. [[podstawowe] Pasywka wroga [1070311] — nazwa] 풀 뜯을 준비
   źródło: Passives_check4.json :: dataList[id=1070311].name
   limit: do 40 znaków
   EN: Raring to Graze
   PL: Gotów do Skubania
624. [[podstawowe] Pasywka wroga [1070311] — opis] 다음 턴 시작 시 (분노 공명 수)만큼 충전 횟수 증가.\n충전 횟수가 5 이상이면 신속 1, 공격 위력 증가 1을 얻음\n상시 발동: 스테이지 시작 시 탄환 +3
   źródło: Passives_check4.json :: dataList[id=1070311].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain (Wrath Reson.) Charge Count next turn.\nAt 5+ Charge Count, gain 1 Haste and Attack Power Up.\nAlways Activate: At the start of the stage, gain +3 Ammo.
   PL: Na początku następnej tury licznik Ładunku rośnie o (rezonans Gniewu).\nPrzy liczniku Ładunku co najmniej 5 zyskuje: Przyspieszenie 1, Wzrost Mocy Ataku 1\nStale: na początku etapu Amunicja +3
625. [[podstawowe] Pasywka wroga [1050611] — nazwa] rrR-#4 슈트 가압 가동
   źródło: Passives_check4.json :: dataList[id=1050611].name
   limit: do 50 znaków
   EN: Activate rrR-#4 Suit Pressurization
   PL: Zwiększenie Ciśnienia w Kombinezonie RrR-#4
626. [[podstawowe] Pasywka wroga [1050611] — opis] 턴 종료 시 충전 횟수 5당 다음 턴의 속도 최대 값 +2 (최대 6)\n턴 시작 시 충전 횟수가 5 이상 있으면 자신의 가장 오른쪽 슬롯 1개에 도발치 3 상승.
   źródło: Passives_check4.json :: dataList[id=1050611].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the end of the turn, gain +2 Max Speed per 5 Charge Count next turn. (Max 6)\nAt the start of the turn, if at 5+ Charge Count, gain 3 Aggro to this unit's rightmost slot.
   PL: Na koniec tury za każde 5 punktów licznika Ładunku maksymalna szybkość w następnej turze +2 (maks. 6)\nJeśli na początku tury licznik Ładunku wynosi co najmniej 5, Prowokacja 1 skrajnie prawego slotu rośnie o 3.
627. [[podstawowe] Pasywka wroga [1080511] — nazwa] 차오르는 액체
   źródło: Passives_check4.json :: dataList[id=1080511].name
   limit: do 40 znaków
   EN: Filling Fluid
   PL: Wzbierający Płyn
628. [[podstawowe] Pasywka wroga [1080511] — opis] 공격 스킬로 대상의 체력에 피해를 주지 못한 경우, 다음 턴에 최대 체력의 10%만큼 보호막을 얻음 (최대 30)
   źródło: Passives_check4.json :: dataList[id=1080511].desc
   limit: do 160 znaków
   EN: If this unit fails to deal HP damage using attack skills in a turn, gain a Shield equal to 10% of Max HP next turn. (Max 30)
   PL: Gdy umiejętność ataku nie zada obrażeń HP celu, w następnej turze zyskuje Tarczę równą 10% maks. HP (maks. 30)
629. [[podstawowe] Pasywka wroga [1080211] — nazwa] 뇌파집속
   źródło: Passives_check4.json :: dataList[id=1080211].name
   limit: do 40 znaków
   EN: Brainwave Focus
   PL: Skupienie Fal Mózgowych
630. [[podstawowe] Pasywka wroga [1080211] — opis] 전투 시작 시 공격 위력 증가를 (우울 공명 수/3)만큼 얻음\n턴 종료 시 이번 턴에 피해를 주지 못한 경우 정신력 -15
   źródło: Passives_check4.json :: dataList[id=1080211].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the combat phase, gain (Gloom Reson. / 3) Attack Power Up.\nIf this unit fails to deal damage this turn, lose 15 SP at the end of the turn.
   PL: Na początku walki zyskuje Wzrost Mocy Ataku o wartości (rezonans Przygnębienia/3)\nJeśli na koniec tury nie zadano w niej obrażeń, Poczytalność -15
631. [[podstawowe] Pasywka wroga [1040511] — nazwa] 차원 마검
   źródło: Passives_check4.json :: dataList[id=1040511].name
   limit: do 40 znaków
   EN: Dimensional Demon Edge
   PL: Wymiarowy Demoniczny Miecz
632. [[podstawowe] Pasywka wroga [1040511] — opis] 적 처치 시 충전 횟수 3 증가 (턴 당 최대 3회 발동)
   źródło: Passives_check4.json :: dataList[id=1040511].desc
   limit: do 120 znaków
   EN: Upon defeating an enemy, gain +3 Charge Count (3 times per turn)
   PL: Po zabiciu wroga licznik Ładunku +3 (maks. 3 razy na turę)
633. [[podstawowe] Pasywka wroga [1040531] — nazwa] 차원 굴절 칼날 - Type: Blade Mk7
   źródło: Passives_check4.json :: dataList[id=1040531].name
   limit: do 70 znaków
   EN: Dimensional Refraction Edge - Type: Blade Mk7
   PL: Ostrze Załamania Wymiarów - Type: Blade Mk7
634. [[podstawowe] Pasywka wroga [1040531] — opis] 최대 체력이 가장 낮은 아군 1명이 적 처치 시 충전 횟수 3 증가 (턴 당 최대 1회 발동)
   źródło: Passives_check4.json :: dataList[id=1040531].desc
   limit: do 130 znaków
   EN: When an ally with the lowest Max HP defeats an enemy, they gain +3 Charge Count (Once per turn)
   PL: Gdy 1 sojusznik z najniższym maks. HP zabije wroga, licznik Ładunku +3 (maks. 1 raz na turę)
635. [[podstawowe] Pasywka wroga [1060611] — nazwa] 익숙해진 정리 업무
   źródło: Passives_check4.json :: dataList[id=1060611].name
   limit: do 40 znaków
   EN: Cleanup Mastery
   PL: Wprawa w Sprzątaniu
636. [[podstawowe] Pasywka wroga [1060611] — opis] 전투 시작 시 충전 횟수가 5 이상 있으면, 다음 턴에 신속 2를 얻음.<style="highlight">충전 횟수가 10 이상 있으면, 신속 1을 추가로 얻음.</style>
   źródło: Passives_check4.json :: dataList[id=1060611].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: If at 5+ Charge Count at the start of the combat phase, gain 2 Haste. <style="highlight">At 10+ Charge Count, gain 1 additional Haste.</style>
   PL: Na starcie walki przy liczniku Ładunku 5+ nast. tura: Przyspieszenie 2.<style="highlight">Przy 10+ jeszcze Przyspieszenie 1.</style>

## [refraction] Wróg / część: Enemies_Refraction
- plik gry: `Enemies_Refraction.json`

637. [[refraction] Wróg / część [8501] — nazwa] 기억속 어긋난 패잔병
   źródło: Enemies_Refraction.json :: dataList[id=8501].name
   limit: do 40 znaków
   EN: Recollected Awry Soldier
   PL: Wspominany zbłąkany weteran
638. [[refraction] Wróg / część [8501] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8501].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
639. [[refraction] Wróg / część [850101] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850101].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
640. [[refraction] Wróg / część [850101] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850101].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
641. [[refraction] Wróg / część [8502] — nazwa] 기억속 절망하는 패잔병
   źródło: Enemies_Refraction.json :: dataList[id=8502].name
   limit: do 50 znaków
   EN: Recollected Wallowing Soldier
   PL: Wspominany zrozpaczony weteran
642. [[refraction] Wróg / część [8502] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8502].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [[refraction] Wróg / część [850201] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850201].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [[refraction] Wróg / część [850201] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850201].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [[refraction] Wróg / część [8503] — nazwa] 기억속 침식된 패잔병
   źródło: Enemies_Refraction.json :: dataList[id=8503].name
   limit: do 50 znaków
   EN: Recollected Overtaken Soldier
   PL: Wspominany skorodowany weteran
646. [[refraction] Wróg / część [8503] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8503].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [[refraction] Wróg / część [850301] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850301].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [[refraction] Wróg / część [850301] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850301].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [[refraction] Wróg / część [8504] — nazwa] 기억속 짓물린 G사 부장
   źródło: Enemies_Refraction.json :: dataList[id=8504].name
   limit: do 60 znaków
   EN: Recollected Festered G Corp. H. Manager
   PL: Wspominany gnijący dyrektor z dawnego G Corp.
650. [[refraction] Wróg / część [8504] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8504].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [[refraction] Wróg / część [850401] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850401].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [[refraction] Wróg / część [850401] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850401].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [[refraction] Wróg / część [8505] — nazwa] 흥겨운 마리아치 조직원
   źródło: Enemies_Refraction.json :: dataList[id=8505].name
   limit: do 40 znaków
   EN: Mariachi Alegre
   PL: Wesoły mariachi
654. [[refraction] Wróg / część [8505] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8505].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [[refraction] Wróg / część [850501] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850501].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [[refraction] Wróg / część [850501] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850501].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [[refraction] Wróg / część [8506] — nazwa] 경쾌한 마리아치 조직원
   źródło: Enemies_Refraction.json :: dataList[id=8506].name
   limit: do 40 znaków
   EN: Mariachi Vivaz
   PL: Żwawy mariachi
658. [[refraction] Wróg / część [8506] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8506].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [[refraction] Wróg / część [850601] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850601].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [[refraction] Wróg / część [850601] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850601].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[refraction] Wróg / część [8507] — nazwa] 위협적인 철공회 조직원
   źródło: Enemies_Refraction.json :: dataList[id=8507].name
   limit: do 40 znaków
   EN: Threatening Tieqiu Crewman
   PL: Groźny członek Tieqiu
662. [[refraction] Wróg / część [8507] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8507].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [[refraction] Wróg / część [850701] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850701].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [[refraction] Wróg / część [850701] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850701].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [[refraction] Wróg / część [8508] — nazwa] 몸 푸는 철공회 조직원
   źródło: Enemies_Refraction.json :: dataList[id=8508].name
   limit: do 40 znaków
   EN: Flexing Tieqiu Crewman
   PL: Rozgrzewający się członek Tieqiu
666. [[refraction] Wróg / część [8508] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8508].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [[refraction] Wróg / część [850801] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850801].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [[refraction] Wróg / część [850801] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850801].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [[refraction] Wróg / część [8509] — nazwa] 아이드
   źródło: Enemies_Refraction.json :: dataList[id=8509].name
   limit: do 40 znaków
   EN: Aida
   PL: Aida
670. [[refraction] Wróg / część [8509] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8509].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [[refraction] Wróg / część [850901] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=850901].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [[refraction] Wróg / część [850901] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=850901].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [[refraction] Wróg / część [8510] — nazwa] 울음 두꺼비
   źródło: Enemies_Refraction.json :: dataList[id=8510].name
   limit: do 40 znaków
   EN: Blubbering Toad
   PL: Zapłakana Ropucha
674. [[refraction] Wróg / część [8510] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8510].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [[refraction] Wróg / część [851001] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851001].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [[refraction] Wróg / część [851001] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851001].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[refraction] Wróg / część [851002] — nazwa] 왼쪽 눈
   źródło: Enemies_Refraction.json :: dataList[id=851002].name
   limit: do 40 znaków
   EN: Left Eye
   PL: Lewe oko
678. [[refraction] Wróg / część [851002] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851002].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [[refraction] Wróg / część [851003] — nazwa] 오른쪽 눈
   źródło: Enemies_Refraction.json :: dataList[id=851003].name
   limit: do 40 znaków
   EN: Right Eye
   PL: Prawe oko
680. [[refraction] Wróg / część [851003] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851003].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [[refraction] Wróg / część [8511] — nazwa] 받드는 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8511].name
   limit: do 40 znaków
   EN: Servile N Corp. Inquisitor
   PL: Usłużny Inkwizytor N Corp.
682. [[refraction] Wróg / część [8511] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8511].desc
   limit: do 120 znaków
   EN: Enemy Unit
   PL: Wrodzy szeregowcy
683. [[refraction] Wróg / część [851101] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851101].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [[refraction] Wróg / część [851101] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851101].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [[refraction] Wróg / część [8512] — nazwa] 따르는 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8512].name
   limit: do 40 znaków
   EN: Compliant N Corp. Inquisitor
   PL: Posłuszny Inkwizytor N Corp.
686. [[refraction] Wróg / część [8512] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8512].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [[refraction] Wróg / część [851201] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851201].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [[refraction] Wróg / część [851201] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851201].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [[refraction] Wróg / część [8513] — nazwa] 고문하는 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8513].name
   limit: do 40 znaków
   EN: Scourging N Corp. Inquisitor
   PL: Inkwizytor-oprawca N Corp.
690. [[refraction] Wróg / część [8513] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8513].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [[refraction] Wróg / część [851301] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851301].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [[refraction] Wróg / część [851301] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851301].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [[refraction] Wróg / część [8514] — nazwa] 심문에 능한 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8514].name
   limit: do 50 znaków
   EN: Interrogative N Corp. Inquisitor
   PL: Inkwizytor N Corp. biegły w przesłuchaniach
694. [[refraction] Wróg / część [8514] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8514].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [[refraction] Wróg / część [851401] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851401].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [[refraction] Wróg / część [851401] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851401].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [[refraction] Wróg / część [8515] — nazwa] 집착하는 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8515].name
   limit: do 40 znaków
   EN: Obsessive N Corp. Inquisitor
   PL: Opętany obsesją Inkwizytor N Corp.
698. [[refraction] Wróg / część [8515] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8515].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [[refraction] Wróg / część [851501] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851501].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [[refraction] Wróg / część [851501] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851501].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [[refraction] Wróg / część [8516] — nazwa] 으뜸 기쁨의 N사 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8516].name
   limit: do 40 znaków
   EN: Joyous N Corp. Inquisitor
   PL: Rozradowany Inkwizytor N Corp.
702. [[refraction] Wróg / część [8516] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8516].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [[refraction] Wróg / część [851601] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851601].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[refraction] Wróg / część [851601] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851601].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [[refraction] Wróg / część [8517] — nazwa] 집념의 귀도
   źródło: Enemies_Refraction.json :: dataList[id=8517].name
   limit: do 40 znaków
   EN: Guido the Persistent
   PL: Guido Wytrwały
706. [[refraction] Wróg / część [8517] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8517].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [[refraction] Wróg / część [851701] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851701].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [[refraction] Wróg / część [851701] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851701].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [[refraction] Wróg / część [8518] — nazwa] 굴절된 골목파수견
   źródło: Enemies_Refraction.json :: dataList[id=8518].name
   limit: do 40 znaków
   EN: Refracted Alleyway Watchdog
   PL: Załamany Zaułkowy Pies Stróżujący
710. [[refraction] Wróg / część [8518] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8518].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [[refraction] Wróg / część [851801] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851801].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [[refraction] Wróg / część [851801] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851801].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [[refraction] Wróg / część [851802] — nazwa] 전봇대
   źródło: Enemies_Refraction.json :: dataList[id=851802].name
   limit: do 40 znaków
   EN: Telepole
   PL: Słup Telegraficzny
714. [[refraction] Wróg / część [851802] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851802].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [[refraction] Wróg / część [851803] — nazwa] 사람
   źródło: Enemies_Refraction.json :: dataList[id=851803].name
   limit: do 40 znaków
   EN: Person
   PL: Człowiek
716. [[refraction] Wróg / część [851803] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851803].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [[refraction] Wróg / część [851804] — nazwa] 머리
   źródło: Enemies_Refraction.json :: dataList[id=851804].name
   limit: do 40 znaków
   EN: Head
   PL: Głowa
718. [[refraction] Wróg / część [851804] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851804].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [[refraction] Wróg / część [8519] — nazwa] kqe-1j-23
   źródło: Enemies_Refraction.json :: dataList[id=8519].name
   limit: do 40 znaków
   EN: Kqe-1j-23
   PL: kqe-1j-23
720. [[refraction] Wróg / część [8519] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8519].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [[refraction] Wróg / część [851901] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=851901].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [[refraction] Wróg / część [851901] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=851901].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [[refraction] Wróg / część [8520] — nazwa] 마을 주민의 심장
   źródło: Enemies_Refraction.json :: dataList[id=8520].name
   limit: do 40 znaków
   EN: Heart of the Townsfolk
   PL: Serce Mieszkańców Miasteczka
724. [[refraction] Wróg / część [8520] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8520].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [[refraction] Wróg / część [852001] — nazwa] 심장
   źródło: Enemies_Refraction.json :: dataList[id=852001].name
   limit: do 40 znaków
   EN: Heart
   PL: Serce
726. [[refraction] Wróg / część [852001] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852001].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [[refraction] Wróg / część [8521] — nazwa] K사 3등급 직원
   źródło: Enemies_Refraction.json :: dataList[id=8521].name
   limit: do 40 znaków
   EN: K Corp. Class 3 Staff
   PL: Pracownik 3. klasy K Corp.
728. [[refraction] Wróg / część [8521] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8521].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [[refraction] Wróg / część [852101] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852101].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [[refraction] Wróg / część [852101] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852101].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [[refraction] Wróg / część [8522] — nazwa] 모든 것이 있는 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8522].name
   limit: do 50 znaków
   EN: Everything There of an Inquisitor
   PL: Inkwizytor, w Którym Jest Wszystko
732. [[refraction] Wróg / część [8522] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8522].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [[refraction] Wróg / część [852201] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852201].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [[refraction] Wróg / część [852201] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852201].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [[refraction] Wróg / część [8523] — nazwa] K사 3등급 직원 - 강화
   źródło: Enemies_Refraction.json :: dataList[id=8523].name
   limit: do 50 znaków
   EN: K Corp. Class 3 Empowered Staff
   PL: Wzmocniony pracownik 3. klasy K Corp.
736. [[refraction] Wróg / część [8523] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8523].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [[refraction] Wróg / część [852301] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852301].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [[refraction] Wróg / część [852301] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852301].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [[refraction] Wróg / część [8524] — nazwa] 단수어
   źródło: Enemies_Refraction.json :: dataList[id=8524].name
   limit: do 40 znaków
   EN: Headless Ichthys
   PL: Bezgłowa Ryba
740. [[refraction] Wróg / część [8524] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8524].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [[refraction] Wróg / część [852401] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852401].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [[refraction] Wróg / część [852401] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852401].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [[refraction] Wróg / część [852402] — nazwa] 왼다리
   źródło: Enemies_Refraction.json :: dataList[id=852402].name
   limit: do 40 znaków
   EN: Left Leg
   PL: Lewa noga
744. [[refraction] Wróg / część [852402] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852402].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [[refraction] Wróg / część [852403] — nazwa] 오른다리
   źródło: Enemies_Refraction.json :: dataList[id=852403].name
   limit: do 40 znaków
   EN: Right Leg
   PL: Prawa noga
746. [[refraction] Wróg / część [852403] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852403].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [[refraction] Wróg / część [852404] — nazwa] 꼬리
   źródło: Enemies_Refraction.json :: dataList[id=852404].name
   limit: do 40 znaków
   EN: Tail
   PL: Ogon
748. [[refraction] Wróg / część [852404] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852404].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [[refraction] Wróg / część [8525] — nazwa] 꿈틀거리는 이단 심문관
   źródło: Enemies_Refraction.json :: dataList[id=8525].name
   limit: do 40 znaków
   EN: Slithering Inquisitor
   PL: Wijący się Inkwizytor
750. [[refraction] Wróg / część [8525] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8525].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [[refraction] Wróg / część [852501] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852501].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [[refraction] Wróg / część [852501] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852501].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [[refraction] Wróg / część [852502] — nazwa] 왼팔
   źródło: Enemies_Refraction.json :: dataList[id=852502].name
   limit: do 40 znaków
   EN: Left Arm
   PL: Lewe ramię
754. [[refraction] Wróg / część [852502] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852502].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [[refraction] Wróg / część [852503] — nazwa] 오른팔
   źródło: Enemies_Refraction.json :: dataList[id=852503].name
   limit: do 40 znaków
   EN: Right Arm
   PL: Prawe ramię
756. [[refraction] Wróg / część [852503] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852503].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [[refraction] Wróg / część [8526] — nazwa] 온전한 인간을 꿈꾸는 크로머
   źródło: Enemies_Refraction.json :: dataList[id=8526].name
   limit: do 60 znaków
   EN: Kromer the Dreamer of Human Wholeness
   PL: Kromer, Śniąca o Pełni Człowieczeństwa
758. [[refraction] Wróg / część [8526] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8526].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
759. [[refraction] Wróg / część [852601] — nazwa] 오른팔
   źródło: Enemies_Refraction.json :: dataList[id=852601].name
   (powtórzenie elementu 755 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [[refraction] Wróg / część [852601] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852601].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [[refraction] Wróg / część [852602] — nazwa] 왼팔
   źródło: Enemies_Refraction.json :: dataList[id=852602].name
   (powtórzenie elementu 753 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [[refraction] Wróg / część [852602] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852602].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [[refraction] Wróg / część [852603] — nazwa] 큰입
   źródło: Enemies_Refraction.json :: dataList[id=852603].name
   limit: do 40 znaków
   EN: Maw
   PL: Paszcza
764. [[refraction] Wróg / część [852603] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852603].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [[refraction] Wróg / część [8527] — nazwa] 나는 비워내느니
   źródło: Enemies_Refraction.json :: dataList[id=8527].name
   limit: do 40 znaków
   EN: My Form Empties
   PL: Moja Postać Się Opróżnia
766. [[refraction] Wróg / część [8527] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8527].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [[refraction] Wróg / część [852701] — nazwa] 불상
   źródło: Enemies_Refraction.json :: dataList[id=852701].name
   limit: do 40 znaków
   EN: Buddha Mūrti
   PL: Posąg Buddy
768. [[refraction] Wróg / część [852701] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852701].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [[refraction] Wróg / część [852702] — nazwa] 석좌
   źródło: Enemies_Refraction.json :: dataList[id=852702].name
   limit: do 40 znaków
   EN: Stone Seat
   PL: Kamienny Tron
770. [[refraction] Wróg / część [852702] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852702].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [[refraction] Wróg / część [8528] — nazwa] 이끌린 귀도
   źródło: Enemies_Refraction.json :: dataList[id=8528].name
   limit: do 40 znaków
   EN: Lured Guido
   PL: Zwabiony Guido
772. [[refraction] Wróg / część [8528] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8528].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [[refraction] Wróg / część [852801] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852801].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [[refraction] Wróg / część [852801] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852801].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [[refraction] Wróg / część [8529] — nazwa] 이끌린 아이드
   źródło: Enemies_Refraction.json :: dataList[id=8529].name
   limit: do 40 znaków
   EN: Lured Aida
   PL: Zwabiona Aida
776. [[refraction] Wróg / część [8529] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8529].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [[refraction] Wróg / część [852901] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=852901].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
778. [[refraction] Wróg / część [852901] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=852901].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
779. [[refraction] Wróg / część [8530] — nazwa] 이끌린 짓물린 G사 부장
   źródło: Enemies_Refraction.json :: dataList[id=8530].name
   limit: do 50 znaków
   EN: Lured Festered G Corp. H. Manager
   PL: Zwabiony gnijący dyrektor z dawnego G Corp.
780. [[refraction] Wróg / część [8530] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8530].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [[refraction] Wróg / część [853001] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853001].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
782. [[refraction] Wróg / część [853001] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853001].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [[refraction] Wróg / część [8531] — nazwa] 침착한 K사 검문소 요원
   źródło: Enemies_Refraction.json :: dataList[id=8531].name
   limit: do 50 znaków
   EN: Calm K Corp. Checkpoint Security
   PL: Spokojny ochroniarz punktu kontrolnego K Corp.
784. [[refraction] Wróg / część [8531] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8531].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [[refraction] Wróg / część [853101] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853101].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [[refraction] Wróg / część [853101] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853101].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [[refraction] Wróg / część [8532] — nazwa] 든든한 K사 검문소 요원
   źródło: Enemies_Refraction.json :: dataList[id=8532].name
   limit: do 50 znaków
   EN: Reliable K Corp. Checkpoint Security
   PL: Niezawodny ochroniarz punktu kontrolnego K Corp.
788. [[refraction] Wróg / część [8532] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8532].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [[refraction] Wróg / część [853201] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853201].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [[refraction] Wróg / część [853201] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853201].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [[refraction] Wróg / część [8533] — nazwa] 크로머
   źródło: Enemies_Refraction.json :: dataList[id=8533].name
   limit: do 40 znaków
   EN: Kromer
   PL: Kromer
792. [[refraction] Wróg / część [8533] — opis] 적 잡몹
   źródło: Enemies_Refraction.json :: dataList[id=8533].desc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [[refraction] Wróg / część [853301] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853301].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [[refraction] Wróg / część [853301] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853301].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [[refraction] Wróg / część [8534] — nazwa] K사 3등급 직원
   źródło: Enemies_Refraction.json :: dataList[id=8534].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [[refraction] Wróg / część [8534] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8534].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
797. [[refraction] Wróg / część [853401] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853401].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [[refraction] Wróg / część [853401] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853401].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
799. [[refraction] Wróg / część [8535] — nazwa] 나아가려 하는 이단심문관
   źródło: Enemies_Refraction.json :: dataList[id=8535].name
   limit: do 40 znaków
   EN: Proceeding Inquisitor
   PL: Prący naprzód Inkwizytor
800. [[refraction] Wróg / część [8535] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8535].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [[refraction] Wróg / część [853501] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853501].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [[refraction] Wróg / część [853501] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853501].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [[refraction] Wróg / część [8536] — nazwa] 네 발 짐승
   źródło: Enemies_Refraction.json :: dataList[id=8536].name
   limit: do 40 znaków
   EN: Four-legged Beast
   PL: Czworonożna Bestia
804. [[refraction] Wróg / część [8536] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8536].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
805. [[refraction] Wróg / część [853601] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853601].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [[refraction] Wróg / część [853601] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853601].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [[refraction] Wróg / część [8537] — nazwa] 굴절된 단수어
   źródło: Enemies_Refraction.json :: dataList[id=8537].name
   limit: do 40 znaków
   EN: Refracted Headless Ichthys
   PL: Załamana Bezgłowa Ryba
808. [[refraction] Wróg / część [8537] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8537].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [[refraction] Wróg / część [853701] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853701].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [[refraction] Wróg / część [853701] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853701].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [[refraction] Wróg / część [853702] — nazwa] 왼다리
   źródło: Enemies_Refraction.json :: dataList[id=853702].name
   (powtórzenie elementu 743 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [[refraction] Wróg / część [853702] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853702].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [[refraction] Wróg / część [853703] — nazwa] 오른다리
   źródło: Enemies_Refraction.json :: dataList[id=853703].name
   (powtórzenie elementu 745 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [[refraction] Wróg / część [853703] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853703].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [[refraction] Wróg / część [853704] — nazwa] 꼬리
   źródło: Enemies_Refraction.json :: dataList[id=853704].name
   (powtórzenie elementu 747 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [[refraction] Wróg / część [853704] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853704].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [[refraction] Wróg / część [8538] — nazwa] 골목파수견
   źródło: Enemies_Refraction.json :: dataList[id=8538].name
   limit: do 40 znaków
   EN: Alleyway Watchdog
   PL: Zaułkowy Pies Stróżujący
818. [[refraction] Wróg / część [8538] — opis] 본체
   źródło: Enemies_Refraction.json :: dataList[id=8538].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [[refraction] Wróg / część [853801] — nazwa] 몸통
   źródło: Enemies_Refraction.json :: dataList[id=853801].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [[refraction] Wróg / część [853801] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853801].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [[refraction] Wróg / część [853802] — nazwa] 전봇대
   źródło: Enemies_Refraction.json :: dataList[id=853802].name
   (powtórzenie elementu 713 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [[refraction] Wróg / część [853802] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853802].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [[refraction] Wróg / część [853803] — nazwa] 사람
   źródło: Enemies_Refraction.json :: dataList[id=853803].name
   (powtórzenie elementu 715 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [[refraction] Wróg / część [853803] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853803].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [[refraction] Wróg / część [853804] — nazwa] 머리
   źródło: Enemies_Refraction.json :: dataList[id=853804].name
   (powtórzenie elementu 717 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [[refraction] Wróg / część [853804] — opis] 부위
   źródło: Enemies_Refraction.json :: dataList[id=853804].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction
- grupa rozdziału/trybu: `refraction` · plik: `Skills_Abnormality_Refraction.json`

827. [Umiejętność wroga [851001] (ulepszenie 1) — nazwa] 울음 찰싹
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851001].levelList[level=1].name
   limit: do 40 znaków
   EN: Crying Slap
   PL: Płaczliwy Klaps
828. [Umiejętność wroga [851001] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -15
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 15 SP
   PL: [WhenUse] Poczytalność celu -15
829. [Umiejętność wroga [851001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠 5, 침잠 횟수 5 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Sinking and +5 Sinking Count
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie (moc 5, licznik 5)
830. [Umiejętność wroga [851002] (ulepszenie 1) — nazwa] 우울음 철썩
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851002].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Slap
   PL: Ponury Chlast
831. [Umiejętność wroga [851002] (ulepszenie 1) — opis] [StartDuel] 대상의 정신력 +5
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartDuel]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [StartDuel] Target heals 5 SP
   PL: [StartDuel] Poczytalność celu +5
832. [Umiejętność wroga [851002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AlwaysUse] 피해의 절반만큼 정신력 피해를 입힘
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlwaysUse]
   znaczenie tagów: [AlwaysUse] = [상시] / [Constant]
   EN: [AlwaysUse] Deal SP damage by half of damage displayed
   PL: [AlwaysUse] Zadaje obrażenia Poczytalności równe połowie obrażeń
833. [Umiejętność wroga [851002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [AlwaysUse] 피해는 0이 됨
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlwaysUse]
   znaczenie tagów: [AlwaysUse] = [상시] / [Constant]
   EN: [AlwaysUse] No HP damage is dealt
   PL: [AlwaysUse] Obrażenia HP wynoszą 0
834. [Umiejętność wroga [851003] (ulepszenie 1) — nazwa] 녹아내릴 눈알
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851003].levelList[level=1].name
   limit: do 40 znaków
   EN: Melty Eyeball
   PL: Rozpływająca się Gałka Oczna
835. [Umiejętność wroga [851003] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -5\n정신력이 0 미만인 대상 공격 시 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 5 SP\nIf target’s SP is below 0, +10% Damage
   PL: [WhenUse] Poczytalność celu -5\nPrzy ataku na cel z Poczytalnością poniżej 0: obrażenia +10%
836. [Umiejętność wroga [851003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 체력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal bonus damage by target’s Sinking
   PL: [OnSucceedAttackHead] Dodatkowe obrażenia HP równe wartości Zatonięcia
837. [Umiejętność wroga [851003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal bonus SP damage by target’s Sinking
   PL: [OnSucceedAttackHead] Dodatkowe obrażenia Poczytalności równe wartości Zatonięcia
838. [Umiejętność wroga [851004] (ulepszenie 1) — nazwa] 몰아치는 우울
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].name
   limit: do 40 znaków
   EN: Gushing Gloom
   PL: Napór Przygnębienia
839. [Umiejętność wroga [851004] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -5\n침잠이 가장 많은 대상 우선 공격
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 5 SP\nTargets the enemy with the most Sinking
   PL: [WhenUse] Poczytalność celu -5\nAtakuje najpierw cel z największym Zatonięciem
840. [Umiejętność wroga [851004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
841. [Umiejętność wroga [851004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 체력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Umiejętność wroga [851004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [851005] (ulepszenie 1) — nazwa] 눈알추
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851005].levelList[level=1].name
   limit: do 40 znaków
   EN: Eyeball Weight
   PL: Ciężarek z Gałki Ocznej
844. [Umiejętność wroga [851005] (ulepszenie 1) — opis] [DefeatDuel] 모든 스킬 취소.\n[DefeatDuel] 취약 3 얻음\n정신력이 0 미만인 대상 공격 시 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851005].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Cancel all skills\n[DefeatDuel] Gain 3 Fragile\nIf the target is below 0 SP, +10% Damage
   PL: [DefeatDuel] Anuluje wszystkie umiejętności.\n[DefeatDuel] Zyskuje Podatność 3\nPrzy ataku na cel z Poczytalnością poniżej 0: obrażenia +10%
845. [Umiejętność wroga [851005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상이 가지고 있는 침잠, 침잠 횟수를 2배로 만듦
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Double target’s Sinking and its Count
   PL: [OnSucceedAttackHead] Podwaja Zatonięcie i jego licznik na celu
846. [Umiejętność wroga [851006] (ulepszenie 1) — nazwa] 녹아내린 눈알
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851006].levelList[level=1].name
   limit: do 40 znaków
   EN: Melted Eyeball
   PL: Roztopiona Gałka Oczna
847. [Umiejętność wroga [851006] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -5\n정신력이 0 미만인 대상 공격 시 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851006].levelList[level=1].desc
   (powtórzenie elementu 835 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Umiejętność wroga [851006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Umiejętność wroga [851007] (ulepszenie 1) — nazwa] 녹아내린 눈알
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851007].levelList[level=1].name
   (powtórzenie elementu 846 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [Umiejętność wroga [851007] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -5\n정신력이 0 미만인 대상 공격 시 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851007].levelList[level=1].desc
   (powtórzenie elementu 835 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność wroga [851007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠만큼 추가 체력 피해
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Umiejętność wroga [851008] (ulepszenie 1) — nazwa] 꾸엉
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851008].levelList[level=1].name
   limit: do 40 znaków
   EN: Croohoo
   PL: Kłuuu
853. [Umiejętność wroga [851008] (ulepszenie 1) — opis] [StartBattle] 보호 2 얻음
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851008].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 2 Protection
   PL: [StartBattle] Zyskuje Ochronę 2
854. [Umiejętność wroga [851901] (ulepszenie 1) — nazwa] 마을 견학 캠페인 준비
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851901].levelList[level=1].name
   limit: do 40 znaków
   EN: Booting Town Tour
   PL: Przygotowanie Zwiedzania Miasteczka
855. [Umiejętność wroga [851901] (ulepszenie 1) — opis] [WhenUse] 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain +4 Charge Count
   PL: [WhenUse] Licznik Ładunku +4
856. [Umiejętność wroga [851902] (ulepszenie 1) — nazwa] 견학 환영 인사
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851902].levelList[level=1].name
   limit: do 40 znaków
   EN: Welcome to the Tour
   PL: Powitanie Zwiedzających
857. [Umiejętność wroga [851902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 더하기 코인 약화 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Plus Coin Drop next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Osłabienie Monet Dodatnich 1
858. [Umiejętność wroga [851903] (ulepszenie 1) — nazwa] 협조하십시오!
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851903].levelList[level=1].name
   limit: do 40 znaków
   EN: Please Cooperate!
   PL: Prosimy o współpracę!
859. [Umiejętność wroga [851903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
860. [Umiejętność wroga [851904] (ulepszenie 1) — nazwa] 전입 신고 처리
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851904].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Transfer Reg
   PL: Rozpatrzenie Zgłoszenia Meldunkowego
861. [Umiejętność wroga [851904] (ulepszenie 1) — opis] [WhenUse] 충전 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Spend all Charge Count
   PL: [WhenUse] Zużywa cały licznik Ładunku
862. [Umiejętność wroga [851904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 구속 부여.
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Put target in Captivity
   PL: [OnSucceedAttack] Nakłada na cel Niewolę.
863. [Umiejętność wroga [851905] (ulepszenie 1) — nazwa] 이제부터 잘 부탁드려요. 이웃씨
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851905].levelList[level=1].name
   limit: do 50 znaków
   EN: Pleased to Meet You, Dear Neighbor
   PL: Liczę na dobrą współpracę, sąsiedzie
864. [Umiejętność wroga [851905] (ulepszenie 1) — opis] [CantDuel]\n잡고 있는 대상 공격
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nAttacks target in Captivity
   PL: [CantDuel]\nAtakuje schwytany cel
865. [Umiejętność wroga [851905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 10 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 10
866. [Umiejętność wroga [851906] (ulepszenie 1) — nazwa] 시스템 이상 감지
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].name
   limit: do 40 znaków
   EN: System Error Detected
   PL: Wykryto Błąd Systemu
867. [Umiejętność wroga [851906] (ulepszenie 1) — opis] 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].desc
   limit: do 120 znaków
   EN: Become Staggered next turn
   PL: W następnej turze wpada w stan przełamania
868. [Umiejętność wroga [851906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 충전 횟수 2소모하여, 화상 5 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend 2 Charge to inflict 5 Burn
   PL: [OnSucceedAttack] Zużywa 2 punkty licznika Ładunku, by nałożyć: Oparzenie 5
869. [Umiejętność wroga [851906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 충전 횟수 2소모하여, 화상 5 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Umiejętność wroga [851907] (ulepszenie 1) — nazwa] 전산 처리 진행 중
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851907].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Computation
   PL: Trwa Przetwarzanie Danych
871. [Umiejętność wroga [851907] (ulepszenie 1) — opis] [WhenUse] 보호 5를 얻음
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 5 Protection
   PL: [WhenUse] Zyskuje Ochronę 5
872. [Umiejętność wroga [851908] (ulepszenie 1) — nazwa] 재부팅 중...
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851908].levelList[level=1].name
   limit: do 40 znaków
   EN: Rebooting…
   PL: Ponowne uruchamianie…
873. [Umiejętność wroga [851909] (ulepszenie 1) — nazwa] 신규 전입 신고 처리
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851909].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Transfer Reg
   PL: Rejestracja Nowego Zameldowania
874. [Umiejętność wroga [851909] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n체력이 가장 많은 대상 공격\n[WhenUse] 충전 전부 소모
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851909].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\n[CantChangeTarget]\nTargets unit with most HP\n[WhenUse] Spend all Charge
   PL: [CantDuel]\n[CantChangeTarget]\nAtakuje cel z najwyższym HP\n[WhenUse] Zużywa cały Ładunek
875. [Umiejętność wroga [851909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 구속 부여.
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 862 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Umiejętność wroga [852101] (ulepszenie 1) — nazwa] 출입 금지
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852101].levelList[level=1].name
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Umiejętność wroga [852101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 1
878. [Umiejętność wroga [852102] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852102].levelList[level=1].name
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [852102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 3
880. [Umiejętność wroga [852102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3)
881. [Umiejętność wroga [852103] (ulepszenie 1) — nazwa] 출입 차단
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [Umiejętność wroga [852103] (ulepszenie 1) — opis] [DefeatDuel] 체력 10 회복
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Heal 10 HP
   PL: [DefeatDuel] Odzyskuje 10 pkt HP
883. [Umiejętność wroga [852103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +2)
884. [Umiejętność wroga [852103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 위력만큼 체력 피해\n상대 파열 전부 소모.
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal HP damage equal to Rupture Potency\nRemove all Rupture from target
   PL: [OnSucceedAttackHead] Zadaje obrażenia HP równe mocy Rozerwania\nZużywa całe Rozerwanie celu.
885. [Umiejętność wroga [852301] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852301].levelList[level=1].name
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
886. [Umiejętność wroga [852301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 879 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [852302] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852302].levelList[level=1].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
888. [Umiejętność wroga [852302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 879 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Umiejętność wroga [852303] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852303].levelList[level=1].name
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
890. [Umiejętność wroga [852303] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852303].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the most HP
   PL: Atakuje najpierw cel z najwyższym HP
891. [Umiejętność wroga [852303] (ulepszenie 1) — moneta 2, efekt 1 — opis] 1코인이 앞면이라면 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 1 lands Heads, +10% Damage
   PL: Jeśli moneta 1 wypadnie orłem: obrażenia +10%
892. [Umiejętność wroga [852303] (ulepszenie 1) — moneta 3, efekt 1 — opis] 2코인이 앞면이라면 피해량 +10%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 2 lands Heads, +10% Damage
   PL: Jeśli moneta 2 wypadnie orłem: obrażenia +10%
893. [Umiejętność wroga [852303] (ulepszenie 1) — moneta 4, efekt 1 — opis] 2, 3코인이 앞면이라면 피해량 +30%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coins 2 & 3 land Heads, +30% Damage
   PL: Jeśli monety 2 i 3 wypadną orłem: obrażenia +30%
894. [Umiejętność wroga [852701] (ulepszenie 1) — nazwa] 보시
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852701].levelList[level=1].name
   limit: do 40 znaków
   EN: Dāna
   PL: Jałmużna
895. [Umiejętność wroga [852701] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 아군 1명에게 보호 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 2 Protection to a random other ally
   PL: [WhenUse] Nakłada na 1 sojusznika (prócz siebie): Ochrona 2
896. [Umiejętność wroga [852701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 감소 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Damage Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Obrażeń 3
897. [Umiejętność wroga [852702] (ulepszenie 1) — nazwa] 설법
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852702].levelList[level=1].name
   limit: do 40 znaków
   EN: Expound Sutras
   PL: Głoszenie Dharmy
898. [Umiejętność wroga [852702] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 아군 1명에게 공격 위력 증가 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 2 Attack Power Up to a random other ally
   PL: [WhenUse] Nakłada na 1 sojusznika (prócz siebie): Wzrost Mocy Ataku 2
899. [Umiejętność wroga [852702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 무작위 아군 1명에게 피해량 증가 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply 2 Attack Power Up to a random other ally next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na 1 losowego sojusznika: Wzrost Obrażeń 2
900. [Umiejętność wroga [852703] (ulepszenie 1) — nazwa] 마하수리
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852703].levelList[level=1].name
   limit: do 40 znaków
   EN: Mahāsrī
   PL: Mahāsrī
901. [Umiejętność wroga [852703] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 보호 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Give 3 Protection next turn
   PL: [WhenUse] Nakłada na następną turę: Ochrona 3
902. [Umiejętność wroga [852704] (ulepszenie 1) — nazwa] 사바하
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852704].levelList[level=1].name
   limit: do 40 znaków
   EN: Svāhā
   PL: Svāhā
903. [Umiejętność wroga [852704] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 피해량 증가 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Give 3 Damage Up next turn
   PL: [WhenUse] Nakłada na następną turę: Wzrost Obrażeń 3
904. [Umiejętność wroga [852705] (ulepszenie 1) — nazwa] 반야바라밀
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852705].levelList[level=1].name
   limit: do 40 znaków
   EN: Prajñāpāramitā
   PL: Prajñāpāramitā
905. [Umiejętność wroga [852705] (ulepszenie 1) — opis] [CantIdentify] 업보가 가장 높은 대상에게 사용\n대상의 업보에 비례하여 피해량 증가(업보당 +2%)\n업보가 없는 대상에게는 피해량 -50%
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852705].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify] Targets the unit with the most Karma\nDeal more damage based on target’s Karma (+2% per Count)\nIf target has no Karma, -50% Damage
   PL: [CantIdentify] Używa na celu z największą Karmą\nObrażenia rosną proporcjonalnie do Karmy celu (+2% za punkt)\nObrażenia zadawane celom bez Karmy -50%
906. [Umiejętność wroga [852705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 업보가 있으면 업보 50 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Karma, inflict 50 Karma
   PL: [OnSucceedAttack] Jeśli cel ma Karmę, nakłada: Karma 50
907. [Umiejętność wroga [852706] (ulepszenie 1) — nazwa] 참선
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852706].levelList[level=1].name
   limit: do 40 znaków
   EN: Dhyāna
   PL: Medytacja Zen
908. [Umiejętność wroga [852706] (ulepszenie 1) — opis] [WinDuel] 자신에게 부여된 부정적 효과를 절반으로 감소시킴
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Halve negative status effects on this unit
   PL: [WinDuel] Zmniejsza o połowę negatywne efekty na sobie
909. [Umiejętność wroga [852706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 2
910. [Umiejętność wroga [852707] (ulepszenie 1) — nazwa] 강제공양
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852707].levelList[level=1].name
   limit: do 40 znaków
   EN: Compulsory Offering
   PL: Przymusowa Ofiara
911. [Umiejętność wroga [852707] (ulepszenie 1) — opis] [DefeatDuel] 자신을 제외한 무작위 아군 1명에게 업보 20 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852707].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Apply 20 Karma to a random other ally next turn
   PL: [DefeatDuel] Nakłada na 1 losowego sojusznika (prócz siebie): Karma 20
912. [Umiejętność wroga [852707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 업보를 20 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 20 Karma
   PL: [OnSucceedAttack] Nakłada: Karma 20
913. [Umiejętność wroga [852708] (ulepszenie 1) — nazwa] 죽비타작
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852708].levelList[level=1].name
   limit: do 40 znaków
   EN: Sluggard Waker
   PL: Chłosta Kołatką
914. [Umiejętność wroga [852708] (ulepszenie 1) — opis] [DefeatDuel] 자신을 제외한 무작위 아군 1명에게 업보 20 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852708].levelList[level=1].desc
   (powtórzenie elementu 911 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [852708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 업보를 10 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Karma
   PL: [OnSucceedAttack] Nakłada: Karma 10
916. [Umiejętność wroga [852708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 업보를 10 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 915 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Umiejętność wroga [852709] (ulepszenie 1) — nazwa] 만트라
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852709].levelList[level=1].name
   limit: do 40 znaków
   EN: Mantra
   PL: Mantra
918. [Umiejętność wroga [852709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 무작위 속성의 E.G.O 자원을 3개 제거
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove 3 E.G.O resources of a random Affinity
   PL: [OnSucceedAttack] Usuwa 3 zasoby E.G.O losowego typu
919. [Umiejętność wroga [852709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 무작위 속성의 E.G.O 자원을 3개 제거
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 918 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Umiejętność wroga [852710] (ulepszenie 1) — nazwa] 죽비타작
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852710].levelList[level=1].name
   (powtórzenie elementu 913 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Umiejętność wroga [852710] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852710].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
922. [Umiejętność wroga [852710] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 순환 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852710].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Samsara
   PL: [OnSucceedAttack] Nakłada: Obieg 1
923. [Umiejętność wroga [852710] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852710].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 3
924. [Umiejętność wroga [852710] (ulepszenie 1) — moneta 2, efekt 1 — opis] 다음 턴에 취약 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852710].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: Inflict 3 Fragile next turn
   PL: Nakłada na następną turę: Podatność 3
925. [Umiejętność wroga [852711] (ulepszenie 1) — nazwa] 모제 사바하
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852711].levelList[level=1].name
   limit: do 40 znaków
   EN: Bodhi Svāhā
   PL: Bodhi Svāhā
926. [Umiejętność wroga [852711] (ulepszenie 1) — opis] [WhenUse] 피해량 증가 10을 얻음\n흐트러짐 상태의 대상 우선 공격
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852711].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 10 Damage Up\nTargets Staggered enemies first
   PL: [WhenUse] Zyskuje Wzrost Obrażeń 10\nAtakuje najpierw cel w stanie przełamania
927. [Umiejętność wroga [852801] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852801].levelList[level=1].name
   limit: do 40 znaków
   EN: Drive
   PL: Wbicie
928. [Umiejętność wroga [852801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 피해량 감소 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Damage Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Obrażeń 1
929. [Umiejętność wroga [852802] (ulepszenie 1) — nazwa] ...씻어내노라
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852802].levelList[level=1].name
   limit: do 40 znaków
   EN: …Be Cleansed
   PL: …Zostańcie obmyci
930. [Umiejętność wroga [852802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 1
931. [Umiejętność wroga [852803] (ulepszenie 1) — nazwa] 이단 단죄
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852803].levelList[level=1].name
   limit: do 40 znaków
   EN: Inquisitional Retribution
   PL: Potępienie Herezji
932. [Umiejętność wroga [852803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 859 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [852901] (ulepszenie 1) — nazwa] 날렵하게~
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852901].levelList[level=1].name
   limit: do 40 znaków
   EN: Rápidamente~
   PL: Zwinnie~
934. [Umiejętność wroga [852901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 더하기 코인 약화 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 857 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Umiejętność wroga [852902] (ulepszenie 1) — nazwa] 파냐타 파티~!
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852902].levelList[level=1].name
   limit: do 40 znaków
   EN: Pañata Party~!
   PL: Pañata Party~!
936. [Umiejętność wroga [852902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 더하기 코인 약화 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Plus Coin Drop next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Osłabienie Monet Dodatnich 2
937. [Umiejętność wroga [852902] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852902].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 1
938. [Umiejętność wroga [853001] (ulepszenie 1) — nazwa] 육체 파동
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=853001].levelList[level=1].name
   limit: do 40 znaków
   EN: Flesh Surge
   PL: Fala Ciała
939. [Umiejętność wroga [853001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 마비 2 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=853001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 2
940. [Umiejętność wroga [853002] (ulepszenie 1) — nazwa] 정신 장악
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=853002].levelList[level=1].name
   limit: do 40 znaków
   EN: Dominate Mind
   PL: Zawładnięcie Umysłem
941. [Umiejętność wroga [853002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 감소 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=853002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Damage Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Obrażeń 1

## [refraction] Pasywka wroga: Passives_Abnormality_Refraction
- plik gry: `Passives_Abnormality_Refraction.json`

942. [[refraction] Pasywka wroga [850101] — nazwa] 기억된 강화 육체
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=850101].name
   limit: do 40 znaków
   EN: Reminisced Augmentation
   PL: Zapamiętane Wzmocnione Ciało
943. [[refraction] Pasywka wroga [850101] — opis] 체력이 50% 미만일 때 턴 시작 시 최대 체력의 20% 회복
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=850101].desc
   limit: do 120 znaków
   EN: At the start of the turn, if at less than 50% HP, heal 20% of Max HP.
   PL: Gdy HP jest poniżej 50%, na początku tury odzyskuje 20% maks. HP
944. [[refraction] Pasywka wroga [851001] — nazwa] 우울한 소리
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851001].name
   limit: do 40 znaków
   EN: Gloomy Noises
   PL: Ponure Dźwięki
945. [[refraction] Pasywka wroga [851001] — opis] 합 패배 시, 취약 1을 얻음.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851001].desc
   limit: do 120 znaków
   EN: After losing a clash, gain 1 Fragile.
   PL: Po przegranym starciu zyskuje Podatność 1.
946. [[refraction] Pasywka wroga [851002] — nazwa] 푸른 진액
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851002].name
   limit: do 40 znaków
   EN: Blue Resin
   PL: Niebieska Żywica
947. [[refraction] Pasywka wroga [851002] — opis] 눈 부위 파괴 시, 정신력이 가장 낮은 적 정신력 35 감소.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851002].desc
   limit: do 120 znaków
   EN: When an Eye Part breaks, the enemy with the least SP loses 35 SP.
   PL: Po zniszczeniu oka Poczytalność wroga z najniższą Poczytalnością -35.
948. [[refraction] Pasywka wroga [851003] — nazwa] 짓물린 취약점
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851003].name
   limit: do 40 znaków
   EN: Septic Weakness
   PL: Ropiejący Słaby Punkt
949. [[refraction] Pasywka wroga [851003] — opis] 턴 시작 시, 부위 파괴 상태라면 취약 3을 얻음.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851003].desc
   limit: do 120 znaków
   EN: At the start of the turn, gain 3 Fragile if the Part is broken.
   PL: Jeśli na początku tury część jest zniszczona, zyskuje Podatność 3.
950. [[refraction] Pasywka wroga [851901] — nazwa] 마을 견학 캠페인 시작
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851901].name
   limit: do 40 znaków
   EN: Initiating Town Tour
   PL: Start Zwiedzania Miasteczka
951. [[refraction] Pasywka wroga [851901] — opis] 턴 시작 시 충전이 10 이상이면 패턴이 변경된다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=851901].desc
   limit: do 120 znaków
   EN: At the start of the turn, if Charge Count is at 10+, change behavior.
   PL: Jeśli na początku tury Ładunek wynosi co najmniej 10, zmienia się schemat.
952. [[refraction] Pasywka wroga [852001] — nazwa] 파손 감지!
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852001].name
   limit: do 40 znaków
   EN: Damage Detected!
   PL: Wykryto uszkodzenie!
953. [[refraction] Pasywka wroga [852001] — opis] 이 유닛이 처치되면 kqe-1j-23가 피해를 100 받고, 다음 턴에 흐트러짐 상태가 된다.\n이후 이번 전투동안 팔을 활용한 스킬을 사용할 수 없게 된다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852001].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit is defeated, Kqe-1j-23 takes 100 damage and becomes Staggered next turn.\nIt then loses arm-related skills for the rest of the battle.
   PL: Po zniszczeniu tej jednostki kqe-1j-23 otrzymuje 100 pkt obrażeń i w następnej turze wpada w stan przełamania.\nDo końca tej walki nie może już używać umiejętności wykorzystujących ramiona.
954. [[refraction] Pasywka wroga [852101] — nazwa] 과부하
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852101].name
   limit: do 40 znaków
   EN: Overload
   PL: Przeciążenie
955. [[refraction] Pasywka wroga [852101] — opis] 턴 시작 시 체력이 60 이하라면, 강화 상태가 된다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852101].desc
   limit: do 120 znaków
   EN: At the start of the turn, if below 60 HP, enter a powered-up state.
   PL: Jeśli na początku tury HP wynosi 60 lub mniej, wchodzi w stan wzmocnienia.
956. [[refraction] Pasywka wroga [852301] — nazwa] 과부하 HP탄
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852301].name
   (powtórzenie elementu 478 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [[refraction] Pasywka wroga [852301] — opis] 턴 시작 시, 피해량 증가 2, 취약 2 얻음.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852301].desc
   limit: do 120 znaków
   EN: At the start of the turn, gain 2 Damage Up and 2 Fragile.
   PL: Na początku tury zyskuje: Wzrost Obrażeń 2, Podatność 2.
958. [[refraction] Pasywka wroga [852701] — nazwa] 참선
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852701].name
   (powtórzenie elementu 907 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [[refraction] Pasywka wroga [852701] — opis] 아군이 살아있으면, 턴 시작 시마다 보호 10을 얻는다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852701].desc
   limit: do 120 znaków
   EN: At the start of the turn, if an ally is present, gain 10 Protection.
   PL: Póki żyje sojusznik, na początku każdej tury zyskuje Ochronę 10.
960. [[refraction] Pasywka wroga [852702] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852702].name
   limit: do 40 znaków
   EN: ANIKSHANA
   PL: Nic Tu nie Ma
961. [[refraction] Pasywka wroga [852702] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852702].desc
   limit: do 120 znaków
   EN: NOT FOR SEEING OR LOOKING AT
   PL: Nic tu nie ma
962. [[refraction] Pasywka wroga [852703] — nazwa] 순환하는 업보
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852703].name
   limit: do 40 znaków
   EN: Cyclical Karma
   PL: Krążąca Karma
963. [[refraction] Pasywka wroga [852703] — opis] 모든 캐릭터가 공격 적중시마다 업보를 10씩 공격 대상에게 옮긴다. 합 횟수가 높을수록 옮겨지는 업보가 증가한다.(1합당 +5)\n아군이 살아있는 동안에는 나는 비워내느니에게는 업보가 옮겨지지 않는다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852703].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All units transfer 10 of their Karma to their targets after a successful attack.\n(5 more Karma is transferred per Clash count.)\nKarma is not transferred to My Form Empties as long as its allies are alive.
   PL: Każda postać przy każdym trafieniu przenosi na cel ataku 10 Karmy. Im więcej starć, tym więcej przenoszonej Karmy (+5 za starcie).\nDopóki żyją sojusznicy, Karma nie przenosi się na Moją Postać, która się Opróżnia.
964. [[refraction] Pasywka wroga [852704] — nazwa] 무아
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852704].name
   limit: do 40 znaków
   EN: Anatman
   PL: Nie-ja
965. [[refraction] Pasywka wroga [852704] — opis] 턴 시작 시 불상이 파괴된 상태면, 자신을 제외한 아군 1명에게 업보 30, 취약 3을 부여하고, 무아 상태에 들어간다. (무아: 스킬 패턴 변경. 모든 공격의 피아식별이 사라짐.)
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852704].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, if the Mūrti is broken, apply 30 Karma and 3 Fragile to a random other ally, then enter a mode of Anatman (Non-Self).\nDuring this state, the Abnormality’s behavior changes, and all its attacks target units indiscriminately.
   PL: Jeśli na początku tury Posąg Buddy jest zniszczony, nakłada na 1 sojusznika (prócz siebie): Karma 30, Podatność 3 i wchodzi w stan nie-ja. (Nie-ja: zmienia się schemat umiejętności. Wszystkie ataki przestają rozróżniać swoich od wrogów.)
966. [[refraction] Pasywka wroga [852705] — nazwa] 변
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852705].name
   limit: do 40 znaków
   EN: Nirmāna
   PL: Przemiana
967. [[refraction] Pasywka wroga [852705] — opis] 불상이 재생될 때마다, 불상의 최대 체력이 20% 상승한다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852705].desc
   limit: do 120 znaków
   EN: Whenever the Mūrti recovers, its Max HP increases by 20%.
   PL: Przy każdym odrodzeniu Posągu Buddy jego maks. HP rośnie o 20%.
968. [[refraction] Pasywka wroga [852706] — nazwa] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852706].name
   limit: do 40 znaków
   EN: THREE WISE TEXTS
   PL: Nic Tu nie Ma
969. [[refraction] Pasywka wroga [852706] — opis] 나오면 안되는 텍스트
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852706].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: SEE OF NO TEXT HERE\nHEAR OF NO TEXT HERE\nSPEAK OF NO TEXT HERE
   PL: Nic tu nie ma
970. [[refraction] Pasywka wroga [852707] — nazwa] 수복
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852707].name
   limit: do 40 znaków
   EN: Bhaishajya
   PL: Odnowa
971. [[refraction] Pasywka wroga [852707] — opis] 턴 시작 시, 체력 전체 회복.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852707].desc
   limit: do 120 znaków
   EN: At the start of the turn, fully recover HP.
   PL: Na początku tury odzyskuje całe HP.
972. [[refraction] Pasywka wroga [852102] — nazwa] HP 앰플 주입
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852102].name
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [[refraction] Pasywka wroga [852102] — opis] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회, 흐트러짐 상태라면 흐트러짐 해제)
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852102].desc
   limit: do 160 znaków
   EN: Turn Start: If this unit's HP is not at full, heal 25% HP (max 3 times; recover from Stagger if this unit is Staggered)
   PL: Jeśli na początku tury brakuje HP, odzyskuje 25% maks. HP (maks. 3 razy; w stanie przełamania wychodzi z niego)
