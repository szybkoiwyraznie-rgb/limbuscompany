# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część s) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [refraction1_bokgak] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction1_bokgak
- grupa rozdziału/trybu: `refraction1_bokgak` · plik: `Skills_Abnormality_Refraction1_bokgak.json`

1. [Umiejętność wroga [950101] (ulepszenie 1) — nazwa] 후리기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950101].levelList[level=1].name
   limit: do 40 znaków
   EN: Sweep
   PL: Zamaszysty cios
2. [Umiejętność wroga [950101] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 3+ [Burst], Coin Power +1
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 3: moc monety +1
3. [Umiejętność wroga [950101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
4. [Umiejętność wroga [950101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
5. [Umiejętność wroga [950102] (ulepszenie 1) — nazwa] 연속 방어
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950102].levelList[level=1].name
   limit: do 40 znaków
   EN: Multi-block
   PL: Seria bloków
6. [Umiejętność wroga [950102] (ulepszenie 1) — opis] [WhenUse] [Protection] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 1 [Protection]
   PL: [WhenUse] Zyskuje: [Protection] 1
7. [Umiejętność wroga [950201] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950201].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab
   PL: Pchnięcie
8. [Umiejętność wroga [950201] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Burst]이 있으면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has [Burst], Coin Power +1
   PL: [WhenUse] Jeśli cel ma efekt [Burst]: moc monety +1
9. [Umiejętność wroga [950201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 6 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 6
10. [Umiejętność wroga [950202] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950202].levelList[level=1].name
   limit: do 40 znaków
   EN: Quick Jabs
   PL: Szybkie dźgnięcia
11. [Umiejętność wroga [950202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
12. [Umiejętność wroga [950202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [Umiejętność wroga [950202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Umiejętność wroga [950202] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950202].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
15. [Umiejętność wroga [950301] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950301].levelList[level=1].name
   limit: do 40 znaków
   EN: Swipe
   PL: Zamach
16. [Umiejętność wroga [950301] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950301].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [950301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 4
18. [Umiejętność wroga [950301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
19. [Umiejętność wroga [950302] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950302].levelList[level=1].name
   limit: do 40 znaków
   EN: Slice
   PL: Rozpłatanie
20. [Umiejętność wroga [950302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
21. [Umiejętność wroga [950401] (ulepszenie 1) — nazwa] 울리기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950401].levelList[level=1].name
   limit: do 40 znaków
   EN: Crier
   PL: Zawodzenie
22. [Umiejętność wroga [950401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950401].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność wroga [950401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
24. [Umiejętność wroga [950402] (ulepszenie 1) — nazwa] 방어 명령
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950402].levelList[level=1].name
   limit: do 40 znaków
   EN: Rampart Command
   PL: Rozkaz obrony
25. [Umiejętność wroga [950402] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 2명에게 다음 턴에 [Protection] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Apply 1 [Protection] to 2 random allies next turn
   PL: [WhenUse] Nakłada na 2 losowych sojuszników na następną turę: [Protection] 1
26. [Umiejętność wroga [950402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
27. [Umiejętność wroga [950402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 8 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 8 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 8
28. [Umiejętność wroga [950403] (ulepszenie 1) — nazwa] 공격 명령
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950403].levelList[level=1].name
   limit: do 40 znaków
   EN: Onslaught Command
   PL: Rozkaz natarcia
29. [Umiejętność wroga [950403] (ulepszenie 1) — opis] [WhenUse] 무작위 아군 2명에게 다음 턴에 [ShamrockDamageUp] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ShamrockDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ShamrockDamageUp] = 탐식 피해량 증가 / Gluttony DMG Up
   EN: [WhenUse] Apply 2 [ShamrockDamageUp] to 2 random allies next turn
   PL: [WhenUse] Nakłada na 2 losowych sojuszników na następną turę: [ShamrockDamageUp] 2
30. [Umiejętność wroga [950403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 5 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +5 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +5)
31. [Umiejętność wroga [950404] (ulepszenie 1) — nazwa] 단단함
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950404].levelList[level=1].name
   limit: do 40 znaków
   EN: Harden
   PL: Twardość
32. [Umiejętność wroga [950501] (ulepszenie 1) — nazwa] 평화의 춤
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950501].levelList[level=1].name
   limit: do 40 znaków
   EN: Danza de Paz
   PL: Taniec pokoju
33. [Umiejętność wroga [950501] (ulepszenie 1) — opis] [WhenUse] 모든 아군에게 다음 턴에 [Endurance] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Endurance]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Endurance] = 수비 위력 증가 / Defense Power Up
   EN: [WhenUse] Apply 1 [Endurance] to all allies next turn
   PL: [WhenUse] Nakłada na wszystkich sojuszników na następną turę: [Endurance] 1
34. [Umiejętność wroga [950501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność wroga [950502] (ulepszenie 1) — nazwa] 올레!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950502].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Olé!
   PL: ¡Olé!
36. [Umiejętność wroga [950502] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Deal 5 SP damage
   PL: [OnSucceedEvade] Zadaje celowi 5 pkt obrażeń Poczytalności
37. [Umiejętność wroga [950503] (ulepszenie 1) — nazwa] 댄스 대결
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950503].levelList[level=1].name
   limit: do 40 znaków
   EN: Duelo de Baile
   PL: Pojedynek taneczny
38. [Umiejętność wroga [950503] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 5 SP damage
   PL: [WinDuel] Zadaje celowi 5 pkt obrażeń Poczytalności
39. [Umiejętność wroga [950503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 2
40. [Umiejętność wroga [950504] (ulepszenie 1) — nazwa] 흥겨운 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].name
   limit: do 40 znaków
   EN: Puñales Joviales
   PL: Wesołe dźgnięcia
41. [Umiejętność wroga [950504] (ulepszenie 1) — opis] 대상의 정신력이 0 미만이면, 최종 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has less than 0 SP, Final Power +2
   PL: Jeśli Poczytalność celu jest poniżej 0: moc końcowa +2
42. [Umiejętność wroga [950504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
43. [Umiejętność wroga [950504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność wroga [950504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność wroga [950504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 10 pkt obrażeń Poczytalności
46. [Umiejętność wroga [950601] (ulepszenie 1) — nazwa] 정열의 춤
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950601].levelList[level=1].name
   limit: do 40 znaków
   EN: Danza de Emoción
   PL: Taniec namiętności
47. [Umiejętność wroga [950601] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Enhancement] 1을 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Enhancement]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WhenUse] Gain 1 [Enhancement] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Enhancement] 1
48. [Umiejętność wroga [950601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [950602] (ulepszenie 1) — nazwa] 댄스 대결
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950602].levelList[level=1].name
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [950602] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950602].levelList[level=1].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność wroga [950602] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [950603] (ulepszenie 1) — nazwa] 흥겨운 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].name
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [950603] (ulepszenie 1) — opis] 대상의 정신력이 0 미만이면, 최종 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [950603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [950603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [950603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [950603] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950603].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [950701] (ulepszenie 1) — nazwa] 살벌한 환영인사
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950701].levelList[level=1].name
   limit: do 40 znaków
   EN: Gruesome Welcome
   PL: Krwawe powitanie
59. [Umiejętność wroga [950701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [950701] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność wroga [950702] (ulepszenie 1) — nazwa] 확 찢어불랑게
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950702].levelList[level=1].name
   limit: do 40 znaków
   EN: I’ll Tear Ya Apart
   PL: Rozedrę cię, ino patrz
62. [Umiejętność wroga [950702] (ulepszenie 1) — opis] 대상의 정신력이 자신보다 낮으면 스킬 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950702].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target’s SP is lower than this unit’s, Skill Power +2
   PL: Jeśli Poczytalność celu jest niższa niż własna: moc umiejętności +2
63. [Umiejętność wroga [950702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] 3
64. [Umiejętność wroga [950702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [950703] (ulepszenie 1) — nazwa] 눈깔 안 치워잉?
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950703].levelList[level=1].name
   limit: do 40 znaków
   EN: What’re Ya Lookin’ At?
   PL: Czego się gapisz, ha?
66. [Umiejętność wroga [950703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Umiejętność wroga [950704] (ulepszenie 1) — nazwa] 마!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950704].levelList[level=1].name
   limit: do 40 znaków
   EN: Ey!
   PL: Ej!
68. [Umiejętność wroga [950704] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 10 SP damage
   PL: [WinDuel] Zadaje celowi 10 pkt obrażeń Poczytalności
69. [Umiejętność wroga [950704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
70. [Umiejętność wroga [950801] (ulepszenie 1) — nazwa] 살벌한 환영인사
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950801].levelList[level=1].name
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Umiejętność wroga [950801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [950801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność wroga [950802] (ulepszenie 1) — nazwa] 대그빡을 쪼개불라
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950802].levelList[level=1].name
   limit: do 40 znaków
   EN: I’ll Crack Ya Skull
   PL: Łeb ci rozwalę, ino patrz
74. [Umiejętność wroga [950802] (ulepszenie 1) — opis] 대상의 정신력이 자신보다 낮으면 스킬 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950802].levelList[level=1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Umiejętność wroga [950802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] (licznik +2)
76. [Umiejętność wroga [950803] (ulepszenie 1) — nazwa] 눈깔 안 치워잉?
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950803].levelList[level=1].name
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [950803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [950804] (ulepszenie 1) — nazwa] 마!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950804].levelList[level=1].name
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [950804] (ulepszenie 1) — opis] [WinDuel] 대상의 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950804].levelList[level=1].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność wroga [950804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Umiejętność wroga [950901] (ulepszenie 1) — nazwa] 흥겨운 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].name
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Umiejętność wroga [950901] (ulepszenie 1) — opis] 대상의 정신력이 0 미만이면, 최종 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność wroga [950901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Umiejętność wroga [950901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Umiejętność wroga [950901] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Umiejętność wroga [950901] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950901].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność wroga [950902] (ulepszenie 1) — nazwa] 이거 밖에 안돼?
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950902].levelList[level=1].name
   limit: do 40 znaków
   EN: ¿Eso es todo?
   PL: Tylko na tyle cię stać?
88. [Umiejętność wroga [950902] (ulepszenie 1) — opis] [WinDuel] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Deal 10 SP damage
   PL: [WinDuel] Zadaje celowi 10 pkt obrażeń Poczytalności
89. [Umiejętność wroga [950902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction], [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] and [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 3, [Paralysis] 3
90. [Umiejętność wroga [950903] (ulepszenie 1) — nazwa] 엑셀렌떼!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950903].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Excelente!
   PL: ¡Excelente!
91. [Umiejętność wroga [950903] (ulepszenie 1) — opis] [OnSucceedEvade] 흐트러짐 회복 5. 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Lower this unit's Stagger Threshold by 5; Deal 5 SP damage
   PL: [OnSucceedEvade] Obniża własny próg przełamania o 5. Zadaje celowi 5 pkt obrażeń Poczytalności
92. [Umiejętność wroga [950904] (ulepszenie 1) — nazwa] 날카롭게!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950904].levelList[level=1].name
   limit: do 40 znaków
   EN: ¡Bruscamente!
   PL: Ostro!
93. [Umiejętność wroga [950904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność wroga [950904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Enhancement] 2를 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Enhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttack] Gain 2 [Enhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Enhancement] 2
95. [Umiejętność wroga [950905] (ulepszenie 1) — nazwa] 날렵하게~
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950905].levelList[level=1].name
   limit: do 40 znaków
   EN: Rápidamente~
   PL: Zwinnie~
96. [Umiejętność wroga [950905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność wroga [950905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Endurance] 2를 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Endurance]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Endurance] = 수비 위력 증가 / Defense Power Up
   EN: [OnSucceedAttack] Gain 2 [Endurance] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Endurance] 2
98. [Umiejętność wroga [950906] (ulepszenie 1) — nazwa] 파냐타 파티~!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].name
   limit: do 40 znaków
   EN: Pañata Party~!
   PL: Pañata Party~!
99. [Umiejętność wroga [950906] (ulepszenie 1) — opis] 대상의 정신력이 0 미만이면, 최종 위력 +3\n[WhenUse] 대상의 정신력 -1당, 크리티컬 발동 확률 +2.2%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: If target has less than 0 SP, Final Power +3\n[WhenUse] If the target has less than 0 SP: increase Crit Chance the further the target's SP is from 0 (+2.2% Crit Chance per 1 SP)
   PL: Jeśli Poczytalność celu jest poniżej 0: moc końcowa +3\n[WhenUse] Szansa na trafienie krytyczne +2,2% za każdy punkt Poczytalności celu poniżej 0
100. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Lower this unit’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttackHead] Odzyskuje przełamanie równe 50% zadanych obrażeń
102. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 7
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 7 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 7 pkt obrażeń Poczytalności
103. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 15
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 15 pkt obrażeń Poczytalności
107. [Umiejętność wroga [950906] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Umiejętność wroga [951001] (ulepszenie 1) — nazwa] 울음 찰싹
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951001].levelList[level=1].name
   limit: do 40 znaków
   EN: Crying Slap
   PL: Płaczliwy klaps
109. [Umiejętność wroga [951001] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 피해 15
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Deal 15 SP damage
   PL: [WhenUse] Zadaje celowi 15 pkt obrażeń Poczytalności
110. [Umiejętność wroga [951001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [951001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 5 부여, [Sinking] 횟수 5 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking] and +5 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5 (licznik +5)
112. [Umiejętność wroga [951002] (ulepszenie 1) — nazwa] 우울음 철썩
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951002].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Slap
   PL: Ponury chlast
113. [Umiejętność wroga [951002] (ulepszenie 1) — opis] [StartDuel] 대상의 정신력 +10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartDuel]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [StartDuel] Target heals 10 SP
   PL: [StartDuel] Poczytalność celu +10
114. [Umiejętność wroga [951002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이 코인은 체력 피해를 주지 않고, 피해량의 절반만큼 정신력 피해를 입힘
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] This Coin does not deal HP damage; instead, deal SP damage by 50% of damage displayed
   PL: [OnSucceedAttack] Ta moneta nie zadaje obrażeń HP, lecz obrażenia Poczytalności równe połowie obrażeń
115. [Umiejętność wroga [951003] (ulepszenie 1) — nazwa] 녹아내릴 눈알
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951003].levelList[level=1].name
   limit: do 40 znaków
   EN: Melty Eyeball
   PL: Rozpływająca się gałka oczna
116. [Umiejętność wroga [951003] (ulepszenie 1) — opis] 대상의 정신력이 0미만이면, 피해량 +50%\n[WhenUse] 대상의 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: If target has less than 0 SP, deal +50% damage\n[WhenUse] Deal 10 SP damage
   PL: Jeśli Poczytalność celu jest poniżej 0: obrażenia +50%\n[WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności
117. [Umiejętność wroga [951003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 위력만큼 추가 체력 피해
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Bonus HP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Dodatkowe obrażenia HP równe mocy efektu [Sinking]
118. [Umiejętność wroga [951003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 위력만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Bonus SP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Dodatkowe obrażenia Poczytalności równe mocy efektu [Sinking]
119. [Umiejętność wroga [951004] (ulepszenie 1) — nazwa] 몰아치는 우울
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].name
   limit: do 40 znaków
   EN: Gushing Gloom
   PL: Napór przygnębienia
120. [Umiejętność wroga [951004] (ulepszenie 1) — opis] [Sinking]이 가장 많은 대상 우선 공격\n대상의 정신력이 0미만이면, 피해량 +30%\n[WhenUse] 대상의 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: Target the unit with the most [Sinking]\nIf target has less than 0 SP, deal +30% damage\n[WhenUse] Deal 5 SP damage
   PL: Atakuje najpierw cel z największym efektem [Sinking]\nJeśli Poczytalność celu jest poniżej 0: obrażenia +30%\n[WhenUse] Zadaje celowi 5 pkt obrażeń Poczytalności
121. [Umiejętność wroga [951004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
122. [Umiejętność wroga [951004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 위력만큼 추가 체력 피해
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Umiejętność wroga [951004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 위력만큼 추가 정신력 피해
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [951005] (ulepszenie 1) — nazwa] 눈알추
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951005].levelList[level=1].name
   limit: do 40 znaków
   EN: Eyeball Weight
   PL: Ciężarek z gałki ocznej
125. [Umiejętność wroga [951005] (ulepszenie 1) — opis] 메인 타겟의 정신력이 0미만이면, 피해량 +100%\n[DefeatDuel] 모든 스킬 취소\n[DefeatDuel] [Vulnerable] 3 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951005].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [Vulnerable]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: If the main target has less than 0 SP, deal +100% damage\n[DefeatDuel] Cancel all Skills\n[DefeatDuel] Gain 3 [Vulnerable]
   PL: Jeśli Poczytalność głównego celu jest poniżej 0: obrażenia +100%\n[DefeatDuel] Anuluje wszystkie umiejętności\n[DefeatDuel] Zyskuje: [Vulnerable] 3
126. [Umiejętność wroga [951005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 보유한 [Sinking] 위력과 횟수 2배 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Double target's [Sinking] Potency and Count
   PL: [OnSucceedAttack] Podwaja moc i licznik efektu [Sinking] na celu
127. [Umiejętność wroga [951006] (ulepszenie 1) — nazwa] 꾸엉
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951006].levelList[level=1].name
   limit: do 40 znaków
   EN: Croohoo
   PL: Kłuuu
128. [Umiejętność wroga [951006] (ulepszenie 1) — opis] [StartBattle] [Protection] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951006].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] Gain 2 [Protection]
   PL: [StartBattle] Zyskuje: [Protection] 2
129. [Umiejętność wroga [951101] (ulepszenie 1) — nazwa] 찔러넣기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951101].levelList[level=1].name
   limit: do 40 znaków
   EN: Plunge In
   PL: Wbicie
130. [Umiejętność wroga [951101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] 2
131. [Umiejętność wroga [951102] (ulepszenie 1) — nazwa] 못질
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951102].levelList[level=1].name
   limit: do 40 znaków
   EN: Nail Pin
   PL: Przybijanie gwoździem
132. [Umiejętność wroga [951102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 2 [Nail] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Nail] 2
133. [Umiejętność wroga [951102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Umiejętność wroga [951102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [951103] (ulepszenie 1) — nazwa] 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951103].levelList[level=1].name
   limit: do 40 znaków
   EN: Inquisition
   PL: Sąd nad herezją
136. [Umiejętność wroga [951103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 2 [Nail]
   PL: [OnSucceedAttack] Nakłada: [Nail] 2
137. [Umiejętność wroga [951103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [951201] (ulepszenie 1) — nazwa] 두드리기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951201].levelList[level=1].name
   limit: do 40 znaków
   EN: Knock
   PL: Stukanie
139. [Umiejętność wroga [951201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis], 수비 위력 감소 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 Defense Power Down and [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1, Spadek Mocy Obrony 1
140. [Umiejętność wroga [951202] (ulepszenie 1) — nazwa] 망치질
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951202].levelList[level=1].name
   limit: do 40 znaków
   EN: Hammer
   PL: Młotkowanie
141. [Umiejętność wroga [951202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność wroga [951202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność wroga [951203] (ulepszenie 1) — nazwa] 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951203].levelList[level=1].name
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność wroga [951203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 2 [Nail] next turn
   PL: [OnSucceedAttack] Nakłada: [Nail] 2
145. [Umiejętność wroga [951203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [Umiejętność wroga [951301] (ulepszenie 1) — nazwa] 거친 못질
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951301].levelList[level=1].name
   limit: do 40 znaków
   EN: Rough Nailing
   PL: Brutalne przybijanie
147. [Umiejętność wroga [951301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 1, [Laceration] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Nail] and 1 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Nail] 1, [Laceration] 1
148. [Umiejętność wroga [951301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 1, [Laceration] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [951301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 1, [Laceration] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność wroga [951302] (ulepszenie 1) — nazwa] 감히!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951302].levelList[level=1].name
   limit: do 40 znaków
   EN: You dare!
   PL: Jak śmiesz!
151. [Umiejętność wroga [951302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [951303] (ulepszenie 1) — nazwa] 공격적인 설파
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951303].levelList[level=1].name
   limit: do 40 znaków
   EN: Aggressive Preaching
   PL: Napastliwe kazanie
153. [Umiejętność wroga [951303] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 [Vulnerable] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [Vulnerable]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [DefeatDuel] Gain 2 [Vulnerable] next turn
   PL: [DefeatDuel] Zyskuje na następną turę: [Vulnerable] 2
154. [Umiejętność wroga [951303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność wroga [951304] (ulepszenie 1) — nazwa] 거친 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951304].levelList[level=1].name
   limit: do 40 znaków
   EN: Assertive Inquisition
   PL: Brutalny sąd nad herezją
156. [Umiejętność wroga [951304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Nail]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttackHead] Inflict 2 [Nail]
   PL: [OnSucceedAttackHead] Nakłada: [Nail] 2
157. [Umiejętność wroga [951304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 다음 턴에 [Binding] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has 5+ [Nail], inflict 10 [Binding] next turn
   PL: [OnSucceedAttack] Jeśli [Nail] celu wynosi co najmniej 5, nakłada na następną turę: [Binding] 10
158. [Umiejętność wroga [951401] (ulepszenie 1) — nazwa] 드센 망치질
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951401].levelList[level=1].name
   limit: do 40 znaków
   EN: Vigorous Hammering
   PL: Zawzięte młotkowanie
159. [Umiejętność wroga [951401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3, [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Binding] and 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3, [Paralysis] 2
160. [Umiejętność wroga [951402] (ulepszenie 1) — nazwa] 감히!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951402].levelList[level=1].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [951402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [951403] (ulepszenie 1) — nazwa] 압도적인 설파
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951403].levelList[level=1].name
   limit: do 40 znaków
   EN: Oppressive Preaching
   PL: Przytłaczające kazanie
163. [Umiejętność wroga [951403] (ulepszenie 1) — opis] [DefeatDuel] 다음 턴에 [Reduction] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [Reduction]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [DefeatDuel] Gain 2 [Reduction] next turn
   PL: [DefeatDuel] Zyskuje na następną turę: [Reduction] 2
164. [Umiejętność wroga [951403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [951404] (ulepszenie 1) — nazwa] 거친 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951404].levelList[level=1].name
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [951404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [951404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 다음 턴에 [Binding] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [951501] (ulepszenie 1) — nazwa] 꿰뚫는 못
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951501].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrusting Nail
   PL: Przebijający gwóźdź
169. [Umiejętność wroga [951501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność wroga [951501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 4 [Nail] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Nail] 4
171. [Umiejętność wroga [951502] (ulepszenie 1) — nazwa] 단단한 믿음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951502].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardy Faith
   PL: Twarda wiara
172. [Umiejętność wroga [951502] (ulepszenie 1) — opis] [WhenUse] [Protection] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951502].levelList[level=1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Umiejętność wroga [951503] (ulepszenie 1) — nazwa] 집결
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951503].levelList[level=1].name
   limit: do 40 znaków
   EN: Congregate
   PL: Zbiórka
174. [Umiejętność wroga [951503] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 광신 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Apply 1 Fanatic to 2 random allies next turn
   PL: [WinDuel] Nakłada na 2 losowych sojuszników na następną turę: Fanatyzm 1
175. [Umiejętność wroga [951503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [951504] (ulepszenie 1) — nazwa] 육중한 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951504].levelList[level=1].name
   limit: do 40 znaków
   EN: Ponderous Inquisition
   PL: Ciężki sąd nad herezją
177. [Umiejętność wroga [951504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność wroga [951504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 다음 턴에 [Reduction] 10, [Paralysis] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail], [Reduction], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails; [Reduction] = 공격 위력 감소 / Attack Power Down; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] If target has 5+ [Nail], inflict 10 [Reduction] and 10 [Paralysis] next turn
   PL: [OnSucceedAttack] Jeśli [Nail] celu wynosi co najmniej 5, nakłada na następną turę: [Reduction] 10, [Paralysis] 10
179. [Umiejętność wroga [951601] (ulepszenie 1) — nazwa] 다스리는 망치
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951601].levelList[level=1].name
   limit: do 40 znaków
   EN: Ruling Hammer
   PL: Młot władzy
180. [Umiejętność wroga [951601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność wroga [951601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3, [Reduction] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 3 [Binding] and 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3, [Reduction] 2
182. [Umiejętność wroga [951602] (ulepszenie 1) — nazwa] 단단한 믿음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951602].levelList[level=1].name
   (powtórzenie elementu 171 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [951602] (ulepszenie 1) — opis] [WhenUse] [Protection] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951602].levelList[level=1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Umiejętność wroga [951603] (ulepszenie 1) — nazwa] 집결
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951603].levelList[level=1].name
   (powtórzenie elementu 173 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Umiejętność wroga [951603] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 광신 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951603].levelList[level=1].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Umiejętność wroga [951603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [951604] (ulepszenie 1) — nazwa] 육중한 이단 심판
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951604].levelList[level=1].name
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność wroga [951604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność wroga [951604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 다음 턴에 [Reduction] 10, [Paralysis] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 178 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność wroga [951701] (ulepszenie 1) — nazwa] 대못 박기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951701].levelList[level=1].name
   limit: do 40 znaków
   EN: Spike Drive
   PL: Wbicie kołka
191. [Umiejętność wroga [951701] (ulepszenie 1) — opis] 자신의 체력이 50%미만일 때, 부여하는 [Nail] +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Nail]
   znaczenie tagów: [Nail] = N사의 못 / N Corp’s Nails
   EN: At less than 50% HP, inflict +1 more [Nail]
   PL: Przy własnym HP poniżej 50% nakładane [Nail] +1
192. [Umiejętność wroga [951701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [951701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność wroga [951701] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951701].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 3 [Nail] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Nail] 3
195. [Umiejętność wroga [951702] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951702].levelList[level=1].name
   limit: do 40 znaków
   EN: Drive
   PL: Wbicie
196. [Umiejętność wroga [951702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] 5
197. [Umiejętność wroga [951702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 4 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 4
198. [Umiejętność wroga [951703] (ulepszenie 1) — nazwa] 굳센 믿음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951703].levelList[level=1].name
   limit: do 40 znaków
   EN: Stalwart Faith
   PL: Niezłomna wiara
199. [Umiejętność wroga [951703] (ulepszenie 1) — opis] [WhenUse] [Protection] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 2 [Protection]
   PL: [WhenUse] Zyskuje: [Protection] 2
200. [Umiejętność wroga [951704] (ulepszenie 1) — nazwa] 대업을 수행하라...!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951704].levelList[level=1].name
   limit: do 50 znaków
   EN: The Great Task Will Be Done…!
   PL: Wypełnijcie wielkie dzieło…!
201. [Umiejętność wroga [951704] (ulepszenie 1) — opis] [WhenUse] 아군 전체에게 다음 턴에 광신 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 1 Fanatic to all allies next turn
   PL: [WhenUse] Nakłada na wszystkich sojuszników na następną turę: Fanatyzm 1
202. [Umiejętność wroga [951704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Umiejętność wroga [951705] (ulepszenie 1) — nazwa] 죄를... 씻어내노라!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951705].levelList[level=1].name
   limit: do 40 znaków
   EN: Be Cleansed… of Sin!
   PL: Zostańcie… obmyci z grzechu!
204. [Umiejętność wroga [951705] (ulepszenie 1) — opis] 대상에게 [Nail]이 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Nail]
   znaczenie tagów: [Nail] = N사의 못 / N Corp’s Nails
   EN: If target has [Nail], deal +50% damage
   PL: Jeśli cel ma efekt [Nail]: obrażenia +50%
205. [Umiejętność wroga [951705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Nail] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 5 [Nail]
   PL: [OnSucceedAttack] Nakłada: [Nail] 5
206. [Umiejętność wroga [951705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] If target has 5+ [Nail], Stagger target.
   PL: [OnSucceedAttack] Jeśli [Nail] celu wynosi co najmniej 5, wprawia cel w stan przełamania
207. [Umiejętność wroga [951706] (ulepszenie 1) — nazwa] 이단 말살
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951706].levelList[level=1].name
   limit: do 40 znaków
   EN: Annihilate Heretics
   PL: Zagłada heretyków
208. [Umiejętność wroga [951706] (ulepszenie 1) — opis] 대상에게 [Nail]이 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Nail]
   znaczenie tagów: [Nail] = N사의 못 / N Corp’s Nails
   EN: If target has [Nail], deal +100% damage
   PL: Jeśli cel ma efekt [Nail]: obrażenia +100%
209. [Umiejętność wroga [951706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 10 [Burst] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 10
210. [Umiejętność wroga [951706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 5 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 5
211. [Umiejętność wroga [951801] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951801].levelList[level=1].name
   limit: do 40 znaków
   EN: Claw
   PL: Drapnięcie
212. [Umiejętność wroga [951801] (ulepszenie 1) — opis] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +2 (최대 6)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951801].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DogThunder], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DogThunder] = 번개 / Lightning; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] +2 Coin Power for every [DogThunder] on self (max 6)\n[WhenUse] Deal +20% damage for every 5 ([Laceration] + [Burst] on target) (max 80%)
   PL: [WhenUse] Moc monety +2 za każdy punkt efektu [DogThunder] na sobie (maks. 6)\n[WhenUse] Obrażenia +20% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 80%)
213. [Umiejętność wroga [951801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] 10
214. [Umiejętność wroga [951802] (ulepszenie 1) — nazwa] 등압
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951802].levelList[level=1].name
   limit: do 40 znaków
   EN: Constant Voltage
   PL: Stałe napięcie
215. [Umiejętność wroga [951802] (ulepszenie 1) — opis] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +2 (최대 6)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951802].levelList[level=1].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [951802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 5
217. [Umiejętność wroga [951803] (ulepszenie 1) — nazwa] 등압추격
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951803].levelList[level=1].name
   limit: do 40 znaków
   EN: Electromotive Pursuit
   PL: Pościg pod napięciem
218. [Umiejętność wroga [951803] (ulepszenie 1) — opis] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951803].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DogThunder], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DogThunder] = 번개 / Lightning; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] +1 Coin Power for every [DogThunder] on self (max 3)\n[WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst] on target) (max 60%)
   PL: [WhenUse] Moc monety +1 za każdy punkt efektu [DogThunder] na sobie (maks. 3)\n[WhenUse] Obrażenia +15% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 60%)
219. [Umiejętność wroga [951803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 216 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [951803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] (licznik +4)
221. [Umiejętność wroga [951804] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].name
   limit: do 40 znaków
   EN: Howl
   PL: Howling
222. [Umiejętność wroga [951804] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
223. [Umiejętność wroga [951804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [951804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 2
225. [Umiejętność wroga [951804] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
226. [Umiejętność wroga [951804] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 수비 위력 감소 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Defense Power Down
   PL: [OnSucceedAttack] Nakłada: Spadek Mocy Obrony 4
227. [Umiejętność wroga [951805] (ulepszenie 1) — nazwa] 전격 하울링
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951805].levelList[level=1].name
   limit: do 40 znaków
   EN: Electrified Howl
   PL: Elektryczny Howling
228. [Umiejętność wroga [951805] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951805].levelList[level=1].desc
   (powtórzenie elementu 222 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Umiejętność wroga [951805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [951805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [951805] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951805].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 209 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [951806] (ulepszenie 1) — nazwa] 피뢰
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951806].levelList[level=1].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
233. [Umiejętność wroga [951806] (ulepszenie 1) — opis] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951806].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DogThunder], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DogThunder] = 번개 / Lightning; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] +1 Coin Power for every [DogThunder] on self (max 3)\n[WhenUse] Deal +20% damage for every 5 ([Laceration] + [Burst] on target) (max 80%)
   PL: [WhenUse] Moc monety +1 za każdy punkt efektu [DogThunder] na sobie (maks. 3)\n[WhenUse] Obrażenia +20% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 80%)
234. [Umiejętność wroga [951806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 5 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] and +2 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] 5 (licznik +2)
235. [Umiejętność wroga [951807] (ulepszenie 1) — nazwa] 적뢰
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951807].levelList[level=1].name
   limit: do 40 znaków
   EN: Red Bolts
   PL: Czerwone pioruny
236. [Umiejętność wroga [951807] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951807].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst]) on target (max 60%)
   PL: [WhenUse] Obrażenia +15% za każde 5 pkt sumy efektów [Laceration] i [Burst] celu (maks. 60%)
237. [Umiejętność wroga [951807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 209 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [951807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Burst] (licznik +2)
239. [Umiejętność wroga [951808] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951808].levelList[level=1].name
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [951808] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951808].levelList[level=1].desc
   (powtórzenie elementu 222 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność wroga [951808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [951808] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951808].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność wroga [951808] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 수비 위력 감소 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951808].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [951901] (ulepszenie 1) — nazwa] 마을 견학 캠페인 준비
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951901].levelList[level=1].name
   limit: do 40 znaków
   EN: Booting Town Tour
   PL: Przygotowanie zwiedzania miasteczka
245. [Umiejętność wroga [951901] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수 4 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +4 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +4)
246. [Umiejętność wroga [951902] (ulepszenie 1) — nazwa] 견학 환영 인사
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951902].levelList[level=1].name
   limit: do 40 znaków
   EN: Welcome to the Tour
   PL: Powitanie zwiedzających
247. [Umiejętność wroga [951902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [PlusCoinValueDown] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PlusCoinValueDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop
   EN: [OnSucceedAttack] Inflict 1 [PlusCoinValueDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [PlusCoinValueDown] 1
248. [Umiejętność wroga [951903] (ulepszenie 1) — nazwa] 협조하십시오!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951903].levelList[level=1].name
   limit: do 40 znaków
   EN: Please Cooperate!
   PL: Prosimy o współpracę!
249. [Umiejętność wroga [951903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Umiejętność wroga [951903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 3
251. [Umiejętność wroga [951904] (ulepszenie 1) — nazwa] 전입 신고 처리
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951904].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Transfer Reg
   PL: Rozpatrzenie zgłoszenia meldunkowego
252. [Umiejętność wroga [951904] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수 전부 소모\n[DefeatDuel] 다음 턴에 마을 주민의 심장 노출
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume all [Charge] count\n[DefeatDuel] Expose Heart of the Townsfolk next turn
   PL: [WhenUse] Zużywa: [Charge] (cały licznik)\n[DefeatDuel] W następnej turze odsłania się serce mieszkańca wioski
253. [Umiejętność wroga [951904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Duress] 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Duress]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Duress] = 구속 / Captivity
   EN: [OnSucceedAttack] Inflict [Duress] on target
   PL: [OnSucceedAttack] Nakłada na cel: [Duress]
254. [Umiejętność wroga [951905] (ulepszenie 1) — nazwa] 이제부터 잘 부탁드려요. 이웃씨
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951905].levelList[level=1].name
   limit: do 50 znaków
   EN: Pleased to Meet You, Dear Neighbor
   PL: Liczę na dobrą współpracę, sąsiedzie
255. [Umiejętność wroga [951905] (ulepszenie 1) — opis] [CantDuel]\n잡고 있는 대상 공격
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nAttacks target in Captivity
   PL: [CantDuel]\nAtakuje schwytany cel
256. [Umiejętność wroga [951905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10
257. [Umiejętność wroga [951906] (ulepszenie 1) — nazwa] 시스템 이상 감지
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951906].levelList[level=1].name
   limit: do 40 znaków
   EN: System Error Detected
   PL: Wykryto błąd systemu
258. [Umiejętność wroga [951906] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951906].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Become Staggered next turn
   PL: [WhenUse] W następnej turze wpada w stan przełamania
259. [Umiejętność wroga [951906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Charge] 횟수 2 소모하여, [Combustion] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Consume 2 [Charge] Count to inflict 10 [Combustion]
   PL: [OnSucceedAttack] Zużywa: [Charge] (licznik 2), by nałożyć: [Combustion] 10
260. [Umiejętność wroga [951906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Charge] 횟수 2 소모하여, [Combustion] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [951907] (ulepszenie 1) — nazwa] 전산 처리 진행 중
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951907].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Computation
   PL: Trwa przetwarzanie danych
262. [Umiejętność wroga [951907] (ulepszenie 1) — opis] [WhenUse] [Protection] 5 얻음\n[WhenUse] 다음 턴에 [HitDamageUp] 10 얻음\n[EndBattle] 흐트러짐 상태가 아니면, 다음 턴에 [Vulnerable] 5 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951907].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Protection], [HitDamageUp], [EndBattle], [Vulnerable]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [EndBattle] = [턴 종료 시] / [Turn End]; [Vulnerable] = 취약 / Fragile
   EN: [WhenUse] Gain 5 [Protection]\n[WhenUse] Gain 10 [HitDamageUp] next turn\n[EndBattle] Gain 5 [Vulnerable] next turn unless Staggered
   PL: [WhenUse] Zyskuje: [Protection] 5\n[WhenUse] Zyskuje na następną turę: [HitDamageUp] 10\n[EndBattle] Jeśli nie jest w stanie przełamania, zyskuje na następną turę: [Vulnerable] 5
263. [Umiejętność wroga [951908] (ulepszenie 1) — nazwa] 재부팅 중...
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951908].levelList[level=1].name
   limit: do 40 znaków
   EN: Rebooting…
   PL: Ponowne uruchamianie…
264. [Umiejętność wroga [951909] (ulepszenie 1) — nazwa] 신규 전입 신고 처리
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951909].levelList[level=1].name
   limit: do 40 znaków
   EN: Processing Transfer Reg
   PL: Rejestracja nowego zameldowania
265. [Umiejętność wroga [951909] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n체력이 가장 많은 대상 공격\n[WhenUse] [Charge] 전부 소모
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951909].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [WhenUse], [Charge]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [CantDuel]\n[CantChangeTarget]\nTargets the unit with the most HP\n[WhenUse] Consume all [Charge]
   PL: [CantDuel]\n[CantChangeTarget]\nAtakuje cel z najwyższym HP\n[WhenUse] Zużywa: [Charge] (cały)
266. [Umiejętność wroga [951909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Duress] 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność wroga [952101] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952101].levelList[level=1].name
   limit: do 40 znaków
   EN: Clap
   PL: Klaśnięcie
268. [Umiejętność wroga [952101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 1 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 1
269. [Umiejętność wroga [952102] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952102].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful Clap
   PL: Potężne klaśnięcie
270. [Umiejętność wroga [952102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 3 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 3
271. [Umiejętność wroga [952103] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952103].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Whip
   PL: Smagnięcie ogonem
272. [Umiejętność wroga [952103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
273. [Umiejętność wroga [952103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 3 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 3
274. [Umiejętność wroga [952104] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952104].levelList[level=1].name
   limit: do 40 znaków
   EN: Pressing Sac
   PL: Ucisk worka
275. [Umiejętność wroga [952104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [952105] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood Cannon
   PL: Krwawe działo
277. [Umiejętność wroga [952105] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
278. [Umiejętność wroga [952105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [952105] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +50%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target has a negative effect, deal +50% damage
   PL: Jeśli cel ma negatywny efekt: obrażenia +50%
280. [Umiejętność wroga [952105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 20 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 20 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 20
281. [Umiejętność wroga [952106] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952106].levelList[level=1].name
   limit: do 40 znaków
   EN: Clotting
   PL: Krzepnięcie
282. [Umiejętność wroga [952106] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952106].levelList[level=1].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [952106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [952106] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상에게 부정적인 효과가 있으면, 피해량 +100%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target has a negative effect, deal +100% damage
   PL: Jeśli cel ma negatywny efekt: obrażenia +100%
285. [Umiejętność wroga [952106] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 30 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952106].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 30 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 30
286. [Umiejętność wroga [952201] (ulepszenie 1) — nazwa] 기괴한 눈동자
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952201].levelList[level=1].name
   limit: do 40 znaków
   EN: Eerie Eyes
   PL: Upiorne oczy
287. [Umiejętność wroga [952201] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AggressiveBokgak]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AggressiveBokgak] = 본능 / Instincts
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 1 [AggressiveBokgak]
   PL: [WhenUse] Jeśli Poczytalność celu jest poniżej 0: moc bazowa +2\n[WhenUse] Zyskuje: [AggressiveBokgak] 1
288. [Umiejętność wroga [952201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 7
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [952201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 7
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [952202] (ulepszenie 1) — nazwa] 어설픈 모방
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952202].levelList[level=1].name
   limit: do 40 znaków
   EN: Imperfect Imitation
   PL: Nieudolne naśladownictwo
291. [Umiejętność wroga [952202] (ulepszenie 1) — opis] 피격 당한 공격을 모방하여 사용\n[WhenUse] 대상에게 정신력 피해 10\n[WhenUse] [AggressiveBokgak] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952202].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AggressiveBokgak]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AggressiveBokgak] = 본능 / Instincts
   EN: Copies a Skill that hit this unit\n[WhenUse] Deal 10 SP damage\n[WhenUse] Gain 2 [AggressiveBokgak]
   PL: Naśladuje otrzymany cios i go używa\n[WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności\n[WhenUse] Zyskuje: [AggressiveBokgak] 2
292. [Umiejętność wroga [952203] (ulepszenie 1) — nazwa] 껍데기 고치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952203].levelList[level=1].name
   limit: do 40 znaków
   EN: Adjust Shell
   PL: Poprawienie skorupy
293. [Umiejętność wroga [952203] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952203].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AggressiveBokgak], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AggressiveBokgak] = 본능 / Instincts; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 5 [AggressiveBokgak]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli Poczytalność celu jest poniżej 0: moc bazowa +2\n[WhenUse] Zyskuje: [AggressiveBokgak] 5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
294. [Umiejętność wroga [952203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [952203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 피해 7
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [952204] (ulepszenie 1) — nazwa] 뼈 폭발
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952204].levelList[level=1].name
   limit: do 40 znaków
   EN: Bone Blast
   PL: Wybuch kości
297. [Umiejętność wroga [952204] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952204].levelList[level=1].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność wroga [952204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
299. [Umiejętność wroga [952204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10
300. [Umiejętność wroga [952301] (ulepszenie 1) — nazwa] 기괴한 눈동자
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952301].levelList[level=1].name
   (powtórzenie elementu 286 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [952301] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952301].levelList[level=1].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [952301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [952301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność wroga [952302] (ulepszenie 1) — nazwa] 어설픈 모방
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952302].levelList[level=1].name
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [952302] (ulepszenie 1) — opis] 피격 당한 공격을 모방하여 사용\n[WhenUse] 대상에게 정신력 피해 10\n[WhenUse] [AggressiveBokgak] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952302].levelList[level=1].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [952303] (ulepszenie 1) — nazwa] 껍데기 고치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952303].levelList[level=1].name
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność wroga [952303] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952303].levelList[level=1].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [952303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [952303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [952304] (ulepszenie 1) — nazwa] 뼈 폭발
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952304].levelList[level=1].name
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność wroga [952304] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952304].levelList[level=1].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [952304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 298 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [952304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność wroga [952401] (ulepszenie 1) — nazwa] 돌격
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952401].levelList[level=1].name
   limit: do 40 znaków
   EN: Raid
   PL: Szturm
315. [Umiejętność wroga [952401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 3+ [Vibration], Coin Power +1
   PL: [WhenUse] Jeśli [Vibration] celu wynosi co najmniej 3: moc monety +1
316. [Umiejętność wroga [952401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
317. [Umiejętność wroga [952401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [952401] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [952402] (ulepszenie 1) — nazwa] 표적 무력화
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952402].levelList[level=1].name
   limit: do 40 znaków
   EN: Neutralize Target
   PL: Obezwładnienie celu
320. [Umiejętność wroga [952402] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952402].levelList[level=1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [952402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vibration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vibration] 3
322. [Umiejętność wroga [952402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
323. [Umiejętność wroga [952403] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952403].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate HP Bullet
   PL: Aktywacja pocisków HP
324. [Umiejętność wroga [952403] (ulepszenie 1) — opis] [WhenUse] 체력 20 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 20 HP
   PL: [WhenUse] Odzyskuje 20 pkt HP
325. [Umiejętność wroga [952404] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952404].levelList[level=1].name
   limit: do 40 znaków
   EN: Takedown
   PL: Pacyfikacja
326. [Umiejętność wroga [952404] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration]이 4 이상이면, 기본 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 4+ [Vibration], Base Power +2
   PL: [WhenUse] Jeśli [Vibration] celu wynosi co najmniej 4: moc bazowa +2
327. [Umiejętność wroga [952404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
328. [Umiejętność wroga [952501] (ulepszenie 1) — nazwa] HP탄 활성화
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952501].levelList[level=1].name
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [952501] (ulepszenie 1) — opis] [WhenUse] 체력 20 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952501].levelList[level=1].desc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [952502] (ulepszenie 1) — nazwa] 방호
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952502].levelList[level=1].name
   limit: do 40 znaków
   EN: Shelter
   PL: Osłona
331. [Umiejętność wroga [952502] (ulepszenie 1) — opis] [WinDuel] 무작위 아군 2명에게 다음 턴에 [ResultEnhancement] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [ResultEnhancement]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [WinDuel] Apply 1 [ResultEnhancement] to 2 random allies next turn
   PL: [WinDuel] Nakłada na 2 losowych sojuszników na następną turę: [ResultEnhancement] 1
332. [Umiejętność wroga [952503] (ulepszenie 1) — nazwa] 엄호
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952503].levelList[level=1].name
   limit: do 40 znaków
   EN: Cover
   PL: Osłona
333. [Umiejętność wroga [952503] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 무작위 아군 1명에게 다음 턴에 [Protection] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Apply 2 [Protection] to 1 random other ally next turn
   PL: [WhenUse] Nakłada na 1 losowego sojusznika (prócz siebie) na następną turę: [Protection] 2
334. [Umiejętność wroga [952503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 1
335. [Umiejętność wroga [952601] (ulepszenie 1) — nazwa] 출입 금지
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952601].levelList[level=1].name
   limit: do 40 znaków
   EN: Do Not Enter
   PL: Wstęp wzbroniony
336. [Umiejętność wroga [952601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 4 이상이면, 기본 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 4+ [Burst], Base Power +2
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 4: moc bazowa +2
337. [Umiejętność wroga [952601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Umiejętność wroga [952602] (ulepszenie 1) — nazwa] 진압
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952602].levelList[level=1].name
   limit: do 40 znaków
   EN: Subdue
   PL: Pacyfikacja
339. [Umiejętność wroga [952602] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 3당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Coin Power +1 for every 3 [Burst] on target (max 2)
   PL: [WhenUse] Moc monety +1 za każde 3 pkt efektu [Burst] celu (maks. 2)
340. [Umiejętność wroga [952602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
341. [Umiejętność wroga [952602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [952603] (ulepszenie 1) — nazwa] 출입 차단
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952603].levelList[level=1].name
   limit: do 40 znaków
   EN: Forbid Entry
   PL: Odcięcie wejścia
343. [Umiejętność wroga [952603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 3당, 코인 위력 +1 (최대 2)\n[DefeatDuel] 체력 10 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 3 [Burst] on target (max 2)\n[DefeatDuel] Heal 10 HP
   PL: [WhenUse] Moc monety +1 za każde 3 pkt efektu [Burst] celu (maks. 2)\n[DefeatDuel] Odzyskuje 10 pkt HP
344. [Umiejętność wroga [952603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
345. [Umiejętność wroga [952603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [952603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] ([Burst] X [Burst] 횟수)만큼 체력 피해. 대상의 [Burst] 전부 소모
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Deal ([Burst] x [Burst] Count) HP damage, then consume all [Burst] on target
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje obrażenia HP równe ([Burst] x licznik efektu [Burst]). Usuwa cały efekt [Burst] celu
347. [Umiejętność wroga [952701] (ulepszenie 1) — nazwa] 거수자 발견
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952701].levelList[level=1].name
   limit: do 40 znaków
   EN: Suspicious Individuals
   PL: Wykryto OPZ
348. [Umiejętność wroga [952701] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 기본 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 3+ [Burst], Base Power +2
   PL: [WhenUse] Jeśli [Burst] celu wynosi co najmniej 3: moc bazowa +2
349. [Umiejętność wroga [952701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [952702] (ulepszenie 1) — nazwa] 제압
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952702].levelList[level=1].name
   limit: do 40 znaków
   EN: Restrain
   PL: Obezwładnienie
351. [Umiejętność wroga [952702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]이 3 이상이면, 기본 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952702].levelList[level=1].desc
   (powtórzenie elementu 348 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [952702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [952702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [952703] (ulepszenie 1) — nazwa] 거수자 차단
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].name
   limit: do 40 znaków
   EN: No Trespassing
   PL: Blokada OPZ
355. [Umiejętność wroga [952703] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격\n[WhenUse] 대상에게 [Burst]이 있다면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the unit with the most HP\n[WhenUse] If target has [Burst], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje najpierw cel z najwyższym HP\n[WhenUse] Jeśli cel ma efekt [Burst]: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
356. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 2, efekt 2 — opis] 1코인이 앞면이면 피해량 +10%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: If Coin 1 lands Heads, deal +10% damage
   PL: Jeśli moneta 1 wypadnie orłem: obrażenia +10%
360. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
361. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 3, efekt 2 — opis] 2코인이 앞면이라면 피해량 +10%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: If Coin 2 lands Heads, deal +10% damage
   PL: Jeśli moneta 2 wypadnie orłem: obrażenia +10%
363. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 4, efekt 2 — opis] 2, 3코인이 앞면이라면 피해량 +30%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: If Coins 2 & 3 land Heads, deal +30% damage
   PL: Jeśli monety 2 i 3 wypadną orłem: obrażenia +30%
366. [Umiejętność wroga [952703] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] ([Burst] X [Burst] 횟수)만큼 체력 피해. 대상의 [Burst] 전부 소모
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal ([Burst] x [Burst] Count) HP damage, then consume all [Burst] on target
   PL: [OnSucceedAttack] Zadaje obrażenia HP równe ([Burst] x licznik efektu [Burst]). Usuwa cały efekt [Burst] celu
367. [Umiejętność wroga [952801] (ulepszenie 1) — nazwa] 거친 할퀴기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952801].levelList[level=1].name
   limit: do 40 znaków
   EN: Violent Scratch
   PL: Dzikie drapanie
368. [Umiejętność wroga [952801] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 3+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1
369. [Umiejętność wroga [952801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
370. [Umiejętność wroga [952801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [952801] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952801].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność wroga [952802] (ulepszenie 1) — nazwa] 광적인 돌진
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952802].levelList[level=1].name
   limit: do 40 znaków
   EN: Rabid Ram
   PL: Szaleńczy taran
373. [Umiejętność wroga [952802] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Prioritizes targets with the least HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1
374. [Umiejętność wroga [952802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Umiejętność wroga [952802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [952803] (ulepszenie 1) — nazwa] 갈기갈기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear Apart
   PL: Na strzępy
377. [Umiejętność wroga [952803] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the unit with the least HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 3: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
378. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3
380. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
382. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
384. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Umiejętność wroga [952803] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [952804] (ulepszenie 1) — nazwa] 광폭한 추격
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952804].levelList[level=1].name
   limit: do 40 znaków
   EN: Furious Chase
   PL: Wściekły pościg
387. [Umiejętność wroga [952804] (ulepszenie 1) — opis] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration] 3당, 기본 위력 +2 (최대 4)
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952804].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Prioritizes targets with the least HP\n[WhenUse] Base Power +2 for every 3 [Laceration] on target (max 4)
   PL: Atakuje wroga z najniższym HP\n[WhenUse] Moc bazowa +2 za każde 3 pkt efektu [Laceration] celu (maks. 4)
388. [Umiejętność wroga [952804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 6 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +6 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +6)
389. [Umiejętność wroga [952804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +3)
390. [Umiejętność wroga [952805] (ulepszenie 1) — nazwa] 날 선 경계
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952805].levelList[level=1].name
   limit: do 40 znaków
   EN: Sharp Alertness
   PL: Wyostrzona czujność
391. [Umiejętność wroga [952805] (ulepszenie 1) — opis] [OnSucceedEvade] [AggressiveBokgak] 1 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952805].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [AggressiveBokgak]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [AggressiveBokgak] = 본능 / Instincts
   EN: [OnSucceedEvade] Gain 1 [AggressiveBokgak]
   PL: [OnSucceedEvade] Zyskuje: [AggressiveBokgak] 1
392. [Umiejętność wroga [952901] (ulepszenie 1) — nazwa] 휘감는 팔
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952901].levelList[level=1].name
   limit: do 40 znaków
   EN: Coiling Arms
   PL: Oplatające ramiona
393. [Umiejętność wroga [952901] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 2+ types of negative effects, Base Power +2
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +2
394. [Umiejętność wroga [952901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [952902] (ulepszenie 1) — nazwa] 똬리 틀기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952902].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
396. [Umiejętność wroga [952902] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 코인 위력 +1\n[DefeatDuel] [AggressiveBokgak] 1 잃음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952902].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [AggressiveBokgak]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [AggressiveBokgak] = 본능 / Instincts
   EN: [WhenUse] If target has 2+ types of negative effects, Coin Power +1\n[DefeatDuel] Lose 1 [AggressiveBokgak]
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc monety +1\n[DefeatDuel] Traci: [AggressiveBokgak] 1
397. [Umiejętność wroga [952902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 20 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20 HP
   PL: [OnSucceedAttack] Odzyskuje 20 pkt HP
398. [Umiejętność wroga [952902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
399. [Umiejętność wroga [952903] (ulepszenie 1) — nazwa] 양팔 휘두르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952903].levelList[level=1].name
   limit: do 40 znaków
   EN: Swinging Arms
   PL: Zamach obu ramion
400. [Umiejętność wroga [952903] (ulepszenie 1) — opis] 파괴된 팔의 수만큼 기본 위력 -1\n[WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 합 위력 +2
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952903].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Base Power -1 for every broken Arm\n[WhenUse] If target has 2+ types of negative effects, Clash Power +2
   PL: Moc bazowa -1 za każde zniszczone ramię\n[WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: siła starcia +2
401. [Umiejętność wroga [952903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność wroga [952903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
403. [Umiejętność wroga [952903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Umiejętność wroga [952904] (ulepszenie 1) — nazwa] 양팔 후려치기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952904].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrashing Arms
   PL: Smagnięcie obu ramion
405. [Umiejętność wroga [952904] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +2\n[DefeatDuel] [AggressiveBokgak] 1 잃음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952904].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [AggressiveBokgak]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [AggressiveBokgak] = 본능 / Instincts
   EN: [WhenUse] If target has 2+ types of negative effects, Base Power +2\n[DefeatDuel] Lose 1 [AggressiveBokgak]
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +2\n[DefeatDuel] Traci: [AggressiveBokgak] 1
406. [Umiejętność wroga [952904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
407. [Umiejętność wroga [952904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 5
408. [Umiejętność wroga [952905] (ulepszenie 1) — nazwa] 숨죽이기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952905].levelList[level=1].name
   limit: do 40 znaków
   EN: Held Breath
   PL: Wstrzymany oddech
409. [Umiejętność wroga [952905] (ulepszenie 1) — opis] [StartBattle] [AggressiveBokgak] 5 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [AggressiveBokgak]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AggressiveBokgak] = 본능 / Instincts
   EN: [StartBattle] Gain 5 [AggressiveBokgak]
   PL: [StartBattle] Zyskuje: [AggressiveBokgak] 5
410. [Umiejętność wroga [952906] (ulepszenie 1) — nazwa] 고통의 몸부림
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Writhing
   PL: Wijąc się z bólu
411. [Umiejętność wroga [952906] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3\n[WhenUse] 체력 12 소모. 다음 턴에 [Laceration] 5를 얻음\n[DefeatDuel] 기본 위력 -5\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has a negative effect, Base Power +3\n[WhenUse] Lose 12 HP; gain 5 [Laceration] next turn\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc bazowa +3\n[WhenUse] Zużywa 12 pkt HP. Zyskuje na następną turę: [Laceration] 5\n[DefeatDuel] Moc bazowa -5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
412. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Poison] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Poison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Poison] = 독 / Poison
   EN: [OnSucceedAttack] Inflict 3 [Poison]
   PL: [OnSucceedAttack] Nakłada: [Poison] 3
414. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Poison] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [Umiejętność wroga [952906] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Poison] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Umiejętność wroga [952907] (ulepszenie 1) — nazwa] 고통의 발악
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952907].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Struggle
   PL: Rzucając się z bólu
419. [Umiejętność wroga [952907] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +4\n[WhenUse] 체력 12 소모. 다음 턴에 자신의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952907].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has a negative effect, Base Power +4\n[WhenUse] Lose 12 HP; gain +3 [Laceration] Count next turn
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc bazowa +4\n[WhenUse] Zużywa 12 pkt HP. Zyskuje na następną turę: [Laceration] (licznik +3)
420. [Umiejętność wroga [952907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [952907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność wroga [953201] (ulepszenie 1) — nazwa] 깊은 찌르기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953201].levelList[level=1].name
   limit: do 40 znaków
   EN: Deep Thrust
   PL: Głębokie pchnięcie
423. [Umiejętność wroga [953201] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Nail]이 있으면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Nail]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [WhenUse] If target has [Nail], Coin Power +1
   PL: [WhenUse] Jeśli cel ma efekt [Nail]: moc monety +1
424. [Umiejętność wroga [953201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
425. [Umiejętność wroga [953202] (ulepszenie 1) — nazwa] 쥐어짐
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953202].levelList[level=1].name
   limit: do 40 znaków
   EN: The Gripping
   PL: Zaciśnięcie
426. [Umiejętność wroga [953202] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 대상에게 [Cromer_Target]를 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Cromer_Target]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Cromer_Target] = 쥐는 자의 주시 / Gaze of the One Who Grips
   EN: [StartBattle] Inflict [Cromer_Target] on target next turn
   PL: [StartBattle] Nakłada na cel na następną turę: [Cromer_Target]
427. [Umiejętność wroga [953202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [953203] (ulepszenie 1) — nazwa] 광소
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953203].levelList[level=1].name
   limit: do 40 znaków
   EN: Cackle
   PL: Szaleńczy śmiech
429. [Umiejętność wroga [953203] (ulepszenie 1) — opis] [WhenUse] 대상에게 정신력 피해 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Deal 10 SP damage
   PL: [WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności
430. [Umiejętność wroga [953203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Enhancement] 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Enhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttack] Gain 2 [Enhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Enhancement] 2
431. [Umiejętność wroga [953204] (ulepszenie 1) — nazwa] 죄악을 꿰뚫는 못
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].name
   limit: do 40 znaków
   EN: Sin-skewering Nail
   PL: Gwóźdź przebijający grzech
432. [Umiejętność wroga [953204] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Nail]이 있으면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].desc
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
433. [Umiejętność wroga [953204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 1 [Nail] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Nail] 1
434. [Umiejętność wroga [953204] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 433 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [Umiejętność wroga [953204] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [953204] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Nail] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953204].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Umiejętność wroga [953205] (ulepszenie 1) — nazwa] 정화
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].name
   limit: do 40 znaków
   EN: Purify
   PL: Oczyszczenie
438. [Umiejętność wroga [953205] (ulepszenie 1) — opis] [WhenUse] 대상 체력이 60% 미만이면 기본 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has less than 60% HP, Base Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli HP celu jest poniżej 60%: moc bazowa +2\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
439. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Nail] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] Inflict 1 [Nail]
   PL: [OnSucceedAttack] Nakłada: [Nail] 1
441. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Nail] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Nail] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [953205] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Nail]이 5이상 있으면, 흐트러짐 상태로 만들고 [Nail]을 없앰
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Nail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Nail] = N사의 못 / N Corp’s Nails
   EN: [OnSucceedAttack] If target has 5+ [Nail], Stagger them and remove the [Nail]
   PL: [OnSucceedAttack] Jeśli [Nail] celu wynosi co najmniej 5, wprawia w stan przełamania i usuwa: [Nail]
447. [Umiejętność wroga [953206] (ulepszenie 1) — nazwa] 처단할지어다!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953206].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shall Claim Your Life!
   PL: Wymierzę ci sprawiedliwość!
448. [Umiejętność wroga [953206] (ulepszenie 1) — opis] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953206].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Become Staggered
   PL: [DefeatDuel] Wpada w stan przełamania
449. [Umiejętność wroga [953206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamuje cel i nakłada na następną turę: Podatność 10
450. [Umiejętność wroga [953207] (ulepszenie 1) — nazwa] 가소로워
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953207].levelList[level=1].name
   limit: do 40 znaków
   EN: You Are Nothing
   PL: Żałosne
451. [Umiejętność wroga [953207] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953207].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Deal 5 SP damage
   PL: [OnSucceedEvade] Zadaje celowi 5 pkt obrażeń Poczytalności
452. [Umiejętność wroga [953301] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953301].levelList[level=1].name
   limit: do 40 znaków
   EN: Protoplast’s Wings
   PL: Skrzydła pierwszego człowieka
453. [Umiejętność wroga [953301] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +3
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has 2+ types of negative effects, Base Power +3
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +3
454. [Umiejętność wroga [953301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [953302] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953302].levelList[level=1].name
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [953302] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +3
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953302].levelList[level=1].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [953302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [953302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Umiejętność wroga [953303] (ulepszenie 1) — nazwa] 무구한 날개짓
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].name
   limit: do 40 znaków
   EN: Innocent Flutters
   PL: Niewinny trzepot
460. [Umiejętność wroga [953303] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has a negative effect, Coin Power +1
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc monety +1
461. [Umiejętność wroga [953303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
462. [Umiejętność wroga [953303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 4 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 4
463. [Umiejętność wroga [953303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 4 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Umiejętność wroga [953303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Umiejętność wroga [953304] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].name
   limit: do 40 znaków
   EN: Broken Wings
   PL: Złamane skrzydła
466. [Umiejętność wroga [953304] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has a negative effect, Base Power +3
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc bazowa +3
467. [Umiejętność wroga [953304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Umiejętność wroga [953304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Umiejętność wroga [953304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
470. [Umiejętność wroga [953304] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953304].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 2
471. [Umiejętność wroga [953305] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].name
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [953305] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [953305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [953305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [953305] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [953305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [953306] (ulepszenie 1) — nazwa] 격노한 날개짓
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].name
   limit: do 40 znaków
   EN: Enraged Flutters
   PL: Wściekły trzepot
478. [Umiejętność wroga [953306] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +3\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 2+ types of negative effects, Base Power +3\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli cel ma co najmniej 2 negatywne efekty: moc bazowa +3\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
479. [Umiejętność wroga [953306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [953306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [953306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [953306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [953307] (ulepszenie 1) — nazwa] 고결한 정화
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].name
   limit: do 40 znaków
   EN: Noble Purification
   PL: Szlachetne Oczyszczenie
484. [Umiejętność wroga [953307] (ulepszenie 1) — opis] [WhenUse] 대상에게 부정적인 효과가 있으면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has a negative effect, Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli cel ma negatywny efekt: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
485. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
488. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność wroga [953307] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność wroga [953308] (ulepszenie 1) — nazwa] 영예로운 쥐어짐
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].name
   limit: do 40 znaków
   EN: Honorable Grip
   PL: Zaszczytny ucisk
495. [Umiejętność wroga [953308] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 닳아있으면, 기본 위력 +2\n[WhenUse] 대상의 체력이 60% 미만이면 피해량 +80%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target isn't at full HP, Base Power +2\n[WhenUse] If target has less than 60% HP, deal +80% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli cel ma uszczuplone HP: moc bazowa +2\n[WhenUse] Jeśli HP celu jest poniżej 60%: obrażenia +80%\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
496. [Umiejętność wroga [953308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Umiejętność wroga [953308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 체력이 30% 미만이면 즉시 처치하고, 체력을 50 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] If target’s HP is below 30%, kill them and heal 50 HP
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli HP celu jest poniżej 30%, natychmiast go zabija i odzyskuje 50 pkt HP
498. [Umiejętność wroga [953308] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Enhancement]를 2 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Enhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttack] Gain 2 [Enhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Enhancement] 2
499. [Umiejętność wroga [953309] (ulepszenie 1) — nazwa] 참회하라!!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953309].levelList[level=1].name
   limit: do 40 znaków
   EN: Repent!!
   PL: Pokutuj!!
500. [Umiejętność wroga [953309] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 닳아있으면, 기본 위력 +2\n[WhenUse] 대상의 체력이 60% 미만이면 피해량 +80%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953309].levelList[level=1].desc
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Umiejętność wroga [953309] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953309].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Umiejętność wroga [953309] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953309].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [953309] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953309].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [953310] (ulepszenie 1) — nazwa] 온전한 살덩이
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953310].levelList[level=1].name
   limit: do 40 znaków
   EN: Peerless Flesh
   PL: Nienaruszone ciało
505. [Umiejętność wroga [953310] (ulepszenie 1) — opis] [StartBattle] 자신의 모든 부위에 [Protection] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953310].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] Apply 1 [Protection] to all of this unit's Parts
   PL: [StartBattle] Nakłada na wszystkie swoje części: [Protection] 1
506. [Umiejętność wroga [953401] (ulepszenie 1) — nazwa] 설법
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953401].levelList[level=1].name
   limit: do 40 znaków
   EN: Expound Sutras
   PL: Głoszenie Dharmy
507. [Umiejętność wroga [953401] (ulepszenie 1) — opis] [WhenUse] 자신을 제외한 아군 1명에게 [Enhancement] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Enhancement]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [WhenUse] Apply 2 [Enhancement] to 1 other ally
   PL: [WhenUse] Nakłada na 1 sojusznika (prócz siebie): [Enhancement] 2
508. [Umiejętność wroga [953401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 무작위 아군 1명에게 [AttackDmgUp] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Apply 2 [AttackDmgUp] to a random ally next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na 1 losowego sojusznika: [AttackDmgUp] 2
509. [Umiejętność wroga [953402] (ulepszenie 1) — nazwa] 마하수리
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953402].levelList[level=1].name
   limit: do 40 znaków
   EN: Mahāsrī
   PL: Mahāsrī
510. [Umiejętność wroga [953402] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Protection] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Apply 3 [Protection] next turn
   PL: [WhenUse] Nakłada na następną turę: [Protection] 3
511. [Umiejętność wroga [953403] (ulepszenie 1) — nazwa] 사바하
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953403].levelList[level=1].name
   limit: do 40 znaków
   EN: Svāhā
   PL: Svāhā
512. [Umiejętność wroga [953403] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [AttackDmgUp] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953403].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [AttackDmgUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [WhenUse] Apply 3 [AttackDmgUp] next turn
   PL: [WhenUse] Nakłada na następną turę: [AttackDmgUp] 3
513. [Umiejętność wroga [953404] (ulepszenie 1) — nazwa] 반야바라밀
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953404].levelList[level=1].name
   limit: do 40 znaków
   EN: Prajñāpāramitā
   PL: Prajñāpāramitā
514. [Umiejętność wroga [953404] (ulepszenie 1) — opis] [CantIdentify]\n[Cycle]가 가장 높은 대상에게 사용\n대상의 [Cycle]당 +2%\n[Cycle]가 없는 대상에게는 피해량 -50%
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953404].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Cycle]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Cycle] = 업보 / Karma
   EN: [CantIdentify]\nTargets the unit with the most [Cycle]\nDeal +2% damage for every [Cycle] on target\nIf target has no [Cycle], deal -50% damage
   PL: [CantIdentify]\nUżywa na celu z największym efektem [Cycle]\n+2% za każdy punkt efektu [Cycle] celu\nObrażenia zadawane celom bez efektu [Cycle] -50%
515. [Umiejętność wroga [953404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Umiejętność wroga [953404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [Cycle]가 있으면 [Cycle] 50 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Cycle]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Cycle] = 업보 / Karma
   EN: [OnSucceedAttack] If target has [Cycle], inflict 50 [Cycle]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Cycle], nakłada: [Cycle] 50
517. [Umiejętność wroga [953405] (ulepszenie 1) — nazwa] 참선
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953405].levelList[level=1].name
   limit: do 40 znaków
   EN: Dhyāna
   PL: Medytacja zen
518. [Umiejętność wroga [953405] (ulepszenie 1) — opis] [WinDuel] 자신에게 부여된 부정적 효과를 절반으로 감소시킴
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Halve negative status effects on this unit
   PL: [WinDuel] Zmniejsza o połowę negatywne efekty na sobie
519. [Umiejętność wroga [953405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Umiejętność wroga [953406] (ulepszenie 1) — nazwa] 강제공양
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953406].levelList[level=1].name
   limit: do 40 znaków
   EN: Compulsory Offering
   PL: Przymusowa ofiara
521. [Umiejętność wroga [953406] (ulepszenie 1) — opis] [DefeatDuel] 자신을 제외한 무작위 아군 1명에게 [Cycle] 20 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [Cycle]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Cycle] = 업보 / Karma
   EN: [DefeatDuel] Inflict 20 [Cycle] on 1 random other ally
   PL: [DefeatDuel] Nakłada na 1 losowego sojusznika (prócz siebie): [Cycle] 20
522. [Umiejętność wroga [953406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Cycle]를 20 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Cycle]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Cycle] = 업보 / Karma
   EN: [OnSucceedAttack] Inflict 20 [Cycle]
   PL: [OnSucceedAttack] Nakłada: [Cycle] 20
523. [Umiejętność wroga [953407] (ulepszenie 1) — nazwa] 죽비타작
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953407].levelList[level=1].name
   limit: do 40 znaków
   EN: Sluggard Waker
   PL: Chłosta kołatką
524. [Umiejętność wroga [953407] (ulepszenie 1) — opis] [DefeatDuel] 자신을 제외한 무작위 아군 1명에게 [Cycle] 20 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953407].levelList[level=1].desc
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Umiejętność wroga [953407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Cycle]를 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Cycle]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Cycle] = 업보 / Karma
   EN: [OnSucceedAttack] Inflict 10 [Cycle]
   PL: [OnSucceedAttack] Nakłada: [Cycle] 10
526. [Umiejętność wroga [953407] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Cycle]를 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953407].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Umiejętność wroga [953501] (ulepszenie 1) — nazwa] 만트라
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953501].levelList[level=1].name
   limit: do 40 znaków
   EN: Mantra
   PL: Mantra
528. [Umiejętność wroga [953501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 무작위 속성의 E.G.O 자원을 3개 제거
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove 3 E.G.O resources of a random Affinity
   PL: [OnSucceedAttack] Usuwa 3 zasoby E.G.O losowego typu
529. [Umiejętność wroga [953501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 무작위 속성의 E.G.O 자원을 3개 제거
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [Umiejętność wroga [953502] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953502].levelList[level=1].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Umiejętność wroga [953502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
532. [Umiejętność wroga [953503] (ulepszenie 1) — nazwa] ...씻어내노라
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953503].levelList[level=1].name
   limit: do 40 znaków
   EN: …Be Cleansed
   PL: …Zostańcie obmyci
533. [Umiejętność wroga [953503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
534. [Umiejętność wroga [953504] (ulepszenie 1) — nazwa] 이단 단죄
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953504].levelList[level=1].name
   limit: do 40 znaków
   EN: Inquisitional Retribution
   PL: Potępienie herezji
535. [Umiejętność wroga [953504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność wroga [953601] (ulepszenie 1) — nazwa] 날렵하게~
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953601].levelList[level=1].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [953601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [PlusCoinValueDown] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [953602] (ulepszenie 1) — nazwa] 파냐타 파티~!
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953602].levelList[level=1].name
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [953602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [PlusCoinValueDown] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PlusCoinValueDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop
   EN: [OnSucceedAttack] Inflict 2 [PlusCoinValueDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [PlusCoinValueDown] 2
540. [Umiejętność wroga [953602] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953602].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
541. [Umiejętność wroga [953701] (ulepszenie 1) — nazwa] 육체 파동
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953701].levelList[level=1].name
   limit: do 40 znaków
   EN: Flesh Surge
   PL: Fala ciała
542. [Umiejętność wroga [953701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 402 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Umiejętność wroga [953702] (ulepszenie 1) — nazwa] 정신 장악
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953702].levelList[level=1].name
   limit: do 40 znaków
   EN: Dominate Mind
   PL: Zawładnięcie umysłem
544. [Umiejętność wroga [953702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction1bokgak] Pasywka wroga: Passives_Abnormality_Refraction1BokGak
- plik gry: `Passives_Abnormality_Refraction1BokGak.json`

545. [[refraction1bokgak] Pasywka wroga [950101] — nazwa] 기억된 강화 육체
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=950101].name
   limit: do 40 znaków
   EN: Reminisced Augmentation
   PL: Zapamiętane wzmocnione ciało
546. [[refraction1bokgak] Pasywka wroga [950101] — opis] 턴 시작 시 자신의 체력이 50% 미만이면, 최대 체력의 20% 회복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=950101].desc
   limit: do 120 znaków
   EN: Turn Start: At less than 50% HP, heal 20% HP
   PL: Jeśli na początku tury własne HP jest poniżej 50%, odzyskuje 20% maks. HP
547. [[refraction1bokgak] Pasywka wroga [950901] — nazwa] 파티 타임
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=950901].name
   limit: do 40 znaków
   EN: Hora de Fiesta
   PL: Czas na imprezę
548. [[refraction1bokgak] Pasywka wroga [950901] — opis] 턴 시작 시 자신의 체력이 50% 미만이면, [Enhancement] 1, [Endurance] 1 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=950901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Endurance]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Endurance] = 수비 위력 증가 / Defense Power Up
   EN: Turn Start: at less than 50% HP, gain 1 [Enhancement] and 1 [Endurance]
   PL: Jeśli na początku tury własne HP jest poniżej 50%, zyskuje: [Enhancement] 1, [Endurance] 1
549. [[refraction1bokgak] Pasywka wroga [951001] — nazwa] 푸른 진액
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951001].name
   limit: do 40 znaków
   EN: Blue Resin
   PL: Niebieska żywica
550. [[refraction1bokgak] Pasywka wroga [951001] — opis] 눈 부위 파괴 시, 정신력이 가장 낮은 적 정신력 35 감소
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951001].desc
   limit: do 120 znaków
   EN: When an Eye Part breaks, the enemy with the least SP loses 35 SP
   PL: Po zniszczeniu oka Poczytalność wroga z najniższą Poczytalnością -35
551. [[refraction1bokgak] Pasywka wroga [951701] — nazwa] 고귀한 희생있도다
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951701].name
   limit: do 40 znaków
   EN: Noble be Thy Sacrifice
   PL: Szlachetna to ofiara
552. [[refraction1bokgak] Pasywka wroga [951701] — opis] 아군 사망 시, 다음 턴에 [Enhancement] 1 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: When an ally dies, gain 1 [Enhancement] next turn
   PL: Po śmierci sojusznika zyskuje na następną turę: [Enhancement] 1
553. [[refraction1bokgak] Pasywka wroga [951702] — nazwa] 처단의 기쁨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951702].name
   limit: do 40 znaków
   EN: Joy of Execution
   PL: Radość egzekucji
554. [[refraction1bokgak] Pasywka wroga [951702] — opis] 적 처치 시, 다음 턴에 [AttackDmgUp] 2 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951702].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: On Kill, gain 2 [AttackDmgUp] next turn
   PL: Po zabiciu wroga zyskuje na następną turę: [AttackDmgUp] 2
555. [[refraction1bokgak] Pasywka wroga [951703] — nazwa] 두드릴지라
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951703].name
   limit: do 40 znaków
   EN: Thou Shalt Hammer
   PL: Będziesz kuć
556. [[refraction1bokgak] Pasywka wroga [951703] — opis] 턴 시작 시 자신에게 [Assemble]이 있으면, [AttackDmgUp] 5 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951703].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Assemble], [AttackDmgUp]
   znaczenie tagów: [Assemble] = 광신 / Fanatic; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: If this unit has [Assemble], gain 5 [AttackDmgUp]
   PL: Jeśli na początku tury ma efekt [Assemble], zyskuje: [AttackDmgUp] 5
557. [[refraction1bokgak] Pasywka wroga [951801] — nazwa] 피뢰침
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951801].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
558. [[refraction1bokgak] Pasywka wroga [951801] — opis] 전봇대 피격 시, 이번 턴에 [ElectricShock] 2 부여\n자신의 [DogThunder]가 5 이상이면, 다음 턴부터 부위마다 피격 시 이번 턴에 [ElectricShock] 3 부여 ([DogThunder]가 0이 되기전까지 지속)\n나태 속성 공격에 피격 시 [ElectricShock] 부여량이 절반으로 감소 (소수점올림)
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951801].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [ElectricShock], [DogThunder]
   znaczenie tagów: [ElectricShock] = 감전 / Shock; [DogThunder] = 번개 / Lightning
   EN: When the Telephone Pole is hit, inflict 2 [ElectricShock] on the attacker this turn.\nAt 5+ [DogThunder], all Parts will inflict 3 [ElectricShock] on the attacker, starting next turn.\n(Lasts until [DogThunder] reaches 0.)\nWhen hit by a Sloth attack, the amount of [ElectricShock] inflicted is halved. (rounded up)
   PL: Po przyjęciu ciosu przez Słup Telegraficzny nakłada w tej turze: [ElectricShock] 2\nGdy [DogThunder] na sobie wynosi co najmniej 5, od następnej tury po przyjęciu ciosu przez dowolną część nakłada w tej turze: [ElectricShock] 3 (aż [DogThunder] spadnie do 0)\nPo ciosie od ataku typu Lenistwo nakładane [ElectricShock] maleje o połowę (z zaokrągleniem w górę)
559. [[refraction1bokgak] Pasywka wroga [951802] — nazwa] 번개
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951802].name
   limit: do 40 znaków
   EN: Lightning
   PL: Błyskawica
560. [[refraction1bokgak] Pasywka wroga [951802] — opis] 전봇대가 파괴되지 않았으면 공격 종료 시, [DogThunder] 1 얻음\n전봇대 피격 시, [DogThunder] 1 소모
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951802].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DogThunder]
   znaczenie tagów: [DogThunder] = 번개 / Lightning
   EN: While the Telephone Pole isn’t broken, gain 1 [DogThunder] after an attack\nWhenever the Telephone Pole is hit by an attack, lose 1 [DogThunder]
   PL: Jeśli Słup Telegraficzny nie jest zniszczony, po ataku zyskuje: [DogThunder] 1\nPo przyjęciu ciosu przez Słup Telegraficzny zużywa: [DogThunder] 1
561. [[refraction1bokgak] Pasywka wroga [951803] — nazwa] 부서지는 파편
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951803].name
   limit: do 40 znaków
   EN: Breaking Pieces
   PL: Kruszące się odłamki
562. [[refraction1bokgak] Pasywka wroga [951803] — opis] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951803].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DogThunder]
   znaczenie tagów: [DogThunder] = 번개 / Lightning
   EN: When the telephone pole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: Jeśli Słup Telegraficzny jest przełamany lub zniszczony, [DogThunder] spada do 0, a wszystkie umiejętności ataku Zaułkowego Psa Stróżującego w tej turze są anulowane
563. [[refraction1bokgak] Pasywka wroga [951901] — nazwa] 마을 견학 캠페인 시작
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951901].name
   limit: do 40 znaków
   EN: Initiating Town Tour
   PL: Start zwiedzania miasteczka
564. [[refraction1bokgak] Pasywka wroga [951901] — opis] 턴 시작 시 [Charge] 횟수가 10 이상이면, 패턴 변경
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn Start: At 10+ [Charge] Count, gain a new pattern
   PL: Jeśli na początku tury [Charge] ma licznik co najmniej 10, zmienia się schemat
565. [[refraction1bokgak] Pasywka wroga [952001] — nazwa] 파손 감지!
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952001].name
   limit: do 40 znaków
   EN: Damage Detected!
   PL: Wykryto uszkodzenie!
566. [[refraction1bokgak] Pasywka wroga [952001] — opis] 사망 시, kqe-1j-23가 100 피해를 받고, 다음 턴에 흐트러짐 상태가 되며, 이번 전투동안 [Duress]을 부여하는 스킬 사용 불가
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952001].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Duress]
   znaczenie tagów: [Duress] = 구속 / Captivity
   EN: On death, kqe-1j-23 takes 100 damage, becomes Staggered next turn, and is prohibited from using all Skills that inflict [Duress] for the rest of the Encounter
   PL: Po śmierci kqe-1j-23 otrzymuje 100 pkt obrażeń, w następnej turze wpada w stan przełamania i do końca walki nie może używać umiejętności nakładających efekt [Duress]
567. [[refraction1bokgak] Pasywka wroga [952101] — nazwa] 피주머니
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952101].name
   limit: do 40 znaków
   EN: Blood Sac
   PL: Bukłak Krwi
568. [[refraction1bokgak] Pasywka wroga [952101] — opis] [BloodPocket]가 있으면, 몸통의 분노 내성 -50%, 우울 내성 +50%
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952101].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [BloodPocket]
   znaczenie tagów: [BloodPocket] = 피주머니 / Blood Sac
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -50%\n- The Body's Gloom Resist. +50%
   PL: Jeśli ma efekt [BloodPocket]: odporność Tułowia na Gniew -50%, na Przygnębienie +50%
569. [[refraction1bokgak] Pasywka wroga [952102] — nazwa] 물주머니
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952102].name
   limit: do 40 znaków
   EN: Fluid Sac
   PL: Wodny Pęcherz
570. [[refraction1bokgak] Pasywka wroga [952102] — opis] [WaterPocket]가 있으면, (수치 x 20)만큼 본체 체력 회복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952102].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WaterPocket]
   znaczenie tagów: [WaterPocket] = 물주머니 / Fluid Sac
   EN: If this unit has [WaterPocket], heal its Core by (Stack x 20)
   PL: Jeśli ma efekt [WaterPocket], odzyskuje HP Korpusu równe (wartość x 20)
571. [[refraction1bokgak] Pasywka wroga [952201] — nazwa] 맥동하는 팔
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952201].name
   limit: do 40 znaków
   EN: Pulsating Arms
   PL: Pulsujące ramiona
