# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część q) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror7-extreme
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality_Mirror7-extreme.json`

1. [Umiejętność wroga [139001] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139001].levelList[level=1].name
   limit: do 40 znaków
   EN: Slam
   PL: Grzmotnięcie
2. [Umiejętność wroga [139001] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Combustion]이나 [Laceration]이 있으면, 기본 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has [Combustion] or [Laceration], Base Power +2
   PL: [WhenUse] Jeśli cel ma efekt [Combustion] lub [Laceration]: moc bazowa +2
3. [Umiejętność wroga [139001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
4. [Umiejętność wroga [139001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +4)
5. [Umiejętność wroga [139002] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139002].levelList[level=1].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
6. [Umiejętność wroga [139002] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Combustion]이나 [Laceration]이 있으면, 기본 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139002].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [Umiejętność wroga [139002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Umiejętność wroga [139002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
9. [Umiejętność wroga [139003] (ulepszenie 1) — nazwa] 땅울림
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139003].levelList[level=1].name
   limit: do 40 znaków
   EN: Quake
   PL: Drżenie ziemi
10. [Umiejętność wroga [139003] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Combustion]이나 [Laceration]이 있으면, 합 위력 +3
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has [Combustion] or [Laceration], Clash Power +3
   PL: [WhenUse] Jeśli cel ma efekt [Combustion] lub [Laceration]: siła starcia +3
11. [Umiejętność wroga [139003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
12. [Umiejętność wroga [139004] (ulepszenie 1) — nazwa] 산제물 의식
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139004].levelList[level=1].name
   limit: do 40 znaków
   EN: Live Offering
   PL: Żywa ofiara
13. [Umiejętność wroga [139004] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Combustion]이나 [Laceration]이 있으면, 합 위력 +3
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139004].levelList[level=1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Umiejętność wroga [139004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] (licznik +3)
15. [Umiejętność wroga [139005] (ulepszenie 1) — nazwa] 타오르는 우주
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139005].levelList[level=1].name
   limit: do 40 znaków
   EN: Universe Aflame
   PL: Płonący wszechświat
16. [Umiejętność wroga [139006] (ulepszenie 1) — nazwa] 굳건한 제단
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139006].levelList[level=1].name
   limit: do 40 znaków
   EN: Stalwart Altar
   PL: Niewzruszony ołtarz
17. [Umiejętność wroga [139006] (ulepszenie 1) — opis] [StartBattle] [Combustion]이 있는 모든 적의 [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139006].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Combustion]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Combustion] = 화상 / Burn
   EN: [StartBattle] Inflict +3 [Combustion] Count on all enemies that have [Combustion]
   PL: [StartBattle] Wszyscy wrogowie z efektem [Combustion]: licznik Oparzenia +3
18. [Umiejętność wroga [139007] (ulepszenie 1) — nazwa] 타오르는 우주
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139007].levelList[level=1].name
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność wroga [139007] (ulepszenie 1) — opis] [CantDuel]\n아군을 타겟으로 지정
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139007].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nTargets allies
   PL: [CantDuel]\nBierze na cel sojuszników
20. [Umiejętność wroga [139101] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139101].levelList[level=1].name
   limit: do 40 znaków
   EN: Lunge
   PL: Pchnięcie
21. [Umiejętność wroga [139101] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Clash Power +1 for every other surviving Doomsday Clay Doll
   PL: [WhenUse] Siła starcia +1 za każdą inną żywą Glinianą Lalkę Zagłady
22. [Umiejętność wroga [139101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność wroga [139102] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139102].levelList[level=1].name
   limit: do 40 znaków
   EN: Claw
   PL: Drapnięcie
24. [Umiejętność wroga [139102] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139102].levelList[level=1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [139102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
26. [Umiejętność wroga [139102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność wroga [139201] (ulepszenie 1) — nazwa] 불 뿜기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139201].levelList[level=1].name
   limit: do 40 znaków
   EN: Belch Fire
   PL: Zionięcie ogniem
28. [Umiejętność wroga [139201] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Clash Power +2 for every other surviving Doomsday Clay Doll
   PL: [WhenUse] Siła starcia +2 za każdą inną żywą Glinianą Lalkę Zagłady
29. [Umiejętność wroga [139201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
30. [Umiejętność wroga [139201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, [Combustion] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If target has [Laceration], inflict 5 [Combustion]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: nakłada [Combustion] 5
31. [Umiejętność wroga [139202] (ulepszenie 1) — nazwa] 고통스러운 찌르기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139202].levelList[level=1].name
   limit: do 40 znaków
   EN: Severe Lunge
   PL: Bolesny wypad
32. [Umiejętność wroga [139202] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139202].levelList[level=1].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [139202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
34. [Umiejętność wroga [139202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
35. [Umiejętność wroga [139203] (ulepszenie 1) — nazwa] 고통스러운 할퀴기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].name
   limit: do 40 znaków
   EN: Raw Claw
   PL: Bolesne drapnięcie
36. [Umiejętność wroga [139203] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 살아있는 종말 토우 1명당 합 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność wroga [139203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [139203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, [Combustion] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [139203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [139203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [139301] (ulepszenie 1) — nazwa] 6463
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139301].levelList[level=1].name
   limit: do 40 znaków
   EN: 6463
   PL: 6463
42. [Umiejętność wroga [139301] (ulepszenie 1) — opis] [AccumulatedPastMirror] 50당 피해량 +10%\n[WhenUse] 대상의 [Vibration] 위력과 횟수의 합 10당 기본 위력 +1 (최대 3)\n[WhenUse] 자신의 [AccumulatedPastMirror]가 홀수이면, 이 스킬의 피해량 +30%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139301].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPastMirror], [WhenUse], [Vibration]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: Deal +10% damage for every 50 [AccumulatedPastMirror]\n[WhenUse] Base Power +1 for every 10 ([Vibration] Potency + Count) on target (max 3)\n[WhenUse] If this unit's [AccumulatedPastMirror] is an odd number, this Skill deals +30% damage
   PL: Obrażenia +10% za każde 50 pkt efektu [AccumulatedPastMirror]\n[WhenUse] Moc bazowa +1 za każde 10 sumy mocy i licznika efektu [Vibration] celu (maks. 3)\n[WhenUse] Jeśli [AccumulatedPastMirror] jest nieparzyste: obrażenia tej umiejętności +30%
43. [Umiejętność wroga [139301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5 (licznik +2)
44. [Umiejętność wroga [139301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
45. [Umiejętność wroga [139302] (ulepszenie 1) — nazwa] 6753
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139302].levelList[level=1].name
   limit: do 40 znaków
   EN: 6753
   PL: 6753
46. [Umiejętność wroga [139302] (ulepszenie 1) — opis] [AccumulatedPastMirror] 50당 피해량 +10%\n[WhenUse] 대상의 [Vibration] 위력과 횟수의 합 10당 기본 위력 +1 (최대 3)\n[WhenUse] 자신의 [AccumulatedPastMirror]가 짝수이면, [Protection] 3 얻음 (턴당 1회)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139302].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [AccumulatedPastMirror], [WhenUse], [Vibration], [Protection]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Protection] = 보호 / Protection
   EN: Deal +10% damage for every 50 [AccumulatedPastMirror]\n[WhenUse] Base Power +1 for every 10 ([Vibration] Potency + Count) on target (max 3)\n[WhenUse] If this unit's [AccumulatedPastMirror] is an even number, gain 3 [Protection] (once per turn)
   PL: Obrażenia +10% za każde 50 pkt efektu [AccumulatedPastMirror]\n[WhenUse] Moc bazowa +1 za każde 10 sumy mocy i licznika efektu [Vibration] celu (maks. 3)\n[WhenUse] Jeśli [AccumulatedPastMirror] jest parzyste, zyskuje: [Protection] 3 (1 raz na turę)
47. [Umiejętność wroga [139302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność wroga [139302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
49. [Umiejętność wroga [139303] (ulepszenie 1) — nazwa] 853
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].name
   limit: do 40 znaków
   EN: 853
   PL: 853
50. [Umiejętność wroga [139303] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 5 당, 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Clash Power +1 for every 5 [Breath] on self (max 3)
   PL: [WhenUse] Siła starcia +1 za każde 5 pkt efektu [Breath] na sobie (maks. 3)
51. [Umiejętność wroga [139303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [139303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [139303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 50% 만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Obrażenia przełamania równe 50% zadanych obrażeń
54. [Umiejętność wroga [139303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AccumulatedPastMirror]당 피해량 +1% (최대 50%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AccumulatedPastMirror]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past
   EN: [OnSucceedAttack] Deal +1% damage for every [AccumulatedPastMirror] (max 50%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [AccumulatedPastMirror] (maks. 50%)
55. [Umiejętność wroga [139304] (ulepszenie 1) — nazwa] 5384
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].name
   limit: do 40 znaków
   EN: 5384
   PL: 5384
56. [Umiejętność wroga [139304] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration] 위력과 횟수의 합 10당 합 위력 +2 (최대 4)\n[WhenUse] 모든 부위에 [Breath] 3, [Breath] 횟수 3을 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Breath] = 호흡 / Poise
   EN: [WhenUse] Clash Power +2 for every 10 ([Vibration] Potency + Count) on target (max 4)\n[WhenUse] All Parts gain 3 [Breath] and +3 [Breath] Count
   PL: [WhenUse] Siła starcia +2 za każde 10 sumy mocy i licznika efektu [Vibration] celu (maks. 4)\n[WhenUse] Wszystkie części zyskują: [Breath] 3 (licznik +3)
57. [Umiejętność wroga [139304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath]
   PL: [OnSucceedAttack] Obrażenia przełamania równe wartości efektu [Breath]
58. [Umiejętność wroga [139304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 3당 피해량 +20% (최대 100%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Deal +20% damage for every 3 [Breath] (max 100%)
   PL: [OnSucceedAttack] Obrażenia +20% za każde 3 punkty efektu [Breath] (maks. 100%)
59. [Umiejętność wroga [139304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 4를 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] All Parts gain 4 [Breath]
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 4
60. [Umiejętność wroga [139305] (ulepszenie 1) — nazwa] 6475384
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].name
   limit: do 40 znaków
   EN: 6475384
   PL: 6475384
61. [Umiejętność wroga [139305] (ulepszenie 1) — opis] [Breath]이 7 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 7+ [Breath], Coin Power +1
   PL: Jeśli [Breath] wynosi co najmniej 7: moc monety +1
62. [Umiejętność wroga [139305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath]이 5 이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Jeśli [Breath] wynosi co najmniej 5: obrażenia przełamania równe 50% zadanych obrażeń
63. [Umiejętność wroga [139305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 8, [Breath] 횟수 4를 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] All Parts gain 8 [Breath] and +4 [Breath] Count
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 8 (licznik +4)
64. [Umiejętność wroga [139305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [139305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [139306] (ulepszenie 1) — nazwa] 974569A
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139306].levelList[level=1].name
   limit: do 40 znaków
   EN: 974569A
   PL: 974569A
67. [Umiejętność wroga [139306] (ulepszenie 1) — opis] [Breath]이 10 이상이면, 스킬 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 10+ [Breath], Skill Power +2
   PL: Jeśli [Breath] wynosi co najmniej 10: moc umiejętności +2
68. [Umiejętność wroga [139306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AccumulatedPastMirror]당 피해량 +1% (최대 200%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccumulatedPastMirror]
   znaczenie tagów: [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past
   EN: Deal +1% damage for every [AccumulatedPastMirror] (max 200%)
   PL: Obrażenia +1% za każdy punkt efektu [AccumulatedPastMirror] (maks. 200%)
69. [Umiejętność wroga [139306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AccumulatedPastMirror] 50당 [VibrationExplosion] 1회. 대상의 [Vibration] 횟수 1 감소 (최대 5회 발동)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AccumulatedPastMirror], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AccumulatedPastMirror] = 축적된 과거 / Accumulated Past; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] for every 50 [AccumulatedPastMirror]; then, reduce target's [Vibration] Count by 1 (max 5 times)
   PL: [OnSucceedAttack] Za każde 50 pkt efektu [AccumulatedPastMirror] wywołuje: [VibrationExplosion] (1 raz). [Vibration] celu: licznik -1 (maks. 5 razy)
70. [Umiejętność wroga [139401] (ulepszenie 1) — nazwa] 끄!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139401].levelList[level=1].name
   limit: do 40 znaków
   EN: Kgh!
   PL: Kgh!
71. [Umiejętność wroga [139401] (ulepszenie 1) — opis] [WhenUse] 살아있는 닭 1마리당 합 위력 +1\n[WhenUse] 살아있는 닭 2마리당 부정적인 효과 부여량 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139401].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Clash Power +1 for every surviving Raw Chicken\n[WhenUse] Inflict +1 additional negative effect for every 2 surviving Raw Chicken
   PL: [WhenUse] Siła starcia +1 za każde żywe kurczę\n[WhenUse] Nakładana wartość negatywnych efektów +1 za każde 2 żywe kurczęta
72. [Umiejętność wroga [139401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność wroga [139401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
74. [Umiejętność wroga [139402] (ulepszenie 1) — nazwa] 끅
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].name
   limit: do 40 znaków
   EN: Khk
   PL: Khk
75. [Umiejętność wroga [139402] (ulepszenie 1) — opis] [WhenUse] 살아있는 닭 1마리당 합 위력 +1\n[WhenUse] 살아있는 닭 2마리당 부정적인 효과 부여량 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Umiejętność wroga [139402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [139402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [139402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [139402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 1, [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] and +5 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 1, [Vibration] 5
80. [Umiejętność wroga [139402] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139402].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
81. [Umiejętność wroga [139403] (ulepszenie 1) — nazwa] 끄그극!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139403].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh!
   PL: Kghhk!
82. [Umiejętność wroga [139403] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격\n[OnSucceedAttack] 생닭 생산
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: Prioritizes targets that have the lowest SP\n[OnSucceedAttack] Spawn a Raw Chicken
   PL: Atakuje najpierw cel z najniższą Poczytalnością\n[OnSucceedAttack] Tworzy surowego kurczaka
83. [Umiejętność wroga [139403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 7 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 7 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 7
84. [Umiejętność wroga [139403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 정신력 10 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 10 SP
   PL: [OnSucceedAttack] Poczytalność celu -10
85. [Umiejętność wroga [139404] (ulepszenie 1) — nazwa] 끄그극…
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139404].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh...
   PL: Kghhk…
86. [Umiejętność wroga [139404] (ulepszenie 1) — opis] [StartBattle] (살아있는 닭 x 100) 만큼 보호막 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain (surviving Raw Chicken x 100) Shield
   PL: [StartBattle] Zyskuje Tarczę równą (żywe kurczęta x 100)
87. [Umiejętność wroga [139501] (ulepszenie 1) — nazwa] 꼬옥곡
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139501].levelList[level=1].name
   limit: do 40 znaków
   EN: Cluckkegh
   PL: Koookghk
88. [Umiejętność wroga [139501] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격\n[WhenUse] 대상보다 속도가 낮으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139501].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes targets that have the lowest HP\n[WhenUse] If this unit's Speed is slower than the target's, gain Clash Power equal to this unit's Speed (max 3)
   PL: Atakuje najpierw cel z najniższym HP\n[WhenUse] Jeśli jednostka jest wolniejsza od celu, siła starcia rośnie o wartość własnej szybkości[TabExplain] (maks. 3)
89. [Umiejętność wroga [139501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
90. [Umiejętność wroga [139502] (ulepszenie 1) — nazwa] 꼬고꼭
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkbabawk
   PL: Kokokok
91. [Umiejętność wroga [139502] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격\n[WhenUse] 대상보다 속도가 낮으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [139502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Umiejętność wroga [139502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
94. [Umiejętność wroga [139502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 7 HP
   PL: [OnSucceedAttack] Odzyskuje 7 pkt HP
95. [Umiejętność wroga [139502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność wroga [139503] (ulepszenie 1) — nazwa] 끄극
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139503].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgh
   PL: Kghk
97. [Umiejętność wroga [139503] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 -15
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Target loses 15 SP
   PL: [OnSucceedEvade] Poczytalność celu -15
98. [Umiejętność wroga [139601] (ulepszenie 1) — nazwa] 끄끄끅!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139601].levelList[level=1].name
   limit: do 40 znaków
   EN: Khghgh!
   PL: Kghhk!
99. [Umiejętność wroga [139601] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +3\n[WhenUse] 대상보다 속도가 높으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139601].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: If this unit did not take damage in the previous turn, Coin Power +3\n[WhenUse] If this unit's Speed is faster than the target's, gain Clash Power equal to this unit's Speed (max 3)
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +3\n[WhenUse] Gdy własna szybkość przewyższa szybkość celu, siła starcia rośnie o wartość własnej szybkości[TabExplain] (maks. 3)
100. [Umiejętność wroga [139601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 3 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 3 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 3
101. [Umiejętność wroga [139602] (ulepszenie 1) — nazwa] 끄끄옥!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].name
   limit: do 40 znaków
   EN: Kawkbaawk!
   PL: Kghok!
102. [Umiejętność wroga [139602] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +3\n[WhenUse] 대상보다 속도가 높으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [139602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Umiejętność wroga [139602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Umiejętność wroga [139602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność wroga [139602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
107. [Umiejętność wroga [139603] (ulepszenie 1) — nazwa] 끄극!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139603].levelList[level=1].name
   limit: do 40 znaków
   EN: Krgh!
   PL: Kghk!
108. [Umiejętność wroga [139603] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 -15
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139603].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [139701] (ulepszenie 1) — nazwa] 끄극
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139701].levelList[level=1].name
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [139701] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격\n[WhenUse] 대상보다 속도가 낮으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139701].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes targets that have the highest HP\n[WhenUse] If this unit's Speed is slower than the target's, gain Clash Power equal to this unit's Speed (max 3)
   PL: Atakuje najpierw cel z najwyższym HP\n[WhenUse] Gdy własna szybkość jest niższa od szybkości celu, siła starcia rośnie o wartość własnej szybkości[TabExplain] (maks. 3)
111. [Umiejętność wroga [139701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2
112. [Umiejętność wroga [139702] (ulepszenie 1) — nazwa] 끄꾸우곡
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgaawahk
   PL: Kghuuok
113. [Umiejętność wroga [139702] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격\n[WhenUse] 대상보다 속도가 낮으면, 자신의 속도 만큼 합 위력 증가[TabExplain] (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [139702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Umiejętność wroga [139702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Umiejętność wroga [139702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność wroga [139702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1, [Paralysis] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Binding] and 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1, [Paralysis] 1
118. [Umiejętność wroga [139703] (ulepszenie 1) — nazwa] 끅!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139703].levelList[level=1].name
   limit: do 40 znaków
   EN: Khk!
   PL: Khk!
119. [Umiejętność wroga [139703] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 -15
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139703].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [139801] (ulepszenie 1) — nazwa] 울음 찰싹
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139801].levelList[level=1].name
   limit: do 40 znaków
   EN: Crying Slap
   PL: Płaczliwy klaps
121. [Umiejętność wroga [139801] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -15
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 15 SP
   PL: [WhenUse] Poczytalność celu -15
122. [Umiejętność wroga [139801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
123. [Umiejętność wroga [139801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5, [Sinking] 횟수 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking] and +5 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5 (licznik +5)
124. [Umiejętność wroga [139802] (ulepszenie 1) — nazwa] 우울음 철썩
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139802].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Slap
   PL: Ponury chlast
125. [Umiejętność wroga [139802] (ulepszenie 1) — opis] [StartDuel] 대상의 정신력 +10
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartDuel]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [StartDuel] Target heals 10 SP
   PL: [StartDuel] Poczytalność celu +10
126. [Umiejętność wroga [139802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AlwaysUse] 피해의 절반만큼 정신력 피해를 입힘
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlwaysUse]
   znaczenie tagów: [AlwaysUse] = [상시] / [Constant]
   EN: [AlwaysUse] Deal SP damage by half of damage displayed
   PL: [AlwaysUse] Zadaje obrażenia Poczytalności równe połowie obrażeń
127. [Umiejętność wroga [139802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [AlwaysUse] 피해는 0이 됨
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlwaysUse]
   znaczenie tagów: [AlwaysUse] = [상시] / [Constant]
   EN: [AlwaysUse] No HP damage is dealt
   PL: [AlwaysUse] Obrażenia HP wynoszą 0
128. [Umiejętność wroga [139803] (ulepszenie 1) — nazwa] 녹아내릴 눈알
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139803].levelList[level=1].name
   limit: do 40 znaków
   EN: Melty Eyeball
   PL: Rozpływająca się gałka oczna
129. [Umiejętność wroga [139803] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -10\n정신력이 0 미만인 대상 공격 시 피해량 +50%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 10 SP\nIf target's SP is below 0, deal +50% Damage
   PL: [WhenUse] Poczytalność celu -10\nPrzy ataku na cel z Poczytalnością poniżej 0: obrażenia +50%
130. [Umiejętność wroga [139803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking]만큼 추가 체력 피해
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Bonus HP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Dodatkowe obrażenia HP równe mocy efektu [Sinking] celu
131. [Umiejętność wroga [139803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking]만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Bonus SP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Dodatkowe obrażenia Poczytalności równe mocy efektu [Sinking] celu
132. [Umiejętność wroga [139804] (ulepszenie 1) — nazwa] 몰아치는 우울
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].name
   limit: do 40 znaków
   EN: Gushing Gloom
   PL: Napór przygnębienia
133. [Umiejętność wroga [139804] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -5\n[Sinking]이 가장 많은 대상 우선 공격\n정신력이 0 미만인 대상 공격 시 피해량 +30%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Target loses 5 SP\nPrioritizes targets that have the most [Sinking]\nIf target has less than 0 SP, deal +30% damage
   PL: [WhenUse] Poczytalność celu -5\nAtakuje najpierw cel z największą wartością [Sinking]\nPrzy ataku na cel z Poczytalnością poniżej 0: obrażenia +30%
134. [Umiejętność wroga [139804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
135. [Umiejętność wroga [139804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking]만큼 추가 체력 피해
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [139804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking]만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [139805] (ulepszenie 1) — nazwa] 눈알추
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139805].levelList[level=1].name
   limit: do 40 znaków
   EN: Eyeball Weight
   PL: Ciężarek z gałki ocznej
138. [Umiejętność wroga [139805] (ulepszenie 1) — opis] [DefeatDuel] 모든 스킬 취소\n[DefeatDuel] [Vulnerable] 3 얻음\n정신력이 0 미만인 대상 공격 시 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139805].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [Vulnerable]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [DefeatDuel] Cancel all Skills\n[DefeatDuel] Gain 3 [Vulnerable]\nIf target has less than 0 SP, deal +100% damage
   PL: [DefeatDuel] Anuluje wszystkie umiejętności\n[DefeatDuel] Zyskuje: [Vulnerable] 3\nPrzy ataku na cel z Poczytalnością poniżej 0: obrażenia +100%
139. [Umiejętność wroga [139805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 [Sinking], [Sinking] 횟수를 2배로 만듦
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Double target's [Sinking] and [Sinking] Count
   PL: [OnSucceedAttack] Podwaja efekt [Sinking] celu i jego licznik
140. [Umiejętność wroga [139806] (ulepszenie 1) — nazwa] 꾸엉
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139806].levelList[level=1].name
   limit: do 40 znaków
   EN: Croohoo
   PL: Kłuuu
141. [Umiejętność wroga [139806] (ulepszenie 1) — opis] [StartBattle] [Protection] 2 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139806].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] Gain 2 [Protection]
   PL: [StartBattle] Zyskuje: [Protection] 2
142. [Umiejętność wroga [139901] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139901].levelList[level=1].name
   limit: do 40 znaków
   EN: Clap
   PL: Klaśnięcie
143. [Umiejętność wroga [139901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 1 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 1
144. [Umiejętność wroga [139902] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139902].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful Clap
   PL: Potężne klaśnięcie
145. [Umiejętność wroga [139902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 3 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 3
146. [Umiejętność wroga [139903] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139903].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Whip
   PL: Smagnięcie ogonem
147. [Umiejętność wroga [139903] (ulepszenie 1) — opis] [DefeatDuel] 모든 스킬 취소\n[DefeatDuel] [Vulnerable] 3 얻음\n정신력이 0 미만인 대상 공격 시 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139903].levelList[level=1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność wroga [139903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
149. [Umiejętność wroga [139903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 3 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 3
150. [Umiejętność wroga [139904] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139904].levelList[level=1].name
   limit: do 40 znaków
   EN: Pressing Sac
   PL: Ucisk worka
151. [Umiejętność wroga [139904] (ulepszenie 1) — opis] [DefeatDuel] 모든 스킬 취소\n[DefeatDuel] [Vulnerable] 3 얻음\n정신력이 0 미만인 대상 공격 시 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139904].levelList[level=1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [139904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność wroga [139905] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood Cannon
   PL: Krwawe działo
154. [Umiejętność wroga [139905] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
155. [Umiejętność wroga [139905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [139905] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target has a negative effect, deal +50% damage
   PL: Jeśli cel ma negatywny efekt: obrażenia +50%
157. [Umiejętność wroga [139905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 20 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 20 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 20
158. [Umiejętność wroga [139906] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139906].levelList[level=1].name
   limit: do 40 znaków
   EN: Clotting
   PL: Krzepnięcie
159. [Umiejętność wroga [139906] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139906].levelList[level=1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność wroga [139906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [139906] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target has a negative effect, deal +100% damage
   PL: Jeśli cel ma negatywny efekt: obrażenia +100%
162. [Umiejętność wroga [139906] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 30 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139906].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 30 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 30
163. [Umiejętność wroga [140001] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140001].levelList[level=1].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [140001] (ulepszenie 1) — opis] 자신의 [DogThunder] 1당, 코인 위력 +2 (최대 6)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140001].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DogThunder], [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [DogThunder] = 번개 / Lightning; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: Coin Power +2 for every [DogThunder] on self (max 6)\n[WhenUse] Deal +20% damage for every 5 ([Laceration] + [Burst] on target) (max 80%)
   PL: Moc monety +2 za każdy punkt efektu [DogThunder] na sobie (maks. 6)\n[WhenUse] Obrażenia +20% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 80%)
165. [Umiejętność wroga [140001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 10 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] 10
166. [Umiejętność wroga [140002] (ulepszenie 1) — nazwa] 등압
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140002].levelList[level=1].name
   limit: do 40 znaków
   EN: Constant Voltage
   PL: Stałe napięcie
167. [Umiejętność wroga [140002] (ulepszenie 1) — opis] 자신의 [DogThunder] 1당, 코인 위력 +2 (최대 6)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140002].levelList[level=1].desc
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [140002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 5
169. [Umiejętność wroga [140003] (ulepszenie 1) — nazwa] 등압추격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140003].levelList[level=1].name
   limit: do 40 znaków
   EN: Electromotive Pursuit
   PL: Pościg pod napięciem
170. [Umiejętność wroga [140003] (ulepszenie 1) — opis] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140003].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DogThunder], [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [DogThunder] = 번개 / Lightning; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: Coin Power +1 for every [DogThunder] on self (max 3)\n[WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst] on target) (max 60%)
   PL: Moc monety +1 za każdy punkt efektu [DogThunder] na sobie (maks. 3)\n[WhenUse] Obrażenia +15% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 60%)
171. [Umiejętność wroga [140003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [140003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] (licznik +4)
173. [Umiejętność wroga [140004] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].name
   limit: do 40 znaków
   EN: Howl
   PL: Howling
174. [Umiejętność wroga [140004] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
175. [Umiejętność wroga [140004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [140004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 2
177. [Umiejętność wroga [140004] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
178. [Umiejętność wroga [140004] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Disarming] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Disarming]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Disarming] = 수비 위력 감소 / Defense Power Down
   EN: [OnSucceedAttack] Inflict 4 [Disarming]
   PL: [OnSucceedAttack] Nakłada: [Disarming] 4
179. [Umiejętność wroga [140005] (ulepszenie 1) — nazwa] 전격 하울링
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140005].levelList[level=1].name
   limit: do 40 znaków
   EN: Electrified Howl
   PL: Elektryczny Howling
180. [Umiejętność wroga [140005] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140005].levelList[level=1].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność wroga [140005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Umiejętność wroga [140005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [140005] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 10 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140005].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 10 [Burst] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 10
184. [Umiejętność wroga [140006] (ulepszenie 1) — nazwa] 피뢰
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140006].levelList[level=1].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
185. [Umiejętność wroga [140006] (ulepszenie 1) — opis] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140006].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DogThunder], [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [DogThunder] = 번개 / Lightning; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: Coin Power +1 for every [DogThunder] on self (max 3)\n[WhenUse] Deal +20% damage for every 5 ([Laceration] + [Burst] on target) (max 80%)
   PL: Moc monety +1 za każdy punkt efektu [DogThunder] na sobie (maks. 3)\n[WhenUse] Obrażenia +20% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 80%)
186. [Umiejętność wroga [140006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] and +2 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 5 (licznik +2)
187. [Umiejętność wroga [140007] (ulepszenie 1) — nazwa] 적뢰
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140007].levelList[level=1].name
   limit: do 40 znaków
   EN: Red Bolts
   PL: Czerwone pioruny
188. [Umiejętność wroga [140007] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140007].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst]) on target (max 60%)
   PL: [WhenUse] Obrażenia +15% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 60%)
189. [Umiejętność wroga [140007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 10 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 183 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność wroga [140007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] (licznik +2)
191. [Umiejętność wroga [140008] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140008].levelList[level=1].name
   (powtórzenie elementu 173 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność wroga [140008] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140008].levelList[level=1].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [140008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność wroga [140008] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140008].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Umiejętność wroga [140008] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Disarming] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140008].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność wroga [140101] (ulepszenie 1) — nazwa] 기괴한 눈동자
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140101].levelList[level=1].name
   limit: do 40 znaków
   EN: Eerie Eyes
   PL: Upiorne oczy
197. [Umiejętność wroga [140101] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Aggressive]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggressive] = 본능 / Instincts
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 1 [Aggressive]
   PL: [WhenUse] Jeśli Poczytalność celu jest poniżej 0: moc bazowa +2\n[WhenUse] Zyskuje: [Aggressive] 1
198. [Umiejętność wroga [140101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 7
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 7 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 7 pkt obrażeń Poczytalności
199. [Umiejętność wroga [140101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 7
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Umiejętność wroga [140102] (ulepszenie 1) — nazwa] 어설픈 모방
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140102].levelList[level=1].name
   limit: do 40 znaków
   EN: Imperfect Imitation
   PL: Nieudolne naśladownictwo
201. [Umiejętność wroga [140102] (ulepszenie 1) — opis] 피격 당한 공격을 모방하여 사용.\n[WhenUse] 대상에게 정신 피해 10\n[WhenUse] [Aggressive] 2 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Aggressive]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggressive] = 본능 / Instincts
   EN: Copies a Skill that hit this unit\n[WhenUse] Deal 10 SP damage\n[WhenUse] Gain 2 [Aggressive]
   PL: Naśladuje atak, którym obrywa.\n[WhenUse] 10 pkt obrażeń Poczytalności celowi\n[WhenUse] Zyskuje: [Aggressive] 2
202. [Umiejętność wroga [140103] (ulepszenie 1) — nazwa] 껍데기 고치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].name
   limit: do 40 znaków
   EN: Adjust Shell
   PL: Poprawienie skorupy
203. [Umiejętność wroga [140103] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Aggressive], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggressive] = 본능 / Instincts; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 5 [Aggressive]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli Poczytalność celu jest poniżej 0: moc bazowa +2\n[WhenUse] Zyskuje: [Aggressive] 5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
204. [Umiejętność wroga [140103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [140103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신 피해 7
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [140103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 10%만큼 체력 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Heal 10% HP
   PL: [UnBrokenCoinOnSucceedAttack] Odzyskuje HP równe 10% maks. HP
207. [Umiejętność wroga [140104] (ulepszenie 1) — nazwa] 뼈 폭발
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140104].levelList[level=1].name
   limit: do 40 znaków
   EN: Bone Blast
   PL: Wybuch kości
208. [Umiejętność wroga [140104] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140104].levelList[level=1].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [140104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [140104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10
211. [Umiejętność wroga [140201] (ulepszenie 1) — nazwa] 기괴한 눈동자
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140201].levelList[level=1].name
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [140201] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140201].levelList[level=1].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Umiejętność wroga [140201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
214. [Umiejętność wroga [140201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [140202] (ulepszenie 1) — nazwa] 어설픈 모방
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140202].levelList[level=1].name
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [140202] (ulepszenie 1) — opis] 피격 당한 공격을 모방하여 사용.\n[WhenUse] 대상에게 정신 피해 10\n[WhenUse] [Aggressive] 2 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140202].levelList[level=1].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [140203] (ulepszenie 1) — nazwa] 껍데기 고치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140203].levelList[level=1].name
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [140203] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140203].levelList[level=1].desc
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [140203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [140203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [140203] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 10%만큼 체력 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140203].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [140204] (ulepszenie 1) — nazwa] 뼈 폭발
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140204].levelList[level=1].name
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [140204] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140204].levelList[level=1].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [140204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [140204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Umiejętność wroga [140301] (ulepszenie 1) — nazwa] 거친 할퀴기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140301].levelList[level=1].name
   limit: do 40 znaków
   EN: Violent Scratch
   PL: Dzikie drapanie
227. [Umiejętność wroga [140301] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 3+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1
228. [Umiejętność wroga [140301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
229. [Umiejętność wroga [140301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [140301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [140302] (ulepszenie 1) — nazwa] 광적인 돌진
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140302].levelList[level=1].name
   limit: do 40 znaków
   EN: Rabid Ram
   PL: Szaleńczy taran
232. [Umiejętność wroga [140302] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140302].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Targets the unit that has the lowest HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1
233. [Umiejętność wroga [140302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
234. [Umiejętność wroga [140302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [140303] (ulepszenie 1) — nazwa] 갈기갈기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear Apart
   PL: Na strzępy
236. [Umiejętność wroga [140303] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the unit that has the lowest HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
237. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
241. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
243. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [140303] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
245. [Umiejętność wroga [140304] (ulepszenie 1) — nazwa] 광폭한 추격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140304].levelList[level=1].name
   limit: do 40 znaków
   EN: Furious Chase
   PL: Wściekły pościg
246. [Umiejętność wroga [140304] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration] 3당, 기본 위력 +2 (최대 4)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140304].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Targets the unit that has the lowest HP\n[WhenUse] Base Power +2 for every 3 [Laceration] on target (max 4)
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Moc bazowa +2 za każde 3 pkt efektu [Laceration] celu (maks. 4)
247. [Umiejętność wroga [140304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 6 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +6 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +6)
248. [Umiejętność wroga [140304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +3)
249. [Umiejętność wroga [140305] (ulepszenie 1) — nazwa] 날 선 경계
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140305].levelList[level=1].name
   limit: do 40 znaków
   EN: Sharp Alertness
   PL: Wyostrzona czujność
250. [Umiejętność wroga [140305] (ulepszenie 1) — opis] [OnSucceedEvade] [Aggressive] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Aggressive]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Aggressive] = 본능 / Instincts
   EN: [OnSucceedEvade] Gain 1 [Aggressive]
   PL: [OnSucceedEvade] Zyskuje: [Aggressive] 1
251. [Umiejętność wroga [140401] (ulepszenie 1) — nazwa] 휘감는 팔
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140401].levelList[level=1].name
   limit: do 40 znaków
   EN: Coiling Arms
   PL: Oplatające ramiona
252. [Umiejętność wroga [140401] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 2+ types of negative effect, Base Power +2
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +2
253. [Umiejętność wroga [140401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [140402] (ulepszenie 1) — nazwa] 똬리 틀기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140402].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
255. [Umiejętność wroga [140402] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 코인 위력 +1\n[DefeatDuel] [Aggressive] 1 잃음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140402].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [Aggressive]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Aggressive] = 본능 / Instincts
   EN: [WhenUse] If target has 2+ types of negative effect, Coin Power +1\n[DefeatDuel] Lose 1 [Aggressive]
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc monety +1\n[DefeatDuel] Traci: [Aggressive] 1
256. [Umiejętność wroga [140402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 20 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20 HP
   PL: [OnSucceedAttack] Odzyskuje 20 pkt HP
257. [Umiejętność wroga [140402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
258. [Umiejętność wroga [140403] (ulepszenie 1) — nazwa] 양팔 휘두르기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140403].levelList[level=1].name
   limit: do 40 znaków
   EN: Swinging Arms
   PL: Zamach obu ramion
259. [Umiejętność wroga [140403] (ulepszenie 1) — opis] 파괴된 팔의 수만큼 기본 위력 -1\n[WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 합 위력 +2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140403].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Base Power -1 for every broken Arm\n[WhenUse] If target has 2+ types of negative effect, Clash Power +2
   PL: Moc bazowa -1 za każde zniszczone ramię\n[WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: siła starcia +2
260. [Umiejętność wroga [140403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [140403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [140403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Umiejętność wroga [140404] (ulepszenie 1) — nazwa] 양팔 후려치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140404].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrashing Arms
   PL: Smagnięcie obu ramion
264. [Umiejętność wroga [140404] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +2\n[DefeatDuel] [Aggressive] 1 잃음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140404].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [Aggressive]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Aggressive] = 본능 / Instincts
   EN: [WhenUse] If target has 2+ types of negative effect, Base Power +2\n[DefeatDuel] Lose 1 [Aggressive]
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +2\n[DefeatDuel] Traci: [Aggressive] 1
265. [Umiejętność wroga [140404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
266. [Umiejętność wroga [140404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 5
267. [Umiejętność wroga [140405] (ulepszenie 1) — nazwa] 숨죽이기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140405].levelList[level=1].name
   limit: do 40 znaków
   EN: Held Breath
   PL: Wstrzymany oddech
268. [Umiejętność wroga [140405] (ulepszenie 1) — opis] [StartBattle] [Aggressive] 5 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Aggressive]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Aggressive] = 본능 / Instincts
   EN: [StartBattle] Gain 5 [Aggressive]
   PL: [StartBattle] Zyskuje: [Aggressive] 5
269. [Umiejętność wroga [140406] (ulepszenie 1) — nazwa] 고통의 몸부림
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Writhing
   PL: Wijąc się z bólu
270. [Umiejętność wroga [140406] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3\n[WhenUse] 체력 12 소모. 다음 턴에 [Laceration] 5를 얻음\n[DefeatDuel] 기본 위력 -5\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has a negative effect, Base Power +3\n[WhenUse] Lose 12 HP; gain 5 [Laceration] next turn\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc bazowa +3\n[WhenUse] Zużywa 12 pkt HP. Zyskuje na następną turę: [Laceration] 5\n[DefeatDuel] Moc bazowa -5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
271. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 독 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Poison
   PL: [OnSucceedAttack] Nakłada: Trucizna 3
273. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 독 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [140406] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 독 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [140407] (ulepszenie 1) — nazwa] 고통의 발악
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140407].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Struggle
   PL: Rzucając się z bólu
278. [Umiejętność wroga [140407] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +4\n[WhenUse] 체력 12 소모. 다음 턴에 자신의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140407].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has a negative effect, Base Power +4\n[WhenUse] Lose 12 HP; gain +3 [Laceration] Count next turn
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc bazowa +4\n[WhenUse] Zużywa 12 pkt HP. Zyskuje na następną turę: [Laceration] (licznik +3)
279. [Umiejętność wroga [140407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [140407] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140407].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [140501] (ulepszenie 1) — nazwa] 조아려라
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140501].levelList[level=1].name
   limit: do 40 znaków
   EN: Grovel Before Me
   PL: Padnij na twarz
282. [Umiejętność wroga [140501] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Clash Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: siła starcia +1
283. [Umiejętność wroga [140501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [140502] (ulepszenie 1) — nazwa] 하찮은 것
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140502].levelList[level=1].name
   limit: do 40 znaków
   EN: Pathetic One
   PL: Marny pyłku
285. [Umiejętność wroga [140502] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140502].levelList[level=1].desc
   (powtórzenie elementu 282 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [140502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
287. [Umiejętność wroga [140503] (ulepszenie 1) — nazwa] 저리 가... 저리 가...!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140503].levelList[level=1].name
   limit: do 40 znaków
   EN: Go... Go Away...!
   PL: Odejdź… Odejdź…!
288. [Umiejętność wroga [140503] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 4 이상이면, 합 위력 +1\n[WhenUse] 대상의 [Laceration] 횟수당, 피해량 +5% (최대 20%)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140503].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 4+ [Laceration], Clash Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the target (max 20%)
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: siła starcia +1\n[WhenUse] Obrażenia +5% za każdy punkt licznika efektu [Laceration] celu (maks. 20%)
289. [Umiejętność wroga [140503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여. [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8 (licznik +2)
290. [Umiejętność wroga [140504] (ulepszenie 1) — nazwa] 퍼레이드의 왕자
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].name
   limit: do 40 znaków
   EN: The Parade's Prince
   PL: Książę parady
291. [Umiejętność wroga [140504] (ulepszenie 1) — opis] [StartBattle] [Laceration]을 가진 대상만큼 가중치 증가 (최대 5)\n[WhenUse] 메인 타겟의 [Laceration]이 4 이상이면, 기본 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수가 3 이상이면, 코인 위력 +1\n[DefeatDuel] [KeptBlood] 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration], [WhenUse], [DefeatDuel], [KeptBlood]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [StartBattle] Gain Atk Weight equal to the number of targets that have [Laceration] (max 5)\n[WhenUse] If the main target has 4+ [Laceration], Base Power +1\n[WhenUse] If the main target has 3+ [Laceration] Count, Coin Power +1\n[DefeatDuel] Lose 1 [KeptBlood]
   PL: [StartBattle] Waga ataku rośnie o liczbę celów z efektem [Laceration] (maks. 5)\n[WhenUse] Jeśli [Laceration] głównego celu wynosi co najmniej 4: moc bazowa +1\n[WhenUse] Jeśli [Laceration] głównego celu ma licznik co najmniej 3: moc monety +1\n[DefeatDuel] [KeptBlood]: -1
292. [Umiejętność wroga [140504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 286 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [140504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 286 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [140504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [140504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [140504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [KeptBlood] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [KeptBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [OnSucceedAttack] Gain 1 [KeptBlood]
   PL: [OnSucceedAttack] Zyskuje: [KeptBlood] 1
297. [Umiejętność wroga [140505] (ulepszenie 1) — nazwa] 피... 피... 피...!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood... Blood... Blood...!
   PL: Krew… krew… krew…!
298. [Umiejętność wroga [140505] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 8 이상이면, 코인 위력 +1\n[DefeatDuel] [KeptBlood] 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel], [KeptBlood]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [WhenUse] If target has 8+ [Laceration], Coin Power +1\n[DefeatDuel] Lose 1 [KeptBlood]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 8: moc monety +1\n[DefeatDuel] [KeptBlood]: -1
299. [Umiejętność wroga [140505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5 (licznik +3)
300. [Umiejętność wroga [140505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 10 이상이면, 다음 코인 피해량 +20%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 10+ [Laceration], the next Coin deals +20% damage
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 10: obrażenia następnej monety +20%
301. [Umiejętność wroga [140505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [KeptBlood] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [140505] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [140506] (ulepszenie 1) — nazwa] 날 내버려둬...!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140506].levelList[level=1].name
   limit: do 40 znaków
   EN: Leave Me Alone...!
   PL: Zostawcie mnie…!
304. [Umiejętność wroga [140506] (ulepszenie 1) — opis] [WhenUseEvade] 대상의 [Laceration] 횟수당 기본 위력 +1 (최대 4)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUseEvade], [Laceration]
   znaczenie tagów: [WhenUseEvade] = [회피 사용시] / [On Evade Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUseEvade] Base Power +1 for every [Laceration] Count on the target (max 4)
   PL: [WhenUseEvade] Moc bazowa +1 za każdy punkt licznika efektu [Laceration] celu (maks. 4)
305. [Umiejętność wroga [140507] (ulepszenie 1) — nazwa] 나는... 이 행진의... 왕자이다...!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].name
   limit: do 60 znaków
   EN: I Am... The Prince... of the Parade...!
   PL: Jestem… księciem… tej parady…!
306. [Umiejętność wroga [140507] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] [Paralysis] 4 얻음\n[WhenUse] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴 동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [CantDuel], [WhenUse], [Paralysis], [EndSkill], [KeptBlood], [TabExplain]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [CantDuel]\n[WhenUse] Gain 4 [Paralysis]\n[WhenUse] Double Hardblood[TabExplain] Glaive's heal effect\n[WhenUse] Reset SP to 0\n[EndSkill] Gain [KeptBlood] 10\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] Zyskuje: [Paralysis] 4\n[WhenUse] Leczenie <noparse>Glewii Twardej Krwi</noparse> jest podwojone\n[WhenUse] Poczytalność spada do 0\n[EndSkill] Zyskuje: [KeptBlood] 10\nW tej turze nie ulega przełamaniu, a po użyciu tej umiejętności kończy turę
307. [Umiejętność wroga [140507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +1)
308. [Umiejętność wroga [140507] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [140507] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [140507] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność wroga [140508] (ulepszenie 1) — nazwa] 절대... 돌아가지 않아...!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].name
   limit: do 50 znaków
   EN: I'm... Never... Going Back...!
   PL: Nigdy… nie wrócę…!
312. [Umiejętność wroga [140508] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Laceration] 5당, 합 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [Laceration] 횟수 4 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수당, 피해량 +5% (최대 20%)\n[WinDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[DefeatDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 발동하지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [KeptBlood] 10 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Laceration], [WinDuel], [DefeatDuel], [EndSkill], [KeptBlood], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [WhenUse] Clash Power +1 for every 5 [Laceration] on the main target (max 3)\n[WhenUse] At 4+ [Laceration] Count on the main target, Coin Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the main target (max 20%)\n[WinDuel] Double Hardblood[TabExplain] Glaive's heal effect\n[DefeatDuel] Hardblood[TabExplain] Glaive's heal effect does not activate\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Gain [KeptBlood] 10
   PL: [WhenUse] Siła starcia +1 za każde 5 pkt efektu [Laceration] głównego celu (maks. 3)\n[WhenUse] Jeśli [Laceration] głównego celu ma licznik co najmniej 4: moc monety +1\n[WhenUse] Obrażenia +5% za każdy punkt licznika efektu [Laceration] głównego celu (maks. 20%)\n[WinDuel] Leczenie <noparse>Glewii Twardej Krwi</noparse> jest podwojone\n[DefeatDuel] Leczenie <noparse>Glewii Twardej Krwi</noparse> nie działa\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zyskuje: [KeptBlood] 10
313. [Umiejętność wroga [140508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)
314. [Umiejętność wroga [140508] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [140508] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [140508] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność wroga [140508] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)
318. [Umiejętność wroga [140601] (ulepszenie 1) — nazwa] 의체 가동
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140601].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate Prosthesis
   PL: Aktywacja protezy
319. [Umiejętność wroga [140601] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140601].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 10+ [Charge] Count, consume 3 [Charge] Count to gain Coin Power +1\n[WhenUse] At 15+ [Charge] Count, consume 3 additional [Charge] Count to deal +20% damage\n[WhenUse] At less than 5 [Charge] Count, lose 10% HP and gain +9 [Charge] Count
   PL: [WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10: zużywa: [Charge] (licznik 3) i moc monety +1\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 15: zużywa dodatkowo: [Charge] (licznik 3) i obrażenia +20%\n[WhenUse] Jeśli [Charge] na sobie ma licznik poniżej 5: HP -10% maks. HP i [Charge]: licznik +9
320. [Umiejętność wroga [140601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [140601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [140602] (ulepszenie 1) — nazwa] 경혈식 혈액 역류
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Reflux
   PL: Cofnięcie krwi Twardej Krwi
323. [Umiejętność wroga [140602] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
328. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [140602] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140602].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 327 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [140603] (ulepszenie 1) — nazwa] 생체 에너지 전환식 충전
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].name
   limit: do 40 znaków
   EN: Bioenergy Conversion Charge
   PL: Ładowanie z konwersji bioenergii
331. [Umiejętność wroga [140603] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume 10% HP on self to gain +15 [Charge] Count\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zużywa HP równe 10% maks. HP i zyskuje: [Charge] (licznik +15)\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
332. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 4
334. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
335. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 6 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 6
337. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
338. [Umiejętność wroga [140603] (ulepszenie 1) — moneta 2, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [AttackDown]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [AttackDown] 2
339. [Umiejętność wroga [140604] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140604].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
340. [Umiejętność wroga [140604] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Base Power +1 for every 3 [Laceration] Count on self (max 2)
   PL: [WhenUse] Moc bazowa +1 za każde 3 pkt licznika efektu [Laceration] na sobie (maks. 2)
341. [Umiejętność wroga [140605] (ulepszenie 1) — nazwa] 경혈식 혈액 이전
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140605].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Transfusion
   PL: Transfuzja Twardej Krwi
342. [Umiejętność wroga [140605] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140605].levelList[level=1].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Umiejętność wroga [140605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [140605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [140605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 327 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [140606] (ulepszenie 1) — nazwa] 생체 에너지 전환식 재충전
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].name
   limit: do 50 znaków
   EN: Bioenergy Conversion Recharge
   PL: Doładowanie z konwersji bioenergii
347. [Umiejętność wroga [140606] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vulnerable] 1
351. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가.
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
354. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 336 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가.
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
357. [Umiejętność wroga [140606] (ulepszenie 1) — moneta 3, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140606].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [140701] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140701].levelList[level=1].name
   limit: do 40 znaków
   EN: Snagged Lure
   PL: Połknięta przynęta
359. [Umiejętność wroga [140701] (ulepszenie 1) — opis] [CantDuel]\n요정이 살아있는 턴만큼 공격 가중치가 증가함.\n[FairyCharm]에 걸린 인격 우선 공격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140701].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [FairyCharm]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [FairyCharm] = 매혹 / Charmed
   EN: [CantDuel] \nGain +1 Atk Weight for every turn Fairy is alive\nPrioritizes Identities that have [FairyCharm]
   PL: [CantDuel]\nWaga ataku rośnie o liczbę tur, przez które Wróżka żyje.\nAtakuje najpierw Tożsamość z efektem [FairyCharm]
360. [Umiejętność wroga [140701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
361. [Umiejętność wroga [140701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [140701] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 15 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140701].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core and Body heal 15 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 15 pkt HP
363. [Umiejętność wroga [140702] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140702].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Roots
   PL: Wwiercające się korzenie
364. [Umiejętność wroga [140702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
365. [Umiejętność wroga [140702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [140703] (ulepszenie 1) — nazwa] 확산하는 뿌리
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140703].levelList[level=1].name
   limit: do 40 znaków
   EN: Expanding Roots
   PL: Rozrastające się korzenie
367. [Umiejętność wroga [140703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
368. [Umiejętność wroga [140703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [140704] (ulepszenie 1) — nazwa] 잠식하는 줄기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140704].levelList[level=1].name
   limit: do 40 znaków
   EN: Encroaching Stems
   PL: Wdzierające się łodygi
370. [Umiejętność wroga [140704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Burst] 수치당 피해량 +5%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +5% damage for every [Burst] on target
   PL: [OnSucceedAttack] Obrażenia +5% za każdy punkt efektu [Burst] celu
371. [Umiejętność wroga [140705] (ulepszenie 1) — nazwa] 드러난 심연
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140705].levelList[level=1].name
   limit: do 40 znaków
   EN: Uncovered Abyss
   PL: Odsłonięta otchłań
372. [Umiejętność wroga [140705] (ulepszenie 1) — opis] 대상에게 [Burst]이 5이상 있다면 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If target has 5+ [Burst], deal +100% damage
   PL: Jeśli [Burst] celu wynosi co najmniej 5: obrażenia +100%
373. [Umiejętność wroga [140801] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140801].levelList[level=1].name
   limit: do 40 znaków
   EN: Skim Wounds
   PL: Przejechanie po ranach
374. [Umiejętność wroga [140801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 [Laceration]을 가지고 있다면, [Paralysis] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If target has [Laceration], inflict 1 [Paralysis]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], nakłada: [Paralysis] 1
375. [Umiejętność wroga [140801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [140801] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 2 이상이면 [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140801].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 2+ [Laceration] Count, inflict 5 [Laceration]
   PL: [OnSucceedAttack] Jeśli [Laceration] celu ma licznik co najmniej 2, nakłada: [Laceration] 5
377. [Umiejętność wroga [140802] (ulepszenie 1) — nazwa] 옭아매인 상처
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140802].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangled Injury
   PL: Oplecione rany
378. [Umiejętność wroga [140802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 [Laceration]을 가지고 있다면, [Binding] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has [Laceration], inflict 1 [Binding]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], nakłada: [Binding] 1
379. [Umiejętność wroga [140802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Umiejętność wroga [140803] (ulepszenie 1) — nazwa] 묻어오는 살점
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140803].levelList[level=1].name
   limit: do 40 znaków
   EN: Smeared Flesh
   PL: Przylepione strzępy ciała
381. [Umiejętność wroga [140803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Umiejętność wroga [140803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 [Laceration]을 가지고 있다면, 체력 20 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], heal 20 HP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], odzyskuje 20 pkt HP
383. [Umiejętność wroga [140803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수가 2 이상이면 [Laceration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 376 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Umiejętność wroga [140804] (ulepszenie 1) — nazwa] 드리우는 그늘
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140804].levelList[level=1].name
   limit: do 40 znaków
   EN: Casting Shade
   PL: Rzucany cień
385. [Umiejętność wroga [140804] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 거대 클로버 생성\n[DefeatDuel] 거대 클로버의 체력이 70%인 상태로 생성됨
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Spawn a Giant Clover next turn\n[DefeatDuel] The Giant Clover spawns with 70% HP
   PL: [WhenUse] W następnej turze tworzy Wielką Koniczynę\n[DefeatDuel] Wielka Koniczyna powstaje z 70% HP
386. [Umiejętność wroga [140804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 전부 소모
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Remove all [Laceration] Count
   PL: [OnSucceedAttack] Zużywa cały licznik efektu [Laceration]
387. [Umiejętność wroga [140805] (ulepszenie 1) — nazwa] 소화
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140805].levelList[level=1].name
   limit: do 40 znaków
   EN: Churning
   PL: Trawienie
388. [Umiejętność wroga [140805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 3당 자신의 전체 체력의 1%만큼 회복 (최대 30%). [Laceration] 횟수 전부 소모
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal 1% HP for every 3 [Laceration] on target (max 30%); remove all [Laceration] Count
   PL: [OnSucceedAttack] Odzyskuje 1% maks. HP za każde 3 pkt efektu [Laceration] celu (maks. 30%). Zużywa cały licznik efektu [Laceration]
389. [Umiejętność wroga [140901] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140901].levelList[level=1].name
   limit: do 40 znaków
   EN: Wanna Get Drunk?
   PL: Chcesz się upić?
390. [Umiejętność wroga [140901] (ulepszenie 1) — opis] 합 진행 시 [Exalted] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Exalted]
   znaczenie tagów: [Exalted] = 고양 / Morale Boost
   EN: In a Clash, apply 1 [Exalted]
   PL: W starciu nakłada: [Exalted] 1
391. [Umiejętność wroga [140901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Umiejętność wroga [140902] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140902].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Share the Drink!
   PL: Podzielmy się trunkiem!
393. [Umiejętność wroga [140902] (ulepszenie 1) — opis] 합 진행 시 [Exalted] 2 부여\n[WhenUse] 체력 5% 회복
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Exalted], [WhenUse]
   znaczenie tagów: [Exalted] = 고양 / Morale Boost; [WhenUse] = [사용시] / [On Use]
   EN: In a Clash, apply 2 [Exalted]\n[WhenUse] Heal 5% HP
   PL: W starciu nakłada: [Exalted] 2\n[WhenUse] Odzyskuje 5% HP
394. [Umiejętność wroga [140902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [140903] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140903].levelList[level=1].name
   limit: do 40 znaków
   EN: This is All I Got!
   PL: Tylko tyle mi zostało!
396. [Umiejętność wroga [140903] (ulepszenie 1) — opis] 합 진행 시 [Exalted] 2 부여\n[Vibration]을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Exalted], [Vibration]
   znaczenie tagów: [Exalted] = 고양 / Morale Boost; [Vibration] = 진동 / Tremor
   EN: In a Clash, apply 2 [Exalted]\nPrioritizes targets that have the most [Vibration]
   PL: W starciu nakłada: [Exalted] 2\nAtakuje najpierw cel z efektem [Vibration]
397. [Umiejętność wroga [140903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수만큼 [VibrationExplosion]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] equal to [Vibration] Count on target
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (tyle razy, ile wynosi licznik efektu [Vibration] celu)
398. [Umiejętność wroga [140904] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140904].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have This!
   PL: To wypiję ja!
399. [Umiejętność wroga [140904] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n[Exalted]을 가진 대상 우선 공격\n대상에게 [Tipsiness]가 없다면, 합 위력 +5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140904].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [Exalted], [Tipsiness]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [Exalted] = 고양 / Morale Boost; [Tipsiness] = 취기 / Tipsy
   EN: [CantDuel]\n[CantChangeTarget]\nPrioritizes targets that have [Exalted]\nIf target has no [Tipsiness], Clash Power +5
   PL: [CantDuel]\n[CantChangeTarget]\nAtakuje najpierw cel z efektem [Exalted]\nJeśli cel nie ma efektu [Tipsiness]: siła starcia +5
400. [Umiejętność wroga [140904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 [Exalted]을 가지고 있다면, [Exalted]만큼 피해량 +10%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Exalted]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Exalted] = 고양 / Morale Boost
   EN: [OnSucceedAttack] If target has [Exalted], deal +10% damage for every [Exalted]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Exalted]: obrażenia +10% za każdy punkt efektu [Exalted]
401. [Umiejętność wroga [140904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 [Tipsiness]를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Tipsiness]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Tipsiness] = 취기 / Tipsy
   EN: [OnSucceedAttack] If target has [Tipsiness], deal 0 damage, and this unit loses 50 HP
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Tipsiness]: zadawane obrażenia wynoszą 0, a własne HP -50
402. [Umiejętność wroga [140904] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Exalted] 혹은 [Tipsiness] 전부 소모
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140904].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Exalted], [Tipsiness]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Exalted] = 고양 / Morale Boost; [Tipsiness] = 취기 / Tipsy
   EN: [OnSucceedAttack] Remove all [Exalted] or [Tipsiness] on target
   PL: [OnSucceedAttack] Zużywa cały efekt [Exalted] lub [Tipsiness] celu
403. [Umiejętność wroga [140905] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140905].levelList[level=1].name
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Umiejętność wroga [140905] (ulepszenie 1) — opis] [Exalted]을 가진 대상 우선 공격\n대상에게 [Tipsiness]가 없다면, 합 위력 +5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Exalted], [Tipsiness]
   znaczenie tagów: [Exalted] = 고양 / Morale Boost; [Tipsiness] = 취기 / Tipsy
   EN: Prioritizes targets that have [Exalted]\nIf target has no [Tipsiness], Clash Power +5
   PL: Atakuje najpierw cel z efektem [Exalted]\nJeśli cel nie ma efektu [Tipsiness]: siła starcia +5
405. [Umiejętność wroga [140905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 [Exalted]을 가지고 있다면, [Exalted]만큼 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Exalted]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Exalted] = 고양 / Morale Boost
   EN: [OnSucceedAttack] If target has [Exalted], deal +100% damage for every [Exalted]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Exalted]: obrażenia +100% za każdy punkt efektu [Exalted]
406. [Umiejętność wroga [140905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 [Tipsiness]를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [Umiejętność wroga [140905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 [Exalted] 혹은 [Tipsiness] 전부 소모
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 402 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność wroga [140906] (ulepszenie 1) — nazwa] 이번에는 안돼!
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].name
   limit: do 40 znaków
   EN: Not This Time!
   PL: Tym razem nie!
409. [Umiejętność wroga [140906] (ulepszenie 1) — opis] 요정주 우선 대상 공격
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes Fairy Wine
   PL: Atakuje najpierw Wróżkowe Wino
410. [Umiejętność wroga [140906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 얻음.
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Enhancement], [Agility], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] If this unit attacked Fairy Wine, apply the following effects next turn:\n- Heal 10% HP\n- Gain 2 [Enhancement]\n- Gain 2 [Agility]\n- Gain 2 [Protection]
   PL: [OnSucceedAttack] Po ataku na Wróżkowe Wino: w następnej turze odzyskuje 10% HP i zyskuje: [Enhancement] 2, [Agility] 2, [Protection] 2.
411. [Umiejętność wroga [140907] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140907].levelList[level=1].name
   limit: do 40 znaków
   EN: You Like This Brew?
   PL: Smakuje ci ten wróżkowy trunek?
412. [Umiejętność wroga [140907] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Binding] 1 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: [WhenUse] Gain 1 [Binding] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Binding] 1
413. [Umiejętność wroga [141001] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141001].levelList[level=1].name
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność wroga [141001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność wroga [141002] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141002].levelList[level=1].name
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Umiejętność wroga [141002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [Umiejętność wroga [141003] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141003].levelList[level=1].name
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Umiejętność wroga [141003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
419. [Umiejętność wroga [141003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Umiejętność wroga [141004] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141004].levelList[level=1].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [141004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność wroga [141005] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141005].levelList[level=1].name
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Umiejętność wroga [141005] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność wroga [141005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 20 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 20 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 20
425. [Umiejętność wroga [141006] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141006].levelList[level=1].name
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Umiejętność wroga [141006] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [Umiejętność wroga [141006] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 30 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141006].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 30 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 30
428. [Umiejętność wroga [141101] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141101].levelList[level=1].name
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [Umiejętność wroga [141101] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 합 위력 +1 (최대 4)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141101].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Vibration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Clash Power +1 for every 5 ([Laceration] + [Vibration] + [Sinking]) on target (max 4)
   PL: [WhenUse] Siła starcia +1 za każde 5 pkt sumy efektów [Laceration], [Vibration], [Sinking] celu (maks. 4)
430. [Umiejętność wroga [141101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność wroga [141101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Umiejętność wroga [141102] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141102].levelList[level=1].name
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
433. [Umiejętność wroga [141102] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 합 위력 +1 (최대 4)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141102].levelList[level=1].desc
   (powtórzenie elementu 429 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Umiejętność wroga [141102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3, [Vibration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3, [Vibration] 3
435. [Umiejętność wroga [141102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [141103] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].name
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Umiejętność wroga [141103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Vibration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Base Power +1 for every 5 ([Laceration] + [Vibration] + [Sinking]) on target (max 3)
   PL: [WhenUse] Moc bazowa +1 za każde 5 pkt sumy efektów [Laceration], [Vibration], [Sinking] celu (maks. 3)
438. [Umiejętność wroga [141103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3, [Vibration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Sinking] and 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3, [Vibration] 3
439. [Umiejętność wroga [141103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [141103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
441. [Umiejętność wroga [141103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność wroga [141104] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141104].levelList[level=1].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [141104] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141104].levelList[level=1].desc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [141104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Umiejętność wroga [141104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [141105] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141105].levelList[level=1].name
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [141105] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 부정적인 효과가 있으면, 합 위력 +5\n- 부정적인 효과가 없으면, 대신 합 위력 -5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141105].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If the main target has a negative effect, Clash Power +5\n- If the main target has no negative effect, Clash Power -5 instead
   PL: [WhenUse] Jeśli główny cel ma negatywny efekt: siła starcia +5\n- Bez negatywnego efektu zamiast tego: siła starcia -5
448. [Umiejętność wroga [141105] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [Umiejętność wroga [141105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 20 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Umiejętność wroga [141105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once (target loses 1 [Laceration] Count)
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] (1 raz). [Laceration]: licznik -1
451. [Umiejętność wroga [141106] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141106].levelList[level=1].name
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Umiejętność wroga [141106] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 부정적인 효과가 있으면, 합 위력 +5\n- 부정적인 효과가 없으면, 대신 합 위력 -5
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141106].levelList[level=1].desc
   (powtórzenie elementu 447 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
453. [Umiejętność wroga [141106] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Umiejętność wroga [141106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 30 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 427 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [141106] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141106].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [141201] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141201].levelList[level=1].name
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [141201] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 기본 위력 +2 (최대 6)\n[WhenUse] 대상에게 [PlayingWithWaterTogetherMirror]이 있으면, 합 위력 -3
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141201].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Vibration], [Sinking], [PlayingWithWaterTogetherMirror]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [PlayingWithWaterTogetherMirror] = 찰박찰박 / Splish Splash
   EN: [WhenUse] Base Power +2 for every 5 ([Laceration] + [Vibration] + [Sinking]) on target (max 6)\n[WhenUse] If target has [PlayingWithWaterTogetherMirror], Clash Power -3
   PL: [WhenUse] Moc bazowa +2 za każde 5 pkt sumy efektów [Laceration], [Vibration], [Sinking] celu (maks. 6)\n[WhenUse] Jeśli cel ma efekt [PlayingWithWaterTogetherMirror]: siła starcia -3
458. [Umiejętność wroga [141201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Vibration] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3, [Vibration] 3
459. [Umiejętność wroga [141201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Umiejętność wroga [141202] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141202].levelList[level=1].name
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Umiejętność wroga [141202] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 기본 위력 +2 (최대 6)\n[WhenUse] 대상에게 [PlayingWithWaterTogetherMirror]이 있으면, 합 위력 -3
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141202].levelList[level=1].desc
   (powtórzenie elementu 457 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Umiejętność wroga [141202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5, [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Laceration] and 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5, [Vibration] 5
463. [Umiejętność wroga [141202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationBleeding]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationBleeding], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationBleeding] = 진동 - 과다출혈 / Tremor - Hemorrhage; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationBleeding]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationBleeding])
464. [Umiejętność wroga [141202] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141202].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Umiejętność wroga [141203] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].name
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Umiejętność wroga [141203] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 코인 위력 +1 (최대 3)\n[WhenUse] 대상에게 [PlayingWithWaterTogetherMirror]이 있으면, 합 위력 -2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Vibration], [Sinking], [PlayingWithWaterTogetherMirror]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [PlayingWithWaterTogetherMirror] = 찰박찰박 / Splish Splash
   EN: [WhenUse] Coin Power +1 for every 5 ([Laceration] + [Vibration] + [Sinking]) on target (max 3)\n[WhenUse] If target has [PlayingWithWaterTogetherMirror], Clash Power -2
   PL: [WhenUse] Moc monety +1 za każde 5 pkt sumy efektów [Laceration], [Vibration], [Sinking] celu (maks. 3)\n[WhenUse] Jeśli cel ma efekt [PlayingWithWaterTogetherMirror]: siła starcia -2
467. [Umiejętność wroga [141203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5, [Vibration] 5 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Sinking] and 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5, [Vibration] 5
468. [Umiejętność wroga [141203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Umiejętność wroga [141203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 4 증가
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +4 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +4)
470. [Umiejętność wroga [141203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [141204] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141204].levelList[level=1].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [141204] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration], [Vibration], [Sinking]의 합 5당 기본 위력 +2 (최대 6)\n[WhenUse] 대상에게 [PlayingWithWaterTogetherMirror]이 있으면, 합 위력 -2
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141204].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Vibration], [Sinking], [PlayingWithWaterTogetherMirror]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [PlayingWithWaterTogetherMirror] = 찰박찰박 / Splish Splash
   EN: [WhenUse] Base Power +2 for every 5 ([Laceration] + [Vibration] + [Sinking]) on target (max 6)\n[WhenUse] If target has [PlayingWithWaterTogetherMirror], Clash Power -2
   PL: [WhenUse] Moc bazowa +2 za każde 5 pkt sumy efektów [Laceration], [Vibration], [Sinking] celu (maks. 6)\n[WhenUse] Jeśli cel ma efekt [PlayingWithWaterTogetherMirror]: siła starcia -2
473. [Umiejętność wroga [141204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationBleeding]로 [Switch_Vibration]
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [141204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [141204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [141205] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141205].levelList[level=1].name
   (powtórzenie elementu 153 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [141205] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 부정적인 효과가 있으면, 합 위력 +10\n- 부정적인 효과가 없으면, 대신 합 위력 -10
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141205].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If the main target has a negative effect, Clash Power +10\n- If the main target has no negative effect, Clash Power -10 instead
   PL: [WhenUse] Jeśli główny cel ma negatywny efekt: siła starcia +10\n- Bez negatywnego efektu zamiast tego: siła starcia -10
478. [Umiejętność wroga [141205] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Umiejętność wroga [141205] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 20 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [141205] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1회 발동. [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [141206] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141206].levelList[level=1].name
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [141206] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 부정적인 효과가 있으면, 합 위력 +10\n- 부정적인 효과가 없으면, 대신 합 위력 -10
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141206].levelList[level=1].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [141206] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [141206] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 30 부여
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 427 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Umiejętność wroga [141206] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 3회 발동. [Laceration] 횟수 3 감소
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=141206].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target 3 times (target loses 3 [Laceration] Count)
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] (3 razy). [Laceration]: licznik -3

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Enemy
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Enemy.json`

