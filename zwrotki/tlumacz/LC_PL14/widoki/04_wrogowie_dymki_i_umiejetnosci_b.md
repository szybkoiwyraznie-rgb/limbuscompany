# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część b) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c10p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c10p2
- grupa rozdziału/trybu: `a1c10p2` · plik: `Skills_Abnormality-a1c10p2.json`

1. [Umiejętność wroga [150301] (ulepszenie 1) — nazwa] 돌려줘…
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].name
   limit: do 40 znaków
   EN: Give It Back...
   PL: Oddaj…
2. [Umiejętność wroga [150301] (ulepszenie 1) — opis] 대상이 수비 스킬을 장착했으면 피해량 -90%\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 대상의 [TangleBlackYarn] 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: If target has equipped Defense Skills, deal -90% damage\nClash Power +1 for every [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 5 [TangleBlackYarn] on target (max 2)
   PL: Jeśli cel ma założoną umiejętność obronną: obrażenia -90%\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 5 pkt efektu [TangleBlackYarn] celu: moc bazowa +1 (maks. 2)
3. [Umiejętność wroga [150301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
4. [Umiejętność wroga [150301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 2 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 2
5. [Umiejętność wroga [150301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
6. [Umiejętność wroga [150301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [Umiejętność wroga [150302] (ulepszenie 1) — nazwa] 내놔….
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].name
   limit: do 40 znaków
   EN: Hand It Over...
   PL: Dawaj…
8. [Umiejętność wroga [150302] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 합 위력 +1 (최대 8)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nGain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Clash Power +1 for every 3 [TangleBlackYarn] on the main target (max 8)
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] głównego celu: siła starcia +1 (maks. 8)
9. [Umiejętność wroga [150302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Umiejętność wroga [150302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [Umiejętność wroga [150302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Umiejętność wroga [150302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 3 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 3
13. [Umiejętność wroga [150302] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] If target <color=#ff6000><mark=#ff000040><b><u>has 15+ [TangleBlackYarn], Stagger target</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn] celu wynosi co najmniej 15, wprawia cel w stan przełamania</u></b></mark></color>
14. [Umiejętność wroga [150303] (ulepszenie 1) — nazwa] 앗아가지마….
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150303].levelList[level=1].name
   limit: do 50 znaków
   EN: Don't Take It Away From Me...
   PL: Nie zabieraj…
15. [Umiejętność wroga [150303] (ulepszenie 1) — opis] 자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 5당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150303].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: Gain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 5 [TangleBlackYarn] on the main target (max 2)
   PL: Siła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 5 pkt efektu [TangleBlackYarn] głównego celu: moc bazowa +1 (maks. 2)
16. [Umiejętność wroga [150303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
17. [Umiejętność wroga [150303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność wroga [150304] (ulepszenie 1) — nazwa] 엉키고 엉킨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].name
   limit: do 40 znaków
   EN: Coiled and Tangled
   PL: Splątane i Skłębione
19. [Umiejętność wroga [150304] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 +1\n[WhenUse] 대상의 [TangleBlackYarn] 3당, 합 위력 +1 (최대 8)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nGain Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Clash Power +1 for every 3 [TangleBlackYarn] on target (max 8)
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia +1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] celu: siła starcia +1 (maks. 8)
20. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 4 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +4 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +4)
21. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [TangleBlackYarn]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [TangleBlackYarn] 1
23. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Umiejętność wroga [150304] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150304].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [150305] (ulepszenie 1) — nazwa] 옛것의 몸부림
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrashing of an Elden Being
   PL: Szamotanina Pradawnego Bytu
30. [Umiejętność wroga [150305] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 -1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 기본 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [TangleBlackYarn]이 15 이상이면, 기본 위력 +3
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeavyBlackYarn], [WhenUse], [TangleBlackYarn]
   znaczenie tagów: [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\nLose Clash Power equal to [HeavyBlackYarn] on self\n[WhenUse] Base Power +1 for every 3 [TangleBlackYarn] on the main target (max 3)\n[WhenUse] If the main target has 15+ [TangleBlackYarn], Base Power +3
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\nSiła starcia -1 za każdy punkt efektu [HeavyBlackYarn] na sobie\n[WhenUse] Za każde 3 pkt efektu [TangleBlackYarn] głównego celu: moc bazowa +1 (maks. 3)\n[WhenUse] Jeśli [TangleBlackYarn] głównego celu wynosi co najmniej 15: moc bazowa +3
31. [Umiejętność wroga [150305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność wroga [150305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [150305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [150305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność wroga [150305] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150305].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [150306] (ulepszenie 1) — nazwa] 뒤엉킴
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].name
   limit: do 40 znaków
   EN: Tangling
   PL: Splątanie
37. [Umiejętność wroga [150306] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n자신의 [HeavyBlackYarn]만큼 합위력 -1\n[WhenUse] 메인 타겟의 [TangleBlackYarn] 3당, 기본 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [TangleBlackYarn]이 15 이상이면, 기본 위력 +3
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [150306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
39. [Umiejętność wroga [150306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] Inflict 5 [TangleBlackYarn]
   PL: [OnSucceedAttack] Nakłada: [TangleBlackYarn] 5
40. [Umiejętność wroga [150306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
41. [Umiejętność wroga [150306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność wroga [150307] (ulepszenie 1) — nazwa] 무저갱의 아가리
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].name
   limit: do 40 znaków
   EN: Abyssal Maw
   PL: Paszcza Otchłani
43. [Umiejętność wroga [150307] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[StartBattle] 대상의 [TangleBlackYarn] 2당, 기본 위력 +1, 피해량 +10%
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [TangleBlackYarn]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[StartBattle] Base Power +1 and deal +10% damage for every 2 [TangleBlackYarn] on target
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\n[StartBattle] Za każde 2 pkt efektu [TangleBlackYarn] celu: moc bazowa +1, obrażenia +10%
44. [Umiejętność wroga [150307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [TangleBlackYarn] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [TangleBlackYarn]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [TangleBlackYarn] 5
45. [Umiejętność wroga [150307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [DefeatDuelAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn] 10 제거</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuelAttack], [TangleBlackYarn]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [DefeatDuelAttack] <color=#ff6000><mark=#ff000040><b><u>Remove 10 [TangleBlackYarn]</u></b></mark></color> on target
   PL: [DefeatDuelAttack] <color=#ff6000><mark=#ff000040><b><u>Usuwa z celu: [TangleBlackYarn] 10</u></b></mark></color>
46. [Umiejętność wroga [150307] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태</u></b></mark></color>이거나 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 20 이상</u></b></mark></color>이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [TangleBlackYarn]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TangleBlackYarn] = 뒤엉킴 / Tangling
   EN: [OnSucceedAttack] If target is <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color> or if target <color=#ff6000><mark=#ff000040><b><u>has 20+ [TangleBlackYarn]</u></b></mark></color>, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli cel jest w <color=#ff6000><mark=#ff000040><b><u>stanie przełamania</u></b></mark></color> lub <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn] celu wynosi co najmniej 20</u></b></mark></color>: ponowne użycie tej monety (1 raz na umiejętność)
47. [Umiejętność wroga [150307] (ulepszenie 1) — moneta 1, efekt 4 — opis] [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상 최대 체력의 150%만큼 고정 피해</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 150% of target's max HP</u></b></mark></color>
   PL: [ReUseOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Stałe obrażenia równe 150% maks. HP celu</u></b></mark></color>
48. [Umiejętność wroga [150308] (ulepszenie 1) — nazwa] 씻어내기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150308].levelList[level=1].name
   limit: do 40 znaków
   EN: Cleansing
   PL: Obmycie
49. [Umiejętność wroga [150308] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상의 [TangleBlackYarn] 2당, 기본 위력 +1\n[WinDuel] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]을 모두 제거</u></b></mark></color>하고, 이 스킬을 사용한 부위의 [SickBlackYarn]을 모두 제거\n[DefeatDuel] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]을 모두 제거</u></b></mark></color>하고, 이 스킬을 사용한 부위의 [SickBlackYarn] 절반 감소 (소수점 올림)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150308].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DuelCounter], [WhenUse], [TangleBlackYarn], [WinDuel], [SickBlackYarn], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [TangleBlackYarn] = 뒤엉킴 / Tangling; [WinDuel] = [합 승리시] / [Clash Win]; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] Base Power +1 for every 2 [TangleBlackYarn] on target\n[WinDuel] <color=#ff6000><mark=#ff000040><b><u>Remove all [TangleBlackYarn] on target</u></b></mark></color>, then remove all [SickBlackYarn] from the Part that used this Skill\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Remove all [TangleBlackYarn] on target</u></b></mark></color>, then halve the [SickBlackYarn] from the Part that used this Skill (rounded up)
   PL: [DuelCounter]\n[WhenUse] Za każde 2 pkt efektu [TangleBlackYarn] celu: moc bazowa +1\n[WinDuel] <color=#ff6000><mark=#ff000040><b><u>Całkowicie usuwa z celu: [TangleBlackYarn]</u></b></mark></color>, a z części, która użyła tej umiejętności, całkowicie usuwa: [SickBlackYarn]\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Całkowicie usuwa z celu: [TangleBlackYarn]</u></b></mark></color>, a [SickBlackYarn] części, która użyła tej umiejętności, maleje o połowę (z zaokrągleniem w górę)
50. [Umiejętność wroga [150308] (ulepszenie 1) — tekst klimatyczny] 하지만 백화점의 시대에서 옛 시대의 잔재는 씻겨지지 않는다.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150308].levelList[level=1].flavor
   limit: do 130 znaków
   EN: Alas, the remnants of the elden age cannot be cleansed away in the Age of the Department Store.
   PL: Lecz w epoce domów towarowych osadu dawnych czasów nie da się zmyć.
51. [Umiejętność wroga [150308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [150308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
53. [Umiejętność wroga [150101] (ulepszenie 1) — nazwa] 봄의 탄생
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].name
   limit: do 40 znaków
   EN: Spring's Genesis
   PL: Narodziny Wiosny
54. [Umiejętność wroga [150101] (ulepszenie 1) — opis] [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -5</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [EndSkill], [FlowerLaurelWreath]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 5 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreath]
   PL: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -5</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreath]
55. [Umiejętność wroga [150101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
56. [Umiejętność wroga [150101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
57. [Umiejętność wroga [150101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [150101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
59. [Umiejętność wroga [150102] (ulepszenie 1) — nazwa] 가을의 저뭄
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150102].levelList[level=1].name
   limit: do 40 znaków
   EN: Autumn's Passing
   PL: Zmierzch Jesieni
60. [Umiejętność wroga [150102] (ulepszenie 1) — opis] [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -5</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150102].levelList[level=1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność wroga [150102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
62. [Umiejętność wroga [150102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
63. [Umiejętność wroga [150103] (ulepszenie 1) — nazwa] 사람이 되고 싶었던 인형
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150103].levelList[level=1].name
   limit: do 50 znaków
   EN: A Doll Who Yearned to be Human
   PL: Lalka, która chciała być człowiekiem
64. [Umiejętność wroga [150103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150103].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Vibration], [Sinking], [EndSkill], [FlowerLaurelWreath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreath]
   PL: [WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] celu: moc końcowa +1 (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreath]
65. [Umiejętność wroga [150103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
66. [Umiejętność wroga [150103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 정신력 피해
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal SP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Zadaje obrażenia Poczytalności równe mocy efektu [Sinking] celu
67. [Umiejętność wroga [150104] (ulepszenie 1) — nazwa] 인형이 되고 싶었던 사람
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].name
   limit: do 50 znaków
   EN: A Human Who Yearned to be a Doll
   PL: Człowiek, który chciał być lalką
68. [Umiejętność wroga [150104] (ulepszenie 1) — opis] [WideAreaRampage]\n[WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WideAreaRampage], [WhenUse], [Vibration], [Sinking], [EndSkill], [FlowerLaurelWreath]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [WideAreaRampage]\n[WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreath]
   PL: [WideAreaRampage]\n[WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] głównego celu: moc końcowa +1 (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność wszystkich celów -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreath]
69. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AlriuneSillage] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneSillage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneSillage] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 5 [AlriuneSillage]
   PL: [OnSucceedAttack] Nakłada: [AlriuneSillage] 5
71. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AlriuneSillage] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets of the attack
   PL: Ta moneta trafia wszystkie cele ataku
75. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
76. [Umiejętność wroga [150104] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150104].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [150105] (ulepszenie 1) — nazwa] 좋은 향기가 나는 월계관
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150105].levelList[level=1].name
   limit: do 40 znaków
   EN: Fragrant Laurel Wreath
   PL: Wonny Wieniec Laurowy
78. [Umiejętność wroga [150105] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n이 스킬은 피해를 주지 않고, 대상의 [Sinking]을 발동 시키지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [FlowerLaurelWreath]을 부여함 (턴당 1회)</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150105].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Sinking], [EndSkill], [FlowerLaurelWreath]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: <color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\nThis Skill does not deal damage and does not activate [Sinking] on target\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Apply [FlowerLaurelWreath] on target (once per turn)</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</color></mark></b></u>\nTa umiejętność nie zadaje obrażeń i nie wywołuje efektu [Sinking] celu\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Nakłada na cel: [FlowerLaurelWreath] (1 raz na turę)</color></mark></b></u>
79. [Umiejętność wroga [150105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność wroga [150105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 정신력 20 회복
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target heals 20 SP
   PL: [OnSucceedAttack] Cel odzyskuje 20 pkt Poczytalności
81. [Umiejętność wroga [150106] (ulepszenie 1) — nazwa] 흙으로 돌아가고자 하는 소망을 품고
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].name
   limit: do 60 znaków
   EN: Bearing the hope to return to dust...
   PL: W nadziei powrotu do prochu…
82. [Umiejętność wroga [150106] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [FlowerLaurelWreath]이 없으면, 최종 위력 +5</color></mark></b></u>\n[DefeatDuel]\n- 피해량 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Sinking]을 발동 시키지 않음\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외\n[EndSkillAll] 자신의 [AlriunePetal]을 0으로 초기화
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Vibration], [Sinking], [FlowerLaurelWreath], [DefeatDuel], [EndSkill], [EndSkillAll], [AlriunePetal]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [EndSkillAll] = [스킬 종료시] / [Skill End]; [AlriunePetal] = 꽃잎 / Petals
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target does not have [FlowerLaurelWreath], Final Power +5</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Sinking] on target\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreath]\n[EndSkillAll] Reset [AlriunePetal] on self to 0 Stack
   PL: [WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] głównego celu: moc końcowa +1 (maks. 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli główny cel nie ma efektu [FlowerLaurelWreath]: moc końcowa +5</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektu [Sinking] celu\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność wszystkich celów -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreath]\n[EndSkillAll] [AlriunePetal] na sobie spada do 0
83. [Umiejętność wroga [150106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Umiejętność wroga [150106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillage]만큼 [Vibration] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AlriuneSillage], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AlriuneSillage] = 잔향 / Faint Aroma; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Vibration] Potency equal to [AlriuneSillage] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada moc efektu [Vibration] równą wartości efektu [AlriuneSillage] celu (dla każdego celu osobno)
85. [Umiejętność wroga [150106] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillage]만큼 [Sinking] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AlriuneSillage], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AlriuneSillage] = 잔향 / Faint Aroma; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Sinking] Potency equal to [AlriuneSillage] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada moc efektu [Sinking] równą wartości efektu [AlriuneSillage] celu (dla każdego celu osobno)
86. [Umiejętność wroga [150106] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
87. [Umiejętność wroga [150107] (ulepszenie 1) — nazwa] 살고자 하는 모든 것들과 무덤으로 돌아가리
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150107].levelList[level=1].name
   limit: do 90 znaków
   EN: ... It shall go back to the grave with all that desires to live
   PL: …wróci do grobu ze wszystkim, co pragnie żyć
88. [Umiejętność wroga [150107] (ulepszenie 1) — opis] [CantDuel] [CantChangeTarget]\n이 스킬은 대상의 수비 스킬을 발동 시키지 않음\n대상이 패닉 또는 침식 상태가 아니면 공격이 취소됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150107].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantDuel] [CantChangeTarget]\nThis Skill does not trigger the target's Defense Skill\nIf target is not Panicked or Corroded, cancel this attack
   PL: [CantDuel] [CantChangeTarget]\nTa umiejętność nie uruchamia umiejętności obronnej celu\nJeśli cel nie jest w stanie Paniki ani Korozji, atak zostaje anulowany
89. [Umiejętność wroga [150107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상 최대 체력의 120%만큼 고정 피해
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal fixed damage equal to 120% of target's max HP
   PL: [OnSucceedAttack] Stałe obrażenia równe 120% maks. HP celu
90. [Umiejętność wroga [150108] (ulepszenie 1) — nazwa] 모두의 마음 속 욕망이 꽃으로 대체될 때가 온다면...
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150108].levelList[level=1].name
   limit: do 90 znaków
   EN: When flowers substitute all the desire in everyone's hearts...
   PL: Gdy kwiaty zastąpią żądze we wszystkich sercach…
91. [Umiejętność wroga [150108] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬은 피해를 주지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -25</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150108].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [EndSkill], [FlowerLaurelWreath]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not deal damage\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 25 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreath]
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nTa umiejętność nie zadaje obrażeń\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -25</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreath]
92. [Umiejętność wroga [150108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Umiejętność wroga [150108] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 침잠 10 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: Zatonięcie 10
94. [Umiejętność wroga [150201] (ulepszenie 1) — nazwa] 꽃무더기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150201].levelList[level=1].name
   limit: do 40 znaków
   EN: Flower Mound
   PL: Kopiec Kwiatów
95. [Umiejętność wroga [150201] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150201].levelList[level=1].desc
   limit: do 120 znaków
   EN: This Skill's damage is fixed to 0
   PL: Obrażenia tej umiejętności zawsze wynoszą 0
96. [Umiejętność wroga [150201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AlriuneSillage] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneSillage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneSillage] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 1 [AlriuneSillage]
   PL: [OnSucceedAttack] Nakłada: [AlriuneSillage] 1
97. [Umiejętność wroga [150201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AlriuneSillage] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność wroga [150202] (ulepszenie 1) — nazwa] 마음의 균열
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150202].levelList[level=1].name
   limit: do 40 znaków
   EN: A Crack in the Heart
   PL: Pęknięcie w Sercu
99. [Umiejętność wroga [150202] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 위력 합 3개당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150202].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 (sum of Potency of negative effects on target) (max 2)
   PL: Obrażenia tej umiejętności zawsze wynoszą 0\n[WhenUse] Za każde 3 pkt sumy mocy negatywnych efektów celu: moc końcowa +1 (maks. 2)
100. [Umiejętność wroga [150202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
101. [Umiejętność wroga [150202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
102. [Umiejętność wroga [150202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
103. [Umiejętność wroga [150203] (ulepszenie 1) — nazwa] 휘감아드는 절망
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150203].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Despair
   PL: Oplatająca Rozpacz
104. [Umiejętność wroga [150203] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 합 3개당 최종 위력 +1 (최대 3)\n[DefeatDuel]\n- 대상의 [Sinking]을 발동 시키지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150203].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 types of negative effects on target (max 3)\n[DefeatDuel]\n- Does not activate [Sinking] on target
   PL: Obrażenia tej umiejętności zawsze wynoszą 0\n[WhenUse] Za każde 3 pkt sumy negatywnych efektów celu: moc końcowa +1 (maks. 3)\n[DefeatDuel]\n- Nie wywołuje efektu [Sinking] celu
105. [Umiejętność wroga [150203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność wroga [150203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Umiejętność wroga [150203] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>대상의 [Sinking] 위력만큼 정신력 피해</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150203].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Deal SP damage equal to [Sinking] Potency on target</color></mark></b></u>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Zadaje obrażenia Poczytalności równe mocy efektu [Sinking] celu</color></mark></b></u>
108. [Umiejętność wroga [151901] (ulepszenie 1) — nazwa] 시동
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151901].levelList[level=1].name
   limit: do 40 znaków
   EN: Revving Up
   PL: Rozruch
109. [Umiejętność wroga [151901] (ulepszenie 1) — opis] [StartBattle]\n<color=#ff6000><mark color=#ff000040><b><u>- 자신의 최대 체력의 30%만큼 보호막을 얻음</color></mark></b></u>\n- 자신의 [ChargeKhaki] 횟수를 최대로 회복\n- 다음 턴에 [SpreadingDye] 1 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151901].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [StartBattle], [ChargeKhaki], [SpreadingDye]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [SpreadingDye] = 글로스 미디엄 / Gloss Medium
   EN: [StartBattle]\n<color=#ff6000><mark color=#ff000040><b><u>- Gain Shield equal to 30% of this unit's max HP</color></mark></b></u>\n- Regain [ChargeKhaki] Count up to the maximum cap\n- Gain 1 [SpreadingDye] next turn
   PL: [StartBattle]\n<color=#ff6000><mark color=#ff000040><b><u>- Zyskuje Tarczę równą 30% maks. HP</color></mark></b></u>\n- Odzyskuje maksymalny licznik efektu [ChargeKhaki]\n- Zyskuje na następną turę: [SpreadingDye] 1
110. [Umiejętność wroga [151902] (ulepszenie 1) — nazwa] 실 걸기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151902].levelList[level=1].name
   limit: do 40 znaków
   EN: Threading
   PL: Nawlekanie
111. [Umiejętność wroga [151902] (ulepszenie 1) — opis] 자신의 [ChargeKhaki] 위력 2당 합 위력 +1 (최대 3)\n[WhenUse] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151902].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki], [WhenUse], [Agility]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste
   EN: Clash Power +1 for every 2 [ChargeKhaki] Potency on self (max 3)\n[WhenUse] Gain 1 [Agility] next turn
   PL: Za każde 2 pkt mocy [ChargeKhaki] na sobie: siła starcia +1 (maks. 3)\n[WhenUse] Zyskuje na następną turę: [Agility] 1
112. [Umiejętność wroga [151902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Umiejętność wroga [151902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [Binding] 1 부여</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Inflict 1 [Binding] next turn</color></mark></b></u>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Nakłada na następną turę: [Binding] 1</color></mark></b></u>
114. [Umiejętność wroga [151903] (ulepszenie 1) — nazwa] 환봉
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].name
   limit: do 40 znaków
   EN: Lockstitch
   PL: Ścieg Łańcuszkowy
115. [Umiejętność wroga [151903] (ulepszenie 1) — opis] 자신의 속도가 대상보다 높으면, 피해량 +20%\n자신의 [ChargeKhaki] 위력 2당 코인 위력 +1 (최대 2)\n[WhenUse] [ChargeKhaki] 횟수 4 소모하여, 코인 위력 +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 속도가 대상보다 빠르거나 자신의 체력이 50% 미만일 때,</color></mark></b></u>\n- 모든 코인이 [SuperCoin]으로 변경됨\n- (대상과의 속도 차이 x 15)%만큼 피해량 증가[TabExplain] (최대 40%)\n<color=#ff6000><mark color=#ff000040><b><u>[DefeatDuel] 다음 턴에 [Binding] 1 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChargeKhaki], [WhenUse], [SuperCoin], [TabExplain], [DefeatDuel], [Binding]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [Binding] = 속박 / Bind
   EN: If this unit's Speed is faster than the target's, deal +20% damage\nCoin Power +1 for every 2 [ChargeKhaki] Potency on self (max 2)\n[WhenUse] Consume 4 [ChargeKhaki] Count to gain Coin Power +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If this unit's Speed is faster than the target's, or if this unit has lower than 50% HP</color></mark></b></u>:\n- Convert all Coins to [SuperCoin]s\n- Deal +(Speed difference x 15)% damage (max 40%)\n<color=#ff6000><mark color=#ff000040><b><u>[DefeatDuel] Gain 1 [Binding] next turn</color></mark></b></u>
   PL: Jeśli własna szybkość przewyższa szybkość celu: obrażenia +20%\nZa każde 2 pkt mocy [ChargeKhaki] na sobie: moc monety +1 (maks. 2)\n[WhenUse] Zużywa: [ChargeKhaki] (licznik 4), by zyskać: moc monety +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Gdy własna szybkość przewyższa szybkość celu lub własne HP jest poniżej 50%:</color></mark></b></u>\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- Obrażenia +(różnica szybkości wobec celu x 15)%[TabExplain] (maks. 40%)\n<color=#ff6000><mark color=#ff000040><b><u>[DefeatDuel] Zyskuje na następną turę: [Binding] 1</color></mark></b></u>
116. [Umiejętność wroga [151903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
117. [Umiejętność wroga [151903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [ThreadDye] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ThreadDye]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThreadDye] = 염색실 / Dyed Thread
   EN: [OnSucceedAttack] Inflict 1 [ThreadDye]
   PL: [OnSucceedAttack] Nakłada: [ThreadDye] 1
118. [Umiejętność wroga [151903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ThreadDye] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ThreadDye]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ThreadDye] = 염색실 / Dyed Thread
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ThreadDye]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [ThreadDye] 1
119. [Umiejętność wroga [151903] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 이 코인이 [SuperCoin]이면, <color=#ff6000><mark color=#ff000040><b><u>[ChargeKhaki] 횟수 4 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151903].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [OnSucceedAttack], [SuperCoin], [ChargeKhaki]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] If this is an [SuperCoin], <color=#ff6000><mark color=#ff000040><b><u>Gain +4 [ChargeKhaki] Count</color></mark></b></u>
   PL: [OnSucceedAttack] Jeśli ta moneta to [SuperCoin]: <color=#ff6000><mark color=#ff000040><b><u>Zyskuje: [ChargeKhaki] (licznik +4)</color></mark></b></u>
120. [Umiejętność wroga [151904] (ulepszenie 1) — nazwa] 본봉
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].name
   limit: do 40 znaków
   EN: Chainstitch
   PL: Ścieg Stębnowy
121. [Umiejętność wroga [151904] (ulepszenie 1) — opis] 자신의 속도가 대상보다 높으면, 피해량 +20%\n자신의 [ChargeKhaki] 위력 2당 코인 위력 +1 (최대 2)\n[WhenUse] [ChargeKhaki] 횟수 4 소모하여, 코인 위력 +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 속도가 대상보다 빠르거나 자신의 체력이 50% 미만일 때,</color></mark></b></u>\n- 모든 코인이 [SuperCoin]으로 변경됨\n- (대상과의 속도 차이 x 15)%만큼 피해량 증가[TabExplain] (최대 40%)\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChargeKhaki], [WhenUse], [SuperCoin], [TabExplain], [WinDuel], [Agility]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste
   EN: If this unit's Speed is faster than the target's, deal +20% damage\nCoin Power +1 for every 2 [ChargeKhaki] Potency on self (max 2)\n[WhenUse] Consume 4 [ChargeKhaki] Count to gain Coin Power +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If this unit's Speed is faster than the target's, or if this unit has lower than 50% HP</color></mark></b></u>:\n- Convert all Coins to [SuperCoin]s\n- Deal +(Speed difference x 15)% damage (max 40%)\n[WinDuel] Gain 1 [Agility] next turn
   PL: Jeśli własna szybkość przewyższa szybkość celu: obrażenia +20%\nZa każde 2 pkt mocy [ChargeKhaki] na sobie: moc monety +1 (maks. 2)\n[WhenUse] Zużywa: [ChargeKhaki] (licznik 4), by zyskać: moc monety +2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Gdy własna szybkość przewyższa szybkość celu lub własne HP jest poniżej 50%:</color></mark></b></u>\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- Obrażenia +(różnica szybkości wobec celu x 15)%[TabExplain] (maks. 40%)\n[WinDuel] Zyskuje na następną turę: [Agility] 1
122. [Umiejętność wroga [151904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
123. [Umiejętność wroga [151904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [ThreadDye] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [151904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ThreadDye] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [151904] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 이 코인이 [SuperCoin]이면, <color=#ff6000><mark color=#ff000040><b><u>[ChargeKhaki] 횟수 4 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151904].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność wroga [151905] (ulepszenie 1) — nazwa] 삼봉 레인보우 오버로크
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].name
   limit: do 60 znaków
   EN: 2-needle Bottom Coverstitch Rainbow Overlock
   PL: Trzyigłowy Rainbow Overlock
127. [Umiejętność wroga [151905] (ulepszenie 1) — opis] [WideAreaRampage]\n속도와 상관없이 이 스킬과 합을 할 수 있음\n자신의 [ChargeKhaki] 위력 2당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeKhaki] 횟수 전부 소모하여, 소모한 [ChargeKhaki] 횟수 1당 피해량 +5%\n[WhenUse] 메인 타겟의 [Laceration] 위력과 [Laceration] 횟수의 합 3당 코인 위력 +1 (최대 3)\n[DefeatDuel]\n- [AttackDmgDown] 10, [Paralysis] 4 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>이번 턴 종료</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WideAreaRampage], [ChargeKhaki], [WhenUse], [Laceration], [DefeatDuel], [AttackDmgDown], [Paralysis], [EndSkillAll]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackDmgDown] = 피해량 감소 / Damage Down; [Paralysis] = 마비 / Paralyze; [EndSkillAll] = [스킬 종료시] / [Skill End]
   EN: [WideAreaRampage]\nCan Clash with this Skill regardless of Speed\nFinal Power +1 for every 2 [ChargeKhaki] Potency on self (max 3)\n[WhenUse] Consume all [ChargeKhaki] Count on self and deal +5% damage for every [ChargeKhaki] Count consumed\n[WhenUse] Coin Power +1 for every 3 ([Laceration] Potency + [Laceration] Count) on the main target (max 3)\n[DefeatDuel]\n- Gain 10 [AttackDmgDown] and 4 [Paralysis]\n- This Skill cannot Stagger the target\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>End this turn</color></mark></b></u>
   PL: [WideAreaRampage]\nZ tą umiejętnością można wejść w starcie bez względu na szybkość\nZa każde 2 pkt mocy [ChargeKhaki] na sobie: moc końcowa +1 (maks. 3)\n[WhenUse] Zużywa cały licznik [ChargeKhaki]; obrażenia +5% za każdy zużyty punkt licznika [ChargeKhaki]\n[WhenUse] Za każde 3 pkt sumy mocy i licznika [Laceration] głównego celu: moc monety +1 (maks. 3)\n[DefeatDuel]\n- Zyskuje: [AttackDmgDown] 10, [Paralysis] 4\n- Obrażenia tej umiejętności nie przełamują celu\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>Kończy bieżącą turę</color></mark></b></u>
128. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
130. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
131. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 2 — opis] 이 코인은 모든 대상에게 적중
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets
   PL: Ta moneta trafia wszystkie cele
139. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target once (target loses 1 [Laceration] Count)
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz) (licznik [Laceration] -1)
140. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [ThreadDye] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ThreadDye]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ThreadDye] = 염색실 / Dyed Thread
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [ThreadDye] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [ThreadDye] 3
141. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 5 — opis] [OnSucceedAttack] [Inactible] 효과를 보유한 대상에게 아래 효과 적용
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Inactible]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Inactible] = 행동 불가 / Immobilized
   EN: [OnSucceedAttack] Apply the following on targets that have [Inactible]
   PL: [OnSucceedAttack] Na cele z efektem [Inactible] działają poniższe efekty
142. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 6 — opis] - 다음 턴에 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#5].desc
   limit: do 120 znaków
   EN: - Become Staggered next turn
   PL: - W następnej turze wprawia w stan przełamania
143. [Umiejętność wroga [151905] (ulepszenie 1) — moneta 4, efekt 7 — opis] - 이 코인 최종 피해량의 20%만큼 색욕 피해
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#6].desc
   limit: do 120 znaków
   EN: - Take (20% of this Coin's final damage) Lust damage
   PL: - Obrażenia od Żądzy równe 20% końcowych obrażeń tej monety
144. [Umiejętność wroga [149501] (ulepszenie 1) — nazwa] 트리밍
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149501].levelList[level=1].name
   limit: do 40 znaków
   EN: Trimming
   PL: Trimming
145. [Umiejętność wroga [149501] (ulepszenie 1) — opis] [WhenUse]\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, 코인 위력 +1\n- [LargeTailoringShears]가 있으면, 피해량 +([LargeTailoringShears] 수치 x 10)% (최대 30%)\n[WhenUse] 자신의 [ChargeKhaki] 횟수가 15 미만이면, 자신의 [ChargeKhaki] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149501].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeKhaki], [LargeTailoringShears]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [LargeTailoringShears] = 꽃가위 / Blossom Scissors
   EN: [WhenUse]\n- At 10+ [ChargeKhaki] Count, Coin Power +1\n- If this unit has [LargeTailoringShears], deal +([LargeTailoringShears] Stack x 10)% damage (max 30%)\n[WhenUse] At fewer than 15 [ChargeKhaki] Count, gain +2 [ChargeKhaki] Count
   PL: [WhenUse]\n- Jeśli [ChargeKhaki] na sobie ma licznik co najmniej 10: moc monety +1\n- Przy efekcie [LargeTailoringShears]: obrażenia +(wartość [LargeTailoringShears] x 10)% (maks. 30%)\n[WhenUse] Jeśli [ChargeKhaki] na sobie ma licznik poniżej 15: Zyskuje: [ChargeKhaki] (licznik +2)
146. [Umiejętność wroga [149501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
147. [Umiejętność wroga [149501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeKhaki] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeKhaki]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] Gain +2 [ChargeKhaki] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeKhaki] (licznik +2)
148. [Umiejętność wroga [149501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [ScissorsMark] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScissorsMark]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScissorsMark] = 마름질 표식 / Mark of Shearing
   EN: [OnSucceedAttack] Inflict 2 [ScissorsMark]
   PL: [OnSucceedAttack] Nakłada: [ScissorsMark] 2
149. [Umiejętność wroga [149502] (ulepszenie 1) — nazwa] 커팅
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].name
   limit: do 40 znaków
   EN: Cutting
   PL: Cutting
150. [Umiejętność wroga [149502] (ulepszenie 1) — opis] [WhenUse]\n- [LargeTailoringShears]가 2 이상이면, 공격 가중치 +1\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeKhaki] 횟수 4 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [LargeTailoringShears], [ChargeKhaki]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LargeTailoringShears] = 꽃가위 / Blossom Scissors; [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: [WhenUse]\n- At 2+ [LargeTailoringShears], gain +1 Atk Weight\n- At 10+ [ChargeKhaki] Count, Coin Power +1\n[WhenUse] Gain +4 [ChargeKhaki] Count
   PL: [WhenUse]\n- Jeśli [LargeTailoringShears] na sobie wynosi co najmniej 2: waga ataku +1\n- Jeśli [ChargeKhaki] na sobie ma licznik co najmniej 10: moc monety +1\n[WhenUse] Zyskuje: [ChargeKhaki] (licznik +4)
151. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3 (licznik +2)
152. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeKhaki] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeKhaki]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] Gain +3 [ChargeKhaki] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeKhaki] (licznik +3)
153. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [ScissorsMark] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [ScissorsMark] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScissorsMark]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScissorsMark] = 마름질 표식 / Mark of Shearing
   EN: [OnSucceedAttack] Inflict 3 [ScissorsMark]
   PL: [OnSucceedAttack] Nakłada: [ScissorsMark] 3
156. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 3, efekt 3 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] 다음 턴에 [FinishedFabric] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [FinishedFabric]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [FinishedFabric] = 재단된 원단 / Cut Fabric
   EN: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] Gain 1 [FinishedFabric] next turn</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] Zyskuje na następną turę: [FinishedFabric] 1</u></b></mark></color>
157. [Umiejętność wroga [149502] (ulepszenie 1) — moneta 3, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeKhaki] 횟수가 12 이상이면, [ChargeKhaki] 횟수 4를 소모하여 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149502].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ChargeKhaki], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] At 12+ [ChargeKhaki] Count, consume 4 [ChargeKhaki] Count to trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli [ChargeKhaki] na sobie ma licznik co najmniej 12, zużywa: [ChargeKhaki] (licznik 4) i wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
158. [Umiejętność wroga [149503] (ulepszenie 1) — nazwa] 고정 그리고 패턴 따라 재단
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].name
   limit: do 50 znaków
   EN: Pin and Trim Along the Patterns
   PL: Przypiąć i Skroić Według Wykroju
159. [Umiejętność wroga [149503] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse]\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, [ChargeKhaki] 횟수 10을 소모하여 코인 위력 +2\n· 자신의 남은 [ChargeKhaki] 횟수를 최대 20까지 소모하여, 소모한 수치 1당 피해량 +1% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- 자신의 [FinishedFabric] 3 감소\n- 피해량 -75%\n- [Paralysis] 4 얻음</u></b></mark></color>\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeKhaki], [DefeatDuel], [FinishedFabric], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [DefeatDuel] = [합 패배] / [Clash Lose]; [FinishedFabric] = 재단된 원단 / Cut Fabric; [Paralysis] = 마비 / Paralyze
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse]\n- At 10+ [ChargeKhaki] Count, consume 10 [ChargeKhaki] Count to gain Coin Power +2\n- Consume up to 20 remaining [ChargeKhaki] Count to deal +1% damage for every Count consumed (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- Lose 3 [FinishedFabric]\n- Deal -75% damage\n- Gain 4 [Paralysis]</u></b></mark></color>\n- Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\n[WhenUse]\n- Jeśli [ChargeKhaki] na sobie ma licznik co najmniej 10, zużywa: [ChargeKhaki] (licznik 10), by zyskać: moc monety +2\n· Zużywa pozostały licznik [ChargeKhaki] na sobie (maks. 20); obrażenia +1% za każdy zużyty punkt (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- [FinishedFabric] na sobie -3\n- Obrażenia -75%\n- Zyskuje: [Paralysis] 4</u></b></mark></color>\n- Obrażenia tej umiejętności nie przełamują celu
160. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeKhaki] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 4
164. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] (licznik +3)
166. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ScissorsMark] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScissorsMark]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScissorsMark] = 마름질 표식 / Mark of Shearing
   EN: [OnSucceedAttack] Inflict 5 [ScissorsMark]
   PL: [OnSucceedAttack] Nakłada: [ScissorsMark] 5
168. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 4, efekt 4 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] 다음 턴에 [FinishedFabric] 3 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [UnBrokenCoinOnSucceedAttack], [FinishedFabric]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [FinishedFabric] = 재단된 원단 / Cut Fabric
   EN: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] Gain 3 [FinishedFabric] next turn</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] Zyskuje na następną turę: [FinishedFabric] 3</u></b></mark></color>
170. [Umiejętność wroga [149503] (ulepszenie 1) — moneta 4, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].coinlist[#3].coindescs[#4].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność wroga [149504] (ulepszenie 1) — nazwa] 쿠페 당 르 비에
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].name
   limit: do 40 znaków
   EN: Coupez dans le Biais
   PL: Coupez Dans le Biais
172. [Umiejętność wroga [149504] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse]\n- [LargeTailoringShears] 수치만큼 공격 가중치 증가 (최대 3)\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, [ChargeKhaki] 횟수 10을 소모하여 코인 위력 +2\n- 자신의 남은 [ChargeKhaki] 횟수를 최대 20까지 소모하여, 소모한 수치 1당 피해량 +1% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- 자신의 [FinishedFabric] 3 감소\n- 피해량 -90%\n- [Paralysis] 4 얻음</u></b></mark></color>\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [LargeTailoringShears], [ChargeKhaki], [DefeatDuel], [FinishedFabric], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LargeTailoringShears] = 꽃가위 / Blossom Scissors; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [DefeatDuel] = [합 패배] / [Clash Lose]; [FinishedFabric] = 재단된 원단 / Cut Fabric; [Paralysis] = 마비 / Paralyze
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse]\n- Gain +([LargeTailoringShears] Stack) Atk Weight (max 3)\n- At 10+ [ChargeKhaki] Count, consume 10 [ChargeKhaki] Count to gain Coin Power +2\n- Consume up to 20 remaining [ChargeKhaki] Count to deal +1% damage for every Count consumed (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- Lose 3 [FinishedFabric]\n- Deal -90% damage\n- Gain 4 [Paralysis]</u></b></mark></color>\n- Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</u></b></mark></color>\n[WhenUse]\n- Waga ataku rośnie o wartość [LargeTailoringShears] (maks. 3)\n- Jeśli [ChargeKhaki] na sobie ma licznik co najmniej 10, zużywa: [ChargeKhaki] (licznik 10), by zyskać: moc monety +2\n- Zużywa pozostały licznik [ChargeKhaki] na sobie (maks. 20); obrażenia +1% za każdy zużyty punkt (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- [FinishedFabric] na sobie -3\n- Obrażenia -90%\n- Zyskuje: [Paralysis] 4</u></b></mark></color>\n- Obrażenia tej umiejętności nie przełamują celu
173. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, [ScissorsMark] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScissorsMark]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScissorsMark] = 마름질 표식 / Mark of Shearing
   EN: [OnSucceedAttack] If it is the main target, inflict 5 [ScissorsMark]
   PL: [OnSucceedAttack] Jeśli to główny cel, nakłada: [ScissorsMark] 5
181. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion] 1회. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (1 raz). [Vibration] celu: licznik -1
182. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 4, efekt 4 — opis] <color=#ff6000><mark=#ff000040><b><u>[UnBrokenCoinOnSucceedAttack] 다음 턴에 [FinishedFabric] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 156 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [149504] (ulepszenie 1) — moneta 4, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 메인 타겟이면 [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].coinlist[#3].coindescs[#4].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] If it is the main target, trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli to główny cel, wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
184. [Umiejętność wroga [149505] (ulepszenie 1) — nazwa] 패턴 따기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149505].levelList[level=1].name
   limit: do 40 znaków
   EN: Patterning
   PL: Kopiowanie Wykroju
185. [Umiejętność wroga [149505] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\n[TailoringTarget]을 타겟함</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [TailoringTarget]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [TailoringTarget] = 수선 대상 / Alteration Target
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nTargets [TailoringTarget]</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nCel ataku: [TailoringTarget]</u></b></mark></color>
186. [Umiejętność wroga [149505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [149505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność wroga [149505] (ulepszenie 1) — moneta 2, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>[OnSucceedAttack] [ScissorsMark] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [ScissorsMark]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScissorsMark] = 마름질 표식 / Mark of Shearing
   EN: <color=#ff6000><mark=#ff000040><b><u>[OnSucceedAttack] Inflict 9 [ScissorsMark]</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[OnSucceedAttack] Nakłada: [ScissorsMark] 9</u></b></mark></color>
189. [Umiejętność wroga [149506] (ulepszenie 1) — nazwa] 쉬르필 아 라 셴
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].name
   limit: do 40 znaków
   EN: Surfile à la Chaîne
   PL: Surfile à la Chaîne
190. [Umiejętność wroga [149506] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\n[TailoringTarget]을 타겟함</u></b></mark></color>\n자신의 [LargeTailoringShears] 1당,\n최종 위력 +1, 피해량  +20% (각각 최대 3, 60%)\n자신의 [ChargeKhaki] 위력 1당,\n피해량 +4% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상 수감자가 수비 스킬을\n- 장착했으면, [Paralysis] 4 얻고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 장착하지 않았으면, 다음 턴에 [FinishedFabric] 10 얻음</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>합을 진행했으면,</u></b></mark></color> 해당 수감자 스킬의 최종 합 위력 수치의 절반만큼 대상에게 [DamagedFabric] 부여 (최대 20)\n<color=#ff6000><mark=#ff000040><b><u>- 대상의 [ScissorsMark] 전부 소모</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] 다음 턴에 [LargeTailoringShears] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [TailoringTarget], [LargeTailoringShears], [ChargeKhaki], [WhenUse], [Paralysis], [FinishedFabric], [EndSkill], [DamagedFabric], [ScissorsMark], [EndBattle]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [TailoringTarget] = 수선 대상 / Alteration Target; [LargeTailoringShears] = 꽃가위 / Blossom Scissors; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [FinishedFabric] = 재단된 원단 / Cut Fabric; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nTargets [TailoringTarget]</u></b></mark></color>\nFinal Power +1 and deal +20% damage for every [LargeTailoringShears] on self (max 3, 60 respectively)\nDeal +4% damage for every [ChargeKhaki] Potency (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If the targeted Sinner...\n- ... has equipped Defense Skills, gain 4 [Paralysis]; damage dealt by this Skill cannot Stagger the target\n- ... has not equipped Defense Skills, gain 10 [FinishedFabric] next turn</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>After a Clash,</u></b></mark></color> inflict (Clashing Sinner's final Clash Power / 2) [DamagedFabric] on target (max 20)\n<color=#ff6000><mark=#ff000040><b><u>- Consume all [ScissorsMark] on target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] Gain 1 [LargeTailoringShears] next turn</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nCel ataku: [TailoringTarget]</u></b></mark></color>\nZa każdy punkt efektu [LargeTailoringShears] na sobie:\nmoc końcowa +1, obrażenia +20% (maks. odpowiednio 3 i 60%)\nZa każdy punkt mocy [ChargeKhaki] na sobie:\nobrażenia +4% (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] Jeśli Grzesznik będący celem\n- ma założoną umiejętność obronną: zyskuje: [Paralysis] 4, a obrażenia tej umiejętności nie przełamują celu\n- nie ma jej założonej: zyskuje na następną turę: [FinishedFabric] 10</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>Po rozegranym starciu</u></b></mark></color> nakłada na cel: [DamagedFabric] w wartości równej połowie końcowej siły starcia umiejętności tego Grzesznika (maks. 20)\n<color=#ff6000><mark=#ff000040><b><u>- Zużywa w całości: [ScissorsMark] celu</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] Zyskuje na następną turę: [LargeTailoringShears] 1</u></b></mark></color>
191. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
195. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion] 1회. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Umiejętność wroga [149506] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
199. [Umiejętność wroga [150601] (ulepszenie 1) — nazwa] 못 박히라
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].name
   limit: do 40 znaków
   EN: Cometh the Nail
   PL: Przybądź, gwoździu
200. [Umiejętność wroga [150601] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 위력 3당 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeNoir]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation
   EN: [WhenUse] Coin Power +1 for every 3 [ChargeNoir] Potency on self (max 3)
   PL: [WhenUse] Za każde 3 pkt mocy [ChargeNoir] na sobie: moc monety +1 (maks. 3)
201. [Umiejętność wroga [150601] (ulepszenie 1) — tekst klimatyczny] 못은 망치로 박히기 위해 존재한다. 망치가 박는 것은 못이다.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nails exist to be driven in by hammers.\nWhat the hammer falls upon are nails.
   PL: Gwóźdź istnieje po to, by wbił go młot. A to, co wbija młot, jest gwoździem.
202. [Umiejętność wroga [150601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 5 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoir]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoir] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +5 [ChargeNoir] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoir] (licznik +5)
203. [Umiejętność wroga [150601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
204. [Umiejętność wroga [150601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 5 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [150601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [150601] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150601].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirNail] = 약속된 못 / Promised Nail
   EN: [OnSucceedAttack] Inflict 1 [NoirNail]
   PL: [OnSucceedAttack] Nakłada: [NoirNail] 1
207. [Umiejętność wroga [150602] (ulepszenie 1) — nazwa] 못 생기라
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].name
   limit: do 40 znaków
   EN: Summoneth the Nail
   PL: Powstań, gwoździu
208. [Umiejętność wroga [150602] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 위력 3당 코인 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 3 [ChargeNoir] Potency on self (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 3 pkt mocy [ChargeNoir] na sobie: moc monety +1 (maks. 3)\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
209. [Umiejętność wroga [150602] (ulepszenie 1) — tekst klimatyczny] 망치가 휘둘러진 곳에 못은 존재한다.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Where hammers have fallen, nails exist.
   PL: Gdzie opadł młot, tam jest gwóźdź.
210. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [150602] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [150603] (ulepszenie 1) — nazwa] 두드림
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150603].levelList[level=1].name
   limit: do 40 znaków
   EN: Rapping
   PL: Stukanie
220. [Umiejętność wroga [150603] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 위력 3당 코인 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150603].levelList[level=1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [150603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [150603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [150603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [150604] (ulepszenie 1) — nazwa] 묵시
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150604].levelList[level=1].name
   limit: do 40 znaków
   EN: Witness Ye in Silence
   PL: Milczące Świadectwo
225. [Umiejętność wroga [150604] (ulepszenie 1) — opis] [WinDuel] 대상의 [Vibration] 횟수 3 증가\n[WinDuel] [VibrationExplosion]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Vibration], [VibrationExplosion]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WinDuel] Inflict +3 [Vibration] Count\n[WinDuel] [VibrationExplosion]
   PL: [WinDuel] Nakłada: [Vibration] (licznik +3)\n[WinDuel] Wywołuje: [VibrationExplosion]
226. [Umiejętność wroga [150604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Umiejętność wroga [150604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
228. [Umiejętność wroga [150604] (ulepszenie 1) — moneta 1, efekt 3 — opis] <color=#ff6000><mark=#ff000040><b><u>[DefeatDuelAttack] [NoirShieldPiece] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150604].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuelAttack], [NoirShieldPiece]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance
   EN: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuelAttack] Inflict 1 [NoirShieldPiece]</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuelAttack] Nakłada: [NoirShieldPiece] 1</u></b></mark></color>
229. [Umiejętność wroga [150605] (ulepszenie 1) — nazwa] 보존 신역 선포
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].name
   limit: do 60 znaków
   EN: Proclamation: Sanctum of Conservation
   PL: Proklamacja: Sanktuarium Zachowania
230. [Umiejętność wroga [150605] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n\n[StartBattle] 적이 장착한 수비 스킬 1개당 합 위력 -2 (최대 -10)\n\n[WhenUse] 메인 타겟이 <color=#ff6000><mark=#ff000040><b><u>[NoirShieldPiece]이 없으면, 이 스킬 최종 위력 +5</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수를 모두 소모\n- 소모값 3당 최종 위력 +1\n- 피해량 +(소모값 x5)%\n<color=#ff6000><mark=#ff000040><b><u>- [NoirField] 1 얻음</u></b></mark></color>\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [WhenUse], [NoirShieldPiece], [ChargeNoir], [NoirField], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance; [ChargeNoir] = 보존 / Preservation; [NoirField] = 보존 신역 / Sanctum of Conservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n\n[StartBattle] Clash Power -2 for every Defense Skill equipped by enemies (-10 max)\n\n[WhenUse] If the main target <color=#ff6000><mark=#ff000040><b><u>does not have [NoirShieldPiece], Final Power +5 for this Skill</u></b></mark></color>\n[WhenUse] Consume all [ChargeNoir] Count on self\n- Final Power +1 for every 3 [ChargeNoir] Count consumed\n- Deal +([ChargeNoir] Count consumed x 5)% damage\n<color=#ff6000><mark=#ff000040><b><u>- Gain 1 [NoirField]</u></b></mark></color>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość. Do jej użycia brak przełamania\n\n[StartBattle] Siła starcia -2 za każdą umiejętność obronną założoną przez wroga (maks. -10)\n\n[WhenUse] Jeśli główny cel <color=#ff6000><mark=#ff000040><b><u>nie ma efektu [NoirShieldPiece]: moc końcowa tej umiejętności +5</u></b></mark></color>\n[WhenUse] Zużywa cały licznik [ChargeNoir] na sobie\n- Za każde 3 zużyte punkty: moc końcowa +1\n- Obrażenia +(zużyta wartość x 5)%\n<color=#ff6000><mark=#ff000040><b><u>- Zyskuje: [NoirField] 1</u></b></mark></color>\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
231. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 [NoirShieldPiece]을 보유한 상태면,
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirShieldPiece]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance
   EN: [OnSucceedAttack] If target has [NoirShieldPiece]:
   PL: [OnSucceedAttack] Jeśli cel ma efekt [NoirShieldPiece]:
233. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 3 — opis] - 이 코인으로 받는 최종 피해량 -95%
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: - Target takes -95% final damage from this Coin
   PL: - Obrażenia końcowe otrzymywane od tej monety -95%
234. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 4 — opis] - 이 코인 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   EN: - This Coin's damage cannot Stagger the target
   PL: - Obrażenia tej monety nie przełamują celu
235. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 5 — opis] - 대상의 [NoirShieldPiece]을 제거하고, [VibrationResonance] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NoirShieldPiece], [VibrationResonance]
   znaczenie tagów: [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance; [VibrationResonance] = 보존 상쇄 / Negation of Conservation
   EN: - Remove [NoirShieldPiece] on target and apply 2 [VibrationResonance]
   PL: - Usuwa z celu: [NoirShieldPiece] i nakłada: [VibrationResonance] 2
236. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
237. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 7 — opis] [OnSucceedAttack] [VibrationExplosion] 3회. 대상의 [Vibration] 횟수 3 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#6].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 3 times; then, reduce target's [Vibration] Count by 3
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (3 razy). [Vibration] celu: licznik -3
238. [Umiejętność wroga [150605] (ulepszenie 1) — moneta 1, efekt 8 — opis] [OnSucceedAttack] 이 코인 최종 피해량만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#7].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia przełamania równe końcowym obrażeniom tej monety
239. [Umiejętność wroga [150606] (ulepszenie 1) — nazwa] 계시
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150606].levelList[level=1].name
   limit: do 40 znaków
   EN: Revelations
   PL: Objawienie
240. [Umiejętność wroga [150606] (ulepszenie 1) — opis] 이 스킬을 사용하기 전까지 흐트러지지 않음\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] [NoirShieldUp] 999 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150606].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [NoirShieldUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [NoirShieldUp] = 검은 신의 가호 / Blessing of the Obsidian God
   EN: Cannot be Staggered before using this Skill\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] Gain 999 [NoirShieldUp]</u></b></mark></color>
   PL: Do użycia tej umiejętności brak przełamania\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] Zyskuje: [NoirShieldUp] 999</u></b></mark></color>
241. [Umiejętność wroga [150607] (ulepszenie 1) — nazwa] 언약
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150607].levelList[level=1].name
   limit: do 40 znaków
   EN: Covenant
   PL: Przymierze
242. [Umiejętność wroga [150607] (ulepszenie 1) — opis] [SupportEnemy]\n\n[EndSkill] 대상이 아군이면, [AttackUp] 6 부여\n[EndSkill] 대상 아군이 무작위 공격 스킬 발동\n\n[DefeatDuel] [Vulnerable] 1 얻음\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] 자신의 [NoirShieldUp] 150 감소</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150607].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SupportEnemy], [EndSkill], [AttackUp], [DefeatDuel], [Vulnerable], [NoirShieldUp]
   znaczenie tagów: [SupportEnemy] = 양극성 / Duality; [EndSkill] = [공격 종료시] / [Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [NoirShieldUp] = 검은 신의 가호 / Blessing of the Obsidian God
   EN: [SupportEnemy]\n\n[EndSkill] If target is an ally, apply 6 [AttackUp]\n[EndSkill] Targeted ally uses a random Attack Skill\n\n[DefeatDuel] Gain 1 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Lose 150 [NoirShieldUp]</u></b></mark></color>
   PL: [SupportEnemy]\n\n[EndSkill] Jeśli cel jest sojusznikiem, nakłada: [AttackUp] 6\n[EndSkill] Sojusznik będący celem uruchamia losową umiejętność ataku\n\n[DefeatDuel] Zyskuje: [Vulnerable] 1\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] [NoirShieldUp] na sobie -150</u></b></mark></color>
243. [Umiejętność wroga [150608] (ulepszenie 1) — nazwa] 탄생을 끊으리라.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].name
   limit: do 40 znaków
   EN: I sever thine advent.
   PL: Przetnę twe narodziny.
244. [Umiejętność wroga [150608] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 자신의 [NoirShieldUp] 100당 최종 위력 +1\n[WhenUse] 대상이 [NoirShieldPiece]을 보유하고 있으면, 합 위력 -5\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [NoirShieldUp], [NoirShieldPiece], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [NoirShieldUp] = 검은 신의 가호 / Blessing of the Obsidian God; [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed; Cannot be Staggered before using this Skill\n[WhenUse] Final Power +1 for every 100 [NoirShieldUp] on self\n[WhenUse] If target has [NoirShieldPiece], Clash Power -5\n[DefeatDuel] This Skill deals -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość. Do jej użycia brak przełamania\n[WhenUse] Za każde 100 pkt efektu [NoirShieldUp] na sobie: moc końcowa +1\n[WhenUse] Jeśli cel ma efekt [NoirShieldPiece]: siła starcia -5\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu\n[EndSkill] Kończy bieżącą turę
245. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [NoirNail] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [NoirNail]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [NoirNail] = 약속된 못 / Promised Nail
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [NoirNail]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [NoirNail] 2
249. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 [NoirShieldUp] 200당 [VibrationExplosion] 1회 추가 (최대 4회)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirShieldUp], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirShieldUp] = 검은 신의 가호 / Blessing of the Obsidian God; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 1 additional time for every 200 [NoirShieldUp] on self (4 times max)
   PL: [OnSucceedAttack] Za każde 200 pkt efektu [NoirShieldUp] na sobie: dodatkowy [VibrationExplosion] (maks. 4 razy)
252. [Umiejętność wroga [150608] (ulepszenie 1) — moneta 2, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 3회.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 3 times
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (3 razy).
253. [Umiejętność wroga [150609] (ulepszenie 1) — nazwa] 거듭 내리쳐, 탄생을 끊으리라!
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].name
   limit: do 60 znaków
   EN: With each smite, I sever thine advent!
   PL: Z każdym ciosem przetnę twe narodziny!
254. [Umiejętność wroga [150609] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n\n[WhenUse] 자신의 [ChargeNoir] 횟수를 모두 소모\n- 소모값 3당 최종 위력 +1\n- 피해량 +(소모값 x5)%\n\n[WhenUse] 메인 타겟이 [NoirShieldPiece]을 보유하고 있으면, 합 위력 -5\n[WhenUse] 메인 타겟이 [NoirShieldPiece]이 없으면, 이 스킬 최종 위력 +5\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [NoirShieldPiece], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [NoirShieldPiece] = 묵시적 형벌 / Apocalyptic Vengeance; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed; Cannot be Staggered before using this Skill\n\n[WhenUse] Consume all [ChargeNoir] Count on self\n- Final Power -1 for every 3 [ChargeNoir] Count consumed\n- Deal +([ChargeNoir] Count consumed x 5)% damage\n\n[WhenUse] If the main target has [NoirShieldPiece], Clash Power -5\n[WhenUse] If the main target does not have [NoirShieldPiece], Final Power +5 for this Skill\n[DefeatDuel] This Skill deals -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość. Do jej użycia brak przełamania\n\n[WhenUse] Zużywa cały licznik [ChargeNoir] na sobie\n- Za każde 3 zużyte punkty: moc końcowa +1\n- Obrażenia +(zużyta wartość x 5)%\n\n[WhenUse] Jeśli główny cel ma efekt [NoirShieldPiece]: siła starcia -5\n[WhenUse] Jeśli główny cel nie ma efektu [NoirShieldPiece]: moc końcowa tej umiejętności +5\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu\n[EndSkill] Kończy bieżącą turę
255. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NoirNail] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [NoirNail] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 [NoirShieldPiece]을 보유한 상태면,
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 3 — opis] - 이 코인으로 받는 최종 피해량 -95%
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 4 — opis] - 이 코인 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 5 — opis] - 대상의 [NoirShieldPiece]을 제거하고, [VibrationResonance] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#4].desc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 6 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#5].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność wroga [150609] (ulepszenie 1) — moneta 2, efekt 7 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#6].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [150610] (ulepszenie 1) — nazwa] 신도들은 부름에 답하라
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150610].levelList[level=1].name
   limit: do 40 znaków
   EN: Heed the calling, O faithful
   PL: Wierni, odpowiedzcie na wezwanie
267. [Umiejętność wroga [150610] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 르누아르 아군 5명 소환 (자신을 제외한 전장의 아군 수는 5명을 초과할 수 없음)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150610].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Summon 5 Le Noir allies next turn (the number of other allies on the field cannot exceed 5)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] Przyzywa na następną turę 5 sojuszników z Le Noir (liczba sojuszników na polu walki, nie licząc siebie, nie może przekroczyć 5)\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
268. [Umiejętność wroga [150610] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150610].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność wroga [150610] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150610].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność wroga [150401] (ulepszenie 1) — nazwa] 구매 이력은?
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150401].levelList[level=1].name
   limit: do 50 znaków
   EN: Your purchase history, please?
   PL: Historia zakupów?
271. [Umiejętność wroga [150401] (ulepszenie 1) — opis] 피해량 +(자신의 보호막 수치)% (최대 20%)\n[WhenUse] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation
   EN: Deal +(Shield on self)% damage (max 20%)\n[WhenUse] Gain +2 [ChargeNoir] Count
   PL: Obrażenia +(wartość Tarczy na sobie)% (maks. 20%)\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +2)
272. [Umiejętność wroga [150401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoir]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoir] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +2 [ChargeNoir] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoir] (licznik +2)
273. [Umiejętność wroga [150401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [150402] (ulepszenie 1) — nazwa] 구매 자격은?
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].name
   limit: do 50 znaków
   EN: Your purchasing rights, please?
   PL: Uprawnienia do zakupu?
275. [Umiejętność wroga [150402] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수와 대상의 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[WinDuel] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] 자신의 [ChargeNoir] 위력이 3 이상이면, 마지막 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [Vibration], [WinDuel], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Coin Power +1 for every 6 ([ChargeNoir] Count on self + [Vibration] Potency on target) (max 2)\n[WhenUse] Gain +3 [ChargeNoir] Count\n[WinDuel] Gain +2 [ChargeNoir] Count\n[WhenUse] At 3+ [ChargeNoir] Potency, convert the final coin to [SuperCoin]
   PL: [WhenUse] Za każde 6 pkt sumy licznika [ChargeNoir] na sobie i efektu [Vibration] celu: moc monety +1 (maks. 2)\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +3)\n[WinDuel] Zyskuje: [ChargeNoir] (licznik +2)\n[WhenUse] Jeśli [ChargeNoir] na sobie ma moc co najmniej 3, ostatnia moneta zmienia się w: [SuperCoin]
276. [Umiejętność wroga [150402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [150402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [150402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [150402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [150403] (ulepszenie 1) — nazwa] 스탬핑[플라넬]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].name
   limit: do 40 znaków
   EN: Stamping [Flannel]
   PL: Stamping [Flannel]
281. [Umiejętność wroga [150403] (ulepszenie 1) — opis] 피해량 +(자신의 보호막 수치)% (최대 50%)\n[WhenUse] 대상의 [Vibration] 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoir] 횟수를 최대 15 소모하고,\n최대 체력의 (소모한 [ChargeNoir] 횟수x2)% 만큼 다음 턴까지 유지되는 보호막 얻음\n[WhenUse] 자신의 [ChargeNoir] 횟수를 10 이상 소모하였다면, 코인 위력 +2, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration], [ChargeNoir], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeNoir] = 보존 / Preservation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Deal +(Shield on self)% damage (max 50%)\n[WhenUse] Final Power +1 for every 6 [Vibration] on target (max 2)\n[WhenUse] Consume up to 15 [ChargeNoir] Count on self, and gain Shield equal to ([ChargeNoir] Count consumed x 2)% of this unit's max HP; Shield gained due to this effect lasts until next turn\n[WhenUse] If this unit has consumed 10+ [ChargeNoir] Count, Coin Power +2 and convert all Coins to [SuperCoin]s
   PL: Obrażenia +(wartość Tarczy na sobie)% (maks. 50%)\n[WhenUse] Za każde 6 pkt efektu [Vibration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Zużywa do 15 pkt licznika [ChargeNoir] na sobie\ni zyskuje Tarczę do następnej tury równą (zużyty licznik [ChargeNoir] x 2)% maks. HP\n[WhenUse] Jeśli zużyty licznik [ChargeNoir] na sobie wynosi co najmniej 10: moc monety +2, a wszystkie monety zmieniają się w: [SuperCoin]
282. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeNoir] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ChargeNoir]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ChargeNoir] = 보존 / Preservation
   EN: [UnBrokenCoinOnSucceedAttack] Gain +3 [ChargeNoir] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [ChargeNoir] (licznik +3)
284. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
285. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ChargeNoir]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ChargeNoir] = 보존 / Preservation
   EN: [UnBrokenCoinOnSucceedAttack] Gain +2 [ChargeNoir] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [ChargeNoir] (licznik +2)
286. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationCollapse], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
287. [Umiejętność wroga [150403] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소\n- 자신의 [ChargeNoir] 위력 2당, 효과 1회 추가 (최대 2회)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [ChargeNoir]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [ChargeNoir] = 보존 / Preservation
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- Trigger an additional time for every 2 [ChargeNoir] Potency on self (max 2)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n- Za każde 2 pkt mocy [ChargeNoir] na sobie efekt działa o 1 raz więcej (maks. 2 razy)
288. [Umiejętność wroga [150404] (ulepszenie 1) — nazwa] 원단 강화
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150404].levelList[level=1].name
   limit: do 40 znaków
   EN: Reinforce Fabric
   PL: Wzmocnienie Tkaniny
289. [Umiejętność wroga [150404] (ulepszenie 1) — opis] 아군에게 사용. 아군에게 피해량 0으로 고정\n[WhenUse] 대상의 [Vibration] 4당, 최종 위력 +2 (최대 6)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150404].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: This Skill is used on allies; damage dealt to allies is fixed to 0\n[WhenUse] Final Power +2 for every 4 [Vibration] on target (max 6)
   PL: Używana na sojuszniku. Obrażenia zadawane sojusznikom zawsze wynoszą 0\n[WhenUse] Za każde 4 pkt efektu [Vibration] celu: moc końcowa +2 (maks. 6)
290. [Umiejętność wroga [150404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [DefenseUp] 3 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 3 [DefenseUp] this turn and next turn
   PL: [OnSucceedAttack] Zyskuje w tej i następnej turze: [DefenseUp] 3
291. [Umiejętność wroga [150404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수만큼 대상의 [Charge] 횟수 증가\n- 대상의 [Charge] 횟수가 최댓값에 도달했으면, 다음 턴에 [DefenseUp] 3, [NoirBindArmor] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [ChargeNoir], [Charge], [DefenseUp], [NoirBindArmor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoir] = 보존 / Preservation; [Charge] = 충전 / Charge; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted
   EN: [OnSucceedAttack] Target gains [Charge] Count equal to [ChargeNoir] Count on self\n- If target's [Charge] Count is at max, apply 3 [DefenseUp] and 5 [NoirBindArmor] next turn
   PL: [OnSucceedAttack] Nakłada na cel: [Charge] (licznik rośnie o licznik [ChargeNoir] na sobie)\n- Jeśli [Charge] celu osiągnie maks. licznik, nakłada na następną turę: [DefenseUp] 3, [NoirBindArmor] 5
292. [Umiejętność wroga [150405] (ulepszenie 1) — nazwa] 보존을 위하여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150405].levelList[level=1].name
   limit: do 40 znaków
   EN: For Conservation
   PL: Dla Zachowania
293. [Umiejętność wroga [150405] (ulepszenie 1) — opis] 아군에게 사용. 아군에게 피해량 0으로 고정\n[WhenUse] 대상의 [Vibration] 4당, 최종 위력 +2 (최대 6)\n[WhenUse] 자신의 [ChargeNoir] 위력이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeNoir] 횟수가 10 미만이면, [ChargeNoir] 횟수를 10이 되도록 얻고, 얻은 수치 2당 [Vulnerable] 1 얻음\n[DefeatDuel] 자신 [ChargeNoir] 횟수 절반 소모\n[EndSkill] 자신의 [ChargeNoir] 횟수 모두 소모
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150405].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration], [ChargeNoir], [SuperCoin], [Vulnerable], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeNoir] = 보존 / Preservation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Vulnerable] = 취약 / Fragile; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: This Skill is used on allies; damage dealt to allies is fixed to 0\n[WhenUse] Final Power +2 for every 4 [Vibration] on target (max 6)\n[WhenUse] At 3+ [ChargeNoir] Potency, convert all Coins to [SuperCoin]s\n[WhenUse] At fewer than 10 [ChargeNoir] Count, gain up to 10 [ChargeNoir] Count; then, gain 1 [Vulnerable] for every 2 Count gained\n[DefeatDuel] Consume half of [ChargeNoir] Count on self\n[EndSkill] Consume all [ChargeNoir] Count on self
   PL: Używana na sojuszniku. Obrażenia zadawane sojusznikom zawsze wynoszą 0\n[WhenUse] Za każde 4 pkt efektu [Vibration] celu: moc końcowa +2 (maks. 6)\n[WhenUse] Jeśli [ChargeNoir] na sobie ma moc co najmniej 3, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik poniżej 10, zyskuje licznik [ChargeNoir] do 10 i za każde 2 zyskane punkty zyskuje: [Vulnerable] 1\n[DefeatDuel] Zużywa połowę licznika [ChargeNoir] na sobie\n[EndSkill] Zużywa cały licznik [ChargeNoir] na sobie
294. [Umiejętność wroga [150405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴과 다음 턴에 [DefenseUp] 2 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] this turn and next turn
   PL: [OnSucceedAttack] Zyskuje w tej i następnej turze: [DefenseUp] 2
295. [Umiejętność wroga [150405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수만큼 대상의 [Charge] 횟수 증가\n- 대상의 [ChargeNoir] 횟수가 최댓값에 도달했으면, 다음 턴에 [DefenseUp] 3, [NoirBindArmor] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [ChargeNoir], [Charge], [DefenseUp], [NoirBindArmor]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoir] = 보존 / Preservation; [Charge] = 충전 / Charge; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted
   EN: [OnSucceedAttack] Target gains [Charge] Count equal to [ChargeNoir] Count on self\n- If target's [ChargeNoir] Count is at max, apply 3 [DefenseUp] and 5 [NoirBindArmor] next turn
   PL: [OnSucceedAttack] Nakłada na cel: [Charge] (licznik rośnie o licznik [ChargeNoir] na sobie)\n- Jeśli [ChargeNoir] celu osiągnie maks. licznik, nakłada na następną turę: [DefenseUp] 3, [NoirBindArmor] 5
296. [Umiejętność wroga [150501] (ulepszenie 1) — nazwa] 당신 가격은?
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150501].levelList[level=1].name
   limit: do 40 znaków
   EN: Your price range, please?
   PL: Twoja cena?
297. [Umiejętność wroga [150501] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeNoir]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation
   EN: [WhenUse] Gain +2 [ChargeNoir] Count
   PL: [WhenUse] Zyskuje: [ChargeNoir] (licznik +2)
298. [Umiejętność wroga [150501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [150501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność wroga [150502] (ulepszenie 1) — nazwa] 하자 투성이군
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].name
   limit: do 50 znaków
   EN: Disqualifying defects, all over
   PL: Same Wady
301. [Umiejętność wroga [150502] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수와 대상의 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[WinDuel] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] 자신의 [ChargeNoir] 위력이 3 이상이면, 마지막 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [150502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoir] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [150502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność wroga [150502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [150502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [150503] (ulepszenie 1) — nazwa] 스탬핑[펠트]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].name
   limit: do 40 znaków
   EN: Stamping [Felt]
   PL: Stamping [Felt]
307. [Umiejętność wroga [150503] (ulepszenie 1) — opis] 피해량 +(자신의 보호막 수치)% (최대 50%)\n[WhenUse] 대상의 [Vibration] 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoir] 횟수를 최대 15 소모하고,\n최대 체력의 (소모한 [ChargeNoir] 횟수x2)% 만큼 다음 턴까지 유지되는 보호막 얻음\n[WhenUse] 자신의 [ChargeNoir] 횟수를 10 이상 소모하였다면, 코인 위력 +2, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 1
310. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 286 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [ChargeNoir] 횟수를 10 이상 소모하였다면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoir], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoir] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this unit has consumed 10+ [ChargeNoir] Count, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli zużyto licznik [ChargeNoir] równy co najmniej 10, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
314. [Umiejętność wroga [150503] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150503].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [150504] (ulepszenie 1) — nazwa] 스탬핑[반향]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150504].levelList[level=1].name
   limit: do 40 znaków
   EN: Stamping [Reverb]
   PL: Stamping [Pogłos]
316. [Umiejętność wroga [150504] (ulepszenie 1) — opis] 보호막이 있는 동안 적에게 피격 시 (자신의 [ChargeNoir] 위력 x [NoirBindArmor] 수치)만큼 적에게 피해를 입힘\n[WhenUse] [ChargeNoir] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150504].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [NoirBindArmor], [WhenUse]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted; [WhenUse] = [사용시] / [On Use]
   EN: When hit while this unit has Shield, deal ([ChargeNoir] Potency on self x [NoirBindArmor] Stack) damage on the attacker\n[WhenUse] Gain +3 [ChargeNoir] Count
   PL: Po przyjęciu ciosu od wroga, dopóki działa Tarcza, zadaje wrogowi obrażenia równe (moc [ChargeNoir] na sobie x wartość [NoirBindArmor])\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +3)
317. [Umiejętność wroga [148801] (ulepszenie 1) — nazwa] 가죽 뜯기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148801].levelList[level=1].name
   limit: do 40 znaków
   EN: Flaying
   PL: Zdzieranie Skóry
318. [Umiejętność wroga [148801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [148801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność wroga [148801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [148801] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148801].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [148802] (ulepszenie 1) — nazwa] 육면 제거
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].name
   limit: do 40 znaków
   EN: Fleshing
   PL: Mizdrowanie
323. [Umiejętność wroga [148802] (ulepszenie 1) — opis] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia +10% za każdego żyjącego Wygarbowanego Więźnia</u></b></mark></color> na polu walki\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu
324. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
326. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
329. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Umiejętność wroga [148802] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
332. [Umiejętność wroga [148803] (ulepszenie 1) — nazwa] 브레인 태닝
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148803].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Tanning
   PL: Brain Tanning
333. [Umiejętność wroga [148803] (ulepszenie 1) — opis] 대상 변경 불가\n이 스킬은 체력이 가장 낮은 아군을 우선으로 지정함\n\n지정한 대상을 공격하지 못했으면, 스킬이 취소됨
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148803].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Target Fixed\nThis Skill prioritizes allies that have the lowest HP\n\nIf this unit failed to attack the targeted unit, cancel this Skill
   PL: Nie można zmienić celu\nTa umiejętność w pierwszej kolejności wskazuje sojusznika z najniższym HP\n\nJeśli nie uda się zaatakować wskazanego celu, umiejętność zostaje anulowana
334. [Umiejętność wroga [148803] (ulepszenie 1) — tekst klimatyczny] 정육된 원피들의 뇌 기름으로 처리하는 무두질. 지하 3층의 비법소스.
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148803].levelList[level=1].flavor
   limit: do 150 znaków
   EN: Tanning treatment technique using the brain fat of the butchered original hides. This is B3F's secret recipe.
   PL: Garbowanie tłuszczem z mózgów oprawionych skór. Sekretny sos z poziomu -3.
335. [Umiejętność wroga [148803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면 아래 효과 적용\n- 대상을 등에 다시 넣음\n- 자신의 최대 체력의 1%만큼 체력 회복\n- 정신력 20 회복\n- 이번 턴과 다음 턴에 [AttackDmgUp] 2 얻음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] If the target is an ally, apply the following effects:\n- Re-insert the target into its back\n- Heal 1% HP\n- Heal 20 SP\n- Gain 2 [AttackDmgUp] this turn and next turn
   PL: [OnSucceedAttack] Jeśli cel jest sojusznikiem, działają poniższe efekty\n- Zarzuca cel z powrotem na plecy\n- Odzyskuje HP równe 1% maks. HP\n- Odzyskuje 20 pkt Poczytalności\n- Zyskuje w tej i następnej turze: [AttackDmgUp] 2
336. [Umiejętność wroga [148804] (ulepszenie 1) — nazwa] 스플리팅
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148804].levelList[level=1].name
   limit: do 40 znaków
   EN: Splitting
   PL: Splitting
337. [Umiejętność wroga [148804] (ulepszenie 1) — opis] [EndBattle] 다음 턴에 무두질된 죄수를 2명까지 소환하고 [B3FreshMob] 부여\n\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n- <color=#ff6000><mark=#ff000040><b><u>아래 조건 만족시 이 효과 비활성화</u></b></mark></color>\n· 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 2개 이상\n· 전장에 생존한 무두질된 죄수가 6명 이상
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148804].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [EndBattle], [B3FreshMob]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [B3FreshMob] = 주름잡히지 않은 가죽 / Uncreased Hide
   EN: [EndBattle] Summon up to 2 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n- <color=#ff6000><mark=#ff000040><b><u>Disable this effect if either of the following conditions is met:</u></b></mark></color>\n· If the Skill Slot using this Skill is a main target of 2+ Attack Skills\n· If there are 6 or more surviving Tanned Prisoners on the field
   PL: [EndBattle] Przyzywa na następną turę do 2 Wygarbowanych Więźniów i nakłada na nich: [B3FreshMob]\n\n- Nie może przyzwać tylu, by na polu walki żyło więcej niż 6 Wygarbowanych Więźniów\n- Za każdego przyzwanego Wygarbowanego Więźnia traci 0,5% maks. HP\n- <color=#ff6000><mark=#ff000040><b><u>Efekt nie działa, gdy spełniony jest jeden z warunków</u></b></mark></color>\n· Slot używający tej umiejętności jest głównym celem co najmniej 2 umiejętności ataku\n· Na polu walki żyje co najmniej 6 Wygarbowanych Więźniów
338. [Umiejętność wroga [148804] (ulepszenie 1) — tekst klimatyczny] 원죄와 원피를 분할하는 작업
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148804].levelList[level=1].flavor
   limit: do 120 znaków
   EN: A treatment process separating the Original Sin from the Original Hide
   PL: Praca polegająca na oddzielaniu grzechu pierworodnego od surowej skóry
339. [Umiejętność wroga [148804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność wroga [148805] (ulepszenie 1) — nazwa] 매시브 스플리팅
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148805].levelList[level=1].name
   limit: do 40 znaków
   EN: Massive Splitting
   PL: Massive Splitting
341. [Umiejętność wroga [148805] (ulepszenie 1) — opis] [EndBattle] 다음 턴에 무두질된 죄수를 4명까지 소환하고 [B3FreshMob] 부여\n- 전장에 생존한 무두질된 죄수가 6명을 초과하도록 소환할 수 없음\n- 소환한 무두질된 죄수 1명당, 최대 체력의 0.5% 소모\n\n[StartBattle] 모든 아군에게 다음 턴에 [AttackDmgUp] 1 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148805].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [B3FreshMob], [StartBattle], [AttackDmgUp]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [B3FreshMob] = 주름잡히지 않은 가죽 / Uncreased Hide; [StartBattle] = [전투 시작시] / [Combat Start]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [EndBattle] Summon up to 4 Tanned Prisoner next turn and apply [B3FreshMob]\n\n- Summoned Tanned Prisoners cannot exceed 6 units\n- Consume 0.5% HP for every summoned Tanned Prisoner\n\n[StartBattle] Apply 1 [AttackDmgUp] next turn on all allies
   PL: [EndBattle] Przyzywa na następną turę do 4 Wygarbowanych Więźniów i nakłada na nich: [B3FreshMob]\n- Nie może przyzwać tylu, by na polu walki żyło więcej niż 6 Wygarbowanych Więźniów\n- Za każdego przyzwanego Wygarbowanego Więźnia traci 0,5% maks. HP\n\n[StartBattle] Nakłada na wszystkich sojuszników na następną turę: [AttackDmgUp] 1
342. [Umiejętność wroga [148805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Umiejętność wroga [148806] (ulepszenie 1) — nazwa] 원죄적 뇌유 텀블링
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].name
   limit: do 70 znaków
   EN: Leather Tumbling in Brain Fat: Original Sin Style
   PL: Tumbling w Tłuszczu Mózgowym: Grzech Pierworodny
344. [Umiejętność wroga [148806] (ulepszenie 1) — opis] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[StartBattle] 자신을 제외한 모든 아군에게 [Enhancement] 2 부여\n[WhenUse] 자신의 현재 체력이 최대 체력의 50% 미만이면, 전장에 존재하는 무두질된 죄수 1명당 최종 위력 +1\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [Enhancement], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[StartBattle] Apply 2 [Enhancement] on all other allies\n[WhenUse] If this unit has lower than 50% HP, gain Final Power +1 for every Tanned Prisoner on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia +10% za każdego żyjącego Wygarbowanego Więźnia</u></b></mark></color> na polu walki\n[StartBattle] Nakłada na wszystkich sojuszników poza sobą: [Enhancement] 2\n[WhenUse] Jeśli własne obecne HP jest poniżej 50% maks. HP: moc końcowa +1 za każdego Wygarbowanego Więźnia na polu walki\n[DefeatDuel] Obrażenia tej umiejętności -80% i nie przełamują celu
345. [Umiejętność wroga [148806] (ulepszenie 1) — tekst klimatyczny] 그것의 뇌속에서 죄인의 뇌들이 흔들리고 뒤섞여 뇌유와 함께 무두질된 가죽이 흩뿌려진다
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].flavor
   limit: do 140 znaków
   EN: Within its brain are the brains of sinners, tumbling and mixing as they are tanned by its cerebral fluid.
   PL: W jego mózgu mózgi grzeszników trzęsą się i mieszają, a wraz z tłuszczem mózgowym tryska wygarbowana skóra
346. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Umiejętność wroga [148806] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [148807] (ulepszenie 1) — nazwa] 퍼니싱 버니싱 피니싱
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].name
   limit: do 50 znaków
   EN: Punishing Burnishing Finishing
   PL: Punishing Burnishing Finishing
353. [Umiejętność wroga [148807] (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n\n[EndSkill] 무작위 무두질된 죄수 3명이 대상에게 무작위 스킬을 사용하도록 명령 (흐트러지지 않은 아군 우선)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\n\n[EndSkill] Order 3 random Tanned Prisoners to use random Skills against the target (prioritizes allies that are not Staggered)
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych (także zdolnych do starcia)\n\n[EndSkill] Nakazuje 3 losowym Wygarbowanym Więźniom użyć na celu losowej umiejętności (w pierwszej kolejności nieprzełamanym)
354. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 1 — opis] 피해량 +100%
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +100% damage
   PL: Obrażenia +100%
355. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 10 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 10 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 10
356. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
358. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [148807] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [149101] (ulepszenie 1) — nazwa] 뇌유 뿌리기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149101].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Fat Spray
   PL: Natrysk Tłuszczu Mózgowego
361. [Umiejętność wroga [149101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [149101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 2
363. [Umiejętność wroga [149102] (ulepszenie 1) — nazwa] 뇌유 문대기
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149102].levelList[level=1].name
   limit: do 40 znaków
   EN: Brain Fat Buffing
   PL: Wcieranie Tłuszczu Mózgowego
364. [Umiejętność wroga [149102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [149102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 5 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 5 [DefenseDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [DefenseDown] 5
366. [Umiejętność wroga [149102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
367. [Umiejętność wroga [149103] (ulepszenie 1) — nazwa] 속죄적 엠보싱
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].name
   limit: do 40 znaków
   EN: Expiatory Embossing
   PL: Pokutny Embossing
368. [Umiejętność wroga [149103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체 체력을 회복
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] Części i Korpus Nadzorcy odzyskują HP równe 1% maks. HP Nadzorcy
369. [Umiejętność wroga [149103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [149103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 통제자의 최대 체력의 1%만큼 통제자의 부위 및 본체체력을 회복
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 1% HP to Overseer's Parts and Core
   PL: [OnSucceedAttack] Części i Korpus Nadzorcy odzyskują HP równe 1% maks. HP Nadzorcy

## [a1c10p2] Pasywka wroga: Passives_Abnormality-a1c10p2
- plik gry: `Passives_Abnormality-a1c10p2.json`

371. [[a1c10p2] Pasywka wroga [150301] — nazwa] 멎지 않는 곡성
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150301].name
   limit: do 40 znaków
   EN: Ceaseless Wailing
   PL: Nieustający Lament
372. [[a1c10p2] Pasywka wroga [150301] — opis] 스테이지 시작시 패닉 상태로 전투 시작\n\n패닉 상태일 때, 아래 효과 적용\n- <color=#ff6000><mark color=#ff000040><b><u>모든 공격의 대상을 뿌이로 지정</color></mark></b></u>\n- 스킬 사용 시 메인 타겟이 뿌이면 합 위력, 기본 위력 증가[TabExplain]\n- 전투 시작 시 스킬의 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150301].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [TabExplain], [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Encounter Start: Enter Panic state\n\nIf this unit is in Panic state, apply the following effects:\n- <color=#ff6000><mark color=#ff000040><b><u>All Attacks target Pwie</color></mark></b></u>\n- On Skill Use, if Pwie is the main target, gain Clash Power and Base Power\n- Combat Start: Convert all Coins into [SuperCoin]s
   PL: Zaczyna etap w stanie Paniki\n\nW stanie Paniki działają poniższe efekty\n- <color=#ff6000><mark color=#ff000040><b><u>Celem wszystkich ataków jest Pwie</color></mark></b></u>\n- Gdy głównym celem użytej umiejętności jest Pwie: wzrost siły starcia i mocy bazowej[TabExplain]\n- Na początku walki wszystkie monety umiejętności zmieniają się w: [SuperCoin]
373. [[a1c10p2] Pasywka wroga [150301] — tekst klimatyczny] 옛것의 아이들은 더 이상 남지 않게되어버렸다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150301].flavor
   limit: do 120 znaków
   EN: The children of the thing of eld are no more.
   PL: Po dzieciach pradawnego nie został już nikt.
374. [[a1c10p2] Pasywka wroga [150302] — nazwa] 엉킨 검은실
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150302].name
   limit: do 40 znaków
   EN: Tangled Black Thread
   PL: Splątana Czarna Nić
375. [[a1c10p2] Pasywka wroga [150302] — opis] 스킬과 사기저하, 패닉 효과로 적에게 [TangleBlackYarn] 부여\n※[TangleBlackYarn]은 <color=#ff6000><mark color=#ff000040><b><u>수비 스킬을 사용하거나 특정 스킬을 통해 감소 가능</color></mark></b></u>\n\n피격 시 다음 효과 발동\n- 피격시 [SickBlackYarn] 1 얻음\n- 피격 당한 스킬이 <color=#ff6000><mark color=#ff000040><b><u>참격 속성</color></mark></b></u>이면, [SickBlackYarn] 1 추가 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>가중치 5 이상</color></mark></b></u>인 스킬로 피격 시 다음 턴에 [HeavyBlackYarn] 얻음 (턴당 1회)
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150302].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [TangleBlackYarn], [SickBlackYarn], [HeavyBlackYarn]
   znaczenie tagów: [TangleBlackYarn] = 뒤엉킴 / Tangling; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads
   EN: The effects of this unit's Skills, Low Morale, and Panic inflict [TangleBlackYarn] on the enemy\n※ [TangleBlackYarn] can be reduced either by <color=#ff6000><mark color=#ff000040><b><u>using Defense Skills or via certain Skills of this unit</color></mark></b></u>\nWhen hit, activate the following effects:\n- Gain 1 [SickBlackYarn]\n- If the Skill that hit this unit is a <color=#ff6000><mark color=#ff000040><b><u>Slash Skill</color></mark></b></u>, gain 1 additional [SickBlackYarn]\n- If the Skill that hit this unit has <color=#ff6000><mark color=#ff000040><b><u>5+ Atk Weight</color></mark></b></u>, gain [HeavyBlackYarn] next turn (once per turn)
   PL: Umiejętności oraz efekty spadku morale i Paniki nakładają na wrogów: [TangleBlackYarn]\n※[TangleBlackYarn] <color=#ff6000><mark color=#ff000040><b><u>można zmniejszyć umiejętnością obronną lub określonymi umiejętnościami</color></mark></b></u>\n\nPo przyjęciu ciosu działają efekty:\n- Zyskuje: [SickBlackYarn] 1\n- Jeśli umiejętność, która zadała cios, jest <color=#ff6000><mark color=#ff000040><b><u>typu Cięcie</color></mark></b></u>, zyskuje dodatkowo: [SickBlackYarn] 1\n- Po ciosie umiejętnością z <color=#ff6000><mark color=#ff000040><b><u>wagą ataku co najmniej 5</color></mark></b></u> zyskuje na następną turę: [HeavyBlackYarn] (1 raz na turę)
376. [[a1c10p2] Pasywka wroga [150302] — tekst klimatyczny] 이것의 몸에 감긴 검은실은 이전에 없었다. 운좋게도 시대가 바뀌는 때에 실들이 옛것의 몸에 감겼고, 실로 감겨진 몸 덕분에 백화점의 시대에서 살아남을수있었다. 그리고 그 검은실이 이제 헤쳐풀어진다.\n\n아쿠아리움의 시대 이전에는 플라자의 시대, 방공호의 시대, 재판장의 시대 여러 시대가 있었고 그 이름과 형식은 다를지언정 시지프 시스템을 작동시키는 본질은 같았다.\n\n그리고 시대가 바뀔 때마다 사람들은 바뀐 세계에 인간의 모습을 한 채 적응해가며 시지프 속에서 시대를 견뎌왔다.\n\n지금 이 엉킨 실은 두 시대만이 아닌 퇴적되어온 모든 시대의 엉킴인 것이다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150302].flavor
   limit: do 1040 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The black thread wound around its body was not there before. By sheer fortune, when the previous age gave way to the next, those threads coiled around the body of the thing of eld. Wrapped in thread, it survived into the Age of the Department Store. Now, those black threads begin to come undone.\n\nBefore the Age of the Aquarium, came the Age of the Plaza, the Age of the Bomb Shelters, the Age of the Courtroom, and many others. Their names and forms may have differed, but the essence that drove the workings of the Sisyphe System remained ever the same.\n\nWith each passing Age, people adapted to the transformed world, enduring one era after another in their human form.\n\nWhat lies tangled in the threads of the present Age is not merely that of the two preceding Ages, but every Age that has settled here, layer upon layer.
   PL: Czarnej nici oplatającej jego ciało dawniej tu nie było. Szczęśliwym trafem, gdy zmieniały się epoki, nici owinęły ciało pradawnego, i dzięki temu spowitemu nicią ciału zdołał przetrwać w epoce domów towarowych. A teraz ta czarna nić się rozplątuje.\n\nPrzed epoką akwarium były epoki plaz, schronów przeciwlotniczych, sal sądowych, wiele epok, i choć różniły się nazwą i formą, to istota, która wprawiała w ruch System Sisyphe, była ta sama.\n\nA ilekroć zmieniała się epoka, ludzie, zachowując ludzką postać, przystosowywali się do zmienionego świata i przetrzymywali kolejne czasy w trybach Sisyphe.\n\nTeraz ta splątana nić to nie splot dwóch epok, lecz splot wszystkich, które nawarstwiły się przez wieki.
377. [[a1c10p2] Pasywka wroga [150303] — nazwa] 옛 바다속으로
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150303].name
   limit: do 40 znaków
   EN: Into the Waters of Eld
   PL: W Wody Pradawnego Morza
378. [[a1c10p2] Pasywka wroga [150303] — opis] 부위가 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태</color></mark></b></u>가 되면, 다른 부위의 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 구간을 1개씩 제거하고 턴 종료</color></mark></b></u>\n이후 다음 턴 모든 부위에 [HideBlackYarn] 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>피격으로 [HideBlackYarn]가 소멸</color></mark></b></u>했으면,\n- [SickBlackYarn] 10 얻음\n- [SickBlackYarn]의 최댓값을 초과하여 얻었으면, 이번 턴과 다음 턴에 취약 3 얻음\n\n턴 종료 시 [HideBlackYarn]가 소멸했으면,\n- [SickBlackYarn]을 (7 - 남은 위력)만큼 얻음\n- 다음 턴에 [AngryBlackYarn] 1 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150303].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [HideBlackYarn], [SickBlackYarn], [AngryBlackYarn]
   znaczenie tagów: [HideBlackYarn] = 검은 물 웅덩이 / Pool of Black Water; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [AngryBlackYarn] = 옛 포식자의 본능 / Instinct of the Predator of Eld
   EN: If a Part becomes <color=#ff6000><mark color=#ff000040><b><u>Staggered</color></mark></b></u>, remove <color=#ff6000><mark color=#ff000040><b><u>1 Stagger Threshold from other Parts and end the turn</color></mark></b></u>; then, all Parts gain [HideBlackYarn] next turn\n\n<color=#ff6000><mark color=#ff000040><b><u>If [HideBlackYarn] expired due to being hit</color></mark></b></u>,\n- Gain 10 [SickBlackYarn]\n- If [SickBlackYarn] was gained beyond its max cap, gain 3 Fragile this turn and next turn\n\nTurn End: If [HideBlackYarn] expired,\n- Gain (7 - remaining Potency) [SickBlackYarn]\n- Gain 1 [AngryBlackYarn] next turn
   PL: Gdy część wejdzie w <color=#ff6000><mark color=#ff000040><b><u>stan przełamania</color></mark></b></u>, <color=#ff6000><mark color=#ff000040><b><u>usuwa po 1 progu przełamania z pozostałych części i kończy turę</color></mark></b></u>\nPotem w następnej turze wszystkie części zyskują: [HideBlackYarn]\n\nJeśli <color=#ff6000><mark color=#ff000040><b><u>[HideBlackYarn] zniknie od przyjętych ciosów</color></mark></b></u>:\n- Zyskuje: [SickBlackYarn] 10\n- Jeśli zysk przekroczył maks. wartość [SickBlackYarn], zyskuje w tej i następnej turze Podatność 3\n\nJeśli na koniec tury [HideBlackYarn] zniknie:\n- Zyskuje: [SickBlackYarn] (7 - pozostała moc)\n- Zyskuje na następną turę: [AngryBlackYarn] 1
379. [[a1c10p2] Pasywka wroga [150303] — tekst klimatyczny] 한때 당연하고도 자유롭게 헤엄쳤던, 이제는 사라진 시대의 바다의 품속으로.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150303].flavor
   limit: do 140 znaków
   EN: Into the embrace of the sea from a bygone age, where once it swam as naturally and freely as could be.
   PL: W objęcia morza z minionej epoki, w którym kiedyś pływało się swobodnie, jak gdyby nigdy nic.
380. [[a1c10p2] Pasywka wroga [150304] — nazwa] 아직 마르지 않은 물기
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150304].name
   limit: do 40 znaków
   EN: Lingering Dampness
   PL: Nieobeschnięta Wilgoć
381. [[a1c10p2] Pasywka wroga [150304] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n\n패닉 유형이 변경되지 않으며, 턴 종료 시 패닉 상태라면 정신력이 0이 됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150304].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Take less HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\n\nThis unit's Panic Type does not change when inflicted with an effect that changes Panic Types\nTurn End: If this unit is in Panic, SP returns to 0
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\n\nTyp paniki się nie zmienia; jeśli na koniec tury trwa stan Paniki, Poczytalność spada do 0
382. [[a1c10p2] Pasywka wroga [150304] — tekst klimatyczny] 시지프 아쿠아리움은 사라졌지만, 이 몸에는 아직 실로 변하지 않은 미약한 그때 그 물기가 남아있다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150304].flavor
   limit: do 180 znaków
   EN: Aquarium Sisyphe is gone, yet this body still retains a faint trace of the water from those days—moisture that has not yet turned to thread.
   PL: Akwarium Sisyphe zniknęło, ale w tym ciele wciąż zostało trochę tamtej wilgoci, która nie zmieniła się jeszcze w nić.
383. [[a1c10p2] Pasywka wroga [150101] — nazwa] 흙으로 빚어진 인형
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150101].name
   limit: do 40 znaków
   EN: A Doll Molded from Clay
   PL: Lalka Ulepiona z Gliny
384. [[a1c10p2] Pasywka wroga [150101] — opis] 스테이지 시작시 체력을 최대로 회복함\n\n본체와 부위가 [Combustion], [Laceration]로 피해를 받지 않음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150101].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: Encounter Start: Heal to max HP\n\nThe Core and the Part do not take damage from [Combustion] and [Laceration]
   PL: Na początku etapu odzyskuje całe HP\n\nKorpus i części nie otrzymują obrażeń od efektów [Combustion], [Laceration]
385. [[a1c10p2] Pasywka wroga [150101] — tekst klimatyczny] 도자기와 같은 피부는 흙으로부터 왔다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150101].flavor
   limit: do 120 znaków
   EN: That porcelain-like skin came from clay.
   PL: Skóra jak porcelana pochodzi z ziemi.
386. [[a1c10p2] Pasywka wroga [150102] — nazwa] 시들지 않는 꽃
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150102].name
   limit: do 40 znaków
   EN: Unwithering Flower
   PL: Niewiędnący Kwiat
387. [[a1c10p2] Pasywka wroga [150102] — opis] 전투 시작시 [AlriunePetal]을 1 얻음\n\n자신이 흐트러지면,\n- 다음 턴에 [Vulnerable]을 2 얻음\n- 수감자 및 조력자의 정신력을 20 회복\n- 흐트러짐에서 회복한 턴 시작시 [AlriunePetal]을 1로 초기화\n\n턴 시작시 [FlowerLaurelWreath]을 보유한 적이 없으면 <color=#ff6000><mark color=#ff000040><b><u>‘좋은 향기가 나는 월계관’을 장착함</color></mark></b></u>\n- ‘흙으로 돌아가고자 하는 소망을 품고’을 장착했을 경우 다음 턴에 장착함\n\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유하지 않은 적에게 스킬로 받는 피해량 -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유한 적에게 스킬로 받는 피해량 +150%</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150102].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [AlriunePetal], [Vulnerable], [FlowerLaurelWreath]
   znaczenie tagów: [AlriunePetal] = 꽃잎 / Petals; [Vulnerable] = 취약 / Fragile; [FlowerLaurelWreath] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: Combat Start: Gain 1 [AlriunePetal]\n\nIf this unit becomes Staggered,\n- Gain 2 [Vulnerable] next turn\n- Heal 20 SP on Sinners and Assist Units\n- Turn Start: If this unit recovered from Stagger, reset [AlriunePetal] to 1\n\nTurn Start: If no enemies have [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>equip the "Fragrant Laurel Wreath" Skill</color></mark></b></u>\n- Equip the said Skill next turn if this unit equipped "Bearing the hope to return to dust..." this turn\n\n<color=#ff6000><mark color=#ff000040><b><u>Take -50% damage from Skills used by enemies that do not have [FlowerLaurelWreath]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u> Take +150% damage from enemies that have [FlowerLaurelWreath]</color></mark></b></u>
   PL: Na początku walki zyskuje: [AlriunePetal] 1\n\nGdy wpadnie w przełamanie:\n- Zyskuje na następną turę: [Vulnerable] 2\n- Grzesznicy i jednostki wsparcia odzyskują 20 pkt Poczytalności\n- Na początku tury, w której otrząśnie się z przełamania, [AlriunePetal] wraca do 1\n\nJeśli na początku tury żaden wróg nie ma efektu [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>zakłada umiejętność ‘Wonny Wieniec Laurowy’</color></mark></b></u>\n- Jeśli założona jest ‘W nadziei powrotu do prochu…’, zakłada ją w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia od umiejętności otrzymywane od wrogów bez efektu [FlowerLaurelWreath] -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia od umiejętności otrzymywane od wrogów z efektem [FlowerLaurelWreath] +150%</color></mark></b></u>
388. [[a1c10p2] Pasywka wroga [150102] — tekst klimatyczny] 꽃은 시든다. 그리고 다시 피어난다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150102].flavor
   limit: do 120 znaków
   EN: Flowers wilt. Then they bloom again.
   PL: Kwiat więdnie. A potem zakwita na nowo.
389. [[a1c10p2] Pasywka wroga [150103] — nazwa] 입춘
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150103].name
   limit: do 40 znaków
   EN: Spring's Advent
   PL: Nadejście Wiosny
390. [[a1c10p2] Pasywka wroga [150103] — opis] 적이 흐트러졌으면, 대상에게 정신력 피해 20\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>패닉 또는 침식 상태인 대상이 있으면, 해당 대상에게 ‘살고자 하는 모든 것들과 무덤으로 돌아가리’를 사용함</color></mark></b></u> (턴당 2회, 속도가 느린 대상 순으로 사용, 조력자 제외)\n\n해당 대상이 해당 스킬로 사망했으면, 다음 턴에 흙에서 태어난 자 1명이 생성됨\n- 전투에 흙에서 태어난 자가 4명이면, 생성되지 않음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150103].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Deal 20 SP damage to Staggered enemies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If there is a target in Panic or in Corrosion, use "... It shall go back to the grave with all that desires to live" on the said target</color></mark></b></u> (max 2 times per turn, prioritizes the slowest enemies in ascending order of Speed, excluding Assist Units)\n\nIf the said Skill killed the target, summon 1 "One Who Emerged from the Earth" next turn\n- This effect does not activate when there are 4 "One Who Emerged from the Earth" on the field
   PL: Jeśli wróg został przełamany, zadaje celowi 20 pkt obrażeń Poczytalności\n\nJeśli na początku tury <color=#ff6000><mark color=#ff000040><b><u>jest cel w stanie Paniki lub Korozji, używa na nim ‘…wróci do grobu ze wszystkim, co pragnie żyć’</color></mark></b></u> (2 razy na turę, w kolejności od najwolniejszych celów, z pominięciem jednostek wsparcia)\n\nJeśli cel zginie od tej umiejętności, w następnej turze powstaje 1 Ten, Który Wyszedł z Ziemi\n- Nie powstaje, gdy w walce są już 4 takie jednostki
391. [[a1c10p2] Pasywka wroga [150103] — tekst klimatyczny] 봄이 오면 피어나리
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150103].flavor
   limit: do 120 znaków
   EN: When spring comes, it shall bloom.
   PL: Gdy przyjdzie wiosna, zakwitnie
392. [[a1c10p2] Pasywka wroga [150201] — nazwa] 흙으로부터
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150201].name
   limit: do 40 znaków
   EN: From the Earth
   PL: Z Ziemi
393. [[a1c10p2] Pasywka wroga [150201] — opis] [Combustion], [Laceration]으로 피해를 받지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>[Vibration]으로 받는 흐트러짐 피해 +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신이 흐트러짐이 되면 사망함</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150201].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion], [Laceration], [Vibration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: This unit does not take damage from [Combustion] and [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>+100% to Stagger Threshold raised by [Vibration]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>This unit is defeated when Staggered</color></mark></b></u>
   PL: Nie otrzymuje obrażeń od efektów [Combustion], [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia przełamania otrzymywane od efektu [Vibration] +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>Po wpadnięciu w przełamanie ginie</color></mark></b></u>
394. [[a1c10p2] Pasywka wroga [150201] — tekst klimatyczny] 다시 흙으로
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150201].flavor
   limit: do 120 znaków
   EN: Back to the earth.
   PL: Z powrotem w proch
395. [[a1c10p2] Pasywka wroga [151901] — nazwa] 초고속 SPM
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151901].name
   limit: do 40 znaków
   EN: Ultra-High-Speed SPM
   PL: Ultraszybkie SPM
396. [[a1c10p2] Pasywka wroga [151901] — opis] 자신이 공격하는 대상의 <color=#ff6000><mark color=#ff000040><b><u>속도가 자신보다 낮으면, 합 위력 +3</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>[ChargeKhaki] 횟수를 소모하는 스킬 사용 턴 종료 시 자신의 [ChargeKhaki] 횟수가 11 이상이면,</color></mark></b></u> 강력한 스킬을 사용함\n\n자신의 체력이 50% 이하면, 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151901].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ChargeKhaki]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: If target's <color=#ff6000><mark color=#ff000040><b><u>Speed is slower than this unit's, Clash Power +3</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>If this unit has 11+ [ChargeKhaki] Count at the end of the turn this unit used a Skill that consumes [ChargeKhaki] Count</color></mark></b></u>, use a powerful Skill\n\nAt 50% or less HP, use a powerful Skill (once per Encounter)
   PL: Jeśli <color=#ff6000><mark color=#ff000040><b><u>szybkość atakowanego celu jest niższa od własnej: siła starcia +3</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli na koniec tury, w której użyto umiejętności zużywającej licznik [ChargeKhaki], [ChargeKhaki] na sobie ma licznik co najmniej 11,</color></mark></b></u> używa potężnej umiejętności\n\nJeśli własne HP wynosi 50% lub mniej, używa potężnej umiejętności (1 raz na walkę)
397. [[a1c10p2] Pasywka wroga [151901] — podsumowanie] 대상의 속도가 자신보다 낮으면, 합 위력 증가
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151901].summary
   limit: do 120 znaków
   EN: If target's Speed is slower than this unit's, gain Clash Power
   PL: Gdy cel jest wolniejszy, siła starcia rośnie
398. [[a1c10p2] Pasywka wroga [151901] — tekst klimatyczny] 언니는 10000 SPM까지 도달할 수 있어
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151901].flavor
   limit: do 120 znaków
   EN: Big Sis can reach 10,000 SPM.
   PL: Siostrzyczka potrafi dojść do 10000 SPM
399. [[a1c10p2] Pasywka wroga [151902] — nazwa] 네일드 스티치
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151902].name
   limit: do 40 znaków
   EN: Nailed Stitch
   PL: Nailed Stitch
400. [[a1c10p2] Pasywka wroga [151902] — opis] 흐트러지거나 행동 불가인 대상에게 가하는 피해 +40%
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151902].desc
   limit: do 120 znaków
   EN: Deal +40% damage to Staggered or immobilized targets
   PL: Obrażenia zadawane celom w stanie przełamania lub Unieruchomienia +40%
401. [[a1c10p2] Pasywka wroga [151902] — tekst klimatyczny] 멈춰있는 것을 박음질하는 것만큼 손쉬운 것은 없다
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151902].flavor
   limit: do 120 znaków
   EN: Nothing is easier than stitching something that cannot move.
   PL: Nic prostszego niż przeszyć coś, co stoi w miejscu
402. [[a1c10p2] Pasywka wroga [151903] — nazwa] 컬러 스티치
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151903].name
   limit: do 40 znaków
   EN: Color Stitch
   PL: Color Stitch
403. [[a1c10p2] Pasywka wroga [151903] — opis] 자신에게 [SpreadingDye]이 있으면, 자신의 스킬이 적중한 대상에게 [StickyDye] 1 부여\n\n[ThreadDye]이 있는 대상에게 아래의 효과 적용\n- 스킬로 부여하는 [Laceration] 위력, 횟수가 [ThreadDye] 위력 만큼 증가\n- 위 효과로 [StickyDye] 부여 시, 부여된 대상을 제외한 [ThreadDye]을 가지고 있는 무작위 적군 1명에게 [StickyDye] 1 부여\n\n자신의 스킬 대상이 [Inactible]를 보유하고 있는 경우, [ThreadDye]을 부여하지 않음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151903].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [SpreadingDye], [StickyDye], [ThreadDye], [Laceration], [Inactible]
   znaczenie tagów: [SpreadingDye] = 글로스 미디엄 / Gloss Medium; [StickyDye] = 타르 염료 / Tar Dye; [ThreadDye] = 염색실 / Dyed Thread; [Laceration] = 출혈 / Bleed; [Inactible] = 행동 불가 / Immobilized
   EN: If this unit has [SpreadingDye], inflict 1 [StickyDye] against targets this unit's Skill hit\n\nApply the following effects to targets that have [ThreadDye]:\n- Skills inflict +([ThreadDye] Potency) more [Laceration] Potency and Count\n- When inflicting [StickyDye] via the effect above, inflict 1 [StickyDye] on a random enemy that has [ThreadDye], excluding the target that has been inflicted \n\nDoes not inflict [ThreadDye] on Skill targets that have [Inactible]
   PL: Jeśli ma efekt [SpreadingDye], nakłada na cele trafione własnymi umiejętnościami: [StickyDye] 1\n\nNa cele z efektem [ThreadDye] działają poniższe efekty\n- Moc i licznik [Laceration] nakładane umiejętnościami rosną o moc [ThreadDye]\n- Gdy powyższy efekt nałoży [StickyDye], nakłada też: [StickyDye] 1 na 1 losowego innego wroga z efektem [ThreadDye]\n\nJeśli cel własnej umiejętności ma efekt [Inactible], nie nakłada: [ThreadDye]
404. [[a1c10p2] Pasywka wroga [151903] — tekst klimatyczny] 언니가 천을 꿰매면, 동시에 내가 색을 입히는 거야.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151903].flavor
   limit: do 120 znaków
   EN: You stitch the fabric, Big Sis. I'll dye with you.
   PL: Kiedy siostrzyczka zszywa tkaninę, ja w tej samej chwili nakładam kolor.
405. [[a1c10p2] Pasywka wroga [151904] — nazwa] 땀수조절장치 조정
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151904].name
   limit: do 50 znaków
   EN: Stitch Count Regulator Adjustment
   PL: Regulacja Licznika Ściegów
406. [[a1c10p2] Pasywka wroga [151904] — opis] 스테이지 시작시 체력을 최대로 회복하고 정신력을 45 회복함\n\n전투 중 누적으로 자신의 [ChargeKhaki] 횟수 10을 소모할 때마다 [ChargeKhaki] 1 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151904].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: Encounter Start: Heal max HP and 45 SP\n\nGain 1 [ChargeKhaki] for every 10 cumulative [ChargeKhaki] Count this unit consumed in this Encounter
   PL: Na początku etapu odzyskuje całe HP i 45 pkt Poczytalności\n\nZa każde łącznie zużyte w walce 10 pkt licznika [ChargeKhaki] na sobie zyskuje: [ChargeKhaki] 1
407. [[a1c10p2] Pasywka wroga [149501] — nazwa] 수선
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149501].name
   limit: do 40 znaków
   EN: Alteration
   PL: Przeróbka
408. [[a1c10p2] Pasywka wroga [149501] — opis] 턴 시작 시, 직전 턴에 자신에게 <color=#ff6000><mark=#ff000040><b><u>가장 많은 피해를 입힌 수감자</u></b></mark></color>에게\n<color=#ff6000><mark=#ff000040><b><u>[TailoringTarget] 1을 부여</u></b></mark></color>하고 ‘패턴 따기’ 사용\n- [TailoringTarget]인 수감자가 <color=#ff6000><mark=#ff000040><b><u>[ScissorsMark]을 9만큼 보유</u></b></mark></color>했으면,\n‘패턴 따기’가 <color=#ff6000><mark=#ff000040><b><u>‘쉬르필 아 라 셴’</u></b></mark></color>로 발동됨\n\n수감자에게 피격받을 때마다\n- 해당 수감자에게 [ScissorsMark] 1 부여 (수감자별 턴당 최대 5)\n- 자신의 [ChargeKhaki] 횟수 1 증가 (수감자별 턴당 최대 5)\n\n<color=#ff6000><mark=#ff000040><b><u>[TailoringTarget]을 보유한 수감자에게 공격 스킬로 피격받을 때마다\n[ResultEnhancement] 3 얻음 (턴당 최대 9)</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149501].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TailoringTarget], [ScissorsMark], [ChargeKhaki], [ResultEnhancement]
   znaczenie tagów: [TailoringTarget] = 수선 대상 / Alteration Target; [ScissorsMark] = 마름질 표식 / Mark of Shearing; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [TailoringTarget] on the Sinner that dealt the most damage</u></b></mark></color> to this unit last turn and use the "Patterning" Skill\n- If the [TailoringTarget] Sinner <color=#ff6000><mark=#ff000040><b><u>has 9 [ScissorsMark]</u></b></mark></color>, activate "Patterning" as <color=#ff6000><mark=#ff000040><b><u>"Surfile à la Chaîne"</u></b></mark></color> instead\n\nEvery time this unit is hit by a Sinner,\n- Inflict 1 [ScissorsMark] on the said Sinner (max 5 per turn per Sinner)\n- Gain +1 [ChargeKhaki] Count (max 5 per turn per Sinner)\n\n<color=#ff6000><mark=#ff000040><b><u>Gain 3 [ResultEnhancement] every time this unit is hit by a Sinner that has [TailoringTarget] (max 9 per turn)</u></b></mark></color>
   PL: Na początku tury nakłada na Grzesznika, który <color=#ff6000><mark=#ff000040><b><u>zadał tej jednostce najwięcej obrażeń</u></b></mark></color> w poprzedniej turze:\n<color=#ff6000><mark=#ff000040><b><u>[TailoringTarget] 1</u></b></mark></color> i używa na nim ‘Kopiowania wykroju’\n- Jeśli Grzesznik z efektem [TailoringTarget] ma <color=#ff6000><mark=#ff000040><b><u>[ScissorsMark] w wartości 9</u></b></mark></color>,\n‘Kopiowanie Wykroju’ przechodzi w <color=#ff6000><mark=#ff000040><b><u>‘Surfile à la Chaîne’</u></b></mark></color>\n\nPo każdym ciosie przyjętym od Grzesznika:\n- Nakłada na tego Grzesznika: [ScissorsMark] 1 (maks. 5 na turę na każdego Grzesznika)\n- Zyskuje: [ChargeKhaki] (licznik +1) (maks. 5 na turę na każdego Grzesznika)\n\n<color=#ff6000><mark=#ff000040><b><u>Po każdym ciosie umiejętnością ataku od Grzesznika z efektem [TailoringTarget]\nzyskuje: [ResultEnhancement] 3 (maks. 9 na turę)</u></b></mark></color>
409. [[a1c10p2] Pasywka wroga [149501] — tekst klimatyczny] 옷은 수선으로 완성된다고들 한다. 맞춤으로 만들어진 옷이 아닌 이상, 수선을 통해 자신에게 맞춰 가야 한다.\n\n그리고 이는 옷에만 한정된 이야기가 아니다. 밖에서 얻은 것 역시 수선하여 걸쳐야, 비로소 자신의 마음에 맞게 입고 살아갈 수 있다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149501].flavor
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They say a garment is only truly finished through alteration. Unless it was made to measure, it has to be adjusted until it fits the wearer.\n\nAnd that is not true of clothing alone. Whatever is taken in from the outside must first be altered to suit oneself before it can be worn, lived in, and made to fit the heart.
   PL: Mówi się, że ubranie staje się pełne dopiero po przeróbce. Póki nie jest szyte na miarę, trzeba je przerabiać i dopasowywać do siebie.\n\nI nie dotyczy to wyłącznie ubrań. To, co zdobyło się na zewnątrz, także trzeba przerobić, zanim się je włoży, i dopiero wtedy można w tym żyć po swojemu.
410. [[a1c10p2] Pasywka wroga [149503] — nazwa] 재단
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149503].name
   limit: do 40 znaków
   EN: Tailoring
   PL: Krój
411. [[a1c10p2] Pasywka wroga [149503] — opis] 스테이지 시작 시 또는 흐트러짐 상태에서 벗어난 이후 턴 시작 시,\n[FinishedFabric] 30 얻음\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n턴 시작 시,\n- 자신의 <color=#ff6000><mark=#ff000040><b><u>최대 체력의 ([FinishedFabric] 수치)%만큼 보호막</u></b></mark></color> 얻음 (최대 30%)\n- [FinishedFabric] 수치만큼 정신력 회복
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149503].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [FinishedFabric], [PanicChangeLock]
   znaczenie tagów: [FinishedFabric] = 재단된 원단 / Cut Fabric; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: At Encounter Start or at the start of the turn this unit recovered from Stagger, gain 30 [FinishedFabric]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 30\n\nTurn Start:\n- <color=#ff6000><mark=#ff000040><b><u>Gain Shield equal to ([FinishedFabric] Stack)% HP</u></b></mark></color> (max 30%)\n- Heal SP equal to [FinishedFabric] Stack
   PL: Na początku etapu lub pierwszej tury po otrząśnięciu się z przełamania\nzyskuje: [FinishedFabric] 30\n\nDziała efekt [PanicChangeLock]\ni jeśli na koniec tury trwa stan Paniki, Poczytalność zmienia się na 30\n\nNa początku tury:\n- Zyskuje <color=#ff6000><mark=#ff000040><b><u>Tarczę równą (wartość [FinishedFabric])% maks. HP</u></b></mark></color> (maks. 30%)\n- Odzyskuje Poczytalność równą wartości [FinishedFabric]
412. [[a1c10p2] Pasywka wroga [149503] — tekst klimatyczny] 재단은 원단을 패턴에 맞게 자르는 것. 수선이 옷을 사람에게 맞추는 과정이라면, 재단은 원단을 옷에 맞추는 과정이다.\n\n그러므로 원단에게 재단은 곧 수선과 같다. 한 번 잘려 나간 원단은 그 성질을 남긴 채, 수선사가 의도한 하나의 옷으로 못박힌다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149503].flavor
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cutting means shaping fabric to a pattern. Cutting gives a garment its form, while alteration makes it wearable.\n\nTo fabric, then, cutting itself is a form of alteration. Once cut, the fabric takes on a shape that reflects its own properties, becoming the garment the cutter intended.
   PL: Krojenie to cięcie tkaniny wedle wykroju. Jeśli przeróbka dopasowuje ubranie do człowieka, to krojenie dopasowuje tkaninę do ubrania.\n\nDlatego dla tkaniny krojenie to to samo co przeróbka. Raz przycięta, zachowuje swoją naturę, ale zostaje na zawsze przybita do jednego ubrania, które zamyśliła krawcowa.
413. [[a1c10p2] Pasywka wroga [149504] — nazwa] 끊을 수 없는 가위질
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149504].name
   limit: do 40 znaków
   EN: Scissors That Do Not Rest
   PL: Nożyce, które nie spoczną
414. [[a1c10p2] Pasywka wroga [149504] — opis] 수선사 아네트가\n- <color=#ff6000><mark=#ff000040><b><u>수감자에게 피격받을 때마다 자신의 최대 체력 0.8%만큼 흐트러짐 피해를 받음</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태가 되면,\n자신의 보호막, [FinishedFabric], [LargeTailoringShears]를 전부 잃고 [Vulnerable] 3 얻음</u></b></mark></color>\n\n턴 시작 시 자신의 체력이 60% 이하면,\n- 잃은 체력 20%당 [ResultEnhancement] 1, [SlashDamageUp] 1 얻음 (각각 최대 3)\n- ‘트리밍’의 마지막 코인, ‘커팅’의 두 번째 코인이 [SuperCoin]으로 변경됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149504].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [FinishedFabric], [LargeTailoringShears], [Vulnerable], [ResultEnhancement], [SlashDamageUp], [SuperCoin]
   znaczenie tagów: [FinishedFabric] = 재단된 원단 / Cut Fabric; [LargeTailoringShears] = 꽃가위 / Blossom Scissors; [Vulnerable] = 취약 / Fragile; [ResultEnhancement] = 위력 증가 / Power Up; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Every time Annette the Alterationist is hit by a Sinner, <color=#ff6000><mark=#ff000040><b><u>raise Stagger Threshold equal to 0.8% HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>If this unit is Staggered, lose all Shield, [FinishedFabric], and [LargeTailoringShears]; then, gain 3 [Vulnerable]</u></b></mark></color>\n\nTurn Start: At 60% or less HP,\n- Gain 1 [ResultEnhancement] and 1 [SlashDamageUp] for every 20% missing HP (max 3 respectively)\n- Convert the final Coin of "Trimming" and Coin 2 of "Cutting" to [SuperCoin]
   PL: Krawcowa Annette\n- <color=#ff6000><mark=#ff000040><b><u>po każdym ciosie przyjętym od Grzesznika otrzymuje obrażenia przełamania równe 0,8% maks. HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Po wpadnięciu w stan przełamania\ntraci całą Tarczę, [FinishedFabric] i [LargeTailoringShears] oraz zyskuje: [Vulnerable] 3</u></b></mark></color>\n\nJeśli na początku tury własne HP wynosi 60% lub mniej:\n- Za każde 20% utraconego HP zyskuje: [ResultEnhancement] 1, [SlashDamageUp] 1 (każdy maks. 3)\n- Ostatnia moneta ‘Trimming’ i druga moneta ‘Cutting’ zmieniają się w: [SuperCoin]
415. [[a1c10p2] Pasywka wroga [149504] — tekst klimatyczny] 수선을 가치로 삼아 형성된 몸은, 끝없이 수선하고 재단하기 위해 가위질을 멈추지 않는다.\n\n몸이 부서져 가더라도, 수선하고 재단하는 것을 끊어낼 수는 없다. 끊어 내는 일을 하면서도, 정작 자신은 끊어 낼 수 없는 것이다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149504].flavor
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A body whose very worth was shaped by the work of alteration goes on cutting without end, driven to alter and tailor forever.\n\nEven as the body breaks apart, she cannot bring herself to stop altering and cutting. She is made to cut things away, yet cannot cut herself free.
   PL: Ciało, które ukształtowała przeróbka jako najwyższa wartość, nie przestaje szczękać nożycami, by bez końca przerabiać i kroić.\n\nChoćby to ciało się rozpadało, nie da się odciąć od przeróbek i krojenia. Choć zajmuje się odcinaniem, samej siebie odciąć nie potrafi.
416. [[a1c10p2] Pasywka wroga [149505] — nazwa] 표류 관성
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149505].name
   limit: do 40 znaków
   EN: Inertia of Drifting
   PL: Bezwład Dryfu
417. [[a1c10p2] Pasywka wroga [149505] — opis] 전투 중 누적으로 자신의 [ChargeKhaki] 횟수를\n10 소모할 때마다 [ChargeKhaki] 위력 1 얻음\n\n자신의 [ChargeKhaki] 위력이 3/5 이상이면,\n자신의 [ChargeKhaki] 횟수 최대치 +5/+10
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149505].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: Gain 1 [ChargeKhaki] Potency for every 10 cumulative [ChargeKhaki] Count this unit consumes in this Encounter\n\nAt 3+/5+ [ChargeKhaki] Potency, [ChargeKhaki] Count max cap +5/+10
   PL: Za każde łącznie zużyte w walce\n10 pkt licznika [ChargeKhaki] na sobie zyskuje: [ChargeKhaki] (moc 1)\n\nPrzy mocy [ChargeKhaki] na sobie co najmniej 3/5\nmaks. licznik [ChargeKhaki] na sobie +5/+10
418. [[a1c10p2] Pasywka wroga [149505] — tekst klimatyczny] 백화점의 시대가 만들어 낸 가치에 따라 표류하고 그 관성에 휩쓸리고 관성이 강해질수록 표류를 더욱 멈출 수 없다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149505].flavor
   limit: do 230 znaków
   EN: They drift along the values shaped by the Age of the Department Store, swept onward by their inertia; and the stronger that inertia grows, the less able they are to stop drifting.
   PL: Dryfuje w rytm wartości, które stworzyła epoka domów towarowych, porwana przez ich bezwład, a im silniejszy bezwład, tym trudniej przestać dryfować.
419. [[a1c10p2] Pasywka wroga [150601] — nazwa] 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150601].name
   limit: do 40 znaków
   EN: Conservation
   PL: Zachowanie
420. [[a1c10p2] Pasywka wroga [150601] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를 10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n[ChargeNoir] 횟수 최대치 +10
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150601].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n[ChargeNoir] Count max cap +10
   PL: Za każde łącznie zużyte w walce 10 pkt licznika [ChargeNoir] na sobie zyskuje: [ChargeNoir] (moc 1)\nMaks. licznik [ChargeNoir] +10
421. [[a1c10p2] Pasywka wroga [150602] — nazwa] 말레우스 프로미시오니스
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150602].name
   limit: do 40 znaków
   EN: Malleus Promissionis
   PL: Malleus Promissionis
422. [[a1c10p2] Pasywka wroga [150602] — opis] 자신의 공격이 적중하거나, 자신이 피격당할 때마다 자신의 [ChargeNoir] 횟수 1 증가
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150602].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: On Hit, or when hit, gain +1 [ChargeNoir] Count
   PL: Za każde trafienie własnym atakiem i każdy przyjęty cios Zyskuje: [ChargeNoir] (licznik +1)
423. [[a1c10p2] Pasywka wroga [150602] — tekst klimatyczny] 망치는 못을 박는다. 이 망치가 두드리는 것은 못뿐이다. 망치에 맞는것은 못이다. 그렇게 약속 됐다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150602].flavor
   limit: do 160 znaków
   EN: A hammer drives nails. This hammer strikes nothing but nails. Whatever it strikes is a nail. That is what was agreed upon.
   PL: Młot wbija gwóźdź. Ten młot uderza tylko w gwoździe. To, w co trafia młot, jest gwoździem. Tak przyrzeczono.
424. [[a1c10p2] Pasywka wroga [150603] — nazwa] 진형 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150603].name
   limit: do 40 znaków
   EN: Formation Conservation
   PL: Zachowanie Szyku
425. [[a1c10p2] Pasywka wroga [150603] — opis] 르누아르 소속 아군의 레벨이 대폭 증가\n\n전장에 생존한 르누아르 소속 아군 1명당 모든 르누아르 소속 아군이 받는 피해량 -5%\n르누아르 소속 아군 사망시, 이번 전투 동안 모든 르누아르 소속 아군이 [NoirSquareCollapse] 1 얻음 (새로 등장하는 유닛 포함)
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150603].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [NoirSquareCollapse]
   znaczenie tagów: [NoirSquareCollapse] = 진형 붕괴 / Formation Collapse
   EN: Boost the level of "Le Noir" allies\n\nAll "Le Noir" allies take -5% damage for every living "Le Noir" ally on the field\nOn death of a "Le Noir" ally, all "Le Noir" allies gain 1 [NoirSquareCollapse] for the rest of this Encounter (including newly summoned units)
   PL: Znacznie zwiększa poziom sojuszników z Le Noir\n\nZa każdego żyjącego sojusznika z Le Noir na polu walki obrażenia otrzymywane przez wszystkich sojuszników z Le Noir -5%\nGdy zginie sojusznik z Le Noir, do końca tej walki wszyscy sojusznicy z Le Noir zyskują: [NoirSquareCollapse] 1 (także nowo pojawiające się jednostki)
426. [[a1c10p2] Pasywka wroga [150603] — tekst klimatyczny] 하나하나 자리를 지켜 업무를 수행하고 그 모습들이 모여 하나의 진형이되고 그 진형은 전체를 보존하기 위한 도상이되니, 각자의 자리에서 맡은 바를 충실히 이행하라.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150603].flavor
   limit: do 300 znaków
   EN: Each stays at their post and faithfully performs the duty entrusted to them. Together, they form a formation, and that formation becomes an image that preserves the whole. Fulfill thy charge faithfully, each in thine appointed place.
   PL: Każdy trzyma swoje miejsce i pełni swe obowiązki, a te obrazy składają się w jeden szyk, który staje się ikoną zachowania całości, niechaj więc każdy wiernie wypełnia powinność na swoim posterunku.
427. [[a1c10p2] Pasywka wroga [150401] — nazwa] 르누아르 원단
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150401].name
   limit: do 40 znaków
   EN: Le Noir: Fabric
   PL: Le Noir: Tkanina
428. [[a1c10p2] Pasywka wroga [150401] — opis] 스테이지 첫 등장 시, [NoirBindArmor] 5 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirBindArmor] 수치)%만큼 보호막 얻음\n\n흐트러짐 상태가 되면 [NoirBindArmor]을 모두 잃고,\n턴 시작 시 흐트러짐 상태가 해제되면 [NoirBindArmor] 5 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150401].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [NoirBindArmor]
   znaczenie tagów: [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted
   EN: Upon entering the Encounter for the first time, gain 5 [NoirBindArmor]\n\nTurn Start: Gain Shield equal to ([NoirBindArmor] Stack)% of this unit's max HP\n\nWhen Staggered, lose all [NoirBindArmor]\nTurn Start: When this unit recovers from Stagger, gain 5 [NoirBindArmor]
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [NoirBindArmor] 5\n\nNa początku tury zyskuje Tarczę równą (wartość [NoirBindArmor])% maks. HP\n\nW stanie przełamania traci cały efekt [NoirBindArmor],\na gdy przełamanie minie na początku tury, zyskuje: [NoirBindArmor] 5
429. [[a1c10p2] Pasywka wroga [150401] — tekst klimatyczny] 르누아르 원단은 갑옷과 같이 탄탄하고 고정된 실루엣으로 고객의 체형을 보정해준다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150401].flavor
   limit: do 130 znaków
   EN: Le Noir's Worsted holds the body like armor, accentuating it beneath a firm, fixed silhouette.
   PL: Tkanina Le Noir, mocna jak zbroja, stałą sylwetką koryguje figurę klienta.
430. [[a1c10p2] Pasywka wroga [150402] — nazwa] 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150402].name
   (powtórzenie elementu 419 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [[a1c10p2] Pasywka wroga [150402] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를 소모할 때마다 다음 효과 발동\n- 3 소모할 때마다 [NoirBindArmor] 1 얻음\n- 10 소모할 때마다 [ChargeNoir] 1 얻음\n\n자신의 [ChargeNoir] 위력이 3 이상이면, 자신의 [ChargeNoir] 횟수 최대치 +5
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150402].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [NoirBindArmor]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted
   EN: Apply the following effects based on cumulative [ChargeNoir] Count this unit consumes in this Encounter:\n- Gain 1 [NoirBindArmor] for every 3 cumulative [ChargeNoir] Count consumed\n- Gain 1 [ChargeNoir] for every 10 cumulative [ChargeNoir] Count consumed\n\nAt 3+ [ChargeNoir] Potency, max [ChargeNoir] Count +5
   PL: W miarę łącznego zużywania w walce licznika [ChargeNoir] na sobie działają efekty:\n- Za każde 3 zużyte punkty zyskuje: [NoirBindArmor] 1\n- Za każde 10 zużytych punktów zyskuje: [ChargeNoir] 1\n\nPrzy mocy [ChargeNoir] na sobie co najmniej 3 maks. licznik [ChargeNoir] na sobie +5
432. [[a1c10p2] Pasywka wroga [150402] — tekst klimatyczny] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150402].flavor
   limit: do 160 znaków
   EN: Force is compressed, gathered, and fixed in place. Sometimes, it takes more force to prevent change than to cause it.
   PL: Skupić, zebrać siłę i unieruchomić. Czasem nie zmieniać wymaga większej siły niż zmieniać.
433. [[a1c10p2] Pasywka wroga [150403] — nazwa] 품질 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150403].name
   limit: do 40 znaków
   EN: Quality Preservation
   PL: Zachowanie Jakości
434. [[a1c10p2] Pasywka wroga [150403] — opis] 보호막이 있는 동안 적에게 피격 시 [ChargeNoir] 횟수 1 증가\n\n[ChargeNoir] 횟수가 10 이상이면, 강력한 스킬 사용
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150403].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: When hit while this unit has Shield, gain +1 [ChargeNoir] Count\n\nAt 10+ [ChargeNoir] Count, use a powerful Skill
   PL: Po przyjęciu ciosu od wroga przy działającej Tarczy Zyskuje: [ChargeNoir] (licznik +1)\n\nPrzy liczniku [ChargeNoir] co najmniej 10 używa potężnej umiejętności
435. [[a1c10p2] Pasywka wroga [150403] — tekst klimatyczny] 상품의 품질은 엄격하게 관리되고 보존되어야합니다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150403].flavor
   limit: do 120 znaków
   EN: The quality of merchandise must be strictly managed and preserved.
   PL: Jakość towaru należy surowo kontrolować i zachowywać.
436. [[a1c10p2] Pasywka wroga [150404] — nazwa] 원단 밀도 격차
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150404].name
   limit: do 40 znaków
   EN: Fabric Density Disparity
   PL: Różnica Gęstości Tkaniny
437. [[a1c10p2] Pasywka wroga [150404] — opis] [ChargeNoir] 위력이 3/5 이상이면, [Vibration] 위력 부여량 +1 /+2 증가\n\n스킬 사용 시 대상보다 방어 레벨이 높을 경우, 방어 레벨 차이 1당, 가하는 피해량 +3% (최대 30%)\n- 방어 레벨이 5 이상 높으면, 기본 위력 +1
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150404].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [Vibration]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: At 3+/5+ [ChargeNoir] Potency, inflict +1/+2 more [Vibration] Potency\n\nOn Skill Use, if this unit's Defense Level is higher than the target's, deal +3% damage for every Defense Level difference (max 30%)\n- If this unit's Defense Level is 5+ levels higher, Base Power +1
   PL: Przy mocy [ChargeNoir] co najmniej 3/5 nakładana moc [Vibration] +1/+2\n\nJeśli przy użyciu umiejętności poziom obrony przewyższa poziom obrony celu: zadawane obrażenia +3% za każdy punkt różnicy (maks. 30%)\n- Jeśli poziom obrony jest wyższy o co najmniej 5: moc bazowa +1
438. [[a1c10p2] Pasywka wroga [150404] — tekst klimatyczny] 르누아르는 자신의 원단 보다 무른것을 짓누른다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150404].flavor
   limit: do 120 znaków
   EN: The Noirs crush whatever is softer than their own fabric.
   PL: Le Noir miażdży to, co bardziej miękkie od jego tkaniny.
439. [[a1c10p2] Pasywka wroga [150501] — nazwa] 르누아르 원단
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150501].name
   (powtórzenie elementu 427 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [[a1c10p2] Pasywka wroga [150501] — opis] 스테이지 첫 등장 시, [NoirBindArmor] 5 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirBindArmor] 수치)%만큼 보호막 얻음\n\n흐트러짐 상태가 되면 [NoirBindArmor]을 모두 잃고,\n턴 시작 시 흐트러짐 상태가 해제되면 [NoirBindArmor] 5 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150501].desc
   (powtórzenie elementu 428 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [[a1c10p2] Pasywka wroga [150501] — tekst klimatyczny] 르누아르 원단은 갑옷과 같이 탄탄하고 고정된 실루엣으로 고객의 체형을 보정해준다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150501].flavor
   (powtórzenie elementu 429 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [[a1c10p2] Pasywka wroga [150502] — nazwa] 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150502].name
   (powtórzenie elementu 419 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [[a1c10p2] Pasywka wroga [150502] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를 소모할 때마다 다음 효과 발동\n- 3 소모할 때마다 [NoirBindArmor] 1 얻음\n- 10 소모할 때마다 [ChargeNoir] 1 얻음\n\n자신의 [ChargeNoir] 위력이 3 이상이면, 자신의 [ChargeNoir] 횟수 최대치 +5
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150502].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [NoirBindArmor]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [NoirBindArmor] = 르누아르 우스티드 원단 / Le Noir: Worsted
   EN: Apply the following effects based on cumulative [ChargeNoir] Count this unit consumes in this Encounter:\n- Gain 1 [NoirBindArmor] for every 3 cumulative [ChargeNoir] Count consumed\n- Gain 1 [ChargeNoir] for every 10 cumulative [ChargeNoir] Count consumed\n\nAt 3+ [ChargeNoir] Potency, [ChargeNoir] Count max cap +5
   PL: W miarę łącznego zużywania w walce licznika [ChargeNoir] na sobie działają efekty:\n- Za każde 3 zużyte punkty zyskuje: [NoirBindArmor] 1\n- Za każde 10 zużytych punktów zyskuje: [ChargeNoir] 1\n\nPrzy mocy [ChargeNoir] na sobie co najmniej 3 maks. licznik [ChargeNoir] na sobie +5
444. [[a1c10p2] Pasywka wroga [150502] — tekst klimatyczny] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150502].flavor
   (powtórzenie elementu 432 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [[a1c10p2] Pasywka wroga [150503] — nazwa] 검수 보존
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150503].name
   limit: do 40 znaków
   EN: Inspection Preservation
   PL: Zachowanie Przez Inspekcję
446. [[a1c10p2] Pasywka wroga [150503] — opis] [ChargeNoir] 횟수가 10 이상이면, 강력한 스킬 사용
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150503].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: At 10+ [ChargeNoir] Count, use a powerful Skill
   PL: Przy liczniku [ChargeNoir] co najmniej 10 używa potężnej umiejętności
447. [[a1c10p2] Pasywka wroga [150503] — tekst klimatyczny] 품질을 위해 검수절차를 밟고 이 과정에서 보존이 망가져서는 안됩니다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150503].flavor
   limit: do 120 znaków
   EN: Quality must pass inspection, and preservation must not be compromised in the process.
   PL: Dla jakości przechodzi się kontrolę, a w jej trakcie zachowanie nie może doznać uszczerbku.
448. [[a1c10p2] Pasywka wroga [150504] — nazwa] 원단 밀도 격차
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150504].name
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [[a1c10p2] Pasywka wroga [150504] — opis] [ChargeNoir] 위력이 3/5 이상이면, [Vibration] 위력 부여량 +1 /+2 증가\n\n공격 스킬 사용 시 대상보다 방어 레벨이 높을 경우, 방어 레벨 차이 1당, 가하는 피해량 +3% (최대 30%)\n- 방어 레벨이 5 이상 높으면, 기본 위력 +1
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150504].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [Vibration]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: At 3+/5+ [ChargeNoir] Potency, inflict +1/+2 more [Vibration] Potency\n\nOn Attack Skill Use, if this unit's Defense Level is higher than the target's, deal +3% damage for every Defense Level difference (max 30%)\n- If this unit's Defense Level is 5+ levels higher, Base Power +1
   PL: Przy mocy [ChargeNoir] co najmniej 3/5 nakładana moc [Vibration] +1/+2\n\nJeśli przy użyciu umiejętności ataku poziom obrony przewyższa poziom obrony celu: zadawane obrażenia +3% za każdy punkt różnicy (maks. 30%)\n- Jeśli poziom obrony jest wyższy o co najmniej 5: moc bazowa +1
450. [[a1c10p2] Pasywka wroga [150504] — tekst klimatyczny] 르누아르는 자신의 원단 보다 무른것을 짓누른다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150504].flavor
   limit: do 120 znaków
   EN: Le Noir crushes whatever is softer than their own fabric.
   PL: Le Noir miażdży to, co bardziej miękkie od jego tkaniny.
451. [[a1c10p2] Pasywka wroga [148801] — nazwa] 원죄적 원피수급
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148801].name
   limit: do 50 znaków
   EN: Reaping Raw Hide: Original Sin Style
   PL: Pozyskiwanie Surowej Skóry: Grzech Pierworodny
452. [[a1c10p2] Pasywka wroga [148801] — opis] 턴 시작시 전장에 존재하는 무두질된 죄수가 2개체 이하면, 추가 슬롯 생성\n턴 종료시 <color=#ff6000><mark=#ff000040><b><u>전장에 존재하는 무두질된 죄수</u></b></mark></color> 1개체당, 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148801].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: When there are 2 or fewer Tanned Prisoners on the field, gain additional Slot\nTurn End: Gain 1 [AttackDmgUp] next turn for every <color=#ff6000><mark=#ff000040><b><u>Tanned Prisoner on the field</u></b></mark></color>
   PL: Jeśli na początku tury na polu walki są najwyżej 2 jednostki Wygarbowanych Więźniów, powstaje dodatkowy slot\nNa koniec tury za każdą <color=#ff6000><mark=#ff000040><b><u>jednostkę Wygarbowanego Więźnia na polu walki</u></b></mark></color> zyskuje na następną turę: [AttackDmgUp] 1
453. [[a1c10p2] Pasywka wroga [148801] — tekst klimatyczny] 죄인의 가죽을 뜯어내고 붙어있는 죄를 긁어내어 가죽을 수급한다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148801].flavor
   limit: do 160 znaków
   EN: The transgressor's hide is torn away, and the sin clinging to it is scraped clean, leaving only the hide to be harvested.
   PL: Zdziera skórę z grzeszników i zeskrobuje przywarte grzechy, by pozyskać surowiec.
454. [[a1c10p2] Pasywka wroga [148802] — nazwa] 재무두질 준비
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148802].name
   limit: do 40 znaków
   EN: Retanning Preparation
   PL: Przygotowanie do Ponownego Garbowania
455. [[a1c10p2] Pasywka wroga [148802] — opis] 전장에 자신을 제외하고 현재 체력이 최대 체력의 80% 미만인 아군이 있으면 추가 슬롯 생성
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148802].desc
   limit: do 130 znaków
   EN: Gain additional Slot when there is an ally, excluding this unit, with less than 80% HP on the field
   PL: Jeśli na polu walki jest poza tą jednostką sojusznik, którego obecne HP jest poniżej 80% maks. HP, powstaje dodatkowy slot
456. [[a1c10p2] Pasywka wroga [148802] — tekst klimatyczny] 다시 죄로 더럽혀진 가죽은 태너리로 회수하여 다시 무두질을 한다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148802].flavor
   limit: do 130 znaków
   EN: Once sin seeps back into the leather, the Tannery takes it in and works it clean all over again.
   PL: Skóry ponownie skalane grzechem wracają do garbarni i są garbowane od nowa.
457. [[a1c10p2] Pasywka wroga [148803] — nazwa] 원죄가죽 태너리 풀 가동
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148803].name
   limit: do 60 znaków
   EN: Tannery of the Original Sin: Full Operation
   PL: Garbarnia Grzechu Pierworodnego: Pełna Moc
458. [[a1c10p2] Pasywka wroga [148803] — opis] 자신의 본체 체력이 최대 체력의 50% 미만이 되면, 턴을 종료하고 패턴이 변경되며, 자신을 포함한 모든 아군이 이번 전투 동안 [RestrictFailed]를 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148803].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [RestrictFailed]
   znaczenie tagów: [RestrictFailed] = 규칙의 붕괴 / Rule Collapse
   EN: At less than 50% Core HP, end the turn and enter a new pattern; all allies, including this unit, gain [RestrictFailed] for the rest of this Encounter
   PL: Gdy HP Korpusu spadnie poniżej 50% maks. HP, kończy turę, zmienia wzorzec, a wszyscy sojusznicy, w tym ta jednostka, zyskują do końca tej walki: [RestrictFailed]
459. [[a1c10p2] Pasywka wroga [148803] — tekst klimatyczny] 가죽 수요 폭주. 원피 수급의 어려움. 원죄 가죽은 한때 쳐다보지도 않던 종류의 가죽이었지만 어떤 시즌을 계기로 수요가 폭주하여 가격이 높아져버렸다. 분명 예전에는 헐값에 팔리거나 폐기되거나하는 가죽이었다. 이제는 원죄 가죽 표면의 하자까지 감성의 영역으로 포장되어 소비된다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148803].flavor
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Demand has gone through the roof, while raw hides have only grown harder to come by. The hide of the original sinners was once the sort nobody would so much as glance at. Then one season changed everything: demand surged, prices soared, and what used to be sold for scraps or simply thrown away became coveted material.\n\nNow even the blemishes on its surface are dressed up as character and sold as part of the appeal.
   PL: Szał popytu na skórę. Trudności z pozyskaniem surowca. Skóra grzechu pierworodnego była kiedyś skórą, na którą nikt by nie spojrzał, ale po pewnym sezonie popyt wystrzelił i cena poszybowała w górę. Dawniej szła za bezcen albo do utylizacji. Teraz nawet skazy na powierzchni skóry grzechu pierworodnego sprzedaje się w opakowaniu z etykietką klimatu.
460. [[a1c10p2] Pasywka wroga [148804] — nazwa] 태너리 규칙
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148804].name
   limit: do 40 znaków
   EN: Rules of the Tannery
   PL: Zasady Garbarni
461. [[a1c10p2] Pasywka wroga [148804] — opis] 2턴부터 매 턴 시작시 무작위 적 3명에게 아래 효과 중 하나를 무작위로 부여함\n- [RestrictMob]\n- [RestrictBoss]\n- [RestrictTier1]\n- [RestrictDef]\n\n규칙 위반시, [RestrictDenied] 1 부여
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148804].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [RestrictMob], [RestrictBoss], [RestrictTier1], [RestrictDef], [RestrictDenied]
   znaczenie tagów: [RestrictMob] = 규칙: 원피 손상 금지 / Rule: Raw Hide Damage Prohibited; [RestrictBoss] = 규칙: 무두질 재촉 금지 / Rule: Tanning Rush Prohibited; [RestrictTier1] = 규칙: 공격적 태도 금지 / Rule: Offensive Behavior Prohibited; [RestrictDef] = 규칙: 방어적 태도 금지 / Rule: Defensive Behavior Prohibited; [RestrictDenied] = 태너리 규칙 위반 / Tannery Rule Violation
   EN: Starting from Turn 2, randomly inflict 1 of the following effects on 3 random enemies at the start of each turn\n- [RestrictMob]\n- [RestrictBoss]\n- [RestrictTier1]\n- [RestrictDef]\n\nWhen a Rule is violated, inflict 1 [RestrictDenied]
   PL: Od 2. tury na początku każdej tury nakłada na 3 losowych wrogów po 1 losowym efekcie z poniższych\n- [RestrictMob]\n- [RestrictBoss]\n- [RestrictTier1]\n- [RestrictDef]\n\nZa złamanie zasady nakłada: [RestrictDenied] 1
462. [[a1c10p2] Pasywka wroga [148804] — tekst klimatyczny] 고깃덩이와 가죽을 구분하는 것은 엄정한 무두질 절차와 규칙하에 구분지어진다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148804].flavor
   limit: do 130 znaków
   EN: What separates a slab of meat from hide is a strict regime of tanning, governed by exacting rules.
   PL: Co jest mięsem, a co skórą, rozstrzygają surowe procedury i zasady garbowania.
463. [[a1c10p2] Pasywka wroga [149101] — nazwa] 무두질된 죄수
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149101].name
   limit: do 40 znaków
   EN: Tanned Prisoner
   PL: Wygarbowany Więzień
464. [[a1c10p2] Pasywka wroga [149101] — opis] 사망 시, 이번 전투 동안 통제자의 방어 레벨이 영구적으로 1 감소
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149101].desc
   limit: do 120 znaków
   EN: On Death, the Overseer permanently loses 1 Defense Level for the rest of this Encounter
   PL: Po śmierci poziom obrony Nadzorcy trwale spada o 1 do końca tej walki
465. [[a1c10p2] Pasywka wroga [150604] — nazwa] 전투 속행
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150604].name
   limit: do 40 znaków
   EN: The Battle Continues
   PL: Walka Trwa Dalej
466. [[a1c10p2] Pasywka wroga [150604] — opis] 스테이지 시작시, 체력이 80%, 정신력이 45인 상태로 시작
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150604].desc
   limit: do 120 znaków
   EN: Start this Encounter with 80% HP and 45 SP
   PL: Zaczyna etap z 80% HP i 45 pkt Poczytalności
467. [[a1c10p2] Pasywka wroga [151001] — nazwa] 봉제시작
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151001].name
   limit: do 40 znaków
   EN: The Sewing Commences
   PL: Początek Szycia
468. [[a1c10p2] Pasywka wroga [151001] — opis] 턴 시작시, 무작위 적 2명에게 [NiddleExpected] 부여
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NiddleExpected]
   znaczenie tagów: [NiddleExpected] = 혀에 꽂힌 바늘 / Tongue-pinning Needle
   EN: Turn Start: Inflict [NiddleExpected] on 2 random enemies
   PL: Na początku tury nakłada na 2 losowych wrogów: [NiddleExpected]
469. [[a1c10p2] Pasywka wroga [151002] — nazwa] 핸드메이드
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151002].name
   limit: do 40 znaków
   EN: Handmade
   PL: Handmade
470. [[a1c10p2] Pasywka wroga [151002] — opis] 전장의 바늘이[TabExplain] 1개당 스킬 최종 위력 +1
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Skill Final Power +1 for every Needlekin[TabExplain] on the field
   PL: Moc końcowa umiejętności +1 za każdego Igiełka[TabExplain] na polu walki
471. [[a1c10p2] Pasywka wroga [151002] — tekst klimatyczny] 손 바느질은 숙련된 기능공들의 수가 생명이다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151002].flavor
   limit: do 150 znaków
   EN: No hand sewing survives on one pair of hands alone. A host of practiced artisans are needed to breathe life into it.
   PL: W szyciu ręcznym o wszystkim decyduje liczba wprawnych rzemieślników.
472. [[a1c10p2] Pasywka wroga [151003] — nazwa] 귀를 막아도 보이는 클레임
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151003].name
   limit: do 70 znaków
   EN: Unending, Unavoidable Stream of Customer Complaints
   PL: Skargi Widać Nawet z Zatkanymi Uszami
473. [[a1c10p2] Pasywka wroga [151003] — opis] 3배수 턴마다 고치의 울음소리가 들림\n2페이즈 진입시 고치의 울음소리가 매 턴 지속됨\n\n고치의 울음소리가 들리는 턴에는 행동불가상태에 면역\n\n흐트러짐 구간을 지나면 다음 턴에 [Vulnerable] 2 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151003].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: "Cry of the Cocoon" is heard every "multiple of 3" turns\nUpon entering Phase 2, "Cry of the Cocoon" continues to be heard every turn\n\nThis unit cannot be immobilized in the turn "Cry of the Cocoon" is heard\n\nIf this unit's HP is brought past its Stagger Threshold, gain 2 [Vulnerable] next turn
   PL: W każdej turze będącej wielokrotnością 3 słychać płacz Kokonu\nOd wejścia w fazę 2 płacz Kokonu trwa co turę\n\nW turach z płaczem Kokonu odporność na unieruchomienie\n\nPo przekroczeniu progu przełamania zyskuje na następną turę: [Vulnerable] 2
474. [[a1c10p2] Pasywka wroga [151003] — tekst klimatyczny] 고치에서 소리가 들려온다.\n‘80수 2합 아래는 원단 취급 안함.’ ‘단추구멍 왜 가로 아님?’\n‘구직기에 천축인가요?’ ‘셀비지 색 왜 빨간색 아니에요?’\n‘이거 방축가공처리 안됐네.’ ‘Super 150이하면 싸구려 원단이죠’\n‘Super 넘버가 그냥 실 굵기라고요? 직경이랑 번수랑 다른데 그것도 모르시네.’\n‘유니온스페셜로 당연히 처리 밑단 처리해주죠?’ ‘이거 리지드에요? 아, 셀비지인가?’\n‘자세히보니까 땀수가 너무 균일하네. 기계썼죠?’ ‘손 바느질 아니면 비스포크 아님.’\n‘아 이거 홀 밀라네제 아니네.’ ‘번수가 200은 넘어야 셔츠 원단이죠.’\n‘아 겉에 박음선 보이네.’ ‘박음선 두 줄 보이네. 탈락.’\n‘시접처리 왜 이래.’ ‘3플라이는 넘겨줘야지’
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151003].flavor
   limit: do 1120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Voices seep from the cocoon.\n\n"Anything under 80-count two-ply? Not even fabric!"\n"Why aren't the buttonholes horizontal?"\n"Jersey knit on machine? Really?"\n"Why isn't the selvage red?"\n"This hasn't even been shrink-proofed."\n"Anything below Super 150 is cheap cloth, obviously."\n"You think the Super scale is just yarn thickness? Diameter and yarn count aren't even the same thing. Don't you know that?"\n"You're finishing the hem with a Union Special, right? Of course you are!"\n"Is this Rigid? ... Oh. Selvage?"\n"Wait... the stitch-per-inch count is way too even. You used a machine, didn't you?"\n"It's not bespoke if it's not hand-stitched."\n"... That's not even a Milanese buttonhole."\n"Shirting needs to be over 200-count."\n"Ugh, I can see the stitching on the outside."\n"There, I can see two rows of stitching there. Rejected."\n"What's with this seam finish?"\n"Three-ply, minimum."
   PL: Z kokonu dobiegają głosy.\n‘Poniżej 80s dwunitki to dla mnie nie tkanina.’ ‘Czemu dziurki na guziki nie są poziome?’\n‘Dżersej ze starego krosna?’ ‘Czemu brzeg fabryczny nie jest czerwony?’\n‘Tego nawet nie zdekatyzowali.’ ‘Poniżej Super 150 to szmata, wiadomo.’\n‘Super to po prostu grubość nitki? Średnica i numer przędzy to co innego, nawet tego nie wiesz.’\n‘Dół oczywiście obrobicie na Union Special?’ ‘To raw denim? Aaa, selvedge?’\n‘Jak się przyjrzeć, ścieg zbyt równy. Maszyna, co?’ ‘Jak nie szyte ręcznie, to nie bespoke.’\n‘Ee, to nie jest nawet milanese.’ ‘Koszulowa to od 200 numeru.’\n‘O, na wierzchu widać stębnówkę.’ ‘Widać dwa szwy. Odpada.’\n‘Co to za wykończenie zapasów?’ ‘Minimum trzynitka.’
475. [[a1c10p2] Pasywka wroga [149604] — nazwa] 따갑게 내리쬐는 햇살
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149604].name
   limit: do 40 znaków
   EN: Shower of Stinging Sunshine
   PL: Piekące Promienie Słońca
476. [[a1c10p2] Pasywka wroga [149604] — opis] 햇살의 영향으로 레벨이 증가한 상태\n\n스테이지 시작시, [GoldenLeatherEnhance] 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149604].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [GoldenLeatherEnhance]
   znaczenie tagów: [GoldenLeatherEnhance] = 따갑게 내리쬐는 햇살[바느질의 왕] / Shower of Stinging Sunshine [King of Needleworks]
   EN: This unit's level is raised due to the influence of the sunshine\n\nEncounter Start: Gain [GoldenLeatherEnhance]
   PL: Stan z podniesionym poziomem pod wpływem słońca\n\nNa początku etapu zyskuje: [GoldenLeatherEnhance]
477. [[a1c10p2] Pasywka wroga [149604] — tekst klimatyczny] 햇빛의 온기에 귀 기울인 자들에게 햇살은 더욱 따갑고 눈부시고 강렬하게 들려온다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149604].flavor
   limit: do 150 znaków
   EN: To those who heed the warmth of the sunlight, its shine rings out all the more searing, dazzling, and intense.
   PL: Tym, którzy wsłuchują się w ciepło słonecznego światła, słońce odzywa się coraz bardziej kłująco, oślepiająco i gwałtownie.
478. [[a1c10p2] Pasywka wroga [148805] — nazwa] 전투 속행
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148805].name
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [[a1c10p2] Pasywka wroga [148805] — opis] 스테이지 시작시, 체력이 90%, 정신력이 45인 상태로 시작
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148805].desc
   limit: do 120 znaków
   EN: Start this Encounter with 90% HP and 45 SP
   PL: Zaczyna etap z 90% HP i 45 pkt Poczytalności
480. [[a1c10p2] Pasywka wroga [148305] — nazwa] 따갑게 내리쬐는 햇살
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148305].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [[a1c10p2] Pasywka wroga [148305] — opis] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n\n스테이지 시작 시 [ChargeNoir] 위력 2, 횟수 15 얻음\n\n스테이지 시작 시 정신력 30으로 시작하고, 비휘발성 보호막 1000 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148305].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Gain 2 [ChargeNoir] Potency and +15 [ChargeNoir] Count\n\nStart the Encounter with 30 SP and 1000 persistent Shield
   PL: Stan z podniesionym poziomem pod wpływem palących promieni słońca\n\nNa początku etapu zyskuje: [ChargeNoir] (moc 2, licznik 15)\n\nZaczyna etap z 30 pkt Poczytalności i zyskuje 1000 pkt nieulotnej Tarczy
482. [[a1c10p2] Pasywka wroga [148305] — tekst klimatyczny] 햇빛의 온기에 귀 기울인 자들에게 햇살은 더욱 따갑고 눈부시고 강렬하게 들려온다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148305].flavor
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [[a1c10p2] Pasywka wroga [1590001] — nazwa] 따갑게 내리쬐는 햇살
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=1590001].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [[a1c10p2] Pasywka wroga [1590001] — opis] 햇살의 영향으로 레벨이 증가한 상태
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=1590001].desc
   limit: do 120 znaków
   EN: This unit's level is raised due to the influence of the sunshine
   PL: Stan z podniesionym poziomem pod wpływem słońca
485. [[a1c10p2] Pasywka wroga [1590001] — tekst klimatyczny] 햇빛의 온기에 귀 기울인 자들에게 햇살은 더욱 따갑고 눈부시고 강렬하게 들려온다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=1590001].flavor
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [[a1c10p2] Pasywka wroga [149608] — nazwa] 귀를 막아도 보이는 클레임
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149608].name
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [[a1c10p2] Pasywka wroga [149608] — opis] 고치의 울음소리가 매 턴 지속됨\n행동불가상태에 면역
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149608].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: "Cry of the Cocoon" continues to be heard every turn\nCannot be immobilized[TabExplain]
   PL: Płacz Kokonu trwa co turę\nOdporność na unieruchomienie
488. [[a1c10p2] Pasywka wroga [151101] — nazwa] 따갑게 내리쬐는 햇살
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151101].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [[a1c10p2] Pasywka wroga [151101] — opis] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n스테이지 시작 시 [SapsareeGold] 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151101].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [SapsareeGold]
   znaczenie tagów: [SapsareeGold] = 따갑게 내리쬐는 햇살[수셰프] / Shower of Stinging Sunshine [Sous Chef]
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Gain [SapsareeGold]
   PL: Stan z podniesionym poziomem pod wpływem palących promieni słońca\nNa początku etapu zyskuje: [SapsareeGold]
490. [[a1c10p2] Pasywka wroga [151101] — tekst klimatyczny] 햇빛의 온기에 귀 기울인 자들에게 햇살은 더욱 따갑고 눈부시고 강렬하게 들려온다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151101].flavor
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [[a1c10p2] Pasywka wroga [151201] — nazwa] 따갑게 내리쬐는 햇살
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151201].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [[a1c10p2] Pasywka wroga [151201] — opis] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n스테이지 시작 시 체력을 전부 회복하고, [GoldenManager] 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151201].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [GoldenManager]
   znaczenie tagów: [GoldenManager] = 따갑게 내리쬐는 햇살[3층 플로어 매니저] / Shower of Stinging Sunshine [3F Floor Manager]
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Heal all HP and gain [GoldenManager]
   PL: Stan z podniesionym poziomem pod wpływem palących promieni słońca\nNa początku etapu odzyskuje całe HP i zyskuje: [GoldenManager]
493. [[a1c10p2] Pasywka wroga [151201] — tekst klimatyczny] 햇빛의 온기에 귀 기울인 자들에게 햇살은 더욱 따갑고 눈부시고 강렬하게 들려온다.
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151201].flavor
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c10p3] Wróg / część: Enemies-a1c10p3
- plik gry: `Enemies-a1c10p3.json`

494. [[a1c10p3] Wróg / część [1485] — nazwa] 간수
   źródło: Enemies-a1c10p3.json :: dataList[id=1485].name
   limit: do 40 znaków
   EN: The Warden
   PL: Strażnik Więzienny
495. [[a1c10p3] Wróg / część [148501] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=148501].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
496. [[a1c10p3] Wróg / część [1486] — nazwa] 간수
   źródło: Enemies-a1c10p3.json :: dataList[id=1486].name
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [[a1c10p3] Wróg / część [148601] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=148601].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [[a1c10p3] Wróg / część [1487] — nazwa] 신부
   źródło: Enemies-a1c10p3.json :: dataList[id=1487].name
   limit: do 40 znaków
   EN: The Chaplain
   PL: Kapelan
499. [[a1c10p3] Wróg / część [148701] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=148701].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [[a1c10p3] Wróg / część [1520] — nazwa] 형벌 촛대
   źródło: Enemies-a1c10p3.json :: dataList[id=1520].name
   limit: do 40 znaków
   EN: Candle of Retribution
   PL: Świecznik Kary
501. [[a1c10p3] Wróg / część [152001] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152001].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [[a1c10p3] Wróg / część [1522] — nazwa] 재단사 잔느 사르트르
   źródło: Enemies-a1c10p3.json :: dataList[id=1522].name
   limit: do 50 znaków
   EN: Jeanne Sartre, the Sartorial Tailor
   PL: Krawcowa Jeanne Sartre
503. [[a1c10p3] Wróg / część [152201] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152201].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [[a1c10p3] Wróg / część [1523] — nazwa] 잔느 마리 사르트르
   źródło: Enemies-a1c10p3.json :: dataList[id=1523].name
   limit: do 40 znaków
   EN: Jeanne-Marie Sartre
   PL: Jeanne-Marie Sartre
505. [[a1c10p3] Wróg / część [152301] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152301].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [[a1c10p3] Wróg / część [1524] — nazwa] 물랑루주 - 잔느 마리 사르트르
   źródło: Enemies-a1c10p3.json :: dataList[id=1524].name
   limit: do 50 znaków
   EN: Moulin Rouge - Jeanne-Marie Sartre
   PL: Moulin Rouge - Jeanne-Marie Sartre
507. [[a1c10p3] Wróg / część [152401] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152401].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [[a1c10p3] Wróg / część [1525] — nazwa] 시지프 백화점 설계도
   źródło: Enemies-a1c10p3.json :: dataList[id=1525].name
   limit: do 50 znaków
   EN: Grand Magasin Sisyphe Blueprint
   PL: Plan Domu Towarowego Sisyphe
509. [[a1c10p3] Wróg / część [152501] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152501].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [[a1c10p3] Wróg / część [1526] — nazwa] 시지프 시스템 설계도 - 르루주
   źródło: Enemies-a1c10p3.json :: dataList[id=1526].name
   limit: do 50 znaków
   EN: Sisyphe System Blueprint - Le Rouge
   PL: Plan Systemu Sisyphe - Le Rouge
511. [[a1c10p3] Wróg / część [152601] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152601].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [[a1c10p3] Wróg / część [1527] — nazwa] 시지프 시스템 설계도 - 르누아르
   źródło: Enemies-a1c10p3.json :: dataList[id=1527].name
   limit: do 50 znaków
   EN: Sisyphe System Blueprint - Le Noir
   PL: Plan Systemu Sisyphe - Le Noir
513. [[a1c10p3] Wróg / część [152701] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152701].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [[a1c10p3] Wróg / część [1517] — nazwa] 붉은 신[완숙]
   źródło: Enemies-a1c10p3.json :: dataList[id=1517].name
   limit: do 40 znaków
   EN: The Crimson God [Adulthood]
   PL: Szkarłatny Bóg [Dojrzałość]
515. [[a1c10p3] Wróg / część [151701] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=151701].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [[a1c10p3] Wróg / część [1518] — nazwa] 붉은 신의 뜯긴 살점
   źródło: Enemies-a1c10p3.json :: dataList[id=1518].name
   limit: do 50 znaków
   EN: Ripped Flesh of the Crimson God
   PL: Wyrwane Ciało Szkarłatnego Boga
517. [[a1c10p3] Wróg / część [151801] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=151801].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [[a1c10p3] Wróg / część [1521] — nazwa] 르루주 고위 스태프
   źródło: Enemies-a1c10p3.json :: dataList[id=1521].name
   limit: do 40 znaków
   EN: Le Rouge Senior Staff
   PL: Starszy personel Le Rouge
519. [[a1c10p3] Wróg / część [152101] — nazwa] 몸통
   źródło: Enemies-a1c10p3.json :: dataList[id=152101].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c10p3] Dymek bojowy: BattleSpeechBubbleDlg-a1c10p3
- plik gry: `BattleSpeechBubbleDlg-a1c10p3.json`

520. [[a1c10p3] Dymek bojowy [10SV-051_1] — opis] 스킬2 (1/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-051_1].desc
   limit: do 120 znaków
   EN: 스킬2 (1/2)
   PL: Umiejętność 2 (1/2)
521. [[a1c10p3] Dymek bojowy [10SV-051_1] — kwestia] 아코르드(accord).
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-051_1].dlg
   limit: do 120 znaków
   EN: Accord.
   PL: Accord.
522. [[a1c10p3] Dymek bojowy [10SV-051_2] — opis] 스킬2 (2/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-051_2].desc
   limit: do 120 znaków
   EN: 스킬2 (2/2)
   PL: Umiejętność 2 (2/2)
523. [[a1c10p3] Dymek bojowy [10SV-051_2] — kwestia] 피크(pique)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-051_2].dlg
   limit: do 120 znaków
   EN: Pique!
   PL: Pique!
524. [[a1c10p3] Dymek bojowy [10SV-052_1] — opis] 스킬3 (1/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-052_1].desc
   limit: do 120 znaków
   EN: 스킬3 (1/2)
   PL: Umiejętność 3 (1/2)
525. [[a1c10p3] Dymek bojowy [10SV-052_1] — kwestia] 쏟아져라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-052_1].dlg
   limit: do 120 znaków
   EN: Pour forth.
   PL: Spływajcie.
526. [[a1c10p3] Dymek bojowy [10SV-053_1] — opis] 스킬4 랜덤 보이스1
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-053_1].desc
   limit: do 120 znaków
   EN: 스킬4 랜덤 보이스1
   PL: Umiejętność 4, losowy głos 1
527. [[a1c10p3] Dymek bojowy [10SV-053_1] — kwestia] 섭취하라. 포식하라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-053_1].dlg
   limit: do 120 znaków
   EN: Consume. Feast.
   PL: Pochłaniajcie. Pożerajcie.
528. [[a1c10p3] Dymek bojowy [10SV-053_2] — opis] 스킬4 랜덤 보이스2
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-053_2].desc
   limit: do 120 znaków
   EN: 스킬4 랜덤 보이스2
   PL: Umiejętność 4, losowy głos 2
529. [[a1c10p3] Dymek bojowy [10SV-053_2] — kwestia] 채우고, 또 채워라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-053_2].dlg
   limit: do 120 znaków
   EN: Fill yourselves. Fill again.
   PL: Napełniajcie się, raz za razem.
530. [[a1c10p3] Dymek bojowy [10SV-054] — opis] 스킬5
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-054].desc
   limit: do 120 znaków
   EN: 스킬5
   PL: Umiejętność 5
531. [[a1c10p3] Dymek bojowy [10SV-054] — kwestia] 부족한 채로 눕지 말라..
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-054].dlg
   limit: do 120 znaków
   EN: Rest you not while hunger gnaws still.
   PL: Nie kładźcie się spać, póki głód gryzie.
532. [[a1c10p3] Dymek bojowy [10SV-055_1] — opis] 스킬6 (준필살기) -> 합승리 시 혹은 일방 공격 시 보이스 출력 (1/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-055_1].desc
   limit: do 120 znaków
   EN: 스킬6 (준필살기) -> 합승리 시 혹은 일방 공격 시 보이스 출력 (1/2)
   PL: Umiejętność 6 (prawie superatak) -> głos po wygranym starciu lub przy ataku jednostronnym (1/2)
533. [[a1c10p3] Dymek bojowy [10SV-055_1] — kwestia] 끊임없이
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-055_1].dlg
   limit: do 120 znaków
   EN: On and on...
   PL: Nieustannie
534. [[a1c10p3] Dymek bojowy [10SV-055_2] — opis] 스킬6 (준필살기) -> 합승리 시 혹은 일방 공격 시 보이스 출력 (2/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-055_2].desc
   limit: do 120 znaków
   EN: 스킬6 (준필살기) -> 합승리 시 혹은 일방 공격 시 보이스 출력 (2/2)
   PL: Umiejętność 6 (prawie superatak) -> głos po wygranym starciu lub przy ataku jednostronnym (2/2)
535. [[a1c10p3] Dymek bojowy [10SV-055_2] — kwestia] 나아갈지어다!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-055_2].dlg
   limit: do 120 znaków
   EN: We advance!
   PL: naprzód!
536. [[a1c10p3] Dymek bojowy [10SV-056_1] — opis] 스킬7 (2페이즈 스킬) (1/3)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_1].desc
   limit: do 120 znaków
   EN: 스킬7 (2페이즈 스킬) (1/3)
   PL: Umiejętność 7 (umiejętność 2. fazy) (1/3)
537. [[a1c10p3] Dymek bojowy [10SV-056_1] — kwestia] 남김없이
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_1].dlg
   limit: do 120 znaków
   EN: Leave no scrap.
   PL: Do ostatniej
538. [[a1c10p3] Dymek bojowy [10SV-056_2] — opis] 스킬7 (2페이즈 스킬) (2/3)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_2].desc
   limit: do 120 znaków
   EN: 스킬7 (2페이즈 스킬) (2/3)
   PL: Umiejętność 7 (umiejętność 2. fazy) (2/3)
539. [[a1c10p3] Dymek bojowy [10SV-056_2] — kwestia] 모두!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_2].dlg
   limit: do 120 znaków
   EN: Not a crumb!
   PL: okruszyny!
540. [[a1c10p3] Dymek bojowy [10SV-056_3] — opis] 스킬7 (2페이즈 스킬) (3/3)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_3].desc
   limit: do 120 znaków
   EN: 스킬7 (2페이즈 스킬) (3/3)
   PL: Umiejętność 7 (umiejętność 2. fazy) (3/3)
541. [[a1c10p3] Dymek bojowy [10SV-056_3] — kwestia] 먹어치워라!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-056_3].dlg
   limit: do 120 znaków
   EN: Devour it all!
   PL: Pożreć wszystko!
542. [[a1c10p3] Dymek bojowy [10SV-057_1] — opis] 스킬8 (2페이즈 스킬) (1/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-057_1].desc
   limit: do 120 znaków
   EN: 스킬8 (2페이즈 스킬) (1/2)
   PL: Umiejętność 8 (umiejętność 2. fazy) (1/2)
543. [[a1c10p3] Dymek bojowy [10SV-057_1] — kwestia] 채워지지 않는 결핍.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-057_1].dlg
   limit: do 120 znaków
   EN: A want that no feast can sate.
   PL: Niedosyt, którego nic nie zaspokoi.
544. [[a1c10p3] Dymek bojowy [10SV-057_2] — opis] 스킬8 (2페이즈 스킬) (2/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-057_2].desc
   limit: do 120 znaków
   EN: 스킬8 (2페이즈 스킬) (2/2)
   PL: Umiejętność 8 (umiejętność 2. fazy) (2/2)
545. [[a1c10p3] Dymek bojowy [10SV-057_2] — kwestia] 공허함.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-057_2].dlg
   limit: do 120 znaków
   EN: The hollowness.
   PL: Pustka.
546. [[a1c10p3] Dymek bojowy [10SV-058] — opis] 스킬9 (필살기) (1/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-058].desc
   limit: do 120 znaków
   EN: 스킬9 (필살기) (1/2)
   PL: Umiejętność 9 (superatak) (1/2)
547. [[a1c10p3] Dymek bojowy [10SV-058] — kwestia] 이 모든 기억까지 집어삼켜…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-058].dlg
   limit: do 120 znaków
   EN: I shall devour even these memories...
   PL: Pochłonę nawet wszystkie te wspomnienia…
548. [[a1c10p3] Dymek bojowy [10SV-058-01] — opis] 스킬9 (필살기) (2/2)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-058-01].desc
   limit: do 120 znaków
   EN: 스킬9 (필살기) (2/2)
   PL: Umiejętność 9 (superatak) (2/2)
549. [[a1c10p3] Dymek bojowy [10SV-058-01] — kwestia] 르루주를 충만케 하리라!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-058-01].dlg
   limit: do 120 znaków
   EN: ... and bring the Rouges to fullness!
   PL: i napełnię Le Rouge po brzegi!
550. [[a1c10p3] Dymek bojowy [10SV-059] — kwestia] 나의 존재… 본능… 허기. 여전히, 모르겠군.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059].dlg
   limit: do 120 znaków
   EN: My existence... nature... hunger... I still do not understand.
   PL: Moje istnienie… natura… głód. Wciąż tego nie pojmuję.
551. [[a1c10p3] Dymek bojowy [10SV-059_1] — opis] 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (1/4)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_1].desc
   limit: do 120 znaków
   EN: 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (1/4)
   PL: Umiejętność 9 (superatak po wykonaniu mechaniki) (1/4)
552. [[a1c10p3] Dymek bojowy [10SV-059_1] — kwestia] 나의 존재…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_1].dlg
   limit: do 120 znaków
   EN: My existence...
   PL: Moje istnienie…
553. [[a1c10p3] Dymek bojowy [10SV-059_2] — opis] 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (2/4)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_2].desc
   limit: do 120 znaków
   EN: 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (2/4)
   PL: Umiejętność 9 (superatak po wykonaniu mechaniki) (2/4)
554. [[a1c10p3] Dymek bojowy [10SV-059_2] — kwestia] 본능…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_2].dlg
   limit: do 120 znaków
   EN: Nature...
   PL: natura…
555. [[a1c10p3] Dymek bojowy [10SV-059_3] — opis] 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (3/4)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_3].desc
   limit: do 120 znaków
   EN: 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (3/4)
   PL: Umiejętność 9 (superatak po wykonaniu mechaniki) (3/4)
556. [[a1c10p3] Dymek bojowy [10SV-059_3] — kwestia] 허기.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_3].dlg
   limit: do 120 znaków
   EN: Hunger.
   PL: głód.
557. [[a1c10p3] Dymek bojowy [10SV-059_4] — opis] 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (4/4)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_4].desc
   limit: do 120 znaków
   EN: 스킬9 (기믹 수행이 완료된 상태로 필살기 발동) (4/4)
   PL: Umiejętność 9 (superatak po wykonaniu mechaniki) (4/4)
558. [[a1c10p3] Dymek bojowy [10SV-059_4] — kwestia] 여전히, 모르겠군.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-059_4].dlg
   limit: do 120 znaków
   EN: Still I do not understand.
   PL: Wciąż tego nie pojmuję.
559. [[a1c10p3] Dymek bojowy [10SV-061] — opis] 꿈같은 기억 0 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-061].desc
   limit: do 120 znaków
   EN: 꿈같은 기억 0 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   PL: Kwestia przy Niezniszczalnej Monecie po przegranym starciu umiejętnością 6, gdy Senne wspomnienia = 0
560. [[a1c10p3] Dymek bojowy [10SV-061] — kwestia] 너희가 준 청청한 색의 꽃신을 신고, 이 백화점을 오래도록 걸었지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-061].dlg
   limit: do 120 znaków
   EN: I remember. I walked the Grand Magasin in those pretty flower-shoes you gifted me.
   PL: Wasze kwieciste, błękitne trzewiki długo nosiły mnie po tym domu towarowym.
561. [[a1c10p3] Dymek bojowy [10SV-062] — opis] 꿈같은 기억 1 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-062].desc
   limit: do 120 znaków
   EN: 꿈같은 기억 1 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   PL: Kwestia przy Niezniszczalnej Monecie po przegranym starciu umiejętnością 6, gdy Senne wspomnienia = 1
562. [[a1c10p3] Dymek bojowy [10SV-062] — kwestia] 나는… 아프지 않기를 바랐던 것을, 다시 아프게 했고.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-062].dlg
   limit: do 120 znaków
   EN: Again have I hurt... those who I wished would never know pain.
   PL: Ja… znów sprawiam ból tym, którym go nie życzę.
563. [[a1c10p3] Dymek bojowy [10SV-063] — opis] 꿈같은 기억 2 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-063].desc
   limit: do 120 znaków
   EN: 꿈같은 기억 2 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   PL: Kwestia przy Niezniszczalnej Monecie po przegranym starciu umiejętnością 6, gdy Senne wspomnienia = 2
564. [[a1c10p3] Dymek bojowy [10SV-063] — kwestia] 나를 역겨워하던 자들을 망설임 없이 먹어치웠다.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-063].dlg
   limit: do 120 znaków
   EN: And I devoured... those who called me an abomination.
   PL: Tych, którzy się mną brzydzili, bez wahania pochłonął mój głód.
565. [[a1c10p3] Dymek bojowy [10SV-064] — opis] 꿈같은 기억 3 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-064].desc
   limit: do 120 znaków
   EN: 꿈같은 기억 3 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   PL: Kwestia przy Niezniszczalnej Monecie po przegranym starciu umiejętnością 6, gdy Senne wspomnienia = 3
566. [[a1c10p3] Dymek bojowy [10SV-064] — kwestia] 본능을 따라, 책임을 따라… 나는 미덕을 걸치고, 르루주의 목소리가 되었으니…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-064].dlg
   limit: do 130 znaków
   EN: Let by my nature, bound by my duty... I donned virtue and ascended as the Voice of Le Rouge...
   PL: Za naturą, za powinnością… przywdziawszy cnotę, stało się ze mnie głos Le Rouge…
567. [[a1c10p3] Dymek bojowy [10SV-065] — opis] 꿈같은 기억 4 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-065].desc
   limit: do 120 znaków
   EN: 꿈같은 기억 4 인 상태에서 스킬6 합 패배 시 파괴불가 코인으로 대사 출력
   PL: Kwestia przy Niezniszczalnej Monecie po przegranym starciu umiejętnością 6, gdy Senne wspomnienia = 4
568. [[a1c10p3] Dymek bojowy [10SV-065] — kwestia] 이제 다시는… 너희와 함께 걸을 수 없겠군.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-065].dlg
   limit: do 120 znaków
   EN: And so... I shall never be able to walk beside you again.
   PL: Już nigdy więcej… nie przejdę się z wami.
569. [[a1c10p3] Dymek bojowy [10SV-066] — opis] 151714번 스킬 사용시 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-066].desc
   limit: do 120 znaków
   EN: 151714번 스킬 사용시 대사
   PL: Kwestia przy użyciu umiejętności nr 151714
570. [[a1c10p3] Dymek bojowy [10SV-066] — kwestia] 본능의 독촉을 거부하지 말라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-066].dlg
   limit: do 120 znaków
   EN: Resist not nature's urging.
   PL: Nie opierajcie się ponagleniom natury.
571. [[a1c10p3] Dymek bojowy [10SV-067] — opis] 2페이즈 시작 시
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-067].desc
   limit: do 120 znaków
   EN: 2페이즈 시작 시
   PL: Na początku 2. fazy
572. [[a1c10p3] Dymek bojowy [10SV-067] — kwestia] 가시질 않는 의문들이 있다. 하지만… 누군가에게 질문을 던져선 안 돼.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-067].dlg
   limit: do 120 znaków
   EN: I still have so many questions... But I am no longer permitted to ask them.
   PL: Są pytania, które nie dają spokoju. Ale… nie wolno ich nikomu zadawać.
573. [[a1c10p3] Dymek bojowy [10SV-067-01] — kwestia] 모두가 기대하고, 바라왔던 목소리로서…나는, 이제 답을 주어야만 한다.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-067-01].dlg
   limit: do 120 znaków
   EN: As the Voice that holds the desires and expectations of all, my role is... to answer.
   PL: Jako głos, którego wszyscy wyczekiwali i pragnęli… muszę teraz dawać odpowiedzi.
574. [[a1c10p3] Dymek bojowy [10SV-069] — opis] 잔느 1페이즈 포착 스킬 장착
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-069].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 포착 스킬 장착
   PL: Jeanne, 1. faza: założenie umiejętności Uchwycenie
575. [[a1c10p3] Dymek bojowy [10SV-069] — kwestia] 마 퓌스. 삶을 운명으로 바꿀 시간이야.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-069].dlg
   limit: do 120 znaków
   EN: Ma puce. It's time now to turn life into fate.
   PL: Ma puce. Czas zamienić życie w los.
576. [[a1c10p3] Dymek bojowy [10SV-070_a] — opis] 잔느 1페이즈 포착 기믹 성공 후 다음 턴 시작시 (마지막 남은 설계도 처치 완료)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-070_a].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 포착 기믹 성공 후 다음 턴 시작시 (마지막 남은 설계도 처치 완료)
   PL: Jeanne, 1. faza: początek następnej tury po udanej mechanice Uchwycenia (ostatni pozostały plan zniszczony)
577. [[a1c10p3] Dymek bojowy [10SV-070_a] — kwestia] 멈춰. 너희의 시선으로, 나의… 우리의 세상을 못 박지 마.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-070_a].dlg
   limit: do 120 znaków
   EN: Stop. Don't nail my world—<i>his</i> and mine—into place with your gaze.
   PL: Przestańcie. Nie przybijajcie swoim spojrzeniem mojego… naszego świata.
578. [[a1c10p3] Dymek bojowy [10SV-070_b] — opis] 잔느 1페이즈 포착 기믹 성공 후 다음 턴 시작시 (마지막 남은 설계도 처치 완료)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-070_b].desc
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [[a1c10p3] Dymek bojowy [10SV-070_b] — kwestia] 바라보지 마. 이해하지도 못하면서, 멋대로 떠올리지 말라고.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-070_b].dlg
   limit: do 120 znaków
   EN: Stop gazing at me. You understand nothing about me. Stop deciding what I am in your head.
   PL: Nie patrz tak. Nic nie rozumiesz, więc nie wyobrażaj sobie, co chcesz.
580. [[a1c10p3] Dymek bojowy [10SV-071] — opis] 잔느 1페이즈 포착 기믹 어중간 성공 후 다음 턴 시작시 (설계도를 1~2명 죽였을 때)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-071].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 포착 기믹 어중간 성공 후 다음 턴 시작시 (설계도를 1~2명 죽였을 때)
   PL: Jeanne, 1. faza: początek następnej tury po częściowym sukcesie mechaniki Uchwycenia (zniszczone 1-2 plany)
581. [[a1c10p3] Dymek bojowy [10SV-071] — kwestia] 이대로 영원히 표류한다면… 나는 영영 두렵지 않을 거야.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-071].dlg
   limit: do 120 znaków
   EN: If I can drift like this forever... then I'll never have to be afraid again.
   PL: Jeśli tak będę dryfować bez końca… już nigdy nie będę się bać.
582. [[a1c10p3] Dymek bojowy [10SV-072] — opis] 잔느 1페이즈 포착 기믹 실패 후 다음 턴 시작시 (설계도를 한명도 못 죽였을 때)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-072].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 포착 기믹 실패 후 다음 턴 시작시 (설계도를 한명도 못 죽였을 때)
   PL: Jeanne, 1. faza: początek następnej tury po nieudanej mechanice Uchwycenia (nie zniszczono żadnego planu)
583. [[a1c10p3] Dymek bojowy [10SV-072] — kwestia] 온 세상을 나의 마음으로, 강렬한 색채로 물들여줄게.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-072].dlg
   limit: do 120 znaków
   EN: I'll color the whole world... with my heart. With my fierce colors.
   PL: Zabarwię cały świat moim sercem, jaskrawymi kolorami.
584. [[a1c10p3] Dymek bojowy [10SV-073] — opis] 잔느 1페이즈 152203 (가중치 3 1페이즈 강한 스킬)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-073].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 152203 (가중치 3 1페이즈 강한 스킬)
   PL: Jeanne, 1. faza, 152203 (mocna umiejętność 1. fazy z wagą ataku 3)
585. [[a1c10p3] Dymek bojowy [10SV-073] — kwestia] 내 마음에 못 박힌 감정…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-073].dlg
   limit: do 120 znaków
   EN: The emotions nailed into my heart...
   PL: Uczucia przybite do mojego serca…
586. [[a1c10p3] Dymek bojowy [10SV-073-01] — kwestia] 사명도, 후회도, 책임도 전부!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-073-01].dlg
   limit: do 120 znaków
   EN: Duty? Regret? Responsibility?
   PL: Misja, żal, odpowiedzialność, wszystko!
587. [[a1c10p3] Dymek bojowy [10SV-073-02] — kwestia] 놓아버리자.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-073-02].dlg
   limit: do 120 znaków
   EN: Let it go. All of it.
   PL: Puśćmy to.
588. [[a1c10p3] Dymek bojowy [10SV-074] — opis] 잔느 1페이즈 152204 (회피 성공시)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-074].desc
   limit: do 120 znaków
   EN: 잔느 1페이즈 152204 (회피 성공시)
   PL: Jeanne, 1. faza, 152204 (po udanym uniku)
589. [[a1c10p3] Dymek bojowy [10SV-074] — kwestia] 닿지 못했네.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-074].dlg
   limit: do 120 znaków
   EN: You couldn't reach me.
   PL: Nie sięgnęło.
590. [[a1c10p3] Dymek bojowy [10SV-075] — opis] 잔느 뫼르소가 흐트러지거나 체력 30% 미만일 때 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-075].desc
   limit: do 120 znaków
   EN: 잔느 뫼르소가 흐트러지거나 체력 30% 미만일 때 (전투당 1회)
   PL: Jeanne: gdy Meursault zostanie przełamany lub ma mniej niż 30% HP (1 raz na walkę)
591. [[a1c10p3] Dymek bojowy [10SV-075] — kwestia] 당신도 이해받고 싶잖아. 그런데 왜 본심을 자꾸 감추고, 그들에게 못 박히려는 건데?  마 퓌스. 오늘만큼은 당신을 정말로… 이해하지 못하겠어.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-075].dlg
   limit: do 200 znaków
   EN: You want to be understood too, don't you? Why bury your heart and offer yourself up to their nails? Ma puce, I'm finding it so hard to understand you today.
   PL: Ty też chcesz być zrozumiany. To czemu wciąż ukrywasz, co czujesz, i dajesz się im przybijać? Ma puce. Dziś naprawdę… nie potrafię cię zrozumieć.
592. [[a1c10p3] Dymek bojowy [10SV-076_a] — opis] 잔느 2페이즈 왈츠 합 진행시 (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_a].desc
   limit: do 120 znaków
   EN: 잔느 2페이즈 왈츠 합 진행시 (2종)
   PL: Jeanne, 2. faza: podczas starcia walca (2 warianty)
593. [[a1c10p3] Dymek bojowy [10SV-076_a] — kwestia] 마르슈(Marche)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_a].dlg
   limit: do 120 znaków
   EN: Marche!
   PL: Marche!
594. [[a1c10p3] Dymek bojowy [10SV-076_a-01] — kwestia] 코테(côté)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_a-01].dlg
   limit: do 120 znaków
   EN: Côté!
   PL: Côté!
595. [[a1c10p3] Dymek bojowy [10SV-076_a-02] — kwestia] 아상블레(assemblé)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_a-02].dlg
   limit: do 120 znaków
   EN: Assemblé!
   PL: Assemblé!
596. [[a1c10p3] Dymek bojowy [10SV-076_b] — opis] 잔느 2페이즈 왈츠 합 진행시 (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_b].desc
   (powtórzenie elementu 592 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [[a1c10p3] Dymek bojowy [10SV-076_b] — kwestia] 앙(Un)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_b].dlg
   limit: do 120 znaków
   EN: Un!
   PL: Un!
598. [[a1c10p3] Dymek bojowy [10SV-076_b-01] — kwestia] 두(Deux)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_b-01].dlg
   limit: do 120 znaków
   EN: Deux!
   PL: Deux!
599. [[a1c10p3] Dymek bojowy [10SV-076_b-02] — kwestia] 트와(Trois)!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-076_b-02].dlg
   limit: do 120 znaków
   EN: Trois!
   PL: Trois!
600. [[a1c10p3] Dymek bojowy [10SV-077] — opis] 잔느 2페이즈 152304 (왈츠 합 기믹 실패시 사용하는 스킬)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-077].desc
   limit: do 120 znaków
   EN: 잔느 2페이즈 152304 (왈츠 합 기믹 실패시 사용하는 스킬)
   PL: Jeanne, 2. faza, 152304 (umiejętność po nieudanej mechanice starcia walca)
601. [[a1c10p3] Dymek bojowy [10SV-077] — kwestia] 받지 않겠다면, 주지도 말았어야지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-077].dlg
   limit: do 120 znaków
   EN: You should never have given if you were never going to accept.
   PL: Skoro nie chciałeś przyjąć, nie trzeba było dawać.
602. [[a1c10p3] Dymek bojowy [10SV-078_a] — opis] 잔느 2페이즈 152305 (왈츠 합 기믹 성공시 사용하는 스킬) (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_a].desc
   limit: do 120 znaków
   EN: 잔느 2페이즈 152305 (왈츠 합 기믹 성공시 사용하는 스킬) (2종)
   PL: Jeanne, 2. faza, 152305 (umiejętność po udanej mechanice starcia walca) (2 warianty)
603. [[a1c10p3] Dymek bojowy [10SV-078_a] — kwestia] 어때? 아름답지 않아?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_a].dlg
   limit: do 120 znaków
   EN: How do you find it? Isn't it beautiful?
   PL: I jak? Czy to nie piękne?
604. [[a1c10p3] Dymek bojowy [10SV-078_b] — opis] 잔느 2페이즈 152305 (왈츠 합 기믹 성공시 사용하는 스킬) (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_b].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [[a1c10p3] Dymek bojowy [10SV-078_b] — kwestia] 이것 봐. 우리는 서로를 이해하고 있어
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_b].dlg
   limit: do 120 znaków
   EN: See? We understand each other.
   PL: Widzisz? Rozumiemy się nawzajem
606. [[a1c10p3] Dymek bojowy [10SV-078_c] — opis] 잔느 2페이즈 152305 (왈츠 합 기믹 성공시 사용하는 스킬) (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_c].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [[a1c10p3] Dymek bojowy [10SV-078_c] — kwestia] 마 퓌스. 당신이 있어야만 내 세계도 완전해져.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-078_c].dlg
   limit: do 120 znaków
   EN: Ma puce... my world can only be complete with you in it.
   PL: Ma puce. Mój świat jest pełny tylko z tobą.
608. [[a1c10p3] Dymek bojowy [10SV-079] — opis] 잔느 2페이즈 152306 (왈츠 합 기믹 실패시 사용하는 회피)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-079].desc
   limit: do 120 znaków
   EN: 잔느 2페이즈 152306 (왈츠 합 기믹 실패시 사용하는 회피)
   PL: Jeanne, 2. faza, 152306 (unik po nieudanej mechanice starcia walca)
609. [[a1c10p3] Dymek bojowy [10SV-079] — kwestia] 틀렸어. 그 발이 아니잖아!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-079].dlg
   limit: do 120 znaków
   EN: Wrong foot. That's not the step!
   PL: Źle. Nie ta noga!
610. [[a1c10p3] Dymek bojowy [10SV-079-01] — opis] 잔느 2페이즈 152306 (왈츠 합 기믹 실패시 사용하는 회피) (2종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-079-01].desc
   limit: do 120 znaków
   EN: 잔느 2페이즈 152306 (왈츠 합 기믹 실패시 사용하는 회피) (2종)
   PL: Jeanne, 2. faza, 152306 (unik po nieudanej mechanice starcia walca) (2 warianty)
611. [[a1c10p3] Dymek bojowy [10SV-079-01] — kwestia] 이 템포가 아냐.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-079-01].dlg
   limit: do 120 znaków
   EN: Not the right tempo.
   PL: Nie to tempo.
612. [[a1c10p3] Dymek bojowy [10SV-080_a] — opis] 잔느 3페이즈 시작 전 연출 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_a].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 시작 전 연출 대사
   PL: Jeanne: kwestia z inscenizacji przed początkiem 3. fazy
613. [[a1c10p3] Dymek bojowy [10SV-080_a] — kwestia] 당신은… 첫걸음에 다가와, 두걸음에 머물러, 세걸음에 멀어졌지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_a].dlg
   limit: do 120 znaków
   EN: You came to me on the first step, stayed on the second, and drifted away on the third.
   PL: Ty… przy pierwszym kroku podszedłeś, przy drugim zostałeś, przy trzecim się oddaliłeś.
614. [[a1c10p3] Dymek bojowy [10SV-080_b] — opis] 잔느 3페이즈 시작 전 연출 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_b].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [[a1c10p3] Dymek bojowy [10SV-080_b] — kwestia] 그럼… 그 다음은? 다음엔 어디로 발을 뻗을 건데?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_b].dlg
   limit: do 120 znaków
   EN: So... what comes next, then? Where will your foot fall now?
   PL: To… co dalej? Gdzie postawisz stopę teraz?
616. [[a1c10p3] Dymek bojowy [10SV-080_c] — opis] 잔느 3페이즈 시작 전 연출 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_c].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [[a1c10p3] Dymek bojowy [10SV-080_c] — kwestia] 모르겠다면… 그냥 내 곁으로 돌아와. 당신의 첫걸음처럼.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-080_c].dlg
   limit: do 120 znaków
   EN: Are you lost...? Then just come back to me, like the first step of this dance.
   PL: Jeśli nie wiesz… po prostu wróć do mnie. Tak jak w pierwszym kroku.
618. [[a1c10p3] Dymek bojowy [10SV-081_a] — opis] 잔느 3페이즈 합 차단 스킬 장착시 (거의 매턴 들릴 거라 3종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_a].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 합 차단 스킬 장착시 (거의 매턴 들릴 거라 3종)
   PL: Jeanne, 3. faza: przy założeniu umiejętności blokującej starcie (słychać ją prawie co turę, więc 3 warianty)
619. [[a1c10p3] Dymek bojowy [10SV-081_a] — kwestia] 합리성을 따지기엔 늦었어. 무대는, 세상은 원래 공평하지 않거든.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_a].dlg
   limit: do 120 znaków
   EN: It's too late to discuss rationality. The stage—the world—was never fair to begin with.
   PL: Za późno, żeby rozważać, co rozsądne. Scena, świat, nigdy nie były sprawiedliwe.
620. [[a1c10p3] Dymek bojowy [10SV-081_b] — opis] 잔느 3페이즈 합 차단 스킬 장착시 (거의 매턴 들릴 거라 3종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_b].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [[a1c10p3] Dymek bojowy [10SV-081_b] — kwestia] 시선에 둘러싸인 당신들이, 어디로 향할 수 있을런지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_b].dlg
   limit: do 120 znaków
   EN: You people are all hemmed in by gazes. Is there even a place left for you to step?
   PL: Osaczeni spojrzeniami… dokąd właściwie możecie pójść?
622. [[a1c10p3] Dymek bojowy [10SV-081_c] — opis] 잔느 3페이즈 합 차단 스킬 장착시 (거의 매턴 들릴 거라 3종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_c].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [[a1c10p3] Dymek bojowy [10SV-081_c] — kwestia] 타인은 지옥이야. 마주하고 싶지 않은, 끔찍한 지옥.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_c].dlg
   limit: do 120 znaków
   EN: Hell is other people. A horrible, hideous hell I don't want to face.
   PL: Piekło to inni. Okropne piekło, w które nie chcę patrzeć.
624. [[a1c10p3] Dymek bojowy [10SV-081_d] — opis] 잔느 3페이즈 합 차단 스킬 장착시 (거의 매턴 들릴 거라 3종)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_d].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [[a1c10p3] Dymek bojowy [10SV-081_d] — kwestia] 생각하지 마. 생각하지 말자는 생각조차 하지 마.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-081_d].dlg
   limit: do 120 znaków
   EN: Just stop thinking. Stop thinking about not thinking, even.
   PL: Nie myśl. Nie myśl nawet o tym, żeby nie myśleć.
626. [[a1c10p3] Dymek bojowy [10SV-082] — opis] 잔느 3페이즈 첫번째 왈츠 합 기믹이 나왔을 때 (거미 잔느로 처음 변신했을 때)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-082].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 첫번째 왈츠 합 기믹이 나왔을 때 (거미 잔느로 처음 변신했을 때)
   PL: Jeanne, 3. faza: pierwsze pojawienie się mechaniki starcia walca (pierwsza przemiana w pajęczą Jeanne)
627. [[a1c10p3] Dymek bojowy [10SV-082] — kwestia] 다시 춤출 시간이야. 내게 보이는 세계에서. 내가 만들어갈 의미 위에서.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-082].dlg
   limit: do 130 znaków
   EN: Time to resume our dance. Dance in the world as I see it. Dance upon the meaning I will assign.
   PL: Pora znów zatańczyć. W świecie, który widzę. Na znaczeniu, które sama nadam.
628. [[a1c10p3] Dymek bojowy [10SV-083] — opis] 잔느 3페이즈 왈츠 합 기믹 뫼르소로 성공 시
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-083].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 왈츠 합 기믹 뫼르소로 성공 시
   PL: Jeanne, 3. faza: sukces mechaniki starcia walca z udziałem Meursaulta
629. [[a1c10p3] Dymek bojowy [10SV-083] — kwestia] 리듬에 맞춰, 강하게, 다시 약하게.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-083].dlg
   limit: do 120 znaków
   EN: Find the rhythm. Forte... and then piano.
   PL: W rytm: mocno, a potem znów cicho.
630. [[a1c10p3] Dymek bojowy [10SV-084] — opis] 잔느 3페이즈 왈츠 합 기믹 뫼르소로 실패 시
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-084].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 왈츠 합 기믹 뫼르소로 실패 시
   PL: Jeanne, 3. faza: porażka mechaniki starcia walca z udziałem Meursaulta
631. [[a1c10p3] Dymek bojowy [10SV-084] — kwestia] 잊었을 리는 없고… 날 놀리는 거야?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-084].dlg
   limit: do 120 znaków
   EN: You couldn't have forgotten... Is this you teasing me?
   PL: Nie mogłeś zapomnieć… Drażnisz się ze mną?
632. [[a1c10p3] Dymek bojowy [10SV-085] — opis] 잔느 3페이즈 왈츠 합 기믹 실패 시 (뫼르소가 아닌 수감자로 대처 시)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-085].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 왈츠 합 기믹 실패 시 (뫼르소가 아닌 수감자로 대처 시)
   PL: Jeanne, 3. faza: porażka mechaniki starcia walca (gdy odpowiada Grzesznik inny niż Meursault)
633. [[a1c10p3] Dymek bojowy [10SV-085] — kwestia] 너희는, 이 벽에 영영 닿지 못하겠지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-085].dlg
   limit: do 120 znaków
   EN: None of you will ever reach this wall.
   PL: Nigdy nie dosięgniecie tej ściany.
634. [[a1c10p3] Dymek bojowy [10SV-086] — opis] 잔느 3페이즈 설계도 사망 시
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-086].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 설계도 사망 시
   PL: Jeanne, 3. faza: po śmierci planu
635. [[a1c10p3] Dymek bojowy [10SV-086] — kwestia] 무엇 하나, 바라보는대로 존재하는 게 없네… 어지러워라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-086].dlg
   limit: do 120 znaków
   EN: Not a single thing exists as my gaze insists it is... It's so dizzying.
   PL: Nic nie istnieje tak, jak to widzę… Kręci mi się w głowie.
636. [[a1c10p3] Dymek bojowy [10SV-087] — opis] 잔느 3페이즈 거대 폼 필살기 스킬 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-087].desc
   limit: do 120 znaków
   EN: 잔느 3페이즈 거대 폼 필살기 스킬 대사
   PL: Jeanne, 3. faza: kwestia superataku w olbrzymiej formie
637. [[a1c10p3] Dymek bojowy [10SV-087] — kwestia] 나의 불안.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-087].dlg
   limit: do 120 znaków
   EN: My anxiety.
   PL: Mój niepokój.
638. [[a1c10p3] Dymek bojowy [10SV-087-01] — kwestia] 나의 공포…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-087-01].dlg
   limit: do 120 znaków
   EN: My fears.
   PL: Mój lęk…
639. [[a1c10p3] Dymek bojowy [10SV-087-02] — kwestia] 느껴봐. 낯설게 못 박힌 시선 속 몰이해를.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-087-02].dlg
   limit: do 120 znaków
   EN: Feel it—the incomprehension of being nailed under an alienating gaze.
   PL: Poczuj to. Niezrozumienie pod obcym spojrzeniem, które przybija.
640. [[a1c10p3] Dymek bojowy [10SV-089] — opis] 뫼르소가 흐트러지거나 체력 30% 미만일 때 (전투당 1회) 답 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-089].desc
   limit: do 120 znaków
   EN: 뫼르소가 흐트러지거나 체력 30% 미만일 때 (전투당 1회) 답 대사
   PL: Odpowiedź na kwestię: gdy Meursault zostanie przełamany lub ma mniej niż 30% HP (1 raz na walkę)
641. [[a1c10p3] Dymek bojowy [10SV-089] — kwestia] 이해하지 못하기에… 잔느, 너는 나를 이해하려 노력할 것이다. 그러니 나 또한…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-089].dlg
   limit: do 120 znaków
   EN: You cannot understand me, Jeanne... that is why you keep trying. And I will, too...
   PL: Właśnie dlatego, że nie rozumiesz… Jeanne, będziesz próbować mnie zrozumieć. Więc i ja…
642. [[a1c10p3] Dymek bojowy [10SV-089-01] — opis] 뫼르소가 흐트러지거나 체력 30% 미만일 때 (전투당 1회) 답 대사
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-089-01].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [[a1c10p3] Dymek bojowy [10SV-089-01] — kwestia] 이해하지 못하기에… 잔느, 너는 나를 이해하려 노력할 것이다. 그러니 나 또한…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-089-01].dlg
   (powtórzenie elementu 641 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [[a1c10p3] Dymek bojowy [10SV-119] — opis] [1페이즈] 스테이지 시작 시의 명령 페이즈
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-119].desc
   limit: do 120 znaków
   EN: [1페이즈] 스테이지 시작 시의 명령 페이즈
   PL: [1. faza] Faza rozkazów na początku etapu
645. [[a1c10p3] Dymek bojowy [10SV-119] — kwestia] 영원의 시대가 도래했으니… 죄인은 고통받을지어다…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-119].dlg
   limit: do 120 znaków
   EN: The Age of Eternity hath arrived. Suffer shall the transgressor.
   PL: Nadszedł wiek wieczności… Niechaj grzesznik cierpi…
646. [[a1c10p3] Dymek bojowy [10SV-120_A] — opis] [1페이즈] 스킬 148504 사용하는 턴 시작 시의 명령 페이즈
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-120_A].desc
   limit: do 120 znaków
   EN: [1페이즈] 스킬 148504 사용하는 턴 시작 시의 명령 페이즈
   PL: [1. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148504
647. [[a1c10p3] Dymek bojowy [10SV-120_A] — kwestia] 무거운 형벌을.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-120_A].dlg
   limit: do 120 znaków
   EN: Vengeance upon thee.
   PL: Ciężka kara.
648. [[a1c10p3] Dymek bojowy [10SV-120_B] — opis] [1페이즈] 스킬 148503 공격할 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-120_B].desc
   limit: do 120 znaków
   EN: [1페이즈] 스킬 148503 공격할 때
   PL: [1. faza] Atak umiejętnością 148503
649. [[a1c10p3] Dymek bojowy [10SV-120_B] — kwestia] 두려워하라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-120_B].dlg
   limit: do 120 znaków
   EN: Thou shalt fear.
   PL: Lękajcie się.
650. [[a1c10p3] Dymek bojowy [10SV-121] — opis] [1페이즈] 스킬 148504 공격할 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-121].desc
   limit: do 120 znaków
   EN: [1페이즈] 스킬 148504 공격할 때
   PL: [1. faza] Atak umiejętnością 148504
651. [[a1c10p3] Dymek bojowy [10SV-121] — kwestia] 단죄…!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-121].dlg
   limit: do 120 znaków
   EN: Condemned be thou!
   PL: Potępienie…!
652. [[a1c10p3] Dymek bojowy [10SV-122] — opis] [1페이즈] 스킬 148505 사용하는 턴 시작 시의 명령 페이즈
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-122].desc
   limit: do 120 znaków
   EN: [1페이즈] 스킬 148505 사용하는 턴 시작 시의 명령 페이즈
   PL: [1. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148505
653. [[a1c10p3] Dymek bojowy [10SV-122] — kwestia] 죄를 직시하고, 징벌을 받으라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-122].dlg
   limit: do 120 znaków
   EN: Face thy sins. Receive thy punishment.
   PL: Spójrz w oczy swemu grzechowi i przyjmij karę.
654. [[a1c10p3] Dymek bojowy [10SV-123] — opis] [1페이즈] 스킬 148505 공격할 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-123].desc
   limit: do 120 znaków
   EN: [1페이즈] 스킬 148505 공격할 때
   PL: [1. faza] Atak umiejętnością 148505
655. [[a1c10p3] Dymek bojowy [10SV-123] — kwestia] 순종하라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-123].dlg
   limit: do 120 znaków
   EN: Obey.
   PL: Bądź posłuszny.
656. [[a1c10p3] Dymek bojowy [10SV-124] — opis] [2페이즈] 페이즈 전환 이후 첫 턴 시작 시의 명령 페이즈
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-124].desc
   limit: do 120 znaków
   EN: [2페이즈] 페이즈 전환 이후 첫 턴 시작 시의 명령 페이즈
   PL: [2. faza] Faza rozkazów na początku pierwszej tury po zmianie fazy
657. [[a1c10p3] Dymek bojowy [10SV-124] — kwestia] 죄인은 기억하라… 참회하지 않는 자… 흙으로 돌아가리라…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-124].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Let the transgressor bear in mind.\nThose who do not repent...\nShall return to dust.
   PL: Pamiętaj, grzeszniku…\nkto nie żałuje…\nw proch się obróci…
658. [[a1c10p3] Dymek bojowy [10SV-125_A] — opis] [2페이즈] 스킬 148603 합 시작 시 (대사 번갈아가며 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_A].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148603 합 시작 시 (대사 번갈아가며 사용)
   PL: [2. faza] Początek starcia umiejętności 148603 (kwestie na przemian)
659. [[a1c10p3] Dymek bojowy [10SV-125_A] — kwestia] 죄를 기억하라!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_A].dlg
   limit: do 120 znaków
   EN: Remember thy transgression!
   PL: Pamiętaj o grzechu!
660. [[a1c10p3] Dymek bojowy [10SV-125_B] — opis] [2페이즈] 스킬 148603 합 시작 시 (대사 번갈아가며 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_B].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[a1c10p3] Dymek bojowy [10SV-125_B] — kwestia] 회심하라!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_B].dlg
   limit: do 120 znaków
   EN: Repent!
   PL: Nawróć się!
662. [[a1c10p3] Dymek bojowy [10SV-125_C] — opis] [2페이즈] 스킬 148603 합 시작 시 (대사 번갈아가며 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_C].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [[a1c10p3] Dymek bojowy [10SV-125_C] — kwestia] 이는 심판의 증거.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-125_C].dlg
   limit: do 120 znaków
   EN: Behold, the proof of judgment.
   PL: Oto dowód sądu.
664. [[a1c10p3] Dymek bojowy [10SV-126] — opis] [2페이즈] 스킬 148607 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-126].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148607 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   PL: [2. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148607 (1 raz na walkę)
665. [[a1c10p3] Dymek bojowy [10SV-126] — kwestia] 세계가 닫혔으니… 믿음 없는 저항과 도피에 어떤 안식도 없으리라…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-126].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The world hath been closed...\nNo rest shall await those who resist without faith and flee from that which is theirs to bear...
   PL: Świat został zamknięty…\nNie zazna spoczynku opór bez wiary ani ucieczka…
666. [[a1c10p3] Dymek bojowy [10SV-127] — opis] [2페이즈] 스킬 148608 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-127].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148608 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   PL: [2. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148608 (1 raz na walkę)
667. [[a1c10p3] Dymek bojowy [10SV-127] — kwestia] 하루는 천년과 같고… 천년은 하루와 같으니… 죄인은 영원을 헤아리며 죄를 뉘우치라…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-127].dlg
   limit: do 170 znaków
   EN: A day is as a thousand years... and a thousand years as a day. O transgressor, reckon thou eternity, and repent thee of thy sins...
   PL: Dzień jest jak tysiąc lat… a tysiąc lat jak dzień… Grzeszniku, licz wieczność i żałuj za grzechy…
668. [[a1c10p3] Dymek bojowy [10SV-128_A] — opis] [2페이즈] 스킬 148608 공격할 때 (강제 퇴장) (데드씬 A, B, C에 맞추어 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_A].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148608 공격할 때 (강제 퇴장) (데드씬 A, B, C에 맞추어 사용)
   PL: [2. faza] Atak umiejętnością 148608 (Przymusowe usunięcie) (dobierane do scen śmierci A, B, C)
669. [[a1c10p3] Dymek bojowy [10SV-128_A] — kwestia] 영혼은 산산이 부서지리라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_A].dlg
   limit: do 120 znaków
   EN: Souls shall be broken asunder.
   PL: Dusze roztrzaskają się w proch.
670. [[a1c10p3] Dymek bojowy [10SV-128_B] — opis] [2페이즈] 스킬 148608 공격할 때 (강제 퇴장) (데드씬 A, B, C에 맞추어 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_B].desc
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [[a1c10p3] Dymek bojowy [10SV-128_B] — kwestia] 이해치 못한 것에 경외하라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_B].dlg
   limit: do 120 znaków
   EN: Tremble before that which thou understandest not.
   PL: Lękaj się tego, czego nie pojmujesz.
672. [[a1c10p3] Dymek bojowy [10SV-128_C] — opis] [2페이즈] 스킬 148608 공격할 때 (강제 퇴장) (데드씬 A, B, C에 맞추어 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_C].desc
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [[a1c10p3] Dymek bojowy [10SV-128_C] — kwestia] 우매한 자의 눈을 가리매, 오직 죄만을 직시하라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-128_C].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The eyes of the foolish shall be blinded.\nBehold thou naught but thy transgression.
   PL: Zasłonięto oczy głupca,\nniechaj patrzy jeno na swój grzech.
674. [[a1c10p3] Dymek bojowy [10SV-129_A] — opis] [2페이즈] 스킬 148607 공격할 때 (심판의 날) (대사 번갈아가며 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-129_A].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148607 공격할 때 (심판의 날) (대사 번갈아가며 사용)
   PL: [2. faza] Atak umiejętnością 148607 (Dzień Sądu) (kwestie na przemian)
675. [[a1c10p3] Dymek bojowy [10SV-129_A] — kwestia] 불의와 거짓으로 가득 찬 죄인의 심장에… 심판의 망치를…!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-129_A].dlg
   limit: do 120 znaków
   EN: Let the hammer of judgment fall upon thine iniquitous and deceitful heart!
   PL: W serce grzesznika pełne nieprawości i fałszu… niech spadnie młot sądu…!
676. [[a1c10p3] Dymek bojowy [10SV-129_B] — opis] [2페이즈] 스킬 148607 공격할 때 (심판의 날) (대사 번갈아가며 사용)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-129_B].desc
   (powtórzenie elementu 674 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[a1c10p3] Dymek bojowy [10SV-129_B] — kwestia] 심판…! 선고…! 단죄…!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-129_B].dlg
   limit: do 120 znaków
   EN: I judge thee... I sentence thee... I condemn thee...!
   PL: Sąd…! Wyrok…! Potępienie…!
678. [[a1c10p3] Dymek bojowy [10SV-130] — opis] [2페이즈] 스킬 148607 사용하는 턴 시작 시의 명령 페이즈 (10SV-126 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-130].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148607 사용하는 턴 시작 시의 명령 페이즈 (10SV-126 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   PL: [2. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148607 (po pierwszym odtworzeniu 10SV-126 leci już tylko to)
679. [[a1c10p3] Dymek bojowy [10SV-130] — kwestia] 질서에 순응하라…!
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-130].dlg
   limit: do 120 znaków
   EN: Submit to order!
   PL: Poddaj się porządkowi…!
680. [[a1c10p3] Dymek bojowy [10SV-131] — opis] [2페이즈] 스킬 148608 사용하는 턴 시작 시의 명령 페이즈 (10SV-127 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-131].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148608 사용하는 턴 시작 시의 명령 페이즈 (10SV-127 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   PL: [2. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148608 (po pierwszym odtworzeniu 10SV-127 leci już tylko to)
681. [[a1c10p3] Dymek bojowy [10SV-131] — kwestia] 규율을 따르라…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-131].dlg
   limit: do 120 znaków
   EN: Obey the rules...!
   PL: Przestrzegaj reguł…
682. [[a1c10p3] Dymek bojowy [10SV-132] — opis] [2페이즈] 스킬 148607 스킬로 합 시작 시 대상에게 정지 버프가 있는 경우
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-132].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148607 스킬로 합 시작 시 대상에게 정지 버프가 있는 경우
   PL: [2. faza] Początek starcia umiejętnością 148607, gdy cel ma wzmocnienie Bezruch
683. [[a1c10p3] Dymek bojowy [10SV-132] — kwestia] 자비에 의탁하는가…
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-132].dlg
   limit: do 120 znaków
   EN: Dost thou place thy trust in mercy?
   PL: Zdajesz się na łaskę…
684. [[a1c10p3] Dymek bojowy [10SV-133] — opis] [2페이즈] 스킬 148608 스킬로 합 시작 시 대상에게 박동 버프가 있는 경우
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-133].desc
   limit: do 120 znaków
   EN: [2페이즈] 스킬 148608 스킬로 합 시작 시 대상에게 박동 버프가 있는 경우
   PL: [2. faza] Początek starcia umiejętnością 148608, gdy cel ma wzmocnienie Puls
685. [[a1c10p3] Dymek bojowy [10SV-133] — kwestia] 거짓된 신의 파편… 죄인은 의무를, 책임을 거두지 말라.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-133].dlg
   limit: do 120 znaków
   EN: Fragment of a false god? Transgressor, lay down not thy duty, nor cast aside thy burden.
   PL: Odłamek fałszywego boga… Grzeszniku, nie porzucaj obowiązku ani odpowiedzialności.
686. [[a1c10p3] Dymek bojowy [10SV-134] — opis] [3페이즈] 페이즈 전환 이후 첫 턴 시작 시의 명령 페이즈
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-134].desc
   limit: do 120 znaków
   EN: [3페이즈] 페이즈 전환 이후 첫 턴 시작 시의 명령 페이즈
   PL: [3. faza] Faza rozkazów na początku pierwszej tury po zmianie fazy
687. [[a1c10p3] Dymek bojowy [10SV-134] — kwestia] 성대한 방식으로 회개해도 모자를 상황에… 이리 뻗대면 곤란하다고.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-134].dlg
   limit: do 210 znaków
   EN: Honestly, even a big show of repentance wouldn't cut it at this point... Keep digging your heels in like that, and you'll only make things harder for yourself.
   PL: W tej sytuacji nie wystarczyłaby nawet pokuta z wielką pompą… a ty się jeszcze stawiasz. Tak nie można.
688. [[a1c10p3] Dymek bojowy [10SV-135] — opis] [3페이즈] 뫼르소에게 처음으로 합에서 패배할 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-135].desc
   limit: do 120 znaków
   EN: [3페이즈] 뫼르소에게 처음으로 합에서 패배할 때
   PL: [3. faza] Pierwsze przegrane starcie z Meursaultem
689. [[a1c10p3] Dymek bojowy [10SV-135] — kwestia] 이거 기물파손죄인 거 알지?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-135].dlg
   limit: do 120 znaków
   EN: You do know this amounts to criminal damage to property, right?
   PL: Wiesz, że to podchodzi pod niszczenie mienia?
690. [[a1c10p3] Dymek bojowy [10SV-136] — opis] [3페이즈] 뫼르소를 처음으로 공격할 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-136].desc
   limit: do 120 znaków
   EN: [3페이즈] 뫼르소를 처음으로 공격할 때
   PL: [3. faza] Pierwszy atak na Meursaulta
691. [[a1c10p3] Dymek bojowy [10SV-136] — kwestia] 신 앞에는 홀로 서야지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-136].dlg
   limit: do 120 znaków
   EN: When you stand before god, you do it alone.
   PL: Przed bogiem staje się samemu.
692. [[a1c10p3] Dymek bojowy [10SV-137_a] — opis] [3페이즈] 스킬 148708 사용하는 턴 시작 시의 명령 페이즈 (10SV-139 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_a].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148708 사용하는 턴 시작 시의 명령 페이즈 (10SV-139 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   PL: [3. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148708 (po pierwszym odtworzeniu 10SV-139 leci już tylko to)
693. [[a1c10p3] Dymek bojowy [10SV-137_a] — kwestia] 신의 앞에서.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_a].dlg
   limit: do 120 znaków
   EN: You're in the presence of god.
   PL: W obliczu boga.
694. [[a1c10p3] Dymek bojowy [10SV-137_b] — opis] [3페이즈] 스킬 148703 합 시작 시
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_b].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148703 합 시작 시
   PL: [3. faza] Początek starcia umiejętności 148703
695. [[a1c10p3] Dymek bojowy [10SV-137_b] — kwestia] 회개해야지?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_b].dlg
   limit: do 120 znaków
   EN: Aren't you going to repent?
   PL: Może byś tak pożałował?
696. [[a1c10p3] Dymek bojowy [10SV-137_c] — opis] [3페이즈] 스킬 148707 공격할 때 (심판의 날)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_c].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148707 공격할 때 (심판의 날)
   PL: [3. faza] Atak umiejętnością 148707 (Dzień Sądu)
697. [[a1c10p3] Dymek bojowy [10SV-137_c] — kwestia] 직시하도록.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-137_c].dlg
   limit: do 120 znaków
   EN: Look straight to what you've done.
   PL: Spójrz prawdzie w oczy.
698. [[a1c10p3] Dymek bojowy [10SV-138] — opis] [3페이즈] 스킬 148707 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-138].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148707 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   PL: [3. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148707 (1 raz na walkę)
699. [[a1c10p3] Dymek bojowy [10SV-138] — kwestia] 영원이 마침내 너희의 절망을 드러내고, 그 죄를 못 박아 새기리라… 라는 거지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-138].dlg
   limit: do 160 znaków
   EN: "At last, eternity shall lay bare thy despair, and nail thy sin into everlasting record..." That's what I'm getting at.
   PL: “Wieczność w końcu obnaży waszą rozpacz i przybije wasz grzech na wieki”… o to chodzi.
700. [[a1c10p3] Dymek bojowy [10SV-139] — opis] [3페이즈] 스킬 148708 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-139].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148708 사용하는 턴 시작 시의 명령 페이즈 (전투당 1회)
   PL: [3. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148708 (1 raz na walkę)
701. [[a1c10p3] Dymek bojowy [10SV-139] — kwestia] 하아… 이제 좀 그만 보고 싶군. 출근할 때마다 너희랑 마주하는 것도 제법 고역이거든.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-139].dlg
   limit: do 180 znaków
   EN: *sigh*... I'm getting pretty tired of dealing with you. Running into your merry band every time I clock in is honestly becoming a real pain.
   PL: Haa… Mam was już dosyć. Wpadać na was za każdym razem, jak przychodzę do roboty, to niezła udręka.
702. [[a1c10p3] Dymek bojowy [10SV-140] — opis] [3페이즈] 스킬 148708 공격할 때 (강제 퇴장)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-140].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148708 공격할 때 (강제 퇴장)
   PL: [3. faza] Atak umiejętnością 148708 (Przymusowe usunięcie)
703. [[a1c10p3] Dymek bojowy [10SV-140] — kwestia] 그래, 모든 것이 끝나겠군.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-140].dlg
   limit: do 120 znaków
   EN: Yeah, this should put an end to it.
   PL: No, to wszystko zakończy.
704. [[a1c10p3] Dymek bojowy [10SV-141] — opis] [3페이즈] 스킬 148709 공격할 때 (강제 퇴장 강화)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-141].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148709 공격할 때 (강제 퇴장 강화)
   PL: [3. faza] Atak umiejętnością 148709 (wzmocnione Przymusowe usunięcie)
705. [[a1c10p3] Dymek bojowy [10SV-141] — kwestia] 가져본 적 없는 이해를 쫓느니, 여기서 멈추고 회개하는 게 낫지 않겠어.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-141].dlg
   limit: do 140 znaków
   EN: Why keep chasing after some understanding you've never known? Wouldn't it be easier to give up and repent?
   PL: Zamiast gonić za zrozumieniem, którego nigdy nie zaznałeś, nie lepiej stanąć tu i się pokajać?
706. [[a1c10p3] Dymek bojowy [10SV-142] — opis] [3페이즈] 승률, 피해량 버튼 눌러서 무작위 수감자들에게 황금빛 못 꽂힐 때 (턴당 1회) [메타적인 기믹]
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-142].desc
   limit: do 120 znaków
   EN: [3페이즈] 승률, 피해량 버튼 눌러서 무작위 수감자들에게 황금빛 못 꽂힐 때 (턴당 1회) [메타적인 기믹]
   PL: [3. faza] Gdy po naciśnięciu przycisku szans na wygraną lub obrażeń w losowych Grzeszników wbiją się złote gwoździe (1 raz na turę) [mechanika meta]
707. [[a1c10p3] Dymek bojowy [10SV-142] — kwestia] 자율적인 판단… 그런 말은 이곳에서 쓰이지 않아.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-142].dlg
   limit: do 120 znaków
   EN: "Independent judgment"... Yeah, we don't use words like that around here.
   PL: Samodzielny osąd… Tutaj nie używa się takich słów.
708. [[a1c10p3] Dymek bojowy [10SV-143_a] — opis] [3페이즈] 스킬 148707 사용하는 턴 시작 시의 명령 페이즈 (10SV-138 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-143_a].desc
   limit: do 120 znaków
   EN: [3페이즈] 스킬 148707 사용하는 턴 시작 시의 명령 페이즈 (10SV-138 처음 보이스 나온 이후에는 계속 이걸로 나옴)
   PL: [3. faza] Faza rozkazów na początku tury, w której użyta jest umiejętność 148707 (po pierwszym odtworzeniu 10SV-138 leci już tylko to)
709. [[a1c10p3] Dymek bojowy [10SV-143_a] — kwestia] 신께서 그리 뜻하셨지.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-143_a].dlg
   limit: do 120 znaków
   EN: God wills it.
   PL: Taka była wola boża.
710. [[a1c10p3] Dymek bojowy [10SV-143_b] — opis] [3페이즈] 황금빛 못 꽂힌 스킬 연결할 경우 (턴당 1회) [메타적인 기믹]
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-143_b].desc
   limit: do 120 znaków
   EN: [3페이즈] 황금빛 못 꽂힌 스킬 연결할 경우 (턴당 1회) [메타적인 기믹]
   PL: [3. faza] Gdy połączy się umiejętność z wbitym złotym gwoździem (1 raz na turę) [mechanika meta]
711. [[a1c10p3] Dymek bojowy [10SV-143_b] — kwestia] 신의 안배… 뭐, 그런 거야.
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-143_b].dlg
   limit: do 120 znaków
   EN: "God works in mysterious ways," ... Just like this.
   PL: Boskie zrządzenie… coś w tym stylu.
712. [[a1c10p3] Dymek bojowy [10SV-144] — opis] [3페이즈] 20초 이상 정보창 보다가 해당 창에 못 꽂힐때 (전투 당 1회) [메타적인 기믹]
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-144].desc
   limit: do 120 znaków
   EN: [3페이즈] 20초 이상 정보창 보다가 해당 창에 못 꽂힐때 (전투 당 1회) [메타적인 기믹]
   PL: [3. faza] Gdy po ponad 20 sekundach oglądania okna informacji w okno to wbije się gwóźdź (1 raz na walkę) [mechanika meta]
713. [[a1c10p3] Dymek bojowy [10SV-144] — kwestia] 이봐. 지금 벌 받는 중인 건 기억하지?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=10SV-144].dlg
   limit: do 120 znaków
   EN: Hey, did you think you could get a time-out from divine retribution?
   PL: Hej. Pamiętasz chyba, że właśnie odbywasz karę?
714. [[a1c10p3] Dymek bojowy [s1003V-416] — opis] [3페이즈] 턴 시작 시 시간을 되돌려서 체력을 전부 회복하는 기능이 더 이상 동작하지 않을 때
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=s1003V-416].desc
   limit: do 120 znaków
   EN: [3페이즈] 턴 시작 시 시간을 되돌려서 체력을 전부 회복하는 기능이 더 이상 동작하지 않을 때
   PL: [3. faza] Gdy cofanie czasu i pełne odzyskiwanie HP na początku tury przestaje już działać
715. [[a1c10p3] Dymek bojowy [s1003V-416] — kwestia] …?
   źródło: BattleSpeechBubbleDlg-a1c10p3.json :: dataList[id=s1003V-416].dlg
   limit: do 120 znaków
   EN: ...?
   PL: …?

## [a1c10p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c10p3
- grupa rozdziału/trybu: `a1c10p3` · plik: `Skills_Abnormality-a1c10p3.json`

716. [Umiejętność wroga [148501] (ulepszenie 1) — nazwa] 죄를 범했군…
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].name
   limit: do 40 znaków
   EN: Thou hast sinned...
   PL: Zgrzeszyłeś…
717. [Umiejętność wroga [148501] (ulepszenie 1) — opis] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +1 (최대 4)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, 합 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +1 for every Candle of Retribution on the field</u></b></mark></color> (max 4)\n- At 10+ [ChargeNoir] Count, Clash Power +1\n[WhenUse] Gain +3 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +1 (maks. 4)</u></b></mark></color>\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 10: siła starcia +1\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +3)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
718. [Umiejętność wroga [148501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Umiejętność wroga [148501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [Umiejętność wroga [148502] (ulepszenie 1) — nazwa] 뉘우쳐라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].name
   limit: do 40 znaków
   EN: Atone.
   PL: Pokutuj
721. [Umiejętność wroga [148502] (ulepszenie 1) — opis] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 5 소모하여 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field</u></b></mark></color> (max 8)\n- At 15+ [ChargeNoir] Count, consume 5 [ChargeNoir] Count to gain Final Power +2\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 15, zużywa 5 pkt, by zyskać: moc końcowa +2\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
722. [Umiejętność wroga [148502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność wroga [148502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność wroga [148502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2
725. [Umiejętność wroga [148502] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Binding]</u></b></mark></color> next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: <color=#ff6000><mark=#ff000040><b><u>[Binding] 1</u></b></mark></color>
726. [Umiejętność wroga [148503] (ulepszenie 1) — nazwa] 단죄
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].name
   limit: do 40 znaków
   EN: Condemnation
   PL: Potępienie
727. [Umiejętność wroga [148503] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수만큼 공격 가중치 증가 (최대 2)</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +50%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 코인 위력 +1\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Gain +(# of Candle of Retribution on the field) Atk Weight (max 2)</u></b></mark></color>\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +50% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +1\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Waga ataku rośnie o liczbę Świeczników Kary na polu walki (maks. 2)</u></b></mark></color>\n[WhenUse]\n- Jeśli <color=#ff6000><mark=#ff000040><b><u>szybkość głównego celu wynosi 1</u></b></mark></color>: obrażenia +50%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 15, zużywa 10 pkt, by zyskać: moc monety +1\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
728. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +1)
729. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +2)
730. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 2 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 2 [Binding]</u></b></mark></color> next turn\n- <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [Binding]</u></b></mark></color> instead to main targets
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada na następną turę: [Binding] 2</u></b></mark></color>\n- Na główny cel <color=#ff6000><mark=#ff000040><b><u>nakłada zamiast tego: [Binding] 4</u></b></mark></color>
732. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 3, efekt 2 — podsumowanie] 다음 턴에 [Binding] 2 부여, 메인 타겟이면 대신 4 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Inflict 2 [Binding] next turn; 4 instead on the main target
   PL: Nakłada na następną turę: [Binding] 2, na główny cel zamiast tego 4
733. [Umiejętność wroga [148503] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking] and +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +3)
734. [Umiejętność wroga [148504] (ulepszenie 1) — nazwa] 죄악감이 그대를 옥죈다
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].name
   limit: do 50 znaków
   EN: Your sinfulness shall constrict you.
   PL: Poczucie Grzechu Cię Zdusi
735. [Umiejętność wroga [148504] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 형벌 촛대 수만큼 공격 가중치 증가 (최대 4)\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -3\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 최종 위력 +1, 코인 위력 +1\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] Gain +(# of Candle of Retribution on the field) Atk Weight (max 4)\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -3\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +1 and Coin Power +1\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[BeforeAttack] Waga ataku rośnie o liczbę Świeczników Kary na polu walki (maks. 4)\n[WhenUse]\n- Jeśli główny cel ma <color=#ff6000><mark=#ff000040><b><u>szybkość 1</u></b></mark></color>: obrażenia +100%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -3\n- Jeśli [ChargeNoir] na sobie ma licznik co najmniej 15: zużywa licznik 10, moc końcowa +1, moc monety +1\n[DefeatDuel] Zyskuje: [Paralysis] 4, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu
736. [Umiejętność wroga [148504] (ulepszenie 1) — tekst klimatyczny] ‘마네킹들은 지저귀고…’
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].flavor
   limit: do 120 znaków
   EN: "Mannequins are singing..."
   PL: ‘Manekiny świergoczą…’
737. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 3 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Binding]</u></b></mark></color> next turn\n- <color=#ff6000><mark=#ff000040><b><u>Inflict 3 [Binding]</u></b></mark></color> instead to main targets
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada na następną turę: [Binding] 1</u></b></mark></color>\n- Na główny cel <color=#ff6000><mark=#ff000040><b><u>nakłada zamiast tego: [Binding] 3</u></b></mark></color>
739. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 1, efekt 2 — podsumowanie] 다음 턴에 [Binding] 1 부여, 메인 타겟이면 대신 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#0].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Inflict 1 [Binding] next turn; 3 instead on the main target
   PL: Nakłada na następną turę: [Binding] 1, na główny cel zamiast tego 3
740. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
741. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[Binding] 1 부여</u></b></mark></color>\n- 메인 타겟이면, 대신 <color=#ff6000><mark=#ff000040><b><u>[Binding] 3 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 738 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 2, efekt 2 — podsumowanie] 다음 턴에 [Binding] 1 부여, 메인 타겟이면 대신 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#1].coindescs[#1].summary
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +2)
747. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [Umiejętność wroga [148504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [BlackStigmata] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackStigmata]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackStigmata] = 죄악감 / Compunction
   EN: [OnSucceedAttack] Inflict 2 [BlackStigmata] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [BlackStigmata] 2
749. [Umiejętność wroga [148505] (ulepszenie 1) — nazwa] 징벌
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].name
   limit: do 40 znaków
   EN: Divine Retribution
   PL: Kara
750. [Umiejętność wroga [148505] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -5\n- 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- If the main target has <color=#ff6000><mark=#ff000040><b><u>1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -5\n- If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n[WhenUse]\n- Jeśli główny cel ma <color=#ff6000><mark=#ff000040><b><u>szybkość 1</u></b></mark></color>: obrażenia +100%\n- Za <color=#ff6000><mark=#ff000040><b><u>każdy Świecznik Kary na polu walki: moc końcowa +2 (maks. 8)</u></b></mark></color>\n- Jeśli na polu walki nie ma Świeczników Kary: siła starcia -5\n- Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 4, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu
751. [Umiejętność wroga [148505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Umiejętność wroga [148505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [Umiejętność wroga [148505] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Umiejętność wroga [148505] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Umiejętność wroga [148505] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Umiejętność wroga [148601] (ulepszenie 1) — nazwa] 속죄의 못
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].name
   limit: do 40 znaków
   EN: Nail of Penance
   PL: Gwóźdź Pokuty
757. [Umiejętność wroga [148601] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SuperCoin], [ConfessionSecondPhase], [WhenUse], [ChargeNoir], [Breath], [DefeatDuel]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli HP Strażnika Więziennego wynosi 50% lub mniej</u></b></mark></color>,\n<color=#ff6000><mark=#ff000040><b><u>pierwsza moneta tej umiejętności zmienia się w: [SuperCoin]</u></b></mark></color>\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +1)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
758. [Umiejętność wroga [148601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MarkingNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MarkingNail] = 못[속죄] / Nail [Penance]
   EN: [OnSucceedAttack] Inflict 1 [MarkingNail]
   PL: [OnSucceedAttack] Nakłada: [MarkingNail] 1
759. [Umiejętność wroga [148601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [Umiejętność wroga [148601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [Umiejętność wroga [148601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [MarkingNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MarkingNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MarkingNail] = 못[속죄] / Nail [Penance]
   EN: [OnSucceedAttack] Inflict 2 [MarkingNail]
   PL: [OnSucceedAttack] Nakłada: [MarkingNail] 2
762. [Umiejętność wroga [148601] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Umiejętność wroga [148602] (ulepszenie 1) — nazwa] 형벌의 못
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].name
   limit: do 40 znaków
   EN: Nail of Punishment
   PL: Gwóźdź Kary
764. [Umiejętność wroga [148602] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SuperCoin], [ConfessionSecondPhase], [WhenUse], [ChargeNoir], [Breath], [DefeatDuel]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli HP Strażnika Więziennego wynosi 50% lub mniej</u></b></mark></color>,\n<color=#ff6000><mark=#ff000040><b><u>pierwsza moneta tej umiejętności zmienia się w: [SuperCoin]</u></b></mark></color>\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu wynosi co najmniej 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
765. [Umiejętność wroga [148602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CeremonialNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CeremonialNail] = 못[형벌] / Nail [Punishment]
   EN: [OnSucceedAttack] Inflict 1 [CeremonialNail]
   PL: [OnSucceedAttack] Nakłada: [CeremonialNail] 1
766. [Umiejętność wroga [148602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
767. [Umiejętność wroga [148602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [Umiejętność wroga [148602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [CeremonialNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CeremonialNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CeremonialNail] = 못[형벌] / Nail [Punishment]
   EN: [OnSucceedAttack] Inflict 2 [CeremonialNail]
   PL: [OnSucceedAttack] Nakłada: [CeremonialNail] 2
769. [Umiejętność wroga [148602] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 740 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Umiejętność wroga [148603] (ulepszenie 1) — nazwa] 심판
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].name
   limit: do 40 znaków
   EN: Judgment
   PL: Sąd
771. [Umiejętność wroga [148603] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionSecondPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] głównego celu wynosi co najmniej 5/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>waga ataku +1/+3</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu
772. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게만 적중함</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>
   EN: This Coin <color=#ff6000><mark=#ff000040><b><u>hits only the main target</u></b></mark></color>
   PL: Ta moneta <color=#ff6000><mark=#ff000040><b><u>trafia tylko główny cel</u></b></mark></color>
776. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 3, efekt 3 — opis] 피해량 +(자신의 잃은 체력 비율)% (최대 100%)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: Deal +(missing HP percentage on self)% damage (max 100%)
   PL: Obrażenia +(procent utraconego HP tej jednostki)% (maks. 100%)
777. [Umiejętność wroga [148603] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[ExecutionNailSecondPhase] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [ExecutionNailSecondPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ExecutionNailSecondPhase] = 망치 못[심판] / Hammernail [Judgment]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [ExecutionNailSecondPhase]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [ExecutionNailSecondPhase] 4</u></b></mark></color>
778. [Umiejętność wroga [148604] (ulepszenie 1) — nazwa] 신 앞에 뉘우쳐라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148604].levelList[level=1].name
   limit: do 40 znaków
   EN: Atone before God.
   PL: Pokutuj przed Bogiem
779. [Umiejętność wroga [148604] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[GoldenFabricWarderSecondPhase]를 보유한 수감자</u></b></mark></color>가 명령 페이즈 시점에 이 스킬이 장착된 슬롯을 메인 타겟하여 공격 시, 해당 스킬의 피해량 +100% (E.G.O 스킬이면, 대신 피해량 +200%)\n[EndBattle] [EncompassingVoiceSecondPhase]가 100 미만이면, 100까지 증가\n- 증가한 수치만큼 간수의 정신력 감소 (최대 45)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148604].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [GoldenFabricWarderSecondPhase], [EndBattle], [EncompassingVoiceSecondPhase]
   znaczenie tagów: [GoldenFabricWarderSecondPhase] = 정지 / Stillness; [EndBattle] = [턴 종료 시] / [Turn End]; [EncompassingVoiceSecondPhase] = 검은 신의 목소리 / Voice of the Obsidian God
   EN: <color=#ff6000><mark=#ff000040><b><u>When the Sinner that has [GoldenFabricWarderSecondPhase]</u></b></mark></color> attacks the Slot equipped with this Skill as its main target in the Chaining Phase, the said Skill used by the Sinner deals +100% damage (for E.G.O Skills, +200% damage)\n[EndBattle] At fewer than 100 [EncompassingVoiceSecondPhase] Stack, gain up to 100 Stack\n- The Warden loses SP equal to Stack gained (max 45)
   PL: <color=#ff6000><mark=#ff000040><b><u>Gdy Grzesznik z efektem [GoldenFabricWarderSecondPhase]</u></b></mark></color> w fazie rozkazów atakuje slot z tą umiejętnością jako główny cel, jego umiejętność zadaje +100% obrażeń (umiejętność E.G.O: zamiast tego +200%)\n[EndBattle] Jeśli [EncompassingVoiceSecondPhase] wynosi mniej niż 100, rośnie do 100\n- Poczytalność Strażnika Więziennego maleje o wartość przyrostu (maks. 45)
780. [Umiejętność wroga [148605] (ulepszenie 1) — nazwa] 속죄하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].name
   limit: do 40 znaków
   EN: Repent.
   PL: Odpokutuj
781. [Umiejętność wroga [148605] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +1, 피해량 +15%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +1, deal +15% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 15)\n- Moc końcowa +1, obrażenia +15%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
782. [Umiejętność wroga [148605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Umiejętność wroga [148605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 724 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
784. [Umiejętność wroga [148605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Umiejętność wroga [148605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
786. [Umiejętność wroga [148605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [MarkingNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [148606] (ulepszenie 1) — nazwa] 형벌받으라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].name
   limit: do 40 znaków
   EN: Receive thy punishment.
   PL: Przyjmij Karę
788. [Umiejętność wroga [148606] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +2, 피해량 +30%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +2, deal +30% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] celu wynosi co najmniej 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 15)\n- Moc końcowa +2, obrażenia +30%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +4)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
789. [Umiejętność wroga [148606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Umiejętność wroga [148606] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 740 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [Umiejętność wroga [148606] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [148606] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
793. [Umiejętność wroga [148606] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [CeremonialNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [Umiejętność wroga [148607] (ulepszenie 1) — nazwa] 심판…! 선고…! 단죄…!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].name
   limit: do 60 znaków
   EN: Judgment... Sentencing... Condemnation!
   PL: Sąd…! Wyrok…! Potępienie…!
795. [Umiejętność wroga [148607] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderSecondPhase]가 있으면,</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- 최종 위력 -5, 합 위력 -5</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceSecondPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceSecondPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionSecondPhase], [WhenUse], [GoldenFabricWarderSecondPhase], [SpreadingVoiceSecondPhase], [ChargeNoir], [DefeatDuel], [Paralysis], [EndSkill], [Vulnerable]
   znaczenie tagów: [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession; [WhenUse] = [사용시] / [On Use]; [GoldenFabricWarderSecondPhase] = 정지 / Stillness; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Final Power -5, Clash Power -5</u></b></mark></color>\n[WhenUse] Consume up to 40 [SpreadingVoiceSecondPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceSecondPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceSecondPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nTa umiejętność nie uruchamia umiejętności obronnej celu\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Moc końcowa -5, siła starcia -5</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceSecondPhase] (maks. 40)\n- Moc końcowa +3, obrażenia +50%\n[WhenUse] Obrażenia +(posiadane [SpreadingVoiceSecondPhase])%. Po ataku zużywa cały efekt [SpreadingVoiceSecondPhase]\n- <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu ten efekt nie działa</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 5, obrażenia -75%, obrażenia tej umiejętności nie przełamują celu\n[EndSkill]\n- Zyskuje na następną turę: [Vulnerable] 2\n- Kończy tę turę
796. [Umiejętność wroga [148607] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상이 보유한 [ConfessionSecondPhase] 효과를 발동시키고\n전부 소모</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [ConfessionSecondPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConfessionSecondPhase] = 고해의 증거 / Proof of Confession
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Activate the effects of [ConfessionSecondPhase] on target, then consume them all</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje efekt [ConfessionSecondPhase] celu\ni zużywa go w całości</u></b></mark></color>
797. [Umiejętność wroga [148607] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게만 적중</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailSecondPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuelAttack], [RestrainingNailSecondPhase]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RestrainingNailSecondPhase] = 망치 못[단죄] / Hammernail [Condemnation]
   EN: On <color=#ff6000><mark=#ff000040><b><u>Clash Lose</u></b></mark></color>, this Coin <color=#ff6000><mark=#ff000040><b><u>hits only the main target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Inflict 9 [RestrainingNailSecondPhase]</u></b></mark></color>
   PL: Po <color=#ff6000><mark=#ff000040><b><u>przegranym starciu</u></b></mark></color> ta moneta <color=#ff6000><mark=#ff000040><b><u>trafia tylko główny cel</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Nakłada: [RestrainingNailSecondPhase] 9</u></b></mark></color>
798. [Umiejętność wroga [148607] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이면, [BlackStigmata] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackStigmata]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackStigmata] = 죄악감 / Compunction
   EN: [OnSucceedAttack] If it is the main target, inflict 3 [BlackStigmata]
   PL: [OnSucceedAttack] Na główny cel nakłada: [BlackStigmata] 3
799. [Umiejętność wroga [148608] (ulepszenie 1) — nazwa] 사형 집행
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148608].levelList[level=1].name
   limit: do 40 znaków
   EN: Death Unto the Condemned
   PL: Wykonanie Wyroku
800. [Umiejętność wroga [148608] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderSecondPhase]을 보유한 수감자</u></b></mark></color>는 속도에 상관없이 <color=#ff6000><mark=#ff000040><b><u>이 스킬과 합을 진행</u></b></mark></color>할 수 있음\n[RestrainingNailSecondPhase]를 보유한 수감자를 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderSecondPhase]이 있으면, 합 위력 -15</u></b></mark></color>\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음\n[EndBattle] [SpreadingVoiceSecondPhase] 전부 소모
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148608].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [GoldenHideWarderSecondPhase], [RestrainingNailSecondPhase], [WhenUse], [DefeatDuel], [Vulnerable], [EndBattle], [SpreadingVoiceSecondPhase]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [GoldenHideWarderSecondPhase] = 박동 / Thumping Pulse; [RestrainingNailSecondPhase] = 망치 못[단죄] / Hammernail [Condemnation]; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [EndBattle] = [턴 종료 시] / [Turn End]; [SpreadingVoiceSecondPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Sinners that have [GoldenHideWarderSecondPhase] can Clash with this Skill</u></b></mark></color> regardless of Speed\nPrioritizes Sinners that have [RestrainingNailSecondPhase]\nDoes not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has [GoldenHideWarderSecondPhase], Clash Power -15</u></b></mark></color>\n[DefeatDuel] Gain 5 [Vulnerable] next turn\n[EndBattle] Consume all [SpreadingVoiceSecondPhase] on self
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Grzesznik z efektem [GoldenHideWarderSecondPhase]</u></b></mark></color> może <color=#ff6000><mark=#ff000040><b><u>wejść w starcie z tą umiejętnością</u></b></mark></color> bez względu na szybkość\nNajpierw wyznacza Grzesznika z efektem [RestrainingNailSecondPhase]\nTa umiejętność nie uruchamia umiejętności obronnej celu\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\n[WhenUse] Jeśli cel ma <color=#ff6000><mark=#ff000040><b><u>efekt [GoldenHideWarderSecondPhase]: siła starcia -15</u></b></mark></color>\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 5\n[EndBattle] Zużywa cały efekt [SpreadingVoiceSecondPhase]
801. [Umiejętność wroga [148608] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148608].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [148608] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상 <color=#ff6000><mark=#ff000040><b><u>최대 체력의 200%만큼 고정 피해</u></b></mark></color>를 입힘
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148608].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 200% of target's max HP</u></b></mark></color>
   PL: [OnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 200% maks. HP celu</u></b></mark></color>
803. [Umiejętność wroga [148609] (ulepszenie 1) — nazwa] 죄를 범했군…
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148609].levelList[level=1].name
   (powtórzenie elementu 716 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Umiejętność wroga [148609] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148609].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +2 [ChargeNoir] Count\n[WhenUse] Gain 1 [Breath] and +2 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zyskuje: [ChargeNoir] (licznik +2)\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +2)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
805. [Umiejętność wroga [148609] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148609].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [Umiejętność wroga [148609] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148609].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Umiejętność wroga [148610] (ulepszenie 1) — nazwa] 뉘우쳐라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148610].levelList[level=1].name
   (powtórzenie elementu 720 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Umiejętność wroga [148610] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 1 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148610].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +2 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zyskuje: [ChargeNoir] (licznik +2)\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +1)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
809. [Umiejętność wroga [148610] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148610].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
810. [Umiejętność wroga [148610] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148610].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 766 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Umiejętność wroga [148701] (ulepszenie 1) — nazwa] 하아… 이제 좀 돌아가 주지?
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148701].levelList[level=1].name
   limit: do 60 znaków
   EN: *sigh* Can you just... get rewound already?
   PL: Ech… może wrócisz już na początek?
812. [Umiejętność wroga [148701] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>대상의 [ConfessionThirdPhase]가 5 이상</u></b></mark></color>이면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148701].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [SuperCoin], [WhenUse], [ChargeNoir], [Breath]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise
   EN: <color=#ff6000><mark=#ff000040><b><u>If target has 5+ [ConfessionThirdPhase], convert the first Coin of this Skill into [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionThirdPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Gain +3 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli [ConfessionThirdPhase] celu wynosi co najmniej 5</u></b></mark></color>,\n<color=#ff6000><mark=#ff000040><b><u>pierwsza moneta tej umiejętności zmienia się w: [SuperCoin]</u></b></mark></color>\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +3)\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +1)
813. [Umiejętność wroga [148701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Umiejętność wroga [148701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Umiejętność wroga [148702] (ulepszenie 1) — nazwa] 퇴근 좀 하자고.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].name
   limit: do 70 znaków
   EN: Come on, let a guy clock out on time for once.
   PL: Daj mi wreszcie wyjść z pracy.
816. [Umiejętność wroga [148702] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>대상의 [ConfessionThirdPhase]가 5 이상</u></b></mark></color>이면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [SuperCoin], [WhenUse], [ChargeNoir], [Breath]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Breath] = 호흡 / Poise
   EN: <color=#ff6000><mark=#ff000040><b><u>If target has 5+ [ConfessionThirdPhase], convert the first Coin of this Skill into [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionThirdPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Gain +5 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli [ConfessionThirdPhase] celu wynosi co najmniej 5</u></b></mark></color>,\n<color=#ff6000><mark=#ff000040><b><u>pierwsza moneta tej umiejętności zmienia się w: [SuperCoin]</u></b></mark></color>\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu wynosi co najmniej 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)
817. [Umiejętność wroga [148702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [GoldenNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GoldenNail] = 못[Console] / Nail [Console]
   EN: [OnSucceedAttack] Inflict 1 [GoldenNail]
   PL: [OnSucceedAttack] Nakłada: [GoldenNail] 1
818. [Umiejętność wroga [148702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Umiejętność wroga [148702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Umiejętność wroga [148702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [GoldenNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [GoldenNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GoldenNail] = 못[Console] / Nail [Console]
   EN: [OnSucceedAttack] Inflict 2 [GoldenNail]
   PL: [OnSucceedAttack] Nakłada: [GoldenNail] 2
821. [Umiejętność wroga [148702] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148702].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] (licznik +2)
822. [Umiejętność wroga [148703] (ulepszenie 1) — nazwa] ‘심판’
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].name
   limit: do 40 znaków
   EN: "Judgment."
   PL: “Sąd”
823. [Umiejętność wroga [148703] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [BeforeAttack], [WhenUse], [ChargeNoir], [DefeatDuel], [Paralysis]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionThirdPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] głównego celu wynosi co najmniej 5/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>waga ataku +1/+3</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 3, obrażenia -75%, obrażenia tej umiejętności nie przełamują celu
824. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게만 적중함</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 775 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
828. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 3, efekt 3 — opis] 피해량 +(자신의 잃은 체력 비율)% (최대 100%)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 776 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [Umiejętność wroga [148703] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[ExecutionNailThirdPhase] 4 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [ExecutionNailThirdPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ExecutionNailThirdPhase] = 못[Breakpoint] / Nail [Breakpoint]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 4 [ExecutionNailThirdPhase]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [ExecutionNailThirdPhase] 4</u></b></mark></color>
830. [Umiejętność wroga [148704] (ulepszenie 1) — nazwa] ‘신 앞에 뉘우쳐라’던가?
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148704].levelList[level=1].name
   limit: do 50 znaków
   EN: "Atone before God"... was it?
   PL: “Pokutuj przed Bogiem”, tak to szło?
831. [Umiejętność wroga [148704] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[GoldenFabricWarderThirdPhase]를 보유한 수감자</u></b></mark></color>가 명령 페이즈 시점에 이 스킬이 장착된 슬롯을 메인 타겟하여 공격 시, 해당 스킬의 피해량 +100% (E.G.O 스킬이면, 대신 피해량 +200%)\n[EndBattle] [EncompassingVoiceThirdPhase]가 100 미만이면, 100까지 증가\n- 증가한 수치만큼 신부의 정신력 감소 (최대 45)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148704].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [GoldenFabricWarderThirdPhase], [EndBattle], [EncompassingVoiceThirdPhase]
   znaczenie tagów: [GoldenFabricWarderThirdPhase] = 정지 / Stillness; [EndBattle] = [턴 종료 시] / [Turn End]; [EncompassingVoiceThirdPhase] = 검은 신의 목소리 / Voice of the Obsidian God
   EN: <color=#ff6000><mark=#ff000040><b><u>When the Sinner that has [GoldenFabricWarderThirdPhase]</u></b></mark></color> attacks the Slot equipped with this Skill as its main target in the Chaining Phase, the said Skill used by the Sinner deals +100% damage (for E.G.O Skills, +200% damage)\n[EndBattle] At fewer than 100 [EncompassingVoiceThirdPhase] Stack, gain up to 100 Stack\n- The Chaplain loses SP equal to Stack gained (max 45)
   PL: <color=#ff6000><mark=#ff000040><b><u>Gdy Grzesznik z efektem [GoldenFabricWarderThirdPhase]</u></b></mark></color> w fazie rozkazów atakuje slot z tą umiejętnością jako główny cel, jego umiejętność zadaje +100% obrażeń (umiejętność E.G.O: zamiast tego +200%)\n[EndBattle] Jeśli [EncompassingVoiceThirdPhase] wynosi mniej niż 100, rośnie do 100\n- Poczytalność Kapelana maleje o wartość przyrostu (maks. 45)
832. [Umiejętność wroga [148705] (ulepszenie 1) — nazwa] ‘속죄하라’
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].name
   limit: do 40 znaków
   EN: "Repent."
   PL: “Odpokutuj”
833. [Umiejętność wroga [148705] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 15 소모\n- 최종 위력 +1, 피해량 +15%\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [SpreadingVoiceThirdPhase], [ChargeNoir]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionThirdPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceThirdPhase]\n- Final Power +1, deal +15% damage\n[WhenUse] Gain +5 [ChargeNoir] Count
   PL: Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu wynosi 9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 15)\n- Moc końcowa +1, obrażenia +15%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +5)
834. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 2
836. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 3
838. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [Umiejętność wroga [148705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Umiejętność wroga [148706] (ulepszenie 1) — nazwa] ‘형벌받으라’
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].name
   limit: do 40 znaków
   EN: "Receive thy punishment."
   PL: “Przyjmij karę”
841. [Umiejętność wroga [148706] (ulepszenie 1) — opis] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 15 소모\n- 최종 위력 +2, 피해량 +30%\n[WhenUse] 자신의 [ChargeNoir] 횟수 6 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [SpreadingVoiceThirdPhase], [ChargeNoir]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionThirdPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceThirdPhase]\n- Final Power +2, deal +30% damage\n[WhenUse] Gain +6 [ChargeNoir] Count
   PL: Jeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] celu wynosi co najmniej 6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3</u></b></mark></color>\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 15)\n- Moc końcowa +2, obrażenia +30%\n[WhenUse] Zyskuje: [ChargeNoir] (licznik +6)
842. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 821 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [GoldenNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 817 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Umiejętność wroga [148706] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148706].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Umiejętność wroga [148707] (ulepszenie 1) — nazwa] 시지프 시스템을 진짜 망가트리려고?
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].name
   limit: do 70 znaków
   EN: Do you seriously mean to break the Sisyphe System?
   PL: Naprawdę chcesz zepsuć System Sisyphe?
849. [Umiejętność wroga [148707] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] 1당, 피해량 +5%</u></b></mark></color> (대상 별로 판정)\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderThirdPhase]가 있으면,\n- 최종 위력 -5, 합 위력 -5</u></b></mark></color>\n- 이 스킬로 타겟된 모든 대상이 <color=#ff6000><mark=#ff000040><b><u>최대 체력 50%만큼 보호막 얻음.</u></b></mark></color> 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceThirdPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceThirdPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 피해량 -90%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].desc
   limit: do 1420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ConfessionThirdPhase], [WhenUse], [GoldenFabricWarderThirdPhase], [SpreadingVoiceThirdPhase], [ChargeNoir], [DefeatDuel], [Paralysis], [EndSkill], [Vulnerable]
   znaczenie tagów: [ConfessionThirdPhase] = 〜 / 〜; [WhenUse] = [사용시] / [On Use]; [GoldenFabricWarderThirdPhase] = 정지 / Stillness; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God; [ChargeNoir] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nDeal +5% damage for every [ConfessionThirdPhase] on target (against each target separately)\n<color=#ff6000><mark=#ff000040><b><u>If the main target has 3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderThirdPhase]:\n- Final Power -5\n- Clash Power -5</u></b></mark></color>\n- All targets of this Skill <color=#ff6000><mark=#ff000040><b><u>gain Shield equal to 50% of their max HP, respectively</u></b></mark></color>; Shield gained from this effect is removed from the Sinner's total Shield at Attack End\n[WhenUse] Consume up to 40 [SpreadingVoiceThirdPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceThirdPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceThirdPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -90% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nTa umiejętność nie uruchamia umiejętności obronnej celu\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\nZa <color=#ff6000><mark=#ff000040><b><u>każdy punkt efektu [ConfessionThirdPhase] celu: obrażenia +5%</u></b></mark></color> (liczone dla każdego celu osobno)\nJeśli <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] głównego celu wynosi co najmniej 3/6/9</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>moc końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [GoldenFabricWarderThirdPhase]:\n- Moc końcowa -5, siła starcia -5</u></b></mark></color>\n- Wszystkie cele tej umiejętności <color=#ff6000><mark=#ff000040><b><u>zyskują Tarczę równą 50% maks. HP.</u></b></mark></color> Po ataku tarcze Grzeszników tracą tyle punktów, ile wynosiła Tarcza zyskana z tego efektu\n[WhenUse] Zużywa: [SpreadingVoiceThirdPhase] (maks. 40)\n- Moc końcowa +3, obrażenia +50%\n[WhenUse] Obrażenia +(posiadane [SpreadingVoiceThirdPhase])%. Po ataku zużywa cały efekt [SpreadingVoiceThirdPhase]\n- <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu ten efekt nie działa</u></b></mark></color>\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik: zużywa cały, moc monety +2\n[DefeatDuel] Zyskuje: [Paralysis] 5, obrażenia -90%, obrażenia tej umiejętności nie przełamują celu\n[EndSkill]\n- Zyskuje na następną turę: [Vulnerable] 2\n- Kończy tę turę
850. [Umiejętność wroga [148707] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[VibrationFocusing]으로 [Switch_Vibration]</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [VibrationFocusing], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationFocusing] = 진동 - 보존 / Tremor - Conservation; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Trigger [Switch_Vibration] into [VibrationFocusing]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationFocusing])</u></b></mark></color>
851. [Umiejętność wroga [148707] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상이 보유한 [ConfessionThirdPhase] 효과를 발동시키고\n전부 소모</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [ConfessionThirdPhase]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConfessionThirdPhase] = 〜 / 〜
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Activate the effects of [ConfessionThirdPhase] on target, then consume them all</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Wywołuje efekt [ConfessionThirdPhase] celu\ni zużywa go w całości</u></b></mark></color>
852. [Umiejętność wroga [148707] (ulepszenie 1) — moneta 5, efekt 1 — opis] <color=#ff6000><mark=#ff000040><b><u>합에서 패배</u></b></mark></color>했으면, 이 코인은 <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게만 적중</u></b></mark></color>함\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] [RestrainingNailThirdPhase] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuelAttack], [RestrainingNailThirdPhase]
   znaczenie tagów: [DefeatDuelAttack] = [합 패배 후 적중] / [Hit after Clash Lose]; [RestrainingNailThirdPhase] = 못[Exception] / Nail [Exception]
   EN: On <color=#ff6000><mark=#ff000040><b><u>Clash Lose</u></b></mark></color>, this Coin <color=#ff6000><mark=#ff000040><b><u>hits only the main target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Inflict 9 [RestrainingNailThirdPhase]</u></b></mark></color>
   PL: Po <color=#ff6000><mark=#ff000040><b><u>przegranym starciu</u></b></mark></color> ta moneta <color=#ff6000><mark=#ff000040><b><u>trafia tylko główny cel</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- [DefeatDuelAttack] Nakłada: [RestrainingNailThirdPhase] 9</u></b></mark></color>
853. [Umiejętność wroga [148707] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Umiejętność wroga [148708] (ulepszenie 1) — nazwa] 강제 퇴장
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148708].levelList[level=1].name
   limit: do 40 znaków
   EN: Systemwide Ban
   PL: Przymusowe Usunięcie
855. [Umiejętność wroga [148708] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]을 보유한 수감자</u></b></mark></color>는 속도에 상관없이 <color=#ff6000><mark=#ff000040><b><u>이 스킬과 합을 진행</u></b></mark></color>할 수 있음\n[RestrainingNailThirdPhase]을 보유한 수감자를 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]이 있으면, 합 위력 -15</u></b></mark></color>\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음\n[EndBattle] [SpreadingVoiceThirdPhase] 전부 소모
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148708].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [GoldenHideWarderThirdPhase], [RestrainingNailThirdPhase], [WhenUse], [DefeatDuel], [Vulnerable], [EndBattle], [SpreadingVoiceThirdPhase]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [GoldenHideWarderThirdPhase] = 박동 / Thumping Pulse; [RestrainingNailThirdPhase] = 못[Exception] / Nail [Exception]; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [EndBattle] = [턴 종료 시] / [Turn End]; [SpreadingVoiceThirdPhase] = 검은 신의 권능 / Divinity of the Obsidian God
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Sinners that have [GoldenHideWarderThirdPhase] can Clash with this Skill</u></b></mark></color> regardless of Speed\nPrioritizes Sinners that have [RestrainingNailThirdPhase]\nDoes not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has [GoldenHideWarderThirdPhase], Clash Power -15</u></b></mark></color>\n[DefeatDuel] Gain 5 [Vulnerable] next turn\n[EndBattle] Consume all [SpreadingVoiceThirdPhase] on self
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Grzesznik z efektem [GoldenHideWarderThirdPhase]</u></b></mark></color> może <color=#ff6000><mark=#ff000040><b><u>wejść w starcie z tą umiejętnością</u></b></mark></color> bez względu na szybkość\nNajpierw wyznacza Grzesznika z efektem [RestrainingNailThirdPhase]\nTa umiejętność nie uruchamia umiejętności obronnej celu\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\n[WhenUse] Jeśli cel ma <color=#ff6000><mark=#ff000040><b><u>efekt [GoldenHideWarderThirdPhase]: siła starcia -15</u></b></mark></color>\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 5\n[EndBattle] Zużywa cały efekt [SpreadingVoiceThirdPhase]
856. [Umiejętność wroga [148708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ExtractCoin]
   znaczenie tagów: [ExtractCoin] = 적출 코인 / Excision Coin
   EN: [ExtractCoin]
   PL: [ExtractCoin]
857. [Umiejętność wroga [148708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상 <color=#ff6000><mark=#ff000040><b><u>최대 체력의 200%만큼 고정 피해</u></b></mark></color>를 입힘
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 802 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [Umiejętność wroga [148709] (ulepszenie 1) — nazwa] Shift + Delete
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].name
   limit: do 40 znaków
   EN: Shift + Delete
   PL: Shift + Delete
859. [Umiejętność wroga [148709] (ulepszenie 1) — opis] 대상의 수비 스킬을 발동시키지 않음\n뫼르소 이외의 수감자를 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>뫼르소와 합 진행 시,</u></b></mark></color> 합 위력 -20\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[DefeatDuel] 이번 턴과 다음 턴에 [Vulnerable] 10 얻음\n[EndSkill] 신부가 합에서 패배했으면, <color=#ff6000><mark=#ff000040><b><u>신부가 현재 보유한 보호막이 50%만큼 감소</u></b></mark></color> (최소 0)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [Vulnerable], [EndSkill]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Does not trigger the target's Defense Skill\nPrioritizes Sinners other than Meursault\n<color=#ff6000><mark=#ff000040><b><u>In a Clash against Meursault</u></b></mark></color>, Clash Power -20\nCannot be Staggered before using this Skill\n[DefeatDuel] Gain 10 [Vulnerable] this turn and next turn\n[EndSkill] If the Chaplain lost the Clash, <color=#ff6000><mark=#ff000040><b><u>the Chaplain loses 50% of its current Shield</u></b></mark></color> (min 0)
   PL: Ta umiejętność nie uruchamia umiejętności obronnej celu\nNajpierw wyznacza Grzeszników innych niż Meursault\n<color=#ff6000><mark=#ff000040><b><u>W starciu z Meursaultem</u></b></mark></color> siła starcia -20\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\n[DefeatDuel] Zyskuje w tej i następnej turze: [Vulnerable] 10\n[EndSkill] Jeśli Kapelan przegrał starcie, <color=#ff6000><mark=#ff000040><b><u>jego obecna Tarcza maleje o 50%</u></b></mark></color> (min. 0)
860. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 856 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>현재 체력 50%만큼 고정 피해</u></b></mark></color>를 입힘\n(최소 0)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 50% of target's current HP</u></b></mark></color> (min 0)
   PL: [OnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 50% obecnego HP celu</u></b></mark></color>\n(min. 0)
862. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 856 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>현재 체력 50%만큼 고정 피해</u></b></mark></color>를 입힘\n(최소 0)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 861 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 3, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 856 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [Umiejętność wroga [148709] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>최대 체력 200%만큼 고정 피해</u></b></mark></color>를 입힘
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Deal fixed damage equal to 200% of target's max HP</u></b></mark></color>
   PL: [OnSucceedAttack] Zadaje <color=#ff6000><mark=#ff000040><b><u>stałe obrażenia równe 200% maks. HP celu</u></b></mark></color>
866. [Umiejętność wroga [152201] (ulepszenie 1) — nazwa] 재단 못 준비
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152201].levelList[level=1].name
   limit: do 40 znaków
   EN: Readying the Sartorial Nails
   PL: Przygotowanie Gwoździ Krawieckich
867. [Umiejętność wroga [152201] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeKhaki] 횟수 3 증가\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeKhaki], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +3 [ChargeKhaki] Count\n[WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [ChargeKhaki] (licznik +3)\n[WhenUse] Zyskuje: [Breath] (licznik +2)
868. [Umiejętność wroga [152201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
869. [Umiejętność wroga [152201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
870. [Umiejętność wroga [152202] (ulepszenie 1) — nazwa] 패턴과 설계
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].name
   limit: do 40 znaków
   EN: Patterns and Designs
   PL: Wykroje i Projekty
871. [Umiejętność wroga [152202] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeKhaki] 횟수 3 증가\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeKhaki], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 [ChargeKhaki] Count\n[WhenUse] Gain +2 [Breath] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zyskuje: [ChargeKhaki] (licznik +3)\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
872. [Umiejętność wroga [152202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [Umiejętność wroga [152202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 809 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Umiejętność wroga [152202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
875. [Umiejętność wroga [152202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
876. [Umiejętność wroga [152203] (ulepszenie 1) — nazwa] 시점 고정
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].name
   limit: do 40 znaków
   EN: Fixed Viewpoint
   PL: Stały Punkt Widzenia
877. [Umiejętność wroga [152203] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeKhaki] 횟수를 전부 소모하여, 소모한 횟수 3당 피해량 +25% (최대 50%)\n[WhenUse] 자신의 [ChargeKhaki] 횟수 3 증가\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeKhaki], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume all [ChargeKhaki] Count on self to deal +25% damage for every 3 [ChargeKhaki] Count consumed (max 50%)\n[WhenUse] Gain +3 [ChargeKhaki] Count\n[WhenUse] Gain +2 [Breath] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zużywa cały licznik efektu [ChargeKhaki]: za każde 3 zużyte obrażenia +25% (maks. 50%)\n[WhenUse] Zyskuje: [ChargeKhaki] (licznik +3)\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
878. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 이번 턴과 다음 턴에 [PenetrateResistDown] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [PenetrateResistDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [PenetrateResistDown] = 관통 내성 약화 / Pierce Resist Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [PenetrateResistDown] this turn and next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada w tej i następnej turze: [PenetrateResistDown] 1
880. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
881. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 809 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
885. [Umiejętność wroga [152203] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량의 (<color=#ff6000><mark color=#ff000040><b><u>대상의 부정적인 효과 종류 갯수</color></mark></b></u> x 15)%만큼 관통 피해 (최대 45%)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal Pierce damage equal to (<color=#ff6000><mark color=#ff000040><b><u>types of negative effects on target</color></mark></b></u> x 15)% of this Coin's final damage (max 45%)
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Przebicia równe (<color=#ff6000><mark color=#ff000040><b><u>liczba rodzajów negatywnych efektów celu</color></mark></b></u> x 15)% końcowych obrażeń tej monety (maks. 45%)
886. [Umiejętność wroga [152204] (ulepszenie 1) — nazwa] 관점대로
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152204].levelList[level=1].name
   limit: do 40 znaków
   EN: Within Perspective
   PL: Zgodnie z Perspektywą
887. [Umiejętność wroga [152204] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeKhaki] 횟수 2당 최종 위력 +1 (최대 5)\n[OnSucceedEvade] <color=#ff6000><mark color=#ff000040><b><u>자신의 최대 체력의 2%만큼 회복</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152204].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [ChargeKhaki], [OnSucceedEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [WhenUse] Final Power +1 for every 2 [ChargeKhaki] Count on self (max 5)\n[OnSucceedEvade] <color=#ff6000><mark color=#ff000040><b><u>Heal 2% HP</color></mark></b></u>
   PL: [WhenUse] Za każde 2 pkt licznika efektu [ChargeKhaki] na sobie: moc końcowa +1 (maks. 5)\n[OnSucceedEvade] <color=#ff6000><mark color=#ff000040><b><u>Odzyskuje HP równe 2% maks. HP</color></mark></b></u>
888. [Umiejętność wroga [152205] (ulepszenie 1) — nazwa] 포착
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152205].levelList[level=1].name
   limit: do 40 znaków
   EN: Focusing
   PL: Uchwycenie
889. [Umiejętność wroga [152205] (ulepszenie 1) — opis] [CantIdentify]\n[CantDuel] [CantChangeTarget]\n아군 우선 지정\n수비 스킬을 발동시키지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152205].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantIdentify]\n[CantDuel] [CantChangeTarget]\nPrioritizes allies\nThis Skill does not trigger Defense Skills
   PL: [CantIdentify]\n[CantDuel] [CantChangeTarget]\nNajpierw wyznacza sojuszników\nNie uruchamia umiejętności obronnych
890. [Umiejętność wroga [152205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면,
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target is an ally,
   PL: [OnSucceedAttack] Jeśli cel jest sojusznikiem:
891. [Umiejętność wroga [152205] (ulepszenie 1) — moneta 1, efekt 2 — opis] - 대상 처치
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: - Kill target
   PL: - Zabija cel
892. [Umiejętność wroga [152205] (ulepszenie 1) — moneta 1, efekt 3 — opis] - <color=#ff6000><mark color=#ff000040><b><u>[JeanneDesign] 1 얻음</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [JeanneDesign]
   znaczenie tagów: [JeanneDesign] = 못 박힘 / Nailed
   EN: - <color=#ff6000><mark color=#ff000040><b><u>Gain 1 [JeanneDesign]</color></mark></b></u>
   PL: - <color=#ff6000><mark color=#ff000040><b><u>Zyskuje: [JeanneDesign] 1</color></mark></b></u>
893. [Umiejętność wroga [152301] (ulepszenie 1) — nazwa] 첫번째 스텝
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152301].levelList[level=1].name
   limit: do 40 znaków
   EN: First Step
   PL: Pierwszy Krok
894. [Umiejętność wroga [152301] (ulepszenie 1) — opis] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 1</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152301].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [BeforeUse], [WinDuel]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 1</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] Jeśli umiejętność Meursaulta wyznaczona do starcia to nie <color=#ff6000><mark color=#ff000040><b><u>Umiejętność 1</color></mark></b></u>, ta umiejętność zmienia się w ‘Trzeba trzymać się wykroju.’\n[WinDuel] Kończy tę umiejętność i używa na celu ‘Pamiętam Nasze Rozmowy w Kawiarni’
895. [Umiejętność wroga [152302] (ulepszenie 1) — nazwa] 두번째 걸음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152302].levelList[level=1].name
   limit: do 40 znaków
   EN: Second Pace
   PL: Drugie Stąpnięcie
896. [Umiejętność wroga [152302] (ulepszenie 1) — opis] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 2</color></mark></b></u>가 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152302].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [BeforeUse], [WinDuel]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 2</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] Jeśli umiejętność Meursaulta wyznaczona do starcia to nie <color=#ff6000><mark color=#ff000040><b><u>Umiejętność 2</color></mark></b></u>, ta umiejętność zmienia się w ‘Trzeba trzymać się wykroju.’\n[WinDuel] Kończy tę umiejętność i używa na celu ‘Pamiętam Nasze Rozmowy w Kawiarni’
897. [Umiejętność wroga [152303] (ulepszenie 1) — nazwa] 세번째 단계
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152303].levelList[level=1].name
   limit: do 40 znaków
   EN: Third Movement
   PL: Trzeci Etap
898. [Umiejętność wroga [152303] (ulepszenie 1) — opis] [BeforeUse] 합을 지정한 뫼르소의 스킬이 <color=#ff6000><mark color=#ff000040><b><u>스킬 3 또는 E.G.O 스킬</color></mark></b></u>이 아닐 경우, ‘패턴대로 해야지.’로 변경됨\n[WinDuel] 이 스킬을 종료하고 대상에게 ‘우리 같이 카페에서 이야기 나누던 때들이 생각나’ 사용함
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152303].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [BeforeUse], [WinDuel]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [BeforeUse] When Clashing using Meursault's Skills that are not <color=#ff6000><mark color=#ff000040><b><u>Skill 3 or E.G.O Skills</color></mark></b></u>, change this Skill to "You've got to keep to the pattern"\n[WinDuel] End this Skill and use "Those times when we chatted together at the café" on the target
   PL: [BeforeUse] Jeśli umiejętność Meursaulta wyznaczona do starcia to nie <color=#ff6000><mark color=#ff000040><b><u>Umiejętność 3 ani umiejętność E.G.O</color></mark></b></u>, ta umiejętność zmienia się w ‘Trzeba trzymać się wykroju.’\n[WinDuel] Kończy tę umiejętność i używa na celu ‘Pamiętam Nasze Rozmowy w Kawiarni’
899. [Umiejętność wroga [152304] (ulepszenie 1) — nazwa] 패턴대로 해야지.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152304].levelList[level=1].name
   limit: do 50 znaków
   EN: You've got to keep to the pattern.
   PL: Trzeba trzymać się wykroju.
900. [Umiejętność wroga [152304] (ulepszenie 1) — opis] 이 스킬은 항상 크리티컬로 발동됨\n[StartDuel] 대상의 <color=#ff6000><mark color=#ff000040><b><u>코인 뒷면 확률 100%로 고정</color></mark></b></u>\n- 빼기 코인일 경우, 앞면으로 고정
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152304].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [StartDuel]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]
   EN: This Skill always hits Critically\n[StartDuel] Target has <color=#ff6000><mark color=#ff000040><b><u>100% chance to flip Tails</color></mark></b></u>\n- Target's Minus Coins have 100% chance to flip Heads
   PL: Ta umiejętność zawsze trafia krytycznie\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Monety celu na pewno (100%) wypadają reszką</color></mark></b></u>\n- Monety ujemne na pewno wypadają orłem
901. [Umiejętność wroga [152304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [JeannePathos] 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [JeannePathos]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [JeannePathos] = 파토스 - 데지르 데트르(désir d'être) / Pathos - Désir d'être
   EN: [OnSucceedAttack] Gain 3 [JeannePathos]
   PL: [OnSucceedAttack] Zyskuje: [JeannePathos] 3
902. [Umiejętność wroga [152304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [JeannePathos] 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 901 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
903. [Umiejętność wroga [152305] (ulepszenie 1) — nazwa] 우리 같이 카페에서 이야기 나누던 때들이 생각나
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152305].levelList[level=1].name
   limit: do 70 znaków
   EN: Those times when we chatted together at the café
   PL: Pamiętam Nasze Rozmowy w Kawiarni
904. [Umiejętność wroga [152305] (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 공격이 적중하지 않음\n[WhenUse] 자신과 대상의 [JeannePathos]와 [JeanneLogos]를 각각 5씩 올림
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152305].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [JeannePathos], [JeanneLogos]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [JeannePathos] = 파토스 - 데지르 데트르(désir d'être) / Pathos - Désir d'être; [JeanneLogos] = 로고스 - 망끄 데트르(manque d'être) / Logos - Manque d'être
   EN: [CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- Its attack does not hit\n[WhenUse] Both this unit and the target gain 5 [JeannePathos] and 5 [JeanneLogos]
   PL: [CantDuel]\nDziałają efekty:\n- Nie uruchamia umiejętności obronnych\n- Atak nie trafia\n[WhenUse] Podnosi [JeannePathos] i [JeanneLogos] o 5 sobie i celowi
905. [Umiejętność wroga [152306] (ulepszenie 1) — nazwa] 작은 다툼들도 있었지.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152306].levelList[level=1].name
   limit: do 50 znaków
   EN: We had our little quarrels, yes.
   PL: Zdarzały się nam drobne sprzeczki.
906. [Umiejętność wroga [152306] (ulepszenie 1) — opis] [OnSucceedEvade] 자신과 대상의 [JeannePathos]와 [JeanneLogos]를 각각 4씩 올림
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [JeannePathos], [JeanneLogos]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [JeannePathos] = 파토스 - 데지르 데트르(désir d'être) / Pathos - Désir d'être; [JeanneLogos] = 로고스 - 망끄 데트르(manque d'être) / Logos - Manque d'être
   EN: [OnSucceedEvade] Both this unit and the target gain 4 [JeannePathos] and 4 [JeanneLogos]
   PL: [OnSucceedEvade] Podnosi [JeannePathos] i [JeanneLogos] o 4 sobie i celowi
907. [Umiejętność wroga [152401] (ulepszenie 1) — nazwa] 권한: 재구축
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152401].levelList[level=1].name
   limit: do 40 znaków
   EN: Rights: Rebuild
   PL: Uprawnienia: Przebudowa
908. [Umiejętność wroga [152401] (ulepszenie 1) — opis] [CantChangeTarget]\n대상의 수비 스킬 발동하지 않음\n메인 타겟으로 뫼르소를 지정함\n[StartDuel] 자신의 코인 앞면 확률 100% 고정
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152401].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [StartDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [CantChangeTarget]\nThis Skill does not trigger the target's Defense Skill\nMainly targets Meursault\n[StartDuel] This unit has 100% chance to flip Heads
   PL: [CantChangeTarget]\nNie uruchamia umiejętności obronnej celu\nGłównym celem jest Meursault\n[StartDuel] Własne monety na pewno (100%) wypadają orłem
909. [Umiejętność wroga [152401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Umiejętność wroga [152401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 타겟 사망
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target dies
   PL: [OnSucceedAttack] Cel ginie
911. [Umiejętność wroga [152402] (ulepszenie 1) — nazwa] 권한: 차단
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].name
   limit: do 40 znaków
   EN: Rights: Ban
   PL: Uprawnienia: Blokada
912. [Umiejętność wroga [152402] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>[EndSkill] 다음 턴에 [JeanneCheat] 1 부여</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [EndSkill], [JeanneCheat]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [JeanneCheat] = 데제스푸아르(désespoir) / Désespoir
   EN: <color=#ff6000><mark color=#ff000040><b><u>[EndSkill] Inflict 1 [JeanneCheat] next turn</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>[EndSkill] Nakłada na następną turę: [JeanneCheat] 1</color></mark></b></u>
913. [Umiejętność wroga [152402] (ulepszenie 1) — tekst klimatyczny] 뫼르. 네가 원한다면, 더 이상 그 사슬로 몸을 감지 않아도 괜찮아. 판단하고, 말해도 괜찮아. 누구의 눈치도 보지 않고, 누구의 생각도 의식하지 않고, 너답게 말이야.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].flavor
   limit: do 340 znaków
   EN: Meur. If you want, you don't have to keep binding yourself in those chains anymore. You're allowed to judge for yourself. You should be allowed to speak. No more worrying about anyone's gaze, no more letting anyone else's thoughts weigh on you... Just <i>be</i> yourself.
   PL: Meur. Jeśli chcesz, nie musisz już owijać się tym łańcuchem. Wolno ci osądzać i mówić. Nie oglądając się na niczyje miny, nie przejmując się niczyimi myślami, po swojemu.
914. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 1, efekt 2 — opis] 파괴되지 않은 코인일 경우, 피해량 +20%
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If the Coin is not Cracked, deal +20% damage
   PL: Jeśli moneta nie została zniszczona: obrażenia +20%
916. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vulnerable] 1
917. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 2, efekt 2 — opis] 파괴되지 않은 코인일 경우, 피해량 +20%
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 915 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Umiejętność wroga [152402] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152402].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
920. [Umiejętność wroga [152403] (ulepszenie 1) — nazwa] 이 무대에서만큼은 모든게 정해져 있어.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152403].levelList[level=1].name
   limit: do 70 znaków
   EN: At least on this stage, everything's set and fixed.
   PL: Przynajmniej na tej scenie wszystko jest ustalone.
921. [Umiejętność wroga [152403] (ulepszenie 1) — opis] [BeforeUse] 합을 지정한 대상이 <color=#ff6000><mark color=#ff000040><b><u>뫼르소가 아니거나 이 스킬로 일방 공격할 경우,</color></mark></b></u> ‘의도된 패턴대로 하지 않았잖아.’로 변경됨\n[DefeatDuel] 뫼르소의 [JeanneLogos]가 10 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152403].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [BeforeUse], [DefeatDuel], [JeanneLogos]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [JeanneLogos] = 로고스 - 망끄 데트르(manque d'être) / Logos - Manque d'être
   EN: [BeforeUse] When Clashing against targets <color=#ff6000><mark color=#ff000040><b><u>that are not Meursault, or if this Skill is used as an Unopposed Attack,</color></mark></b></u> change this Skill to "You went off-pattern."\n[DefeatDuel] Meursault gains 10 [JeanneLogos]
   PL: [BeforeUse] Jeśli cel wyznaczony do starcia <color=#ff6000><mark color=#ff000040><b><u>to nie Meursault lub ta umiejętność atakuje jednostronnie,</color></mark></b></u> zmienia się w ‘Nie trzymasz się zamierzonego wykroju.’\n[DefeatDuel] [JeanneLogos] Meursaulta rośnie o 10
922. [Umiejętność wroga [152404] (ulepszenie 1) — nazwa] 의도된 패턴대로 하지 않았잖아.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152404].levelList[level=1].name
   limit: do 40 znaków
   EN: You went off-pattern.
   PL: Nie trzymasz się zamierzonego wykroju.
923. [Umiejętność wroga [152404] (ulepszenie 1) — opis] 이 스킬은 항상 크리티컬로 발동됨\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>대상의 코인 뒷면 확률 100%로 고정</color></mark></b></u>\n- 빼기 코인일 경우, 앞면으로 고정\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>최대 체력의 50%만큼 회복함</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152404].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [StartDuel], [EndSkill]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: This Skill always hits Critically\n[StartDuel] Target has <color=#ff6000><mark color=#ff000040><b><u>100% chance to flip Tails</color></mark></b></u>\n- Target's Minus Coins have 100% chance to flip Heads\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Heal 50% HP</color></mark></b></u>
   PL: Ta umiejętność zawsze trafia krytycznie\n[StartDuel] <color=#ff6000><mark color=#ff000040><b><u>Monety celu na pewno (100%) wypadają reszką</color></mark></b></u>\n- Monety ujemne na pewno wypadają orłem\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Odzyskuje HP równe 50% maks. HP</color></mark></b></u>
924. [Umiejętność wroga [152404] (ulepszenie 1) — tekst klimatyczny] 뫼르, 기믹은 잘 수행해야지.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152404].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Meur, you need to execute the gimmick right.
   PL: Meur, mechanikę walki trzeba wykonać porządnie.
925. [Umiejętność wroga [152404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Umiejętność wroga [152404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Umiejętność wroga [152405] (ulepszenie 1) — nazwa] 여기까지 설계야.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152405].levelList[level=1].name
   limit: do 50 znaków
   EN: The designing was up to this point.
   PL: Do tego miejsca sięga projekt.
928. [Umiejętność wroga [152405] (ulepszenie 1) — opis] [WhenUse] 자신의 특수 [Charge] 횟수 2당 최종 위력 +1 (최대 5)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Final Power +1 for every 2 Unique [Charge] Count on self (max 5)
   PL: [WhenUse] Za każde 2 pkt licznika specjalnego efektu [Charge] na sobie: moc końcowa +1 (maks. 5)
929. [Umiejętność wroga [152406] (ulepszenie 1) — nazwa] 권한: 시선
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].name
   limit: do 40 znaków
   EN: Rights: Gaze
   PL: Uprawnienia: Spojrzenie
930. [Umiejętność wroga [152406] (ulepszenie 1) — opis] [WhenUse] 자신의 특수 [Charge] (위력 + 횟수) 합 4당 최종 위력 +1 (최대 3)\n[WhenUse] 모든 대상의 부정적인 효과 종류 합 2개당 피해량 +10% (최대 50%, 대상마다 중복되는 효과는 별개로 취급)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] 다음 턴에 [JeanneCheat] 1 부여</color></mark></b></u>\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Charge], [WinDuel], [JeanneCheat], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [WinDuel] = [합 승리시] / [Clash Win]; [JeanneCheat] = 데제스푸아르(désespoir) / Désespoir; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 4 Unique [Charge] (Potency + Count) on self (max 3)\n[WhenUse] Deal +10% damage for every 2 types of negative effects on all targets (max 50%; overlapping effects between units are counted separately)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] Inflict 1 [JeanneCheat] next turn</color></mark></b></u>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 4 pkt sumy (mocy i licznika) specjalnego efektu [Charge] na sobie: moc końcowa +1 (maks. 3)\n[WhenUse] Obrażenia +10% za każde 2 rodzaje negatywnych efektów na wszystkich celach łącznie (maks. 50%; powtórki na różnych celach liczone osobno)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] Nakłada na następną turę: [JeanneCheat] 1</color></mark></b></u>\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
931. [Umiejętność wroga [152406] (ulepszenie 1) — tekst klimatyczny] 너는 네 어머니가 느꼈던 그 불안을 누구보다 잘 알고 있었을 거야.\n하지만 뫼르, 누군가와 같은 공간에 있는 것만으로도 시선은 느껴질 수밖에 없어. 같은 공간에 존재하는 한, 너는 네 어머니에게 바라보아지고, 바라볼 수밖에 없었겠지.\n\n그 죄책감 때문일까?\n너는 자꾸만 네 어머니에게 일어난 일을 자신의 탓으로 미루고 있는 것 같아.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].flavor
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You must've understood the anxiety your mother felt better than anyone. But, Meur... simply sharing the same space with someone means becoming aware of their gaze. As long as you were there together, you must've had to bear your mother's gaze. You could hardly help but gaze her in return.\n\nIs that why you feel guilty?\nIt seems to me you're still trying to make what happened to your mother into something that was your fault.
   PL: Ten niepokój, który czuła twoja matka, znałeś pewnie lepiej niż ktokolwiek.\nAle, Meur, wystarczy być z kimś w jednym miejscu, żeby czuć na sobie spojrzenie. Dopóki dzieliliście tę samą przestrzeń, musiałeś być widziany przez matkę i nie mogłeś na nią nie patrzeć.\n\nCzy to przez to poczucie winy?\nMam wrażenie, że wciąż bierzesz na siebie to, co spotkało twoją matkę.
932. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 1, efekt 2 — opis] 파괴되지 않은 코인일 경우, 피해량 +50%
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If the Coin is not Cracked, deal +50% damage
   PL: Jeśli moneta nie została zniszczona: obrażenia +50%
934. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [AttackDmgDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 2
935. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 2, efekt 2 — opis] 파괴되지 않은 코인일 경우, 피해량 +50%
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 933 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [Umiejętność wroga [152406] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 2
938. [Umiejętność wroga [152501] (ulepszenie 1) — nazwa] 백화점 설계도
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152501].levelList[level=1].name
   limit: do 40 znaków
   EN: Department Store Blueprint
   PL: Plan Domu Towarowego
939. [Umiejętność wroga [152501] (ulepszenie 1) — opis] [WhenUse] 스킬로 받는 피해량 -90% (턴당 1회)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Take -90% damage from Skills (once per turn)
   PL: [WhenUse] Obrażenia otrzymywane od umiejętności -90% (1 raz na turę)
940. [Umiejętność wroga [152501] (ulepszenie 1) — tekst klimatyczny] 이것은 백화점 설계도가 아니다.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152501].levelList[level=1].flavor
   limit: do 120 znaków
   EN: This is not a department store blueprint.
   PL: To nie jest plan domu towarowego.
941. [Umiejętność wroga [152601] (ulepszenie 1) — nazwa] 패턴: 욕망하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152601].levelList[level=1].name
   limit: do 40 znaków
   EN: Pattern: "Desire."
   PL: Wykrój: “Pożądaj.”
942. [Umiejętność wroga [152601] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수가 최대가 아닐 때, 자신의 체력을 최대 체력의 5% 소모하여, [ChargeRouge] 횟수 10 얻음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152601].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] At fewer than max [ChargeRouge] Count, consume 5% HP to gain 10 [ChargeRouge] Count
   PL: [WhenUse] Jeśli [ChargeRouge] na sobie nie ma maks. licznika, zużywa 5% maks. HP, zyskuje: [ChargeRouge] (licznik +10)
943. [Umiejętność wroga [152601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Umiejętność wroga [152602] (ulepszenie 1) — nazwa] 패턴: 걸쳐라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152602].levelList[level=1].name
   limit: do 40 znaków
   EN: Pattern: "Don."
   PL: Wykrój: “Załóż.”
945. [Umiejętność wroga [152602] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수가 최대가 아닐 때, 자신의 체력을 최대 체력의 5% 소모하여, [ChargeRouge] 횟수 10 얻음\n[WhenUse] 자신의 [ChargeRouge] 횟수 5 소모하여, 최종 위력 +2
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152602].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] At fewer than max [ChargeRouge] Count, consume 5% HP to gain 10 [ChargeRouge] Count\n[WhenUse] Consume 5 [ChargeRouge] Count to gain Final Power +2
   PL: [WhenUse] Jeśli [ChargeRouge] na sobie nie ma maks. licznika, zużywa 5% maks. HP, zyskuje: [ChargeRouge] (licznik +10)\n[WhenUse] Zużywa: [ChargeRouge] (licznik 5): moc końcowa +2
946. [Umiejętność wroga [152602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [Umiejętność wroga [152602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
948. [Umiejętność wroga [152603] (ulepszenie 1) — nazwa] 패턴: 섭취하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152603].levelList[level=1].name
   limit: do 40 znaków
   EN: Pattern: "Consume."
   PL: Wykrój: “Spożyj.”
949. [Umiejętność wroga [152603] (ulepszenie 1) — opis] [WhenUse] 자신의 잃은 체력 2%당 피해량 +3% (최대 60%)\n[WhenUse] 자신의 [ChargeRouge] 횟수를 전부 소모하여, 소모한 횟수 2당 최종 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152603].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] Deal +3% damage for every 2% missing HP on self (max 60%)\n[WhenUse] Consume all [ChargeRouge] Count on self to gain Final Power +1 for every 2 [ChargeRouge] Count consumed (max 3)
   PL: [WhenUse] Obrażenia +3% za każde 2% utraconego HP (maks. 60%)\n[WhenUse] Zużywa cały licznik efektu [ChargeRouge]: za każde 2 zużyte moc końcowa +1 (maks. 3)
950. [Umiejętność wroga [152603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [ScarletTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Inflict 1 [ScarletTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [ScarletTakeDamageUp] 1
951. [Umiejętność wroga [152603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 잃은 체력 비율)% 만큼 색욕 피해
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Lust damage equal to (missing HP on self)% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Żądzy równe (procent utraconego HP)% końcowych obrażeń tej monety
952. [Umiejętność wroga [152604] (ulepszenie 1) — nazwa] 패턴: 긁어모아라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152604].levelList[level=1].name
   limit: do 50 znaków
   EN: Pattern: "Scrape and gather."
   PL: Wykrój: “Zgarnij.”
953. [Umiejętność wroga [152604] (ulepszenie 1) — opis] [WhenUse] 자신의 최대 체력의 25%만큼 회복\n- 자신의 [ChargeRouge]이 2 이상이면, 대신 50%만큼 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] Heal 25% HP\n- At 2+ [ChargeRouge], heal 50% HP instead
   PL: [WhenUse] Odzyskuje HP równe 25% maks. HP\n- Jeśli [ChargeRouge] na sobie wynosi co najmniej 2: zamiast tego 50%
954. [Umiejętność wroga [152701] (ulepszenie 1) — nazwa] 재단: 보존하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152701].levelList[level=1].name
   limit: do 40 znaków
   EN: Tailoring: "Conserve."
   PL: Krój: “Zachowaj.”
955. [Umiejętność wroga [152701] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n- 대상에게 [Vibration]이 있으면, 추가로 5 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152701].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain +5 [ChargeNoir] Count\n- If target has [Vibration], gain +5 additional [ChargeNoir] Count
   PL: [WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n- Jeśli cel ma efekt [Vibration]: dodatkowo +5
956. [Umiejętność wroga [152701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Umiejętność wroga [152702] (ulepszenie 1) — nazwa] 재단: 묵시하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152702].levelList[level=1].name
   limit: do 50 znaków
   EN: Tailoring: "Witness in silence."
   PL: Krój: “Świadcz w milczeniu.”
958. [Umiejętność wroga [152702] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n- 대상에게 [Vibration]이 있으면, 추가로 5 증가\n[WhenUse] 자신의 [ChargeNoir] 횟수 2당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoir] 횟수가 10 이상이면, 코인 적중시마다 [Vibration] 위력 5 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152702].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoir], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoir] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain 5 [ChargeNoir] Count\n- If target has [Vibration], gain 5 additional [ChargeNoir] Count\n[WhenUse] Final Power +1 for every 2 [ChargeNoir] Count on self (max 2)\n[WhenUse] At 10+ [ChargeNoir] Count, inflict 5 [Vibration] Potency on Coin Hit
   PL: [WhenUse] Zyskuje: [ChargeNoir] (licznik +5)\n- Jeśli cel ma efekt [Vibration]: dodatkowo +5\n[WhenUse] Za każde 2 pkt licznika efektu [ChargeNoir] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChargeNoir] na sobie ma licznik co najmniej 10, każde trafienie monetą nakłada: [Vibration] (moc 5)
959. [Umiejętność wroga [152702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
960. [Umiejętność wroga [152702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
961. [Umiejętność wroga [152703] (ulepszenie 1) — nazwa] 재단: 고정하라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152703].levelList[level=1].name
   limit: do 50 znaków
   EN: Tailoring: "Let all be pinned."
   PL: Krój: “Przypnij.”
962. [Umiejętność wroga [152703] (ulepszenie 1) — opis] 자신의 [ChargeNoir]당 피해량 +4% (최대 20%)\n[WhenUse] 자신의 [ChargeNoir] 횟수를 전부 소모하여, 소모한 횟수 2당 최종 위력 +1 (최대 3)\n- 소모한 값이 10 이상이면, 코인 적중시마다 [Vibration] 위력 5 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152703].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir], [WhenUse], [Vibration]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: Deal +4% damage for every [ChargeNoir] on self (max 20%)\n[WhenUse] Consume all [ChargeNoir] Count on self to gain Final Power +1 for every 2 [ChargeNoir] Count consumed (max 3)\n- If this unit consumed 10+ [ChargeNoir] Count, inflict 5 [Vibration] Potency on Coin Hit
   PL: Obrażenia +4% za każdy punkt efektu [ChargeNoir] na sobie (maks. 20%)\n[WhenUse] Zużywa cały licznik efektu [ChargeNoir]: za każde 2 zużyte moc końcowa +1 (maks. 3)\n- Po zużyciu co najmniej 10 każde trafienie monetą nakłada: [Vibration] (moc 5)
963. [Umiejętność wroga [152703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Umiejętność wroga [152703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Vibration] 위력)% 만큼 나태 피해
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Deal Sloth damage equal to ([Vibration] Potency on target)% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Lenistwa równe (moc [Vibration] celu)% końcowych obrażeń tej monety
965. [Umiejętność wroga [152704] (ulepszenie 1) — nazwa] 재단: 못박히라
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152704].levelList[level=1].name
   limit: do 50 znaków
   EN: Tailoring: "Cometh the nail."
   PL: Krój: “Przybądź, gwoździu.”
966. [Umiejętność wroga [152704] (ulepszenie 1) — opis] [StartBattle] 이번 턴과 다음 턴 동안 보호막을 자신의 최대 체력의 25%만큼 얻음 (최소 1)\n- 자신의 [ChargeNoir]이 2 이상이면, 대신 40% 얻음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152704].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [ChargeNoir]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoir] = 보존 / Preservation
   EN: [StartBattle] This turn and next turn, gain Shield equal to 25% of this unit's max HP (min 1)\n- At 2+ [ChargeNoir], gain Shield equal to 40% of this unit's max HP instead
   PL: [StartBattle] Zyskuje na tę i następną turę Tarczę równą 25% maks. HP (min. 1)\n- Jeśli [ChargeNoir] na sobie wynosi co najmniej 2: zamiast tego 40%
967. [Umiejętność wroga [151701] (ulepszenie 1) — nazwa] 주 멕스퓔스(je m'expulse)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].name
   limit: do 40 znaków
   EN: Je m'expulse
   PL: Je M'expulse
968. [Umiejętność wroga [151701] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Laceration]이 6 이상이면, 코인 위력 +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 메인 타겟에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [Laceration], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If the main target has 6+ [Laceration], Coin Power +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If the main target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Laceration] głównego celu wynosi co najmniej 6: moc monety +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] Jeśli główny cel nie ma efektu [Laceration],</u></b></mark></color> wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
969. [Umiejętność wroga [151701] (ulepszenie 1) — tekst klimatyczny] 배출하고.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Excrete.
   PL: Wydalam.
970. [Umiejętność wroga [151701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Umiejętność wroga [151701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 1
972. [Umiejętność wroga [151702] (ulepszenie 1) — nazwa] 주 므 크라슈(je me crache)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151702].levelList[level=1].name
   limit: do 40 znaków
   EN: Je me crache
   PL: Je Me Crache
973. [Umiejętność wroga [151702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 기본 위력 +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>자신의 [ChargeRouge] 위력 2당, 가중치 +1</u></b></mark></color> (최대 2)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151702].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [Laceration], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] If target has 6+ [Laceration], Base Power +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gain +1 Atk Weight for every 2 [ChargeRouge] Potency on self</u></b></mark></color> (max 2)
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc bazowa +2\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każde 2 pkt mocy [ChargeRouge] na sobie: waga ataku +1</u></b></mark></color> (maks. 2)
974. [Umiejętność wroga [151702] (ulepszenie 1) — tekst klimatyczny] 뱉어내고.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151702].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Vomit.
   PL: Wypluwam.
975. [Umiejętność wroga [151702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Umiejętność wroga [151702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNail] 3 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 3 [BoneNail]
   PL: [OnSucceedAttack] Nakłada: [BoneNail] 3
977. [Umiejętność wroga [151703] (ulepszenie 1) — nazwa] 주 마브젝트(je m'abjecte)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].name
   limit: do 40 znaków
   EN: Je m'abjecte
   PL: Je M'abjecte
978. [Umiejętność wroga [151703] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>자신의 [ChargeRouge] 위력 2당, 가중치 +1</u></b></mark></color> (최대 2)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [Laceration], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gain +1 Atk Weight for every 2 [ChargeRouge] Potency on self</u></b></mark></color> (max 2)
   PL: [WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc monety +1 (maks. 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każde 2 pkt mocy [ChargeRouge] na sobie: waga ataku +1</u></b></mark></color> (maks. 2)
979. [Umiejętność wroga [151703] (ulepszenie 1) — tekst klimatyczny] 내던진다.
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].flavor
   limit: do 120 znaków
   EN: And cast it to the world.
   PL: Odrzucam.
980. [Umiejętność wroga [151703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
981. [Umiejętność wroga [151703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 2 [BoneNail]
   PL: [OnSucceedAttack] Nakłada: [BoneNail] 2
982. [Umiejętność wroga [151703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Umiejętność wroga [151703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [BoneNail]가 3 이상이면, 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] If target has 3+ [BoneNail], inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Jeśli [BoneNail] celu wynosi co najmniej 3, nakłada na następną turę: [Vulnerable] 2
984. [Umiejętność wroga [151704] (ulepszenie 1) — nazwa] 라 퓔시옹(la pulsion)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].name
   limit: do 40 znaków
   EN: La Pulsion
   PL: La Pulsion
985. [Umiejętność wroga [151704] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n르루주 고위 스태프를 타겟으로 지정\n\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 최대 10 소모하고 가중치 +2
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRouge]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTargets Le Rouge Senior Staff\n\n[WhenUse] At 10+ [ChargeRouge] Count, consume up to 10 [ChargeRouge] Count and gain +2 Atk Weight
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nCelem jest Starszy personel Le Rouge\n\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik (maks. 10): waga ataku +2
986. [Umiejętność wroga [151704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndCoin] 대상의 [ChargeRouge] 횟수 10 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [ChargeRouge]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [ChargeRouge] = 맥동 / Pulsation
   EN: [EndCoin] Apply +10 [ChargeRouge] Count
   PL: [EndCoin] Nakłada na cel: [ChargeRouge] (licznik +10)
987. [Umiejętność wroga [151704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndCoin] 대상의 현재 체력을 50% 감소시키고, <color=#ff6000><mark=#ff000040><b><u>[AttackUp] 5 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [EndCoin], [AttackUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [EndCoin] Reduce target's current HP by 50%; <color=#ff6000><mark=#ff000040><b><u>then, apply 5 [AttackUp]</u></b></mark></color>
   PL: [EndCoin] Zmniejsza obecne HP celu o 50% i <color=#ff6000><mark=#ff000040><b><u>nakłada: [AttackUp] 5</u></b></mark></color>
988. [Umiejętność wroga [151704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [EndCoin] <color=#ff6000><mark=#ff000040><b><u>[BuffetRouge] 3 부여</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [EndCoin], [BuffetRouge]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]
   EN: [EndCoin] <color=#ff6000><mark=#ff000040><b><u>Apply 3 [BuffetRouge]</u></b></mark></color>
   PL: [EndCoin] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [BuffetRouge] 3</u></b></mark></color>
989. [Umiejętność wroga [151705] (ulepszenie 1) — nazwa] 르 망카에트르(le manque-à-être)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].name
   limit: do 40 znaków
   EN: Le Manque-à-être
   PL: Le Manque-à-être
990. [Umiejętność wroga [151705] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]
991. [Umiejętność wroga [151705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndCoin] 대상의 흐트러짐 상태 해제
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Recover target from Stagger
   PL: [EndCoin] Cel wychodzi z przełamania
992. [Umiejętność wroga [151705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndCoin] 스킬 최종 위력만큼 대상의 체력 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Heal HP on target equal to this Skill's Final Power
   PL: [EndCoin] Cel odzyskuje HP równe końcowej mocy umiejętności
993. [Umiejętność wroga [151705] (ulepszenie 1) — moneta 1, efekt 3 — opis] [EndCoin] [BuffetRouge] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [BuffetRouge]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]
   EN: [EndCoin] Apply 1 [BuffetRouge]
   PL: [EndCoin] Nakłada: [BuffetRouge] 1
994. [Umiejętność wroga [151706] (ulepszenie 1) — nazwa] 라 주이상스(la jouissance)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].name
   limit: do 40 znaków
   EN: La Jouissance
   PL: La Jouissance
995. [Umiejętność wroga [151706] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>전장의 르루주 고위 스태프 1명당, 정신력 15 회복, 합 위력 +2</u></b></mark></color>\n[WhenUse] 르루주 고위 스태프가 <color=#ff6000><mark=#ff000040><b><u>모두 사망한 상태</u></b></mark></color>이면, 합 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음.</u></b></mark></color> 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [DefeatDuel], [BuffetDream], [EndSkill], [BuffetScruple], [BuffetResolve]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [EndSkill] = [공격 종료시] / [Attack End]; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [BuffetResolve] = 결단 / Decision
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Heal 15 SP and gain Clash Power +2 for every Le Rouge Senior Staff</u></b></mark></color> on the field\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>all Le Rouge Senior Staff are defeated</u></b></mark></color>, Clash Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każdą jednostkę Starszy personel Le Rouge na polu walki: odzyskuje 15 pkt Poczytalności, siła starcia +2</u></b></mark></color>\n[WhenUse] Jeśli <color=#ff6000><mark=#ff000040><b><u>cały Starszy personel Le Rouge nie żyje</u></b></mark></color>, siła starcia -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [BuffetDream] 1.</u></b></mark></color> Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zmienia [BuffetScruple] głównego celu w [BuffetResolve]
996. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 2
1001. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Umiejętność wroga [151706] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 3회 발동. 대상의 [Laceration] 횟수 3 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target 3 times. Target loses 3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (3 razy). [Laceration] celu: licznik -3
1004. [Umiejętność wroga [151707] (ulepszenie 1) — nazwa] 라 드망드(la demande)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151707].levelList[level=1].name
   limit: do 40 znaków
   EN: La Demande
   PL: La Demande
1005. [Umiejętność wroga [151707] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 메인 타겟의 [BoneNail] 모두 제거\n[WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[EndSkill] 메인 타겟의 [BuffetScruple] 제거
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151707].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [WhenUse], [BoneNail], [Laceration], [EndSkill], [BuffetScruple]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [BoneNail] = 라브젝트(l'abject) / L'Abject; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie
   EN: [CantDuel]\n[CantChangeTarget]\nThis Skill does not trigger Defense Skills\n[WhenUse] Remove all [BoneNail] on the main target\n[WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[EndSkill] Remove [BuffetScruple] on the main target
   PL: [CantDuel]\n[CantChangeTarget]\nTa umiejętność nie uruchamia umiejętności obronnych\n[WhenUse] Usuwa cały efekt [BoneNail] głównego celu\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc monety +1 (maks. 2)\n[EndSkill] Usuwa [BuffetScruple] głównego celu
1006. [Umiejętność wroga [151707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Umiejętność wroga [151707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Umiejętność wroga [151707] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151707].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
1009. [Umiejętność wroga [151708] (ulepszenie 1) — nazwa] 르 농뒤페르(le Nom-du-Père)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].name
   limit: do 40 znaków
   EN: Le Nom-du-Père
   PL: Le Nom-du-Père
1010. [Umiejętność wroga [151708] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[BuffetRouge]가 있으면</u></b></mark></color>, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 가중치 -2\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple] 제거
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [BuffetRouge], [SuperCoin], [WhenUse], [Laceration], [BuffetScruple], [DefeatDuel], [EndSkill]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetRouge] = 폭주[르 데지르] / Uncontrollable Rampage [Le Désir]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [BuffetRouge]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple], lose 2 Atk Weight</u></b></mark></color>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove [BuffetScruple] on the main target
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli ma efekt [BuffetRouge]</u></b></mark></color>, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc monety +1 (maks. 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [BuffetScruple]</u></b></mark></color>, waga ataku -2\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Usuwa [BuffetScruple] głównego celu
1011. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 981 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [BoneNail]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [BoneNail]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [BoneNail] 1
1014. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1017. [Umiejętność wroga [151708] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Umiejętność wroga [151709] (ulepszenie 1) — nazwa] 라 카스트라시옹(la castration)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].name
   limit: do 40 znaków
   EN: La Castration
   PL: La Castration
1019. [Umiejętność wroga [151709] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream]이 5 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 코인 위력 -3\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량 -95%, 이 스킬 피해로 대상이 흐트러지지 않고 <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [BuffetDream], [SuperCoin], [BuffetScruple], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed\nCannot be Staggered before using this Skill\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If this unit has fewer than 5 [BuffetDream], convert all Coins on this Skill to [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple]</u></b></mark></color>, Coin Power -3\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 3)\n[DefeatDuel] Deal -95% damage, damage dealt by this Skill cannot Stagger the target, <color=#ff6000><mark=#ff000040><b><u>and gain 1 [BuffetDream]</u></b></mark></color>
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nNie można przełamać tej jednostki, dopóki nie użyje tej umiejętności\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli [BuffetDream] wynosi mniej niż 5, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [BuffetScruple]</u></b></mark></color>, moc monety -3\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc końcowa +1 (maks. 3)\n[DefeatDuel] Obrażenia -95%, obrażenia tej umiejętności nie przełamują celu i <color=#ff6000><mark=#ff000040><b><u>zyskuje: [BuffetDream] 1</u></b></mark></color>
1020. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
1026. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Umiejętność wroga [151709] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 2회 발동. 대상의 [Laceration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Laceration] on target 2 times. Target loses 2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Laceration] celu (2 razy). [Laceration] celu: licznik -2
1028. [Umiejętność wroga [151710] (ulepszenie 1) — nazwa] 르 트레튀네르(le trait unaire)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].name
   limit: do 40 znaków
   EN: Le Trait Unaire
   PL: Le Trait Unaire
1029. [Umiejętność wroga [151710] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 모든 적이 보유한 <color=#ff6000><mark=#ff000040><b><u>[BoneNail]의 합 5당, 가중치 +1</u></b></mark></color> (최대 3)\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DuelCounter], [WhenUse], [Laceration], [BoneNail], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BoneNail] = 라브젝트(l'abject) / L'Abject; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gain +1 Atk Weight for every 5 total sum of [BoneNail] on all enemies</u></b></mark></color> (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DuelCounter]\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Za każde 5 pkt sumy efektu <color=#ff6000><mark=#ff000040><b><u>[BoneNail] na wszystkich wrogach: waga ataku +1</u></b></mark></color> (maks. 3)\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
1030. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1031. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 3, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>모든 적의 [BoneNail] 소모</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [BoneNail]
   znaczenie tagów: [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: <color=#ff6000><mark=#ff000040><b><u>Consume [BoneNail] on all enemies</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Zużywa cały efekt [BoneNail] wszystkich wrogów</u></b></mark></color>
1036. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량 (소모한 [BoneNail] 수치x 5)%만큼 대상에게 색욕 피해
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Deal Lust damage equal to ([BoneNail] Stack consumed x 5)% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje celowi obrażenia od Żądzy równe (zużyty efekt [BoneNail] x 5)% końcowych obrażeń tej monety
1037. [Umiejętność wroga [151710] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 소모한 [BoneNail] 4당, [Laceration] 1 횟수 증가 (최대 3)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count for every 4 [BoneNail] consumed (max 3)
   PL: [OnSucceedAttack] Za każde 4 pkt zużytego efektu [BoneNail]: [Laceration] (licznik +1) (maks. 3)
1038. [Umiejętność wroga [151711] (ulepszenie 1) — nazwa] 데가제(Dégagé)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].name
   limit: do 40 znaków
   EN: Dégagé
   PL: Dégagé
1039. [Umiejętność wroga [151711] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [Laceration], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] Jeśli cel nie ma efektu [Laceration],</u></b></mark></color> wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
1040. [Umiejętność wroga [151711] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNail]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 1 [BoneNail]
   PL: [OnSucceedAttack] Nakłada: [BoneNail] 1
1041. [Umiejętność wroga [151711] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
1042. [Umiejętność wroga [151711] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [BoneNail]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BoneNail] = 라브젝트(l'abject) / L'Abject
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [BoneNail]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [BoneNail] 2
1043. [Umiejętność wroga [151712] (ulepszenie 1) — nazwa] 르 푸앵 드 카피통(le point de capiton)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].name
   limit: do 50 znaków
   EN: Le Point de Capiton
   PL: Le Point de Capiton
1044. [Umiejętność wroga [151712] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [Laceration], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] Jeśli cel nie ma efektu [Laceration],</u></b></mark></color> wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu
1045. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1040 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1040 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [151712] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [BoneNail] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1051. [Umiejętność wroga [151713] (ulepszenie 1) — nazwa] 라 주이상스(la jouissance)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].name
   (powtórzenie elementu 994 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Umiejętność wroga [151713] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 자신의 정신력 20 감소, 코인 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>. 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [BuffetScruple], [DefeatDuel], [BuffetDream], [EndSkill], [BuffetResolve]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BuffetScruple] = 뿌이와의 경험 / Shared with Pwie; [DefeatDuel] = [합 패배] / [Clash Lose]; [BuffetDream] = 뿌이의 기억 / Pwie's Memories; [EndSkill] = [공격 종료시] / [Attack End]; [BuffetResolve] = 결단 / Decision
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>the main target has [BuffetScruple]</u></b></mark></color>, lose 20 SP and Coin Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [BuffetScruple]</u></b></mark></color>, Poczytalność tej jednostki -20, moc monety -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [BuffetDream] 1</u></b></mark></color>. Obrażenia -80%, obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zmienia [BuffetScruple] głównego celu w [BuffetResolve]
1053. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1055. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1057. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Umiejętność wroga [151713] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 3회 발동. 대상의 [Laceration] 횟수 3 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Umiejętność wroga [151714] (ulepszenie 1) — nazwa] 라 메타포르 파테르넬(la métaphore paternelle)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151714].levelList[level=1].name
   limit: do 50 znaków
   EN: La Métaphore Paternelle
   PL: La Métaphore Paternelle
1062. [Umiejętność wroga [151714] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n이 스킬은 가장 마지막 순서에 사용\n[EndSkill] 자신의 최대 체력의 25% 만큼 체력 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151714].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nThis Skill is used at the very end of the turn\n[EndSkill] Heal 25% HP
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTa umiejętność jest używana jako ostatnia\n[EndSkill] Odzyskuje HP równe 25% maks. HP
1063. [Umiejętność wroga [151714] (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndCoin] '붉은 신의 뜯긴 살점'을 다음 턴에 '르루주 고위 스태프'로 부활 시킴
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151714].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Revive "Ripped Flesh of the Crimson God" as "Le Rouge Senior Staff" next turn
   PL: [EndCoin] Wskrzesza w następnej turze: ‘Wyrwane Ciało Szkarłatnego Boga’ jako ‘Starszy personel Le Rouge’
1064. [Umiejętność wroga [151801] (ulepszenie 1) — nazwa] 거두어… 주세요…
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151801].levelList[level=1].name
   limit: do 40 znaków
   EN: Take Us In...
   PL: Przyj… mij… nas…
1065. [Umiejętność wroga [151801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [BuffetRevival] 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BuffetRevival]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BuffetRevival] = 붉은 신의 목소리 / Voice of the Crimson God
   EN: [OnSucceedAttack] Lose 1 [BuffetRevival]
   PL: [OnSucceedAttack] [BuffetRevival] tej jednostki -1
1066. [Umiejętność wroga [151801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1008 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1067. [Umiejętność wroga [151802] (ulepszenie 1) — nazwa] 붉은… 목소리여…
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151802].levelList[level=1].name
   limit: do 40 znaków
   EN: Oh... Our Crimson Voice...
   PL: O… szkarłatny… głosie…
1068. [Umiejętność wroga [151802] (ulepszenie 1) — opis] 보호막이 있는 동안 피격 시 대상의 [Laceration] 횟수 1 증가\n[StartBattle] 최대 체력의 25%만큼 보호막을 얻음\n[EndBattle] 보호막이 있으면, 자신의 [BuffetRevival] 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151802].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [StartBattle], [EndBattle], [BuffetRevival]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [BuffetRevival] = 붉은 신의 목소리 / Voice of the Crimson God
   EN: Inflict +1 [Laceration] Count against the attacker when hit as long as this unit has remaining shield\n[StartBattle] Gain Shield equal to 25% of this unit's max HP\n[EndBattle] If this unit has Shield, lose 1 [BuffetRevival]
   PL: Dopóki ma Tarczę, po przyjęciu ciosu cel zyskuje: [Laceration] (licznik +1)\n[StartBattle] Zyskuje Tarczę równą 25% maks. HP\n[EndBattle] Jeśli ma Tarczę: [BuffetRevival] tej jednostki -1
1069. [Umiejętność wroga [152101] (ulepszenie 1) — nazwa] 이 낫으로 답하나이다!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152101].levelList[level=1].name
   limit: do 60 znaków
   EN: With sickles mine I answer your calling!
   PL: Tym sierpem odpowiadam!
1070. [Umiejętność wroga [152101] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수 6 증가\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 5 소모하여 기본 위력 +2
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152101].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [WhenUse] Gain +6 [ChargeRouge] Count\n[WhenUse] At 10+ [ChargeRouge] Count, consume 5 [ChargeRouge] Count to gain Base Power +2
   PL: [WhenUse] Zyskuje: [ChargeRouge] (licznik +6)\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik 5: moc bazowa +2
1071. [Umiejętność wroga [152101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRouge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRouge] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +2 [ChargeRouge] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRouge] (licznik +2)
1072. [Umiejętność wroga [152101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [Umiejętność wroga [152102] (ulepszenie 1) — nazwa] 이 살을 받으소서!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].name
   limit: do 40 znaków
   EN: Accept my offering of flesh!
   PL: Przyjmij to ciało!
1074. [Umiejętność wroga [152102] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수 4 증가\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain +4 [ChargeRouge] Count\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1
   PL: [WhenUse] Zyskuje: [ChargeRouge] (licznik +4)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik 10: moc monety +1
1075. [Umiejętność wroga [152102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1076. [Umiejętność wroga [152102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1077. [Umiejętność wroga [152102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1078. [Umiejętność wroga [152102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1079. [Umiejętność wroga [152103] (ulepszenie 1) — nazwa] 품에 안아 바치나이다!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].name
   limit: do 40 znaków
   EN: An offering from my embrace!
   PL: Składam ofiarę z objęć!
1080. [Umiejętność wroga [152103] (ulepszenie 1) — opis] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SuperCoin], [WhenUse], [Laceration], [ChargeRouge], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] If this unit has less than 50% HP, convert all Coins on this Skill to [SuperCoin]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] Jeśli własne HP jest poniżej 50% maks. HP, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik 10: moc monety +1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
1081. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1082. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1084. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
1086. [Umiejętność wroga [152103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1087. [Umiejętność wroga [152104] (ulepszenie 1) — nazwa] 남김없이 먹어치우겠나이다!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].name
   limit: do 40 znaków
   EN: We shall devour it all!
   PL: Pożremy wszystko do cna!
1088. [Umiejętność wroga [152104] (ulepszenie 1) — opis] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1\n[WinDuel] 자신의 [ChargeRouge] 횟수 10 증가\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SuperCoin], [WhenUse], [Laceration], [ChargeRouge], [WinDuel], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] If this unit has less than 50% HP, convert all Coins on this Skill to [SuperCoin]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1\n[WinDuel] Gain +10 [ChargeRouge] Count\n[DefeatDuel] Deal -80% damage; damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] Jeśli własne HP jest poniżej 50% maks. HP, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik 10: moc monety +1\n[WinDuel] Zyskuje: [ChargeRouge] (licznik +10)\n[DefeatDuel] Obrażenia maleją o 80%, a obrażenia tej umiejętności nie przełamują celu
1089. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1090. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeRouge] 횟수를 최대 5 소모하고, 최종 피해의 (소모한 수치 x 3)%만큼 참격 피해 (최대 15%)\n- 최대 체력의 (소모한 수치)%만큼 체력 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [ChargeRouge]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ChargeRouge] = 맥동 / Pulsation
   EN: [UnBrokenCoinOnSucceedAttack] Consume up to 5 [ChargeRouge] Count to deal Slash damage equal to ([ChargeRouge] Count consumed x 3)% of this Coin's final damage (max 15%)\n- Heal ([ChargeRouge] Count consumed)% HP
   PL: [UnBrokenCoinOnSucceedAttack] Zużywa: [ChargeRouge] (licznik maks. 5), obrażenia od Cięcia równe (zużyta wartość x 3)% końcowych obrażeń (maks. 15%)\n- Odzyskuje (zużyta wartość)% maks. HP
1091. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1092. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeRouge] 횟수를 최대 5 소모하고, 최종 피해의 (소모한 수치 x 3)%만큼 참격 피해 (최대 15%)\n- 최대 체력의 (소모한 수치)%만큼 체력 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1090 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1094. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [ChargeRouge] 횟수를 최대 5 소모하고, 최종 피해의 (소모한 수치 x 3)%만큼 참격 피해 (최대 15%)\n- 최대 체력의 (소모한 수치)%만큼 체력 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 1090 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1095. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 4, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 971 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1096. [Umiejętność wroga [152104] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 1025 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1097. [Umiejętność wroga [152105] (ulepszenie 1) — nazwa] 아직 눕지 않나이다!
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152105].levelList[level=1].name
   limit: do 50 znaków
   EN: We shan't yet be laid to rest!
   PL: Jeszcze nie legniemy!
1098. [Umiejętność wroga [152105] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [ChargeRouge] 횟수 5당, 최종 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152105].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [ChargeRouge], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[WhenUse] Final Power +1 for every 5 [ChargeRouge] Count on self (max 3)\n[WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [DuelCounter]\n[WhenUse] Za każde 5 pkt licznika efektu [ChargeRouge] na sobie: moc końcowa +1 (maks. 3)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
1099. [Umiejętność wroga [152105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 3 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRouge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRouge] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +3 [ChargeRouge] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRouge] (licznik +3)
1100. [Umiejętność wroga [152105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1071 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [Umiejętność wroga [152105] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1102. [Umiejętność wroga [152106] (ulepszenie 1) — nazwa] 목소리를 향한 예배
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152106].levelList[level=1].name
   limit: do 50 znaków
   EN: Supplication Toward the Voice
   PL: Modlitwa ku Głosowi
1103. [Umiejętność wroga [152106] (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n붉은 신을 타겟으로 지정\n\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용할 수 없음\n- 공격이 적중하지 않음\n\n[EndCoin] 대상의 정신력 20 회복
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152106].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [EndCoin]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [CantDuel]\n[CantChangeTarget]\nTargets The Crimson God\n\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Its attack does not hit\n\n[EndCoin] Target heals 20 SP
   PL: [CantDuel]\n[CantChangeTarget]\nCelem jest Szkarłatny Bóg\n\nDziałają efekty:\n- Nie uruchamia umiejętności obronnych\n- Nie można użyć ponownie przez efekty zewnętrzne\n- Atak nie trafia\n\n[EndCoin] Cel odzyskuje 20 pkt Poczytalności