572. [[refraction1bokgak] Pasywka wroga [952201] — opis] 턴 시작 시 [AggressiveBokgak]만큼 [Enhancement]와 [Protection]를 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AggressiveBokgak], [Enhancement], [Protection]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Protection] = 보호 / Protection
   EN: Turn Start: gain [Enhancement] and [Protection] by [AggressiveBokgak] Stack
   PL: Na początku tury zyskuje [Enhancement] i [Protection] o wartości efektu [AggressiveBokgak]
573. [[refraction1bokgak] Pasywka wroga [952202] — nazwa] 훼손당한 팔
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952202].name
   limit: do 40 znaków
   EN: Damaged Arms
   PL: Okaleczone ramiona
574. [[refraction1bokgak] Pasywka wroga [952202] — opis] 공격으로 피해를 1 이상 받으면 [AggressiveBokgak]을 1 잃음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AggressiveBokgak]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts
   EN: Lose 1 [AggressiveBokgak] whenever this unit takes 1+ damage from attacks
   PL: Po otrzymaniu co najmniej 1 pkt obrażeń od ataku traci: [AggressiveBokgak] 1
575. [[refraction1bokgak] Pasywka wroga [952203] — nazwa] 껍데기 회복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952203].name
   limit: do 40 znaków
   EN: Regenerating Shell
   PL: Odrastająca skorupa