486. [Umiejętność wroga [9000101] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000101].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab
   PL: Pchnięcie
487. [Umiejętność wroga [9000102] (ulepszenie 1) — nazwa] 무력화
   źródło: Skills_Enemy.json :: dataList[id=9000102].levelList[level=1].name
   limit: do 40 znaków
   EN: Keep Down
   PL: Przyduszenie
488. [Umiejętność wroga [9000102] (ulepszenie 1) — opis] [OnSucceedAttack] 속박 2 부여. 최대 체력의 5%만큼 체력 회복
   źródło: Skills_Enemy.json :: dataList[id=9000102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind; Heal 5% of Max HP
   PL: [OnSucceedAttack] Nakłada: Spętanie 2. Odzyskuje HP równe 5% maks. HP
489. [Umiejętność wroga [9000201] (ulepszenie 1) — nazwa] 비열한 공격
   źródło: Skills_Enemy.json :: dataList[id=9000201].levelList[level=1].name
   limit: do 40 znaków
   EN: Sneaky Attack
   PL: Podły atak
490. [Umiejętność wroga [9000201] (ulepszenie 1) — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Skills_Enemy.json :: dataList[id=9000201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Attack Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 1
491. [Umiejętność wroga [9000202] (ulepszenie 1) — nazwa] 무차별 공격
   źródło: Skills_Enemy.json :: dataList[id=9000202].levelList[level=1].name
   limit: do 40 znaków
   EN: Wild Swipe
   PL: Atak na oślep
492. [Umiejętność wroga [9000301] (ulepszenie 1) — nazwa] 상처 가르기
   źródło: Skills_Enemy.json :: dataList[id=9000301].levelList[level=1].name
   limit: do 40 znaków
   EN: Open Wound
   PL: Rozcięcie rany
493. [Umiejętność wroga [9000301] (ulepszenie 1) — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9000301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 1
494. [Umiejętność wroga [9000302] (ulepszenie 1) — nazwa] 약점 간파
   źródło: Skills_Enemy.json :: dataList[id=9000302].levelList[level=1].name
   limit: do 40 znaków
   EN: Spot Vulnerability
   PL: Wypatrzenie słabego punktu
495. [Umiejętność wroga [9000302] (ulepszenie 1) — opis] [OnSucceedAttack] 다음 턴에 취약 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9000302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 3
496. [Umiejętność wroga [9100101] (ulepszenie 1) — nazwa] 울리기
   źródło: Skills_Enemy.json :: dataList[id=9100101].levelList[level=1].name
   limit: do 40 znaków
   EN: Crier
   PL: Zawodzenie
497. [Umiejętność wroga [9100102] (ulepszenie 1) — nazwa] 공격 명령
   źródło: Skills_Enemy.json :: dataList[id=9100102].levelList[level=1].name
   limit: do 40 znaków
   EN: Onslaught Command
   PL: Rozkaz natarcia
498. [Umiejętność wroga [9100102] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 1명에게 다음 턴에 공격 위력 증가 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Attack Power Up to a random ally next turn
   PL: [WhenUse] Nakłada na 1 losowego sojusznika na następną turę: Wzrost Mocy Ataku 1
499. [Umiejętność wroga [9100103] (ulepszenie 1) — nazwa] 방어 명령
   źródło: Skills_Enemy.json :: dataList[id=9100103].levelList[level=1].name
   limit: do 40 znaków
   EN: Rampart Command
   PL: Rozkaz obrony
500. [Umiejętność wroga [9100103] (ulepszenie 1) — opis] [2xPostLine]\n[WhenUse] 무작위 아군 2명에게 다음 턴에 수비 위력 증가 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [2xPostLine]\n[WhenUse] Give 2 Defense Power Up to 2 random allies next turn
   PL: [2xPostLine]\n[WhenUse] Nakłada na 2 losowych sojuszników na następną turę: Wzrost Mocy Obrony 2
501. [Umiejętność wroga [9100104] (ulepszenie 1) — nazwa] 정신 파동
   źródło: Skills_Enemy.json :: dataList[id=9100104].levelList[level=1].name
   limit: do 40 znaków
   EN: Mind Wave
   PL: Fala mentalna
502. [Umiejętność wroga [9100104] (ulepszenie 1) — opis] [5xPostLine]\n[OnSucceedAttack] 대상의 정신력 20 감소
   źródło: Skills_Enemy.json :: dataList[id=9100104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [5xPostLine]\n[OnSucceedAttack] Target loses 20 SP
   PL: [5xPostLine]\n[OnSucceedAttack] Poczytalność celu -20
503. [Umiejętność wroga [9000401] (ulepszenie 1) — nazwa] 어설픈 베기
   źródło: Skills_Enemy.json :: dataList[id=9000401].levelList[level=1].name
   limit: do 40 znaków
   EN: Clumsy Chop
   PL: Nieporadne cięcie
504. [Umiejętność wroga [9000501] (ulepszenie 1) — nazwa] 서투른 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000501].levelList[level=1].name
   limit: do 40 znaków
   EN: Clunky Stab
   PL: Niezgrabne dźgnięcie
505. [Umiejętność wroga [9000601] (ulepszenie 1) — nazwa] 싱거운 타격
   źródło: Skills_Enemy.json :: dataList[id=9000601].levelList[level=1].name
   limit: do 40 znaków
   EN: Weak Blow
   PL: Słaby cios
506. [Umiejętność wroga [9000701] (ulepszenie 1) — nazwa] 타격
   źródło: Skills_Enemy.json :: dataList[id=9000701].levelList[level=1].name
   limit: do 40 znaków
   EN: Hit
   PL: Okładanie
507. [Umiejętność wroga [9000702] (ulepszenie 1) — nazwa] 묵직한 일격
   źródło: Skills_Enemy.json :: dataList[id=9000702].levelList[level=1].name
   limit: do 40 znaków
   EN: Heavy Strike
   PL: Ciężkie uderzenie
508. [Umiejętność wroga [9000703] (ulepszenie 1) — nazwa] 막기
   źródło: Skills_Enemy.json :: dataList[id=9000703].levelList[level=1].name
   limit: do 40 znaków
   EN: Block
   PL: Blok
509. [Umiejętność wroga [9000801] (ulepszenie 1) — nazwa] 후리기
   źródło: Skills_Enemy.json :: dataList[id=9000801].levelList[level=1].name
   limit: do 40 znaków
   EN: Sweep
   PL: Zamaszysty cios
510. [Umiejętność wroga [9000802] (ulepszenie 1) — nazwa] 연속 방어
   źródło: Skills_Enemy.json :: dataList[id=9000802].levelList[level=1].name
   limit: do 40 znaków
   EN: Multi-block
   PL: Seria bloków
511. [Umiejętność wroga [9000901] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000901].levelList[level=1].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [9000902] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000902].levelList[level=1].name
   limit: do 40 znaków
   EN: Quick Jabs
   PL: Szybkie dźgnięcia
513. [Umiejętność wroga [9001001] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Enemy.json :: dataList[id=9001001].levelList[level=1].name
   limit: do 40 znaków
   EN: Swipe
   PL: Zamach
514. [Umiejętność wroga [9001002] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Enemy.json :: dataList[id=9001002].levelList[level=1].name
   limit: do 40 znaków
   EN: Slice
   PL: Rozpłatanie
515. [Umiejętność wroga [9001101] (ulepszenie 1) — nazwa] 후리기
   źródło: Skills_Enemy.json :: dataList[id=9001101].levelList[level=1].name
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Umiejętność wroga [9001101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9001101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 1
517. [Umiejętność wroga [9001102] (ulepszenie 1) — nazwa] 연속 방어
   źródło: Skills_Enemy.json :: dataList[id=9001102].levelList[level=1].name
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [9001201] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9001201].levelList[level=1].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Umiejętność wroga [9001202] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9001202].levelList[level=1].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Umiejętność wroga [9001301] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Enemy.json :: dataList[id=9001301].levelList[level=1].name
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Umiejętność wroga [9001302] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Enemy.json :: dataList[id=9001302].levelList[level=1].name
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [9001302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9001302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +3 Rupture Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie (licznik +3)
523. [Umiejętność wroga [9000103] (ulepszenie 1) — nazwa] 후리기
   źródło: Skills_Enemy.json :: dataList[id=9000103].levelList[level=1].name
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Umiejętność wroga [9000103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9000103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Umiejętność wroga [9000104] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy.json :: dataList[id=9000104].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Obrona
526. [Umiejętność wroga [9000203] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000203].levelList[level=1].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Umiejętność wroga [9000204] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9000204].levelList[level=1].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Umiejętność wroga [9000204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9000204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +1 Bleed Count
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie (licznik +1)
529. [Umiejętność wroga [9000204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9000204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [Umiejętność wroga [9000204] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9000204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Umiejętność wroga [9000303] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Enemy.json :: dataList[id=9000303].levelList[level=1].name
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Umiejętność wroga [9000304] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Enemy.json :: dataList[id=9000304].levelList[level=1].name
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Umiejętność wroga [9000304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9000304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Umiejętność wroga [9001401] (ulepszenie 1) — nazwa] 후리기
   źródło: Skills_Enemy.json :: dataList[id=9001401].levelList[level=1].name
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność wroga [9001401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9001401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 3
536. [Umiejętność wroga [9001402] (ulepszenie 1) — nazwa] 연속 방어
   źródło: Skills_Enemy.json :: dataList[id=9001402].levelList[level=1].name
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [9001501] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9001501].levelList[level=1].name
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [9001502] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9001502].levelList[level=1].name
   (powtórzenie elementu 512 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [9001502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9001502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [Umiejętność wroga [9001502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9001502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
541. [Umiejętność wroga [9001502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9001502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Umiejętność wroga [9001601] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Enemy.json :: dataList[id=9001601].levelList[level=1].name
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Umiejętność wroga [9001602] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Enemy.json :: dataList[id=9001602].levelList[level=1].name
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Umiejętność wroga [9001602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9001602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Umiejętność wroga [9001603] (ulepszenie 1) — nazwa] 연속 방어
   źródło: Skills_Enemy.json :: dataList[id=9001603].levelList[level=1].name
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [9100105] (ulepszenie 1) — nazwa] 울리기
   źródło: Skills_Enemy.json :: dataList[id=9100105].levelList[level=1].name
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Umiejętność wroga [9100106] (ulepszenie 1) — nazwa] 방어 명령
   źródło: Skills_Enemy.json :: dataList[id=9100106].levelList[level=1].name
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [9100106] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 2명에게 다음 턴에 보호 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100106].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Protection to 2 random allies next turn
   PL: [WhenUse] Nakłada na 2 losowych sojuszników na następną turę: Ochrona 1
549. [Umiejętność wroga [9100108] (ulepszenie 1) — nazwa] 단단함
   źródło: Skills_Enemy.json :: dataList[id=9100108].levelList[level=1].name
   limit: do 40 znaków
   EN: Harden
   PL: Twardość
550. [Umiejętność wroga [9100109] (ulepszenie 1) — nazwa] 공격 명령
   źródło: Skills_Enemy.json :: dataList[id=9100109].levelList[level=1].name
   (powtórzenie elementu 497 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Umiejętność wroga [9100109] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9100109].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +5 Rupture Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie (licznik +5)
552. [Umiejętność wroga [9100201] (ulepszenie 1) — nazwa] 울리기
   źródło: Skills_Enemy.json :: dataList[id=9100201].levelList[level=1].name
   (powtórzenie elementu 496 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Umiejętność wroga [9100201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9100201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Target loses 5 SP
   PL: [OnSucceedAttackHead] Poczytalność celu -5
554. [Umiejętność wroga [9100201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9100201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność wroga [9100202] (ulepszenie 1) — nazwa] 공격 명령
   źródło: Skills_Enemy.json :: dataList[id=9100202].levelList[level=1].name
   (powtórzenie elementu 497 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [9100202] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 2명에게 다음 턴에 피해량 증가 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Damage Up to 2 random allies next turn
   PL: [WhenUse] Nakłada na 2 losowych sojuszników na następną turę: Wzrost Obrażeń 1
557. [Umiejętność wroga [9100202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9100202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [9100203] (ulepszenie 1) — nazwa] 정신 파동
   źródło: Skills_Enemy.json :: dataList[id=9100203].levelList[level=1].name
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [9100203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 정신력 -15
   źródło: Skills_Enemy.json :: dataList[id=9100203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Target loses 15 SP
   PL: [OnSucceedAttackHead] Poczytalność celu -15
560. [Umiejętność wroga [9100204] (ulepszenie 1) — nazwa] 단단함
   źródło: Skills_Enemy.json :: dataList[id=9100204].levelList[level=1].name
   (powtórzenie elementu 549 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [9100205] (ulepszenie 1) — nazwa] 방어 명령
   źródło: Skills_Enemy.json :: dataList[id=9100205].levelList[level=1].name
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [9100205] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 2명에게 다음 턴에 보호 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100205].levelList[level=1].desc
   (powtórzenie elementu 548 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [9100205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9100205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Umiejętność wroga [9001701] (ulepszenie 1) — nazwa] 휘두르기
   źródło: Skills_Enemy.json :: dataList[id=9001701].levelList[level=1].name
   limit: do 40 znaków
   EN: Swipe
   PL: Zamach
565. [Umiejętność wroga [9001702] (ulepszenie 1) — nazwa] 비열한 타격
   źródło: Skills_Enemy.json :: dataList[id=9001702].levelList[level=1].name
   limit: do 40 znaków
   EN: Sneaky Bash
   PL: Podłe uderzenie
566. [Umiejętność wroga [9001702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9001702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Umiejętność wroga [9001702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9001702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [Umiejętność wroga [9001703] (ulepszenie 1) — nazwa] 작은 소망
   źródło: Skills_Enemy.json :: dataList[id=9001703].levelList[level=1].name
   limit: do 40 znaków
   EN: Wee Wish
   PL: Małe życzenie
569. [Umiejętność wroga [9001703] (ulepszenie 1) — opis] [StartBattle] 두번째 슬롯 스킬의 모든 코인이 앞면이 나옴
   źródło: Skills_Enemy.json :: dataList[id=9001703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Every Coin of the skill in the 2nd slot lands Heads
   PL: [StartBattle] Wszystkie monety umiejętności z drugiego slotu wypadają orłem
570. [Umiejętność wroga [9001801] (ulepszenie 1) — nazwa] 내려베기
   źródło: Skills_Enemy.json :: dataList[id=9001801].levelList[level=1].name
   limit: do 40 znaków
   EN: Pipe Down
   PL: Cięcie w dół
571. [Umiejętność wroga [9001802] (ulepszenie 1) — nazwa] 육중한 참격
   źródło: Skills_Enemy.json :: dataList[id=9001802].levelList[level=1].name
   limit: do 40 znaków
   EN: Heavy Swing
   PL: Ciężkie cięcie
572. [Umiejętność wroga [9001802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9001802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [9001802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9001802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Umiejętność wroga [9001803] (ulepszenie 1) — nazwa] 작은 소망
   źródło: Skills_Enemy.json :: dataList[id=9001803].levelList[level=1].name
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Umiejętność wroga [9001803] (ulepszenie 1) — opis] [StartBattle] 두번째 슬롯 스킬의 모든 코인이 앞면이 나옴
   źródło: Skills_Enemy.json :: dataList[id=9001803].levelList[level=1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
576. [Umiejętność wroga [9001901] (ulepszenie 1) — nazwa] 쑤시기
   źródło: Skills_Enemy.json :: dataList[id=9001901].levelList[level=1].name
   limit: do 40 znaków
   EN: Carve
   PL: Dłubnięcie
577. [Umiejętność wroga [9001902] (ulepszenie 1) — nazwa] 야비한 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9001902].levelList[level=1].name
   limit: do 40 znaków
   EN: Cunning Stab
   PL: Niecne pchnięcie
578. [Umiejętność wroga [9001902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9001902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 2
579. [Umiejętność wroga [9001903] (ulepszenie 1) — nazwa] 작은 소망
   źródło: Skills_Enemy.json :: dataList[id=9001903].levelList[level=1].name
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Umiejętność wroga [9001903] (ulepszenie 1) — opis] [StartBattle] 두번째 슬롯 스킬의 모든 코인이 앞면이 나옴
   źródło: Skills_Enemy.json :: dataList[id=9001903].levelList[level=1].desc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Umiejętność wroga [9001904] (ulepszenie 1) — nazwa] 막기
   źródło: Skills_Enemy.json :: dataList[id=9001904].levelList[level=1].name
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [9100301] (ulepszenie 1) — nazwa] 목긋기
   źródło: Skills_Enemy.json :: dataList[id=9100301].levelList[level=1].name
   limit: do 40 znaków
   EN: Throat Slit
   PL: Podcięcie gardła
583. [Umiejętność wroga [9100301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9100301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bleed next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Krwawienie 3
584. [Umiejętność wroga [9100302] (ulepszenie 1) — nazwa] 후비기
   źródło: Skills_Enemy.json :: dataList[id=9100302].levelList[level=1].name
   limit: do 40 znaków
   EN: Shank
   PL: Dźgnięcie
585. [Umiejętność wroga [9100302] (ulepszenie 1) — opis] [BeforeAttack] 대상의 체력이 50% 미만이면, 스킬의 1,2 코인이 추가됨
   źródło: Skills_Enemy.json :: dataList[id=9100302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] If target has less than 50% HP, use Coin 1 and 2 an additional time
   PL: [BeforeAttack] Jeśli HP celu jest poniżej 50%, umiejętność zyskuje dodatkowo monety 1 i 2
586. [Umiejętność wroga [9100302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 2
587. [Umiejętność wroga [9100302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Umiejętność wroga [9100303] (ulepszenie 1) — nazwa] 난도질
   źródło: Skills_Enemy.json :: dataList[id=9100303].levelList[level=1].name
   limit: do 40 znaków
   EN: Mutilate
   PL: Masakra
589. [Umiejętność wroga [9100303] (ulepszenie 1) — opis] [EnemyKill] 이 스킬 1회 재사용
   źródło: Skills_Enemy.json :: dataList[id=9100303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Use this skill 1 more time
   PL: [EnemyKill] 1 ponowne użycie tej umiejętności
590. [Umiejętność wroga [9100303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상에게 피해 3
   źródło: Skills_Enemy.json :: dataList[id=9100303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal 3 damage
   PL: [OnSucceedAttackHead] Zadaje celowi 3 pkt obrażeń
591. [Umiejętność wroga [9100303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 대상에게 피해 3
   źródło: Skills_Enemy.json :: dataList[id=9100303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 590 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [9100303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 대상에게 피해 3
   źródło: Skills_Enemy.json :: dataList[id=9100303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 590 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [9100304] (ulepszenie 1) — nazwa] 본 때를 보여주마...!
   źródło: Skills_Enemy.json :: dataList[id=9100304].levelList[level=1].name
   limit: do 40 znaków
   EN: I’ll Show You…!
   PL: Ja wam pokażę…!
594. [Umiejętność wroga [9100304] (ulepszenie 1) — opis] [StartBattle] 공격 위력 증가 1를 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 1 Attack Power Up
   PL: [StartBattle] Zyskuje: Wzrost Mocy Ataku 1
595. [Umiejętność wroga [9100305] (ulepszenie 1) — nazwa] 번뜩이는 소망
   źródło: Skills_Enemy.json :: dataList[id=9100305].levelList[level=1].name
   limit: do 40 znaków
   EN: Glinting Wish
   PL: Błyskające życzenie
596. [Umiejętność wroga [9100305] (ulepszenie 1) — opis] [StartBattle] 이번 턴에 모든 코인이 반드시 앞면이 나옴
   źródło: Skills_Enemy.json :: dataList[id=9100305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All Coins land Heads this turn
   PL: [StartBattle] W tej turze wszystkie monety na pewno wypadają orłem
597. [Umiejętność wroga [9100306] (ulepszenie 1) — nazwa] 꺼져!
   źródło: Skills_Enemy.json :: dataList[id=9100306].levelList[level=1].name
   limit: do 40 znaków
   EN: Buzz Off!
   PL: Spierdalaj!
598. [Umiejętność wroga [9002001] (ulepszenie 1) — nazwa] 침입자 발견!
   źródło: Skills_Enemy.json :: dataList[id=9002001].levelList[level=1].name
   limit: do 40 znaków
   EN: Intruder Alert!
   PL: Wykryto intruza!
599. [Umiejętność wroga [9002001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [9002002] (ulepszenie 1) — nazwa] 꼼짝마!
   źródło: Skills_Enemy.json :: dataList[id=9002002].levelList[level=1].name
   limit: do 40 znaków
   EN: Freeze!
   PL: Ani drgnij!
601. [Umiejętność wroga [9002002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 더하기 코인 약화 4 부여
   źródło: Skills_Enemy.json :: dataList[id=9002002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Plus Coin Drop next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Osłabienie Monet Dodatnich 4
602. [Umiejętność wroga [9002003] (ulepszenie 1) — nazwa] 가만히 있어!
   źródło: Skills_Enemy.json :: dataList[id=9002003].levelList[level=1].name
   limit: do 40 znaków
   EN: Hold It Right There!
   PL: Stój, gdzie stoisz!
603. [Umiejętność wroga [9002003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 위력 감소 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy 1
604. [Umiejętność wroga [9002003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 위력 감소 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [9002101] (ulepszenie 1) — nazwa] 아플거다!
   źródło: Skills_Enemy.json :: dataList[id=9002101].levelList[level=1].name
   limit: do 40 znaków
   EN: This’ll Hurt!
   PL: Zaboli!
606. [Umiejętność wroga [9002101] (ulepszenie 1) — opis] [WinDuel] 스킬 위력 +1
   źródło: Skills_Enemy.json :: dataList[id=9002101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Skill Power +1
   PL: [WinDuel] Moc umiejętności +1
607. [Umiejętność wroga [9002301] (ulepszenie 1) — nazwa] 침입자 포착
   źródło: Skills_Enemy.json :: dataList[id=9002301].levelList[level=1].name
   limit: do 40 znaków
   EN: Interloper Spotted
   PL: Namierzono intruza
608. [Umiejętność wroga [9002301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę Spętanie 3
609. [Umiejętność wroga [9002302] (ulepszenie 1) — nazwa] 견제
   źródło: Skills_Enemy.json :: dataList[id=9002302].levelList[level=1].name
   limit: do 40 znaków
   EN: Wary Move
   PL: Ostrożne powstrzymanie
610. [Umiejętność wroga [9002302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1
611. [Umiejętność wroga [9002303] (ulepszenie 1) — nazwa] 무차별 제압
   źródło: Skills_Enemy.json :: dataList[id=9002303].levelList[level=1].name
   limit: do 40 znaków
   EN: Wide Arrest
   PL: Bezwzględne obezwładnienie
612. [Umiejętność wroga [9002303] (ulepszenie 1) — opis] [WinDuel] 스킬 위력 + 2
   źródło: Skills_Enemy.json :: dataList[id=9002303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Skill Power +2
   PL: [WinDuel] Moc umiejętności +2
613. [Umiejętność wroga [9002303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
614. [Umiejętność wroga [9002304] (ulepszenie 1) — nazwa] 어림 없지
   źródło: Skills_Enemy.json :: dataList[id=9002304].levelList[level=1].name
   limit: do 40 znaków
   EN: Not a Chance
   PL: Nie ma mowy
615. [Umiejętność wroga [9002401] (ulepszenie 1) — nazwa] 춤을 춥시다~
   źródło: Skills_Enemy.json :: dataList[id=9002401].levelList[level=1].name
   limit: do 40 znaków
   EN: Bailemos~
   PL: Zatańczmy~
616. [Umiejętność wroga [9002401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 정신력 2 회복
   źródło: Skills_Enemy.json :: dataList[id=9002401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 2 SP
   PL: [OnSucceedAttack] Odzyskuje 2 pkt Poczytalności
617. [Umiejętność wroga [9002401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 정신력 2 회복
   źródło: Skills_Enemy.json :: dataList[id=9002401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [9002401] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 정신력 2 회복
   źródło: Skills_Enemy.json :: dataList[id=9002401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Umiejętność wroga [9002402] (ulepszenie 1) — nazwa] 평화의 춤
   źródło: Skills_Enemy.json :: dataList[id=9002402].levelList[level=1].name
   limit: do 40 znaków
   EN: Danza de Paz
   PL: Taniec pokoju
620. [Umiejętność wroga [9002402] (ulepszenie 1) — opis] [WhenUse] 모든 아군에게 다음 턴에 수비 위력 증가 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Defense Power Up to all allies next turn
   PL: [WhenUse] Nakłada na wszystkich sojuszników na następną turę: Wzrost Mocy Obrony 1
621. [Umiejętność wroga [9002403] (ulepszenie 1) — nazwa] 댄스 대결
   źródło: Skills_Enemy.json :: dataList[id=9002403].levelList[level=1].name
   limit: do 40 znaków
   EN: Duelo de Baile
   PL: Pojedynek taneczny
622. [Umiejętność wroga [9002403] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9002403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Target loses 5 SP
   PL: [WinDuel] Poczytalność celu -5
623. [Umiejętność wroga [9002403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9002403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 2
624. [Umiejętność wroga [9002404] (ulepszenie 1) — nazwa] 흥겨운 찌르기
   źródło: Skills_Enemy.json :: dataList[id=9002404].levelList[level=1].name
   limit: do 40 znaków
   EN: Puñales Joviales
   PL: Wesołe dźgnięcia
625. [Umiejętność wroga [9002404] (ulepszenie 1) — opis] 정신력이 0 미만인 대상 공격 시 스킬 위력 +1
   źródło: Skills_Enemy.json :: dataList[id=9002404].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s SP is below 0, Skill Power +1
   PL: Przy ataku na cel z Poczytalnością poniżej 0: moc umiejętności +1
626. [Umiejętność wroga [9002405] (ulepszenie 1) — nazwa] 올레!
   źródło: Skills_Enemy.json :: dataList[id=9002405].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Olé!
   PL: ¡Olé!
627. [Umiejętność wroga [9002405] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9002405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Target loses 5 SP
   PL: [OnSucceedEvade] Poczytalność celu -5
628. [Umiejętność wroga [9002502] (ulepszenie 1) — nazwa] 정열의 춤
   źródło: Skills_Enemy.json :: dataList[id=9002502].levelList[level=1].name
   limit: do 40 znaków
   EN: Danza de Emoción
   PL: Taniec namiętności
629. [Umiejętność wroga [9002502] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Skills_Enemy.json :: dataList[id=9002502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Attack Power Up next turn
   PL: [WhenUse] Zyskuje na następną turę: Wzrost Mocy Ataku 1
630. [Umiejętność wroga [9100401] (ulepszenie 1) — nazwa] 격정의 춤사위
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].name
   limit: do 40 znaków
   EN: Pasos Pasionales
   PL: Porywający taniec namiętności
631. [Umiejętność wroga [9100401] (ulepszenie 1) — opis] [WhenUse] 정신력 5 회복
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 5 SP
   PL: [WhenUse] Odzyskuje 5 pkt Poczytalności
632. [Umiejętność wroga [9100401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Poise next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Oddech 1
633. [Umiejętność wroga [9100401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Umiejętność wroga [9100401] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Umiejętność wroga [9100401] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 호흡 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100401].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Umiejętność wroga [9100402] (ulepszenie 1) — nazwa] 이거 밖에 안돼?
   źródło: Skills_Enemy.json :: dataList[id=9100402].levelList[level=1].name
   limit: do 40 znaków
   EN: ¿Eso es todo?
   PL: Tylko na tyle cię stać?
637. [Umiejętność wroga [9100402] (ulepszenie 1) — opis] [WinDuel] 대상에게 정신 피해 10
   źródło: Skills_Enemy.json :: dataList[id=9100402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 10 SP damage
   PL: [WinDuel] Zadaje celowi 10 pkt obrażeń Poczytalności
638. [Umiejętność wroga [9100402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소, 마비 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9100402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Attack Power Down and Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku, Paraliż 3
639. [Umiejętność wroga [9100403] (ulepszenie 1) — nazwa] 날카롭게!
   źródło: Skills_Enemy.json :: dataList[id=9100403].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Bruscamente!
   PL: Ostro!
640. [Umiejętność wroga [9100403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 2를 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Attack Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 2
641. [Umiejętność wroga [9100404] (ulepszenie 1) — nazwa] 날렵하게~
   źródło: Skills_Enemy.json :: dataList[id=9100404].levelList[level=1].name
   limit: do 40 znaków
   EN: Rápidamente~
   PL: Zwinnie~
642. [Umiejętność wroga [9100404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 수비 위력 증가 2를 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Defense Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Obrony 2
643. [Umiejętność wroga [9100405] (ulepszenie 1) — nazwa] 파냐타 파티~!
   źródło: Skills_Enemy.json :: dataList[id=9100405].levelList[level=1].name
   limit: do 40 znaków
   EN: Pañata Party~!
   PL: Pañata Party~!
644. [Umiejętność wroga [9100405] (ulepszenie 1) — opis] [WhenUse] 정신력이 0미만인 적 공격 시 대상의 정신력에 비례하여 크리티컬 발동 확률 증가
   źródło: Skills_Enemy.json :: dataList[id=9100405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target’s SP is below 0, crit chance increases in proportion to target’s SP
   PL: [WhenUse] Atak na wroga z Poczytalnością poniżej 0: szansa na trafienie krytyczne rośnie z Poczytalnością celu
645. [Umiejętność wroga [9100405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Enemy.json :: dataList[id=9100405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttackHead] Odzyskuje przełamanie równe 50% zadanych obrażeń
646. [Umiejętność wroga [9100406] (ulepszenie 1) — nazwa] 엑셀렌떼!
   źródło: Skills_Enemy.json :: dataList[id=9100406].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Excelente!
   PL: ¡Excelente!
647. [Umiejętność wroga [9100406] (ulepszenie 1) — opis] [OnSucceedEvade] 흐트러짐 회복 5. 대상에게 정신 피해 5
   źródło: Skills_Enemy.json :: dataList[id=9100406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Lower user’s Stagger Threshold by 5; Deal 5 SP damage
   PL: [OnSucceedEvade] Obniża własny próg przełamania o 5. Zadaje celowi 5 pkt obrażeń Poczytalności
648. [Umiejętność wroga [9002601] (ulepszenie 1) — nazwa] 확 찢어불랑게
   źródło: Skills_Enemy.json :: dataList[id=9002601].levelList[level=1].name
   limit: do 40 znaków
   EN: I’ll Tear Ya Apart
   PL: Rozedrę cię, ino patrz
649. [Umiejętność wroga [9002601] (ulepszenie 1) — opis] 대상의 정신력이 자신보다 낮으면 스킬 위력 +1
   źródło: Skills_Enemy.json :: dataList[id=9002601].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s SP is lower than user’s, Skill Power +1
   PL: Jeśli Poczytalność celu jest niższa niż własna: moc umiejętności +1
650. [Umiejętność wroga [9002601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 3
651. [Umiejętność wroga [9002601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 650 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Umiejętność wroga [9002602] (ulepszenie 1) — nazwa] 살벌한 환영인사
   źródło: Skills_Enemy.json :: dataList[id=9002602].levelList[level=1].name
   limit: do 40 znaków
   EN: Gruesome Welcome
   PL: Krwawe powitanie
653. [Umiejętność wroga [9002602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 15
   źródło: Skills_Enemy.json :: dataList[id=9002602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 15 pkt obrażeń Poczytalności
654. [Umiejętność wroga [9002603] (ulepszenie 1) — nazwa] 쏟아지는 욕설
   źródło: Skills_Enemy.json :: dataList[id=9002603].levelList[level=1].name
   limit: do 40 znaków
   EN: Insult Barrage
   PL: Grad wyzwisk
655. [Umiejętność wroga [9002603] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 1명 정신력 10 회복
   źródło: Skills_Enemy.json :: dataList[id=9002603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Heal 10 SP for a random ally
   PL: [WinDuel] 1 losowy sojusznik odzyskuje 10 pkt Poczytalności
656. [Umiejętność wroga [9002603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Enemy.json :: dataList[id=9002603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [Umiejętność wroga [9002604] (ulepszenie 1) — nazwa] 마!
   źródło: Skills_Enemy.json :: dataList[id=9002604].levelList[level=1].name
   limit: do 40 znaków
   EN: Ey!
   PL: Ej!
658. [Umiejętność wroga [9002604] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 - 15
   źródło: Skills_Enemy.json :: dataList[id=9002604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Target loses 15 SP
   PL: [WinDuel] Poczytalność celu -15
659. [Umiejętność wroga [9002604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [9002607] (ulepszenie 1) — nazwa] 눈깔 안 치워잉?
   źródło: Skills_Enemy.json :: dataList[id=9002607].levelList[level=1].name
   limit: do 40 znaków
   EN: What’re Ya Lookin’ At?
   PL: Czego się gapisz, ha?
661. [Umiejętność wroga [9002701] (ulepszenie 1) — nazwa] 대그빡을 쪼개불라
   źródło: Skills_Enemy.json :: dataList[id=9002701].levelList[level=1].name
   limit: do 40 znaków
   EN: I’ll Crack Ya Skull
   PL: Łeb ci rozwalę, ino patrz
662. [Umiejętność wroga [9002701] (ulepszenie 1) — opis] 대상의 정신력이 자신보다 낮으면 스킬 위력 +1
   źródło: Skills_Enemy.json :: dataList[id=9002701].levelList[level=1].desc
   (powtórzenie elementu 649 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [9002701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9002701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Bleed Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie (licznik +2)
664. [Umiejętność wroga [9002801] (ulepszenie 1) — nazwa] 돌격
   źródło: Skills_Enemy.json :: dataList[id=9002801].levelList[level=1].name
   limit: do 40 znaków
   EN: Raid
   PL: Szturm
665. [Umiejętność wroga [9002801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Tremor next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Drżenie 1
666. [Umiejętność wroga [9002801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 665 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [9002801] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002801].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 665 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Umiejętność wroga [9002802] (ulepszenie 1) — nazwa] 저지
   źródło: Skills_Enemy.json :: dataList[id=9002802].levelList[level=1].name
   limit: do 40 znaków
   EN: Blockade
   PL: Zapora
669. [Umiejętność wroga [9002803] (ulepszenie 1) — nazwa] 표적 무력화
   źródło: Skills_Enemy.json :: dataList[id=9002803].levelList[level=1].name
   limit: do 40 znaków
   EN: Neutralize Target
   PL: Obezwładnienie celu
670. [Umiejętność wroga [9002803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Tremor next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Drżenie 3
671. [Umiejętność wroga [9002803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9002803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
672. [Umiejętność wroga [9002804] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Enemy.json :: dataList[id=9002804].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate HP Bullet
   PL: Aktywacja pocisków HP
673. [Umiejętność wroga [9002804] (ulepszenie 1) — opis] [WhenUse] 체력 10 회복
   źródło: Skills_Enemy.json :: dataList[id=9002804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 10 HP
   PL: [WhenUse] Odzyskuje 10 pkt HP
674. [Umiejętność wroga [9002901] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Enemy.json :: dataList[id=9002901].levelList[level=1].name
   limit: do 40 znaków
   EN: Takedown
   PL: Pacyfikacja
675. [Umiejętność wroga [9002901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9002901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Tremor Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Drżenie (licznik +1)
676. [Umiejętność wroga [9003001] (ulepszenie 1) — nazwa] 방호
   źródło: Skills_Enemy.json :: dataList[id=9003001].levelList[level=1].name
   limit: do 40 znaków
   EN: Shelter
   PL: Osłona
677. [Umiejętność wroga [9003001] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 수비 위력 증가 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Apply 1 Defense Power Up to 2 random allies next turn
   PL: [WinDuel] Nakłada na 2 losowych sojuszników na następną turę: Wzrost Mocy Obrony 1
678. [Umiejętność wroga [9003002] (ulepszenie 1) — nazwa] 저지
   źródło: Skills_Enemy.json :: dataList[id=9003002].levelList[level=1].name
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [9003002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9003002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] Wywołuje: Wybuch Drżenia
680. [Umiejętność wroga [9003101] (ulepszenie 1) — nazwa] 엄호
   źródło: Skills_Enemy.json :: dataList[id=9003101].levelList[level=1].name
   limit: do 40 znaków
   EN: Cover
   PL: Osłona
681. [Umiejętność wroga [9003101] (ulepszenie 1) — opis] [WinDuel] 자신을 제외한 무작위 아군 1명에게 다음 턴에 보호 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Apply 2 Protection to a random other ally next turn
   PL: [WinDuel] Nakłada na 1 losowego sojusznika (poza sobą) na następną turę: Ochrona 2
682. [Umiejętność wroga [9003201] (ulepszenie 1) — nazwa] 찔러넣기
   źródło: Skills_Enemy.json :: dataList[id=9003201].levelList[level=1].name
   limit: do 40 znaków
   EN: Plunge In
   PL: Wbicie
683. [Umiejętność wroga [9003201] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003201].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2
684. [Umiejętność wroga [9003202] (ulepszenie 1) — nazwa] 못질
   źródło: Skills_Enemy.json :: dataList[id=9003202].levelList[level=1].name
   limit: do 40 znaków
   EN: Nail Pin
   PL: Przybijanie gwoździem
685. [Umiejętność wroga [9003202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Gwoździe N Corp. 1
686. [Umiejętność wroga [9003202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Umiejętność wroga [9003301] (ulepszenie 1) — nazwa] 두드리기
   źródło: Skills_Enemy.json :: dataList[id=9003301].levelList[level=1].name
   limit: do 40 znaków
   EN: Knock
   PL: Stukanie
688. [Umiejętność wroga [9003301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비, 수비 위력 감소 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze and Defense Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż, Spadek Mocy Obrony 1
689. [Umiejętność wroga [9003302] (ulepszenie 1) — nazwa] 망치질
   źródło: Skills_Enemy.json :: dataList[id=9003302].levelList[level=1].name
   limit: do 40 znaków
   EN: Hammer
   PL: Młotkowanie
690. [Umiejętność wroga [9003302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9003302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Umiejętność wroga [9003401] (ulepszenie 1) — nazwa] 이단 심판
   źródło: Skills_Enemy.json :: dataList[id=9003401].levelList[level=1].name
   limit: do 40 znaków
   EN: Inquisition
   PL: Sąd nad herezją
692. [Umiejętność wroga [9003401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 N Corp’s Nails
   PL: [OnSucceedAttackHead] Nakłada: Gwoździe N Corp. 1
693. [Umiejętność wroga [9003401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9003401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 650 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [Umiejętność wroga [9003502] (ulepszenie 1) — nazwa] 거친 못질
   źródło: Skills_Enemy.json :: dataList[id=9003502].levelList[level=1].name
   limit: do 40 znaków
   EN: Rough Nailing
   PL: Brutalne przybijanie
695. [Umiejętność wroga [9003502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못, 출혈 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails and Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Gwoździe N Corp., Krwawienie 1
696. [Umiejętność wroga [9003502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못, 출혈 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 695 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Umiejętność wroga [9003502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못, 출혈 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 695 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [Umiejętność wroga [9003503] (ulepszenie 1) — nazwa] 공격적인 설파
   źródło: Skills_Enemy.json :: dataList[id=9003503].levelList[level=1].name
   limit: do 40 znaków
   EN: Aggressive Preaching
   PL: Napastliwe kazanie
699. [Umiejętność wroga [9003503] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 취약 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9003503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 2 Fragile next turn
   PL: [DefeatDuel] Zyskuje na następną turę: Podatność 2
700. [Umiejętność wroga [9003503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 2
701. [Umiejętność wroga [9003504] (ulepszenie 1) — nazwa] 감히!
   źródło: Skills_Enemy.json :: dataList[id=9003504].levelList[level=1].name
   limit: do 40 znaków
   EN: You Dare!
   PL: Jak śmiesz!
702. [Umiejętność wroga [9003504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 N Corp’s Nails next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Gwoździe N Corp. 1
703. [Umiejętność wroga [9003602] (ulepszenie 1) — nazwa] 드센 망치질
   źródło: Skills_Enemy.json :: dataList[id=9003602].levelList[level=1].name
   limit: do 40 znaków
   EN: Vigorous Hammering
   PL: Zawzięte młotkowanie
704. [Umiejętność wroga [9003602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3, 마비 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind and 2 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 3, Paraliż 2
705. [Umiejętność wroga [9003603] (ulepszenie 1) — nazwa] 압도적인 설파
   źródło: Skills_Enemy.json :: dataList[id=9003603].levelList[level=1].name
   limit: do 40 znaków
   EN: Oppressive Preaching
   PL: Przytłaczające kazanie
706. [Umiejętność wroga [9003603] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 공격 위력 감소 2를 얻음
   źródło: Skills_Enemy.json :: dataList[id=9003603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 2 Attack Power Down next turn
   PL: [DefeatDuel] Zyskuje na następną turę: Spadek Mocy Ataku 2
707. [Umiejętność wroga [9003603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [9003701] (ulepszenie 1) — nazwa] 거친 이단 심판
   źródło: Skills_Enemy.json :: dataList[id=9003701].levelList[level=1].name
   limit: do 40 znaków
   EN: Assertive Inquisition
   PL: Brutalny sąd nad herezją
709. [Umiejętność wroga [9003701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 692 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Umiejętność wroga [9003701] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5 이상 있으면 다음 턴에 속박 10 부여
   źródło: Skills_Enemy.json :: dataList[id=9003701].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, inflict 10 Bind next turn
   PL: [OnSucceedAttack] Jeśli cel ma Gwoździe N Corp. o wartości co najmniej 5, nakłada na następną turę: Spętanie 10
711. [Umiejętność wroga [9003801] (ulepszenie 1) — nazwa] 꿰뚫는 못
   źródło: Skills_Enemy.json :: dataList[id=9003801].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrusting Nail
   PL: Przebijający gwóźdź
712. [Umiejętność wroga [9003801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 N Corp’s Nails next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Gwoździe N Corp. 2
713. [Umiejętność wroga [9003803] (ulepszenie 1) — nazwa] 집결
   źródło: Skills_Enemy.json :: dataList[id=9003803].levelList[level=1].name
   limit: do 40 znaków
   EN: Congregate
   PL: Zbiórka
714. [Umiejętność wroga [9003803] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 광신 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9003803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Apply 1 Fanatic to 2 random allies next turn
   PL: [WinDuel] Nakłada na 2 losowych sojuszników na następną turę: Fanatyzm 1
715. [Umiejętność wroga [9003803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 683 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [9003804] (ulepszenie 1) — nazwa] 단단한 믿음
   źródło: Skills_Enemy.json :: dataList[id=9003804].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardy Faith
   PL: Twarda wiara
717. [Umiejętność wroga [9003804] (ulepszenie 1) — opis] [WhenUse] 보호 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9003804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Protection
   PL: [WhenUse] Zyskuje: Ochrona 1
718. [Umiejętność wroga [9003901] (ulepszenie 1) — nazwa] 다스리는 망치
   źródło: Skills_Enemy.json :: dataList[id=9003901].levelList[level=1].name
   limit: do 40 znaków
   EN: Ruling Hammer
   PL: Młot władzy
719. [Umiejętność wroga [9003901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 3, 공격 위력 감소 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bind and 2 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 3, Spadek Mocy Ataku 2
720. [Umiejętność wroga [9003903] (ulepszenie 1) — nazwa] 단결
   źródło: Skills_Enemy.json :: dataList[id=9003903].levelList[level=1].name
   limit: do 40 znaków
   EN: Unite
   PL: Jedność
721. [Umiejętność wroga [9003903] (ulepszenie 1) — opis] [WinDuel] 정신력이 가장 낮은 아군 2명의 정신력 15 회복
   źródło: Skills_Enemy.json :: dataList[id=9003903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Heal 15 SP for 2 allies with the least SP
   PL: [WinDuel] 2 sojuszników z najniższą Poczytalnością odzyskuje 15 pkt Poczytalności
722. [Umiejętność wroga [9003903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9003903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 683 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność wroga [9004001] (ulepszenie 1) — nazwa] 육중한 이단 심판
   źródło: Skills_Enemy.json :: dataList[id=9004001].levelList[level=1].name
   limit: do 40 znaków
   EN: Ponderous Inquisition
   PL: Ciężki sąd nad herezją
724. [Umiejętność wroga [9004001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] N사의 못 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9004001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 N Corp’s Nails
   PL: [OnSucceedAttackHead] Nakłada: Gwoździe N Corp. 2
725. [Umiejętność wroga [9004001] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5 이상 있으면 다음 턴에 공격 위력 감소, 마비 10 부여
   źródło: Skills_Enemy.json :: dataList[id=9004001].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, inflict 10 Attack Power Down and Paralyze next turn
   PL: [OnSucceedAttack] Jeśli cel ma Gwoździe N Corp. o wartości co najmniej 5, nakłada na następną turę: Spadek Mocy Ataku, Paraliż 10
726. [Umiejętność wroga [9100501] (ulepszenie 1) — nazwa] 대못 박기
   źródło: Skills_Enemy.json :: dataList[id=9100501].levelList[level=1].name
   limit: do 40 znaków
   EN: Spike Drive
   PL: Wbicie kołka
727. [Umiejętność wroga [9100501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Umiejętność wroga [9100501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [Umiejętność wroga [9100501] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 712 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [9100502] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Enemy.json :: dataList[id=9100502].levelList[level=1].name
   limit: do 40 znaków
   EN: Drive
   PL: Wbicie
731. [Umiejętność wroga [9100502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 , 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed and 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 5, Podatność 2
732. [Umiejętność wroga [9100503] (ulepszenie 1) — nazwa] 망치들이여...!
   źródło: Skills_Enemy.json :: dataList[id=9100503].levelList[level=1].name
   limit: do 40 znaków
   EN: Hammers, Heed Me…!
   PL: Młoty moje…!
733. [Umiejętność wroga [9100503] (ulepszenie 1) — opis] [WinDuel] 모든 아군에게 다음 턴에 광신 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Apply 1 Fanatic to all allies next turn
   PL: [WinDuel] Nakłada na wszystkich sojuszników na następną turę: Fanatyzm 1
734. [Umiejętność wroga [9100503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 정신력이 가장 낮은 아군 2명의 정신력 10 회복
   źródło: Skills_Enemy.json :: dataList[id=9100503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 SP for 2 allies with the least SP
   PL: [OnSucceedAttack] 2 sojuszników z najniższą Poczytalnością odzyskuje 10 pkt Poczytalności
735. [Umiejętność wroga [9100504] (ulepszenie 1) — nazwa] 죄를 씻어내노라
   źródło: Skills_Enemy.json :: dataList[id=9100504].levelList[level=1].name
   limit: do 40 znaków
   EN: You Are Cleansed of Sin
   PL: Obmywam cię z grzechów
736. [Umiejętność wroga [9100504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] N사의 못 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9100504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 N Corp’s Nails
   PL: [OnSucceedAttackHead] Nakłada: Gwoździe N Corp. 3
737. [Umiejętność wroga [9100504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5 이상 있으면 흐트러짐 상태로 만듦
   źródło: Skills_Enemy.json :: dataList[id=9100504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them
   PL: [OnSucceedAttack] Jeśli cel ma Gwoździe N Corp. o wartości co najmniej 5, wprowadza go w stan przełamania
738. [Umiejętność wroga [9100505] (ulepszenie 1) — nazwa] 굳센 믿음
   źródło: Skills_Enemy.json :: dataList[id=9100505].levelList[level=1].name
   limit: do 40 znaków
   EN: Stalwart Faith
   PL: Niezłomna wiara
739. [Umiejętność wroga [9100505] (ulepszenie 1) — opis] [WhenUse] 보호 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 2 Protection
   PL: [WhenUse] Zyskuje: Ochrona 2
740. [Umiejętność wroga [9100601] (ulepszenie 1) — nazwa] 대못 박기
   źródło: Skills_Enemy.json :: dataList[id=9100601].levelList[level=1].name
   (powtórzenie elementu 726 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Umiejętność wroga [9100601] (ulepszenie 1) — opis] 체력이 50%미만일 때, 부여하는 N사의 못 + 1
   źródło: Skills_Enemy.json :: dataList[id=9100601].levelList[level=1].desc
   limit: do 120 znaków
   EN: At less than 50% HP, inflict +1 N Corp’s Nails
   PL: Gdy HP jest poniżej 50%: nakładane Gwoździe N Corp. +1
742. [Umiejętność wroga [9100601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Umiejętność wroga [9100601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Umiejętność wroga [9100601] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100601].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 712 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Umiejętność wroga [9100602] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Enemy.json :: dataList[id=9100602].levelList[level=1].name
   (powtórzenie elementu 730 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [Umiejętność wroga [9100602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 5
747. [Umiejętność wroga [9100603] (ulepszenie 1) — nazwa] 대업을 수행하라...!
   źródło: Skills_Enemy.json :: dataList[id=9100603].levelList[level=1].name
   limit: do 50 znaków
   EN: The Great Task Will Be Done…!
   PL: Wypełnijcie wielkie dzieło…!
748. [Umiejętność wroga [9100603] (ulepszenie 1) — opis] [WhenUse] 아군 전체에게 다음 턴에 광신 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Fanatic to all allies next turn
   PL: [WhenUse] Nakłada na wszystkich sojuszników na następną turę: Fanatyzm 1
749. [Umiejętność wroga [9100604] (ulepszenie 1) — nazwa] 죄를... 씻어내노라!
   źródło: Skills_Enemy.json :: dataList[id=9100604].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Cleansed… of Sin!
   PL: Zostańcie… obmyci z grzechu!
750. [Umiejętność wroga [9100604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] N사의 못 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 N Corp’s Nails
   PL: [OnSucceedAttackHead] Nakłada: Gwoździe N Corp. 5
751. [Umiejętność wroga [9100604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5 이상 있으면 흐트러짐 상태로 만듦
   źródło: Skills_Enemy.json :: dataList[id=9100604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 737 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Umiejętność wroga [9100605] (ulepszenie 1) — nazwa] 이단 말살
   źródło: Skills_Enemy.json :: dataList[id=9100605].levelList[level=1].name
   limit: do 40 znaków
   EN: Annihilate Heretics
   PL: Zagłada heretyków
753. [Umiejętność wroga [9100605] (ulepszenie 1) — opis] N사의 못이 있는 대상 공격 시 피해량 +100%
   źródło: Skills_Enemy.json :: dataList[id=9100605].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has N Corp’s Nails, +100% Damage
   PL: Przy ataku na cel z efektem Gwoździe N Corp.: obrażenia +100%
754. [Umiejętność wroga [9100605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 10 부여
   źródło: Skills_Enemy.json :: dataList[id=9100605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 10
755. [Umiejętność wroga [9100605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 5
756. [Umiejętność wroga [9100606] (ulepszenie 1) — nazwa] 어리석도다...!
   źródło: Skills_Enemy.json :: dataList[id=9100606].levelList[level=1].name
   limit: do 40 znaków
   EN: Foolishness…!
   PL: Głupota…!
757. [Umiejętność wroga [9100606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Umiejętność wroga [9004101] (ulepszenie 1) — nazwa] 내려찍기
   źródło: Skills_Enemy.json :: dataList[id=9004101].levelList[level=1].name
   limit: do 40 znaków
   EN: Strike Down
   PL: Rąbnięcie z góry
759. [Umiejętność wroga [9004102] (ulepszenie 1) — nazwa] 사선긋기
   źródło: Skills_Enemy.json :: dataList[id=9004102].levelList[level=1].name
   limit: do 40 znaków
   EN: Line of Death
   PL: Ukośna linia śmierci
760. [Umiejętność wroga [9004201] (ulepszenie 1) — nazwa] 기이
   źródło: Skills_Enemy.json :: dataList[id=9004201].levelList[level=1].name
   limit: do 40 znaków
   EN: Kii
   PL: Kii
761. [Umiejętność wroga [9004201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 3
762. [Umiejętność wroga [9004202] (ulepszenie 1) — nazwa] 기이익
   źródło: Skills_Enemy.json :: dataList[id=9004202].levelList[level=1].name
   limit: do 40 znaków
   EN: Kiih
   PL: Kiiik
763. [Umiejętność wroga [9004202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9004202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +3 Rupture Count
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie (licznik +3)
764. [Umiejętność wroga [9004202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9004202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [Umiejętność wroga [9004203] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy.json :: dataList[id=9004203].levelList[level=1].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [Umiejętność wroga [9004301] (ulepszenie 1) — nazwa] 기이익
   źródło: Skills_Enemy.json :: dataList[id=9004301].levelList[level=1].name
   (powtórzenie elementu 762 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Umiejętność wroga [9004301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [Umiejętność wroga [9004302] (ulepszenie 1) — nazwa] 기이이익
   źródło: Skills_Enemy.json :: dataList[id=9004302].levelList[level=1].name
   limit: do 40 znaków
   EN: Kiieeh
   PL: Kiiiik
769. [Umiejętność wroga [9004302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 3
770. [Umiejętność wroga [9004303] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy.json :: dataList[id=9004303].levelList[level=1].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [Umiejętność wroga [9004401] (ulepszenie 1) — nazwa] 기긱!
   źródło: Skills_Enemy.json :: dataList[id=9004401].levelList[level=1].name
   limit: do 40 znaków
   EN: Kigik!
   PL: Kigik!
772. [Umiejętność wroga [9004401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 3
773. [Umiejętność wroga [9004402] (ulepszenie 1) — nazwa] 기익!
   źródło: Skills_Enemy.json :: dataList[id=9004402].levelList[level=1].name
   limit: do 40 znaków
   EN: Kieek!
   PL: Kiik!
774. [Umiejętność wroga [9004402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 772 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [Umiejętność wroga [9004402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 방어 레벨 2 감소, 출혈 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9004402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Reduce target's Defense Level by 2 and inflict +1 Bleed Count
   PL: [OnSucceedAttackHead] Poziom obrony -2, Krwawienie (licznik +1)
776. [Umiejętność wroga [9004403] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy.json :: dataList[id=9004403].levelList[level=1].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Umiejętność wroga [9004501] (ulepszenie 1) — nazwa] 기긱이긱
   źródło: Skills_Enemy.json :: dataList[id=9004501].levelList[level=1].name
   limit: do 40 znaków
   EN: Kigigiik
   PL: Kigigiik
778. [Umiejętność wroga [9004501] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +1
   źródło: Skills_Enemy.json :: dataList[id=9004501].levelList[level=1].desc
   limit: do 120 znaków
   EN: If user took no damage last turn, Coin Power +1
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +1
779. [Umiejętność wroga [9004501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Drżenie 5
780. [Umiejętność wroga [9004502] (ulepszenie 1) — nazwa] 기긱이긱
   źródło: Skills_Enemy.json :: dataList[id=9004502].levelList[level=1].name
   (powtórzenie elementu 777 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [Umiejętność wroga [9004502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1, 방어 레벨 2 감소
   źródło: Skills_Enemy.json :: dataList[id=9004502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind and reduce target's Defense Level by 2 next turn
   PL: [OnSucceedAttack] W następnej turze: Spętanie 1, poziom obrony -2
782. [Umiejętność wroga [9004503] (ulepszenie 1) — nazwa] 기이긱기
   źródło: Skills_Enemy.json :: dataList[id=9004503].levelList[level=1].name
   limit: do 40 znaków
   EN: Kieegikhik
   PL: Kiigigik
783. [Umiejętność wroga [9004503] (ulepszenie 1) — opis] [WhenUse] 보호 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9004503].levelList[level=1].desc
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
784. [Umiejętność wroga [9004503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9004503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Umiejętność wroga [9004504] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy.json :: dataList[id=9004504].levelList[level=1].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [Umiejętność wroga [9004601] (ulepszenie 1) — nazwa] 근접 촬영 시작
   źródło: Skills_Enemy.json :: dataList[id=9004601].levelList[level=1].name
   limit: do 40 znaków
   EN: Proximity Shooting
   PL: Rozpoczęcie zdjęć z bliska
787. [Umiejętność wroga [9004602] (ulepszenie 1) — nazwa] 후퇴 후퇴
   źródło: Skills_Enemy.json :: dataList[id=9004602].levelList[level=1].name
   limit: do 40 znaków
   EN: Retreat; Retreat;
   PL: Odwrót; odwrót;
788. [Umiejętność wroga [9004603] (ulepszenie 1) — nazwa] 근접 촬영 시작
   źródło: Skills_Enemy.json :: dataList[id=9004603].levelList[level=1].name
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [Umiejętność wroga [9004604] (ulepszenie 1) — nazwa] 후퇴 후퇴
   źródło: Skills_Enemy.json :: dataList[id=9004604].levelList[level=1].name
   (powtórzenie elementu 787 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [9004605] (ulepszenie 1) — nazwa] 섬광 섬광
   źródło: Skills_Enemy.json :: dataList[id=9004605].levelList[level=1].name
   limit: do 40 znaków
   EN: Flash; Flash;
   PL: Błysk; błysk;
791. [Umiejętność wroga [9004605] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 -10
   źródło: Skills_Enemy.json :: dataList[id=9004605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target loses 10 SP
   PL: [WhenUse] Poczytalność celu -10
792. [Umiejętność wroga [9004606] (ulepszenie 1) — nazwa] 약점을 찾습니다.
   źródło: Skills_Enemy.json :: dataList[id=9004606].levelList[level=1].name
   limit: do 40 znaków
   EN: Scanning for weakness.
   PL: Szukam słabego punktu.
793. [Umiejętność wroga [9004606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9004606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 1
794. [Umiejętność wroga [9004607] (ulepszenie 1) — nazwa] 움직임을 저지합니다.
   źródło: Skills_Enemy.json :: dataList[id=9004607].levelList[level=1].name
   limit: do 40 znaków
   EN: Impeding movement.
   PL: Blokuję ruchy.
795. [Umiejętność wroga [9004607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9004607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [Umiejętność wroga [9004701] (ulepszenie 1) — nazwa] 썰어냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9004701].levelList[level=1].name
   limit: do 40 znaków
   EN: Cutting up.
   PL: Kroję.
797. [Umiejętność wroga [9004701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9004701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3)
798. [Umiejętność wroga [9004702] (ulepszenie 1) — nazwa] 깎아냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9004702].levelList[level=1].name
   limit: do 40 znaków
   EN: Carving out.
   PL: Strugam.
799. [Umiejętność wroga [9004702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9004702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Fragile next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność 1
800. [Umiejętność wroga [9004702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 방어 레벨 감소 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Defense Level Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Poziomu Obrony 5
801. [Umiejętność wroga [9004801] (ulepszenie 1) — nazwa] 장전...발사
   źródło: Skills_Enemy.json :: dataList[id=9004801].levelList[level=1].name
   limit: do 40 znaków
   EN: Load... And Fire
   PL: Ładowanie… Ognia
802. [Umiejętność wroga [9004801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 3
803. [Umiejętność wroga [9004802] (ulepszenie 1) — nazwa] 찍어누릅니다.
   źródło: Skills_Enemy.json :: dataList[id=9004802].levelList[level=1].name
   limit: do 40 znaków
   EN: Pressing down.
   PL: Przygniatam.
804. [Umiejętność wroga [9004802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9004802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
805. [Umiejętność wroga [9004802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9004802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 679 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [Umiejętność wroga [9004901] (ulepszenie 1) — nazwa] 썰어냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9004901].levelList[level=1].name
   (powtórzenie elementu 796 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Umiejętność wroga [9004901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9004901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +5)
808. [Umiejętność wroga [9004901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Umiejętność wroga [9004902] (ulepszenie 1) — nazwa] 깎아냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9004902].levelList[level=1].name
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Umiejętność wroga [9004902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 방어 레벨 감소 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Defense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Obrony 5
811. [Umiejętność wroga [9004902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9004902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Fragile next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność 2
812. [Umiejętność wroga [9004903] (ulepszenie 1) — nazwa] 톱니...찍어내립니다.
   źródło: Skills_Enemy.json :: dataList[id=9004903].levelList[level=1].name
   limit: do 40 znaków
   EN: Sawblade... Slamming down.
   PL: Piła… Opuszczam.
813. [Umiejętność wroga [9004903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9004903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Umiejętność wroga [9004903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 5
815. [Umiejętność wroga [9004903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Umiejętność wroga [9004904] (ulepszenie 1) — nazwa] 방어 모드 진입
   źródło: Skills_Enemy.json :: dataList[id=9004904].levelList[level=1].name
   limit: do 40 znaków
   EN: Enter Defensive Mode
   PL: Tryb obronny
817. [Umiejętność wroga [9004904] (ulepszenie 1) — opis] [WhenUse] 보호 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9004904].levelList[level=1].desc
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
818. [Umiejętność wroga [9005001] (ulepszenie 1) — nazwa] 장전… 발사
   źródło: Skills_Enemy.json :: dataList[id=9005001].levelList[level=1].name
   limit: do 40 znaków
   EN: Load... And Fire
   PL: Ładowanie… Ognia
819. [Umiejętność wroga [9005001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9005001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 5
820. [Umiejętność wroga [9005001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9005001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +2 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada: Drżenie (licznik +2)
821. [Umiejętność wroga [9005002] (ulepszenie 1) — nazwa] 찍어누릅니다.
   źródło: Skills_Enemy.json :: dataList[id=9005002].levelList[level=1].name
   (powtórzenie elementu 803 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Umiejętność wroga [9005002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 레벨 감소 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Offense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Ataku 3
823. [Umiejętność wroga [9005003] (ulepszenie 1) — nazwa] 흔들림 주의 주의
   źródło: Skills_Enemy.json :: dataList[id=9005003].levelList[level=1].name
   limit: do 40 znaków
   EN: CAUTION, CAUTION: Unsteady
   PL: UWAGA, UWAGA: Chwiejność
824. [Umiejętność wroga [9005003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 레벨 감소 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9005003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Offense Level Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Poziomu Ataku 5
825. [Umiejętność wroga [9005003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Umiejętność wroga [9005004] (ulepszenie 1) — nazwa] 방어 모드 진입
   źródło: Skills_Enemy.json :: dataList[id=9005004].levelList[level=1].name
   (powtórzenie elementu 816 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Umiejętność wroga [9005004] (ulepszenie 1) — opis] [WhenUse] 보호 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9005004].levelList[level=1].desc
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
828. [Umiejętność wroga [9100701] (ulepszenie 1) — nazwa] 상처냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9100701].levelList[level=1].name
   limit: do 40 znaków
   EN: Wounding.
   PL: Ranię.
829. [Umiejętność wroga [9100701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 5
830. [Umiejętność wroga [9100701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9100701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +5 Rupture Count
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie (licznik +5)
831. [Umiejętność wroga [9100702] (ulepszenie 1) — nazwa] 상처 발견 발견
   źródło: Skills_Enemy.json :: dataList[id=9100702].levelList[level=1].name
   limit: do 40 znaków
   EN: SPOTTED, SPOTTED: Injury
   PL: WYKRYTO, WYKRYTO: Rana
832. [Umiejętność wroga [9100702] (ulepszenie 1) — opis] 파열이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100702].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes enemies with Rupture
   PL: Atakuje najpierw cel z Rozerwaniem
833. [Umiejętność wroga [9100702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수만큼 추가 고정 피해
   źródło: Skills_Enemy.json :: dataList[id=9100702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal fixed damage equal to target's Rupture Count
   PL: [OnSucceedAttack] Dodatkowe stałe obrażenia równe licznikowi Rozerwania
834. [Umiejętność wroga [9100703] (ulepszenie 1) — nazwa] 흔들림 증폭
   źródło: Skills_Enemy.json :: dataList[id=9100703].levelList[level=1].name
   limit: do 40 znaków
   EN: Amplify Vibration
   PL: Wzmocnienie drgań
835. [Umiejętność wroga [9100703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 819 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Umiejętność wroga [9100703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9100703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +3 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada: Drżenie (licznik +3)
837. [Umiejętność wroga [9100704] (ulepszenie 1) — nazwa] 무너뜨립니다.
   źródło: Skills_Enemy.json :: dataList[id=9100704].levelList[level=1].name
   limit: do 40 znaków
   EN: Breaking down.
   PL: Burzę.
838. [Umiejętność wroga [9100704] (ulepszenie 1) — opis] 진동이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100704].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes enemies with Tremor
   PL: Atakuje najpierw cel z Drżeniem
839. [Umiejętność wroga [9100704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9100704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Umiejętność wroga [9100704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 마비 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 5
841. [Umiejętność wroga [9100705] (ulepszenie 1) — nazwa] 흔들립니다. 주의 주의
   źródło: Skills_Enemy.json :: dataList[id=9100705].levelList[level=1].name
   limit: do 40 znaków
   EN: WARNING, WARNING: Shaking
   PL: Chwieje się. UWAGA, UWAGA
842. [Umiejętność wroga [9100705] (ulepszenie 1) — opis] 진동이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100705].levelList[level=1].desc
   (powtórzenie elementu 838 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [9100705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 10 부여
   źródło: Skills_Enemy.json :: dataList[id=9100705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 10
844. [Umiejętność wroga [9100706] (ulepszenie 1) — nazwa] 헛점 확인
   źródło: Skills_Enemy.json :: dataList[id=9100706].levelList[level=1].name
   limit: do 40 znaków
   EN: Vulnerability Detected
   PL: Wykryto lukę
845. [Umiejętność wroga [9100706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량 -50%.\n대상을 흐트러짐 상태로 만듦.
   źródło: Skills_Enemy.json :: dataList[id=9100706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Damage -50%\nStagger target
   PL: [OnSucceedAttack] Obrażenia -50%.\nWprowadza cel w stan przełamania.
846. [Umiejętność wroga [9100707] (ulepszenie 1) — nazwa] 방어 모드 진입
   źródło: Skills_Enemy.json :: dataList[id=9100707].levelList[level=1].name
   (powtórzenie elementu 816 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Umiejętność wroga [9100707] (ulepszenie 1) — opis] [StartBattle] 보호 3 얻음
   źródło: Skills_Enemy.json :: dataList[id=9100707].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 3 Protection
   PL: [StartBattle] Zyskuje: Ochrona 3
848. [Umiejętność wroga [9100708] (ulepszenie 1) — nazwa] 되돌려드립니다.
   źródło: Skills_Enemy.json :: dataList[id=9100708].levelList[level=1].name
   limit: do 40 znaków
   EN: Let me return the favor.
   PL: Pozwól, że się odwdzięczę.
849. [Umiejętność wroga [9100708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이전 턴에 맞은 코인 수만큼 진동 부여.
   źródło: Skills_Enemy.json :: dataList[id=9100708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Tremor by the number of Coins that hit last turn
   PL: [OnSucceedAttack] Nakłada Drżenie równe liczbie monet, którymi trafiono w poprzedniej turze.
850. [Umiejętność wroga [9100708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9100708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność wroga [9005101] (ulepszenie 1) — nazwa] 어지러울거다
   źródło: Skills_Enemy.json :: dataList[id=9005101].levelList[level=1].name
   limit: do 40 znaków
   EN: This'll Throw You Off
   PL: Zakręci ci się w głowie
852. [Umiejętność wroga [9005101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9005101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +3)
853. [Umiejętność wroga [9005102] (ulepszenie 1) — nazwa] 진동 가속
   źródło: Skills_Enemy.json :: dataList[id=9005102].levelList[level=1].name
   limit: do 40 znaków
   EN: Vibration Acceleration
   PL: Przyspieszenie drgań
854. [Umiejętność wroga [9005102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 횟수 증가
   źródło: Skills_Enemy.json :: dataList[id=9005102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Double target’s Tremor Count
   PL: [OnSucceedAttack] Zwiększa licznik Drżenia o wartość równą licznikowi Drżenia celu
855. [Umiejętność wroga [9005103] (ulepszenie 1) — nazwa] 마무리다!
   źródło: Skills_Enemy.json :: dataList[id=9005103].levelList[level=1].name
   limit: do 40 znaków
   EN: This is It!
   PL: Na koniec!
856. [Umiejętność wroga [9005103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [Umiejętność wroga [9005103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [Umiejętność wroga [9005104] (ulepszenie 1) — nazwa] 시동 걸기
   źródło: Skills_Enemy.json :: dataList[id=9005104].levelList[level=1].name
   limit: do 40 znaków
   EN: Rev Up
   PL: Odpalenie silnika
859. [Umiejętność wroga [9005104] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 진동 동화 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9005104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Tremor Sync next turn
   PL: [WhenUse] Zyskuje na następną turę: Asymilacja Drżenia 1
860. [Umiejętność wroga [9005201] (ulepszenie 1) — nazwa] 이거나 먹어라!
   źródło: Skills_Enemy.json :: dataList[id=9005201].levelList[level=1].name
   limit: do 40 znaków
   EN: Eat This!
   PL: Masz, żryj!
861. [Umiejętność wroga [9005201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 2
862. [Umiejętność wroga [9005202] (ulepszenie 1) — nazwa] 진동 증폭
   źródło: Skills_Enemy.json :: dataList[id=9005202].levelList[level=1].name
   limit: do 40 znaków
   EN: Vibration Amplification
   PL: Wzmocnienie drgań
863. [Umiejętność wroga [9005202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9005202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] Nakłada Drżenie równe Drżeniu celu
864. [Umiejętność wroga [9005203] (ulepszenie 1) — nazwa] 끝이다!
   źródło: Skills_Enemy.json :: dataList[id=9005203].levelList[level=1].name
   limit: do 40 znaków
   EN: It's Over!
   PL: Koniec!
865. [Umiejętność wroga [9005203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Drżenie 2
866. [Umiejętność wroga [9005203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
867. [Umiejętność wroga [9005203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
868. [Umiejętność wroga [9005204] (ulepszenie 1) — nazwa] 시동 걸기
   źródło: Skills_Enemy.json :: dataList[id=9005204].levelList[level=1].name
   (powtórzenie elementu 858 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [Umiejętność wroga [9005204] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 진동 동화 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9005204].levelList[level=1].desc
   (powtórzenie elementu 859 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Umiejętność wroga [9005301] (ulepszenie 1) — nazwa] 마찰 가속
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].name
   limit: do 40 znaków
   EN: Friction Escalation
   PL: Przyspieszenie tarcia
871. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 1
872. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 1
873. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
875. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 871 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Umiejętność wroga [9005301] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Umiejętność wroga [9005302] (ulepszenie 1) — nazwa] 갈아내주마!
   źródło: Skills_Enemy.json :: dataList[id=9005302].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Grind You Up!
   PL: Zmielę cię!
878. [Umiejętność wroga [9005302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [9005302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
880. [Umiejętność wroga [9005303] (ulepszenie 1) — nazwa] 진동진동
   źródło: Skills_Enemy.json :: dataList[id=9005303].levelList[level=1].name
   limit: do 40 znaków
   EN: Quaker Shaker
   PL: Trzęsiu-drżu
881. [Umiejętność wroga [9005303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 코인 1, 2가 앞면이라면, 대상의 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9005303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If Coins 1 & 2 land Heads, inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] Jeśli monety 1 i 2 wypadły orłem, nakłada Drżenie równe Drżeniu celu
882. [Umiejętność wroga [9005303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 코인 1, 2가 앞면이라면, 스킬의 코인 앞면 수만큼 파열 부여
   źródło: Skills_Enemy.json :: dataList[id=9005303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If Coins 1 & 2 land Heads, inflict Tremor by the number of Heads this skill lands
   PL: [OnSucceedAttack] Jeśli monety 1 i 2 wypadły orłem, nakłada Rozerwanie równe liczbie orłów umiejętności
883. [Umiejętność wroga [9005304] (ulepszenie 1) — nazwa] 시동 걸기
   źródło: Skills_Enemy.json :: dataList[id=9005304].levelList[level=1].name
   (powtórzenie elementu 858 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [9005304] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 진동 동화 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9005304].levelList[level=1].desc
   (powtórzenie elementu 859 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
885. [Umiejętność wroga [9100801] (ulepszenie 1) — nazwa] 물러나세요!
   źródło: Skills_Enemy.json :: dataList[id=9100801].levelList[level=1].name
   limit: do 40 znaków
   EN: Stand Back!
   PL: Proszę się odsunąć!
886. [Umiejętność wroga [9100801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [9100802] (ulepszenie 1) — nazwa] 조금 울릴겁니다!
   źródło: Skills_Enemy.json :: dataList[id=9100802].levelList[level=1].name
   limit: do 40 znaków
   EN: This'll be Wobbly!
   PL: Trochę zadudni!
888. [Umiejętność wroga [9100802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Umiejętność wroga [9100802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 대상이 가지고 있는 진동만큼 마비 부여
   źródło: Skills_Enemy.json :: dataList[id=9100802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict Paralyze by target's Tremor next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę Paraliż równy Drżeniu celu
890. [Umiejętność wroga [9100803] (ulepszenie 1) — nazwa] 강력 증폭
   źródło: Skills_Enemy.json :: dataList[id=9100803].levelList[level=1].name
   limit: do 40 znaków
   EN: Turbo Amp
   PL: Silne wzmocnienie
891. [Umiejętność wroga [9100803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9100803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] Nakłada Drżenie równe Drżeniu celu
892. [Umiejętność wroga [9100804] (ulepszenie 1) — nazwa] 진동 변환
   źródło: Skills_Enemy.json :: dataList[id=9100804].levelList[level=1].name
   limit: do 40 znaków
   EN: Trembling Conversion
   PL: Przemiana drgań
893. [Umiejętność wroga [9100804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
894. [Umiejętność wroga [9100804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9100804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 891 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
895. [Umiejętność wroga [9100804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 대상이 가지고 있는 진동만큼 마비 부여
   źródło: Skills_Enemy.json :: dataList[id=9100804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 889 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Umiejętność wroga [9100805] (ulepszenie 1) — nazwa] 진동 압착
   źródło: Skills_Enemy.json :: dataList[id=9100805].levelList[level=1].name
   limit: do 40 znaków
   EN: Vibration Compression
   PL: Ściśnięcie drgań
897. [Umiejętność wroga [9100805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Umiejętność wroga [9100805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 865 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
899. [Umiejętność wroga [9100805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9100805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Umiejętność wroga [9100806] (ulepszenie 1) — nazwa] 한탕 해보죠
   źródło: Skills_Enemy.json :: dataList[id=9100806].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Sweep the Stakes
   PL: Zagrajmy o całą pulę
901. [Umiejętność wroga [9100806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 10만큼 흐트러짐 손상
   źródło: Skills_Enemy.json :: dataList[id=9100806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
902. [Umiejętność wroga [9100806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 20만큼 흐트러짐 손상
   źródło: Skills_Enemy.json :: dataList[id=9100806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 20
   PL: [OnSucceedAttackHead] Zadaje 20 pkt obrażeń przełamania
903. [Umiejętność wroga [9100807] (ulepszenie 1) — nazwa] 마지막 예열
   źródło: Skills_Enemy.json :: dataList[id=9100807].levelList[level=1].name
   limit: do 40 znaków
   EN: Final Warmup
   PL: Ostatnia rozgrzewka
904. [Umiejętność wroga [9100807] (ulepszenie 1) — opis] [StartBattle] 보호 4 얻음.\n정신력 15 회복
   źródło: Skills_Enemy.json :: dataList[id=9100807].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 4 Protection\nHeal 15 SP
   PL: [StartBattle] Zyskuje: Ochrona 4.\nOdzyskuje 15 pkt Poczytalności
905. [Umiejętność wroga [9005401] (ulepszenie 1) — nazwa] 침입자 저지
   źródło: Skills_Enemy.json :: dataList[id=9005401].levelList[level=1].name
   limit: do 40 znaków
   EN: Stop the Intruder
   PL: Zatrzymać intruza
906. [Umiejętność wroga [9005401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9005401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 797 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
907. [Umiejętność wroga [9005402] (ulepszenie 1) — nazwa] 출입 금지
   źródło: Skills_Enemy.json :: dataList[id=9005402].levelList[level=1].name
   limit: do 40 znaków
   EN: No Entry
   PL: Wstęp wzbroniony
908. [Umiejętność wroga [9005402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 2
909. [Umiejętność wroga [9005403] (ulepszenie 1) — nazwa] 출입 차단
   źródło: Skills_Enemy.json :: dataList[id=9005403].levelList[level=1].name
   limit: do 40 znaków
   EN: Forbid Entry
   PL: Odcięcie wejścia
910. [Umiejętność wroga [9005403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Umiejętność wroga [9005404] (ulepszenie 1) — nazwa] 엄폐 엄폐!
   źródło: Skills_Enemy.json :: dataList[id=9005404].levelList[level=1].name
   limit: do 40 znaków
   EN: Cover, Cover!
   PL: Kryć się, kryć!
912. [Umiejętność wroga [9005404] (ulepszenie 1) — opis] [StartBattle] 전체 체력 5%만큼 체력 회복
   źródło: Skills_Enemy.json :: dataList[id=9005404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Heal 5% of Max HP
   PL: [StartBattle] Odzyskuje HP równe 5% maks. HP
913. [Umiejętność wroga [9005501] (ulepszenie 1) — nazwa] 일시 정지! 정지!
   źródło: Skills_Enemy.json :: dataList[id=9005501].levelList[level=1].name
   limit: do 40 znaków
   EN: Pause! Halt!
   PL: Stać! Stój!
914. [Umiejętność wroga [9005501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [9005502] (ulepszenie 1) — nazwa] 멈추십시오!
   źródło: Skills_Enemy.json :: dataList[id=9005502].levelList[level=1].name
   limit: do 40 znaków
   EN: Stop There, Please!
   PL: Proszę się zatrzymać!
916. [Umiejętność wroga [9005502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Umiejętność wroga [9005502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Drżenie 3
918. [Umiejętność wroga [9005503] (ulepszenie 1) — nazwa] 구속합니다!
   źródło: Skills_Enemy.json :: dataList[id=9005503].levelList[level=1].name
   limit: do 40 znaków
   EN: Arresting!
   PL: Zatrzymuję!
919. [Umiejętność wroga [9005503] (ulepszenie 1) — opis] 진동이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9005503].levelList[level=1].desc
   (powtórzenie elementu 838 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Umiejętność wroga [9005503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Umiejętność wroga [9005504] (ulepszenie 1) — nazwa] 엄폐합니다!
   źródło: Skills_Enemy.json :: dataList[id=9005504].levelList[level=1].name
   limit: do 40 znaków
   EN: Taking Cover!
   PL: Kryję się!
922. [Umiejętność wroga [9005504] (ulepszenie 1) — opis] [StartBattle] 전체 체력 5%만큼 체력 회복
   źródło: Skills_Enemy.json :: dataList[id=9005504].levelList[level=1].desc
   (powtórzenie elementu 912 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
923. [Umiejętność wroga [9005601] (ulepszenie 1) — nazwa] HP 앰플 투약합니다.
   źródło: Skills_Enemy.json :: dataList[id=9005601].levelList[level=1].name
   limit: do 40 znaków
   EN: Administering HP Ampule
   PL: Podaję ampułkę HP.
924. [Umiejętność wroga [9005601] (ulepszenie 1) — opis] [CantDuel][WhenUse] 아군을 타겟으로 지정\n피해량만큼 체력 회복.\n피해량은 0이 됨.
   źródło: Skills_Enemy.json :: dataList[id=9005601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel][WhenUse] Targets allies\nHeal by damage number\nDeals no damage
   PL: [CantDuel][WhenUse] Obiera za cel sojusznika\nLeczy HP o wartość obrażeń.\nObrażenia wynoszą 0.
925. [Umiejętność wroga [9005602] (ulepszenie 1) — nazwa] 방어 앰플 투약합니다.
   źródło: Skills_Enemy.json :: dataList[id=9005602].levelList[level=1].name
   limit: do 50 znaków
   EN: Administering Resister Ampule
   PL: Podaję ampułkę ochronną.
926. [Umiejętność wroga [9005602] (ulepszenie 1) — opis] [CantDuel][WhenUse] 아군을 타겟으로 지정\n무작위 속성 보호를 1 부여.\n피해량은 0이 됨.
   źródło: Skills_Enemy.json :: dataList[id=9005602].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel][WhenUse] Targets allies\nGive 1 Protection against a random affinity\nDeals no damage
   PL: [CantDuel][WhenUse] Obiera za cel sojusznika\nNakłada 1 punkt ochrony przed losowym typem.\nObrażenia wynoszą 0.
927. [Umiejętność wroga [9005603] (ulepszenie 1) — nazwa] 붕괴 앰플 발사 발사
   źródło: Skills_Enemy.json :: dataList[id=9005603].levelList[level=1].name
   limit: do 40 znaków
   EN: Firing Decay Ampule
   PL: Wystrzał Ampułki Rozpadu, wystrzał
928. [Umiejętność wroga [9005603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 붕괴 앰플 1 부여.\n다음 턴에 마비 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Decay Ampule\nInflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada: Ampułki Rozpadu 1.\nNakłada na następną turę: Paraliż 1
929. [Umiejętność wroga [9005604] (ulepszenie 1) — nazwa] 회피 기동합니다.
   źródło: Skills_Enemy.json :: dataList[id=9005604].levelList[level=1].name
   limit: do 40 znaków
   EN: Initiating evasive maneuver.
   PL: Manewr unikowy.
930. [Umiejętność wroga [9005701] (ulepszenie 1) — nazwa] 붕괴 앰플 긴급 발사
   źródło: Skills_Enemy.json :: dataList[id=9005701].levelList[level=1].name
   limit: do 40 znaków
   EN: Discharging Decay Ampule
   PL: Awaryjny wystrzał Ampułki Rozpadu
931. [Umiejętność wroga [9005701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 2
932. [Umiejętność wroga [9005701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 붕괴 앰플 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Decay Ampule
   PL: [OnSucceedAttackHead] Nakłada: Ampułki Rozpadu 2
933. [Umiejętność wroga [9005702] (ulepszenie 1) — nazwa] 약점 약점을 드러냅니다.
   źródło: Skills_Enemy.json :: dataList[id=9005702].levelList[level=1].name
   limit: do 40 znaków
   EN: Exposing weakness.
   PL: Słaby punkt, odsłaniam słaby punkt.
934. [Umiejętność wroga [9005702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 793 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Umiejętność wroga [9005702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Umiejętność wroga [9005702] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttackHead] 붕괴 앰플 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005702].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Decay Ampule
   PL: [OnSucceedAttackHead] Nakłada: Ampułki Rozpadu 3
937. [Umiejętność wroga [9005703] (ulepszenie 1) — nazwa] 더 맞서 싸우십시오.
   źródło: Skills_Enemy.json :: dataList[id=9005703].levelList[level=1].name
   limit: do 40 znaków
   EN: Continue engaging.
   PL: Proszę walczyć dalej.
938. [Umiejętność wroga [9005703] (ulepszenie 1) — opis] [CantDuel] 아군을 타겟으로 지정
   źródło: Skills_Enemy.json :: dataList[id=9005703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel] Targets allies
   PL: [CantDuel] Bierze na cel sojuszników
939. [Umiejętność wroga [9005703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 피해량 증가 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Give 2 Damage Up next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Wzrost Obrażeń 2
940. [Umiejętność wroga [9005704] (ulepszenie 1) — nazwa] 몸을 아끼지 마십시오.
   źródło: Skills_Enemy.json :: dataList[id=9005704].levelList[level=1].name
   limit: do 50 znaków
   EN: Do not reserve your strength.
   PL: Proszę się nie oszczędzać.
941. [Umiejętność wroga [9005704] (ulepszenie 1) — opis] [CantDuel] 아군을 타겟으로 지정
   źródło: Skills_Enemy.json :: dataList[id=9005704].levelList[level=1].desc
   (powtórzenie elementu 938 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Umiejętność wroga [9005704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Give 2 Attack Power Up next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Wzrost Mocy Ataku 2
943. [Umiejętność wroga [9005704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 700 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Umiejętność wroga [9005705] (ulepszenie 1) — nazwa] 물러납니다.
   źródło: Skills_Enemy.json :: dataList[id=9005705].levelList[level=1].name
   limit: do 40 znaków
   EN: Retreating.
   PL: Wycofuję się.
945. [Umiejętność wroga [9005901] (ulepszenie 1) — nazwa] 상처 저주
   źródło: Skills_Enemy.json :: dataList[id=9005901].levelList[level=1].name
   limit: do 40 znaków
   EN: Harming Curse
   PL: Klątwa ranienia
946. [Umiejętność wroga [9005901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9005901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 797 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [Umiejętność wroga [9005902] (ulepszenie 1) — nazwa] 늘어나는 저주
   źródło: Skills_Enemy.json :: dataList[id=9005902].levelList[level=1].name
   limit: do 40 znaków
   EN: Proliferating Curse
   PL: Mnożąca się klątwa
948. [Umiejętność wroga [9005902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9005902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +2)
949. [Umiejętność wroga [9005902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9005902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Umiejętność wroga [9005903] (ulepszenie 1) — nazwa] 벌어진 상처
   źródło: Skills_Enemy.json :: dataList[id=9005903].levelList[level=1].name
   limit: do 40 znaków
   EN: Opened Wound
   PL: Rozwarta rana
951. [Umiejętność wroga [9005903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Umiejętność wroga [9005904] (ulepszenie 1) — nazwa] 방어 부적
   źródło: Skills_Enemy.json :: dataList[id=9005904].levelList[level=1].name
   limit: do 40 znaków
   EN: Defensive Talisman
   PL: Talizman obronny
953. [Umiejętność wroga [9005801] (ulepszenie 1) — nazwa] 제압 액체
   źródło: Skills_Enemy.json :: dataList[id=9005801].levelList[level=1].name
   limit: do 40 znaków
   EN: Suppressing Fluid
   PL: Płyn obezwładniający
954. [Umiejętność wroga [9005801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 1
955. [Umiejętność wroga [9005802] (ulepszenie 1) — nazwa] 폭발하는 액체
   źródło: Skills_Enemy.json :: dataList[id=9005802].levelList[level=1].name
   limit: do 40 znaków
   EN: Explosive Fluid
   PL: Wybuchowy płyn
956. [Umiejętność wroga [9005802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9005802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Umiejętność wroga [9005803] (ulepszenie 1) — nazwa] 흔들리는 액체
   źródło: Skills_Enemy.json :: dataList[id=9005803].levelList[level=1].name
   limit: do 40 znaków
   EN: Wobbling Fluid
   PL: Chlupoczący płyn
958. [Umiejętność wroga [9005803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 802 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Umiejętność wroga [9005803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9005803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +1)
960. [Umiejętność wroga [9005804] (ulepszenie 1) — nazwa] 액체막이
   źródło: Skills_Enemy.json :: dataList[id=9005804].levelList[level=1].name
   limit: do 40 znaków
   EN: Fluid Guard
   PL: Płynna osłona
961. [Umiejętność wroga [9006101] (ulepszenie 1) — nazwa] 상처 저주
   źródło: Skills_Enemy.json :: dataList[id=9006101].levelList[level=1].name
   (powtórzenie elementu 945 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Umiejętność wroga [9006101] (ulepszenie 1) — opis] [WhenUse] 얽혀온 저주 부적 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9006101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Entangled Curse Talisman
   PL: [WhenUse] Zyskuje: Wplątany Talizman Klątwy 1
963. [Umiejętność wroga [9006101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9006101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 797 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Umiejętność wroga [9006102] (ulepszenie 1) — nazwa] 늘어나는 저주
   źródło: Skills_Enemy.json :: dataList[id=9006102].levelList[level=1].name
   (powtórzenie elementu 947 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Umiejętność wroga [9006102] (ulepszenie 1) — opis] [WhenUse] 얽혀온 저주 부적 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9006102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 2 Entangled Curse Talisman
   PL: [WhenUse] Zyskuje: Wplątany Talizman Klątwy 2
966. [Umiejętność wroga [9006102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9006102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [Umiejętność wroga [9006102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9006102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Umiejętność wroga [9006103] (ulepszenie 1) — nazwa] 속박 저주
   źródło: Skills_Enemy.json :: dataList[id=9006103].levelList[level=1].name
   limit: do 40 znaków
   EN: Restraining Curse
   PL: Klątwa pętania
969. [Umiejętność wroga [9006103] (ulepszenie 1) — opis] [WhenUse] 얽혀온 저주 부적 2 얻음
   źródło: Skills_Enemy.json :: dataList[id=9006103].levelList[level=1].desc
   (powtórzenie elementu 965 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [9006103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9006103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 2
971. [Umiejętność wroga [9006104] (ulepszenie 1) — nazwa] 부각된 상처
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].name
   limit: do 40 znaków
   EN: Pronounced Wound
   PL: Uwydatniona rana
972. [Umiejętność wroga [9006104] (ulepszenie 1) — opis] [EndBattle] 얽혀온 저주 부적 전부 소멸
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] Remove all Entangled Curse Talisman
   PL: [EndBattle] Cały Wplątany Talizman Klątwy znika
973. [Umiejętność wroga [9006104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Umiejętność wroga [9006104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Umiejętność wroga [9006104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
976. [Umiejętność wroga [9006104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9006104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 814 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Umiejętność wroga [9006105] (ulepszenie 1) — nazwa] 방어 부적
   źródło: Skills_Enemy.json :: dataList[id=9006105].levelList[level=1].name
   (powtórzenie elementu 952 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Umiejętność wroga [9006001] (ulepszenie 1) — nazwa] 제압 액체
   źródło: Skills_Enemy.json :: dataList[id=9006001].levelList[level=1].name
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Umiejętność wroga [9006001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9006001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 975 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Umiejętność wroga [9006002] (ulepszenie 1) — nazwa] 폭발하는 액체
   źródło: Skills_Enemy.json :: dataList[id=9006002].levelList[level=1].name
   (powtórzenie elementu 955 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Umiejętność wroga [9006002] (ulepszenie 1) — opis] [WhenUse] 고양 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9006002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Morale Boost
   PL: [WhenUse] Zyskuje: Podniesienie Morale 1
982. [Umiejętność wroga [9006002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9006002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Umiejętność wroga [9006003] (ulepszenie 1) — nazwa] 흔들리는 액체
   źródło: Skills_Enemy.json :: dataList[id=9006003].levelList[level=1].name
   (powtórzenie elementu 957 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Umiejętność wroga [9006003] (ulepszenie 1) — opis] [WhenUse] 고양 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9006003].levelList[level=1].desc
   (powtórzenie elementu 981 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Umiejętność wroga [9006003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Enemy.json :: dataList[id=9006003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 4
986. [Umiejętność wroga [9006003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9006003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Umiejętność wroga [9006004] (ulepszenie 1) — nazwa] 액체막이
   źródło: Skills_Enemy.json :: dataList[id=9006004].levelList[level=1].name
   (powtórzenie elementu 960 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
988. [Umiejętność wroga [9006004] (ulepszenie 1) — opis] [WhenUse] 전체 체력의 5%만큼 체력 회복.\n다음 턴에 취약 2 얻음.\n[EndBattle] 취기 전부 소멸
   źródło: Skills_Enemy.json :: dataList[id=9006004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] Heal 5% of Max HP\nGain 2 Fragile next turn\n[EndBattle] Remove all Tipsy
   PL: [WhenUse] Odzyskuje HP równe 5% maks. HP.\nZyskuje na następną turę: Podatność 2.\n[EndBattle] Całe Upojenie znika
989. [Umiejętność wroga [9100901] (ulepszenie 1) — nazwa] 속박하는 저주
   źródło: Skills_Enemy.json :: dataList[id=9100901].levelList[level=1].name
   limit: do 40 znaków
   EN: Restraining Curse
   PL: Pętająca klątwa
990. [Umiejętność wroga [9100901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 975 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [9100902] (ulepszenie 1) — nazwa] 타격 저주
   źródło: Skills_Enemy.json :: dataList[id=9100902].levelList[level=1].name
   limit: do 40 znaków
   EN: Blunt Curse
   PL: Klątwa obuchowa
992. [Umiejętność wroga [9100902] (ulepszenie 1) — opis] [WhenUse] 다시 붙여진 저주 부적 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9100902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 1 Reattached Curse Talisman
   PL: [WhenUse] Nakłada: Ponownie Przyklejony Talizman Klątwy 1
993. [Umiejętność wroga [9100902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 타격 취약 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9100902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Blunt Fragility
   PL: [OnSucceedAttack] Nakłada: Podatność na Uderzenie 3
994. [Umiejętność wroga [9100903] (ulepszenie 1) — nazwa] 증식하는 부적
   źródło: Skills_Enemy.json :: dataList[id=9100903].levelList[level=1].name
   limit: do 40 znaków
   EN: Multiplying Talismans
   PL: Mnożące się talizmany
995. [Umiejętność wroga [9100903] (ulepszenie 1) — opis] 파열이 가장 많은 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100903].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the enemy with the most Rupture
   PL: Atakuje najpierw cel z największym Rozerwaniem
996. [Umiejętność wroga [9100903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다시 붙여진 저주 부적만큼 파열 부여
   źródło: Skills_Enemy.json :: dataList[id=9100903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Rupture by the amount of Reattached Curse Talisman on target
   PL: [OnSucceedAttack] Nakłada Rozerwanie o wartości efektu Ponownie Przyklejony Talizman Klątwy
997. [Umiejętność wroga [9100904] (ulepszenie 1) — nazwa] 마비되는 저주
   źródło: Skills_Enemy.json :: dataList[id=9100904].levelList[level=1].name
   limit: do 40 znaków
   EN: Paralyzing Curse
   PL: Paraliżująca klątwa
998. [Umiejętność wroga [9100904] (ulepszenie 1) — opis] [EndBattle] 대상의 다시 붙여진 저주 부적 전부 소멸
   źródło: Skills_Enemy.json :: dataList[id=9100904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] Remove all Reattached Curse Talisman from target
   PL: [EndBattle] Cały Ponownie Przyklejony Talizman Klątwy celu znika
999. [Umiejętność wroga [9100904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9100904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Umiejętność wroga [9100904] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다시 붙여진 저주 부적만큼 마비 부여
   źródło: Skills_Enemy.json :: dataList[id=9100904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Paralyze by the amount of Reattached Curse Talisman on target
   PL: [OnSucceedAttack] Nakłada Paraliż o wartości efektu Ponownie Przyklejony Talizman Klątwy
1001. [Umiejętność wroga [9100905] (ulepszenie 1) — nazwa] 옭아매는 저주 부적
   źródło: Skills_Enemy.json :: dataList[id=9100905].levelList[level=1].name
   limit: do 40 znaków
   EN: Strangling Curse Talisman
   PL: Talizman dławiącej klątwy
1002. [Umiejętność wroga [9100905] (ulepszenie 1) — opis] 다시 붙여진 저주 부적이 가장 많은 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100905].levelList[level=1].desc
   limit: do 120 znaków
   EN: Target the enemy with the most Reattached Curse Talismans
   PL: Atakuje najpierw cel z największym efektem Ponownie Przyklejony Talizman Klątwy
1003. [Umiejętność wroga [9100905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다시 붙여진 저주 부적 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Reattached Curse Talisman
   PL: [OnSucceedAttack] Nakłada: Ponownie Przyklejony Talizman Klątwy 5
1004. [Umiejętność wroga [9100906] (ulepszenie 1) — nazwa] 소멸되는 저주 부적
   źródło: Skills_Enemy.json :: dataList[id=9100906].levelList[level=1].name
   limit: do 40 znaków
   EN: Expiring Curse Talisman
   PL: Talizman gasnącej klątwy
1005. [Umiejętność wroga [9100906] (ulepszenie 1) — opis] 다시 붙여진 저주 부적이 가장 많은 대상 우선 공격\n[EndBattle] 대상의 다시 붙여진 저주 부적 전부 소멸
   źródło: Skills_Enemy.json :: dataList[id=9100906].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: Target the enemy with the most Reattached Curse Talismans\n[EndBattle] Remove all Reattached Curse Talisman from target
   PL: Atakuje najpierw cel z największym efektem Ponownie Przyklejony Talizman Klątwy\n[EndBattle] Cały ten efekt celu znika
1006. [Umiejętność wroga [9100906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다시 붙여진 저주 부적 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Reattached Curse Talisman
   PL: [OnSucceedAttack] Nakłada: Ponownie Przyklejony Talizman Klątwy 2
1007. [Umiejętność wroga [9100906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다시 붙여진 저주 부적이 9이상이라면, 마비 5 부여.\n피해량의 50%만큼 고정 피해
   źródło: Skills_Enemy.json :: dataList[id=9100906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target has 9+ Reattached Curse Talisman, inflict 5 Paralyze\nDeal fixed damage by 50% of damage dealt
   PL: [OnSucceedAttackHead] Jeśli Ponownie Przyklejony Talizman Klątwy to co najmniej 9, nakłada: Paraliż 5.\nStałe obrażenia: 50% zadanych
1008. [Umiejętność wroga [9100907] (ulepszenie 1) — nazwa] 옮겨가는 저주 부적
   źródło: Skills_Enemy.json :: dataList[id=9100907].levelList[level=1].name
   limit: do 40 znaków
   EN: Spreading Curse Talisman
   PL: Talizman przenoszącej się klątwy
1009. [Umiejętność wroga [9100907] (ulepszenie 1) — opis] [WhenUse] 다시 붙여진 저주 부적 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 2 Reattached Curse Talisman
   PL: [WhenUse] Nakłada: Ponownie Przyklejony Talizman Klątwy 2
1010. [Umiejętność wroga [9101001] (ulepszenie 1) — nazwa] 소멸되는 저주 부적
   źródło: Skills_Enemy.json :: dataList[id=9101001].levelList[level=1].name
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [Umiejętność wroga [9101001] (ulepszenie 1) — opis] 다시 붙여진 저주 부적이 가장 많은 대상 우선 공격\n[EndBattle] 대상의 다시 붙여진 저주 부적 전부 소멸
   źródło: Skills_Enemy.json :: dataList[id=9101001].levelList[level=1].desc
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Umiejętność wroga [9101001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다시 붙여진 저주 부적 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9101001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1006 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [9101001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackTail] 다시 붙여진 저주 부적이 9이상이라면, 마비 5 부여.\n피해량의 50%만큼 고정 피해
   źródło: Skills_Enemy.json :: dataList[id=9101001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] If target has 9+ Reattached Curse Talisman, inflict 5 Paralyze\nDeal fixed damage by 50% of damage dealt
   PL: [OnSucceedAttackTail] Jeśli Ponownie Przyklejony Talizman Klątwy to co najmniej 9, nakłada: Paraliż 5.\nStałe obrażenia: 50% zadanych
1014. [Umiejętność wroga [9006801] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Enemy.json :: dataList[id=9006801].levelList[level=1].name
   limit: do 40 znaków
   EN: Suspicious Individuals
   PL: Wykryto OPZ
1015. [Umiejętność wroga [9006801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9006801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Inflict 3 Rupture
   PL: [OnSucceedAttackTail] Nakłada: Rozerwanie 3
1016. [Umiejętność wroga [9006802] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Enemy.json :: dataList[id=9006802].levelList[level=1].name
   limit: do 40 znaków
   EN: Restrain
   PL: Obezwładnienie
1017. [Umiejętność wroga [9006802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9006802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1015 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Umiejętność wroga [9006803] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Enemy.json :: dataList[id=9006803].levelList[level=1].name
   limit: do 40 znaków
   EN: No Trespassing
   PL: Blokada OPZ
1019. [Umiejętność wroga [9006803] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9006803].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the most HP
   PL: Atakuje najpierw cel z najwyższym HP
1020. [Umiejętność wroga [9006803] (ulepszenie 1) — moneta 2, efekt 1 — opis] 1코인이 뒷면이라면 피해량 +10%
   źródło: Skills_Enemy.json :: dataList[id=9006803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 1 lands Tails, +10% Damage
   PL: Jeśli moneta 1 wypadnie reszką: obrażenia +10%
1021. [Umiejętność wroga [9006803] (ulepszenie 1) — moneta 3, efekt 1 — opis] 2코인이 뒷면이라면 피해량 +10%
   źródło: Skills_Enemy.json :: dataList[id=9006803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 2 lands Tails, +10% Damage
   PL: Jeśli moneta 2 wypadnie reszką: obrażenia +10%
1022. [Umiejętność wroga [9006803] (ulepszenie 1) — moneta 4, efekt 1 — opis] 2, 3코인이 뒷면이라면 피해량 +30%
   źródło: Skills_Enemy.json :: dataList[id=9006803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coins 2 & 3 land Tails, +30% Damage
   PL: Jeśli monety 2 i 3 wypadną reszką: obrażenia +30%
1023. [Umiejętność wroga [9007001] (ulepszenie 1) — nazwa] 맞물리는 순간
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].name
   limit: do 40 znaków
   EN: Interlocking Moment
   PL: Zazębiona chwila
1024. [Umiejętność wroga [9007001] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain +1 Charge Count
   PL: [WhenUse] Zyskuje: Ładunek (licznik +1)
1025. [Umiejętność wroga [9007001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 맞물리는 시간 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Interlocking Time
   PL: [OnSucceedAttack] Nakłada: Zazębiający się Czas 1
1026. [Umiejętność wroga [9007001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 충전 횟수 2 소모 시, 마비 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend 2 Charge Count to inflict 3 Paralyze
   PL: [OnSucceedAttack] Po zużyciu licznika Ładunku (2) nakłada: Paraliż 3
1027. [Umiejętność wroga [9007002] (ulepszenie 1) — nazwa] 시간 흡수
   źródło: Skills_Enemy.json :: dataList[id=9007002].levelList[level=1].name
   limit: do 40 znaków
   EN: Siphon Time
   PL: Wchłonięcie czasu
1028. [Umiejętność wroga [9007002] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9007002].levelList[level=1].desc
   (powtórzenie elementu 1024 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Umiejętność wroga [9007002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여. 신속 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9007002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Haste; Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2. Zyskuje: Przyspieszenie 1
1030. [Umiejętność wroga [9007003] (ulepszenie 1) — nazwa] 가속되는 순간
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].name
   limit: do 40 znaków
   EN: Accelerating Moment
   PL: Przyspieszająca chwila
1031. [Umiejętność wroga [9007003] (ulepszenie 1) — opis] [StartBattle] 자신의 충전 횟수 3 증가\n[WhenUse] 충전 횟수가 5이상 이라면, 합 위력+2.\n다음 턴에 행동 불가 상태가 됨.
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain +3 Charge Count\n[WhenUse] At 5+ Charge Count, Clash Power +2\nBecome immobilized next turn
   PL: [StartBattle] Ładunek: licznik +3\n[WhenUse] Jeśli licznik Ładunku to co najmniej 5: siła starcia +2.\nW następnej turze nie może działać.
1032. [Umiejętność wroga [9007003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 954 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Umiejętność wroga [9007003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 가지고 있는 충전 횟수가 5 이상이면, 충전 횟수만큼 가하는 피해량 +10%. 전부 소모.
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] At 5+ Charge Count, spend all Charge Count to deal +10% damage for each Count
   PL: [OnSucceedAttack] Jeśli licznik Ładunku to co najmniej 5: zadawane obrażenia +10% za każdy punkt licznika. Zużywa go w całości.
1034. [Umiejętność wroga [9007003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 맞물리는 시간 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1025 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [9007004] (ulepszenie 1) — nazwa] 시간 대여
   źródło: Skills_Enemy.json :: dataList[id=9007004].levelList[level=1].name
   limit: do 40 znaków
   EN: Borrow Time
   PL: Pożyczony czas
1036. [Umiejętność wroga [9007004] (ulepszenie 1) — opis] [StartBattle] [TimeRental] 3 얻음. 자신의 충전 횟수 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9007004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [TimeRental]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [TimeRental] = 심상 속 시간 대여 / Borrowed Time of the Fathoms
   EN: [StartBattle] Gain 3 [TimeRental] and +1 Charge Count
   PL: [StartBattle] Zyskuje: [TimeRental] 3. Zyskuje: Ładunek (licznik +1)
1037. [Umiejętność wroga [9007101] (ulepszenie 1) — nazwa] 근접 촬영 시작
   źródło: Skills_Enemy.json :: dataList[id=9007101].levelList[level=1].name
   (powtórzenie elementu 786 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [9007102] (ulepszenie 1) — nazwa] 후퇴 후퇴
   źródło: Skills_Enemy.json :: dataList[id=9007102].levelList[level=1].name
   (powtórzenie elementu 787 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1039. [Umiejętność wroga [9007103] (ulepszenie 1) — nazwa] 섬광 섬광
   źródło: Skills_Enemy.json :: dataList[id=9007103].levelList[level=1].name
   (powtórzenie elementu 790 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [9007103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9007103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 5 SP
   PL: [OnSucceedAttack] Poczytalność celu -5
1041. [Umiejętność wroga [9007103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 대상의 정신력 -5
   źródło: Skills_Enemy.json :: dataList[id=9007103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [9007104] (ulepszenie 1) — nazwa] 구속합니다.
   źródło: Skills_Enemy.json :: dataList[id=9007104].levelList[level=1].name
   limit: do 40 znaków
   EN: Arresting.
   PL: Zatrzymuję.
1043. [Umiejętność wroga [9007104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 마비 3 부여.
   źródło: Skills_Enemy.json :: dataList[id=9007104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 3 Paralyze next turn.
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Paraliż 3.
1044. [Umiejętność wroga [9008201] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Enemy.json :: dataList[id=9008201].levelList[level=1].name
   (powtórzenie elementu 1014 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [9008201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9008201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [9008202] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Enemy.json :: dataList[id=9008202].levelList[level=1].name
   (powtórzenie elementu 1016 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Umiejętność wroga [9008202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9008202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Umiejętność wroga [9008203] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Enemy.json :: dataList[id=9008203].levelList[level=1].name
   (powtórzenie elementu 1018 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Umiejętność wroga [9008203] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9008203].levelList[level=1].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [9008203] (ulepszenie 1) — moneta 2, efekt 1 — opis] 1코인이 앞면이라면 피해량 +10%
   źródło: Skills_Enemy.json :: dataList[id=9008203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 1 lands Heads, +10% Damage
   PL: Jeśli moneta 1 wypadnie orłem: obrażenia +10%
1051. [Umiejętność wroga [9008203] (ulepszenie 1) — moneta 3, efekt 1 — opis] 2코인이 앞면이라면 피해량 +10%
   źródło: Skills_Enemy.json :: dataList[id=9008203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coin 2 lands Heads, +10% Damage
   PL: Jeśli moneta 2 wypadnie orłem: obrażenia +10%
1052. [Umiejętność wroga [9008203] (ulepszenie 1) — moneta 4, efekt 1 — opis] 2, 3코인이 앞면이라면 피해량 +30%
   źródło: Skills_Enemy.json :: dataList[id=9008203].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: If Coins 2 & 3 land Heads, +30% Damage
   PL: Jeśli monety 2 i 3 wypadną orłem: obrażenia +30%

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Enemy91-4
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Enemy91-4.json`

1053. [Umiejętność wroga [9007701] (ulepszenie 1) — nazwa] 꾸악
   źródło: Skills_Enemy91-4.json :: dataList[id=9007701].levelList[level=1].name
   limit: do 40 znaków
   EN: Gwah
   PL: Kłak
1054. [Umiejętność wroga [9007701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1055. [Umiejętność wroga [9007701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Umiejętność wroga [9007702] (ulepszenie 1) — nazwa] 등딱지 태클!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007702].levelList[level=1].name
   limit: do 40 znaków
   EN: Shell Tackle!
   PL: Wślizg skorupą!
1057. [Umiejętność wroga [9007702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie (licznik +2)
1058. [Umiejętność wroga [9007702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 참격 취약 1 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Slash Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Cięcie 1
1059. [Umiejętność wroga [9007703] (ulepszenie 1) — nazwa] 꾸아악!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007703].levelList[level=1].name
   limit: do 40 znaków
   EN: Gwaaah!
   PL: Kłaaak!
1060. [Umiejętność wroga [9007703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Umiejętność wroga [9007703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Umiejętność wroga [9007703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [9007704] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Enemy91-4.json :: dataList[id=9007704].levelList[level=1].name
   limit: do 40 znaków
   EN: Foaming
   PL: Piana z pyska
1064. [Umiejętność wroga [9007704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [Umiejętność wroga [9007705] (ulepszenie 1) — nazwa] 게 눈 감추기
   źródło: Skills_Enemy91-4.json :: dataList[id=9007705].levelList[level=1].name
   limit: do 40 znaków
   EN: Hermit Crab
   PL: Krabi unik
1066. [Umiejętność wroga [9007705] (ulepszenie 1) — opis] [StartBattle] 이번 턴동안 보호막 체력이 있는 상태에서 피격 시 참격 피해 4 반사
   źródło: Skills_Enemy91-4.json :: dataList[id=9007705].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] When attacked while this unit has Shield HP, deal 4 Slash damage to the attacker
   PL: [StartBattle] W tej turze po przyjęciu ciosu przy aktywnej Tarczy odbija 4 pkt obrażeń od Cięcia
1067. [Umiejętność wroga [9007801] (ulepszenie 1) — nazwa] 꾸악
   źródło: Skills_Enemy91-4.json :: dataList[id=9007801].levelList[level=1].name
   (powtórzenie elementu 1053 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1068. [Umiejętność wroga [9007801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1069. [Umiejętność wroga [9007801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [Umiejętność wroga [9007802] (ulepszenie 1) — nazwa] 등딱지 태클!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007802].levelList[level=1].name
   (powtórzenie elementu 1056 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [Umiejętność wroga [9007802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1057 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1072. [Umiejętność wroga [9007802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 관통 취약 1 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Pierce Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Przebicie 1
1073. [Umiejętność wroga [9007803] (ulepszenie 1) — nazwa] 꾸아악!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007803].levelList[level=1].name
   (powtórzenie elementu 1059 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1074. [Umiejętność wroga [9007803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1075. [Umiejętność wroga [9007803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1076. [Umiejętność wroga [9007803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1077. [Umiejętność wroga [9007804] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Enemy91-4.json :: dataList[id=9007804].levelList[level=1].name
   (powtórzenie elementu 1063 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1078. [Umiejętność wroga [9007804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1079. [Umiejętność wroga [9007805] (ulepszenie 1) — nazwa] 게 눈 감추기
   źródło: Skills_Enemy91-4.json :: dataList[id=9007805].levelList[level=1].name
   (powtórzenie elementu 1065 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1080. [Umiejętność wroga [9007805] (ulepszenie 1) — opis] [StartBattle] 이번 턴동안 보호막 체력이 있는 상태에서 피격 시 관통 피해 4 반사
   źródło: Skills_Enemy91-4.json :: dataList[id=9007805].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] When attacked while this unit has Shield HP, deal 4 Pierce damage to the attacker
   PL: [StartBattle] W tej turze po przyjęciu ciosu przy aktywnej Tarczy odbija 4 pkt obrażeń od Przebicia
1081. [Umiejętność wroga [9007901] (ulepszenie 1) — nazwa] 꾸악
   źródło: Skills_Enemy91-4.json :: dataList[id=9007901].levelList[level=1].name
   (powtórzenie elementu 1053 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1082. [Umiejętność wroga [9007901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Umiejętność wroga [9007901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1084. [Umiejętność wroga [9007902] (ulepszenie 1) — nazwa] 등딱지 태클!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007902].levelList[level=1].name
   (powtórzenie elementu 1056 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Umiejętność wroga [9007902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1057 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1086. [Umiejętność wroga [9007902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 타격 취약 1 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Blunt Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Uderzenie 1
1087. [Umiejętność wroga [9007903] (ulepszenie 1) — nazwa] 꾸아악!
   źródło: Skills_Enemy91-4.json :: dataList[id=9007903].levelList[level=1].name
   (powtórzenie elementu 1059 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1088. [Umiejętność wroga [9007903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1089. [Umiejętność wroga [9007903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1090. [Umiejętność wroga [9007903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 769 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1091. [Umiejętność wroga [9007904] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Enemy91-4.json :: dataList[id=9007904].levelList[level=1].name
   (powtórzenie elementu 1063 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1092. [Umiejętność wroga [9007904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Umiejętność wroga [9007905] (ulepszenie 1) — nazwa] 게 눈 감추기
   źródło: Skills_Enemy91-4.json :: dataList[id=9007905].levelList[level=1].name
   (powtórzenie elementu 1065 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1094. [Umiejętność wroga [9007905] (ulepszenie 1) — opis] [StartBattle] 이번 턴동안 보호막 체력이 있는 상태에서 피격 시 타격 피해 4 반사
   źródło: Skills_Enemy91-4.json :: dataList[id=9007905].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] When attacked while this unit has Shield HP, deal 4 Blunt damage to the attacker
   PL: [StartBattle] W tej turze po przyjęciu ciosu przy aktywnej Tarczy odbija 4 pkt obrażeń od Uderzenia
1095. [Umiejętność wroga [9008001] (ulepszenie 1) — nazwa] 찍기
   źródło: Skills_Enemy91-4.json :: dataList[id=9008001].levelList[level=1].name
   limit: do 40 znaków
   EN: Thwack
   PL: Walnięcie
1096. [Umiejętność wroga [9008001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1097. [Umiejętność wroga [9008002] (ulepszenie 1) — nazwa] 마구 찍기
   źródło: Skills_Enemy91-4.json :: dataList[id=9008002].levelList[level=1].name
   limit: do 40 znaków
   EN: Thwack Thwack Thwack
   PL: Walenie
1098. [Umiejętność wroga [9008002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1099. [Umiejętność wroga [9008002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1100. [Umiejętność wroga [9008002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [Umiejętność wroga [9008003] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Enemy91-4.json :: dataList[id=9008003].levelList[level=1].name
   (powtórzenie elementu 1063 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1102. [Umiejętność wroga [9008003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1103. [Umiejętność wroga [9008003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1104. [Umiejętność wroga [9008004] (ulepszenie 1) — nazwa] 게장 발사!
   źródło: Skills_Enemy91-4.json :: dataList[id=9008004].levelList[level=1].name
   limit: do 40 znaków
   EN: Delicious Crab Guts!
   PL: Wystrzał krabowych flaków!
1105. [Umiejętność wroga [9008004] (ulepszenie 1) — opis] [CantIdentify]\n대상의 파열 위력 5 마다 피해량 +15%\n[EndSkill] 최대 체력의 8%만큼 본체 체력 감소
   źródło: Skills_Enemy91-4.json :: dataList[id=9008004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify] \nDeal +15% damage per 5 Rupture on target\n[EndSkill] Lose HP by 8% of Max HP
   PL: [CantIdentify]\nObrażenia +15% za każde 5 pkt mocy Rozerwania celu\n[EndSkill] HP Korpusu spada o 8% maks. HP
1106. [Umiejętność wroga [9008004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 10 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 10
1107. [Umiejętność wroga [9008005] (ulepszenie 1) — nazwa] 꾸오!
   źródło: Skills_Enemy91-4.json :: dataList[id=9008005].levelList[level=1].name
   limit: do 40 znaków
   EN: GUOH!
   PL: KŁOO!
1108. [Umiejętność wroga [9008005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1109. [Umiejętność wroga [9008005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1110. [Umiejętność wroga [9008005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1111. [Umiejętność wroga [9008101] (ulepszenie 1) — nazwa] 찍기
   źródło: Skills_Enemy91-4.json :: dataList[id=9008101].levelList[level=1].name
   (powtórzenie elementu 1095 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1112. [Umiejętność wroga [9008101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 829 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1113. [Umiejętność wroga [9008102] (ulepszenie 1) — nazwa] 마구 찍기
   źródło: Skills_Enemy91-4.json :: dataList[id=9008102].levelList[level=1].name
   (powtórzenie elementu 1097 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1114. [Umiejętność wroga [9008102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1115. [Umiejętność wroga [9008102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1116. [Umiejętność wroga [9008102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1117. [Umiejętność wroga [9008103] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Enemy91-4.json :: dataList[id=9008103].levelList[level=1].name
   (powtórzenie elementu 1063 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1118. [Umiejętność wroga [9008103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1119. [Umiejętność wroga [9008103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1120. [Umiejętność wroga [9008104] (ulepszenie 1) — nazwa] 등딱지 태클!!!
   źródło: Skills_Enemy91-4.json :: dataList[id=9008104].levelList[level=1].name
   limit: do 40 znaków
   EN: Shell Tackle!!!
   PL: Wślizg skorupą!!!
1121. [Umiejętność wroga [9008104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 관통 취약 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Pierce Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Przebicie 3
1122. [Umiejętność wroga [9008105] (ulepszenie 1) — nazwa] 오래된 게딱지 탄 발사
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].name
   limit: do 40 znaków
   EN: Firing Molted Shell Shot
   PL: Wystrzał ze starej skorupy
1123. [Umiejętność wroga [9008105] (ulepszenie 1) — opis] [CantIdentify]\n대상의 파열 위력 5마다 피해량 +15%
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nDeal +15% damage per 5 Rupture on target
   PL: [CantIdentify]\nObrażenia +15% za każde 5 pkt mocy Rozerwania celu
1124. [Umiejętność wroga [9008105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 오래된 게딱지 탄 1 소모
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend 1 Molted Shell Shot
   PL: [OnSucceedAttack] Zużywa: Pocisk ze Starej Skorupy 1
1125. [Umiejętność wroga [9008106] (ulepszenie 1) — nazwa] 꾸오!
   źródło: Skills_Enemy91-4.json :: dataList[id=9008106].levelList[level=1].name
   (powtórzenie elementu 1107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1126. [Umiejętność wroga [9008106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1127. [Umiejętność wroga [9008106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1128. [Umiejętność wroga [9008106] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