576. [[refraction1bokgak] Pasywka wroga [952203] — opis] 한 턴 동안 공격으로 피해를 받지 않으면, 턴 종료 시 체력을 5% 회복하고, [AggressiveBokgak]을 1 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952203].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [AggressiveBokgak]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts
   EN: Turn End: if the unit didn’t take any damage from attacks during the turn, heal 5% HP and gain 1 [AggressiveBokgak]
   PL: Jeśli przez turę nie otrzyma obrażeń od ataku, na koniec tury odzyskuje 5% HP i zyskuje: [AggressiveBokgak] 1
577. [[refraction1bokgak] Pasywka wroga [952204] — nazwa] 광기에 찬 눈동자
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952204].name
   limit: do 40 znaków
   EN: Frantic Eyes
   PL: Oczy pełne szału
578. [[refraction1bokgak] Pasywka wroga [952204] — opis] [AggressiveBokgak]이 4 이상이면 공격적으로, 4 미만이면 방어적으로 스킬 패턴이 변경됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952204].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [AggressiveBokgak]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts
   EN: Behavior depends on the [AggressiveBokgak] Stack.\nUses aggressive Skills at 4+ [AggressiveBokgak], and becomes defensive at less than 4
   PL: Przy efekcie [AggressiveBokgak] co najmniej 4 układ umiejętności jest agresywny, poniżej 4 obronny
579. [[refraction1bokgak] Pasywka wroga [952401] — nazwa] HP탄
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952401].name
   limit: do 40 znaków
   EN: HP Bullets
   PL: Pociski HP
580. [[refraction1bokgak] Pasywka wroga [952401] — opis] 턴 시작 시 체력 15 회복\n체력이 50% 미만이면 체력 15 추가 회복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: heal 15 HP\nAt less than 50% HP, heal 15 additional HP
   PL: Na początku tury odzyskuje 15 pkt HP\nPrzy HP poniżej 50% odzyskuje dodatkowo 15 pkt HP
581. [[refraction1bokgak] Pasywka wroga [952701] — nazwa] 과부하 HP탄
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952701].name
   limit: do 40 znaków
   EN: Overloaded HP Bullet
   PL: Przeciążony pocisk HP
582. [[refraction1bokgak] Pasywka wroga [952701] — opis] 턴 시작 시, [AttackDmgUp] 2, [Vulnerable] 2 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: gain 2 [AttackDmgUp] and 2 [Vulnerable]
   PL: Na początku tury zyskuje: [AttackDmgUp] 2, [Vulnerable] 2
583. [[refraction1bokgak] Pasywka wroga [952702] — nazwa] HP 앰플 주입
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952702].name
   limit: do 40 znaków
   EN: HP Ampule Injection
   PL: Wstrzyknięcie ampułki HP
584. [[refraction1bokgak] Pasywka wroga [952702] — opis] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회, 흐트러짐 상태라면 흐트러짐 해제)
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952702].desc
   limit: do 160 znaków
   EN: Turn Start: If this unit's HP is not at full, heal 25% HP (max 3 times; recover from Stagger if this unit is Staggered)
   PL: Jeśli na początku tury brakuje HP, odzyskuje 25% maks. HP (maks. 3 razy; w stanie przełamania wychodzi z niego)
585. [[refraction1bokgak] Pasywka wroga [952801] — nazwa] 팽창된 공격성
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952801].name
   limit: do 40 znaków
   EN: Amplified Aggression
   PL: Wzbierająca agresja
586. [[refraction1bokgak] Pasywka wroga [952801] — opis] 피격 시 [AggressiveBokgak] 1을 얻음\n턴 종료 시 [AggressiveBokgak]이 4 이상이면 [Enrage] 상태가 됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [AggressiveBokgak], [Enrage]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts; [Enrage] = 광란 / Frenzy
   EN: When hit, gain 1 [AggressiveBokgak]\nTurn End: At 4+ [AggressiveBokgak], enter [Enrage] state
   PL: Po przyjęciu ciosu zyskuje: [AggressiveBokgak] 1\nJeśli na koniec tury [AggressiveBokgak] wynosi co najmniej 4, zyskuje: [Enrage]
587. [[refraction1bokgak] Pasywka wroga [952802] — nazwa] 광란
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952802].name
   limit: do 40 znaków
   EN: Frenzy
   PL: Szał
588. [[refraction1bokgak] Pasywka wroga [952802] — opis] [Enrage] 상태가 되면 [Enhancement] 3, [Vulnerable] 3을 얻고, 스킬 패턴이 변경되며, 피격 시 [AggressiveBokgak]을 얻지 않음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952802].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [Enrage], [Enhancement], [Vulnerable], [AggressiveBokgak]
   znaczenie tagów: [Enrage] = 광란 / Frenzy; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Vulnerable] = 취약 / Fragile; [AggressiveBokgak] = 본능 / Instincts
   EN: In the [Enrage] state, gain 3 [Enhancement] and 3 [Vulnerable], gain a new Skill pattern, and does not gain [AggressiveBokgak] when hit
   PL: Mając efekt [Enrage], zyskuje: [Enhancement] 3, [Vulnerable] 3, zmienia układ umiejętności i po przyjęciu ciosu nie zyskuje: [AggressiveBokgak]
589. [[refraction1bokgak] Pasywka wroga [952803] — nazwa] 일렁이는 분노
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952803].name
   limit: do 40 znaków
   EN: Shimmering Rage
   PL: Falujący gniew
590. [[refraction1bokgak] Pasywka wroga [952803] — opis] 체력이 50% 미만이면 매 턴마다 [Enrage] 상태가 됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enrage]
   znaczenie tagów: [Enrage] = 광란 / Frenzy
   EN: At less than 50% HP, enters [Enrage] every turn
   PL: Przy HP poniżej 50% co turę zyskuje: [Enrage]
591. [[refraction1bokgak] Pasywka wroga [952901] — nazwa] 썩어가는 피부
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952901].name
   limit: do 40 znaków
   EN: Rotting Skin
   PL: Gnijąca Skóra
592. [[refraction1bokgak] Pasywka wroga [952901] — opis] 턴 시작 시 체력이 50% 미만이면, 피격 시 공격자에게 [Poison] 3을 부여함
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Poison]
   znaczenie tagów: [Poison] = 독 / Poison
   EN: Turn Start: At less than 50% HP, when hit, inflict 3 [Poison] against the attacker
   PL: Jeśli na początku tury HP jest poniżej 50%, po przyjęciu ciosu nakłada na atakującego: [Poison] 3
593. [[refraction1bokgak] Pasywka wroga [952902] — nazwa] 허물 벗기
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952902].name
   limit: do 40 znaków
   EN: Molt
   PL: Linienie
594. [[refraction1bokgak] Pasywka wroga [952902] — opis] 파괴 후 1턴 뒤 다른 팔이 파괴되지 않았으면, 해당 팔과 동일한 체력으로 팔이 재생하고 재생한 체력 수치만큼 본체의 체력을 회복함\n\n양 팔이 파괴되면 스킬 패턴이 변경됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952902].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After this Part is broken, if the other Arm is not broken at the end of the following turn, this Part regenerates with the same HP as the other Arm; then, heal the Core by the amount of the regenerated Arm's HP\n\nWhen both Arms are broken, gain a new Skill pattern
   PL: Jeśli 1 turę po zniszczeniu ramienia drugie nie jest zniszczone, ramię odrasta z takim samym HP jak tamto, a Korpus odzyskuje HP równe odrośniętemu HP\n\nPo zniszczeniu obu ramion zmienia się układ umiejętności
595. [[refraction1bokgak] Pasywka wroga [952903] — nazwa] 고통의 몸부림
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952903].name
   (powtórzenie elementu 410 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [[refraction1bokgak] Pasywka wroga [952903] — opis] 매 턴마다 [Vulnerable] 5를 얻고, 모든 적에게 [Poison] 10을 부여함
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952903].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable], [Poison]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [Poison] = 독 / Poison
   EN: Gain 5 [Vulnerable] and inflict 10 [Poison] against all enemies every turn
   PL: Co turę zyskuje: [Vulnerable] 5 i nakłada na wszystkich wrogów: [Poison] 10
597. [[refraction1bokgak] Pasywka wroga [952904] — nazwa] 꿈틀거리는 본능
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952904].name
   limit: do 40 znaków
   EN: Wriggling Instincts
   PL: Wijący się instynkt
598. [[refraction1bokgak] Pasywka wroga [952904] — opis] [AggressiveBokgak] 수치가 4 이상이면 공격적으로, 0이면 방어적으로 스킬 패턴이 변경됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952904].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AggressiveBokgak]
   znaczenie tagów: [AggressiveBokgak] = 본능 / Instincts
   EN: Behavior depends on the [AggressiveBokgak] Stack.\nUses aggressive Skills at 4+ [AggressiveBokgak] Stack, and becomes defensive at 0
   PL: Przy wartości efektu [AggressiveBokgak] co najmniej 4 układ umiejętności jest agresywny, przy 0 obronny
599. [[refraction1bokgak] Pasywka wroga [953301] — nazwa] 넘치는 희열
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953301].name
   limit: do 40 znaków
   EN: Overflowing Ecstasy
   PL: Przelewająca się euforia
600. [[refraction1bokgak] Pasywka wroga [953301] — opis] 3턴 부터, 2턴마다 [Cromer_Ecstasy] 상태가 됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Cromer_Ecstasy]
   znaczenie tagów: [Cromer_Ecstasy] = 희열 / Ecstatic
   EN: Starting from turn 3, become [Cromer_Ecstasy] every 2 turns
   PL: Od 3. tury co 2 tury zyskuje: [Cromer_Ecstasy]
601. [[refraction1bokgak] Pasywka wroga [953302] — nazwa] 피어난 순수
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953302].name
   limit: do 40 znaków
   EN: Blooming Purity
   PL: Rozkwitła czystość
602. [[refraction1bokgak] Pasywka wroga [953302] — opis] 턴 종료 시 크로머의 본체 체력이 50% 미만이 되면 남은 턴동안 [Cromer_Madness] 상태가 됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953302].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Cromer_Madness]
   znaczenie tagów: [Cromer_Madness] = 순수 / Purity
   EN: Turn End: If Kromer’s main body is brought to less than 50% HP, she gains [Cromer_Madness] for the remaining turns
   PL: Jeśli na koniec tury HP Korpusu Kromer spadnie poniżej 50%, przez resztę tur ma efekt [Cromer_Madness]
603. [[refraction1bokgak] Pasywka wroga [953303] — nazwa] 무결한 육체
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953303].name
   limit: do 40 znaków
   EN: Flawless Flesh
   PL: Nieskazitelne ciało
604. [[refraction1bokgak] Pasywka wroga [953303] — opis] 팔 파괴 시 해당 부위가 [Reduction] 2를 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953303].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Reduction]
   znaczenie tagów: [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: When the Arm is broken, the Part gains 2 [Reduction]
   PL: Po zniszczeniu ramienia ta część zyskuje: [Reduction] 2
605. [[refraction1bokgak] Pasywka wroga [953401] — nazwa] 참선
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953401].name
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [[refraction1bokgak] Pasywka wroga [953401] — opis] 아군이 살아있으면, 턴 시작 시마다 [Protection] 10을 얻음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: If there are surviving allies, gain 10 [Protection] at every Turn Start
   PL: Póki żyje sojusznik, na początku każdej tury zyskuje: [Protection] 10
607. [[refraction1bokgak] Pasywka wroga [953402] — nazwa] 순환하는 업보
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953402].name
   limit: do 40 znaków
   EN: Cyclical Karma
   PL: Krążąca Karma
608. [[refraction1bokgak] Pasywka wroga [953402] — opis] 모든 캐릭터가 공격 적중시마다 [Cycle]를 10씩 공격 대상에게 옮김\n옮겨지는 [Cycle]는 1합 당 5만큼 증가함\n아군이 살아있는 동안에는 나는 비워내느니에게는 [Cycle]가 옮겨지지 않음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953402].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Cycle]
   znaczenie tagów: [Cycle] = 업보 / Karma
   EN: All units transfer 10 of their [Cycle] to their targets On Hit\n([Cycle] Stack transferred increases by 5 per Clash count)\n[Cycle] is not transferred to My Form Empties as long as its allies are alive
   PL: Każda postać przy każdym trafieniu przenosi na cel ataku: [Cycle] 10\nPrzenoszona ilość efektu [Cycle] rośnie o 5 za każde starcie\nDopóki żyją sojusznicy, [Cycle] nie przenosi się na Moją Postać, która się Opróżnia
609. [[refraction1bokgak] Pasywka wroga [953403] — nazwa] 무아
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953403].name
   limit: do 40 znaków
   EN: Anatman
   PL: Nie-ja
610. [[refraction1bokgak] Pasywka wroga [953403] — opis] 턴 시작 시 불상이 파괴된 상태면, 자신을 제외한 아군 1명에게 [Cycle] 30, [Vulnerable] 3을 부여하고, 스킬 패턴이 변경되고, 피아식별이 사라지는 무아 상태에 들어감
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953403].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [Cycle], [Vulnerable]
   znaczenie tagów: [Cycle] = 업보 / Karma; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: if the Mūrti is broken, apply 30 [Cycle] and 3 [Vulnerable] to a random other ally, gain a new Skill pattern, and enter an Indiscriminate mode of Anatman (Non-Self).
   PL: Jeśli na początku tury Posąg Buddy jest zniszczony, nakłada na 1 sojusznika (prócz siebie): [Cycle] 30, [Vulnerable] 3, zmienia układ umiejętności i wchodzi w stan nie-ja, w którym nie rozróżnia swoich od wrogów
611. [[refraction1bokgak] Pasywka wroga [953404] — nazwa] 변
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953404].name
   limit: do 40 znaków
   EN: Nirmāna
   PL: Przemiana
612. [[refraction1bokgak] Pasywka wroga [953404] — opis] 불상이 재생될 때마다, 불상의 최대 체력이 20% 상승함
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953404].desc
   limit: do 120 znaków
   EN: Whenever the Mūrti recovers, its Max HP increases by 20%.
   PL: Przy każdym odrodzeniu Posągu Buddy jego maks. HP rośnie o 20%
613. [[refraction1bokgak] Pasywka wroga [953501] — nazwa] 수복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953501].name
   limit: do 40 znaków
   EN: Bhaishajya
   PL: Odnowa
614. [[refraction1bokgak] Pasywka wroga [953501] — opis] 턴 시작 시, 체력 전체 회복
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953501].desc
   limit: do 120 znaków
   EN: Turn Start: fully heal HP
   PL: Na początku tury odzyskuje całe HP

## [refraction2] Wróg / część: Enemies_Refraction2
- plik gry: `Enemies_Refraction2.json`

615. [[refraction2] Wróg / część [8539] — nazwa] 굴절된 떠돌이 여우
   źródło: Enemies_Refraction2.json :: dataList[id=8539].name
   limit: do 40 znaków
   EN: Refracted Drifting Fox
   PL: Załamany Włóczęga Lis
616. [[refraction2] Wróg / część [8539] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8539].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
617. [[refraction2] Wróg / część [853901] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=853901].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
618. [[refraction2] Wróg / część [853901] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=853901].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
619. [[refraction2] Wróg / część [853902] — nazwa] 머리
   źródło: Enemies_Refraction2.json :: dataList[id=853902].name
   limit: do 40 znaków
   EN: Head
   PL: Głowa
620. [[refraction2] Wróg / część [853902] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=853902].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [[refraction2] Wróg / część [8540] — nazwa] 굴절된 낡은 우산
   źródło: Enemies_Refraction2.json :: dataList[id=8540].name
   limit: do 40 znaków
   EN: Refracted Old Umbrella
   PL: Załamany Stary Parasol
622. [[refraction2] Wróg / część [8540] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8540].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [[refraction2] Wróg / część [854001] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854001].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [[refraction2] Wróg / część [854001] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854001].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [[refraction2] Wróg / część [8541] — nazwa] 굴절된 충격 지네
   źródło: Enemies_Refraction2.json :: dataList[id=8541].name
   limit: do 40 znaków
   EN: Refracted Shock Centipede
   PL: Załamana Skolopendra Porażająca
626. [[refraction2] Wróg / część [8541] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8541].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [[refraction2] Wróg / część [854101] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854101].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [[refraction2] Wróg / część [854101] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854101].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [[refraction2] Wróg / część [854102] — nazwa] 머리
   źródło: Enemies_Refraction2.json :: dataList[id=854102].name
   (powtórzenie elementu 619 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [[refraction2] Wróg / część [854102] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854102].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [[refraction2] Wróg / część [8542] — nazwa] 굴절된 신사 요정
   źródło: Enemies_Refraction2.json :: dataList[id=8542].name
   limit: do 40 znaków
   EN: Refracted Fairy Gentleman
   PL: Załamany Wróżkowy Dżentelmen
632. [[refraction2] Wróg / część [8542] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8542].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [[refraction2] Wróg / część [854201] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854201].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [[refraction2] Wróg / część [854201] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854201].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [[refraction2] Wróg / część [854202] — nazwa] 왼팔
   źródło: Enemies_Refraction2.json :: dataList[id=854202].name
   limit: do 40 znaków
   EN: Left Arm
   PL: Lewe ramię
636. [[refraction2] Wróg / część [854202] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854202].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [[refraction2] Wróg / część [8543] — nazwa] 굴절된 요정주
   źródło: Enemies_Refraction2.json :: dataList[id=8543].name
   limit: do 40 znaków
   EN: Refracted Fairy Wine
   PL: Załamane Wróżkowe Wino
638. [[refraction2] Wróg / część [8543] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8543].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [[refraction2] Wróg / część [854301] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854301].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [[refraction2] Wróg / część [854301] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854301].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [[refraction2] Wróg / część [8544] — nazwa] 굴절된 누구도 울지 않도록
   źródło: Enemies_Refraction2.json :: dataList[id=8544].name
   limit: do 50 znaków
   EN: Refracted So That No One Will Cry
   PL: Załamane Aby Nikt Nie Płakał
642. [[refraction2] Wróg / część [8544] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8544].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [[refraction2] Wróg / część [854401] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854401].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [[refraction2] Wróg / część [854401] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854401].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [[refraction2] Wróg / część [854402] — nazwa] 오른팔
   źródło: Enemies_Refraction2.json :: dataList[id=854402].name
   limit: do 40 znaków
   EN: Right Arm
   PL: Prawe ramię
646. [[refraction2] Wróg / część [854402] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854402].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [[refraction2] Wróg / część [8545] — nazwa] 굴절된 키다리 요정
   źródło: Enemies_Refraction2.json :: dataList[id=8545].name
   limit: do 40 znaków
   EN: Refracted Fairy-Long-Legs
   PL: Załamana Wróżka-Długonóżka
648. [[refraction2] Wróg / część [8545] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8545].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [[refraction2] Wróg / część [854501] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854501].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [[refraction2] Wróg / część [854501] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854501].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [[refraction2] Wróg / część [854502] — nazwa] 왼팔
   źródło: Enemies_Refraction2.json :: dataList[id=854502].name
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [[refraction2] Wróg / część [854502] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854502].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [[refraction2] Wróg / część [854503] — nazwa] 머리
   źródło: Enemies_Refraction2.json :: dataList[id=854503].name
   (powtórzenie elementu 619 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [[refraction2] Wróg / część [854503] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854503].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [[refraction2] Wróg / część [8546] — nazwa] 굴절된 클로버
   źródło: Enemies_Refraction2.json :: dataList[id=8546].name
   limit: do 40 znaków
   EN: Refracted Clover
   PL: Załamana Koniczyna
656. [[refraction2] Wróg / część [8546] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8546].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [[refraction2] Wróg / część [854601] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854601].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [[refraction2] Wróg / część [854601] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854601].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [[refraction2] Wróg / część [8547] — nazwa] 굴절된 신사 요정
   źródło: Enemies_Refraction2.json :: dataList[id=8547].name
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [[refraction2] Wróg / część [8547] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8547].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[refraction2] Wróg / część [854701] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854701].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [[refraction2] Wróg / część [854701] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854701].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [[refraction2] Wróg / część [854702] — nazwa] 왼팔
   źródło: Enemies_Refraction2.json :: dataList[id=854702].name
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [[refraction2] Wróg / część [854702] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854702].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [[refraction2] Wróg / część [8548] — nazwa] 굴절된 요정주
   źródło: Enemies_Refraction2.json :: dataList[id=8548].name
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [[refraction2] Wróg / część [8548] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8548].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [[refraction2] Wróg / część [854801] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854801].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [[refraction2] Wróg / część [854801] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854801].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [[refraction2] Wróg / część [8549] — nazwa] 굴절된 요정초롱
   źródło: Enemies_Refraction2.json :: dataList[id=8549].name
   limit: do 40 znaków
   EN: Refracted Faelantern
   PL: Załamana Wróżkowa Latarnia
670. [[refraction2] Wróg / część [8549] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8549].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [[refraction2] Wróg / część [854901] — nazwa] 요정
   źródło: Enemies_Refraction2.json :: dataList[id=854901].name
   limit: do 40 znaków
   EN: Fairy
   PL: Wróżka
672. [[refraction2] Wróg / część [854901] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854901].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [[refraction2] Wróg / część [854902] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=854902].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [[refraction2] Wróg / część [854902] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=854902].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [[refraction2] Wróg / część [8550] — nazwa] 굴절된 길 잃은 승객
   źródło: Enemies_Refraction2.json :: dataList[id=8550].name
   limit: do 40 znaków
   EN: Refracted Wayward Passenger
   PL: Załamany Zabłąkany Pasażer
676. [[refraction2] Wróg / część [8550] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8550].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[refraction2] Wróg / część [855001] — nazwa] 왼쪽 칼날
   źródło: Enemies_Refraction2.json :: dataList[id=855001].name
   limit: do 40 znaków
   EN: Left Blade
   PL: Lewe ostrze
678. [[refraction2] Wróg / część [855001] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855001].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [[refraction2] Wróg / część [855002] — nazwa] 오른쪽 칼날
   źródło: Enemies_Refraction2.json :: dataList[id=855002].name
   limit: do 40 znaków
   EN: Right Blade
   PL: Prawe ostrze
680. [[refraction2] Wróg / część [855002] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855002].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [[refraction2] Wróg / część [8551] — nazwa] 굴절된 T사 징수직 3등급 직원
   źródło: Enemies_Refraction2.json :: dataList[id=8551].name
   limit: do 50 znaków
   EN: Refracted T Corp. Class 3 Collector
   PL: Załamany Poborca 3. klasy T Corp.
682. [[refraction2] Wróg / część [8551] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8551].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [[refraction2] Wróg / część [855101] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=855101].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [[refraction2] Wróg / część [855101] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855101].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [[refraction2] Wróg / część [8555] — nazwa] 굴절된 증기 운반 기계
   źródło: Enemies_Refraction2.json :: dataList[id=8555].name
   limit: do 50 znaków
   EN: Refracted Steam Transport Machine
   PL: Załamana Parowa Maszyna Transportowa
686. [[refraction2] Wróg / część [8555] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8555].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [[refraction2] Wróg / część [855501] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=855501].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [[refraction2] Wróg / część [855501] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855501].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [[refraction2] Wróg / część [855502] — nazwa] 증기총
   źródło: Enemies_Refraction2.json :: dataList[id=855502].name
   limit: do 40 znaków
   EN: Steam Blaster
   PL: Parowy Miotacz
690. [[refraction2] Wróg / część [855502] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855502].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [[refraction2] Wróg / część [8556] — nazwa] 굴절된 장미 표지판
   źródło: Enemies_Refraction2.json :: dataList[id=8556].name
   limit: do 40 znaków
   EN: Refracted Sign of Roses
   PL: Załamany Znak Róż
692. [[refraction2] Wróg / część [8556] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8556].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [[refraction2] Wróg / część [855601] — nazwa] 표지판
   źródło: Enemies_Refraction2.json :: dataList[id=855601].name
   limit: do 40 znaków
   EN: Signpost
   PL: Drogowskaz
694. [[refraction2] Wróg / część [855601] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855601].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [[refraction2] Wróg / część [855602] — nazwa] 살
   źródło: Enemies_Refraction2.json :: dataList[id=855602].name
   limit: do 40 znaków
   EN: Flesh
   PL: Ciało
696. [[refraction2] Wróg / część [855602] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855602].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [[refraction2] Wróg / część [8557] — nazwa] 굴절된 T사 징수직 3등급 직원
   źródło: Enemies_Refraction2.json :: dataList[id=8557].name
   (powtórzenie elementu 681 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [[refraction2] Wróg / część [8557] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8557].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [[refraction2] Wróg / część [855701] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=855701].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [[refraction2] Wróg / część [855701] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855701].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [[refraction2] Wróg / część [8558] — nazwa] 굴절된 T사 징수직 3등급 직원
   źródło: Enemies_Refraction2.json :: dataList[id=8558].name
   (powtórzenie elementu 681 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [[refraction2] Wróg / część [8558] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8558].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [[refraction2] Wróg / część [855801] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=855801].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[refraction2] Wróg / część [855801] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855801].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [[refraction2] Wróg / część [8559] — nazwa] 굴절된 T사 징수직 3등급 직원
   źródło: Enemies_Refraction2.json :: dataList[id=8559].name
   (powtórzenie elementu 681 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [[refraction2] Wróg / część [8559] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8559].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [[refraction2] Wróg / część [855901] — nazwa] 몸통
   źródło: Enemies_Refraction2.json :: dataList[id=855901].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [[refraction2] Wróg / część [855901] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=855901].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [[refraction2] Wróg / część [8560] — nazwa] 굴절된 피가 흐르는 차원
   źródło: Enemies_Refraction2.json :: dataList[id=8560].name
   limit: do 50 znaków
   EN: Refracted Hemorrhaging Dimension
   PL: Załamany Krwawiący Wymiar
710. [[refraction2] Wróg / część [8560] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8560].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [[refraction2] Wróg / część [856001] — nazwa] 차원
   źródło: Enemies_Refraction2.json :: dataList[id=856001].name
   limit: do 40 znaków
   EN: Dimension
   PL: Wymiar
712. [[refraction2] Wróg / część [856001] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856001].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [[refraction2] Wróg / część [8561] — nazwa] 굴절된 독이 들끓는 차원
   źródło: Enemies_Refraction2.json :: dataList[id=8561].name
   limit: do 50 znaków
   EN: Refracted Poisonous Dimension
   PL: Załamany Wymiar Wrzącej Trucizny
714. [[refraction2] Wróg / część [8561] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8561].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [[refraction2] Wróg / część [856101] — nazwa] 차원
   źródło: Enemies_Refraction2.json :: dataList[id=856101].name
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [[refraction2] Wróg / część [856101] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856101].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [[refraction2] Wróg / część [8562] — nazwa] 굴절된 끊임없이 진동하는 차원
   źródło: Enemies_Refraction2.json :: dataList[id=8562].name
   limit: do 50 znaków
   EN: Refracted Tremoring Dimension
   PL: Załamany Nieustannie Drżący Wymiar
718. [[refraction2] Wróg / część [8562] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8562].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [[refraction2] Wróg / część [856201] — nazwa] 차원
   źródło: Enemies_Refraction2.json :: dataList[id=856201].name
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [[refraction2] Wróg / część [856201] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856201].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [[refraction2] Wróg / część [8563] — nazwa] 굴절된 전류를 뿜어내는 차원
   źródło: Enemies_Refraction2.json :: dataList[id=8563].name
   limit: do 50 znaków
   EN: Refracted Electrifying Dimension
   PL: Załamany Wymiar Tryskający Prądem
722. [[refraction2] Wróg / część [8563] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8563].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [[refraction2] Wróg / część [856301] — nazwa] 차원
   źródło: Enemies_Refraction2.json :: dataList[id=856301].name
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [[refraction2] Wróg / część [856301] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856301].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [[refraction2] Wróg / część [8564] — nazwa] 굴절된 분노를 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8564].name
   limit: do 50 znaków
   EN: Refracted Wrath-drenched Rose
   PL: Załamana Róża Nasiąknięta Gniewem
726. [[refraction2] Wróg / część [8564] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8564].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [[refraction2] Wróg / część [856401] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856401].name
   limit: do 40 znaków
   EN: Flower
   PL: Kwiat
728. [[refraction2] Wróg / część [856401] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856401].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [[refraction2] Wróg / część [8565] — nazwa] 굴절된 색욕을 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8565].name
   limit: do 40 znaków
   EN: Refracted Lust-drenched Rose
   PL: Załamana Róża Nasiąknięta Żądzą
730. [[refraction2] Wróg / część [8565] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8565].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [[refraction2] Wróg / część [856501] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856501].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [[refraction2] Wróg / część [856501] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856501].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [[refraction2] Wróg / część [8566] — nazwa] 굴절된 나태를 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8566].name
   limit: do 50 znaków
   EN: Refracted Sloth-drenched Rose
   PL: Załamana Róża Nasiąknięta Lenistwem
734. [[refraction2] Wróg / część [8566] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8566].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [[refraction2] Wróg / część [856601] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856601].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [[refraction2] Wróg / część [856601] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856601].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [[refraction2] Wróg / część [8567] — nazwa] 굴절된 탐식을 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8567].name
   limit: do 50 znaków
   EN: Refracted Gluttony-drenched Rose
   PL: Załamana Róża Nasiąknięta Obżarstwem
738. [[refraction2] Wróg / część [8567] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8567].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [[refraction2] Wróg / część [856701] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856701].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [[refraction2] Wróg / część [856701] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856701].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [[refraction2] Wróg / część [8568] — nazwa] 굴절된 우울을 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8568].name
   limit: do 50 znaków
   EN: Refracted Gloom-drenched Rose
   PL: Załamana Róża Nasiąknięta Przygnębieniem
742. [[refraction2] Wróg / część [8568] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8568].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [[refraction2] Wróg / część [856801] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856801].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [[refraction2] Wróg / część [856801] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856801].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [[refraction2] Wróg / część [8569] — nazwa] 굴절된 오만을 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8569].name
   limit: do 50 znaków
   EN: Refracted Pride-drenched Rose
   PL: Załamana Róża Nasiąknięta Pychą
746. [[refraction2] Wróg / część [8569] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8569].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [[refraction2] Wróg / część [856901] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=856901].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [[refraction2] Wróg / część [856901] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=856901].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [[refraction2] Wróg / część [8570] — nazwa] 굴절된 질투를 머금은 장미
   źródło: Enemies_Refraction2.json :: dataList[id=8570].name
   limit: do 40 znaków
   EN: Refracted Envy-drenched Rose
   PL: Załamana Róża Nasiąknięta Zazdrością
750. [[refraction2] Wróg / część [8570] — opis] 본체
   źródło: Enemies_Refraction2.json :: dataList[id=8570].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [[refraction2] Wróg / część [857001] — nazwa] 꽃
   źródło: Enemies_Refraction2.json :: dataList[id=857001].name
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [[refraction2] Wróg / część [857001] — opis] 부위
   źródło: Enemies_Refraction2.json :: dataList[id=857001].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction2] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction2
- grupa rozdziału/trybu: `refraction2` · plik: `Skills_Abnormality_Refraction2.json`

753. [Umiejętność wroga [853901] (ulepszenie 1) — nazwa] 침울한 신음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853901].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Moan
   PL: Ponury jęk
754. [Umiejętność wroga [853901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 3
755. [Umiejętność wroga [853902] (ulepszenie 1) — nazwa] 몰아치는 침잠
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853902].levelList[level=1].name
   limit: do 40 znaków
   EN: Unrelenting Sinking
   PL: Nawałnica przygnębienia
756. [Umiejętność wroga [853902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +2)
757. [Umiejętność wroga [853902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 754 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Umiejętność wroga [853903] (ulepszenie 1) — nazwa] 슬픔의 반동
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853903].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Recoil
   PL: Odrzut smutku
759. [Umiejętność wroga [853903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3)
760. [Umiejętność wroga [853903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 2
761. [Umiejętność wroga [853904] (ulepszenie 1) — nazwa] 슬픔의 격류
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Torrent
   PL: Rwący nurt smutku
762. [Umiejętność wroga [853904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +2)
763. [Umiejętność wroga [853904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 3
764. [Umiejętność wroga [853904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 2
765. [Umiejętność wroga [853905] (ulepszenie 1) — nazwa] 무언가를 찾는 울음소리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853905].levelList[level=1].name
   limit: do 40 znaków
   EN: Cries Seeking Something
   PL: Płacz, który czegoś szuka
766. [Umiejętność wroga [853905] (ulepszenie 1) — opis] 합 진행 시 살아있는 낡은 우산당 합 위력 +2\n낡은 우산당 피해량 +25%\n턴 종료 시 낡은 우산 모두 소멸\n턴 종료 시 1턴에 얻은 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>만큼 <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">보호 우산</color></link></u>을 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853905].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <sprite name="WaveFoxUmbrella">, <color=#f8c200>, <u>, <link="WaveFoxUmbrella">, </color>, </link>, </u>, \n
   EN: Clash Power +2 for every surviving Old Umbrella\nDeal +25% damage for every Old Umbrella\nAt the end of the turn, all Old Umbrella expire\nAt the end of the turn, gain <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u> equal to the number of <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Protection Umbrella</color></link></u> gained in the first turn
   PL: W starciu siła starcia +2 za każdy żywy Stary Parasol\nObrażenia +25% za każdy Stary Parasol\nNa koniec tury wszystkie Stare Parasole znikają\nNa koniec tury zyskuje tyle <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasoli ochronnych</color></link></u>, ile <sprite name="WaveFoxUmbrella"><color=#f8c200><u><link="WaveFoxUmbrella">Parasoli ochronnych</color></link></u> zdobyto w 1. turze
767. [Umiejętność wroga [853905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 5
768. [Umiejętność wroga [853906] (ulepszenie 1) — nazwa] 기다림
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853906].levelList[level=1].name
   limit: do 40 znaków
   EN: Waiting
   PL: Czekanie
769. [Umiejętność wroga [853906] (ulepszenie 1) — opis] [StartBattle] 모든 적 정신력 -20
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853906].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All enemies lose 20 SP
   PL: [StartBattle] Poczytalność wszystkich wrogów -20
770. [Umiejętność wroga [853907] (ulepszenie 1) — nazwa] 날카로운 반응
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853907].levelList[level=1].name
   limit: do 40 znaków
   EN: Volatile Response
   PL: Nerwowa reakcja
771. [Umiejętność wroga [853907] (ulepszenie 1) — opis] [StartBattle] <sprite name="Thorn"><color=#a16a3b><u><link="Thorn">가시</color></link></u>를 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853907].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Thorn">, <color=#a16a3b>, <u>, <link="Thorn">, </color>, </link>, </u>, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain <sprite name="Thorn"><color=#a16a3b><u><link="Thorn">Thorns</color></link></u>
   PL: [StartBattle] Zyskuje <sprite name="Thorn"><color=#a16a3b><u><link="Thorn">Ciernie</color></link></u>
772. [Umiejętność wroga [853908] (ulepszenie 1) — nazwa] 날카로운 반응
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853908].levelList[level=1].name
   limit: do 40 znaków
   EN: Volatile Reaction
   PL: Nerwowa reakcja
773. [Umiejętność wroga [853908] (ulepszenie 1) — opis] [StartBattle] <sprite name="Thorn"><color=#a16a3b><u><link="Thorn">가시</color></link></u>를 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853908].levelList[level=1].desc
   (powtórzenie elementu 771 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [Umiejętność wroga [853909] (ulepszenie 1) — nazwa] 애원하는 울음소리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853909].levelList[level=1].name
   limit: do 40 znaków
   EN: Pleading Cries
   PL: Błagalny płacz
775. [Umiejętność wroga [853909] (ulepszenie 1) — opis] 합 진행 시 살아있는 낡은 우산당 합 위력 +2\n낡은 우산당 피해량 +25%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853909].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Power +2 for every surviving Old Umbrella\nDeal +25% for every Old Umbrella
   PL: W starciu siła starcia +2 za każdy żywy Stary Parasol\nObrażenia +25% za każdy Stary Parasol
776. [Umiejętność wroga [853909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 754 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Umiejętność wroga [854001] (ulepszenie 1) — nazwa] 흩뿌려지는 슬픔
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854001].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Sorrow
   PL: Rozsiewany smutek
778. [Umiejętność wroga [854001] (ulepszenie 1) — opis] [EndSkill] 모든 적의 파열 횟수 3, 침잠 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Inflict +3 Rupture Count and +3 Sinking Count to all enemies
   PL: [EndSkill] Wszyscy wrogowie: licznik Rozerwania +3, licznik Zatonięcia +3
779. [Umiejętność wroga [854101] (ulepszenie 1) — nazwa] 전류 주입
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854101].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Load
   PL: Ładunek elektryczny
780. [Umiejętność wroga [854101] (ulepszenie 1) — opis] [StartBattle] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 2 소모\n대상에게 <sprite name="Paralysis"><color=#e30000><u><link="Paralysis">마비</color></link></u>가 있다면 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854101].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Paralysis">, <color=#e30000>, <u>, <link="Paralysis">, </color>, </link>, </u>, \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 2 Self-charge\n[DefeatDuel] Lose 2 Self-charge\nDeal +10% damage to targets with <sprite name="Paralysis"><color=#e30000><u><link="Paralysis">Paralyze</color></link></u>
   PL: [StartBattle] Zyskuje: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 2\nJeśli cel ma <sprite name="Paralysis"><color=#e30000><u><link="Paralysis">Paraliż</color></link></u>: obrażenia +10%
781. [Umiejętność wroga [854101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
782. [Umiejętność wroga [854102] (ulepszenie 1) — nazwa] 전기 방류
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854102].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie prądu
783. [Umiejętność wroga [854102] (ulepszenie 1) — opis] [StartBattle] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 2 소모\n대상에게 <sprite name="Paralysis"><color=#e30000><u><link="Paralysis">마비</color></link></u>가 있다면 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854102].levelList[level=1].desc
   (powtórzenie elementu 780 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
784. [Umiejętność wroga [854102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Umiejętność wroga [854103] (ulepszenie 1) — nazwa] 전기 방출
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854103].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Discharge
   PL: Wyładowanie elektryczne
786. [Umiejętność wroga [854103] (ulepszenie 1) — opis] [StartBattle] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 2 소모\n대상에게 <sprite name="Paralysis"><color=#e30000><u><link="Paralysis">마비</color></link></u>가 있다면 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854103].levelList[level=1].desc
   (powtórzenie elementu 780 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [854103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 2
788. [Umiejętność wroga [854103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 2
789. [Umiejętność wroga [854103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [854104] (ulepszenie 1) — nazwa] 초고압 전기 방출
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854104].levelList[level=1].name
   limit: do 50 znaków
   EN: High-voltage Electric Discharge
   PL: Wysokonapięciowe wyładowanie
791. [Umiejętność wroga [854104] (ulepszenie 1) — opis] [WhenUse] <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">자가 충전</color></link></u>이 5 이상이면, 초과된 <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">자가 충전</color></link></u>마다 피해량 +20%\n[WhenUse] <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">자가 충전</color></link></u>당 합 위력 +1\n[WhenUse] 자가 충전 전부 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854104].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <sprite name="SelfCharge">, <color=#a16a3b>, <u>, <link="SelfCharge">, </color>, </link>, </u>, \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] At 5+ <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Self-charge</color></link></u>, deal +20% damage for each Count of <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Self-charge</color></link></u> over 5\n[WhenUse] Clash Power +1 for every <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Self-charge</color></link></u>\n[WhenUse] Spend all Self-charge
   PL: [WhenUse] Przy <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Samoładowaniu</color></link></u> co najmniej 5 obrażenia +20% za każdy nadmiarowy punkt <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Samoładowania</color></link></u>\n[WhenUse] Siła starcia +1 za każdy punkt <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Samoładowania</color></link></u>\n[WhenUse] Zużywa całe Samoładowanie
792. [Umiejętność wroga [854104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 3
793. [Umiejętność wroga [854104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 5
794. [Umiejętność wroga [854105] (ulepszenie 1) — nazwa] 똬리틀기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854105].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
795. [Umiejętność wroga [854105] (ulepszenie 1) — opis] 이 스킬이 슬롯에 있을 때 머리 부위가 <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">자가 충전</color></link></u>당 50의 보호막 체력을 얻음.\n머리 부위가 파괴된 상태라면, <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">자가 충전</color></link></u>당 25의 보호막 체력을 얻음.\n자가 충전 1당 얻은 보호막 체력만큼 잃으면, 자가 충전 1씩 소모.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854105].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <sprite name="SelfCharge">, <color=#a16a3b>, <u>, <link="SelfCharge">, </color>, </link>, </u>, \n
   EN: If this Skill is on a slot, head gains 50 Shield HP for every <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Self-charge</color></link></u>.\nIf the head is broken, gain 25 Shield HP for every <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Self-charge instead.</color></link></u>\nSpend 1 Self-charge for every amount of Shield HP lost equal to the Shield HP gained for every Self-charge
   PL: Gdy ta umiejętność jest w slocie, głowa zyskuje 50 pkt Tarczy za każdy punkt <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Samoładowania</color></link></u>.\nGdy głowa jest zniszczona, zyskuje 25 pkt Tarczy za każdy punkt <sprite name="SelfCharge"><color=#a16a3b><u><link="SelfCharge">Samoładowania</color></link></u>.\nZa każdą utraconą porcję Tarczy zyskanej z 1 Samoładowania zużywa 1 Samoładowanie.
796. [Umiejętność wroga [854106] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854106].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Head
   PL: Wijąca się głowa
797. [Umiejętność wroga [854106] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 1 소모\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854106].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 1 Self-charge\n[DefeatDuel] Lose 1 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 1\n[DefeatDuel] Zużywa: Samoładowanie 1
798. [Umiejętność wroga [854106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
799. [Umiejętność wroga [854107] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854107].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Tail
   PL: Wijący się ogon
800. [Umiejętność wroga [854107] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 1 소모\n[DefeatDuel] 자가 충전 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854107].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 1 Self-charge\n[DefeatDuel] Lose 2 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 1\n[DefeatDuel] Zużywa: Samoładowanie 2
801. [Umiejętność wroga [854107] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854107].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [854201] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854201].levelList[level=1].name
   limit: do 40 znaków
   EN: Wanna Get Drunk?
   PL: Chcesz się upić?
803. [Umiejętność wroga [854201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie 5 (licznik +2)
804. [Umiejętność wroga [854202] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854202].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Share the Drink!
   PL: Podzielmy się trunkiem!
805. [Umiejętność wroga [854202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
806. [Umiejętność wroga [854202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 체력 5% 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5% of Max HP
   PL: [OnSucceedAttack] Odzyskuje 5% HP
807. [Umiejętność wroga [854203] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].name
   limit: do 40 znaków
   EN: This is All I Got!
   PL: Tylko tyle mi zostało!
808. [Umiejętność wroga [854203] (ulepszenie 1) — opis] <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Vibration">, <color=#e30000>, <u>, <link="Vibration">, </color>, </link>, </u>
   EN: Prioritizes enemies with <sprite name="Vibration"><color=#e30000><u><link="Vibration">Tremor</color></link></u>
   PL: Atakuje najpierw cel z <sprite name="Vibration"><color=#e30000><u><link="Vibration">Drżeniem</color></link></u>
809. [Umiejętność wroga [854203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 5
810. [Umiejętność wroga [854203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 진동 횟수만큼 [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] by target's Tremor Count
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (liczba razy równa licznikowi Drżenia celu)
811. [Umiejętność wroga [854203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 진동 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend all of target's Tremor Count
   PL: [OnSucceedAttack] Zużywa cały licznik Drżenia celu
812. [Umiejętność wroga [854204] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have This!
   PL: To wypiję ja!
813. [Umiejętność wroga [854204] (ulepszenie 1) — opis] 대상에게 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 없다면, 합 위력 +8\n[WhenUse] 대상이 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 없다면, 피해량 +150%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Tipsiness">, <color=#a16a3b>, <u>, <link="TipsinessRail">, </color>, </link>, </u>, \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: If target has no <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>, Clash Power +8 \n[WhenUse] If target has no <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>, deal +150% damage
   PL: Jeśli cel nie ma <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Upojenia</color></link></u>, siła starcia +8\n[WhenUse] Jeśli cel nie ma <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Upojenia</color></link></u>: obrażenia +150%
814. [Umiejętność wroga [854204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 5 이상이라면, 가하는 피해가 0이 됨.\n신사 요정이 다음 턴에 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <sprite name="Tipsiness">, <color=#a16a3b>, <u>, <link="TipsinessRail">, </color>, </link>, </u>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>, deal 0 damage.\nFairy Gentleman will be Staggered next turn.
   PL: [OnSucceedAttack] Jeśli <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Upojenie</color></link></u> celu wynosi co najmniej 5, zadawane obrażenia spadają do 0.\nWróżkowy Dżentelmen w następnej turze wpada w stan przełamania.
815. [Umiejętność wroga [854204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>를 전부 소모 시킴.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Tipsiness">, <color=#a16a3b>, <u>, <link="TipsinessRail">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove all <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>.
   PL: [OnSucceedAttack] Zużywa całe <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Upojenie</color></link></u>.
816. [Umiejętność wroga [854205] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854205].levelList[level=1].name
   limit: do 40 znaków
   EN: You Like This Brew?
   PL: Smakuje ci ten wróżkowy trunek?
817. [Umiejętność wroga [854205] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 속박 3 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854205].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 3 Bind next turn
   PL: [WhenUse] Zyskuje na następną turę: Spętanie 3
818. [Umiejętność wroga [854206] (ulepszenie 1) — nazwa] 한 잔 할텐가?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].name
   limit: do 40 znaków
   EN: Have a Swig!
   PL: Napijesz się?
819. [Umiejętność wroga [854206] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 70%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 70% HP
   PL: [StartBattle] W następnej turze przywołuje: Wróżkowe Wino\n[DefeatDuel] Wróżkowe Wino zostaje przywołane z 70% HP
820. [Umiejętność wroga [854206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 809 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Umiejętność wroga [854206] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
822. [Umiejętność wroga [854301] (ulepszenie 1) — nazwa] 달콤한 요정주
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854301].levelList[level=1].name
   limit: do 40 znaków
   EN: Sweet Fairy Wine
   PL: Słodkie wróżkowe wino
823. [Umiejętność wroga [854301] (ulepszenie 1) — opis] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854301].levelList[level=1].desc
   limit: do 120 znaków
   EN: When killed by an Identity, apply 5 Tipsy to all Identities next turn
   PL: Gdy zabije go Tożsamość, nakłada na wszystkie Tożsamości na następną turę: Upojenie 5
824. [Umiejętność wroga [854401] (ulepszenie 1) — nazwa] 얽혀가는 부적
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854401].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Talisman
   PL: Oplatający talizman
825. [Umiejętność wroga [854401] (ulepszenie 1) — opis] [WhenUse] 대상에게 얽혀온 저주 부적 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 3 Entangled Curse Talisman
   PL: [WhenUse] Nakłada na cel: Wplątany Talizman Klątwy 3
826. [Umiejętność wroga [854401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2. Licznik +2
827. [Umiejętność wroga [854402] (ulepszenie 1) — nazwa] 쌓여가는 저주
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854402].levelList[level=1].name
   limit: do 40 znaków
   EN: Cumulating Curse
   PL: Narastająca klątwa
828. [Umiejętność wroga [854402] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">얽혀온 저주 부적</color></link></u>만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="WrappedCurseTag">, <color=#a16a3b>, <u>, <link="WrappedCurseTag">, </color>, </link>, </u>, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict Entangling Talisman equal to the number of <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">Entangling Talisman</color></link></u> on target
   PL: [WhenUse] Nakłada Wplątany Talizman Klątwy w liczbie równej <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">Wplątanym Talizmanom Klątwy</color></link></u> celu
829. [Umiejętność wroga [854402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 5 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 5. Licznik +2
830. [Umiejętność wroga [854402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
831. [Umiejętność wroga [854403] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].name
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
832. [Umiejętność wroga [854403] (ulepszenie 1) — opis] [EndBattle] 다시 붙여진 저주 부적 전부 소멸\n[WhenUse] 가지고 있는 <sprite name="ReattachedCurseTag"><color=#a16a3b><u><link="ReattachedCurseTag">다시 붙여진 저주 부적</color></link></u>이 10개 이상이면, 코인 위력 -1
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <sprite name="ReattachedCurseTag">, <color=#a16a3b>, <u>, <link="ReattachedCurseTag">, </color>, </link>, </u>, \n, [EndBattle], [WhenUse]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [WhenUse] = [사용시] / [On Use]
   EN: [EndBattle] Remove all Reattached Curse Talisman\n[WhenUse] If at 10+ <sprite name="ReattachedCurseTag"><color=#a16a3b><u><link="ReattachedCurseTag">Reattached Curse Talisman</color></link></u>, -1 Coin Power
   PL: [EndBattle] Wszystkie Ponownie Przyklejone Talizmany Klątwy znikają\n[WhenUse] Przy co najmniej 10 posiadanych <sprite name="ReattachedCurseTag"><color=#a16a3b><u><link="ReattachedCurseTag">Ponownie Przyklejonych Talizmanach Klątwy</color></link></u> moc monety -1
833. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2
834. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 793 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Umiejętność wroga [854403] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 5
839. [Umiejętność wroga [854404] (ulepszenie 1) — nazwa] 이전하는 부적
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854404].levelList[level=1].name
   limit: do 40 znaków
   EN: Transferring Talisman
   PL: Przenoszący się talizman
840. [Umiejętność wroga [854404] (ulepszenie 1) — opis] [WhenUse] 대상의 <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">얽혀온 저주 부적</color></link></u>을 전부 소멸.\n소멸시킨만큼 다시 붙여진 저주 부적 얻음\n[StartBattle] 모든 부위에 보호 3 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854404].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <sprite name="WrappedCurseTag">, <color=#a16a3b>, <u>, <link="WrappedCurseTag">, </color>, </link>, </u>, \n, [WhenUse], [StartBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [WhenUse] Remove all <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">Entangled Curse Talisman</color></link></u> from target.\nGain Reattached Curse Talisman equal to number of Entangled Curse removed\n[StartBattle] All parts gain 3 Protection
   PL: [WhenUse] Usuwa wszystkie <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">Wplątane Talizmany Klątwy</color></link></u> celu.\nZyskuje tyle samo Ponownie Przyklejonych Talizmanów Klątwy\n[StartBattle] Wszystkie części zyskują: Ochrona 3
841. [Umiejętność wroga [854405] (ulepszenie 1) — nazwa] 복제되는 저주
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854405].levelList[level=1].name
   limit: do 40 znaków
   EN: Proliferating Curse
   PL: Mnożąca się klątwa
842. [Umiejętność wroga [854405] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 <sprite name="WrappedCurseTag"><color=#a16a3b><u><link="WrappedCurseTag">얽혀온 저주 부적</color></link></u>만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854405].levelList[level=1].desc
   (powtórzenie elementu 828 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [854501] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854501].levelList[level=1].name
   limit: do 40 znaków
   EN: Skim Wounds
   PL: Przejechanie po ranach
844. [Umiejętność wroga [854501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2이상일 때, 출혈 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 2+ Bleed Count, inflict 5 Bleed
   PL: [OnSucceedAttack] Jeśli licznik Krwawienia celu wynosi co najmniej 2, nakłada: Krwawienie 5
845. [Umiejętność wroga [854501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 출혈 횟수가 2이상일 때, 마비 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 2+ Bleed Count, inflict 1 Paralyze
   PL: [OnSucceedAttack] Jeśli licznik Krwawienia celu wynosi co najmniej 2, nakłada: Paraliż 1
846. [Umiejętność wroga [854501] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 출혈 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854501].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply +4 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +4)
847. [Umiejętność wroga [854502] (ulepszenie 1) — nazwa] 옭아매인 상처
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854502].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangled Injury
   PL: Oplecione rany
848. [Umiejętność wroga [854502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3
849. [Umiejętność wroga [854503] (ulepszenie 1) — nazwa] 묻어오는 살점
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854503].levelList[level=1].name
   limit: do 40 znaków
   EN: Smeared Flesh
   PL: Przylepione strzępy ciała
850. [Umiejętność wroga [854503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 848 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Umiejętność wroga [854503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>을 가지고 있다면, 체력 25 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, heal 25 HP
   PL: [OnSucceedAttack] Jeśli cel ma <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</color></link></u>, odzyskuje 25 pkt HP
852. [Umiejętność wroga [854503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2이상일 때 출혈 5 부여.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 2+ Bleed Count, inflict 5 Bleed
   PL: [OnSucceedAttack] Jeśli licznik Krwawienia celu wynosi co najmniej 2, nakłada: Krwawienie 5.
853. [Umiejętność wroga [854503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>을 가지고 있다면, 체력 25 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 851 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Umiejętność wroga [854504] (ulepszenie 1) — nazwa] 드리우는 그늘
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854504].levelList[level=1].name
   limit: do 40 znaków
   EN: Casting Shade
   PL: Rzucany cień
855. [Umiejętność wroga [854504] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 굴절된 클로버 생성.\n[DefeatDuel] 굴절된 클로버의 체력이 50%인 상태로 생성됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854504].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Spawn a Refracted Clover next turn.\n[DefeatDuel] The Refracted Clover spawns with 50% HP.
   PL: [StartBattle] W następnej turze tworzy: Załamana Koniczyna.\n[DefeatDuel] Załamana Koniczyna zostaje utworzona z 50% HP.
856. [Umiejętność wroga [854504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>당 피해량 +5%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal +5% damage for every <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: [OnSucceedAttack] Obrażenia +5% za każdy punkt <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> celu
857. [Umiejętność wroga [854504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈 전부 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend all of target's Bleed
   PL: [OnSucceedAttack] Zużywa całe Krwawienie celu
858. [Umiejętność wroga [854505] (ulepszenie 1) — nazwa] 소화
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854505].levelList[level=1].name
   limit: do 40 znaków
   EN: Churning
   PL: Trawienie
859. [Umiejętność wroga [854505] (ulepszenie 1) — opis] [StartBattle] 모든 부위 보호 3 얻음.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All parts gain 3 Protection.
   PL: [StartBattle] Wszystkie części zyskują: Ochrona 3.
860. [Umiejętność wroga [854505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>당 자신의 전체 체력의 1%만큼 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Laceration">, <color=#e30000>, <u>, <link="Laceration">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 1% of Max HP for every <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: [OnSucceedAttack] Odzyskuje 1% maks. HP za każdy punkt <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienia</color></link></u> celu
861. [Umiejętność wroga [854505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈 횟수 1 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Spend 1 Bleed Count from target
   PL: [OnSucceedAttack] Zużywa 1 punkt licznika Krwawienia celu
862. [Umiejętność wroga [854701] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854701].levelList[level=1].name
   (powtórzenie elementu 802 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Umiejętność wroga [854701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 803 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [Umiejętność wroga [854702] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854702].levelList[level=1].name
   (powtórzenie elementu 804 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [Umiejętność wroga [854702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
866. [Umiejętność wroga [854702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 체력 5% 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 806 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
867. [Umiejętność wroga [854703] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854703].levelList[level=1].name
   (powtórzenie elementu 807 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
868. [Umiejętność wroga [854703] (ulepszenie 1) — opis] <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854703].levelList[level=1].desc
   (powtórzenie elementu 808 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [Umiejętność wroga [854703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 809 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Umiejętność wroga [854703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 진동 횟수만큼 [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 810 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
871. [Umiejętność wroga [854703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 진동 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 811 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
872. [Umiejętność wroga [854704] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854704].levelList[level=1].name
   (powtórzenie elementu 812 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [Umiejętność wroga [854704] (ulepszenie 1) — opis] 대상에게 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 없다면, 합 위력 +8\n[WhenUse] 대상이 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 없다면, 피해량 +150%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854704].levelList[level=1].desc
   (powtórzenie elementu 813 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Umiejętność wroga [854704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 5 이상이라면, 가하는 피해가 0이 됨.\n신사 요정이 다음 턴에 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 814 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
875. [Umiejętność wroga [854704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>를 전부 소모 시킴.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 815 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Umiejętność wroga [854705] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854705].levelList[level=1].name
   (powtórzenie elementu 816 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Umiejętność wroga [854705] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 속박 3 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854705].levelList[level=1].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
878. [Umiejętność wroga [854706] (ulepszenie 1) — nazwa] 한 잔 할텐가?
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].name
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [854706] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 요정주 소환\n[DefeatDuel] 요정주 체력 50%로 소환됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Summon Fairy Wine next turn\n[DefeatDuel] Fairy Wine summoned at 50% HP
   PL: [StartBattle] W następnej turze przywołuje: Wróżkowe Wino\n[DefeatDuel] Wróżkowe Wino zostaje przywołane z 50% HP
880. [Umiejętność wroga [854706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 809 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
881. [Umiejętność wroga [854706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 821 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [Umiejętność wroga [854801] (ulepszenie 1) — nazwa] 달콤한 요정주
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854801].levelList[level=1].name
   (powtórzenie elementu 822 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [Umiejętność wroga [854801] (ulepszenie 1) — opis] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854801].levelList[level=1].desc
   (powtórzenie elementu 823 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [854901] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].name
   limit: do 40 znaków
   EN: Snagged Lure
   PL: Połknięta przynęta
885. [Umiejętność wroga [854901] (ulepszenie 1) — opis] [CantDuel] 요정이 살아있는 턴만큼 공격 가중치가 증가함.\n<sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">매혹</color></link></u>에 걸린 인격 우선 공격.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="FairyCharm">, <color=#a16a3b>, <u>, <link="FairyCharm">, </color>, </link>, </u>, \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel] +1 Atk Weight for every turn Fairy is alive.\nPrioritizes Identities with <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Charmed</color></link></u>.
   PL: [CantDuel] Waga ataku rośnie o liczbę tur, przez które wróżka żyje.\nAtakuje najpierw Tożsamość dotkniętą <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Oczarowaniem</color></link></u>.
886. [Umiejętność wroga [854901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 762 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Umiejętność wroga [854901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 848 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
888. [Umiejętność wroga [854901] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 15 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core, Body heals 15 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 15 pkt HP
889. [Umiejętność wroga [854902] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854902].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Roots
   PL: Wwiercające się korzenie
890. [Umiejętność wroga [854902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 759 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
891. [Umiejętność wroga [854902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +3)
892. [Umiejętność wroga [854903] (ulepszenie 1) — nazwa] 확산하는 뿌리
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854903].levelList[level=1].name
   limit: do 40 znaków
   EN: Expanding Roots
   PL: Rozrastające się korzenie
893. [Umiejętność wroga [854903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 5
894. [Umiejętność wroga [854903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 5
895. [Umiejętność wroga [854904] (ulepszenie 1) — nazwa] 잠식하는 줄기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854904].levelList[level=1].name
   limit: do 40 znaków
   EN: Encroaching Stems
   PL: Wdzierające się łodygi
896. [Umiejętność wroga [854904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 파열 수치당 피해량 +5%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal +5% damage for every Rupture on target
   PL: [OnSucceedAttack] Obrażenia +5% za każdy punkt wartości Rozerwania celu
897. [Umiejętność wroga [854905] (ulepszenie 1) — nazwa] 드러난 심연
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854905].levelList[level=1].name
   limit: do 40 znaków
   EN: Uncovered Abyss
   PL: Odsłonięta otchłań
898. [Umiejętność wroga [854905] (ulepszenie 1) — opis] 대상에게 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 5이상 있다면 피해량 +100%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="Burst">, <color=#e30000>, <u>, <link="Burst">, </color>, </link>, </u>
   EN: Deal +100% damage to targets with 5+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>
   PL: Jeśli cel ma co najmniej 5 <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</color></link></u>: obrażenia +100%
899. [Umiejętność wroga [854906] (ulepszenie 1) — nazwa] 매혹된 자아
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854906].levelList[level=1].name
   limit: do 40 znaków
   EN: Charmed Consciousness
   PL: Oczarowana jaźń
900. [Umiejętność wroga [854906] (ulepszenie 1) — opis] 요정초롱을 공격할 때 피해가 0이 된다.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854906].levelList[level=1].desc
   limit: do 120 znaków
   EN: Attacking Faelantern deals 0 damage.
   PL: Przy ataku na Wróżkową Latarnię obrażenia wynoszą 0.
901. [Umiejętność wroga [855001] (ulepszenie 1) — nazwa] 차원 베기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855001].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Slice
   PL: Przecięcie wymiaru
902. [Umiejętność wroga [855001] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 3 증가\n[DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 Charge Count\n[DefeatDuel] Spend 2 Charge Count
   PL: [WhenUse] Zyskuje: Ładunek (licznik +3)\n[DefeatDuel] Zużywa: Ładunek (licznik 2)
903. [Umiejętność wroga [855001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 763 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
904. [Umiejętność wroga [855002] (ulepszenie 1) — nazwa] 연속 차원 베기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855002].levelList[level=1].name
   limit: do 50 znaków
   EN: Consecutive Dimensional Slice
   PL: Seria przecięć wymiaru
905. [Umiejętność wroga [855002] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 3 증가\n[DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855002].levelList[level=1].desc
   (powtórzenie elementu 902 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Umiejętność wroga [855002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Dimensional Rift
   PL: [OnSucceedAttack] Nakłada: Pęknięcie Wymiaru 3
907. [Umiejętność wroga [855002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Umiejętność wroga [855003] (ulepszenie 1) — nazwa] 부산물 뱉기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855003].levelList[level=1].name
   limit: do 40 znaków
   EN: Discharge Byproducts
   PL: Wyplucie produktów ubocznych
909. [Umiejętność wroga [855003] (ulepszenie 1) — opis] [DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Spend 2 Charge Count
   PL: [DefeatDuel] Zużywa: Ładunek (licznik 2)
910. [Umiejętność wroga [855003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 893 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Umiejętność wroga [855004] (ulepszenie 1) — nazwa] 공간 절단
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].name
   limit: do 40 znaków
   EN: Rip Space
   PL: Rozdarcie przestrzeni
912. [Umiejętność wroga [855004] (ulepszenie 1) — opis] 충전 횟수가 10 이상이면, 충전 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n충전 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80%\n이 스킬로는 체력이 0이 되지 않음.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 10+ Charge Count, spend 10 Charge Count and gain Clash Power +5 and deal +100% damage\nAt 10- Charge Count, spend 100 Core HP and deal +80% damage\nThis skill does not reduce the unit's HP to 0.
   PL: Przy liczniku Ładunku co najmniej 10 zużywa 10 punktów licznika: siła starcia +5, obrażenia +100%\nPrzy liczniku poniżej 10 zużywa 100 pkt HP Korpusu. Obrażenia +80%\nTa umiejętność nie może zbić HP do 0.
913. [Umiejętność wroga [855004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 자신의 충전 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Gain +2 Charge Count
   PL: [OnSucceedAttackHead] Zyskuje: Ładunek (licznik +2)
914. [Umiejętność wroga [855004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [855004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 자신의 충전 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 913 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
916. [Umiejętność wroga [855004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Umiejętność wroga [855005] (ulepszenie 1) — nazwa] 준비된 반격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855005].levelList[level=1].name
   limit: do 40 znaków
   EN: Prepared Retribution
   PL: Przygotowany odwet
918. [Umiejętność wroga [855005] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855005].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain +1 Charge Count
   PL: [WhenUse] Zyskuje: Ładunek (licznik +1)
919. [Umiejętność wroga [855005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 762 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Umiejętność wroga [855005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 760 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Umiejętność wroga [855006] (ulepszenie 1) — nazwa] 부산물 토하기
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855006].levelList[level=1].name
   limit: do 40 znaków
   EN: Vomit Byproducts
   PL: Zwymiotowanie produktów ubocznych
922. [Umiejętność wroga [855006] (ulepszenie 1) — opis] [WhenUse] 대상에게 차원 균열이 있다면, 피해량 +10%\n[DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855006].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has Dimensional Rift, deal +10% damage\n[DefeatDuel] Spend 2 Charge Count
   PL: [WhenUse] Jeśli cel ma Pęknięcie Wymiaru: obrażenia +10%\n[DefeatDuel] Zużywa: Ładunek (licznik 2)
923. [Umiejętność wroga [855006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 차원 균열 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Dimensional Rift
   PL: [OnSucceedAttack] Nakłada: Pęknięcie Wymiaru 5
924. [Umiejętność wroga [855007] (ulepszenie 1) — nazwa] 고속 공간 절단
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855007].levelList[level=1].name
   limit: do 40 znaków
   EN: High-speed Rip Space
   PL: Szybkie rozdarcie przestrzeni
925. [Umiejętność wroga [855007] (ulepszenie 1) — opis] 가장 많이 가지고 있는 차원 효과만큼 합 위력이 증가\n자신이 가지고 있는 차원 효과만큼 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855007].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Clash Power equal to the number of Dimensional Rift effect with the highest stack\nDeal +10% damage for every Dimensional Rift effect on self
   PL: Siła starcia rośnie o wartość najsilniejszego posiadanego efektu wymiaru\nObrażenia +10% za każdy punkt posiadanych efektów wymiaru
926. [Umiejętność wroga [855007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 763 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Umiejętność wroga [855008] (ulepszenie 1) — nazwa] 기회 포착
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855008].levelList[level=1].name
   limit: do 40 znaków
   EN: Opportunity Spotted
   PL: Dostrzeżona okazja
928. [Umiejętność wroga [855008] (ulepszenie 1) — opis] [WhenUse] 대상에게 차원 균열이 있다면, 피해량 +20%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855008].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has Dimensional Rift, +20% Damage
   PL: [WhenUse] Jeśli cel ma Pęknięcie Wymiaru: obrażenia +20%
929. [Umiejętność wroga [855008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Umiejętność wroga [855009] (ulepszenie 1) — nazwa] 틈새 공격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855009].levelList[level=1].name
   limit: do 40 znaków
   EN: Rift Attack
   PL: Atak przez szczelinę
931. [Umiejętność wroga [855009] (ulepszenie 1) — opis] [WhenUse] 대상에게 차원 균열이 있다면, 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855009].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target has Dimensional Rift, +10% Damage
   PL: [WhenUse] Jeśli cel ma Pęknięcie Wymiaru: obrażenia +10%
932. [Umiejętność wroga [855009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 차원 균열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [855101] (ulepszenie 1) — nazwa] 맞물리는 순간
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855101].levelList[level=1].name
   limit: do 40 znaków
   EN: Interlocking Moment
   PL: Zazębiona chwila
934. [Umiejętność wroga [855101] (ulepszenie 1) — opis] [DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855101].levelList[level=1].desc
   (powtórzenie elementu 909 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Umiejętność wroga [855101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 맞물리는 시간 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Interlocking Time
   PL: [OnSucceedAttack] Nakłada: Zazębiający się Czas 1
936. [Umiejętność wroga [855101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 마비 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Paralyze
   PL: [OnSucceedAttackHead] Nakłada: Paraliż 3
937. [Umiejętność wroga [855102] (ulepszenie 1) — nazwa] 시간 흡수
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].name
   limit: do 40 znaków
   EN: Siphon Time
   PL: Wchłonięcie czasu
938. [Umiejętność wroga [855102] (ulepszenie 1) — opis] 충전 횟수가 3당 스킬 위력 +1\n[WhenUse] 자신의 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Skill Power +1 for every 3 Charge Count\n[WhenUse] Gain +4 Charge Count
   PL: Moc umiejętności +1 za każde 3 punkty licznika Ładunku\n[WhenUse] Zyskuje: Ładunek (licznik +4)
939. [Umiejętność wroga [855102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 시간 대여 3 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 3 Borrowed Time next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Pożyczony Czas 3
940. [Umiejętność wroga [855102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę Spętanie 3
941. [Umiejętność wroga [855103] (ulepszenie 1) — nazwa] 가속되는 순간
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].name
   limit: do 40 znaków
   EN: Accelerating Moment
   PL: Przyspieszająca chwila
942. [Umiejętność wroga [855103] (ulepszenie 1) — opis] <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">시간 대여</color></link></u>당 스킬 위력 +1\n[DefeatDuel] 자신의 충전 횟수 3 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="TimeRental">, <color=#f8c200>, <u>, <link="TimeRental">, </color>, </link>, </u>, \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Skill Power +1 for every <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Borrowed Time</color></link></u>\n[DefeatDuel] Spend 3 Charge Count
   PL: Moc umiejętności +1 za każdy punkt <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Pożyczonego Czasu</color></link></u>\n[DefeatDuel] Zużywa: Ładunek (licznik 3)
943. [Umiejętność wroga [855103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 맞물리는 시간 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Interlocking Time
   PL: [OnSucceedAttack] Nakłada: Zazębiający się Czas 2
944. [Umiejętność wroga [855103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Umiejętność wroga [855103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">시간 대여</color></link></u>당 피해량 +20%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="TimeRental">, <color=#f8c200>, <u>, <link="TimeRental">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal +20% damage for every <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Borrowed Time</color></link></u>
   PL: [OnSucceedAttack] Obrażenia +20% za każdy punkt <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Pożyczonego Czasu</color></link></u>
946. [Umiejętność wroga [855103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +4 Charge Count
   PL: [OnSucceedAttack] Zyskuje: Ładunek (licznik +4)
947. [Umiejętność wroga [855104] (ulepszenie 1) — nazwa] 충전 방어
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855104].levelList[level=1].name
   limit: do 40 znaków
   EN: Charged Defense
   PL: Naładowana obrona
948. [Umiejętność wroga [855104] (ulepszenie 1) — opis] [StartBattle] 자신의 충전 횟수 1 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain +1 Charge Count
   PL: [StartBattle] Zyskuje: Ładunek (licznik 1)
949. [Umiejętność wroga [855501] (ulepszenie 1) — nazwa] 6463
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855501].levelList[level=1].name
   limit: do 40 znaków
   EN: 6463
   PL: 6463
950. [Umiejętność wroga [855501] (ulepszenie 1) — opis] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">축적된 과거</color></link></u> 50당 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPast">, </color>, </link>, </u>
   EN: Deal +10% damage for every 50 <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Accumulated Past</color></link></u>
   PL: Obrażenia +10% za każde 50 pkt <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Nagromadzonej Przeszłości</color></link></u>
951. [Umiejętność wroga [855501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 940 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Umiejętność wroga [855502] (ulepszenie 1) — nazwa] 6753
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855502].levelList[level=1].name
   limit: do 40 znaków
   EN: 6753
   PL: 6753
953. [Umiejętność wroga [855502] (ulepszenie 1) — opis] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">축적된 과거</color></link></u> 50당 피해량 +10%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855502].levelList[level=1].desc
   (powtórzenie elementu 950 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [Umiejętność wroga [855502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Umiejętność wroga [855503] (ulepszenie 1) — nazwa] 853
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].name
   limit: do 40 znaków
   EN: 853
   PL: 853
956. [Umiejętność wroga [855503] (ulepszenie 1) — opis] [Breath]이 5이상이면, 합 위력 +1
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 5+ [Breath], Clash Power +1
   PL: Przy wartości [Breath] co najmniej 5: siła starcia +1
957. [Umiejętność wroga [855503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Umiejętność wroga [855503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 50% zadanych obrażeń
959. [Umiejętność wroga [855503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">축적된 과거</color></link></u>당 피해량 +1% (최대 50%)
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPast">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal +1% damage for every <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Accumulated Past</color></link></u> (Max 50%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Nagromadzonej Przeszłości</color></link></u> (maks. 50%)
960. [Umiejętność wroga [855504] (ulepszenie 1) — nazwa] 5384
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].name
   limit: do 40 znaków
   EN: 5384
   PL: 5384
961. [Umiejętność wroga [855504] (ulepszenie 1) — opis] [WhenUse] 모든 부위에 [Breath] 3, [Breath] 횟수 3을 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] All parts gain 3 [Breath] and +3 [Breath] Count
   PL: [WhenUse] Wszystkie części zyskują: [Breath] 3 (licznik +3)
962. [Umiejętność wroga [855504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath]
   PL: [OnSucceedAttack] Obrażenia przełamania równe wartości efektu [Breath]
963. [Umiejętność wroga [855504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 3당 피해량 +20% (최대 100%)
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Deal +20% damage per 3 [Breath] (Max 100%)
   PL: [OnSucceedAttack] Obrażenia +20% za każde 3 punkty efektu [Breath] (maks. 100%)
964. [Umiejętność wroga [855504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 4를 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath] to all Parts
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 4
965. [Umiejętność wroga [855505] (ulepszenie 1) — nazwa] 6475384
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855505].levelList[level=1].name
   limit: do 40 znaków
   EN: 6475384
   PL: 6475384
966. [Umiejętność wroga [855505] (ulepszenie 1) — opis] [Breath]이 7이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 7+ [Breath], Coin Power +1
   PL: Przy wartości [Breath] co najmniej 7: moc monety +1
967. [Umiejętność wroga [855505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath]이 5이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Przy wartości [Breath] co najmniej 5 zadaje obrażenia przełamania równe 50% zadanych obrażeń
968. [Umiejętność wroga [855505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 모든 부위에 [Breath] 8, [Breath] 횟수 4를 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] All Parts gain 8 [Breath] and +4 [Breath] Count
   PL: [OnSucceedAttack] Wszystkie części zyskują: [Breath] 8 (licznik +4)
969. [Umiejętność wroga [855506] (ulepszenie 1) — nazwa] 974569A
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855506].levelList[level=1].name
   limit: do 40 znaków
   EN: 974569A
   PL: 974569A
970. [Umiejętność wroga [855506] (ulepszenie 1) — opis] [Breath]이 10이상이면, 스킬 위력 +2
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: At 10+ [Breath], Skill Power +2
   PL: Przy wartości [Breath] co najmniej 10: moc umiejętności +2
971. [Umiejętność wroga [855506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">축적된 과거</color></link></u>당 피해량 +1% (최대 200%)
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="AccumulatedPast">, <color=#a16a3b>, <u>, <link="AccumulatedPast">, </color>, </link>, </u>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal +1% damage for every <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Accumulated Past</color></link></u> (Max 200%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt <sprite name="AccumulatedPast"><color=#a16a3b><u><link="AccumulatedPast">Nagromadzonej Przeszłości</color></link></u> (maks. 200%)
972. [Umiejętność wroga [855601] (ulepszenie 1) — nazwa] 영겁의 정원으로
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855601].levelList[level=1].name
   limit: do 40 znaków
   EN: To the Garden of Infinity
   PL: Do ogrodu wieczności
973. [Umiejętność wroga [855601] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 면류관 부여. 자신에게 부여된 모든 효과 제거\n자신의 본체 체력이 40% 미만이면 다음 턴에 장미 유닛이 강화 상태 로 생성됨
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855601].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\n[WhenUse] Apply Crown of Thorns and eliminate all effects on self\nIf Core has less than 40% HP, Roses will spawn in Power-up States next turn
   PL: [CantDuel]\n[WhenUse] Nakłada: Korona. Usuwa wszystkie efekty nałożone na siebie\nJeśli HP własnego Korpusu jest poniżej 40%, w następnej turze jednostki Róż powstają w stanie wzmocnienia
974. [Umiejętność wroga [855602] (ulepszenie 1) — nazwa] 정지
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].name
   limit: do 40 znaków
   EN: Stop
   PL: Zatrzymanie
975. [Umiejętność wroga [855602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 2, 진동 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Burn and 2 Tremor
   PL: [OnSucceedAttack] Nakłada: Oparzenie 2, Drżenie 2
976. [Umiejętność wroga [855602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1
977. [Umiejętność wroga [855602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 2, 진동 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 975 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Umiejętność wroga [855602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Umiejętność wroga [855603] (ulepszenie 1) — nazwa] 구속
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].name
   limit: do 40 znaków
   EN: Captivity
   PL: Więzy
980. [Umiejętność wroga [855603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Umiejętność wroga [855603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 3, 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed and 3 Rupture
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3, Rozerwanie 3
982. [Umiejętność wroga [855603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 체력이 가장 낮은 장미 유닛의 체력 10 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal the Rose with the lowest HP percentages for 10 HP
   PL: [OnSucceedAttack] Jednostka Róża z najniższym HP odzyskuje 10 pkt HP
983. [Umiejętność wroga [855604] (ulepszenie 1) — nazwa] 끝없는 피어남
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855604].levelList[level=1].name
   limit: do 40 znaków
   EN: Endless Blooming
   PL: Nieskończone kwitnienie
984. [Umiejętność wroga [855604] (ulepszenie 1) — opis] 면류관이 없는 대상 우선 공격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855604].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes enemies without Crown of Thorns
   PL: Atakuje najpierw cel bez Korony
985. [Umiejętność wroga [855604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1, 속박 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze and 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1, Spętanie 1
986. [Umiejętność wroga [855604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 면류관 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply Crown of Thorns
   PL: [OnSucceedAttack] Nakłada: Korona
987. [Umiejętność wroga [855604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 30 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core heals 30 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 30 pkt HP
988. [Umiejętność wroga [855605] (ulepszenie 1) — nazwa] 단절의 벽
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855605].levelList[level=1].name
   limit: do 40 znaków
   EN: Wall Of Separation
   PL: Mur rozłąki
989. [Umiejętność wroga [855605] (ulepszenie 1) — opis] 생존한 장미 유닛 당 위력 +2\n생존한 장미가 없으면 다음 턴에 취약 2를 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Power +2 for each surviving Rose\nIf there are no surviving Roses, gain 2 Fragile next turn
   PL: Moc +2 za każdą żywą jednostkę Różę\nGdy nie ma żywej róży, zyskuje na następną turę: Podatność 2
990. [Umiejętność wroga [855605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 30 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 987 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [855606] (ulepszenie 1) — nazwa] 영원을 바라며
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855606].levelList[level=1].name
   limit: do 40 znaków
   EN: Wishing for Eternity
   PL: Pragnąc wieczności
992. [Umiejętność wroga [855606] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 무작위 장미 1개에게 공격 위력 증가 1 부여\n보호막이 있는동안 피격 시 공격자에게 침잠 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855606].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Apply 1 Attack Power Up to 1 random Rose next turn\nIf attacked while Shielded, inflict 1 Sinking on the attacker
   PL: [StartBattle] Nakłada na następną turę na 1 losową różę: Wzrost Mocy Ataku 1\nDopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: Zatonięcie 1
993. [Umiejętność wroga [855607] (ulepszenie 1) — nazwa] 함께 이 곳에서
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855607].levelList[level=1].name
   limit: do 40 znaków
   EN: Here, With You
   PL: Tu, razem
994. [Umiejętność wroga [855607] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 무작위 장미 1개에게 수비 위력 증가 1 부여\n보호막이 있는동안 피격 시 공격자에게 침잠 1 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855607].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Apply 1 Defense Power Up to 1 random Rose next turn\nIf attacked while Shielded, inflict 1 Sinking on the attacker
   PL: [StartBattle] Nakłada na następną turę na 1 losową różę: Wzrost Mocy Obrony 1\nDopóki ma Tarczę, po przyjęciu ciosu nakłada na atakującego: Zatonięcie 1
995. [Umiejętność wroga [856401] (ulepszenie 1) — nazwa] 타오르는 분노
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856401].levelList[level=1].name
   limit: do 40 znaków
   EN: Burning Wrath
   PL: Płonący gniew
996. [Umiejętność wroga [856401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 2
997. [Umiejętność wroga [856401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 996 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Umiejętność wroga [856401] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 996 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [856402] (ulepszenie 1) — nazwa] 흩날리는 분노
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856402].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Wrath
   PL: Rozsiany gniew
1000. [Umiejętność wroga [856402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie (licznik +2)
1001. [Umiejętność wroga [856402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Umiejętność wroga [856501] (ulepszenie 1) — nazwa] 다가오는 색욕
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].name
   limit: do 40 znaków
   EN: Approaching Lust
   PL: Nadciągająca żądza
1003. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2
1004. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje przełamanie równe 50% zadanych obrażeń
1005. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Umiejętność wroga [856501] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Umiejętność wroga [856502] (ulepszenie 1) — nazwa] 파고드는 색욕
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856502].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Lust
   PL: Wdzierająca się żądza
1010. [Umiejętność wroga [856502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +2)
1011. [Umiejętność wroga [856502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1010 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Umiejętność wroga [856502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 1010 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [856601] (ulepszenie 1) — nazwa] 굳어진 나태
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856601].levelList[level=1].name
   limit: do 40 znaków
   EN: Petrified Sloth
   PL: Skamieniałe lenistwo
1014. [Umiejętność wroga [856601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 8 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 8 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 8
1015. [Umiejętność wroga [856602] (ulepszenie 1) — nazwa] 완고한 나태
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856602].levelList[level=1].name
   limit: do 40 znaków
   EN: Stubborn Sloth
   PL: Uparte lenistwo
1016. [Umiejętność wroga [856602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 8 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1014 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1017. [Umiejętność wroga [856602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] Wywołuje: Wybuch Drżenia
1018. [Umiejętność wroga [856603] (ulepszenie 1) — nazwa] 잠든 나태
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856603].levelList[level=1].name
   limit: do 40 znaków
   EN: Slumbering Sloth
   PL: Uśpione lenistwo
1019. [Umiejętność wroga [856603] (ulepszenie 1) — opis] 보호막이 있는동안 피격 시 자신과 대상에게 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856603].levelList[level=1].desc
   limit: do 120 znaków
   EN: If attacked while Shielded, trigger Tremor Burst on self and the attacker
   PL: Dopóki ma Tarczę, po przyjęciu ciosu wywołuje Wybuch Drżenia na sobie i celu
1020. [Umiejętność wroga [856701] (ulepszenie 1) — nazwa] 게걸스런 탐식
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856701].levelList[level=1].name
   limit: do 40 znaków
   EN: Voracious Gluttony
   PL: Żarłoczne obżarstwo
1021. [Umiejętność wroga [856701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 893 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [Umiejętność wroga [856702] (ulepszenie 1) — nazwa] 무성한 탐식
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856702].levelList[level=1].name
   limit: do 40 znaków
   EN: Prevalent Gluttony
   PL: Bujne obżarstwo
1023. [Umiejętność wroga [856702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +4 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +4)
1024. [Umiejętność wroga [856703] (ulepszenie 1) — nazwa] 쉼 없는 탐식
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856703].levelList[level=1].name
   limit: do 40 znaków
   EN: Restless Gluttony
   PL: Nienasycone obżarstwo
1025. [Umiejętność wroga [856703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by 25% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 25% zadanych obrażeń
1026. [Umiejętność wroga [856703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1025 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Umiejętność wroga [856703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 1025 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Umiejętność wroga [856703] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856703].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 1025 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Umiejętność wroga [856801] (ulepszenie 1) — nazwa] 넘치는 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856801].levelList[level=1].name
   limit: do 40 znaków
   EN: Overflowing Gloom
   PL: Przelewające się przygnębienie
1030. [Umiejętność wroga [856801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 6 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 6
1031. [Umiejętność wroga [856802] (ulepszenie 1) — nazwa] 차오르는 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856802].levelList[level=1].name
   limit: do 40 znaków
   EN: Rising Gloom
   PL: Wzbierające przygnębienie
1032. [Umiejętność wroga [856802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
1033. [Umiejętność wroga [856802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1032 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Umiejętność wroga [856803] (ulepszenie 1) — nazwa] 감싼 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856803].levelList[level=1].name
   limit: do 40 znaków
   EN: Embracing Gloom
   PL: Otulające przygnębienie
1035. [Umiejętność wroga [856803] (ulepszenie 1) — opis] 보호막이 있는동안 피격 시 자신과 대상에게 침잠 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856803].levelList[level=1].desc
   limit: do 120 znaków
   EN: If attacked while Shielded, inflict +1 Sinking Count on self and the attacker
   PL: Dopóki ma Tarczę, po przyjęciu ciosu licznik Zatonięcia +1 sobie i celowi
1036. [Umiejętność wroga [856901] (ulepszenie 1) — nazwa] 내뱉은 오만
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856901].levelList[level=1].name
   limit: do 40 znaków
   EN: Spouting Pride
   PL: Wypluta pycha
1037. [Umiejętność wroga [856901] (ulepszenie 1) — opis] [WhenUse] 모든 아군에게 호흡 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Apply 3 Poise to all allies
   PL: [WhenUse] Nakłada na wszystkich sojuszników: Oddech 3
1038. [Umiejętność wroga [856902] (ulepszenie 1) — nazwa] 치켜든 오만
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856902].levelList[level=1].name
   limit: do 40 znaków
   EN: Erect Pride
   PL: Zadarta pycha
1039. [Umiejętność wroga [856902] (ulepszenie 1) — opis] [WhenUse] 모든 아군의 호흡 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] All allies gain +2 Poise Count
   PL: [WhenUse] Licznik Oddechu wszystkich sojuszników +2
1040. [Umiejętność wroga [856902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 호흡 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +1 Poise Count
   PL: [OnSucceedAttack] Zyskuje: Oddech (licznik +1)
1041. [Umiejętność wroga [856902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 호흡 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1040 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [856903] (ulepszenie 1) — nazwa] 날 선 오만
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856903].levelList[level=1].name
   limit: do 40 znaków
   EN: Touchy Pride
   PL: Drażliwa pycha
1043. [Umiejętność wroga [857001] (ulepszenie 1) — nazwa] 쌓이는 질투
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].name
   limit: do 40 znaków
   EN: Heaping Envy
   PL: Narastająca zazdrość
1044. [Umiejętność wroga [857001] (ulepszenie 1) — opis] [WhenUse] 자신의 충전 횟수 3 증가\n[DefeatDuel] 자신의 충전 횟수 3 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 Charge Count\n[DefeatDuel] Spend 3 Charge Count
   PL: [WhenUse] Zyskuje: Ładunek (licznik +3)\n[DefeatDuel] Zużywa: Ładunek (licznik 3)
1045. [Umiejętność wroga [857001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +1 Charge Count
   PL: [OnSucceedAttack] Zyskuje: Ładunek (licznik +1)
1046. [Umiejętność wroga [857001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1045 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Umiejętność wroga [857002] (ulepszenie 1) — nazwa] 뻗어가는 질투
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857002].levelList[level=1].name
   limit: do 40 znaków
   EN: Spreading Envy
   PL: Rozrastająca się zazdrość
1048. [Umiejętność wroga [857002] (ulepszenie 1) — opis] [WhenUse] 충전 횟수를 10 소모하여 코인 위력 +4
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Spend 10 Charge to gain +4 Coin Power
   PL: [WhenUse] Zużywa: Ładunek (licznik 10), by zyskać: moc monety +4
1049. [Umiejętność wroga [856001] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856001].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Leap
   PL: Skok międzywymiarowy
1050. [Umiejętność wroga [856001] (ulepszenie 1) — opis] 이 차원이 남아있다면, 피해량이 10% 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856001].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, deal +10% damage
   PL: Jeśli ten wymiar pozostał: obrażenia +10%
1051. [Umiejętność wroga [856101] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856101].levelList[level=1].name
   (powtórzenie elementu 1049 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Umiejętność wroga [856101] (ulepszenie 1) — opis] 이 차원이 남아있다면, 최대 체력이 20% 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856101].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, max HP +20%
   PL: Jeśli ten wymiar pozostał: maks. HP +20%
1053. [Umiejętność wroga [856201] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856201].levelList[level=1].name
   (powtórzenie elementu 1049 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [856201] (ulepszenie 1) — opis] 이 차원이 남아있다면, 속도 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856201].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, gain 1 Speed
   PL: Jeśli ten wymiar pozostał: szybkość +1
1055. [Umiejętność wroga [856301] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856301].levelList[level=1].name
   (powtórzenie elementu 1049 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Umiejętność wroga [856301] (ulepszenie 1) — opis] 이 차원이 남아있다면, 코인 위력 +1
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856301].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, Coin Power +1
   PL: Jeśli ten wymiar pozostał: moc monety +1
1057. [Umiejętność wroga [854406] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].name
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [854406] (ulepszenie 1) — opis] [EndBattle] 다시 붙여진 저주 부적 전부 소멸\n[WhenUse] 가지고 있는 <sprite name="ReattachedCurseTag"><color=#a16a3b><u><link="ReattachedCurseTag">다시 붙여진 저주 부적</color></link></u>이 10개 이상이면, 코인 위력 -1
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].desc
   (powtórzenie elementu 832 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 833 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 793 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1064. [Umiejętność wroga [854406] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854406].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 838 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
