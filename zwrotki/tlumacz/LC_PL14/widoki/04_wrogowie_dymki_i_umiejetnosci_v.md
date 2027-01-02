# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część v) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [tkt-re] Umiejętności wrogów / Anomalii — Skills_Abnormality-tkt-re
- grupa rozdziału/trybu: `tkt-re` · plik: `Skills_Abnormality-tkt-re.json`

1. [Umiejętność wroga [122801] (ulepszenie 1) — nazwa] 겁을 먹었나?
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122801].levelList[level=1].name
   limit: do 40 znaków
   EN: Are You Afraid?
   PL: Boisz się?
2. [Umiejętność wroga [122801] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 합 위력 +1\n[DefeatDuel] 자신의 체력이 75% 미만이면, [LimitedTime]을 40 소모하여, [Protection] 1 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122801].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [DefeatDuel], [LimitedTime], [Protection]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [DefeatDuel] = [합 패배] / [Clash Lose]; [LimitedTime] = 빼앗은 시간 / Stolen Time; [Protection] = 보호 / Protection
   EN: When in [TimeAcceleration] state, Clash Power +1\n[DefeatDuel] At 75%- HP, consume 40 [LimitedTime] and gain 1 [Protection] (once per turn)
   PL: Jeśli ma efekt [TimeAcceleration]: siła starcia +1\n[DefeatDuel] Jeśli własne HP jest poniżej 75%, zużywa: [LimitedTime] 40, by zyskać: [Protection] 1 (1 raz na turę)
3. [Umiejętność wroga [122801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
4. [Umiejętność wroga [122801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Umiejętność wroga [122802] (ulepszenie 1) — nazwa] 시간을 죽인 벌
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122802].levelList[level=1].name
   limit: do 40 znaków
   EN: Punishment For Time Killers
   PL: Kara dla Zabójców Czasu
6. [Umiejętność wroga [122802] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 합 위력 +2\n[WhenUse] [LimitedTime]이 700 이상이면, 대상의 [Laceration] 횟수 3 증가\n[WhenUse] [LimitedTime]이 500 이상이면, 대상의 [Laceration] 횟수 1 증가\n[WhenUse] [LimitedTime]이 400 이상이면, [LimitedTime]을 20 소모하여, 이 스킬에서 부여하는 [Laceration] 위력과 횟수 +1
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122802].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [WhenUse], [LimitedTime], [Laceration]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [WhenUse] = [사용시] / [On Use]; [LimitedTime] = 빼앗은 시간 / Stolen Time; [Laceration] = 출혈 / Bleed
   EN: When in [TimeAcceleration] state, Clash Power +2\n[WhenUse] At 700+ [LimitedTime], inflict +3 [Laceration] Count\n[WhenUse] At 500+ [LimitedTime], inflict +1 [Laceration] Count\n[WhenUse] At 400+ [LimitedTime], consume 20 [LimitedTime] and inflict +1 more [Laceration] Potency and Count with this Skill
   PL: Jeśli ma efekt [TimeAcceleration]: siła starcia +2\n[WhenUse] Jeśli [LimitedTime] wynosi co najmniej 700: [Laceration] celu: licznik +3\n[WhenUse] Jeśli [LimitedTime] wynosi co najmniej 500: [Laceration] celu: licznik +1\n[WhenUse] Jeśli [LimitedTime] wynosi co najmniej 400, zużywa: [LimitedTime] 20, by moc i licznik efektu [Laceration] nakładanego tą umiejętnością +1
7. [Umiejętność wroga [122802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
8. [Umiejętność wroga [122802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
9. [Umiejętność wroga [122802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Umiejętność wroga [122803] (ulepszenie 1) — nazwa] 적출
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].name
   limit: do 40 znaków
   EN: Extraction
   PL: Wyłuskanie
11. [Umiejętność wroga [122803] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 코인 위력 +1\n[WhenUse] 자신의 체력이 75% 미만이면, [LimitedTime]을 40 소모하여, 합 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [WhenUse], [LimitedTime], [DefeatDuel]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [WhenUse] = [사용시] / [On Use]; [LimitedTime] = 빼앗은 시간 / Stolen Time; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: When in [TimeAcceleration] state, Coin Power +1\n[WhenUse] At 75%- HP, consume 40 [LimitedTime] and gain Clash Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Jeśli ma efekt [TimeAcceleration]: moc monety +1\n[WhenUse] Jeśli własne HP jest poniżej 75%, zużywa: [LimitedTime] 40, by siła starcia +2\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
12. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
13. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3
16. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność wroga [122803] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność wroga [122804] (ulepszenie 1) — nazwa] 난도질
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].name
   limit: do 40 znaków
   EN: Mutilate
   PL: Masakra
21. [Umiejętność wroga [122804] (ulepszenie 1) — opis] [WhenUse] 자신의 체력이 75%미만이면, [LimitedTime]을 60 소모하여, 합 위력 +2\n[BeforeAttack] [TimeAcceleration] 상태면, 공격 가중치 1 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [LimitedTime], [BeforeAttack], [TimeAcceleration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LimitedTime] = 빼앗은 시간 / Stolen Time; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [TimeAcceleration] = 시간 가속 / Time Acceleration
   EN: [WhenUse] At 75%- HP, consume 60 [LimitedTime] and gain Clash Power +2\n[BeforeAttack] When in [TimeAcceleration] state, gain +1 Atk Weight
   PL: [WhenUse] Jeśli własne HP jest poniżej 75%, zużywa: [LimitedTime] 60, by siła starcia +2\n[BeforeAttack] Jeśli ma efekt [TimeAcceleration]: waga ataku +1
22. [Umiejętność wroga [122804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność wroga [122804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
24. [Umiejętność wroga [122804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [122804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
26. [Umiejętność wroga [122805] (ulepszenie 1) — nazwa] 구원할 시간
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122805].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to be Saved
   PL: Czas na Zbawienie
27. [Umiejętność wroga [122805] (ulepszenie 1) — opis] [CantDuel]\n자신에게 공격 스킬을 사용한 대상에게 다음 턴에 [TimeKillerWatch] 부여\n[StartBattle] [LimitedTime] 200 소모. 다음 턴에 [TimeAcceleration]을 얻음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122805].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [TimeKillerWatch], [StartBattle], [LimitedTime], [TimeAcceleration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [TimeKillerWatch] = 시간 구제 대상 / Time Relief Entitlement; [StartBattle] = [전투 시작시] / [Combat Start]; [LimitedTime] = 빼앗은 시간 / Stolen Time; [TimeAcceleration] = 시간 가속 / Time Acceleration
   EN: [CantDuel]\nInflict [TimeKillerWatch] against the target that used an Attack Skill against this unit\n[StartBattle] Consume 200 [LimitedTime] and gain [TimeAcceleration] next turn
   PL: [CantDuel]\nNakłada na następną turę na tych, którzy użyli na tej jednostce umiejętności ataku: [TimeKillerWatch]\n[StartBattle] Zużywa: [LimitedTime] 200. Zyskuje na następną turę: [TimeAcceleration]
28. [Umiejętność wroga [122806] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122806].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
29. [Umiejętność wroga [122806] (ulepszenie 1) — opis] [WhenUse] [LimitedTime] 100 당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122806].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [LimitedTime]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LimitedTime] = 빼앗은 시간 / Stolen Time
   EN: [WhenUse] Base Power +1 for every 100 [LimitedTime] (max 3)
   PL: [WhenUse] Moc bazowa +1 za każde 100 efektu [LimitedTime] (maks. 3)
30. [Umiejętność wroga [122807] (ulepszenie 1) — nazwa] 이런...
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122807].levelList[level=1].name
   limit: do 40 znaków
   EN: My...
   PL: No proszę…
31. [Umiejętność wroga [122807] (ulepszenie 1) — opis] [DefeatDuel] [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122807].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel], [Vulnerable]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [DefeatDuel] Gain 1 [Vulnerable]
   PL: [DefeatDuel] Zyskuje: [Vulnerable] 1
32. [Umiejętność wroga [122807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [122807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [122808] (ulepszenie 1) — nazwa] 시간이 부족해
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].name
   limit: do 40 znaków
   EN: Running Out of Time
   PL: Brakuje Czasu
35. [Umiejętność wroga [122808] (ulepszenie 1) — opis] [DefeatDuel] [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [122808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność wroga [122808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [122808] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [122808] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122808].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [122901] (ulepszenie 1) — nazwa] 겁을 먹었나?
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122901].levelList[level=1].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [122901] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 합 위력 +1\n[DefeatDuel] 자신의 체력이 75% 미만이면, [OwnTime]을 40 소모하여, [Protection] 1 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122901].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [DefeatDuel], [OwnTime], [Protection]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [DefeatDuel] = [합 패배] / [Clash Lose]; [OwnTime] = 분담 시간 / Shared Time; [Protection] = 보호 / Protection
   EN: When in [TimeAcceleration] state, Clash Power +1\n[DefeatDuel] At 75%- HP, consume 40 [OwnTime] and gain 1 [Protection] (once per turn)
   PL: Jeśli ma efekt [TimeAcceleration]: siła starcia +1\n[DefeatDuel] Jeśli własne HP jest poniżej 75%, zużywa: [OwnTime] 40, by zyskać: [Protection] 1 (1 raz na turę)
42. [Umiejętność wroga [122901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność wroga [122901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność wroga [122902] (ulepszenie 1) — nazwa] 시간을 죽인 벌
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122902].levelList[level=1].name
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność wroga [122902] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 합 위력 +2\n[WhenUse] 모든 부위가 보유한 [OwnTime]의 합이 600 이상이면, 대상의 [Laceration] 횟수 3 증가\n[WhenUse] 모든 부위가 보유한 [OwnTime]의 합이 500 이상이면, 대상의 [Laceration] 횟수 1 증가\n[WhenUse] 모든 부위가 보유한 [OwnTime]의 합이 400 이상이면, [OwnTime]을 20 소모하여, 이 스킬에서 부여하는 [Laceration] 위력과 횟수 +1
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122902].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [WhenUse], [OwnTime], [Laceration]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [WhenUse] = [사용시] / [On Use]; [OwnTime] = 분담 시간 / Shared Time; [Laceration] = 출혈 / Bleed
   EN: When in [TimeAcceleration] state, Clash Power +2\n[WhenUse] At 600+ (sum of [OwnTime] on all Parts), inflict +3 [Laceration] Count\n[WhenUse] At 500+ (sum of [OwnTime] on all Parts), inflict +1 [Laceration] Count\n[WhenUse] At 400+ (sum of [OwnTime] on all Parts), consume 20 [OwnTime] and inflict +1 more [Laceration] Potency and Count with this Skill
   PL: Jeśli ma efekt [TimeAcceleration]: siła starcia +2\n[WhenUse] Jeśli suma efektu [OwnTime] wszystkich części wynosi co najmniej 600: [Laceration] celu: licznik +3\n[WhenUse] Jeśli ta suma wynosi co najmniej 500: [Laceration] celu: licznik +1\n[WhenUse] Jeśli ta suma wynosi co najmniej 400, zużywa: [OwnTime] 20, by moc i licznik efektu [Laceration] nakładanego tą umiejętnością +1
46. [Umiejętność wroga [122902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [122902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność wroga [122902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [122903] (ulepszenie 1) — nazwa] 적출
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].name
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [122903] (ulepszenie 1) — opis] [TimeAcceleration] 상태면, 코인 위력 +1\n[WhenUse] 자신의 체력이 75% 미만이면, [OwnTime]을 40 소모하여, 합 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [TimeAcceleration], [WhenUse], [OwnTime], [DefeatDuel]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration; [WhenUse] = [사용시] / [On Use]; [OwnTime] = 분담 시간 / Shared Time; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: When in [TimeAcceleration] state, Coin Power +1\n[WhenUse] At 75%- HP, consume 40 [OwnTime] and gain Clash Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Jeśli ma efekt [TimeAcceleration]: moc monety +1\n[WhenUse] Jeśli własne HP jest poniżej 75%, zużywa: [OwnTime] 40, by siła starcia +2\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
51. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [122903] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność wroga [122904] (ulepszenie 1) — nazwa] 난도질
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].name
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [122904] (ulepszenie 1) — opis] [WhenUse] 자신의 체력이 75%미만이면, [OwnTime]을 60 소모하여, 합 위력 +2\n[BeforeAttack] [TimeAcceleration] 상태면, 공격 가중치 3 증가\n[BeforeAttack] 자신의 체력이 60% 미만이면, [OwnTime]을 10 소모하여, 공격 가중치 1 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [OwnTime], [BeforeAttack], [TimeAcceleration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OwnTime] = 분담 시간 / Shared Time; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [TimeAcceleration] = 시간 가속 / Time Acceleration
   EN: [WhenUse] At 75%- HP, consume 60 [OwnTime] and gain Clash Power +2\n[BeforeAttack] When in [TimeAcceleration] state, gain +3 Atk Weight\n[BeforeAttack] At 60%- HP, consume 10 [OwnTime] and gain +1 Atk Weight
   PL: [WhenUse] Jeśli własne HP jest poniżej 75%, zużywa: [OwnTime] 60, by siła starcia +2\n[BeforeAttack] Jeśli ma efekt [TimeAcceleration]: waga ataku +3\n[BeforeAttack] Jeśli własne HP jest poniżej 60%, zużywa: [OwnTime] 10, by waga ataku +1
61. [Umiejętność wroga [122904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Umiejętność wroga [122904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Umiejętność wroga [122904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Umiejętność wroga [122904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [122905] (ulepszenie 1) — nazwa] 구원할 시간
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122905].levelList[level=1].name
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [122905] (ulepszenie 1) — opis] [CantDuel]\n자신에게 공격 스킬을 사용한 대상에게 다음 턴에 [TimeKillerWatch] 부여\n[StartBattle] [OwnTime] 200 소모. 다음 턴에 [TimeAcceleration]을 얻음)
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122905].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [TimeKillerWatch], [StartBattle], [OwnTime], [TimeAcceleration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [TimeKillerWatch] = 시간 구제 대상 / Time Relief Entitlement; [StartBattle] = [전투 시작시] / [Combat Start]; [OwnTime] = 분담 시간 / Shared Time; [TimeAcceleration] = 시간 가속 / Time Acceleration
   EN: [CantDuel]\nInflict [TimeKillerWatch] against the target that used an Attack Skill against this unit\n[StartBattle] Consume 200 [OwnTime] and gain [TimeAcceleration] next turn)
   PL: [CantDuel]\nNakłada na następną turę na tych, którzy użyli na tej jednostce umiejętności ataku: [TimeKillerWatch]\n[StartBattle] Zużywa: [OwnTime] 200. Zyskuje na następną turę: [TimeAcceleration]
67. [Umiejętność wroga [122906] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122906].levelList[level=1].name
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Umiejętność wroga [122906] (ulepszenie 1) — opis] [WhenUse] 모든 부위가 보유한 [OwnTime]의 합 50 당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122906].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [OwnTime]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OwnTime] = 분담 시간 / Shared Time
   EN: [WhenUse] Base Power +1 for every 50 sum of [OwnTime] across all Parts (max 3)
   PL: [WhenUse] Moc bazowa +1 za każde 50 sumy efektu [OwnTime] wszystkich części (maks. 3)
69. [Umiejętność wroga [122907] (ulepszenie 1) — nazwa] 시간 살인 시간
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122907].levelList[level=1].name
   limit: do 40 znaków
   EN: Timekilling Time
   PL: Czas Zabijania Czasu
70. [Umiejętność wroga [122907] (ulepszenie 1) — opis] [CantDuel]\n자신의 속도를 24로 고정함.\n이번 턴동안 흐트러짐 상태가 되지 않음.\n[WhenUse] 모두의 마지막 남은 [OwnTime] 400 획득 후 소모.
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122907].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [OwnTime]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [OwnTime] = 분담 시간 / Shared Time
   EN: [CantDuel]\nThis unit's Speed is fixed at 24.\nCannot be Staggered this turn.\n[WhenUse] Takes a total of 400 [OwnTime] from everyone, then consumes it.
   PL: [CantDuel]\nWłasna szybkość stale wynosi 24.\nW tej turze nie ulega przełamaniu.\n[WhenUse] Zyskuje i zużywa ostatnie 400 efektu [OwnTime], które zostało wszystkim.
71. [Umiejętność wroga [122907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 시간을 삭제함. 대상의 시간을 삭제시켰다면, 모든 부위가 [OwnTime]을 최대로 회복하고, 다음 턴에 신속, 공격 위력 증가 10을 얻음.
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [OwnTime]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [OwnTime] = 분담 시간 / Shared Time
   EN: [OnSucceedAttack] Erase the target's time. Once this unit erases the target's time, all Parts recover [OwnTime] to their max values and gain 10 Haste and 10 Attack Power Up next turn.
   PL: [OnSucceedAttack] Wymazuje czas celu. Po wymazaniu wszystkie części odzyskują [OwnTime] do maksimum i w następnej turze zyskują Przyspieszenie i Wzrost Mocy Ataku 10.
72. [Umiejętność wroga [122908] (ulepszenie 1) — nazwa] 시간이 필요해!
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122908].levelList[level=1].name
   limit: do 40 znaków
   EN: We Need More Time!
   PL: Potrzeba więcej czasu!

## [tkt-re] Umiejętności wrogów / Anomalii — Skills_Enemy-tkt-re
- grupa rozdziału/trybu: `tkt-re` · plik: `Skills_Enemy-tkt-re.json`

73. [Umiejętność wroga [9102401] (ulepszenie 1) — nazwa] 양심 없냐?
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102401].levelList[level=1].name
   limit: do 40 znaków
   EN: Have You No Shame?
   PL: Wstydu nie masz?
74. [Umiejętność wroga [9102401] (ulepszenie 1) — opis] [WhenUse] 자신의 [Vibration] 횟수 2 증가\n[WhenUse] 자신의 [Vibration] 횟수가 5 이상이면, 합 위력 +1
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain +2 [Vibration] Count\n[WhenUse] At 5+ [Vibration] Count, Clash Power +1
   PL: [WhenUse] Zyskuje: [Vibration] (licznik +2)\n[WhenUse] Przy liczniku [Vibration] co najmniej 5: siła starcia +1
75. [Umiejętność wroga [9102401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
76. [Umiejętność wroga [9102401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [9102402] (ulepszenie 1) — nazwa] 양심 없구나
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102402].levelList[level=1].name
   limit: do 40 znaków
   EN: I See, You Have No Shame
   PL: Widzę, że nie masz wstydu
78. [Umiejętność wroga [9102402] (ulepszenie 1) — opis] [WhenUse] 자신의 [Vibration] 횟수 2 증가\n[WhenUse] 자신의 [Vibration] 횟수가 5 이상이면, 합 위력 +1
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102402].levelList[level=1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [9102402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
80. [Umiejętność wroga [9102402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Umiejętność wroga [9102403] (ulepszenie 1) — nazwa] 지켜줄 수 있을까?
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102403].levelList[level=1].name
   limit: do 40 znaków
   EN: Can You Protect Them?
   PL: Zdołasz ich obronić?
82. [Umiejętność wroga [9102403] (ulepszenie 1) — opis] [WhenUse] 자신의 [Vibration] 횟수 2 증가\n[WhenUse] 자신의 [Vibration] 횟수가 5 이상이면, 합 위력 +1
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102403].levelList[level=1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność wroga [9102403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
84. [Umiejętność wroga [9102403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수가 10 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] At 10+ [Vibration] Count on self, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [Vibration] na sobie ma licznik co najmniej 10, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
85. [Umiejętność wroga [9102403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Vibration] 위력이 15 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] If target has 15+ [Vibration] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [Vibration] celu ma moc co najmniej 15, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
86. [Umiejętność wroga [9102404] (ulepszenie 1) — nazwa] 그 무기 못쓸걸?
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102404].levelList[level=1].name
   limit: do 40 znaków
   EN: Can't Use That Weapon Now
   PL: Tej Broni Już nie Użyjesz
87. [Umiejętność wroga [9102404] (ulepszenie 1) — opis] [WhenUse] 자신의 [Vibration] 횟수 3 증가\n[WhenUse] 자신의 [Vibration] 횟수가 5 이상이면, 합 위력 +1
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Gain +3 [Vibration] Count\n[WhenUse] At 5+ [Vibration] Count, Clash Power +1
   PL: [WhenUse] Zyskuje: [Vibration] (licznik +3)\n[WhenUse] Przy liczniku [Vibration] co najmniej 5: siła starcia +1
88. [Umiejętność wroga [9102404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Umiejętność wroga [9102404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Umiejętność wroga [9102404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationCollapse], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
91. [Umiejętność wroga [9102405] (ulepszenie 1) — nazwa] 각오는 되어있겠지?
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].name
   limit: do 40 znaków
   EN: Ready For A Beating?
   PL: Gotowy na lanie?
92. [Umiejętność wroga [9102405] (ulepszenie 1) — opis] [VibrationCollapse]가 있는 대상 우선 공격\n[WhenUse] 자신을 제외한 모든 아군에게 자신의 [Vibration] 횟수만큼 [Vibration] 횟수 부여\n[WhenUse] 자신을 포함한 모든 아군의 [Vibration]을 [VibrationDistribution]로 [Switch_Vibration]\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationCollapse], [WhenUse], [Vibration], [VibrationDistribution], [Switch_Vibration], [DefeatDuel]
   znaczenie tagów: [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [VibrationDistribution] = 진동 - 분배 / Tremor - Distribution; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [VibrationCollapse]\n[WhenUse] Apply [Vibration] Count equal to [Vibration] Count on self to all other allies\n[WhenUse] Trigger [Switch_Vibration] on all allies(including this unit) to convert their [Vibration] to [VibrationDistribution]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Atakuje najpierw cel z efektem [VibrationCollapse]\n[WhenUse] Nakłada na wszystkich innych sojuszników: [Vibration] (licznik o wartość licznika [Vibration] na sobie)\n[WhenUse] Wywołuje u wszystkich sojuszników (także u siebie): [Switch_Vibration] (nowy rodzaj: [VibrationDistribution])\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
93. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 10 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 10
97. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność wroga [9102405] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationEcho]으로 [FusionVibration]
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationEcho], [FusionVibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationEcho] = 진동 - 반향 / Tremor - Reverb; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [OnSucceedAttack] Trigger [FusionVibration] into [VibrationEcho]
   PL: [OnSucceedAttack] Wywołuje: [FusionVibration] (nowy rodzaj: [VibrationEcho])
99. [Umiejętność wroga [9102406] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102406].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
100. [Umiejętność wroga [9102406] (ulepszenie 1) — opis] [StartBattle] 자신의 [Vibration] 횟수 5배만큼 보호막 체력을 얻음 (최대 60)
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Vibration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Vibration] = 진동 / Tremor
   EN: [StartBattle] Gain 5 x ([Vibration] Count on self) Shield HP (max 60)
   PL: [StartBattle] Zyskuje HP Tarczy równe 5x licznik [Vibration] na sobie (maks. 60)
101. [Umiejętność wroga [9102407] (ulepszenie 1) — nazwa] 대의를 위한 수거
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].name
   limit: do 40 znaków
   EN: For the Greater Good
   PL: Zbiórka dla Większego Dobra
102. [Umiejętność wroga [9102407] (ulepszenie 1) — opis] [CantDuel]\n[StartBattle] 자신을 제외한 모든 아군의 [Vibration] 횟수를 자신이 얻고 모든 아군의 [Vibration] 제거\n[StartBattle] 자신의 [Vibration] 횟수 3당 [AttackUp] 1을 얻음\n[WhenUse] 자신의 [Vibration] 횟수 10 증가
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [StartBattle], [Vibration], [AttackUp], [WhenUse]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [Vibration] = 진동 / Tremor; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]
   EN: [CantDuel]\n[StartBattle] Draw all other allies' [Vibration] Count to self; [Vibration] on all allies expire\n[StartBattle] Gain 1 [AttackUp] for every 3 [Vibration] Count on self\n[WhenUse] Gain 10 [Vibration] Count
   PL: [CantDuel]\n[StartBattle] Przejmuje liczniki [Vibration] wszystkich innych sojuszników i usuwa [Vibration] wszystkich sojuszników\n[StartBattle] Zyskuje: [AttackUp] 1 za każde 3 licznika [Vibration] na sobie\n[WhenUse] Zyskuje: [Vibration] (licznik +10)
103. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 10 부여
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 10 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 10
104. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수당 20%만큼의 추가 나태 피해량 입힘
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Deal 20% bonus Sloth damage for every [Vibration] Count on self
   PL: [OnSucceedAttack] Zadaje dodatkowe obrażenia od Lenistwa: 20% za każdy punkt licznika efektu [Vibration] na sobie
105. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 4 증가
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +4 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +4)
106. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수당 20%만큼의 추가 나태 피해량 입힘
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수 1 소모하여, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Consume 1 [Vibration] Count on self, and trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Zużywa: [Vibration] (licznik 1), by wywołać: [VibrationExplosion]. [Vibration] celu: licznik -1
108. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수 1 소모하여, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [9102407] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Vibration] 횟수 1 소모하여, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102407].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [tkt-re] Pasywka wroga: Passives_Abnormality-tkt-re
- plik gry: `Passives_Abnormality-tkt-re.json`

110. [[tkt-re] Pasywka wroga [122801] — nazwa] 정각
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122801].name
   limit: do 40 znaków
   EN: 'O Clock
   PL: Pełna Godzina
111. [[tkt-re] Pasywka wroga [122801] — opis] 턴 종료 시 자신의 [LimitedTime]이 60으로 나누어 떨어지면, 다음 턴에 [SlashDamageUp] 2, [PenetrateDamageUp] 2을 얻음
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122801].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [LimitedTime], [SlashDamageUp], [PenetrateDamageUp]
   znaczenie tagów: [LimitedTime] = 빼앗은 시간 / Stolen Time; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Turn End: if this unit's [LimitedTime] is evenly divisible by 60, gain 2 [SlashDamageUp] and 2 [PenetrateDamageUp] next turn
   PL: Na koniec tury, jeśli [LimitedTime] na sobie dzieli się przez 60, zyskuje na nast. turę: [SlashDamageUp] 2, [PenetrateDamageUp] 2
112. [[tkt-re] Pasywka wroga [122802] — nazwa] 남겨진 시간
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122802].name
   limit: do 40 znaków
   EN: Remaining Time
   PL: Pozostały Czas
113. [[tkt-re] Pasywka wroga [122802] — opis] 자신이 [TimeAcceleration] 상태라면, 적 적중시 적에게 피해량의 10%만큼 현재 사용 중인 스킬의 죄악 속성의 피해를 추가로 입힘 (턴 당 2회)
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122802].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [TimeAcceleration]
   znaczenie tagów: [TimeAcceleration] = 시간 가속 / Time Acceleration
   EN: If this unit is in [TimeAcceleration] state, deal 10% of the damage it dealt On Hit as bonus damage in the Skill's Sin Affinity (2 times per turn)
   PL: Jeśli ma efekt [TimeAcceleration], przy trafieniu wroga dodatkowo zadaje 10% obrażeń w typie grzechu używanej umiejętności (2 razy na turę)
114. [[tkt-re] Pasywka wroga [122901] — nazwa] 정각
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122901].name
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [[tkt-re] Pasywka wroga [122901] — opis] 턴 종료 시 자신의 [LimitedTime] 혹은 [OwnTime]의 합이 60으로 나누어 떨어지면, 다음 턴에 [SlashDamageUp] 2, [PenetrateDamageUp] 2을 얻음
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122901].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [LimitedTime], [OwnTime], [SlashDamageUp], [PenetrateDamageUp]
   znaczenie tagów: [LimitedTime] = 빼앗은 시간 / Stolen Time; [OwnTime] = 분담 시간 / Shared Time; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Turn End: if this unit's [LimitedTime], or the sum of [OwnTime] is evenly divisible by 60, gain 2 [SlashDamageUp] and 2 [PenetrateDamageUp] next turn
   PL: Na koniec tury, jeśli [LimitedTime] lub suma [OwnTime] na sobie dzieli się przez 60, zyskuje na nast. turę: [SlashDamageUp] 2, [PenetrateDamageUp] 2
116. [[tkt-re] Pasywka wroga [122902] — nazwa] 시간 초가속
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122902].name
   limit: do 40 znaków
   EN: Time Hyperacceleration
   PL: Hiperprzyspieszenie Czasu
117. [[tkt-re] Pasywka wroga [122902] — opis] 자신이 [EquitableDistribution] 상태라면, 적 적중시 적에게 피해량의 10%만큼 현재 사용 중인 스킬의 죄악 속성의 피해를 추가로 입힘 (턴 당 2회)
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=122902].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [EquitableDistribution]
   znaczenie tagów: [EquitableDistribution] = 시간 공동 분담 지출 / Joint Time Expenditure
   EN: If this unit is in [EquitableDistribution] state, deal 10% of the damage it dealt On Hit as bonus damage in the Skill's Sin Affinity (2 times per turn)
   PL: Jeśli ma efekt [EquitableDistribution], przy trafieniu wroga dodatkowo zadaje 10% obrażeń w typie grzechu używanej umiejętności (2 razy na turę)
118. [[tkt-re] Pasywka wroga [123001] — nazwa] 시간 초가속
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=123001].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [[tkt-re] Pasywka wroga [123001] — opis] 턴 종료 시 자신이 살아있다면, 다음 턴에 랜덤한 시간살인마의 한 부위에 [Protection] 1 부여
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=123001].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Turn End: if this unit is alive, apply 1 [Protection] next turn to a random Part on The Time Ripper.
   PL: Na koniec tury, jeśli żyje, nakłada na nast. turę na losową część Rozpruwacza Czasu: [Protection] 1

## [tkt-re] Pasywka wroga: Passives_Enemy-tkt-re
- plik gry: `Passives_Enemy-tkt-re.json`

120. [[tkt-re] Pasywka wroga [9102401] — nazwa] 모두를 위해
   źródło: Passives_Enemy-tkt-re.json :: dataList[id=9102401].name
   limit: do 40 znaków
   EN: For Everyone
   PL: Dla Wszystkich
121. [[tkt-re] Pasywka wroga [9102401] — opis] [VibrationDistribution] 버프 획득 시 살아있는 아군이 없더라도 무조건 1명 있는 취급함\n만약, 살아있는 아군이 없는 상태로 [VibrationDistribution] 효과를 받았다면 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Enemy-tkt-re.json :: dataList[id=9102401].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationDistribution], [Vulnerable]
   znaczenie tagów: [VibrationDistribution] = 진동 - 분배 / Tremor - Distribution; [Vulnerable] = 취약 / Fragile
   EN: When gaining [VibrationDistribution], even if there are no surviving allies, behave as though there is 1 other surviving ally\nIf this unit gains [VibrationDistribution] while there are no surviving allies, gain 1 [Vulnerable] next turn
   PL: Przy zyskaniu efektu [VibrationDistribution] zawsze liczy 1 sojusznika, nawet gdy żaden nie żyje\nJeśli efekt [VibrationDistribution] pojawia się, gdy żaden sojusznik nie żyje, zyskuje na następną turę: [Vulnerable] 1

## [twth] Wróg / część: Enemies-twth
- plik gry: `Enemies-twth.json`

122. [[twth] Wróg / część [91034] — nazwa] 지령을 좇는 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=91034].name
   limit: do 60 znaków
   EN: Prescript-chasing Proselyte of the Index
   PL: Prozelita Wskaziciela podążający za Rozkazem
123. [[twth] Wróg / część [91034] — opis] 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=91034].desc
   limit: do 120 znaków
   EN: The Index Proselyte
   PL: Prozelita Wskaziciela
124. [[twth] Wróg / część [91035] — nazwa] 지령을 따르는 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=91035].name
   limit: do 60 znaków
   EN: Prescript-conforming Proselyte of the Index
   PL: Prozelita Wskaziciela posłuszny Rozkazowi
125. [[twth] Wróg / część [91035] — opis] 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=91035].desc
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [[twth] Wróg / część [91043] — nazwa] 충동적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91043].name
   limit: do 60 znaków
   EN: Impulsive Fauvist Student of the Ring
   PL: Impulsywny Student fowizmu Serdecznego Palca
127. [[twth] Wróg / część [91043] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91043].desc
   limit: do 120 znaków
   EN: Fauvist Student
   PL: Student fowizmu
128. [[twth] Wróg / część [91044] — nazwa] 본능적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91044].name
   limit: do 60 znaków
   EN: Instinctive Fauvist Student of the Ring
   PL: Instynktowny Student fowizmu Serdecznego Palca
129. [[twth] Wróg / część [91044] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91044].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [[twth] Wróg / część [91045] — nazwa] 야성적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91045].name
   limit: do 50 znaków
   EN: Feral Fauvist Student of the Ring
   PL: Dziki Student fowizmu Serdecznego Palca
131. [[twth] Wróg / część [91045] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91045].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [[twth] Wróg / część [91046] — nazwa] 즉흥적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91046].name
   limit: do 60 znaków
   EN: Spontaneous Fauvist Student of the Ring
   PL: Spontaniczny Student fowizmu Serdecznego Palca
133. [[twth] Wróg / część [91046] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=91046].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [[twth] Wróg / część [1413] — nazwa] 충동적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1413].name
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [[twth] Wróg / część [1413] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1413].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [[twth] Wróg / część [141301] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=141301].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
137. [[twth] Wróg / część [141301] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=141301].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
138. [[twth] Wróg / część [1414] — nazwa] 본능적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1414].name
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [[twth] Wróg / część [1414] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1414].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [[twth] Wróg / część [141401] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=141401].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [[twth] Wróg / część [141401] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=141401].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [[twth] Wróg / część [1415] — nazwa] 야성적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1415].name
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [[twth] Wróg / część [1415] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1415].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [[twth] Wróg / część [141501] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=141501].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [[twth] Wróg / część [141501] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=141501].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [[twth] Wróg / część [1416] — nazwa] 즉흥적인 약지 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1416].name
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [[twth] Wróg / część [1416] — opis] 야수파 스튜던트
   źródło: Enemies-twth.json :: dataList[id=1416].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [[twth] Wróg / część [141601] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=141601].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [[twth] Wróg / część [141601] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=141601].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [[twth] Wróg / część [1422] — nazwa] 루포
   źródło: Enemies-twth.json :: dataList[id=1422].name
   limit: do 40 znaków
   EN: Rufo
   PL: Rufo
151. [[twth] Wróg / część [1422] — opis] 야수파 도슨트
   źródło: Enemies-twth.json :: dataList[id=1422].desc
   limit: do 120 znaków
   EN: Fauvist Docent
   PL: Docent fowizmu
152. [[twth] Wróg / część [142201] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=142201].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [[twth] Wróg / część [142201] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=142201].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [[twth] Wróg / część [1423] — nazwa] 루포
   źródło: Enemies-twth.json :: dataList[id=1423].name
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [[twth] Wróg / część [1423] — opis] 야수파 도슨트
   źródło: Enemies-twth.json :: dataList[id=1423].desc
   (powtórzenie elementu 151 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [[twth] Wróg / część [142301] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=142301].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [[twth] Wróg / część [142301] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=142301].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [[twth] Wróg / część [1428] — nazwa] 지령을 좇는 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=1428].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [[twth] Wróg / część [1428] — opis] 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=1428].desc
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [[twth] Wróg / część [142801] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=142801].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [[twth] Wróg / część [142801] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=142801].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [[twth] Wróg / część [1429] — nazwa] 지령을 따르는 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=1429].name
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [[twth] Wróg / część [1429] — opis] 검지 수행자
   źródło: Enemies-twth.json :: dataList[id=1429].desc
   (powtórzenie elementu 123 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [[twth] Wróg / część [142901] — nazwa] 몸통
   źródło: Enemies-twth.json :: dataList[id=142901].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [[twth] Wróg / część [142901] — opis] 부위
   źródło: Enemies-twth.json :: dataList[id=142901].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [twth] Dymek bojowy: BattleSpeechBubbleDlg-twth
- plik gry: `BattleSpeechBubbleDlg-twth.json`

166. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-01] — opis] 142203을 사용하여 (합 진행 이후) 코인 토스할 때 재생 (다음 턴에 과감한 터치를 수감자에게 부여)
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-01].desc
   limit: do 120 znaków
   EN: 142203을 사용하여 (합 진행 이후) 코인 토스할 때 재생 (다음 턴에 과감한 터치를 수감자에게 부여)
   PL: Odtwarzane przy rzucie monetą (po starciu) umiejętności 142203 (w następnej turze nakłada na Grzesznika efekt Touche Hardie)
167. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-01] — kwestia] 임파스토(Impasto).
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-01].dlg
   limit: do 120 znaków
   EN: Impasto.
   PL: Impasto.
168. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-02] — opis] 심사 스킬 (142204) 사용하는 턴 시작 시 (1페이즈 패턴의 3번째 순번)
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-02].desc
   limit: do 120 znaków
   EN: 심사 스킬 (142204) 사용하는 턴 시작 시 (1페이즈 패턴의 3번째 순번)
   PL: Na początku tury, w której używana jest umiejętność oceny (142204) (3. w kolejności wzorca 1. fazy)
169. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-02] — kwestia] 당신의 그 미학, 감상해보겠습니다.
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-02].dlg
   limit: do 120 znaków
   EN: Allow me a taste of that which you call "aesthetics."
   PL: Przyjrzyjmy się tej waszej estetyce.
170. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-03] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 있을 경우, 해당 수감자가 흐트러지지 않았고 수비 스킬을 장착하지 않았다면 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-03].desc
   limit: do 130 znaków
   EN: 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 있을 경우, 해당 수감자가 흐트러지지 않았고 수비 스킬을 장착하지 않았다면 142204 스킬 종료 시 타이밍에 재생
   PL: Po użyciu 142204: gdy Grzesznik ma efekt ‘Palette Vibrante’, nie jest przełamany i nie ma wyposażonej umiejętności obronnej, odtwarzane po zakończeniu 142204
171. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-03] — kwestia] 장황하군요.
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-03].dlg
   limit: do 120 znaków
   EN: Overextended.
   PL: Rozwlekłe.
172. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-04] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 있고, 해당 수감자가 흐트러졌거나 수비 스킬 장착한 경우 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-04].desc
   limit: do 120 znaków
   EN: 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 있고, 해당 수감자가 흐트러졌거나 수비 스킬 장착한 경우 142204 스킬 종료 시 타이밍에 재생
   PL: Po użyciu 142204: gdy Grzesznik ma efekt ‘Palette Vibrante’ i jest przełamany lub ma wyposażoną umiejętność obronną, odtwarzane po zakończeniu 142204
173. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-04] — kwestia] …단축한 겁니까?
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-04].dlg
   limit: do 120 znaków
   EN: ... Shortened it, did you?
   PL: …Skróciliście to?
174. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-05] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 있고, 해당 수감자가 흐트러졌거나 수비 스킬 장착한 경우 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-05].desc
   (powtórzenie elementu 172 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-05] — kwestia] 나쁘지 않을지도.
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-05].dlg
   limit: do 120 znaków
   EN: Not bad, I would say.
   PL: Może i nieźle.
176. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 없는 경우 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06].desc
   limit: do 120 znaków
   EN: 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 없는 경우 142204 스킬 종료 시 타이밍에 재생
   PL: Po użyciu 142204: gdy Grzesznik nie ma efektu ‘Palette Vibrante’, odtwarzane po zakończeniu 142204
177. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06] — kwestia] 음?
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06].dlg
   limit: do 120 znaków
   EN: Hmm?
   PL: Hm?
178. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06-01] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 없는 경우 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06-01].desc
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06-01] — kwestia] 허…
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06-01].dlg
   limit: do 120 znaków
   EN: Hah...
   PL: Ech…
180. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06-02] — opis] 142204를 사용하였을 때, 수감자에게 ‘강렬한 색채’가 없는 경우 142204 스킬 종료 시 타이밍에 재생
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06-02].desc
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-06-02] — kwestia] 아쉽군요.
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-06-02].dlg
   limit: do 120 znaków
   EN: A bit underwhelming.
   PL: Szkoda.
182. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-07] — opis] 142305를 사용하는 턴 시작 시 (2페이즈 패턴의 3번째 순번)
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-07].desc
   limit: do 120 znaków
   EN: 142305를 사용하는 턴 시작 시 (2페이즈 패턴의 3번째 순번)
   PL: Na początku tury, w której używana jest 142305 (3. w kolejności wzorca 2. fazy)
183. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-07] — kwestia] 어디에서도 볼 수 없을 색채로.
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-07].dlg
   limit: do 120 znaków
   EN: With a palette of colors out of this world.
   PL: Kolorami, jakich nigdzie nie zobaczycie.
184. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-08] — opis] 142305를 사용하여 (합 진행 이후) 코인 토스할 때 재생 (광역기, 가중치 7, 매우 아픔)
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-08].desc
   limit: do 120 znaków
   EN: 142305를 사용하여 (합 진행 이후) 코인 토스할 때 재생 (광역기, 가중치 7, 매우 아픔)
   PL: Odtwarzane przy rzucie monetą (po starciu) 142305 (atak obszarowy, waga 7, bardzo boli)
185. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-08] — kwestia] 어중간한 예술은, 물어뜯어 고칠 수밖에!
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-08].dlg
   limit: do 120 znaków
   EN: Underdone art... can only be reworked by taking a bite out of it!
   PL: Sztukę połowiczną można poprawić tylko, odgryzając z niej kęs!
186. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-CS01] — opis] 1페이즈에서 2페이즈로 넘어갈 때의 연출
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-CS01].desc
   limit: do 120 znaków
   EN: 1페이즈에서 2페이즈로 넘어갈 때의 연출
   PL: Scena przejścia z 1. do 2. fazy
187. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-CS01] — kwestia] 당신들이라면 충분하겠군요.\n제가 공들여 꿰맨 애장품을 오래도록 눈에 담을 자격이!
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-CS01].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You are worthy...\nof the privilege to behold my prized needlework!
   PL: Wy się nadacie.\nZasłużyliście, by długo podziwiać moje starannie wyszyte cacko!
188. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-09_BLACKBEAST] — opis] 스테이지 시작 시, 상대에 흑수 인격이 있는 경우
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-09_BLACKBEAST].desc
   limit: do 120 znaków
   EN: 스테이지 시작 시, 상대에 흑수 인격이 있는 경우
   PL: Na początku etapu, gdy przeciwnik ma Tożsamość Heishou
189. [[twth] Dymek bojowy [9SV-EVENT1-BOSS-09_BLACKBEAST] — kwestia] 짐승의 힘을 사람에게 이식한 그 기술은 너무나 훌륭하지만… 그래서야 모티프에 비해 나은 점이 하나도 없지 않습니까?
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-EVENT1-BOSS-09_BLACKBEAST].dlg
   limit: do 210 znaków
   EN: A splendid technology indeed, to transplant the power of a beast into the human body... But does it offer even a single merit beyond the motif it draws from?
   PL: Technika wszczepiania ludziom zwierzęcej siły jest doprawdy znakomita… Ale czy w ten sposób nie wypadacie gorzej niż sam pierwowzór?
190. [[twth] Dymek bojowy [9SV-051-03] — opis] 조력자 키라 3스킬
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-03].desc
   limit: do 120 znaków
   EN: 조력자 키라 3스킬
   PL: Jednostka wsparcia Kira - Umiejętność 3
191. [[twth] Dymek bojowy [9SV-051-03] — kwestia] 후우… 바이올렛, 브레이크 슬램!
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-03].dlg
   limit: do 120 znaków
   EN: Whew... Violet... Breaking Slam!
   PL: Uff… Violet, Break Slam!
192. [[twth] Dymek bojowy [9SV-051-04] — opis] 조력자 키라 원한 버프 획득 시
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-04].desc
   limit: do 120 znaków
   EN: 조력자 키라 원한 버프 획득 시
   PL: Jednostka wsparcia Kira - po zyskaniu efektu tatuażu zemsty
193. [[twth] Dymek bojowy [9SV-051-04] — kwestia] 아이씨, 짜증나게…!
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-04].dlg
   limit: do 120 znaków
   EN: Bro, seriously...?!
   PL: A niech to, ale wkurza…!
194. [[twth] Dymek bojowy [9SV-051-05] — opis] 조력자 키라 열선 ON 버프 획득 시
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-05].desc
   limit: do 120 znaków
   EN: 조력자 키라 열선 ON 버프 획득 시
   PL: Jednostka wsparcia Kira - po zyskaniu efektu Rozgrzane Ostrza WŁ.
195. [[twth] Dymek bojowy [9SV-051-05] — kwestia] 저것들… 전부 녹여서 썰어버려도 상관 없지?
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-05].dlg
   limit: do 120 znaków
   EN: So... ya don't mind if I chop 'em and melt 'em, right?
   PL: Tamtych… mogę wszystkich stopić i pociąć, nie?
196. [[twth] Dymek bojowy [9SV-051-06] — opis] 조력자 키라 강화 문신 버프 획득 시
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-06].desc
   limit: do 120 znaków
   EN: 조력자 키라 강화 문신 버프 획득 시
   PL: Jednostka wsparcia Kira - po zyskaniu efektu tatuażu wzmacniającego
197. [[twth] Dymek bojowy [9SV-051-06] — kwestia] 반만 남았어도, 이정도 쯤은…!
   źródło: BattleSpeechBubbleDlg-twth.json :: dataList[id=9SV-051-06].dlg
   limit: do 120 znaków
   EN: I'm halfsies now, but I still got it...!
   PL: Nawet jak została mnie połowa, to tyle to…!

## [twth] Umiejętności wrogów / Anomalii — Skills_Abnormality-twth
- grupa rozdziału/trybu: `twth` · plik: `Skills_Abnormality-twth.json`

198. [Umiejętność wroga [142201] (ulepszenie 1) — nazwa] 원색 표현
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].name
   limit: do 40 znaków
   EN: Expression of Primary Colors
   PL: Wyraz Barw Podstawowych
199. [Umiejętność wroga [142201] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Sinking]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)
   PL: Moc końcowa +1 za każde 6 sumy efektów [Laceration] i [Sinking] celu (maks. 2)
200. [Umiejętność wroga [142201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
201. [Umiejętność wroga [142201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 1 [EagleClawWound]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWound] 1
202. [Umiejętność wroga [142201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
203. [Umiejętność wroga [142201] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142201].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [142202] (ulepszenie 1) — nazwa] 강렬한 덧칠
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].name
   limit: do 40 znaków
   EN: Vehement Overpainting
   PL: Intensywne Zamalowanie
205. [Umiejętność wroga [142202] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [142202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
207. [Umiejętność wroga [142202] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWound] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BearClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] Inflict 1 [BearClawWound]
   PL: [OnSucceedAttack] Nakłada: [BearClawWound] 1
208. [Umiejętność wroga [142202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [142202] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BearClawWound] 1 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142202].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [142203] (ulepszenie 1) — nazwa] 야수파 - 원초적 전개
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].name
   limit: do 50 znaków
   EN: Le Fauvisme - Déchaînement Primal
   PL: Fowizm - Pierwotne Rozpętanie
211. [Umiejętność wroga [142203] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Sinking], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 3)\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc końcowa +1 za każde 6 sumy efektów [Laceration] i [Sinking] celu (maks. 3)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
212. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +2)
213. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BearClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] Inflict 2 [BearClawWound]
   PL: [OnSucceedAttack] Nakłada: [BearClawWound] 2
214. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2 (licznik +2)
215. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 2 [EagleClawWound]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWound] 2
216. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [142203] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BoldBrushstrokes] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [BoldBrushstrokes]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokes] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [BoldBrushstrokes]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [BoldBrushstrokes] 1</u></b></mark></color>
218. [Umiejętność wroga [142204] (ulepszenie 1) — nazwa] 크리틱
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].name
   limit: do 40 znaków
   EN: Critique
   PL: Krytyka
219. [Umiejętność wroga [142204] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse]\n- 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 합 위력 +2 (최대 12)\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6, 피해량 +100%\n· 대상이 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color> 대신 합 위력 +6, 피해량 -90%\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [WhenUse], [IntenseColors], [DefeatDuel], [Sinking]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [IntenseColors] = 강렬한 색채 / Palette Vibrante; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: [CantChangeTarget]\n[WhenUse]\n- Clash Power +2 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on target (max 12)\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors], </u></b></mark></color>Clash Power +6 and deal +100% damage\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], Clash Power +6 and deal -90% damage instead\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [CantChangeTarget]\n[WhenUse]\n- Siła starcia +2 <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na celu</u></b></mark></color> (maks. 12)\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma efekt [IntenseColors]:</u></b></mark></color> siła starcia +6, obrażenia +100%\n· Jeśli cel ma efekt [IntenseColors] i <color=#ff6000><mark=#ff000040><b><u>wyposażoną umiejętność obronną:</u></b></mark></color> zamiast tego siła starcia +6, obrażenia -90%\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
220. [Umiejętność wroga [142204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [142204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 코인 재사용 (최대 2회)\n- 합 패배 후 적중 시, 대신 이 코인 재사용 (최대 1회)\n- 대상이 수비 스킬 장착 시, 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reuse this Coin (max 2 times)\n- On Hit after losing a Clash, Reuse this Coin (max once instead)\n- Does not trigger if target has equipped Defense Skills
   PL: [OnSucceedAttack] Ponowne użycie tej monety (maks. 2 razy)\n- Przy trafieniu po przegranym starciu: zamiast tego ponowne użycie tej monety (maks. 1 raz)\n- Nie działa, gdy cel ma wyposażoną umiejętność obronną
222. [Umiejętność wroga [142204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [142204] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 214 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [142301] (ulepszenie 1) — nazwa] 원색 처리
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].name
   limit: do 50 znaków
   EN: Embellish with Primary Colors
   PL: Kolory Podstawowe
225. [Umiejętność wroga [142301] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Sinking], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc końcowa +1 za każde 6 sumy efektów [Laceration] i [Sinking] celu (maks. 2)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
226. [Umiejętność wroga [142301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 2
227. [Umiejętność wroga [142301] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [142301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
229. [Umiejętność wroga [142301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [142302] (ulepszenie 1) — nazwa] 격렬한 덧칠
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].name
   limit: do 40 znaków
   EN: Impassioned Overpainting
   PL: Gwałtowne Zamalowanie
231. [Umiejętność wroga [142302] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].desc
   (powtórzenie elementu 211 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [142302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2
233. [Umiejętność wroga [142302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Umiejętność wroga [142302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [142302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [142302] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BearClawWound] 2 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142302].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność wroga [142303] (ulepszenie 1) — nazwa] 야수파 - 포악한 전개
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].name
   limit: do 50 znaków
   EN: Le Fauvisme - Déchaînement Brutal
   PL: Fowizm - Brutalne Rozwinięcie
238. [Umiejętność wroga [142303] (ulepszenie 1) — opis] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 4)\n[WhenUse] 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수가 3개 이상이면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Laceration], [Sinking], [WhenUse], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 4)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has 3+ types of negative effect,</u></b></mark></color> convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Deal -75% damage\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc końcowa +1 za każde 6 sumy efektów [Laceration] i [Sinking] celu (maks. 4)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma co najmniej 3 negatywne efekty,</u></b></mark></color> wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia -75%\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
239. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
240. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWound] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BearClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] Inflict 3 [BearClawWound]
   PL: [OnSucceedAttack] Nakłada: [BearClawWound] 3
241. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
242. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWound] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 3 [EagleClawWound]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWound] 3
243. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [142303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BoldBrushstrokes] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 217 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność wroga [142304] (ulepszenie 1) — nazwa] 영감의 전율
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].name
   limit: do 40 znaków
   EN: The Thrill of Inspiration
   PL: Dreszcz Natchnienia
246. [Umiejętność wroga [142304] (ulepszenie 1) — opis] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 효과로 부여하는 [BearClawWound], [EagleClawWound] 수치가 1/3으로 감소 (소수점 올림)\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [WinDuel], [DefeatDuel], [BearClawWound], [EagleClawWound], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [Sinking] = 침잠 / Sinking
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] Final Power +1 and deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6 and 60% respectively)\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on each target (max 60% against each target)\n[DefeatDuel]\n- Deal -75% damage\n- Inflict 2/3 less Stacks of [BearClawWound] and [EagleClawWound] with this Skill's effect (rounded up)\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Z tą umiejętnością można wejść w starcie niezależnie od szybkości\n[WhenUse] Moc końcowa +1 i obrażenia +10% <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na głównym celu</u></b></mark></color> (maks. odpowiednio 6 i 60%)\n[WinDuel]\n- Obrażenia +10% <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na danym celu</u></b></mark></color> (maks. 60%, liczone osobno dla każdego celu)\n[DefeatDuel]\n- Obrażenia -75%\n- Wartości [BearClawWound], [EagleClawWound] nakładane przez tę umiejętność maleją do 1/3 (z zaokrągleniem w górę)\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
247. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration] and +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3, [Laceration] (licznik +3)
249. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking] and +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +3)
250. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BearClawWound] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [BearClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 9 [BearClawWound]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [BearClawWound] 9</u></b></mark></color>
251. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[EagleClawWound] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [EagleClawWound]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Inflict 9 [EagleClawWound]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Nakłada: [EagleClawWound] 9</u></b></mark></color>
252. [Umiejętność wroga [142304] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BoldBrushstrokes] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 217 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność wroga [142305] (ulepszenie 1) — nazwa] 당신의 피부 아래 맥동하는 붉은 색감을 거칠게.
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].name
   limit: do 70 znaków
   EN: Burst Forth the Pulsing Crimson under Your Skin.
   PL: Wyzwolę dziko czerwień pulsującą pod twoją skórą.
254. [Umiejętność wroga [142305] (ulepszenie 1) — opis] [WideAreaRampage]\n[IntenseColors]를 보유한 대상을 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음 (합 가능 수비 제외)\n속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1 (최대 6)\n- 메인 타겟에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 피해량 +100%\n(대상 별로 판정)\n· 타겟 중 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착한 대상</u></b></mark></color>에게는, 대신 피해량 -90%\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- [AttackDmgDown] 5, [Paralysis] 5 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].desc
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [IntenseColors], [WhenUse], [WinDuel], [DefeatDuel], [AttackDmgDown], [Paralysis], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IntenseColors] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackDmgDown] = 피해량 감소 / Damage Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking …
   EN: [WideAreaRampage]\nPrioritizes targets that have [IntenseColors]\nThis Skill does not trigger Defense Skills (excluding Clashable Guard)\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has [IntenseColors],</u></b></mark></color> Clash Power +6\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors],</u></b></mark></color> deal +100% damage (against each target separately)\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], deal -90% damage instead\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on target</u></b></mark></color> (max 60%, against each target separately)\n[DefeatDuel]\n- Gain 5 [AttackDmgDown] and 5 [Paralysis]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target\n[EndSkill] End this turn
   PL: [WideAreaRampage]\nWybiera najpierw cele z efektem [IntenseColors]\nNie uruchamia umiejętności obronnych celów (poza obroną podejmującą starcie)\nZ tą umiejętnością można wejść w starcie niezależnie od szybkości\n[WhenUse]\n- Moc końcowa +1 <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na głównym celu</u></b></mark></color> (maks. 6)\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [IntenseColors]:</u></b></mark></color> siła starcia +6\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma efekt [IntenseColors]:</u></b></mark></color> obrażenia +100%\n(liczone osobno dla każdego celu)\n· Na cele z efektem [IntenseColors] i <color=#ff6000><mark=#ff000040><b><u>wyposażoną umiejętnością obronną</u></b></mark></color> zamiast tego obrażenia -90%\n[WinDuel]\n- Obrażenia +10% <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na danym celu</u></b></mark></color> (maks. 60%, liczone osobno dla każdego celu)\n[DefeatDuel]\n- Zyskuje: [AttackDmgDown] 5, [Paralysis] 5\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje\n[EndSkill] Kończy tę turę
255. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
259. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
263. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność wroga [142305] (ulepszenie 1) — moneta 5, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>이 코인은 모든 대상에게 적중</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>
   EN: <color=#ff6000><mark=#ff000040><b><u>This Coin hits all targets</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Ta moneta trafia wszystkie cele</u></b></mark></color>
265. [Umiejętność wroga [500604] (ulepszenie 1) — nazwa] 크리틱
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].name
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [500604] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse]\n- 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 합 위력 +2 (최대 12)\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>아군 야수파 스튜던트 1명당</u></b></mark></color> 피해량 +12.5% (최대 50%)\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6, 피해량 +200%\n· 대상이 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color> 대신 합 위력 +6, 피해량 -90%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [WhenUse], [IntenseColors], [Sinking], [DefeatDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [IntenseColors] = 강렬한 색채 / Palette Vibrante; [Sinking] = 침잠 / Sinking; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CantChangeTarget]\n[WhenUse]\n- Clash Power +2 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on target (max 12)\n- Deal +12.5% damage <color=#ff6000><mark=#ff000040><b><u>for every allied Fauvist Student of the Ring</u></b></mark></color> on the field (max 50%)\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors], </u></b></mark></color>Clash Power +6 and deal +200% damage\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], Clash Power +6 and deal -90% damage; instead. Damage from this Skill does not Stagger the target; On Hit, does not trigger [Sinking] effects on the target\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [CantChangeTarget]\n[WhenUse]\n- Siła starcia +2 <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na celu</u></b></mark></color> (maks. 12)\n- Obrażenia +12,5% <color=#ff6000><mark=#ff000040><b><u>za każdego sojuszniczego Studenta fowizmu na polu walki</u></b></mark></color> (maks. 50%)\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma efekt [IntenseColors]:</u></b></mark></color> siła starcia +6, obrażenia +200%\n· Jeśli cel ma efekt [IntenseColors] i <color=#ff6000><mark=#ff000040><b><u>wyposażoną umiejętność obronną:</u></b></mark></color> zamiast tego siła starcia +6, obrażenia -90%. Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
267. [Umiejętność wroga [500604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [500604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 코인 재사용 (최대 2회)\n- 합 패배 후 적중 시, 대신 이 코인 재사용 (최대 1회)\n- 대상이 수비 스킬 장착 시, 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność wroga [500604] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność wroga [500604] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 214 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [500704] (ulepszenie 1) — nazwa] 영감의 전율
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność wroga [500704] (ulepszenie 1) — opis] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 효과로 부여하는 [BearClawWound], [EagleClawWound] 수치가 1/3으로 감소 (소수점 올림)\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BearClawWound] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 250 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[EagleClawWound] 9 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [500704] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>[BoldBrushstrokes] 1 부여</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 217 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [500705] (ulepszenie 1) — nazwa] 당신의 피부 아래 맥동하는 붉은 색감을 거칠게.
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].name
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [500705] (ulepszenie 1) — opis] [WideAreaRampage]\n[IntenseColors]를 보유한 대상을 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음 (합 가능 수비 제외)\n속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1 (최대 6)\n- 메인 타겟에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 피해량 +200%\n(대상 별로 판정)\n· 타겟 중 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착한 대상</u></b></mark></color>에게는, 대신 피해량 -90%\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- [AttackDmgDown] 5, [Paralysis] 5 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].desc
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [IntenseColors], [WhenUse], [WinDuel], [DefeatDuel], [AttackDmgDown], [Paralysis], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IntenseColors] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackDmgDown] = 피해량 감소 / Damage Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking …
   EN: [WideAreaRampage]\nPrioritizes targets that have [IntenseColors]\nThis Skill does not trigger Defense Skills (excluding Clashable Guard)\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has [IntenseColors],</u></b></mark></color> Clash Power +6\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors],</u></b></mark></color> deal +200% damage (against each target separately)\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], deal -90% damage instead\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on target</u></b></mark></color> (max 60%, against each target separately)\n[DefeatDuel]\n- Gain 5 [AttackDmgDown] and 5 [Paralysis]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target\n[EndSkill] End this turn
   PL: [WideAreaRampage]\nWybiera najpierw cele z efektem [IntenseColors]\nNie uruchamia umiejętności obronnych celów (poza obroną podejmującą starcie)\nZ tą umiejętnością można wejść w starcie niezależnie od szybkości\n[WhenUse]\n- Moc końcowa +1 <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na głównym celu</u></b></mark></color> (maks. 6)\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli główny cel ma efekt [IntenseColors]:</u></b></mark></color> siła starcia +6\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli cel ma efekt [IntenseColors]:</u></b></mark></color> obrażenia +200%\n(liczone osobno dla każdego celu)\n· Na cele z efektem [IntenseColors] i <color=#ff6000><mark=#ff000040><b><u>wyposażoną umiejętnością obronną</u></b></mark></color> zamiast tego obrażenia -90%\n[WinDuel]\n- Obrażenia +10% <color=#ff6000><mark=#ff000040><b><u>za każdy negatywny efekt na danym celu</u></b></mark></color> (maks. 60%, liczone osobno dla każdego celu)\n[DefeatDuel]\n- Zyskuje: [AttackDmgDown] 5, [Paralysis] 5\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje\n[EndSkill] Kończy tę turę
281. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 258 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [500705] (ulepszenie 1) — moneta 5, efekt 2 — opis] <color=#ff6000><mark=#ff000040><b><u>이 코인은 모든 대상에게 적중</u></b></mark></color>
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [twth] Umiejętności wrogów / Anomalii — Skills_Enemy-twth
- grupa rozdziału/trybu: `twth` · plik: `Skills_Enemy-twth.json`

291. [Umiejętność wroga [9104301] (ulepszenie 1) — nazwa] 야만스러운 타격
   źródło: Skills_Enemy-twth.json :: dataList[id=9104301].levelList[level=1].name
   limit: do 40 znaków
   EN: Wildstroke
   PL: Barbarzyński Cios
292. [Umiejętność wroga [9104301] (ulepszenie 1) — opis] [WhenUse] 대상에게 [BearClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-twth.json :: dataList[id=9104301].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BearClawWound], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target does not have [BearClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1
   PL: [WhenUse] Jeśli cel nie ma efektu [BearClawWound]: siła starcia +1\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 6: moc monety +1
293. [Umiejętność wroga [9104301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [9104301] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [9104302] (ulepszenie 1) — nazwa] 신속한 데생
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].name
   limit: do 40 znaków
   EN: Dessin Rapide
   PL: Szybki Szkic
296. [Umiejętność wroga [9104302] (ulepszenie 1) — opis] [WhenUse] 대상에게 [BearClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BearClawWound], [Laceration], [Sinking], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target does not have [BearClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] If target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] Jeśli cel nie ma efektu [BearClawWound]: siła starcia +1\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli Rozdarta Barwa celu wynosi co najmniej 5, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
297. [Umiejętność wroga [9104302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność wroga [9104302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [9104302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność wroga [9104303] (ulepszenie 1) — nazwa] 야수파 - 칠하고 펼쳐내기
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].name
   limit: do 50 znaków
   EN: Le Fauvisme - Paint and Unfurl
   PL: Fowizm - Nałożyć i Rozpostrzeć
301. [Umiejętność wroga [9104303] (ulepszenie 1) — opis] 대상의 찢긴 색채 3당, 피해량 +10% (최대 30%)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 체력이 50% 미만이거나, 대상의 찢긴 색채가 5 이상이면, 3코인이 추가되며 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Sinking], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +10% damage for every 3 Mauled Color on target (max 30%)\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, use Coin 3 an additional time and convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Obrażenia +10% za każde 3 punkty Rozdartej Barwy celu (maks. 30%)\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli własne HP jest poniżej 50% lub Rozdarta Barwa celu wynosi co najmniej 5: dodatkowe użycie 3. monety, a wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
302. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
303. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [9104303] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [BearClawWound] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [9104304] (ulepszenie 1) — nazwa] 덧댐
   źródło: Skills_Enemy-twth.json :: dataList[id=9104304].levelList[level=1].name
   limit: do 40 znaków
   EN: Gusset
   PL: Łata
310. [Umiejętność wroga [9104304] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상에게 [BearClawWound]가 있으면 최종 위력 +2
   źródło: Skills_Enemy-twth.json :: dataList[id=9104304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [BearClawWound]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [DuelCounter]\n[WhenUse] If target has [BearClawWound], Final Power +2
   PL: [DuelCounter]\n[WhenUse] Jeśli cel ma efekt [BearClawWound]: moc końcowa +2
311. [Umiejętność wroga [9104304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [9104401] (ulepszenie 1) — nazwa] 야만스러운 타격
   źródło: Skills_Enemy-twth.json :: dataList[id=9104401].levelList[level=1].name
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [9104401] (ulepszenie 1) — opis] [WhenUse] 대상에게 [BearClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-twth.json :: dataList[id=9104401].levelList[level=1].desc
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność wroga [9104401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [9104401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Umiejętność wroga [9104402] (ulepszenie 1) — nazwa] 신속한 데생
   źródło: Skills_Enemy-twth.json :: dataList[id=9104402].levelList[level=1].name
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność wroga [9104402] (ulepszenie 1) — opis] [WhenUse] 대상에게 [BearClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104402].levelList[level=1].desc
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [9104402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [9104402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność wroga [9104402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność wroga [9104403] (ulepszenie 1) — nazwa] 야수파 - 칠하고 펼쳐내기
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].name
   (powtórzenie elementu 300 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [9104403] (ulepszenie 1) — opis] 대상의 찢긴 색채 3당, 피해량 +10% (최대 30%)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 체력이 50% 미만이거나, 대상의 찢긴 색채가 5 이상이면, 3코인이 추가되며 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].desc
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [9104403] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [BearClawWound] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104403].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [9104404] (ulepszenie 1) — nazwa] 덧댐
   źródło: Skills_Enemy-twth.json :: dataList[id=9104404].levelList[level=1].name
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Umiejętność wroga [9104404] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상에게 [BearClawWound]가 있으면 최종 위력 +2
   źródło: Skills_Enemy-twth.json :: dataList[id=9104404].levelList[level=1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność wroga [9104404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [9104501] (ulepszenie 1) — nazwa] 작품 준비
   źródło: Skills_Enemy-twth.json :: dataList[id=9104501].levelList[level=1].name
   limit: do 40 znaków
   EN: Artwork Preparation
   PL: Przygotowanie Dzieła
334. [Umiejętność wroga [9104501] (ulepszenie 1) — opis] [WhenUse] 대상에게 [EagleClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-twth.json :: dataList[id=9104501].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EagleClawWound], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target does not have [EagleClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1
   PL: [WhenUse] Jeśli cel nie ma efektu [EagleClawWound]: siła starcia +1\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 6: moc monety +1
335. [Umiejętność wroga [9104501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Umiejętność wroga [9104501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Umiejętność wroga [9104502] (ulepszenie 1) — nazwa] 신속한 표현
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].name
   limit: do 40 znaków
   EN: Brisk Expression
   PL: Błyskawiczna Ekspresja
338. [Umiejętność wroga [9104502] (ulepszenie 1) — opis] [WhenUse] 대상에게 [EagleClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EagleClawWound], [Laceration], [Sinking], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target does not have [EagleClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] If target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] Jeśli cel nie ma efektu [EagleClawWound]: siła starcia +1\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli Rozdarta Barwa celu wynosi co najmniej 5, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
339. [Umiejętność wroga [9104502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
340. [Umiejętność wroga [9104502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Umiejętność wroga [9104502] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신에게 [Agility]이 있다면 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] If this unit has [Agility], Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli ma efekt [Agility], ponowne użycie tej monety (1 raz na umiejętność)
342. [Umiejętność wroga [9104503] (ulepszenie 1) — nazwa] 작업 마무리
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].name
   limit: do 40 znaków
   EN: Finishing Touch
   PL: Ostatnie Poprawki
343. [Umiejętność wroga [9104503] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 체력이 50% 미만이거나 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Sinking], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] Moc monety +1 za każde 6 sumy efektów [Laceration] i [Sinking] celu (maks. 2)\n[WhenUse] Jeśli własne HP jest poniżej 50% lub Rozdarta Barwa celu wynosi co najmniej 5, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
344. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [9104503] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 자신에게 [Agility]이 있다면 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Umiejętność wroga [9104504] (ulepszenie 1) — nazwa] 부분 수정
   źródło: Skills_Enemy-twth.json :: dataList[id=9104504].levelList[level=1].name
   limit: do 40 znaków
   EN: Partial Rework
   PL: Częściowa Poprawka
352. [Umiejętność wroga [9104504] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상에게 [EagleClawWound]가 있으면 합 위력 +2
   źródło: Skills_Enemy-twth.json :: dataList[id=9104504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [EagleClawWound]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [DuelCounter]\n[WhenUse] If target has [EagleClawWound], Clash Power +2
   PL: [DuelCounter]\n[WhenUse] Jeśli cel ma efekt [EagleClawWound]: siła starcia +2
353. [Umiejętność wroga [9104504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [9104504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [9104601] (ulepszenie 1) — nazwa] 작품 준비
   źródło: Skills_Enemy-twth.json :: dataList[id=9104601].levelList[level=1].name
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [9104601] (ulepszenie 1) — opis] [WhenUse] 대상에게 [EagleClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-twth.json :: dataList[id=9104601].levelList[level=1].desc
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [9104601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
358. [Umiejętność wroga [9104601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [9104602] (ulepszenie 1) — nazwa] 신속한 표현
   źródło: Skills_Enemy-twth.json :: dataList[id=9104602].levelList[level=1].name
   (powtórzenie elementu 337 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [9104602] (ulepszenie 1) — opis] [WhenUse] 대상에게 [EagleClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104602].levelList[level=1].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Umiejętność wroga [9104602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [9104602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Umiejętność wroga [9104602] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신에게 [Agility]이 있다면 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-twth.json :: dataList[id=9104602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [9104603] (ulepszenie 1) — nazwa] 작업 마무리
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].name
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [9104603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 체력이 50% 미만이거나 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].desc
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność wroga [9104603] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 자신에게 [Agility]이 있다면 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-twth.json :: dataList[id=9104603].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [9104604] (ulepszenie 1) — nazwa] 부분 수정
   źródło: Skills_Enemy-twth.json :: dataList[id=9104604].levelList[level=1].name
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [9104604] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상에게 [EagleClawWound]가 있으면 합 위력 +2
   źródło: Skills_Enemy-twth.json :: dataList[id=9104604].levelList[level=1].desc
   (powtórzenie elementu 352 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Umiejętność wroga [9104604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [9104604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [EagleClawWound] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9104604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność wroga [9103401] (ulepszenie 1) — nazwa] 목표 포착
   źródło: Skills_Enemy-twth.json :: dataList[id=9103401].levelList[level=1].name
   limit: do 40 znaków
   EN: Target Sighted
   PL: Namierzono Cel
378. [Umiejętność wroga [9103401] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +10%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103401].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +10% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +1, obrażenia +10%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, ostatnia moneta tej umiejętności zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
379. [Umiejętność wroga [9103401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Umiejętność wroga [9103401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Umiejętność wroga [9103402] (ulepszenie 1) — nazwa] 지령이 향하는 곳
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].name
   limit: do 50 znaków
   EN: To Where the Prescript Points
   PL: Tam, gdzie wskazuje Nakaz
382. [Umiejętność wroga [9103402] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +20% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +1, obrażenia +20%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 3)\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, ostatnia moneta tej umiejętności zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +3)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
383. [Umiejętność wroga [9103402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
384. [Umiejętność wroga [9103402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Umiejętność wroga [9103402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [9103403] (ulepszenie 1) — nazwa] 지령 수행
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].name
   limit: do 40 znaków
   EN: Undertake Prescript
   PL: Wykonanie Nakazu
387. [Umiejętność wroga [9103403] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +2, 피해량 +25%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BlessingOfIndexPrescriptEnemy]가 3 이상이면, 코인 위력 +1\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 4 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +2 and deal +25% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 3+ [BlessingOfIndexPrescriptEnemy], Coin Power +1\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert all Coins of this Skill into [SuperCoin]\n[WhenUse] Gain 4 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +2, obrażenia +25%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 3)\n[WhenUse] Jeśli [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 3: moc monety +1\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 4, [Breath] (licznik +3)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
388. [Umiejętność wroga [9103403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [9103403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Umiejętność wroga [9103403] (ulepszenie 1) — moneta 3, efekt 1 — opis] 자신의 [BlessingOfIndexPrescriptEnemy] 1당 피해량 +5% (최대 45%)
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Deal +5% damage for every [BlessingOfIndexPrescriptEnemy] on self (max 45%)
   PL: Obrażenia +5% za każdy punkt efektu [BlessingOfIndexPrescriptEnemy] na sobie (maks. 45%)
391. [Umiejętność wroga [9103403] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +2)
392. [Umiejętność wroga [9103501] (ulepszenie 1) — nazwa] 목표 포착
   źródło: Skills_Enemy-twth.json :: dataList[id=9103501].levelList[level=1].name
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Umiejętność wroga [9103501] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +10%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103501].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +10% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 1 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +1, obrażenia +10%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, ostatnia moneta tej umiejętności zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +3)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
394. [Umiejętność wroga [9103501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [9103501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9103501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1, [Sinking] (licznik +2)
396. [Umiejętność wroga [9103502] (ulepszenie 1) — nazwa] 지령이 향하는 곳
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].name
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Umiejętność wroga [9103502] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 4 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +20% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 4 [Breath] and +2 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +1, obrażenia +20%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 3)\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, ostatnia moneta tej umiejętności zmienia się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 4, [Breath] (licznik +2)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
398. [Umiejętność wroga [9103502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Umiejętność wroga [9103502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność wroga [9103502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 395 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
401. [Umiejętność wroga [9103503] (ulepszenie 1) — nazwa] 지령 수행
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].name
   (powtórzenie elementu 386 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność wroga [9103503] (ulepszenie 1) — opis] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +2, 피해량 +25%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BlessingOfIndexPrescriptEnemy]가 3 이상이면, 코인 위력 +1\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 4 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToPersonality], [Breath], [Sinking], [WhenUse], [BlessingOfIndexPrescriptEnemy], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +2 and deal +25% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 3+ [BlessingOfIndexPrescriptEnemy], Coin Power +1\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert all Coins of this Skill into [SuperCoin]\n[WhenUse] Gain 3 [Breath] and +4 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Jeśli cel ma efekt [IndexPrescriptTargetToPersonality]: siła starcia +2, obrażenia +25%\nMoc końcowa +1 za każde 6 sumy efektu [Breath] na sobie i [Sinking] celu (maks. 3)\n[WhenUse] Jeśli [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 3: moc monety +1\n[WhenUse] Jeśli cel ma efekt [IndexPrescriptTargetToPersonality] lub [BlessingOfIndexPrescriptEnemy] wynosi co najmniej 6, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +4)\n[DefeatDuel]\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu efekt [Sinking] celu się nie aktywuje
403. [Umiejętność wroga [9103503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Umiejętność wroga [9103503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [Umiejętność wroga [9103503] (ulepszenie 1) — moneta 3, efekt 1 — opis] 자신의 [BlessingOfIndexPrescriptEnemy] 1당 피해량 +5% (최대 45%)
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Umiejętność wroga [9103503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +3)

## [twth] Pasywka wroga: Passives_Abnormality-twth
- plik gry: `Passives_Abnormality-twth.json`

407. [[twth] Pasywka wroga [142201] — nazwa] 약지 야수파 도슨트
   źródło: Passives_Abnormality-twth.json :: dataList[id=142201].name
   limit: do 40 znaków
   EN: The Ring's Docent of Fauvism
   PL: Docent Fowizmu Serdecznego Palca
408. [[twth] Pasywka wroga [142201] — opis] 턴 시작 시 아군 약지 야수파 스튜던트 1명당 <color=#ff6000><mark=#ff000040><b><u>[Protection] 2 얻음</u></b></mark></color>\n- 이번 전투에서 ‘크리틱’을 사용하였다면 이후 턴부터는 효과가 강화되어, 대신 [Protection] 2 얻고 정신력 5 회복\n(정신력이 -15 미만이면, 정신력 회복 효과가 2배로 적용)\n- 아군 약지 야수파 스튜던트가 없으면, 대신 [Vulnerable] 2 얻고 정신력 0까지 감소\n\n공격 가중치가 1인 스킬로 피격받기 직전에 다른 아군 스튜던트가 있으면,\n대상이 <color=#ff6000><mark=#ff000040><b><u>공격을 대신 받도록 함 (턴당 2회, 조력자 제외)</u></b></mark></color>\n\n‘크리틱’을 사용한 턴 종료 시 이번 전투에서 사망한 아군 약지 야수파 스튜던트가 있으면, 그 자리를 <color=#ff6000><mark=#ff000040><b><u>동일한 스튜던트를 불러와 다시 채움</u></b></mark></color>\n- 이 효과로 등장한 스튜던트는 매턴 시작 시, 이번 전투 동안 사망한 아군 수만큼 [Vulnerable], [AttackDown] 얻음 (각각 최대 10)
   źródło: Passives_Abnormality-twth.json :: dataList[id=142201].desc
   limit: do 1130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection], [Vulnerable], [AttackDown]
   znaczenie tagów: [Protection] = 보호 / Protection; [Vulnerable] = 취약 / Fragile; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 2 [Protection]</u></b></mark></color> for every allied Fauvist Student of the Ring\n- If this unit used "Critique" in this Encounter, gain 2 [Protection] and heal 5 SP instead starting from the next turn\n(At lower than -15 SP, double the SP-healing effect)\n- If there are no allied Fauvist Students of the Ring, gain 2 [Vulnerable] and reduce this unit's SP down to 0 instead\n\nImmediately Before Getting Hit by a Skill that has 1 Atk Weight, if there is an allied Student of the Ring, <color=#ff6000><mark=#ff000040><b><u>have the said unit take the attack instead (2 times per turn, excluding Assist Units)</u></b></mark></color>\n\nTurn End of the turn this unit used "Critique": If an allied Fauvist Student of the Ring was defeated in this Encounter, <color=#ff6000><mark=#ff000040><b><u>refill its vacancy with the same Student unit</u></b></mark></color>\n- Every Turn Start: The Student that refilled the vacancy due to this effect gains (# of allies defeated in this Encounter) [Vulnerable] and [AttackDown] (max 10 each)
   PL: Na początku tury za każdego sojuszniczego Studenta fowizmu Serdecznego Palca <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Protection] 2</u></b></mark></color>\n- Po użyciu w tej walce ‘Krytyki’ efekt od następnych tur się wzmacnia: zamiast tego zyskuje: [Protection] 2 i odzyskuje 5 pkt Poczytalności\n(przy Poczytalności poniżej -15 odzyskiwanie Poczytalności jest podwojone)\n- Bez sojuszniczych Studentów fowizmu Serdecznego Palca: zamiast tego zyskuje: [Vulnerable] 2, a Poczytalność spada do 0\n\nTuż przed przyjęciem ciosu od umiejętności z wagą ataku 1, gdy jest inny sojuszniczy Student,\nprzyjmuje on atak <color=#ff6000><mark=#ff000040><b><u>zamiast tej jednostki (2 razy na turę, bez jednostek wsparcia)</u></b></mark></color>\n\nNa koniec tury, w której użyto ‘Krytyki’, jeśli w tej walce zginął sojuszniczy Student fowizmu Serdecznego Palca, na zwolnione miejsce <color=#ff6000><mark=#ff000040><b><u>przywołuje ponownie tego samego Studenta</u></b></mark></color>\n- Przywołany w ten sposób Student na początku każdej tury zyskuje: [Vulnerable], [AttackDown] o wartości równej liczbie sojuszników poległych w tej walce (maks. po 10)
409. [[twth] Pasywka wroga [142201] — podsumowanie] 피격받기 직전, 다른 아군 스튜던트가 공격 대신 받게 함
   źródło: Passives_Abnormality-twth.json :: dataList[id=142201].summary
   limit: do 120 znaków
   EN: Immediately before getting hit, force an allied Student to take the hit instead
   PL: Tuż przed ciosem inny sojuszniczy Student przyjmuje atak za tę jednostkę
410. [[twth] Pasywka wroga [142202] — nazwa] 지도 편달
   źródło: Passives_Abnormality-twth.json :: dataList[id=142202].name
   limit: do 40 znaków
   EN: Mentorship
   PL: Opieka Mentorska
411. [[twth] Pasywka wroga [142202] — opis] 턴 시작 시 아군 약지 야수파 스튜던트에게\n각 대상이 생존한 턴 수(현재 턴 포함)만큼\n[AttackUp], [DefenseUp]를 무작위로 섞어 부여 (최대 5)\n\n흐트러진 아군 스튜던트가 있으면, <color=#ff6000><mark=#ff000040><b><u>턴 종료 시 대상의 흐트러짐을 해제</u></b></mark></color>\n- 이 효과로 흐트러짐이 해제된 스튜던트는 다음 턴에 한하여 모든 공격 내성과 속성 내성이 취약으로 변경됨\n\n패닉 상태인 스튜던트가 있으면, 턴 종료 시 대상의 정신력을 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=142202].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Turn Start: Randomly apply [AttackUp] and [DefenseUp] to allied Fauvist Students of the Ring equal to the number of turns (including the current turn) each unit has survived, respectively (max 5)\n\nTurn End: If an allied Student is Staggered, <color=#ff6000><mark=#ff000040><b><u>recover them from Stagger</u></b></mark></color>\n- All Attack Type and Affinity Resistance for the Students who recovered from Stagger due to this effect becomes "Fatal" for the next turn\n\nTurn End: If a Student is in Panic, heal their SP up to 45
   PL: Na początku tury nakłada na sojuszniczych Studentów fowizmu Serdecznego Palca\nlosowo rozdzielone [AttackUp], [DefenseUp] o łącznej wartości równej\nliczbie tur, które dany Student przeżył (wliczając bieżącą) (maks. 5)\n\nJeśli któryś sojuszniczy Student jest przełamany, <color=#ff6000><mark=#ff000040><b><u>na koniec tury wyprowadza go z przełamania</u></b></mark></color>\n- Student wyprowadzony w ten sposób z przełamania ma w następnej turze Podatność we wszystkich odpornościach na typy ataku i typy grzechów\n\nJeśli któryś Student wpadł w panikę, na koniec tury przywraca mu Poczytalność do 45
412. [[twth] Pasywka wroga [142203] — nazwa] 야수파 - 야성적인 색채
   źródło: Passives_Abnormality-twth.json :: dataList[id=142203].name
   limit: do 50 znaków
   EN: Le Fauvisme - Couleurs Sauvages
   PL: Fowizm - Dzikie Barwy
413. [[twth] Pasywka wroga [142203] — opis] 전투 종료 시 [BearClawWound], [EagleClawWound], [BoldBrushstrokes]를\n전부 보유한 수감자에게 <color=#ff6000><mark=#ff000040><b><u>다음 턴에 [IntenseColors] 1 부여</u></b></mark></color>\n- 대상이 보유한 [BearClawWound], [EagleClawWound]가\n각각 3/6/9 이상이면, 대신 2/3/4 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=142203].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BearClawWound], [EagleClawWound], [BoldBrushstrokes], [IntenseColors]
   znaczenie tagów: [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [BoldBrushstrokes] = 과감한 터치 / Touche Hardie; [IntenseColors] = 강렬한 색채 / Palette Vibrante
   EN: Combat End: <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [IntenseColors] next turn</u></b></mark></color> to Sinners that have [BearClawWound], [EagleClawWound], and [BoldBrushstrokes] simultaneously\n- If target has 3+/6+/9+ [BearClawWound] and [EagleClawWound] each, inflict 2/3/4 [IntenseColors] instead (amount inflicted is based on the effect that has the least Stack)
   PL: Na koniec walki na Grzeszników, którzy mają jednocześnie\n[BearClawWound], [EagleClawWound], [BoldBrushstrokes], <color=#ff6000><mark=#ff000040><b><u>nakłada na następną turę: [IntenseColors] 1</u></b></mark></color>\n- Jeśli [BearClawWound], [EagleClawWound] celu\nwynoszą po co najmniej 3/6/9, zamiast tego nakłada 2/3/4
414. [[twth] Pasywka wroga [142203] — podsumowanie] 강렬한 색채 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=142203].summary
   limit: do 120 znaków
   EN: Inflict Palette Vibrante
   PL: Nakłada Palette Vibrante
415. [[twth] Pasywka wroga [142203] — tekst klimatyczny] ‘동물의 생김새에는 저마다의 목적이 있죠. 그중에서도 우리가 야수라 부르는 것들이 가지는 야성을 깨워내고 표출해내는 것이 바로 야수파입니다.’
   źródło: Passives_Abnormality-twth.json :: dataList[id=142203].flavor
   limit: do 240 znaków
   EN: 'Intrinsic in the outward appearance of each animal is a distinct purpose. And we les Fauves are the ones who awaken and express the ferity of those that we call wild beasts among them.'
   PL: ‘Każde zwierzę ma wygląd stworzony do własnego celu. Zwłaszcza te, które nazywamy bestiami. Fowizm to właśnie budzenie i uzewnętrznianie tej drzemiącej w nich dzikości.’
416. [[twth] Pasywka wroga [142204] — nazwa] 인생이 담긴 야수탈
   źródło: Passives_Abnormality-twth.json :: dataList[id=142204].name
   limit: do 50 znaków
   EN: Casque de Fauve - Empreinte Vitale
   PL: Maska Bestii z Odciskiem Życia
417. [[twth] Pasywka wroga [142204] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 20으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 70% 이하면, 페이즈 변경</u></b></mark></color>\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- 해당 턴 시작 시, [FaubismWolfMask] 얻고 정신력 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=142204].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PanicChangeLock], [FaubismWolfMask]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [FaubismWolfMask] = 야수파 - 마스크 드 루 / Le Fauvisme - Masque de Loup
   EN: Gain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 20\n\n<color=#ff6000><mark=#ff000040><b><u>At 70%- HP, gain a new pattern</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit\n- First Turn Start of the new pattern: Gain [FaubismWolfMask] and heal up to 45 SP
   PL: Działa efekt [PanicChangeLock],\na na koniec tury w stanie paniki Poczytalność zmienia się na 20\n\n<color=#ff6000><mark=#ff000040><b><u>Gdy HP wynosi 70% lub mniej, następuje zmiana fazy</u></b></mark></color>\n- Znikają wszystkie efekty poza własnymi efektami specjalnymi\n- Na początku tej tury zyskuje: [FaubismWolfMask] i odzyskuje Poczytalność do 45
418. [[twth] Pasywka wroga [142301] — nazwa] 약지 야수파 도슨트 루포
   źródło: Passives_Abnormality-twth.json :: dataList[id=142301].name
   limit: do 70 znaków
   EN: Rufo, a Docent of The Ring's School of Fauvism
   PL: Rufo, przewodnik po fowizmie Serdecznego Palca
419. [[twth] Pasywka wroga [142301] — opis] 강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +15\n\n일방 공격으로 받는 피해량 -30%\n일방 공격으로 가하는 피해량 +30%\n- 해당 슬롯의 [Aggro]가 2 이상이면, 수치 1당 이 효과로 증가하는 피해량이 5%씩 감소 (최소 0%)\n\n합 패배 시, [AttackDmgUp] 1 얻음 (턴당 최대 5)\n- 턴 종료 시 또는 스킬을 사용하여 수감자에게 공격 적중 시, 해당 스킬의 공격 종료 시점에 이 효과로 얻은 [AttackDmgUp]가 소멸됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=142301].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [Aggro], [AttackDmgUp]
   znaczenie tagów: [Aggro] = 도발치 / Aggro; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: In the turn this unit uses a powerful attack, Min & Max Speed +15\n\nTake -30% damage from Unopposed Attacks\nDeal +30% damage with Unopposed Attacks\n- If the Slot targeted by this unit's Unopposed Attack has 2+ [Aggro], reduce the increased damage from this effect by 5% per [Aggro] Stack (min 0%)\n\nOn Clash Lose, gain 1 [AttackDmgUp] (5 per turn)\n- At Turn End, or at Attack End of a Skill that hit a Sinner, the [AttackDmgUp] effect gained with this effect expires
   PL: W turach, w których używany jest potężny atak, min. i maks. szybkość +15\n\nObrażenia otrzymywane z ataków jednostronnych -30%\nObrażenia zadawane atakiem jednostronnym +30%\n- Jeśli [Aggro] danego slotu wynosi co najmniej 2, za każdy punkt wzrost obrażeń z tego efektu maleje o 5% (min. 0%)\n\nPo przegranym starciu zyskuje: [AttackDmgUp] 1 (maks. 5 na turę)\n- [AttackDmgUp] z tego efektu znika na koniec tury albo po ataku umiejętnością, która trafia Grzesznika
420. [[twth] Pasywka wroga [142301] — podsumowanie] 일방 공격으로 받는 피해량 감소, 일방 공격으로 가하는 피해량 증가\n합 패배 시, 피해량 증가 얻음
   źródło: Passives_Abnormality-twth.json :: dataList[id=142301].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take less damage and deal more damage with Unopposed Attacks\nOn Clash Lose, gain Damage Up
   PL: Mniejsze obrażenia z ataków jednostronnych, większe zadawane atakiem jednostronnym\nPo przegranym starciu zyskuje Wzrost Obrażeń
421. [[twth] Pasywka wroga [142302] — nazwa] 야수파 - 마스크 드 루 : 일깨워지는 야성
   źródło: Passives_Abnormality-twth.json :: dataList[id=142302].name
   limit: do 80 znaków
   EN: Le Fauvisme - Masque de Loup : Résurgence de la Sauvagerie
   PL: Fowizm - Masque de Loup : Przebudzenie Dzikości
422. [[twth] Pasywka wroga [142302] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>[Protection] 8 얻음</u></b></mark></color>\n- 보유한 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수만큼</u></b></mark></color> 턴 시작 시 획득하는 수치가 2 감소\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 2 얻는 효과</u></b></mark></color>로 변경됨\n\n스킬 코인으로 <color=#ff6000><mark=#ff000040><b><u>피격받을 때마다 방어 레벨이 1씩 증가</u></b></mark></color> (턴당 최대 20)\n- 턴 종료 시, 이 효과로 얻은 방어 레벨이 소멸됨\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 스킬 코인으로 피격받을 때마다 <color=#ff6000><mark=#ff000040><b><u>방어 레벨이 1씩 감소</u></b></mark></color>하는 효과로 변경됨 (최대 20, 해당 턴 종료 시 효과 소멸됨)
   źródło: Passives_Abnormality-twth.json :: dataList[id=142302].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection], [Vulnerable]
   znaczenie tagów: [Protection] = 보호 / Protection; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 8 [Protection]</u></b></mark></color>\n- Gain 2 fewer [Protection] at Turn Start <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on this unit</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, gain 2 [Vulnerable] from this effect instead</u></b></mark></color> for the next turn\n\n<color=#ff6000><mark=#ff000040><b><u>Gain 1 Defense Level each time this unit is hit</u></b></mark></color> by a Skill Coin (max 20 per turn)\n- Turn End: Defense Level gained due to this effect expires\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, lose 1 Defense Level each time this unit is hit by a Skill Coin instead</u></b></mark></color> for the next turn (max 20; expires at Turn End)
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Protection] 8</u></b></mark></color>\n- Ten zysk maleje o 2 za każdy <color=#ff6000><mark=#ff000040><b><u>negatywny efekt na sobie</u></b></mark></color>\n- ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’ <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu</u></b></mark></color> w następnej turze zamiast tego <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Vulnerable] 2</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Po każdym ciosie monetą umiejętności poziom obrony +1</u></b></mark></color> (maks. 20 na turę)\n- Ten poziom obrony znika na koniec tury\n- ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’ <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu</u></b></mark></color> w następnej turze po każdym ciosie monetą umiejętności <color=#ff6000><mark=#ff000040><b><u>poziom obrony -1</u></b></mark></color> (maks. 20, znika na koniec tej tury)
423. [[twth] Pasywka wroga [142302] — podsumowanie] 피격 시, 방어 레벨이 증가\n이전 턴에 특정 스킬 합 패배 시, 대신 방어 레벨이 감소
   źródło: Passives_Abnormality-twth.json :: dataList[id=142302].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit, gain Defense Level\nIf this unit lost a Clash using a certain Skill, lose Defense Level instead
   PL: Po przyjęciu ciosu poziom obrony rośnie\nPo przegranym starciu z określoną umiejętnością w poprzedniej turze poziom obrony zamiast tego maleje
424. [[twth] Pasywka wroga [142303] — nazwa] 야수파 - 야성적인 색채
   źródło: Passives_Abnormality-twth.json :: dataList[id=142303].name
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [[twth] Pasywka wroga [142303] — opis] 전투 종료 시 [BearClawWound], [EagleClawWound], [BoldBrushstrokes]를\n전부 보유한 수감자에게 <color=#ff6000><mark=#ff000040><b><u>다음 턴에 [IntenseColors] 1 부여</u></b></mark></color>\n- 대상이 보유한 [BearClawWound], [EagleClawWound]가\n각각 3/6/9 이상이면, 대신 2/3/4 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=142303].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [[twth] Pasywka wroga [142303] — podsumowanie] 강렬한 색채 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=142303].summary
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [[twth] Pasywka wroga [142303] — tekst klimatyczny] ‘동물의 생김새에는 저마다의 목적이 있죠. 그중에서도 우리가 야수라 부르는 것들이 가지는 야성을 깨워내고 표출해내는 것이 바로 야수파입니다.’
   źródło: Passives_Abnormality-twth.json :: dataList[id=142303].flavor
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [[twth] Pasywka wroga [142304] — nazwa] 야수파 - 물감 주입 극한치
   źródło: Passives_Abnormality-twth.json :: dataList[id=142304].name
   limit: do 60 znaków
   EN: Le Fauvisme - Maximum Paint Tolerance Dose
   PL: Fowizm - Graniczna Dawka Farby
429. [[twth] Pasywka wroga [142304] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 35% 이하</u></b></mark></color>면, <color=#ff6000><mark=#ff000040><b><u>[FaubismWolfMask]가\n[FaubismWolfMaskBlooded]로 변경되고 정신력 45까지 회복</u></b></mark></color>
   źródło: Passives_Abnormality-twth.json :: dataList[id=142304].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PanicChangeLock], [FaubismWolfMask], [FaubismWolfMaskBlooded]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [FaubismWolfMask] = 야수파 - 마스크 드 루 / Le Fauvisme - Masque de Loup; [FaubismWolfMaskBlooded] = 야수파 - 마스크 드 루 앙상글랑테 / Le Fauvisme - Masque de Loup Ensanglanté
   EN: Gain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 30\n\n<color=#ff6000><mark=#ff000040><b><u>At 35%- HP, convert [FaubismWolfMask] into [FaubismWolfMaskBlooded], and heal up to 45 SP</u></b></mark></color>
   PL: [PanicChangeLock]\nNa koniec tury w panice: Poczytalność 30\n\n<color=#ff6000><mark=#ff000040><b><u>Przy HP do 35%</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>[FaubismWolfMask] →\n[FaubismWolfMaskBlooded], Poczytalność 45</u></b></mark></color>
430. [[twth] Pasywka wroga [142401] — nazwa] 예술의 흔적
   źródło: Passives_Abnormality-twth.json :: dataList[id=142401].name
   limit: do 40 znaków
   EN: Remnant of Art
   PL: Ślad Sztuki
431. [[twth] Pasywka wroga [142401] — opis] 사망 시, 가장 적은 수량의 E.G.O 자원 +2
   źródło: Passives_Abnormality-twth.json :: dataList[id=142401].desc
   limit: do 120 znaków
   EN: On death, give +2 E.G.O resource of the least-owned Affinity
   PL: Po śmierci +2 zasoby E.G.O najrzadszego typu
432. [[twth] Pasywka wroga [142401] — podsumowanie] 사망 시, E.G.O 자원 획득
   źródło: Passives_Abnormality-twth.json :: dataList[id=142401].summary
   limit: do 120 znaków
   EN: Give E.G.O resource on death
   PL: Po śmierci: zdobywa zasoby E.G.O
433. [[twth] Pasywka wroga [500601] — nazwa] 사영전투
   źródło: Passives_Abnormality-twth.json :: dataList[id=500601].name
   limit: do 40 znaków
   EN: Reflectrial
   PL: Bój Odbić
434. [[twth] Pasywka wroga [500601] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500601].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 10
   PL: Gdy liczba starć z tym samym celem osiągnie 10, siła starcia losowo rośnie lub maleje o (liczba starć/10) (z zaokrągleniem w dół)\n\nMoc efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] kumuluje się do 30, a licznik do 10
435. [[twth] Pasywka wroga [500602] — nazwa] 약지 야수파 도슨트
   źródło: Passives_Abnormality-twth.json :: dataList[id=500602].name
   (powtórzenie elementu 407 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [[twth] Pasywka wroga [500602] — opis] 턴 시작 시 아군 약지 야수파 스튜던트 1명당 <color=#ff6000><mark=#ff000040><b><u>[Protection] 2 얻음</u></b></mark></color>\n- 이번 전투에서 ‘크리틱’을 사용하였다면 이후 턴부터는 효과가 강화되어, 대신 [Protection] 2 얻고 정신력 5 회복\n(정신력이 -15 미만이면, 정신력 회복 효과가 2배로 적용)\n- 아군 약지 야수파 스튜던트가 없으면, 대신 [Vulnerable] 2 얻고 정신력 0까지 감소\n\n공격 가중치가 1인 스킬로 피격받기 직전에 다른 아군 스튜던트가 있으면,\n대상에게 <color=#ff6000><mark=#ff000040><b><u>[Protection] 2를 부여하고 대상이 공격을 대신 받도록 함 (턴당 2회)</u></b></mark></color>\n\n‘크리틱’을 사용한 턴 종료 시 이번 전투에서 사망한 아군 약지 야수파 스튜던트가 있으면, 그 자리를 <color=#ff6000><mark=#ff000040><b><u>동일한 스튜던트를 불러와 다시 채움</u></b></mark></color>\n- 이 효과로 등장한 스튜던트는 매턴 시작 시, 이번 전투 동안 사망한 아군 수만큼 [Vulnerable], [AttackDown] 얻음 (각각 최대 10)
   źródło: Passives_Abnormality-twth.json :: dataList[id=500602].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection], [Vulnerable], [AttackDown]
   znaczenie tagów: [Protection] = 보호 / Protection; [Vulnerable] = 취약 / Fragile; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 2 [Protection]</u></b></mark></color> for every allied Fauvist Student of the Ring\n- If this unit used "Critique" in this Encounter, gain 2 [Protection] and heal 5 SP instead starting from the next turn\n(At lower than -15 SP, double the SP-healing effect)\n- If there are no allied Fauvist Students of the Ring, gain 2 [Vulnerable] and reduce this unit's SP down to 0 instead\n\nImmediately Before Getting Hit by a Skill that has 1 Atk Weight, if there is an allied Student of the Ring, <color=#ff6000><mark=#ff000040><b><u>apply 2 [Protection] on that unit; then, have the said unit take the attack instead (2 times per turn)</u></b></mark></color>\n\nTurn End of the turn this unit used "Critique": If an allied Fauvist Student of the Ring was defeated in this Encounter, <color=#ff6000><mark=#ff000040><b><u>refill its vacancy with the same Student unit</u></b></mark></color>\n- Every Turn Start: The Student that refilled the vacancy due to this effect gains (# of allies defeated in this Encounter) [Vulnerable] and [AttackDown] (max 10 each)
   PL: Na początku tury za każdego sojuszniczego Studenta fowizmu Serdecznego Palca <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Protection] 2</u></b></mark></color>\n- Po użyciu w tej walce ‘Krytyki’ efekt od następnych tur się wzmacnia: zamiast tego zyskuje: [Protection] 2 i odzyskuje 5 pkt Poczytalności\n(przy Poczytalności poniżej -15 odzyskiwanie Poczytalności jest podwojone)\n- Bez sojuszniczych Studentów fowizmu Serdecznego Palca: zamiast tego zyskuje: [Vulnerable] 2, a Poczytalność spada do 0\n\nTuż przed przyjęciem ciosu od umiejętności z wagą ataku 1, gdy jest inny sojuszniczy Student,\n<color=#ff6000><mark=#ff000040><b><u>nakłada na niego: [Protection] 2 i każe mu przyjąć atak zamiast siebie (2 razy na turę)</u></b></mark></color>\n\nNa koniec tury, w której użyto ‘Krytyki’, jeśli w tej walce zginął sojuszniczy Student fowizmu Serdecznego Palca, na zwolnione miejsce <color=#ff6000><mark=#ff000040><b><u>przywołuje ponownie tego samego Studenta</u></b></mark></color>\n- Przywołany w ten sposób Student na początku każdej tury zyskuje: [Vulnerable], [AttackDown] o wartości równej liczbie sojuszników poległych w tej walce (maks. po 10)
437. [[twth] Pasywka wroga [500602] — podsumowanie] 피격받기 직전, 다른 아군 스튜던트가 공격 대신 받게 함
   źródło: Passives_Abnormality-twth.json :: dataList[id=500602].summary
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [[twth] Pasywka wroga [500603] — nazwa] 지도 편달
   źródło: Passives_Abnormality-twth.json :: dataList[id=500603].name
   (powtórzenie elementu 410 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [[twth] Pasywka wroga [500603] — opis] 턴 시작 시 아군 약지 야수파 스튜던트에게\n각 대상이 생존한 턴 수(현재 턴 포함)만큼\n[AttackUp], [DefenseUp]를 무작위로 섞어 부여 (최대 5)\n\n흐트러진 아군 스튜던트가 있으면, <color=#ff6000><mark=#ff000040><b><u>턴 종료 시 대상의 흐트러짐을 해제</u></b></mark></color>\n- 이 효과로 흐트러짐이 해제된 스튜던트는 다음 턴에 한하여 모든 공격 내성과 속성 내성이 취약으로 변경됨\n\n패닉 상태인 스튜던트가 있으면, 턴 종료 시 대상의 정신력을 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=500603].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [[twth] Pasywka wroga [500604] — nazwa] 야수파 - 야성적인 색채
   źródło: Passives_Abnormality-twth.json :: dataList[id=500604].name
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [[twth] Pasywka wroga [500604] — opis] 전투 종료 시 [BearClawWound], [EagleClawWound], [BoldBrushstrokes]를\n전부 보유한 수감자에게 <color=#ff6000><mark=#ff000040><b><u>다음 턴에 [IntenseColors] 1 부여</u></b></mark></color>\n- 대상이 보유한 [BearClawWound], [EagleClawWound]가\n각각 3/6/9 이상이면, 대신 2/3/4 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=500604].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [[twth] Pasywka wroga [500604] — podsumowanie] 강렬한 색채 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=500604].summary
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [[twth] Pasywka wroga [500604] — tekst klimatyczny] ‘동물의 생김새에는 저마다의 목적이 있죠. 그중에서도 우리가 야수라 부르는 것들이 가지는 야성을 깨워내고 표출해내는 것이 바로 야수파입니다.’
   źródło: Passives_Abnormality-twth.json :: dataList[id=500604].flavor
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [[twth] Pasywka wroga [500605] — nazwa] 인생이 담긴 야수탈
   źródło: Passives_Abnormality-twth.json :: dataList[id=500605].name
   (powtórzenie elementu 416 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [[twth] Pasywka wroga [500605] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 70% 이하면, 페이즈 변경</u></b></mark></color>\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- 전장에 있는 모든 수감자에게 <color=#ff6000><mark=#ff000040><b><u>[Laceration] 8, [Laceration] 횟수 8, [Sinking] 8, [Sinking] 횟수 8</u></b></mark></color> 부여\n- 해당 턴 시작 시, [FaubismWolfMask] 얻고 정신력 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=500605].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PanicChangeLock], [Laceration], [Sinking], [FaubismWolfMask]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [FaubismWolfMask] = 야수파 - 마스크 드 루 / Le Fauvisme - Masque de Loup
   EN: Gain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 45\n\n<color=#ff6000><mark=#ff000040><b><u>At 70%- HP, gain a new pattern</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit\n- Inflict <color=#ff6000><mark=#ff000040><b><u>8 [Laceration], +8 [Laceration] Count, 8 [Sinking], and +8 [Sinking] Count</u></b></mark></color> on all Sinners on the field\n- First Turn Start of the new pattern: Gain [FaubismWolfMask] and heal up to 45 SP
   PL: Działa efekt [PanicChangeLock],\na na koniec tury w stanie paniki Poczytalność zmienia się na 45\n\n<color=#ff6000><mark=#ff000040><b><u>Gdy HP wynosi 70% lub mniej, następuje zmiana fazy</u></b></mark></color>\n- Znikają wszystkie efekty poza własnymi efektami specjalnymi\n- Nakłada na wszystkich Grzeszników na polu walki: <color=#ff6000><mark=#ff000040><b><u>[Laceration] 8, [Laceration] (licznik +8), [Sinking] 8, [Sinking] (licznik +8)</u></b></mark></color>\n- Na początku tej tury zyskuje: [FaubismWolfMask] i odzyskuje Poczytalność do 45
446. [[twth] Pasywka wroga [500701] — nazwa] 사영전투
   źródło: Passives_Abnormality-twth.json :: dataList[id=500701].name
   (powtórzenie elementu 433 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [[twth] Pasywka wroga [500701] — opis] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500701].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [[twth] Pasywka wroga [500702] — nazwa] 약지 야수파 도슨트 루포
   źródło: Passives_Abnormality-twth.json :: dataList[id=500702].name
   (powtórzenie elementu 418 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [[twth] Pasywka wroga [500702] — opis] 강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +15\n\n일방 공격으로 받는 피해량 -50%\n일방 공격으로 가하는 피해량 +50%\n- 해당 슬롯의 [Aggro]가 2 이상이면, 수치 1당 이 효과로 증가하는 피해량이 5%씩 감소 (최소 0%)\n\n합 패배 시, [AttackDmgUp] 1 얻음 (턴당 최대 5)\n- 턴 종료 시 또는 스킬을 사용하여 수감자에게 공격 적중 시, 해당 스킬의 공격 종료 시점에 이 효과로 얻은 [AttackDmgUp]가 소멸됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500702].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [Aggro], [AttackDmgUp]
   znaczenie tagów: [Aggro] = 도발치 / Aggro; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: In the turn this unit uses a powerful attack, Min & Max Speed +15\n\nTake -50% damage from Unopposed Attacks\nDeal +50% damage with Unopposed Attacks\n- If the Slot targeted by this unit's Unopposed Attack has 2+ [Aggro], reduce the increased damage from this effect by 5% per [Aggro] Stack (min 0%)\n\nOn Clash Lose, gain 1 [AttackDmgUp] (5 per turn)\n- At Turn End, or at Attack End of a Skill that hit a Sinner, the [AttackDmgUp] effect gained with this effect expires
   PL: W turach, w których używany jest potężny atak, min. i maks. szybkość +15\n\nObrażenia otrzymywane z ataków jednostronnych -50%\nObrażenia zadawane atakiem jednostronnym +50%\n- Jeśli [Aggro] danego slotu wynosi co najmniej 2, za każdy punkt wzrost obrażeń z tego efektu maleje o 5% (min. 0%)\n\nPo przegranym starciu zyskuje: [AttackDmgUp] 1 (maks. 5 na turę)\n- [AttackDmgUp] z tego efektu znika na koniec tury albo po ataku umiejętnością, która trafia Grzesznika
450. [[twth] Pasywka wroga [500702] — podsumowanie] 일방 공격으로 받는 피해량 감소, 일방 공격으로 가하는 피해량 증가\n합 패배 시, 피해량 증가 얻음
   źródło: Passives_Abnormality-twth.json :: dataList[id=500702].summary
   (powtórzenie elementu 420 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [[twth] Pasywka wroga [500703] — nazwa] 야수파 - 마스크 드 루 : 일깨워지는 야성
   źródło: Passives_Abnormality-twth.json :: dataList[id=500703].name
   (powtórzenie elementu 421 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [[twth] Pasywka wroga [500703] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>[Protection] 10 얻음</u></b></mark></color>\n- 보유한 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수만큼</u></b></mark></color> 턴 시작 시 획득하는 수치가 1 감소\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 2 얻는 효과</u></b></mark></color>로 변경됨\n\n스킬 코인으로 <color=#ff6000><mark=#ff000040><b><u>피격받을 때마다 방어 레벨이 1씩 증가</u></b></mark></color> (턴당 최대 20)\n- 턴 종료 시, 이 효과로 얻은 방어 레벨이 소멸됨\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 스킬 코인으로 피격받을 때마다 <color=#ff6000><mark=#ff000040><b><u>방어 레벨이 1씩 감소</u></b></mark></color>하는 효과로 변경됨 (최대 20, 해당 턴 종료 시 효과 소멸됨)
   źródło: Passives_Abnormality-twth.json :: dataList[id=500703].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection], [Vulnerable]
   znaczenie tagów: [Protection] = 보호 / Protection; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 10 [Protection]</u></b></mark></color>\n- Gain 1 fewer [Protection] at Turn Start <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on this unit</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, gain 2 [Vulnerable] from this effect instead</u></b></mark></color> for the next turn\n\n<color=#ff6000><mark=#ff000040><b><u>Gain 1 Defense Level each time this unit is hit</u></b></mark></color> by a Skill Coin (max 20 per turn)\n- Turn End: Defense Level gained due to this effect expires\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, lose 1 Defense Level each time this unit is hit by a Skill Coin instead</u></b></mark></color> for the next turn (max 20; expires at Turn End)
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Protection] 10</u></b></mark></color>\n- Ten zysk maleje o 1 za każdy <color=#ff6000><mark=#ff000040><b><u>negatywny efekt na sobie</u></b></mark></color>\n- ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’ <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu</u></b></mark></color> w następnej turze zamiast tego <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Vulnerable] 2</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Po każdym ciosie monetą umiejętności poziom obrony +1</u></b></mark></color> (maks. 20 na turę)\n- Ten poziom obrony znika na koniec tury\n- ‘Wyzwolę dziko czerwień pulsującą pod twoją skórą.’ <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu</u></b></mark></color> w następnej turze po każdym ciosie monetą umiejętności <color=#ff6000><mark=#ff000040><b><u>poziom obrony -1</u></b></mark></color> (maks. 20, znika na koniec tej tury)
453. [[twth] Pasywka wroga [500703] — podsumowanie] 피격 시, 방어 레벨이 증가\n이전 턴에 특정 스킬 합 패배 시, 대신 방어 레벨이 감소
   źródło: Passives_Abnormality-twth.json :: dataList[id=500703].summary
   (powtórzenie elementu 423 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [[twth] Pasywka wroga [500704] — nazwa] 야수파 - 야성적인 색채
   źródło: Passives_Abnormality-twth.json :: dataList[id=500704].name
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [[twth] Pasywka wroga [500704] — opis] 전투 종료 시 [BearClawWound], [EagleClawWound], [BoldBrushstrokes]를\n전부 보유한 수감자에게 <color=#ff6000><mark=#ff000040><b><u>다음 턴에 [IntenseColors] 1 부여</u></b></mark></color>\n- 대상이 보유한 [BearClawWound], [EagleClawWound]가\n각각 3/6/9 이상이면, 대신 2/3/4 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=500704].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [[twth] Pasywka wroga [500704] — podsumowanie] 강렬한 색채 부여
   źródło: Passives_Abnormality-twth.json :: dataList[id=500704].summary
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [[twth] Pasywka wroga [500704] — tekst klimatyczny] ‘동물의 생김새에는 저마다의 목적이 있죠. 그중에서도 우리가 야수라 부르는 것들이 가지는 야성을 깨워내고 표출해내는 것이 바로 야수파입니다.’
   źródło: Passives_Abnormality-twth.json :: dataList[id=500704].flavor
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [[twth] Pasywka wroga [500705] — nazwa] 야수파 - 물감 주입 극한치
   źródło: Passives_Abnormality-twth.json :: dataList[id=500705].name
   (powtórzenie elementu 428 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [[twth] Pasywka wroga [500705] — opis] [PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 35% 이하</u></b></mark></color>면, <color=#ff6000><mark=#ff000040><b><u>[FaubismWolfMask]가\n[FaubismWolfMaskBlooded]로 변경되고 정신력 45까지 회복</u></b></mark></color>
   źródło: Passives_Abnormality-twth.json :: dataList[id=500705].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PanicChangeLock], [FaubismWolfMask], [FaubismWolfMaskBlooded]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [FaubismWolfMask] = 야수파 - 마스크 드 루 / Le Fauvisme - Masque de Loup; [FaubismWolfMaskBlooded] = 야수파 - 마스크 드 루 앙상글랑테 / Le Fauvisme - Masque de Loup Ensanglanté
   EN: Gain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 45\n\n<color=#ff6000><mark=#ff000040><b><u>At 35%- HP, convert [FaubismWolfMask] into [FaubismWolfMaskBlooded], and heal up to 45 SP</u></b></mark></color>
   PL: [PanicChangeLock]\nNa koniec tury w panice: Poczytalność 45\n\n<color=#ff6000><mark=#ff000040><b><u>Przy HP do 35%</u></b></mark></color>: <color=#ff6000><mark=#ff000040><b><u>[FaubismWolfMask] →\n[FaubismWolfMaskBlooded], Poczytalność 45</u></b></mark></color>

## [twth] Pasywka wroga: Passives_Enemy-twth
- plik gry: `Passives_Enemy-twth.json`

460. [[twth] Pasywka wroga [9104301] — nazwa] 강렬한 원색 - 루주
   źródło: Passives_Enemy-twth.json :: dataList[id=9104301].name
   limit: do 50 znaków
   EN: Intense Primary Color - Rouge
   PL: Intensywny Kolor Podstawowy - Rouge
461. [[twth] Pasywka wroga [9104301] — opis] 공격 적중 전 대상에게 [Laceration]이 없었으면, 대상의 [Laceration] 횟수 3 증가 (적 별로 턴당 1회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104301].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Before hitting, if target does not have [Laceration], inflict +3 [Laceration] Count (once per turn per enemy)
   PL: Jeśli przed trafieniem atakiem cel nie miał efektu [Laceration], nakłada: [Laceration] (licznik +3) (1 raz na turę na wroga)
462. [[twth] Pasywka wroga [9104302] — nazwa] 야수파 - 마스크 드 시앵
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].name
   limit: do 50 znaków
   EN: Le Fauvisme - Masque de Chien
   PL: Fowizm - Masque De Chien
463. [[twth] Pasywka wroga [9104302] — opis] 적에게 스킬 적중 시 대상에게 [BearClawWound] 1 부여\n\n[BearClawWound]를 4 부여 할 때마다, 다음 턴에 [Enhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [BearClawWound], [Enhancement]
   znaczenie tagów: [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: On Hit with a Skill, inflict 1 [BearClawWound]\n\nGain 1 [Enhancement] next turn for every 4 [BearClawWound] inflicted (2 times per turn)
   PL: Przy trafieniu wroga umiejętnością nakłada: [BearClawWound] 1\n\nZa każde nałożone 4 [BearClawWound] zyskuje na następną turę: [Enhancement] 1 (2 razy na turę)
464. [[twth] Pasywka wroga [9104302] — tekst klimatyczny] “시작은 하나의 동물로.”\n“점차 예술과 야성을 탐구해 갈수록, 그 위에 다른 짐승을 더해가죠.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].flavor
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The first step is always but a single animal."\n\n"And with every quest for art and ferity, another beast is layered atop the previous specimen.'"
   PL: “Zaczyna się od jednego zwierzęcia.”\n“Im dalej zgłębia się sztukę i dzikość, tym więcej innych bestii nakłada się na to pierwsze.”
465. [[twth] Pasywka wroga [9104303] — nazwa] 차오르는 영감
   źródło: Passives_Enemy-twth.json :: dataList[id=9104303].name
   limit: do 40 znaków
   EN: Welling Inspiration
   PL: Wzbierające Natchnienie
466. [[twth] Pasywka wroga [9104303] — opis] 자신 혹은 아군이 피격 시 다음 턴에 [AttackUp] 1 얻음 (스킬당 1회, 턴당 최대 3)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104303].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When this unit or an ally is hit, gain 1 [AttackUp] next turn (once per Skill, 3 times per turn)
   PL: Po przyjęciu ciosu przez siebie lub sojusznika zyskuje na nast. turę: [AttackUp] 1 (1 raz na umiejętność, maks. 3 na turę)
467. [[twth] Pasywka wroga [9104304] — nazwa] 마지막 붓질
   źródło: Passives_Enemy-twth.json :: dataList[id=9104304].name
   limit: do 40 znaków
   EN: Final Brushstroke
   PL: Ostatnie Pociągnięcie Pędzla
468. [[twth] Pasywka wroga [9104304] — opis] 사망 시, 무작위 적 2명에게 [BearClawWound] 3 부여
   źródło: Passives_Enemy-twth.json :: dataList[id=9104304].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BearClawWound]
   znaczenie tagów: [BearClawWound] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: When this unit is killed, inflict 3 [BearClawWound] on 2 random enemies
   PL: Po śmierci nakłada na 2 losowych wrogów: [BearClawWound] 3
469. [[twth] Pasywka wroga [9104501] — nazwa] 강렬한 원색 - 블뢰
   źródło: Passives_Enemy-twth.json :: dataList[id=9104501].name
   limit: do 40 znaków
   EN: Intense Primary Color - Bleu
   PL: Intensywny Kolor Podstawowy - Bleu
470. [[twth] Pasywka wroga [9104501] — opis] 공격 적중 전 대상에게 [Sinking]이 없었으면, 대상의 [Sinking] 횟수 3 증가 (적 별로 턴당 1회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104501].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Before hitting, if target does not have [Sinking], inflict +3 [Sinking] Count (once per turn per enemy)
   PL: Jeśli przed trafieniem atakiem cel nie miał efektu [Sinking], nakłada: [Sinking] (licznik +3) (1 raz na turę na wroga)
471. [[twth] Pasywka wroga [9104502] — nazwa] 야수파 - 마스크 드 셰브르-이부
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].name
   limit: do 50 znaków
   EN: Le Fauvisme - Masque de Chèvre-Hibou
   PL: Fowizm - Masque de Chèvre-Hibou
472. [[twth] Pasywka wroga [9104502] — opis] 적에게 스킬 적중 시 대상에게 [EagleClawWound] 1 부여\n- 자신에게 [Agility]이 있으면 [EagleClawWound] 부여량 +1\n\n[EagleClawWound]를 4 부여 할 때마다, 다음 턴에 [Agility] 1 얻음 (턴당 2회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [EagleClawWound], [Agility]
   znaczenie tagów: [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [Agility] = 신속 / Haste
   EN: On Hit with a Skill, inflict 1 [EagleClawWound]\n- If this unit has [Agility], inflict 1 additional [EagleClawWound]\n\nGain 1 [Agility] next turn for every 4 [EagleClawWound] inflicted (2 times per turn)
   PL: Przy trafieniu wroga umiejętnością nakłada: [EagleClawWound] 1\n- Jeśli ma efekt [Agility]: nakładana wartość [EagleClawWound] +1\n\nZa każde nałożone 4 [EagleClawWound] zyskuje na następną turę: [Agility] 1 (2 razy na turę)
473. [[twth] Pasywka wroga [9104502] — tekst klimatyczny] “자신만의 고유한 정체성을 드러내는 하나의 야수. 저희는 그 야수를 예술의 기본으로 삼고 자부심을 품습니다. 그러니 야수파 안에서 특정 짐승이 유행한다고 해서, 자신의 정체성이 되는 야수를 바꾸진 않죠.”\n”하지만 간혹 그 정체성을 휙휙 바꿔가며 줏대 없이 야수를 갈아타는 놈들도 있다던데… 흠.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].flavor
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "There are beasts that fall in and out of vogue within the School of Fauvism, yes—but a true artist must take fierce pride in that single animal as the underdrawing which best represents their unique self."\n\n"Despite this wisdom, however, there are some who flit from beast to beast, as though the self is nothing more than a costume to be worn and discarded... Hm"
   PL: “Jedna bestia, która ujawnia twoją niepowtarzalną tożsamość. Czynimy z niej fundament sztuki i nosimy ją z dumą. Dlatego nawet gdy w fowizmie któreś zwierzę robi się modne, nie zmieniamy bestii, która jest naszą tożsamością.”\n”Słyszy się jednak, że są i tacy bez kręgosłupa, co przebierają w tożsamościach, przeskakując z bestii na bestię… Hm.”
474. [[twth] Pasywka wroga [9104503] — nazwa] 재빠른 표현
   źródło: Passives_Enemy-twth.json :: dataList[id=9104503].name
   limit: do 40 znaków
   EN: Alacritous Expression
   PL: Żwawa Ekspresja
475. [[twth] Pasywka wroga [9104503] — opis] 대상보다 속도가 빠르면, 합 위력 +1
   źródło: Passives_Enemy-twth.json :: dataList[id=9104503].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Clash Power +1
   PL: Przy szybkości wyższej niż u celu: siła starcia +1
476. [[twth] Pasywka wroga [9104504] — nazwa] 마지막 붓질
   źródło: Passives_Enemy-twth.json :: dataList[id=9104504].name
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [[twth] Pasywka wroga [9104504] — opis] 사망 시, 무작위 적 2명에게 [EagleClawWound] 3 부여
   źródło: Passives_Enemy-twth.json :: dataList[id=9104504].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EagleClawWound]
   znaczenie tagów: [EagleClawWound] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: When this unit is killed, inflict 3 [EagleClawWound] on 2 random enemies
   PL: Po śmierci nakłada na 2 losowych wrogów: [EagleClawWound] 3
478. [[twth] Pasywka wroga [9103401] — nazwa] 쪽지로 전해진 지령
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].name
   limit: do 50 znaków
   EN: Prescript Delivered on Paper Slips
   PL: Nakaz Przekazany na Karteczkach
479. [[twth] Pasywka wroga [9103401] — opis] 턴 시작 시\n- 자신의 [BlessingOfIndexPrescriptEnemy] 수치에 따라 [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] 얻음 \n- 무작위 수감자 1명에게 [IndexPrescriptTargetToPersonality] 부여\n(집중 전투일 경우, 우선 공격함)
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [IndexPrescriptEnemy_0], [IndexPrescriptEnemy_1], [IndexPrescriptEnemy_2], [IndexPrescriptEnemy_3], [IndexPrescriptTargetToPersonality]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptEnemy_0] = 지령[쪽지] I / Prescript: [Paper Slip] I; [IndexPrescriptEnemy_1] = 지령[쪽지] II / Prescript: [Paper Slip] II; [IndexPrescriptEnemy_2] = 지령[쪽지] III / Prescript: [Paper Slip] III; [IndexPrescriptEnemy_3] = 지령[쪽지] IV / Prescript: [Paper Slip] IV; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index
   EN: Turn Start:\n- Gain [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] based on [BlessingOfIndexPrescriptEnemy] Stack on self\n- Inflict [IndexPrescriptTargetToPersonality] to a random Sinner (in Focused Encounters, attacks prioritize the Sinner that has [IndexPrescriptTargetToPersonality])
   PL: Na początku tury\n- Zależnie od wartości [BlessingOfIndexPrescriptEnemy] zyskuje: [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] \n- Nakłada na 1 losowego Grzesznika: [IndexPrescriptTargetToPersonality]\n(w skupionej walce atakuje go w pierwszej kolejności)
480. [[twth] Pasywka wroga [9103401] — tekst klimatyczny] “지령이 여러 방식으로 전달된다는 것을 아시는 분도 있을 겁니다.  그중에서 쪽지로 전달받는 지령이 가장 일반적이며, 이를 선호하는 사람들이 많습니다.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].flavor
   limit: do 220 znaków
   EN: "Some of you may already be aware that the Prescripts are delivered through various means. Of these, the Paper Slip is the most commonplace—and the most preferred by many."
   PL: “Niektórzy z państwa wiedzą zapewne, że Nakazy docierają na wiele sposobów.  Najpowszechniejsze są te na karteczkach i wielu ludzi właśnie takie woli.”
481. [[twth] Pasywka wroga [9103402] — nazwa] 지령의 뜻
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
482. [[twth] Pasywka wroga [9103402] — opis] 이번 턴에 [IndexPrescript_Base]을 수행했으면,\n턴 종료 시 정신력 5 회복, [BlessingOfIndexPrescriptEnemy] 2 얻음 (턴당 1회)\n- [IndexPrescriptEnemy_2]을 보유 중이거나 [IndexPrescript_Base] 수행 시 타겟에게\n[IndexPrescriptTargetToPersonality]이 있으면, 대신 정신력 10 회복, [BlessingOfIndexPrescriptEnemy] 3 얻음\n\n이번 턴에 [IndexPrescript_Base]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexEnemy] 10 얻음\n- [BlessingOfIndexPrescriptEnemy] 6 미만이면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음 \n- [BlessingOfIndexPrescriptEnemy] 9면, [KarmaOfIndexEnemy]를 얻지 않음
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescript_Base], [BlessingOfIndexPrescriptEnemy], [IndexPrescriptEnemy_2], [IndexPrescriptTargetToPersonality], [KarmaOfIndexEnemy]
   znaczenie tagów: [IndexPrescript_Base] = 지령 / Prescript; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptEnemy_2] = 지령[쪽지] III / Prescript: [Paper Slip] III; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [KarmaOfIndexEnemy] = 카르마 / Karmic Consequence
   EN: Turn End: If [IndexPrescript_Base] was executed this turn, heal 5 SP and gain 2 [BlessingOfIndexPrescriptEnemy] (once per turn)\n- If this unit has [IndexPrescriptEnemy_2], or if target has [IndexPrescriptTargetToPersonality] when this unit is executing [IndexPrescript_Base], heal 10 SP and gain 3 [BlessingOfIndexPrescriptEnemy] instead\n\nTurn End: If [IndexPrescript_Base] was not executed this turn, gain 10 [KarmaOfIndexEnemy]\n- At less than 6 [BlessingOfIndexPrescriptEnemy], gain 1 [BlessingOfIndexPrescriptEnemy]\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexEnemy]
   PL: Jeśli w tej turze wykonano [IndexPrescript_Base],\nna koniec tury odzyskuje 5 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptEnemy] 2 (1 raz na turę)\n- Jeśli ma efekt [IndexPrescriptEnemy_2] lub przy wykonaniu [IndexPrescript_Base] cel miał efekt\n[IndexPrescriptTargetToPersonality], zamiast tego odzyskuje 10 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptEnemy] 3\n\nJeśli w tej turze nie wykonano [IndexPrescript_Base],\nna koniec tury zyskuje: [KarmaOfIndexEnemy] 10\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 6, na koniec tury zyskuje: [BlessingOfIndexPrescriptEnemy] 1 \n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, nie zyskuje efektu [KarmaOfIndexEnemy]
483. [[twth] Pasywka wroga [9103402] — tekst klimatyczny] “그렇다면 지령의 전달 방식… 그 종류는 몇 가지나 있을까요? 그리고 여러 형태의 지령은 하나로부터 나오는 걸까요? 아니면 전달 방식마다 다른 주체가 존재하는 걸까요?”\n“그걸 탐구하는 것이 저희 검지 연구회가 하는 일입니다. 가입하시겠어요?”
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].flavor
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Then the question we must ask is: How many forms might the Prescripts take? Do they all flow from a single origin, or are there distinct entities behind each?"\n\n"Unraveling these mysteries is the purpose of the Society for the Research of the Index. Now, would you like to join us and explore the answers together?"
   PL: “A zatem sposoby przekazywania Nakazów… ile jest ich rodzajów? I czy Nakazy w tylu postaciach pochodzą z jednego źródła? A może za każdym sposobem stoi inny nadawca?”\n“Właśnie to bada nasze Koło Badawcze Wskaziciela. Zechcą państwo się zapisać?”
484. [[twth] Pasywka wroga [9103403] — nazwa] 수행자의 검
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].name
   limit: do 40 znaków
   EN: Proselyte's Blade
   PL: Ostrze Prozelity
485. [[twth] Pasywka wroga [9103403] — opis] [BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%\n\n[IndexPrescriptTargetToPersonality]을 보유한 대상에게 적중 시,\n[Breath] 1 얻고 [Sinking] 1 부여 (턴당 1회)\n- [BlessingOfIndexPrescriptEnemy] 3당, 턴당 발동 가능한 횟수 +1 (최대 2)
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [IndexPrescriptTargetToPersonality], [Breath], [Sinking]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking
   EN: Deal +2.5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] on self (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage against all targets instead\n\nOn Hit against [IndexPrescriptTargetToPersonality], gain 1 [Breath] and inflict 1 [Sinking] (once per turn)\n- Increases the number of times this effect can trigger per turn by 1 for every 3 [BlessingOfIndexPrescriptEnemy] (max 2)
   PL: Obrażenia zadawane celom z efektem [IndexPrescriptTargetToPersonality] +2,5% za każdy punkt efektu [BlessingOfIndexPrescriptEnemy] (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%\n\nPrzy trafieniu celu z efektem [IndexPrescriptTargetToPersonality]\nzyskuje: [Breath] 1 i nakłada: [Sinking] 1 (1 raz na turę)\n- Za każde 3 punkty efektu [BlessingOfIndexPrescriptEnemy] liczba aktywacji na turę +1 (maks. 2)
486. [[twth] Pasywka wroga [9103403] — tekst klimatyczny] 보잘것없어 보이는 평범한 검.\n이 검은 지령을 따라가며 수행하는 지령의 내용과 어디선가 나타나는 전령들의 도움, 그리고 대행자들의 사사를 통해 점차 개성을 가진 검으로 완성되어 간다.
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].flavor
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A modest blade, unassuming and unworthy of note.\nYet in following the Prescript—the fulfilling of its directives, the aid of Messengers that emerge from unseen places, the teachings of the Proxies—is it slowly perfected into a weapon imbued with a singular uniqueness.
   PL: Zwyczajny, niepozorny miecz.\nPodążając za Nakazami, dzięki ich treści, posłańcom zjawiającym się nie wiadomo skąd i naukom Pełnomocników, stopniowo staje się ostrzem o własnym charakterze.

## [walpu10] Wróg / część: Enemies-walpu10
- plik gry: `Enemies-walpu10.json`

487. [[walpu10] Wróg / część [1580] — nazwa] 살바도르
   źródło: Enemies-walpu10.json :: dataList[id=1580].name
   limit: do 40 znaków
   EN: Salvador
   PL: Salvador
488. [[walpu10] Wróg / część [1580] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1580].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
489. [[walpu10] Wróg / część [1581] — nazwa] 유나
   źródło: Enemies-walpu10.json :: dataList[id=1581].name
   limit: do 40 znaków
   EN: Yuna
   PL: Yuna
490. [[walpu10] Wróg / część [1581] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1581].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [[walpu10] Wróg / część [1582] — nazwa] 필립
   źródło: Enemies-walpu10.json :: dataList[id=1582].name
   limit: do 40 znaków
   EN: Philip
   PL: Philip
492. [[walpu10] Wróg / część [1582] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1582].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [[walpu10] Wróg / część [1583] — nazwa] 오스카
   źródło: Enemies-walpu10.json :: dataList[id=1583].name
   limit: do 40 znaków
   EN: Oscar
   PL: Oscar
494. [[walpu10] Wróg / część [1583] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1583].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [[walpu10] Wróg / część [1584] — nazwa] 파멜리
   źródło: Enemies-walpu10.json :: dataList[id=1584].name
   limit: do 40 znaków
   EN: Pameli
   PL: Pameli
496. [[walpu10] Wróg / część [1584] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1584].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [[walpu10] Wróg / część [1585] — nazwa] 파멜라
   źródło: Enemies-walpu10.json :: dataList[id=1585].name
   limit: do 40 znaków
   EN: Pamela
   PL: Pamela
498. [[walpu10] Wróg / część [1585] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1585].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [[walpu10] Wróg / część [1586] — nazwa] 필립
   źródło: Enemies-walpu10.json :: dataList[id=1586].name
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [[walpu10] Wróg / część [1586] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1586].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [[walpu10] Wróg / część [1587] — nazwa] 불안정 개화 E.G.O::밀랍날개
   źródło: Enemies-walpu10.json :: dataList[id=1587].name
   limit: do 60 znaków
   EN: Volatile Effloresced E.G.O::Waxen Pinion
   PL: Niestabilne Rozkwitłe E.G.O::Woskowe Skrzydło
502. [[walpu10] Wróg / część [1587] — opis] 본체
   źródło: Enemies-walpu10.json :: dataList[id=1587].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu10] Dymek bojowy: BattleSpeechBubbleDlg-walpu10
- plik gry: `BattleSpeechBubbleDlg-walpu10.json`

503. [[walpu10] Dymek bojowy [85SV-014] — opis] 살바도르 4스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-014].desc
   limit: do 120 znaków
   EN: 살바도르 4스킬
   PL: Salvador - Umiejętność 4
504. [[walpu10] Dymek bojowy [85SV-014] — kwestia] ...새벽녘.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-014].dlg
   limit: do 120 znaków
   EN: ... At the crack of dawn.
   PL: …Świt.
505. [[walpu10] Dymek bojowy [85SV-015] — opis] 살바도르 5스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-015].desc
   limit: do 120 znaków
   EN: 살바도르 5스킬
   PL: Salvador - Umiejętność 5
506. [[walpu10] Dymek bojowy [85SV-015] — kwestia] 곧, 여명이 찾아오겠지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-015].dlg
   limit: do 120 znaków
   EN: The sun will rise, soon.
   PL: Wkrótce nadejdzie brzask.
507. [[walpu10] Dymek bojowy [85SV-016] — opis] 살바도르가 새벽사무소 인원 원호 방어
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-016].desc
   limit: do 120 znaków
   EN: 살바도르가 새벽사무소 인원 원호 방어
   PL: Salvador osłania kogoś z Biura Jutrzenka
508. [[walpu10] Dymek bojowy [85SV-016] — kwestia] 이런건! 고참이 하는 거야.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-016].dlg
   limit: do 120 znaków
   EN: Hey! Leave this sort of thing to your seniors, got that?
   PL: Takie rzeczy! Zostaw staremu wyjadaczowi.
509. [[walpu10] Dymek bojowy [85SV-017] — opis] 살바도르가 새벽사무소 인원 원호 공격
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-017].desc
   limit: do 120 znaków
   EN: 살바도르가 새벽사무소 인원 원호 공격
   PL: Salvador: Atak Wspierający dla kogoś z Biura Jutrzenka
510. [[walpu10] Dymek bojowy [85SV-017] — kwestia] 핫… 역시 우리 사무소의 자랑이야.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-017].dlg
   limit: do 120 znaków
   EN: Heh... There's the pride of our Office.
   PL: Heh… Duma naszego biura.
511. [[walpu10] Dymek bojowy [85SV-018] — opis] 살바도르 - 턴 시작 시 5스킬 사용 조건 달성
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-018].desc
   limit: do 120 znaków
   EN: 살바도르 - 턴 시작 시 5스킬 사용 조건 달성
   PL: Salvador - spełniony na początku tury warunek użycia Umiejętności 5
512. [[walpu10] Dymek bojowy [85SV-018] — kwestia] 그냥 넘어갈 수 있다고 생각하지 말게나.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-018].dlg
   limit: do 120 znaków
   EN: Don't expect to get away scot-free.
   PL: Nie myśl, że ci się upiecze.
513. [[walpu10] Dymek bojowy [85SV-019] — opis] 살바도르 - 아군 유나 사망
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-019].desc
   limit: do 120 znaków
   EN: 살바도르 - 아군 유나 사망
   PL: Salvador - śmierć sojuszniczki Yuny
514. [[walpu10] Dymek bojowy [85SV-019] — kwestia] 유나 양, 지금껏 수고 많았네. 사무소 걱정은 말고 푹 쉬게나.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-019].dlg
   limit: do 120 znaków
   EN: Thank you for your service, Yuna. You can rest easy—our Office will be fine.
   PL: Panno Yuno, dziękuję ci za wszystko. O biuro się nie martw, odpocznij sobie.
515. [[walpu10] Dymek bojowy [85SV-020] — opis] 살바도르 - 아군 필립 사망(도주)
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-020].desc
   limit: do 120 znaków
   EN: 살바도르 - 아군 필립 사망(도주)
   PL: Salvador - śmierć (ucieczka) sojusznika Philipa
516. [[walpu10] Dymek bojowy [85SV-020] — kwestia] 아직 무리었던 것이겠지…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-020].dlg
   limit: do 120 znaków
   EN: I suppose it was still too much...
   PL: To jeszcze było dla niego za wiele…
517. [[walpu10] Dymek bojowy [85SV-021] — opis] 살바도르가 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-021].desc
   limit: do 120 znaków
   EN: 살바도르가 플레이어 처치
   PL: Salvador zabija gracza
518. [[walpu10] Dymek bojowy [85SV-021] — kwestia] 그대들의 용기에 심심한 경의를 표하지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-021].dlg
   limit: do 120 znaków
   EN: I pay much respect to your courage.
   PL: Składam głęboki hołd waszej odwadze.
519. [[walpu10] Dymek bojowy [85SV-023] — opis] 유나 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-023].desc
   limit: do 120 znaków
   EN: 유나 3스킬
   PL: Yuna - Umiejętność 3
520. [[walpu10] Dymek bojowy [85SV-023] — kwestia] 나비가 날개짓하듯.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-023].dlg
   limit: do 120 znaków
   EN: Like a butterfly beating its wings.
   PL: Jak trzepot skrzydeł motyla.
521. [[walpu10] Dymek bojowy [85SV-024_2] — opis] 유나 4스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-024_2].desc
   limit: do 120 znaków
   EN: 유나 4스킬
   PL: Yuna - Umiejętność 4
522. [[walpu10] Dymek bojowy [85SV-024_2] — kwestia] 전부 펼쳐낸 나비처럼.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-024_2].dlg
   limit: do 120 znaków
   EN: Like a butterfly unfurling its wings.
   PL: Jak motyl o rozpostartych skrzydłach.
523. [[walpu10] Dymek bojowy [85SV-024_3] — opis] 유나 4스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-024_3].desc
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [[walpu10] Dymek bojowy [85SV-024_3] — kwestia] 반응형 사출. 전부 조각내두죠.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-024_3].dlg
   limit: do 120 znaków
   EN: Reactive ejection. Sectioning every target into pieces.
   PL: Wyrzut reaktywny. Potnę wszystko na kawałki.
525. [[walpu10] Dymek bojowy [85SV-025] — opis] 유나가 새벽사무소 인원 원호 공격
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-025].desc
   limit: do 120 znaków
   EN: 유나가 새벽사무소 인원 원호 공격
   PL: Yuna: Atak Wspierający dla kogoś z Biura Jutrzenka
526. [[walpu10] Dymek bojowy [85SV-025] — kwestia] 제가 보태죠.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-025].dlg
   limit: do 120 znaków
   EN: Allow me to assist.
   PL: Dołożę się.
527. [[walpu10] Dymek bojowy [85SV-026] — opis] 유나 - 턴 시작 시 4스킬 사용 조건 달성
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-026].desc
   limit: do 120 znaków
   EN: 유나 - 턴 시작 시 4스킬 사용 조건 달성
   PL: Yuna - spełniony na początku tury warunek użycia Umiejętności 4
528. [[walpu10] Dymek bojowy [85SV-026] — kwestia] 상대가 공세를 시작하기 전에 저희부터 나서죠.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-026].dlg
   limit: do 120 znaków
   EN: Let's strike first before the opponents start attacking.
   PL: Ruszmy pierwsi, zanim przeciwnik zacznie natarcie.
529. [[walpu10] Dymek bojowy [85SV-027] — opis] 유나 - 아군 살바도르 사망
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-027].desc
   limit: do 120 znaków
   EN: 유나 - 아군 살바도르 사망
   PL: Yuna - śmierć sojusznika Salvadora
530. [[walpu10] Dymek bojowy [85SV-027] — kwestia] 필립과 사무소는 제가 책임질 테니… 편히 쉬세요, 영감님.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-027].dlg
   limit: do 120 znaków
   EN: I’ll take care of Philip and the Office for you... Rest in peace, gramps.
   PL: Zajmę się Philipem i biurem… Odpoczywaj w spokoju, dziadku.
531. [[walpu10] Dymek bojowy [85SV-028] — opis] 유나 - 아군 필립 사망(도주)
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-028].desc
   limit: do 120 znaków
   EN: 유나 - 아군 필립 사망(도주)
   PL: Yuna - śmierć (ucieczka) sojusznika Philipa
532. [[walpu10] Dymek bojowy [85SV-028] — kwestia] 그녀석 혼자서 잘 해낼 수 있어야 할텐데…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-028].dlg
   limit: do 120 znaków
   EN: I hope he can do fine by himself...
   PL: Oby ten dzieciak dał sobie radę sam…
533. [[walpu10] Dymek bojowy [85SV-029] — opis] 유나가 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-029].desc
   limit: do 120 znaków
   EN: 유나가 플레이어 처치
   PL: Yuna zabija gracza
534. [[walpu10] Dymek bojowy [85SV-029] — kwestia] 꽤 나쁘지 않은 실력이지만, 잘 이용하지 못 했네.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-029].dlg
   limit: do 120 znaków
   EN: You weren't too bad, but you couldn’t capitalize on your skills.
   PL: Całkiem niezłe umiejętności, tylko źle wykorzystane.
535. [[walpu10] Dymek bojowy [85SV-031] — opis] 필립 - 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-031].desc
   limit: do 120 znaków
   EN: 필립 - 3스킬
   PL: Philip - Umiejętność 3
536. [[walpu10] Dymek bojowy [85SV-031] — kwestia] 낙인을… 새겨드리죠.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-031].dlg
   limit: do 120 znaków
   EN: With this stigma... I'll brand you.
   PL: Wypalę… na was piętno.
537. [[walpu10] Dymek bojowy [85SV-032] — opis] 필립 - 아군 살바도르 사망
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-032].desc
   limit: do 120 znaków
   EN: 필립 - 아군 살바도르 사망
   PL: Philip - śmierć sojusznika Salvadora
538. [[walpu10] Dymek bojowy [85SV-032] — kwestia] 이런 상황에서 버틸 수 있을리 없잖아…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-032].dlg
   limit: do 120 znaków
   EN: There's no way I can hold out in a situation like this...
   PL: W takiej sytuacji nie da się wytrzymać…
539. [[walpu10] Dymek bojowy [85SV-033] — opis] 필립 - 아군 유나 사망
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-033].desc
   limit: do 120 znaków
   EN: 필립 - 아군 유나 사망
   PL: Philip - śmierć sojuszniczki Yuny
540. [[walpu10] Dymek bojowy [85SV-033] — kwestia] 아니야… 안 돼… 이건 예상 밖의 상황이야.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-033].dlg
   limit: do 120 znaków
   EN: No... It can't be... This is unexpected.
   PL: Nie… nie… Tego się nie spodziewałem.
541. [[walpu10] Dymek bojowy [85SV-034] — opis] 필립이 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-034].desc
   limit: do 120 znaków
   EN: 필립이 플레이어 처치
   PL: Philip zabija gracza
542. [[walpu10] Dymek bojowy [85SV-034] — kwestia] 이럴 땐 망설임 없이 공격하는 것이 정답이겠죠…?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-034].dlg
   limit: do 120 znaków
   EN: Striking without hesitation is the answer in situations like this, right...?
   PL: W takich chwilach właściwą odpowiedzią jest atak bez wahania… prawda…?
543. [[walpu10] Dymek bojowy [85SV-034-01] — opis] 필립이 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-034-01].desc
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [[walpu10] Dymek bojowy [85SV-034-01] — kwestia] 이게... 정답이겠죠...?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-034-01].dlg
   limit: do 120 znaków
   EN: This... should be the answer, right...?
   PL: To… jest właściwa odpowiedź… prawda…?
545. [[walpu10] Dymek bojowy [85SV-035] — opis] 필립 - 2차전 시작
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-035].desc
   limit: do 120 znaków
   EN: 필립 - 2차전 시작
   PL: Philip - początek 2. starcia
546. [[walpu10] Dymek bojowy [85SV-035] — kwestia] 저번과는 다를 겁니다… 도망치고 싶지 않습니다.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-035].dlg
   limit: do 120 znaków
   EN: It won't be the same as the last... I don't want to run.
   PL: Tym razem będzie inaczej… Nie chcę uciekać.
547. [[walpu10] Dymek bojowy [85SV-036] — opis] 필립 - 강화 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-036].desc
   limit: do 120 znaków
   EN: 필립 - 강화 3스킬
   PL: Philip - wzmocniona Umiejętność 3
548. [[walpu10] Dymek bojowy [85SV-036] — kwestia] …날아가야 해. 눈부시게 빛나는 태양을 향해, 더 높은 하늘로!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-036].dlg
   limit: do 120 znaków
   EN: ... I have to soar high. Toward that radiant sun, toward skies higher still!
   PL: …Muszę wzlecieć. Ku oślepiającemu słońcu, wyżej, w niebo!
549. [[walpu10] Dymek bojowy [85SV-037] — opis] 필립(2차) - 본인 사망(도주)시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-037].desc
   limit: do 120 znaków
   EN: 필립(2차) - 본인 사망(도주)시
   PL: Philip (2.) - własna śmierć (ucieczka)
550. [[walpu10] Dymek bojowy [85SV-037] — kwestia] 다시 나만 남아버렸지만…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-037].dlg
   limit: do 120 znaków
   EN: I'm left alone again...
   PL: Znów zostałem sam, ale…
551. [[walpu10] Dymek bojowy [85SV-038] — opis] 필립 - 아군(쐐기사무소 인원) 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-038].desc
   limit: do 120 znaków
   EN: 필립 - 아군(쐐기사무소 인원) 사망 시
   PL: Philip - śmierć sojusznika (z Biura Klin)
552. [[walpu10] Dymek bojowy [85SV-038] — kwestia] 도움이 되지 못했어… 나는… 또 겁 나서…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-038].dlg
   limit: do 120 znaków
   EN: I couldn't help... I... got afraid again...
   PL: Nie pomogłem… Ja… znów się przestraszyłem…
553. [[walpu10] Dymek bojowy [85SV-039] — opis] 필립(2차)이 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-039].desc
   limit: do 120 znaków
   EN: 필립(2차)이 플레이어 처치
   PL: Philip (2.) zabija gracza
554. [[walpu10] Dymek bojowy [85SV-039] — kwestia] 그래… 조금만 더 과감하게 움직이면 되는 거였어.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-039].dlg
   limit: do 120 znaków
   EN: Yeah... I just needed to be more daring.
   PL: Tak… wystarczyło działać trochę śmielej.
555. [[walpu10] Dymek bojowy [85SV-040] — opis] 필립 - 3차전 시작
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-040].desc
   limit: do 120 znaków
   EN: 필립 - 3차전 시작
   PL: Philip - początek 3. starcia
556. [[walpu10] Dymek bojowy [85SV-040] — kwestia] 이번에야말로 이 싸움을 끝내주겠어.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-040].dlg
   limit: do 120 znaków
   EN: I'll end this fight for sure this time.
   PL: Tym razem na pewno zakończę tę walkę.
557. [[walpu10] Dymek bojowy [85SV-041] — opis] 필립 - 타오르는 일격
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-041].desc
   limit: do 120 znaków
   EN: 필립 - 타오르는 일격
   PL: Philip - Płonący Cios
558. [[walpu10] Dymek bojowy [85SV-041] — kwestia] 그 누구보다 슬퍼하고 있는 나를 위해! 피어올라라!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-041].dlg
   limit: do 120 znaków
   EN: For my grieving self alone... Cry bright, flames, for me!
   PL: Dla mnie, który rozpacza bardziej niż ktokolwiek! Zapłoń!
559. [[walpu10] Dymek bojowy [85SV-042] — opis] 필립(3차) - 본인 사망(도주)시 - 강제 전송 장치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-042].desc
   limit: do 120 znaków
   EN: 필립(3차) - 본인 사망(도주)시 - 강제 전송 장치
   PL: Philip (3.) - własna śmierć (ucieczka) - urządzenie przymusowej teleportacji
560. [[walpu10] Dymek bojowy [85SV-042] — kwestia] 잠시만… 어째서… 아직 끝내지 못했잖아!!!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-042].dlg
   limit: do 120 znaków
   EN: Wait... Why... I still have to finish this!!!
   PL: Chwila… dlaczego… przecież jeszcze nie skończyłem!!!
561. [[walpu10] Dymek bojowy [85SV-043] — opis] 필립(3차)이 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-043].desc
   limit: do 120 znaków
   EN: 필립(3차)이 플레이어 처치
   PL: Philip (3.) zabija gracza
562. [[walpu10] Dymek bojowy [85SV-043] — kwestia] 망설임이 앞으로 나아가게 하지는 않겠지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-043].dlg
   limit: do 120 znaków
   EN: Hesitation won't help me move forward.
   PL: Wahanie nie popchnie mnie naprzód.
563. [[walpu10] Dymek bojowy [85SV-044] — opis] 필립이 새벽사무소 인격을 만남
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-044].desc
   limit: do 120 znaków
   EN: 필립이 새벽사무소 인격을 만남
   PL: Philip spotyka Tożsamość z Biura Jutrzenka
564. [[walpu10] Dymek bojowy [85SV-044] — kwestia] 그 복장은… 도대체…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-044].dlg
   limit: do 120 znaków
   EN: That outfit... How...?
   PL: Ten strój… jak to…
565. [[walpu10] Dymek bojowy [85SV-046_6] — opis] 오스카 - 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-046_6].desc
   limit: do 120 znaków
   EN: 오스카 - 3스킬
   PL: Oscar - Umiejętność 3
566. [[walpu10] Dymek bojowy [85SV-046_6] — kwestia] 꿰뚫린 채로, 흔들려라.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-046_6].dlg
   limit: do 120 znaków
   EN: Punctured. Now, writhe and jolt.
   PL: Na wylot. A teraz się wij.
567. [[walpu10] Dymek bojowy [85SV-046_6-01] — opis] 오스카 - 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-046_6-01].desc
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [[walpu10] Dymek bojowy [85SV-046_6-01] — kwestia] 꿰뚫린 채로, 흔들려라.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-046_6-01].dlg
   (powtórzenie elementu 566 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [[walpu10] Dymek bojowy [85SV-047] — opis] 오스카 - 턴 시작 시 전용 버프 최대치일때
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-047].desc
   limit: do 120 znaków
   EN: 오스카 - 턴 시작 시 전용 버프 최대치일때
   PL: Oscar - na początku tury przy maks. efekcie specjalnym
570. [[walpu10] Dymek bojowy [85SV-047] — kwestia] 조금 더 속도를 올리는 게 좋겠군.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-047].dlg
   limit: do 120 znaków
   EN: I better speed up a smidge.
   PL: Lepiej trochę przyspieszę.
571. [[walpu10] Dymek bojowy [85SV-048_3] — opis] 오스카 - 4스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_3].desc
   limit: do 120 znaków
   EN: 오스카 - 4스킬
   PL: Oscar - Umiejętność 4
572. [[walpu10] Dymek bojowy [85SV-048_3] — kwestia] 꼬맹이들. 하던 대로만 하자고.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_3].dlg
   limit: do 120 znaków
   EN: Hey, kids. Get ready for the usual.
   PL: Dzieciaki. Robimy to, co zawsze.
573. [[walpu10] Dymek bojowy [85SV-048_3-01] — opis] 오스카 - 4스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_3-01].desc
   (powtórzenie elementu 571 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [[walpu10] Dymek bojowy [85SV-048_3-01] — kwestia] 꼬맹이들. 하던 대로만 하자고.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_3-01].dlg
   (powtórzenie elementu 572 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [[walpu10] Dymek bojowy [85SV-048_6] — opis] 오스카 - 4스킬 추가타
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_6].desc
   limit: do 120 znaków
   EN: 오스카 - 4스킬 추가타
   PL: Oscar - dodatkowe trafienie Umiejętności 4
576. [[walpu10] Dymek bojowy [85SV-048_6] — kwestia] 섬광!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_6].dlg
   limit: do 120 znaków
   EN: Spark!
   PL: Błysk!
577. [[walpu10] Dymek bojowy [85SV-048_6-01] — opis] 오스카 - 4스킬 추가타
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_6-01].desc
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [[walpu10] Dymek bojowy [85SV-048_6-01] — kwestia] 섬광!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-048_6-01].dlg
   (powtórzenie elementu 576 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [[walpu10] Dymek bojowy [85SV-049] — opis] 오스카가 아군 인원 원호 방어
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-049].desc
   limit: do 120 znaków
   EN: 오스카가 아군 인원 원호 방어
   PL: Oscar osłania sojusznika
580. [[walpu10] Dymek bojowy [85SV-049] — kwestia] 책임 정도는 져야겠지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-049].dlg
   limit: do 120 znaków
   EN: The least I can do is bear responsibility.
   PL: Odpowiedzialność to przynajmniej mogę wziąć.
581. [[walpu10] Dymek bojowy [85SV-050] — opis] 오스카 - 파멜리 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-050].desc
   limit: do 120 znaków
   EN: 오스카 - 파멜리 사망 시
   PL: Oscar - śmierć sojuszniczki: Pameli
582. [[walpu10] Dymek bojowy [85SV-050] — kwestia] 다 개인의 부주의 아니겠나?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-050].dlg
   limit: do 120 znaków
   EN: It can all be attributed to the inattention of the individual, no?
   PL: Wszystko przez indywidualną nieuwagę, nie?
583. [[walpu10] Dymek bojowy [85SV-051] — opis] 오스카 - 파멜라 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-051].desc
   limit: do 120 znaków
   EN: 오스카 - 파멜라 사망 시
   PL: Oscar - śmierć sojuszniczki: Pamela
584. [[walpu10] Dymek bojowy [85SV-051] — kwestia] 앞을 주의하라고 누누이 지적했건만…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-051].dlg
   limit: do 120 znaków
   EN: I warned you time after time to watch your front...
   PL: Ile razy mówiłem, żebyś patrzyła przed siebie…
585. [[walpu10] Dymek bojowy [85SV-052] — opis] 오스카 - 필립 사망(도주)시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-052].desc
   limit: do 120 znaków
   EN: 오스카 - 필립 사망(도주)시
   PL: Oscar - śmierć (ucieczka) Philipa
586. [[walpu10] Dymek bojowy [85SV-052] — kwestia] …곤란한 걸 떠맡았으니, 자업자득이군.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-052].dlg
   limit: do 130 znaków
   EN: ... Shouldn't have taken on such a troublesome little fellow. Suppose I'll drink as I brewed.
   PL: …Wziąłem na siebie kłopot, więc sam sobie winien.
587. [[walpu10] Dymek bojowy [85SV-053] — opis] 오스카가 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-053].desc
   limit: do 120 znaków
   EN: 오스카가 플레이어 처치
   PL: Oscar zabija gracza
588. [[walpu10] Dymek bojowy [85SV-053] — kwestia] 어중간함의 결과는 죽음이지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-053].dlg
   limit: do 120 znaków
   EN: The consequence of uncertain actions is death.
   PL: Połowiczność kończy się śmiercią.
589. [[walpu10] Dymek bojowy [85SV-055] — opis] 파멜리 - 1스킬 파멜라와 연계 성공 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-055].desc
   limit: do 120 znaków
   EN: 파멜리 - 1스킬 파멜라와 연계 성공 시
   PL: Pameli - po udanym współdziałaniu Umiejętności 1 z Pamelą
590. [[walpu10] Dymek bojowy [85SV-055] — kwestia] 하… 너 할 거나 똑바로 해!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-055].dlg
   limit: do 120 znaków
   EN: Hah... Why don't you worry about your job?!
   PL: Ech… Ty pilnuj swojej roboty!
591. [[walpu10] Dymek bojowy [85SV-056] — opis] 파멜리 - 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-056].desc
   limit: do 120 znaków
   EN: 파멜리 - 3스킬
   PL: Pameli - Umiejętność 3
592. [[walpu10] Dymek bojowy [85SV-056] — kwestia] 격돌!!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-056].dlg
   limit: do 120 znaków
   EN: Collision!!
   PL: Zderzenie!!
593. [[walpu10] Dymek bojowy [85SV-057] — opis] 파멜리 - 4스킬 파멜라와 연계 성공 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-057].desc
   limit: do 120 znaków
   EN: 파멜리 - 4스킬 파멜라와 연계 성공 시
   PL: Pameli - po udanym współdziałaniu Umiejętności 4 z Pamelą
594. [[walpu10] Dymek bojowy [85SV-057] — kwestia] 시비 걸 시간에 창이나 휘두르지?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-057].dlg
   limit: do 120 znaków
   EN: Quit picking fights with me and focus on skewering the enemy, huh?
   PL: Zamiast się czepiać, lepiej machaj włócznią, co?
595. [[walpu10] Dymek bojowy [85SV-058] — opis] 파멜리 - 오스카 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-058].desc
   limit: do 120 znaków
   EN: 파멜리 - 오스카 사망 시
   PL: Pameli - po śmierci Oscara
596. [[walpu10] Dymek bojowy [85SV-058] — kwestia] …힘든 상황이지만 이겨내야겠지.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-058].dlg
   limit: do 120 znaków
   EN: ... This is a pretty tough situation, but I gotta get over it.
   PL: …Ciężko, ale trzeba to przetrwać.
597. [[walpu10] Dymek bojowy [85SV-059] — opis] 파멜리 - 파멜라 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-059].desc
   limit: do 120 znaków
   EN: 파멜리 - 파멜라 사망 시
   PL: Pameli - śmierć sojuszniczki: Pamela
598. [[walpu10] Dymek bojowy [85SV-059] — kwestia] 저녀석 계속 까불더니 꼴 좋네. …신경 안 쓸 거니까.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-059].dlg
   limit: do 120 znaków
   EN: Hmph, that's what she gets for being cheeky. ... I'm not gonna care, I really won't.
   PL: Ciągle się wygłupiała, no i ma za swoje. …Nic mnie to nie obchodzi.
599. [[walpu10] Dymek bojowy [85SV-060] — opis] 파멜리가 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-060].desc
   limit: do 120 znaków
   EN: 파멜리가 플레이어 처치
   PL: Pameli zabija gracza
600. [[walpu10] Dymek bojowy [85SV-060] — kwestia] 내가 이런 곳에서 질 것 같아?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-060].dlg
   limit: do 120 znaków
   EN: Thought I'd lose to the likes of you?
   PL: Myślisz, że ja tu przegram?
601. [[walpu10] Dymek bojowy [85SV-061] — opis] 파멜리 - 필립 사망(도주)시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-061].desc
   limit: do 120 znaków
   EN: 파멜리 - 필립 사망(도주)시
   PL: Pameli - śmierć (ucieczka) Philipa
602. [[walpu10] Dymek bojowy [85SV-061] — kwestia] 저 새끼랑 여기 오는 게 아니었는데…
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-061].dlg
   limit: do 120 znaków
   EN: Shouldn't have allowed that damn punk to tag along...
   PL: Nie trzeba było tu przychodzić z tym gnojkiem…
603. [[walpu10] Dymek bojowy [85SV-064] — opis] 파멜라 - 1스킬 파멜리와 연계 성공 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-064].desc
   limit: do 120 znaków
   EN: 파멜라 - 1스킬 파멜리와 연계 성공 시
   PL: Pamela - po udanym współdziałaniu Umiejętności 1 z Pameli
604. [[walpu10] Dymek bojowy [85SV-064] — kwestia] 방해되니까 네 자리나 지켜. 그 몸도 조각나고 싶어?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-064].dlg
   limit: do 120 znaków
   EN: You’re getting in my way, so stay to your position. Wanna say goodbye to your body twice?
   PL: Przeszkadzasz, pilnuj swojego miejsca. Też chcesz pójść w kawałki?
605. [[walpu10] Dymek bojowy [85SV-065_2] — opis] 파멜라 - 3스킬
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-065_2].desc
   limit: do 120 znaków
   EN: 파멜라 - 3스킬
   PL: Pamela - Umiejętność 3
606. [[walpu10] Dymek bojowy [85SV-065_2] — kwestia] ...격돌!
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-065_2].dlg
   limit: do 120 znaków
   EN: ... Collision!
   PL: …Zderzenie!
607. [[walpu10] Dymek bojowy [85SV-066] — opis] 파멜라 - 4스킬 파멜리와 연계 성공 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-066].desc
   limit: do 120 znaków
   EN: 파멜라 - 4스킬 파멜리와 연계 성공 시
   PL: Pamela - po udanym współdziałaniu Umiejętności 4 z Pameli
608. [[walpu10] Dymek bojowy [85SV-066] — kwestia] 이번에는 저번과 같은 일이 없도록 해줘. 나도 귀찮거든.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-066].dlg
   limit: do 130 znaków
   EN: Please don't get into the same trouble as last time. You should know how much of a hassle it is.
   PL: Tym razem niech nie będzie jak ostatnio. Mnie też się nie chce.
609. [[walpu10] Dymek bojowy [85SV-067] — opis] 파멜라 - 오스카 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-067].desc
   limit: do 120 znaków
   EN: 파멜라 - 오스카 사망 시
   PL: Pamela - po śmierci Oscara
610. [[walpu10] Dymek bojowy [85SV-067] — kwestia] 느낌이 좋지 않아… 더 바짝 긴장하도록 해.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-067].dlg
   limit: do 120 znaków
   EN: This doesn't feel good... We should be on our toes.
   PL: Nie podoba mi się to… Miej się na baczności.
611. [[walpu10] Dymek bojowy [85SV-068] — opis] 파멜라 - 파멜리 사망 시
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-068].desc
   limit: do 120 znaków
   EN: 파멜라 - 파멜리 사망 시
   PL: Pamela - śmierć sojuszniczki: Pameli
612. [[walpu10] Dymek bojowy [85SV-068] — kwestia] 항상 각오해야 하는 거잖아.
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-068].dlg
   limit: do 120 znaków
   EN: It's what we should always expect when we do work like this.
   PL: Na to zawsze trzeba być gotowym.
613. [[walpu10] Dymek bojowy [85SV-069] — opis] 파멜라가 플레이어 처치
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-069].desc
   limit: do 120 znaków
   EN: 파멜라가 플레이어 처치
   PL: Pamela zabija gracza
614. [[walpu10] Dymek bojowy [85SV-069] — kwestia] 그래, 앞으로 얼마나 남았어?
   źródło: BattleSpeechBubbleDlg-walpu10.json :: dataList[id=85SV-069].dlg
   limit: do 120 znaków
   EN: Alright, how many more left?
   PL: Dobra, ilu jeszcze zostało?

## [walpu10] Umiejętności wrogów / Anomalii — Skills_Abnormality-walpu10
- grupa rozdziału/trybu: `walpu10` · plik: `Skills_Abnormality-walpu10.json`

615. [Umiejętność wroga [158001] (ulepszenie 1) — nazwa] 의뢰 처리
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].name
   limit: do 40 znaków
   EN: Handle Request
   PL: Załatwienie Zlecenia
616. [Umiejętność wroga [158001] (ulepszenie 1) — opis] [BeforeAttack] 정신력 10 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [BeforeAttack] Heal 10 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [BeforeAttack] Odzyskuje 10 pkt Poczytalności\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
617. [Umiejętność wroga [158001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [158001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
619. [Umiejętność wroga [158001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Umiejętność wroga [158001] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ResultEnhancement]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [ResultEnhancement] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje na następną turę: [ResultEnhancement] 1
621. [Umiejętność wroga [158002] (ulepszenie 1) — nazwa] 여명의 섬광
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].name
   limit: do 40 znaków
   EN: Flash of Sunup
   PL: Błysk Świtu
622. [Umiejętność wroga [158002] (ulepszenie 1) — opis] [WhenUse] 자신의 [DawnOfficeStigmaSOne]이 15 이상이면, 스킬의 2코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DawnOfficeStigmaSOne], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] At 15+ [DawnOfficeStigmaSOne], this Skill gains an extra Coin 2 as an [SuperCoin]
   PL: [WhenUse] Jeśli [DawnOfficeStigmaSOne] na sobie wynosi co najmniej 15, dodaje 1 kopię 2. monety jako: [SuperCoin]
623. [Umiejętność wroga [158002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Umiejętność wroga [158002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Umiejętność wroga [158002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
626. [Umiejętność wroga [158002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
627. [Umiejętność wroga [158003] (ulepszenie 1) — nazwa] 노을빛 검
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].name
   limit: do 40 znaków
   EN: Sunset Blade
   PL: Ostrze Barwy Zachodu
628. [Umiejętność wroga [158003] (ulepszenie 1) — opis] [WhenUse] 자신의 [DawnOfficeStigmaSOne]이 15 이상이면, 아래 효과 적용\n- 스킬의 3코인이 [SuperCoin]으로 1개 추가됨\n- 추가된 코인의 적중시 [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DawnOfficeStigmaSOne], [SuperCoin], [VibrationExplosion], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [WhenUse] At 15+ [DawnOfficeStigmaSOne], apply the following effects:\n- Gains an extra Coin 3 as an [SuperCoin]\n- On Hit using the extra Coin, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [WhenUse] Jeśli [DawnOfficeStigmaSOne] na sobie wynosi co najmniej 15, działają poniższe efekty\n- Dodaje 1 kopię 3. monety jako: [SuperCoin]\n- Przy trafieniu dodaną monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
629. [Umiejętność wroga [158003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
630. [Umiejętność wroga [158003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Umiejętność wroga [158003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
632. [Umiejętność wroga [158003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Umiejętność wroga [158003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Umiejętność wroga [158004] (ulepszenie 1) — nazwa] 새벽을 가르는 검
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].name
   limit: do 40 znaków
   EN: Dawnsplitter
   PL: Ostrze Rozcinające Świt
635. [Umiejętność wroga [158004] (ulepszenie 1) — opis] [WhenUse] 자신의 [DawnOfficeStigmaSOne] 10당 최종 위력 +1, 피해량 +10%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DawnOfficeStigmaSOne], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 and deal +10% damage for every 10 [DawnOfficeStigmaSOne] on self\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1, obrażenia +10% za każde 10 efektu [DawnOfficeStigmaSOne] na sobie\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
636. [Umiejętność wroga [158004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [158004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
638. [Umiejętność wroga [158004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [158004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
640. [Umiejętność wroga [158004] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 1회 발동, [Combustion] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Combustion] on target once. Target loses 1 [Combustion] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Combustion] celu (1 raz). [Combustion] celu: licznik -1
641. [Umiejętność wroga [158005] (ulepszenie 1) — nazwa] 새벽녘
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].name
   limit: do 40 znaków
   EN: Crack of Dawn
   PL: Brzask
642. [Umiejętność wroga [158005] (ulepszenie 1) — opis] [WhenUse] 지정된 대상 수 1명당 피해량 +20% (최대 60%)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 최대 체력의 (모든 타겟의 [Combustion] 위력의 합 x 2)% 만큼 체력 회복 (최대 30%)\n[EndSkill] 자신의 [DawnOfficeStigmaSOne]과 [Combustion] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [EndSkill], [Combustion], [DawnOfficeStigmaSOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [Combustion] = 화상 / Burn; [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak
   EN: [WhenUse] Deal +20% damage for every target (max 60%)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Heal (total sum of [Combustion] Potency on all targets x 2)% HP (max 30%)\n[EndSkill] Consume all [DawnOfficeStigmaSOne] and [Combustion] on self
   PL: [WhenUse] Obrażenia +20% za każdy wskazany cel (maks. 60%)\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Odzyskuje HP równe (suma mocy efektu [Combustion] wszystkich celów x 2)% maks. HP (maks. 30%)\n[EndSkill] Zużywa cały efekt [DawnOfficeStigmaSOne] i [Combustion] na sobie
643. [Umiejętność wroga [158005] (ulepszenie 1) — tekst klimatyczny] 연기전쟁의 치열했던 여러 전장 중 한 곳. 그곳에서 어느 결전 병기의 남은 날개 한 쌍을 공간과 함께 녹여 자르며 새벽의 끝을 알리던 기술.\n\n“하… 죽을 뻔했군…”\n“이봐. 저 괴물을… 해치워 줄 수… 있겠나?”
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At one of the countless raging battlefields of the Smoke War, this very technique melted down and cleaved through a certain decisive weapon's last pair of wings and the space it inhabited, heralding the dawn's end.\n\n"Hah... That almost killed me...!"\n"Lady, do you think... you can finish that monster off?"
   PL: Jedno z wielu zażartych pól bitew Wojny Dymnej. Technika, która stapiając i rozcinając przestrzeń razem z ostatnią parą skrzydeł pewnej broni ostatecznej obwieściła koniec świtu.\n\n“Ha… mało brakowało…”\n“Hej. Dasz radę… załatwić… tego potwora?”
644. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
646. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy)
650. [Umiejętność wroga [158005] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 2회 발동
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Combustion] on the target 2 times
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Combustion] celu (2 razy)
651. [Umiejętność wroga [158006] (ulepszenie 1) — nazwa] 수호자
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158006].levelList[level=1].name
   limit: do 40 znaków
   EN: Guardian
   PL: Obrońca
652. [Umiejętność wroga [158006] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] [SupportProtect]를 1 얻음\n[StartBattle] 자신의 최대 체력의 20%만큼 보호막을 얻음\n[StartBattle] [Combustion]을 보유한 적의 수만큼 [Protection]를 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158006].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [SupportProtect], [Combustion], [Protection]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [Combustion] = 화상 / Burn; [Protection] = 보호 / Protection
   EN: [CanDuelGuard]\n[StartBattle] Gain 1 [SupportProtect]\n[StartBattle] Gain Shield equal to 20% of max HP\n[StartBattle] Gain [Protection] equal to number of enemies that have [Combustion]
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [SupportProtect] 1\n[StartBattle] Zyskuje Tarczę równą 20% maks. HP\n[StartBattle] Zyskuje: [Protection] o wartości równej liczbie wrogów z efektem [Combustion]
653. [Umiejętność wroga [158006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [Umiejętność wroga [158007] (ulepszenie 1) — nazwa] 아지랑이
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158007].levelList[level=1].name
   limit: do 40 znaków
   EN: Heat Haze
   PL: Drżenie Powietrza
655. [Umiejętność wroga [158007] (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n[WhenUse] [DawnOfficeStigmaSOne] 5 얻음\n[WhenUse] 모든 아군 정신력 6 상승
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158007].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse], [DawnOfficeStigmaSOne]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\n[WhenUse] Gain 5 [DawnOfficeStigmaSOne]\n[WhenUse] All allies heal 6 SP
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SupportProtect]\n[WhenUse] Zyskuje: [DawnOfficeStigmaSOne] 5\n[WhenUse] Poczytalność wszystkich sojuszników +6
656. [Umiejętność wroga [158007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
657. [Umiejętność wroga [158007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
658. [Umiejętność wroga [158101] (ulepszenie 1) — nazwa] 의뢰 처리
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].name
   (powtórzenie elementu 615 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Umiejętność wroga [158101] (ulepszenie 1) — opis] [BeforeAttack] 정신력 10 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [158101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [Umiejętność wroga [158101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Umiejętność wroga [158101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [158101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [PlusCoinValueUp] 1 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [PlusCoinValueUp]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [PlusCoinValueUp] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje na następną turę: [PlusCoinValueUp] 1
664. [Umiejętność wroga [158102] (ulepszenie 1) — nazwa] 나비 베기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].name
   limit: do 40 znaków
   EN: Butterfly Slash
   PL: Cięcie Motyla
665. [Umiejętność wroga [158102] (ulepszenie 1) — opis] [WhenUse] [DawnOfficeStigmaYOne] 6 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DawnOfficeStigmaYOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse] Gain 6 [DawnOfficeStigmaYOne]
   PL: [WhenUse] Zyskuje: [DawnOfficeStigmaYOne] 6
666. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 629 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 3, efekt 1 — opis] 자신의 [DawnOfficeStigmaYOne] 10당 이 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DawnOfficeStigmaYOne]
   znaczenie tagów: [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: Reuse this Coin once for every 10 [DawnOfficeStigmaYOne] on self (max 2 times per Skill)
   PL: Ponowne użycie tej monety 1 raz za każde 10 efektu [DawnOfficeStigmaYOne] na sobie (maks. 2 razy na umiejętność)
670. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Umiejętność wroga [158102] (ulepszenie 1) — moneta 3, efekt 4 — opis] [ReUseOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158102].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ReUseOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [ReUseOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
673. [Umiejętność wroga [158103] (ulepszenie 1) — nazwa] 사출
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].name
   limit: do 40 znaków
   EN: Eject
   PL: Wyrzut
674. [Umiejętność wroga [158103] (ulepszenie 1) — opis] [WhenUse] [DawnOfficeStigmaYOne] 8 얻음\n[WhenUse] 자신의 [DawnOfficeStigmaYOne] 10당 최종 위력 +1\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DawnOfficeStigmaYOne], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain 8 [DawnOfficeStigmaYOne]\n[WhenUse] Final Power +1 for every 10 [DawnOfficeStigmaYOne] on self\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zyskuje: [DawnOfficeStigmaYOne] 8\n[WhenUse] Moc końcowa +1 za każde 10 efektu [DawnOfficeStigmaYOne] na sobie\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
675. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 1회 발동, [Combustion] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 3, efekt 2 — opis] 자신의 [DawnOfficeStigmaYOne] 10당 이 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Umiejętność wroga [158103] (ulepszenie 1) — moneta 3, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 1회 발동, [Combustion] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [158104] (ulepszenie 1) — nazwa] 사출 - 정오
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].name
   limit: do 40 znaków
   EN: Eject - High Noon
   PL: Wyrzut - Południe
685. [Umiejętność wroga [158104] (ulepszenie 1) — opis] [WideAreaRampage]\n[WhenUse] 지정된 타겟수 1명당 피해량 +20% (최대 60%)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 모든 대상에게 [VibrationIgnition]로 [Switch_Vibration]\n[EndSkill] 최대 체력의 모든 타겟의 [Combustion] 위력의 합만큼 체력 회복 (최대 15%)\n[EndSkill] 최대 체력의 자신의 [Combustion] 위력만큼 체력 회복 (최대 15%)\n[EndSkill] 자신의 [DawnOfficeStigmaYOne]과 [Combustion] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [WhenUse], [DefeatDuel], [BeforeAttack], [VibrationIgnition], [Switch_Vibration], [EndSkill], [Combustion], [DawnOfficeStigmaYOne]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [EndSkill] = [공격 종료시] / [Attack End]; [Combustion] = 화상 / Burn …
   EN: [WideAreaRampage]\n[WhenUse] Deal +20% damage for every target (max 60%)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] Trigger [Switch_Vibration] on all targets into [VibrationIgnition]\n[EndSkill] Heal (total sum of [Combustion] Potency on all targets)% HP (max 15%)\n[EndSkill] Heal ([Combustion] Potency on self)% HP (max 15%)\n[EndSkill] Consume all [DawnOfficeStigmaYOne] and [Combustion] on self
   PL: [WideAreaRampage]\n[WhenUse] Obrażenia +20% za każdy wskazany cel (maks. 60%)\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Na wszystkich celach wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])\n[EndSkill] Odzyskuje HP równe sumie mocy efektu [Combustion] wszystkich celów w % maks. HP (maks. 15%)\n[EndSkill] Odzyskuje HP równe mocy efektu [Combustion] na sobie w % maks. HP (maks. 15%)\n[EndSkill] Zużywa cały efekt [DawnOfficeStigmaYOne] i [Combustion] na sobie
686. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 2 — opis] 자신의 [DawnOfficeStigmaYOne] 10당 이 코인 1회 재사용 (스킬당 최대 2회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 3 — opis] - 재사용 시, 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: - On Reuse, this Coin hits all targets of the attack
   PL: - Przy ponownym użyciu ta moneta trafia wszystkie cele ataku
693. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
694. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack]
   PL: [ReUseOnSucceedAttack]
695. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 6 — opis] - [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: - [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times
   PL: - [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy)
696. [Umiejętność wroga [158104] (ulepszenie 1) — moneta 3, efekt 7 — opis] - [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 2회 발동
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].coinlist[#2].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: - [UnBrokenCoinOnSucceedAttack] Activate [Combustion] on the target 2 times
   PL: - [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Combustion] celu (2 razy)
697. [Umiejętność wroga [158105] (ulepszenie 1) — nazwa] 낙인
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].name
   limit: do 40 znaków
   EN: Stigmatize
   PL: Piętno
698. [Umiejętność wroga [158105] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>턴 시작시 보유했던 자신의 [DawnOfficeStigmaYOne] 10당 피격 시 이 스킬 1회 재사용 (최대 2회)</color></mark></b></u>\n[StartBattle] [DawnOfficeStigmaYOne] 2당 최종 위력 +1 (최대 5)\n[StartBattle] [Combustion]을 보유한 적의 수만큼 [DefenseUp]를 얻음\n[WhenUse] 자신의 [DawnOfficeStigmaYOne] 10당 부정적인 효과 부여량 +1
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [DawnOfficeStigmaYOne], [StartBattle], [Combustion], [DefenseUp], [WhenUse]
   znaczenie tagów: [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [StartBattle] = [전투 시작시] / [Combat Start]; [Combustion] = 화상 / Burn; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]
   EN: <color=#ff6000><mark color=#ff000040><b><u>When hit, Reuse this Skill once for every 10 [DawnOfficeStigmaYOne] on self at Turn Start (max 2 times)</color></mark></b></u>\n[StartBattle] Final Power +1 for every 2 [DawnOfficeStigmaYOne] (max 5)\n[StartBattle] Gain [DefenseUp] equal to the number of enemies that have [Combustion]\n[WhenUse] Inflict +1 more negative effect for every 10 [DawnOfficeStigmaYOne] on self
   PL: <color=#ff6000><mark color=#ff000040><b><u>Po przyjęciu ciosu ponowne użycie tej umiejętności 1 raz za każde 10 efektu [DawnOfficeStigmaYOne] na sobie na początku tury (maks. 2 razy)</color></mark></b></u>\n[StartBattle] Moc końcowa +1 za każde 2 punkty efektu [DawnOfficeStigmaYOne] (maks. 5)\n[StartBattle] Zyskuje: [DefenseUp] o wartości równej liczbie wrogów z efektem [Combustion]\n[WhenUse] Za każde 10 efektu [DawnOfficeStigmaYOne] na sobie nakładana wartość negatywnych efektów +1
699. [Umiejętność wroga [158105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 693 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Umiejętność wroga [158105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Umiejętność wroga [158105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
702. [Umiejętność wroga [158105] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Umiejętność wroga [158106] (ulepszenie 1) — nazwa] 연계
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158106].levelList[level=1].name
   limit: do 40 znaków
   EN: Seconded Offensive
   PL: Wspólne Natarcie
704. [Umiejętność wroga [158106] (ulepszenie 1) — opis] [WhenUse] 자신의 [DawnOfficeStigmaYOne] 1당 피해량 +2%, 10당 최종 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158106].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DawnOfficeStigmaYOne]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin
   EN: [WhenUse]\n- Deal +2% damage for every [DawnOfficeStigmaYOne] on self\n- Final Power +1 for every 10 [DawnOfficeStigmaYOne] on self (max 3)
   PL: [WhenUse] Za każdy punkt efektu [DawnOfficeStigmaYOne] na sobie obrażenia +2%, za każde 10: moc końcowa +1 (maks. 3)
705. [Umiejętność wroga [158106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [Umiejętność wroga [158106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Umiejętność wroga [158201] (ulepszenie 1) — nazwa] 의뢰 처리
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].name
   (powtórzenie elementu 615 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [158201] (ulepszenie 1) — opis] [BeforeAttack] 자신의 정신력 20 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [BeforeAttack] Heal 20 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [BeforeAttack] Odzyskuje 20 pkt Poczytalności\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
709. [Umiejętność wroga [158201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Umiejętność wroga [158201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Umiejętność wroga [158201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [Umiejętność wroga [158201] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 620 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Umiejętność wroga [158202] (ulepszenie 1) — nazwa] 노을빛 검
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158202].levelList[level=1].name
   (powtórzenie elementu 627 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [Umiejętność wroga [158202] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] Final Power +1 for every 4 [Combustion] on target (max 3)
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Combustion] celu (maks. 3)
715. [Umiejętność wroga [158202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [158202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Umiejętność wroga [158202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Umiejętność wroga [158203] (ulepszenie 1) — nazwa] 낙인
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].name
   (powtórzenie elementu 697 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Umiejętność wroga [158203] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +1 (최대 2)\n[BeforeAttack] 정신력 15 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 4 [Combustion] on target (max 2)\n[BeforeAttack] Heal 15 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Combustion] celu (maks. 2)\n[BeforeAttack] Odzyskuje 15 pkt Poczytalności\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
720. [Umiejętność wroga [158203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Umiejętność wroga [158203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Combustion]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Combustion] 5
722. [Umiejętność wroga [158203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność wroga [158203] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 2회 발동, [Combustion] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Activate [Combustion] on target 2 times. Target loses 2 [Combustion] Count
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje efekt [Combustion] celu (2 razy). [Combustion] celu: licznik -2
724. [Umiejętność wroga [158204] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158204].levelList[level=1].name
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Umiejętność wroga [158204] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +1 (최대 3)\n<color=#ff6000><mark color=#ff000040><b><u>[OnSucceedEvade] 자신의 최대 체력의 15%만큼 회복</color></mark></b></u>
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158204].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Combustion], [OnSucceedEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [WhenUse] Final Power +1 for every 4 [Combustion] on target (max 3)\n<color=#ff6000><mark color=#ff000040><b><u>[OnSucceedEvade] Heal 15% HP</color></mark></b></u>
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Combustion] celu (maks. 3)\n<color=#ff6000><mark color=#ff000040><b><u>[OnSucceedEvade] Odzyskuje 15% maks. HP</color></mark></b></u>
726. [Umiejętność wroga [158301] (ulepszenie 1) — nazwa] 쾌속 찌르기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158301].levelList[level=1].name
   limit: do 40 znaków
   EN: High-speed Stabbing
   PL: Błyskawiczne Pchnięcia
727. [Umiejętność wroga [158301] (ulepszenie 1) — opis] [WhenUse] 자신의 [WalpuTenWedgeOffice]가 3이면, 합 위력 +1\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WalpuTenWedgeOffice], [WinDuel], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WalpuTenWedgeOffice] = 쐐기 사무소 / Wedge Office; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise
   EN: [WhenUse] At 3 [WalpuTenWedgeOffice], Clash Power +1\n[WinDuel] Gain +2 [Breath] Count
   PL: [WhenUse] Jeśli [WalpuTenWedgeOffice] na sobie wynosi 3: siła starcia +1\n[WinDuel] Zyskuje: [Breath] (licznik +2)
728. [Umiejętność wroga [158301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
729. [Umiejętność wroga [158301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [158301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [CriticalOnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [CriticalOnSucceedAttack] [Vibration] celu: licznik +1
731. [Umiejętność wroga [158302] (ulepszenie 1) — nazwa] 섬광의 창
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158302].levelList[level=1].name
   limit: do 40 znaków
   EN: Sparking Spear
   PL: Iskrząca Włócznia
732. [Umiejętność wroga [158302] (ulepszenie 1) — opis] [WhenUse] 자신의 [WalpuTenWedgeOffice]가 3이면, 합 위력 +2\n[WinDuel] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [WalpuTenWedgeOffice], [WinDuel], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WalpuTenWedgeOffice] = 쐐기 사무소 / Wedge Office; [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise
   EN: [WhenUse] At 3 [WalpuTenWedgeOffice], Clash Power +2\n[WinDuel] Gain +2 [Breath] Count
   PL: [WhenUse] Jeśli [WalpuTenWedgeOffice] na sobie wynosi 3: siła starcia +2\n[WinDuel] Zyskuje: [Breath] (licznik +2)
733. [Umiejętność wroga [158302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
734. [Umiejętność wroga [158302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +1)
735. [Umiejętność wroga [158302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
736. [Umiejętność wroga [158303] (ulepszenie 1) — nazwa] 꿰뚫기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].name
   limit: do 40 znaków
   EN: Transpierce
   PL: Wbicie
737. [Umiejętność wroga [158303] (ulepszenie 1) — opis] 피해량 +(<color=#ff6000><mark color=#ff000040><b><u>대상의 현재 체력 비율</color></mark></b></u> - 50)% (최대 50%, 최소 0%)\n크리티컬 피해량 +(자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 x 2.5)% (최대 50%)\n[WhenUse] 자신의 [WalpuTenWedgeOffice]가 3이면, 합 위력 +6\n[WinDuel] [Breath] 2 얻음, 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Breath], [Vibration], [WhenUse], [WalpuTenWedgeOffice], [WinDuel]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [WalpuTenWedgeOffice] = 쐐기 사무소 / Wedge Office; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Deal +(<color=#ff6000><mark color=#ff000040><b><u>current HP percentage on target</color></mark></b></u> - 50)% damage (max 50%, min 0%)\nDeal +(([Breath] Potency on self + [Vibration] Potency on target) x 2.5)% damage on Critical Hit (max 50%)\n[WhenUse] At 3 [WalpuTenWedgeOffice], Clash Power +6\n[WinDuel] Gain 2 [Breath] and +3 [Breath] Count
   PL: Obrażenia +(<color=#ff6000><mark color=#ff000040><b><u>obecny procent HP celu</color></mark></b></u> - 50)% (maks. 50%, min. 0%)\nObrażenia krytyczne +(suma mocy efektu [Breath] na sobie i [Vibration] celu x 2,5)% (maks. 50%)\n[WhenUse] Jeśli [WalpuTenWedgeOffice] na sobie wynosi 3: siła starcia +6\n[WinDuel] Zyskuje: [Breath] 2, [Breath] (licznik +3)
738. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 2 — opis] <color=#ff6000><mark color=#ff000040><b><u>대상이 [Switch_Vibration]이나 [FusionVibration] 상태면,</color></mark></b></u> 이 코인 피해량 +50%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: <color=#ff6000><mark color=#ff000040><b><u>If target is in [Switch_Vibration] or [FusionVibration] states,</color></mark></b></u> this Coin deals +50% damage
   PL: <color=#ff6000><mark color=#ff000040><b><u>Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]:</color></mark></b></u> obrażenia tej monety +50%
740. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
741. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [PenetrateTakeDamageUp] 2 부여 (턴당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: [OnSucceedAttack] Inflict 2 [PenetrateTakeDamageUp] (once per turn)
   PL: [OnSucceedAttack] Nakłada: [PenetrateTakeDamageUp] 2 (1 raz na turę)
742. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [OnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
743. [Umiejętność wroga [158303] (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158303].levelList[level=1].coinlist[#0].coindescs[#5].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (once per Skill)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (1 raz na umiejętność)
744. [Umiejętność wroga [158304] (ulepszenie 1) — nazwa] 쐐기 대형 전개
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].name
   limit: do 40 znaków
   EN: Assume Wedge Formation
   PL: Szyk Klina
745. [Umiejętność wroga [158304] (ulepszenie 1) — opis] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30%\n[WhenUse]\n- 자신의 [Breath] 횟수 3 증가\n- 자신을 제외한 <color=#ff6000><mark color=#ff000040><b><u>행동 가능한 쐐기 사무소 소속 아군 수만큼 공격 가중치 증가</color></mark></b></u> (최대 2)\n[EndSkill]\n- 자신의 [WalpuTenComboWedge] 25 소모\n- (사용하지 못한 코인 갯수 x 5)만큼 다음 턴에 [WalpuTenComboWedge] 얻음\n- 자신을 제외한 쐐기 사무소 소속 아군에게 다음 턴에 [PenetrateResultUp] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [EndSkill], [WalpuTenComboWedge], [PenetrateResultUp], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [WalpuTenComboWedge] = 승기 / Momentum; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up
   EN: Deal +30% damage for every excess Atk Weight beyond the # of actual targets\n[WhenUse]\n- Gain +3 [Breath] Count\n- <color=#ff6000><mark color=#ff000040><b><u>Gain Atk Weight equal to the number of other non-immobilized "Wedge Office[TabExplain]" allies</color></mark></b></u> (max 2)\n[EndSkill]\n- Consume 25 [WalpuTenComboWedge] on self\n- Gain [WalpuTenComboWedge] next turn equal to (# of Coins that weren't used x 5)\n- Apply 1 [PenetrateResultUp] next turn to other "Wedge Office[TabExplain]" allies
   PL: Obrażenia +30% za każdy punkt wagi ataku ponad liczbę celów\n[WhenUse]\n- Zyskuje: [Breath] (licznik +3)\n- Waga ataku rośnie o <color=#ff6000><mark color=#ff000040><b><u>liczbę innych sojuszników z Biura Klin zdolnych do działania</color></mark></b></u> (maks. 2)\n[EndSkill]\n- Zużywa: [WalpuTenComboWedge] 25\n- Zyskuje na następną turę: [WalpuTenComboWedge] o wartości (liczba niewykorzystanych monet x 5)\n- Nakłada na następną turę na innych sojuszników z Biura Klin: [PenetrateResultUp] 1
746. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ComboSkill] : 쐐기 사무소 해결사 파멜라
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ComboSkill], [TabExplain]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Pamela
   PL: [ComboSkill]: Fikserka Biura Klin Pamela
747. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 1, efekt 2 — opis] - 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: - Deal +30% damage
   PL: - Obrażenia +30%
748. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 1, efekt 3 — opis] - 마지막 코인 적중시 [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [Vibration]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: - On final Coin Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: - Przy trafieniu ostatnią monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
749. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
750. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [ComboSkill] : 쐐기 사무소 해결사 파멜리
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ComboSkill], [TabExplain]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo
   EN: [ComboSkill]: Wedge Office[TabExplain] Fixer Pameli
   PL: [ComboSkill]: Fikserka Biura Klin Pameli
751. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 2, efekt 2 — opis] - 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 747 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 2, efekt 3 — opis] - 마지막 코인 적중시 [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 748 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% damage on Critical Hit
   PL: Obrażenia krytyczne +30%
755. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Umiejętność wroga [158304] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158304].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
757. [Umiejętność wroga [158305] (ulepszenie 1) — nazwa] 숨고르기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158305].levelList[level=1].name
   limit: do 40 znaków
   EN: Catch Breath
   PL: Złapanie Oddechu
758. [Umiejętność wroga [158305] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력 3당, 코인 위력 +1 (최대 2)\n[OnSucceedEvade]\n- [Breath] 2 얻음 (턴 당 3회)\n- 다음 턴에 [Agility] 2 얻음 (턴당 1회)\n[EndBattle] 다음 턴에 [PenetrateResultUp] 1, [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158305].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnSucceedEvade], [Agility], [EndBattle], [PenetrateResultUp], [PenetrateDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [EndBattle] = [턴 종료 시] / [Turn End]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [WhenUse] Coin Power +1 for every 3 [Breath] Potency on self (max 2)\n[OnSucceedEvade]\n- Gain 2 [Breath] (3 times per turn)\n- Gain 2 [Agility] next turn (once per turn)\n[EndBattle] Gain 1 [PenetrateResultUp] and 1 [PenetrateDamageUp] next turn (once per turn)
   PL: [WhenUse] Moc monety +1 za każde 3 punkty mocy efektu [Breath] na sobie (maks. 2)\n[OnSucceedEvade]\n- Zyskuje: [Breath] 2 (3 razy na turę)\n- Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n[EndBattle] Zyskuje na następną turę: [PenetrateResultUp] 1, [PenetrateDamageUp] 1 (1 raz na turę)
759. [Umiejętność wroga [158306] (ulepszenie 1) — nazwa] 물러서도록
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].name
   limit: do 40 znaków
   EN: Step Aside.
   PL: Odsuń się.
760. [Umiejętność wroga [158306] (ulepszenie 1) — opis] [DuelCounter]\n원호방어 전용 스킬\n[WhenUse] 자신의 잃은 체력 20%당 합 위력 +1 (최대 4)\n[WhenUse]\n- [SupportProtect]한 대상 아군과 자신의 정신력 5 회복\n- 최대 체력의 15%만큼 보호막 얻음 (턴당 1회)\n- [Protection] 2 얻음 (턴당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [SupportProtect], [Protection], [TabExplain]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [SupportProtect] = 원호 방어 / Assist Defense; [Protection] = 보호 / Protection
   EN: [DuelCounter]\nAssist Defense[TabExplain] exclusive Skill\n[WhenUse] Clash Power +1 for every 20% missing HP on self (max 4)\n[WhenUse]\n- This unit and the ally this unit used [SupportProtect] on heal 5 SP\n- Gain Shield equal to 15% of this unit's max HP (once per turn)\n- Gain 2 [Protection] (once per turn)
   PL: [DuelCounter]\nUmiejętność tylko dla Osłaniania\n[WhenUse] Siła starcia +1 za każde 20% utraconego HP (maks. 4)\n[WhenUse]\n- Sojusznik objęty efektem [SupportProtect] i ta jednostka odzyskują 5 pkt Poczytalności\n- Zyskuje Tarczę równą 15% maks. HP (1 raz na turę)\n- Zyskuje: [Protection] 2 (1 raz na turę)
761. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 701 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 701 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [Umiejętność wroga [158306] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158306].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Umiejętność wroga [158401] (ulepszenie 1) — nazwa] 격돌
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].name
   limit: do 40 znaków
   EN: Collision
   PL: Zderzenie
768. [Umiejętność wroga [158401] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 마지막 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [WalpuTenBattleFieldKnow], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Reuse the final Coin (once per Skill)
   PL: [WhenUse] Moc końcowa +1 za każde 4 sumy mocy efektu [Breath] na sobie i [Vibration] celu (maks. 3)\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pamela</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Ponowne użycie ostatniej monety (1 raz na umiejętność)
769. [Umiejętność wroga [158401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Umiejętność wroga [158401] (ulepszenie 1) — moneta 2, efekt 1 — opis] 자신의 [WalpuTenBattleFieldKnow] 1당, 피해량 +5% (최대 20%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WalpuTenBattleFieldKnow]
   znaczenie tagów: [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis
   EN: Deal +5% damage for every [WalpuTenBattleFieldKnow] on self (max 20%)
   PL: Obrażenia +5% za każdy punkt efektu [WalpuTenBattleFieldKnow] na sobie (maks. 20%)
771. [Umiejętność wroga [158401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Umiejętność wroga [158401] (ulepszenie 1) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] [WalpuTenWedgeMarkSilver] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158401].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WalpuTenWedgeMarkSilver]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WalpuTenWedgeMarkSilver] = 은색 표식[쐐기] / Silver Mark [Wedge]
   EN: [ReUseOnSucceedAttack] Inflict 1 [WalpuTenWedgeMarkSilver]
   PL: [ReUseOnSucceedAttack] Nakłada: [WalpuTenWedgeMarkSilver] 1
773. [Umiejętność wroga [158402] (ulepszenie 1) — nazwa] 여세를 몰아
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].name
   limit: do 50 znaków
   EN: Riding the Tide of the Offensive
   PL: Na Fali Natarcia
774. [Umiejętność wroga [158402] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 3 [Breath]
   PL: [WhenUse] Jeśli suma mocy efektu [Breath] na sobie i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 3
775. [Umiejętność wroga [158402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [Umiejętność wroga [158402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Umiejętność wroga [158402] (ulepszenie 1) — moneta 3, efekt 1 — opis] 자신의 [WalpuTenBattleFieldKnow] 1당, 피해량 +5% (최대 20%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 770 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
778. [Umiejętność wroga [158402] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158402].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
779. [Umiejętność wroga [158403] (ulepszenie 1) — nazwa] 창 휩쓸기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].name
   limit: do 40 znaków
   EN: Speared Sweep
   PL: Zamach Włócznią
780. [Umiejętność wroga [158403] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [WalpuTenBattleFieldKnow], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage
   PL: [WhenUse] Jeśli suma mocy efektu [Breath] na sobie i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pamela</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Obrażenia +30%
781. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 4
782. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 749 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 4, efekt 1 — opis] 자신의 [WalpuTenBattleFieldKnow] 1당, 피해량 +10% (최대 40%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WalpuTenBattleFieldKnow]
   znaczenie tagów: [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis
   EN: Deal +10% damage for every [WalpuTenBattleFieldKnow] on self (max 40%)
   PL: Obrażenia +10% za każdy punkt efektu [WalpuTenBattleFieldKnow] na sobie (maks. 40%)
784. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 4, efekt 2 — opis] 대상의 [Vibration] 위력 1당, 피해량 +2% (최대 20%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Deal +2% damage for every 1 [Vibration] Potency on target (max 20%)
   PL: Obrażenia +2% za każdy punkt mocy efektu [Vibration] celu (maks. 20%)
785. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 4, efekt 3 — opis] <color=#ff6000><mark color=#ff000040><b><u>대상이 [Switch_Vibration]이나 [FusionVibration] 상태면</color></mark></b></u>, 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: <color=#ff6000><mark color=#ff000040><b><u>If target is in [Switch_Vibration] or [FusionVibration] states,</color></mark></b></u> deal +30% damage
   PL: <color=#ff6000><mark color=#ff000040><b><u>Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]</color></mark></b></u>: obrażenia +30%
786. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 4, efekt 4 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 742 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Umiejętność wroga [158403] (ulepszenie 1) — moneta 4, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158403].levelList[level=1].coinlist[#3].coindescs[#4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
788. [Umiejętność wroga [158404] (ulepszenie 1) — nazwa] 빠르고 확실하게 꿰뚫어주마
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].name
   limit: do 50 znaków
   EN: I'll Run You Through Quick & True
   PL: Przebiję Cię Szybko i Pewnie
789. [Umiejętność wroga [158404] (ulepszenie 1) — opis] 대상의 [WalpuTenWedgeMarkSilver] 1당, 합 위력 +1 (최대 5)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 모든 코인이 [SuperCoin]이 됨\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜라</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%\n[EndSkill] 대상의 [WalpuTenWedgeMarkSilver] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WalpuTenWedgeMarkSilver], [WhenUse], [Breath], [Vibration], [SuperCoin], [ComboSkill], [WalpuTenBattleFieldKnow], [EndSkill], [TabExplain]
   znaczenie tagów: [WalpuTenWedgeMarkSilver] = 은색 표식[쐐기] / Silver Mark [Wedge]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every [WalpuTenWedgeMarkSilver] on target (max 5)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Convert all Coins into [SuperCoin]s\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pamela</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage\n[EndSkill] Consume all [WalpuTenWedgeMarkSilver] on target
   PL: Siła starcia +1 za każdy punkt efektu [WalpuTenWedgeMarkSilver] celu (maks. 5)\n[WhenUse] Jeśli suma mocy efektu [Breath] na sobie i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] Wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pamela</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Obrażenia +30%\n[EndSkill] Zużywa cały efekt [WalpuTenWedgeMarkSilver] celu
790. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 749 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 1 — opis] 자신의 [WalpuTenBattleFieldKnow] 1당, 피해량 +10% (최대 40%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 783 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 2 — opis] 대상의 [Vibration] 위력 1당, 피해량 +2% (최대 40%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Deal +2% damage for every 1 [Vibration] Potency on target (max 40%)
   PL: Obrażenia +2% za każdy punkt mocy efektu [Vibration] celu (maks. 40%)
794. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 3 — opis] <color=#ff6000><mark color=#ff000040><b><u>대상이 [Switch_Vibration]이나 [FusionVibration] 상태면</color></mark></b></u>, 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 785 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Ponowne użycie tej monety (1 raz na umiejętność)
796. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [ReUseOnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [ReUseOnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
797. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 6 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [WalpuTenWedgeMarkSilver] x 10)%만큼 관통 피해 (최대 50%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#5].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WalpuTenWedgeMarkSilver]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WalpuTenWedgeMarkSilver] = 은색 표식[쐐기] / Silver Mark [Wedge]
   EN: [ReUseOnSucceedAttack] Deal Pierce damage equal to ([WalpuTenWedgeMarkSilver] on target x 10)% of this Coin's final damage (max 50%)
   PL: [ReUseOnSucceedAttack] Obrażenia od Przebicia równe ([WalpuTenWedgeMarkSilver] celu x 10)% końcowych obrażeń tej monety (maks. 50%)
798. [Umiejętność wroga [158404] (ulepszenie 1) — moneta 3, efekt 7 — opis] [ReUseOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158404].levelList[level=1].coinlist[#2].coindescs[#6].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ReUseOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [ReUseOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
799. [Umiejętność wroga [158405] (ulepszenie 1) — nazwa] 숨고르기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158405].levelList[level=1].name
   (powtórzenie elementu 757 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Umiejętność wroga [158405] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력이 6이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 2 얻음 (스킬당 1회)\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[EndBattle] 다음 턴에 [PenetrateResultUp] 1 얻음 (턴당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158405].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnSucceedEvade], [Agility], [EndBattle], [PenetrateResultUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [EndBattle] = [턴 종료 시] / [Turn End]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up
   EN: [WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 2 [Breath] (once per Skill)\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n[EndBattle] Gain 1 [PenetrateResultUp] next turn (once per turn)
   PL: [WhenUse] Jeśli moc efektu [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[OnSucceedEvade] Zyskuje: [Breath] 2 (1 raz na umiejętność)\n[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n[EndBattle] Zyskuje na następną turę: [PenetrateResultUp] 1 (1 raz na turę)
801. [Umiejętność wroga [158501] (ulepszenie 1) — nazwa] 격돌
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158501].levelList[level=1].name
   (powtórzenie elementu 767 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Umiejętność wroga [158501] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 4 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 마지막 코인 재사용 (스킬당 1회)\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow] 1당, 마지막 코인의 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158501].levelList[level=1].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [WalpuTenBattleFieldKnow], [WinDuel], [PenetrateDamageUp], [BeforeAttack], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 4 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Reuse the final Coin (once per Skill)\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)\n[BeforeAttack] The final Coin gains Final Power +1 for every [WalpuTenBattleFieldKnow] on self (max 2)
   PL: [WhenUse] Moc końcowa +1 za każde 4 sumy mocy efektu [Breath] na sobie i [Vibration] celu (maks. 3)\n[WhenUse] Zyskuje: [Breath] 4\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pameli</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Ponowne użycie ostatniej monety (1 raz na umiejętność)\n[WinDuel] Zyskuje na następną turę: [PenetrateDamageUp] 1 (1 raz na turę)\n[BeforeAttack] Moc końcowa ostatniej monety +1 za każdy punkt efektu [WalpuTenBattleFieldKnow] na sobie (maks. 2)
803. [Umiejętność wroga [158501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Umiejętność wroga [158501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [ReUseOnSucceedAttack] [WalpuTenWedgeMarkGold] 1 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WalpuTenWedgeMarkGold]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WalpuTenWedgeMarkGold] = 금색 표식[쐐기] / Golden Mark [Wedge]
   EN: [ReUseOnSucceedAttack] Inflict 1 [WalpuTenWedgeMarkGold]
   PL: [ReUseOnSucceedAttack] Nakłada: [WalpuTenWedgeMarkGold] 1
805. [Umiejętność wroga [158502] (ulepszenie 1) — nazwa] 빈틈 노리기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158502].levelList[level=1].name
   limit: do 40 znaków
   EN: Gap Strike
   PL: Cios w Lukę
806. [Umiejętność wroga [158502] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 3 얻음\n[WinDuel] 대상에게 [Vibration] 1 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow] 1당, 마지막 코인의 최종 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158502].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Vibration], [WinDuel], [VibrationExplosion], [BeforeAttack], [WalpuTenBattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 3)\n[WhenUse] Gain 3 [Breath]\n[WinDuel] Inflict 1 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n[BeforeAttack] The final Coin gains Final Power +1 for every [WalpuTenBattleFieldKnow] on self (max 3)
   PL: [WhenUse] Moc końcowa +1 za każde 4 sumy mocy efektu [Breath] na sobie i [Vibration] celu (maks. 3)\n[WhenUse] Zyskuje: [Breath] 3\n[WinDuel] Nakłada: [Vibration] 1 i wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n[BeforeAttack] Moc końcowa ostatniej monety +1 za każdy punkt efektu [WalpuTenBattleFieldKnow] na sobie (maks. 3)
807. [Umiejętność wroga [158502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 728 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Umiejętność wroga [158502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Umiejętność wroga [158503] (ulepszenie 1) — nazwa] 창 휩쓸기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].name
   (powtórzenie elementu 779 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Umiejętność wroga [158503] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +40%\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow] 1당, 마지막 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [WalpuTenBattleFieldKnow], [WinDuel], [VibrationExplosion], [BeforeAttack], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +40% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n[BeforeAttack] The final Coin gains Final Power +1 for every [WalpuTenBattleFieldKnow] on self (max 4)
   PL: [WhenUse] Jeśli suma mocy efektu [Breath] na sobie i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pameli</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Obrażenia +40%\n[WinDuel] Nakłada: [Vibration] 2 i wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n[BeforeAttack] Moc końcowa ostatniej monety +1 za każdy punkt efektu [WalpuTenBattleFieldKnow] na sobie (maks. 4)
811. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 749 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상의 [Vibration] 위력 1당, 피해량 +2% (최대 20%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 784 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 3, efekt 2 — opis] <color=#ff6000><mark color=#ff000040><b><u>대상이 [Switch_Vibration]이나 [FusionVibration] 상태면</color></mark></b></u>, 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 785 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 742 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Umiejętność wroga [158503] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158503].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 778 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [Umiejętność wroga [158504] (ulepszenie 1) — nazwa] 빈틈 없이 확실하게 꿰뚫어주지
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].name
   limit: do 50 znaków
   EN: My Spear Will Puncture You True.
   PL: Ma włócznia przebije cię na wylot!
818. [Umiejętność wroga [158504] (ulepszenie 1) — opis] 대상의 [WalpuTenWedgeMarkGold] 1당, 합 위력 +1 (최대 5)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[WhenUse] 모든 코인이 [SuperCoin]이 됨\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: 쐐기 사무소 해결사 파멜리</color></mark></b></u> (턴당 1회)\n- [WalpuTenBattleFieldKnow] 1 얻음\n- 피해량 +30%\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[BeforeAttack] 자신의 [WalpuTenBattleFieldKnow]과 대상의 [WalpuTenWedgeMarkGold]의 합 1당, 마지막 코인의 최종 위력 +1 (최대 8)\n[EndSkill] 대상의 [WalpuTenWedgeMarkGold] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WalpuTenWedgeMarkGold], [WhenUse], [Breath], [Vibration], [SuperCoin], [ComboSkill], [WalpuTenBattleFieldKnow], [WinDuel], [VibrationExplosion], [BeforeAttack], [EndSkill], [TabExplain]
   znaczenie tagów: [WalpuTenWedgeMarkGold] = 금색 표식[쐐기] / Golden Mark [Wedge]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ComboSkill] = 연 / Joint Combo; [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win] …
   EN: Clash Power +1 for every [WalpuTenWedgeMarkGold] on target (max 5)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[WhenUse] Convert all Coins into [SuperCoin]s\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Wedge Office[TabExplain] Fixer Pameli</color></mark></b></u> (once per turn)\n- Gain 1 [WalpuTenBattleFieldKnow]\n- Deal +30% damage\n[WinDuel] Inflict 4 [Vibration] on target, then trigger [VibrationExplosion]\n[BeforeAttack] The final Coin gains +([WalpuTenBattleFieldKnow] on self + [WalpuTenWedgeMarkGold] on target) Final Power (max 8)\n[EndSkill] Consume all [WalpuTenWedgeMarkGold] on target
   PL: Siła starcia +1 za każdy punkt efektu [WalpuTenWedgeMarkGold] celu (maks. 5)\n[WhenUse] Jeśli suma mocy efektu [Breath] na sobie i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[WhenUse] Wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>[ComboSkill]: Fikserka Biura Klin Pameli</color></mark></b></u> (1 raz na turę)\n- Zyskuje: [WalpuTenBattleFieldKnow] 1\n- Obrażenia +30%\n[WinDuel] Nakłada: [Vibration] 4 i wywołuje: [VibrationExplosion]\n[BeforeAttack] Moc końcowa ostatniej monety +1 za każdy punkt sumy efektów [WalpuTenBattleFieldKnow] na sobie i [WalpuTenWedgeMarkGold] celu (maks. 8)\n[EndSkill] Zużywa cały efekt [WalpuTenWedgeMarkGold] celu
819. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 781 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 749 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상의 [Vibration] 위력 1당, 피해량 +2% (최대 40%)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 793 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 3, efekt 2 — opis] <color=#ff6000><mark color=#ff000040><b><u>대상이 [Switch_Vibration]이나 [FusionVibration] 상태면</color></mark></b></u>, 피해량 +30%
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 785 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 742 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [Umiejętność wroga [158504] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158504].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 787 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Umiejętność wroga [158505] (ulepszenie 1) — nazwa] 숨고르기
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158505].levelList[level=1].name
   (powtórzenie elementu 757 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Umiejętność wroga [158505] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력이 6이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 3 얻음 (스킬당 1회)\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[EndBattle] 다음 턴에 [PenetrateResultUp] 1 얻음 (턴당 1회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158505].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnSucceedEvade], [Agility], [EndBattle], [PenetrateResultUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [EndBattle] = [턴 종료 시] / [Turn End]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up
   EN: [WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 3 [Breath] (once per Skill)\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n[EndBattle] Gain 1 [PenetrateResultUp] next turn (once per turn)
   PL: [WhenUse] Jeśli moc efektu [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[OnSucceedEvade] Zyskuje: [Breath] 3 (1 raz na umiejętność)\n[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n[EndBattle] Zyskuje na następną turę: [PenetrateResultUp] 1 (1 raz na turę)
827. [Umiejętność wroga [158601] (ulepszenie 1) — nazwa] 후회
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].name
   limit: do 40 znaków
   EN: Rue
   PL: Żal
828. [Umiejętność wroga [158601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +2 (최대 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40 이상이면</color></mark></b></u>, 피해량 +50%/+100%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Combustion], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +2 for every 4 [Combustion] on target (max 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>At 20+/40+ SP,</color></mark></b></u> deal +50%/+100% damage\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +2 za każde 4 punkty efektu [Combustion] celu (maks. 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>Jeśli Poczytalność na sobie wynosi co najmniej 20/40</color></mark></b></u>: obrażenia +50%/+100%\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu
829. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
830. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 721 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
831. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 5
832. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 2회 발동, [Combustion] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 723 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Umiejętność wroga [158601] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회, [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
835. [Umiejętność wroga [158701] (ulepszenie 1) — nazwa] 서글픈 노을
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158701].levelList[level=1].name
   limit: do 40 znaków
   EN: Rueful Eventide
   PL: Smętna Zorza Wieczorna
836. [Umiejętność wroga [158701] (ulepszenie 1) — opis] [WhenUse] 자신의 정신력이 40 이상이면, 다음 턴에 [ParryingResultUp] 1 얻음\n[BeforeAttack] 정신력 10 회복
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ParryingResultUp], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] At 40+ SP, gain 1 [ParryingResultUp] next turn\n[BeforeAttack] Heal 10 SP
   PL: [WhenUse] Jeśli Poczytalność wynosi co najmniej 40, zyskuje na następną turę: [ParryingResultUp] 1\n[BeforeAttack] Odzyskuje 10 pkt Poczytalności
837. [Umiejętność wroga [158701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 4
838. [Umiejętność wroga [158701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [Umiejętność wroga [158702] (ulepszenie 1) — nazwa] 깃털 방패
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158702].levelList[level=1].name
   limit: do 40 znaków
   EN: Feather Shield
   PL: Tarcza z Piór
840. [Umiejętność wroga [158702] (ulepszenie 1) — opis] [WhenUse] [Protection] 2 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>대상에게 [Combustion]이 있으면</color></mark></b></u>, 추가로 2 얻음\n[WhenUse] 자신의 정신력이 30 이상이면, 다음 턴에 [DefenseUp] 2 얻음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158702].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Protection], [Combustion], [DefenseUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [WhenUse] Gain 2 [Protection]\n- <color=#ff6000><mark color=#ff000040><b><u>If target has [Combustion]</color></mark></b></u>, gain 2 additional [Protection]\n[WhenUse] At 30+ SP, gain 2 [DefenseUp] next turn
   PL: [WhenUse] Zyskuje: [Protection] 2\n- <color=#ff6000><mark color=#ff000040><b><u>Jeśli cel ma efekt [Combustion]</color></mark></b></u>, zyskuje dodatkowo 2\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 30, zyskuje na następną turę: [DefenseUp] 2
841. [Umiejętność wroga [158702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
842. [Umiejętność wroga [158702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 841 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Umiejętność wroga [158703] (ulepszenie 1) — nazwa] 이글거리는 검
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].name
   limit: do 40 znaków
   EN: Searing Sword
   PL: Rozżarzone Ostrze
844. [Umiejętność wroga [158703] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 6당 최종 위력 +1 (최대 2)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 정신력이 40/45 이상이면, 공격 가중치 +1/+2
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [DefeatDuel], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] Final Power +1 for every 6 [Combustion] on target (max 2)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 40+/45+ SP, gain +1/+2 Atk Weight
   PL: [WhenUse] Za każde 6 punktów efektu [Combustion] celu: moc końcowa +1 (maks. 2)\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Jeśli własna Poczytalność wynosi co najmniej 40/45, waga ataku +1/+2
845. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Combustion] (licznik +3)
847. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6
849. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [Umiejętność wroga [158703] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [PhilipWax] 3 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [PhilipWax]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [PhilipWax] = 불확실한 슬픔의 감정 / Emotion of Uncertain Sorrow
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [PhilipWax]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [PhilipWax] 3
851. [Umiejętność wroga [158704] (ulepszenie 1) — nazwa] 맹렬한 돌진
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].name
   limit: do 40 znaków
   EN: Fierce Charge
   PL: Zaciekła Szarża
852. [Umiejętność wroga [158704] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 6당 최종 위력 +1 (최대 2)\n[BeforeAttack] 대상의 [Combustion] 2당 피해량 +2% (최대 30%)\n[EndSkill] 1코인 재사용 횟수만큼 정신력 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Final Power +1 for every 6 [Combustion] on target (max 2)\n[BeforeAttack] Deal +2% damage for every 2 [Combustion] on target (max 30%)\n[EndSkill] Lose (# of Coin 1 Reused) SP
   PL: [WhenUse] Za każde 6 punktów efektu [Combustion] celu: moc końcowa +1 (maks. 2)\n[BeforeAttack] Obrażenia +2% za każde 2 punkty efektu [Combustion] celu (maks. 30%)\n[EndSkill] Traci Poczytalność równą liczbie ponownych użyć monety 1
853. [Umiejętność wroga [158704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Umiejętność wroga [158704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 이 코인 재사용 (스킬당 최대 2회)
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Reuse this Coin (2 times per Skill)
   PL: [OnSucceedAttackHead] Ponownie używa tej monety (maks. 2 razy na umiejętność)
855. [Umiejętność wroga [158704] (ulepszenie 1) — moneta 1, efekt 3 — opis] [ReUseOnSucceedAttack] 대상의 [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [ReUseOnSucceedAttack] Nakłada: [Combustion] (licznik +2)
856. [Umiejętność wroga [158704] (ulepszenie 1) — moneta 1, efekt 4 — opis] [ReUseOnSucceedAttack] [PhilipWax] 2 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158704].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [PhilipWax]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [PhilipWax] = 불확실한 슬픔의 감정 / Emotion of Uncertain Sorrow
   EN: [ReUseOnSucceedAttack] Inflict 2 [PhilipWax]
   PL: [ReUseOnSucceedAttack] Nakłada: [PhilipWax] 2
857. [Umiejętność wroga [158705] (ulepszenie 1) — nazwa] 타오르는 일격
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].name
   limit: do 40 znaków
   EN: Blazing Strike
   PL: Płonący Cios
858. [Umiejętność wroga [158705] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n이 스킬을 장착한 턴에 <color=#ff6000><mark color=#ff000040><b><u>공격 스킬로 피격 시, [ResultReduction] 2 얻음</color></mark></b></u> (스킬당 1회. 턴당 최대 3회)\n[WhenUse] 메인 타겟의 [Combustion] 4당 최종 위력 +2 (최대 4)\n[BeforeAttack] 자신의 정신력이 20/40 이상이면, 피해량 +50%/+100%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ResultReduction], [WhenUse], [Combustion], [BeforeAttack], [DefeatDuel], [EndSkill]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\nDuring the turn this unit has this Skill equipped, <color=#ff6000><mark color=#ff000040><b><u>gain 2 [ResultReduction] when hit by Attack Skills</color></mark></b></u> (once per Skill; 3 times per turn)\n[WhenUse] Final Power +2 for every 4 [Combustion] on the main target (max 4)\n[BeforeAttack] At 20+/40+ SP, deal +50%/+100% damage\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>Można podjąć starcie z tą umiejętnością niezależnie od szybkości</color></mark></b></u>\nW turze, w której jednostka ma wyposażoną tę umiejętność, <color=#ff6000><mark color=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku zyskuje: [ResultReduction] 2</color></mark></b></u> (1 raz na umiejętność, maks. 3 razy na turę)\n[WhenUse] Za każde 4 punkty efektu [Combustion] głównego celu: moc końcowa +2 (maks. 4)\n[BeforeAttack] Jeśli własna Poczytalność wynosi co najmniej 20/40, obrażenia +50%/+100%\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Kończy bieżącą turę
859. [Umiejętność wroga [158705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [Umiejętność wroga [158705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10
861. [Umiejętność wroga [158705] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [Combustion] 2회 발동, [Combustion] 횟수 2 감소
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 723 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu10] Pasywka wroga: Passives_Abnormality-walpu10
- plik gry: `Passives_Abnormality-walpu10.json`

862. [[walpu10] Pasywka wroga [158001] — nazwa] 새벽 사무소 - 수호자
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158001].name
   limit: do 40 znaków
   EN: Dawn Office - Guardian
   PL: Biuro Jutrzenka - Obrońca
863. [[walpu10] Pasywka wroga [158001] — opis] 턴 시작시 남은 체력 비율이 가장 적은 아군에게 [Protection] 2 부여\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 남은 체력이 30% 이하면,</color></mark></b></u> 같은 소속 아군의 스킬 3 적중 시 대상 적에게 ‘여명의 섬광’ 사용 (턴당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158001].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Turn Start: Apply 2 [Protection] to the ally that has the lowest remaining HP percentage\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30%- HP,</color></mark></b></u> when an ally from the same faction hits using Skill 3, use the "Flash of Sunup" Skill against the targeted enemy (once per turn)
   PL: Na początku tury nakłada na sojusznika z najniższym procentem pozostałego HP: [Protection] 2\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli pozostałe HP wynosi 30% lub mniej,</color></mark></b></u> po trafieniu Umiejętnością 3 sojusznika z tej samej przynależności używa na tym wrogu ‘Błysku świtu’ (1 raz na turę)
864. [[walpu10] Pasywka wroga [158002] — nazwa] 모르겐포이어[스티그마 공방]
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158002].name
   limit: do 50 znaków
   EN: Morgenfeuer [Stigma Workshop]
   PL: Morgenfeuer [Warsztat Stigma]
865. [[walpu10] Pasywka wroga [158002] — opis] 스테이지 첫 등장 시 [DawnOfficeStigmaSOne] 0 얻음\n\n아래 조건 만족 시 [DawnOfficeStigmaSOne] 얻음\n- 기본 스킬 적중시 3 얻음 (스킬당 1회)\n· <noparse>새벽 사무소</noparse> - 수호자 패시브로 사용하는 ‘여명의 섬광’이면, 1 추가로 얻음\n· 대상에게 [Combustion]이 있으면, 1 추가로 얻음\n- (자신이 보유한 [Combustion] 발동으로 인한 피해/2) 만큼 얻음\n\n[DawnOfficeStigmaSOne]이 30이면, 강력한 스킬을 사용함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 스킬 적중시 대상에게 [Combustion]이 있으면, 해당 스킬 마지막 코인 최종 피해량의 30%만큼 흐트러짐 피해</color></mark></b></u>\n- 파괴된 코인에는 해당 효과가 발동하지 않음
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158002].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [DawnOfficeStigmaSOne], [Combustion]
   znaczenie tagów: [DawnOfficeStigmaSOne] = 새벽불 / Light of Daybreak; [Combustion] = 화상 / Burn
   EN: Upon entering the Encounter for the first time: Gain 0 [DawnOfficeStigmaSOne]\n\nGain [DawnOfficeStigmaSOne] when the following conditions are met:\n- On Hit using Base Skills: Gain 3 Stacks (once per Skill)\n · If the said Skill is "Flash of Sunup" used via the <noparse>Dawn Office</noparse> - <noparse>Guardian</noparse> Passive, gain 1 additional Stack\n · If target has [Combustion], gain 1 more\n- Gain Stacks equal to (damage taken from [Combustion] activation on self / 2)\n\nAt 30 [DawnOfficeStigmaSOne], use a powerful Skill\n\n<color=#ff6000><mark color=#ff000040><b><u>On Hit using this unit's Skills, if target has [Combustion], raise target's Stagger Threshold by 30% of the final damage dealt by the said Skill's final Coin</color></mark></b></u>\n- This effect does not activate on Cracked Coins
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [DawnOfficeStigmaSOne] 0\n\nZyskuje: [DawnOfficeStigmaSOne], gdy spełnione są poniższe warunki:\n- Po trafieniu umiejętnością podstawową: 3 (1 raz na umiejętność)\n· Jeśli to ‘Błysk Świtu’ z pasywki <noparse>Biuro Jutrzenka</noparse> - Obrońca, dodatkowo 1\n· Jeśli cel ma efekt [Combustion], dodatkowo 1\n- Tyle, ile wynosi (obrażenia od własnego efektu [Combustion] / 2)\n\nGdy [DawnOfficeStigmaSOne] wynosi 30, używa potężnej umiejętności\n\n<color=#ff6000><mark color=#ff000040><b><u>Po trafieniu własną umiejętnością, gdy cel ma efekt [Combustion]: obrażenia przełamania równe 30% końcowych obrażeń ostatniej monety</color></mark></b></u>\n- Efekt nie działa na zniszczonych monetach
866. [[walpu10] Pasywka wroga [158002] — tekst klimatyczny] A+급의 공방 무기. 해결사로서 처음 일을 시작했을 때부터 연기전쟁과 그 이후까지. 새벽녘의 해결사의 손에서 휘둘러진 검. 새벽녘의 해결사가 실적을 쌓을 때마다 스티그마 공방의 유명세는 높아졌고, 그에 대한 보답으로 스티그마 공방에서 몇 번이고 그를 위해 이 검을 개량해 주었다. 쌓여온 관록과도 같이, 이 검 또한 단조되고 개선되어 왔다. 그렇게 한때 S급이라는 평가를 받았던 무기였지만, 새벽녘의 해결사가 일선에서 물러나 다음 세대를 가르치는 사이, 필연적으로 모르겐포이어의 열기는 식어가고, 날 끝은 무뎌져 갔다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158002].flavor
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An A+ class Workshop weapon that has remained a constant companion of its wielder, <i>the Fixer at the Crack of Dawn</i>, since his first days as a Fixer through the Smoke War and its fallout. Every contract successfully carried out by the Fixer added to Stigma Workshop's fame, and as a show of gratitude, they repeatedly upgraded and expanded the weapon's capabilities. Just as the Fixer's seasoned renown was built up over time, this blade, too, was forged, remade, and sharpened by the years. \nMorgenfeuer, once regarded as an S-class weapon, inevitably lost its fervor and edge in the twilight years of the Fixer at the Crack of Dawn as he withdrew from the front lines of the Fixer business in favor of teaching the next generation.
   PL: Broń warsztatowa klasy A+. Od pierwszych dni w fachu Fiksera, przez Wojnę Dymną i to, co po niej nastało. Miecz, którym władała ręka Fiksera o brzasku. Z każdym jego dokonaniem rosła sława Warsztatu Stigma, a ten w podzięce raz po raz udoskonalał dla niego to ostrze. Tak jak narastało doświadczenie, tak i miecz był przekuwany i ulepszany. Kiedyś uchodził za oręż klasy S, lecz gdy Fikser o brzasku zszedł z pierwszej linii, by uczyć następne pokolenie, żar Morgenfeuera nieuchronnie stygł, a jego ostrze tępiało.
867. [[walpu10] Pasywka wroga [158003] — nazwa] 스티그마 공방 무기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158003].name
   limit: do 40 znaków
   EN: Stigma Workshop Weaponry
   PL: Broń Warsztatu Stigma
868. [[walpu10] Pasywka wroga [158003] — opis] 자신의 스킬로 [Combustion]을 부여할 때, 부여하는 [Combustion] 위력 및 횟수 수치 +1\n- 자신의 스킬이 적중한 적의 [Combustion] 횟수가 3 미만이면, 대상의 [Combustion] 횟수 1 증가
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158003].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When this unit inflicts [Combustion] using its Skills, inflict +1 more [Combustion] Potency and Count\n- If an enemy hit by this unit's Skills has fewer than 3 [Combustion] Count, inflict +1 [Combustion] Count on the target
   PL: Przy nakładaniu efektu [Combustion] własną umiejętnością: moc i licznik +1\n- Jeśli licznik efektu [Combustion] wroga trafionego własną umiejętnością jest mniejszy niż 3, nakłada na cel: [Combustion] (licznik +1)
869. [[walpu10] Pasywka wroga [158004] — nazwa] 새벽녘의 해결사
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158004].name
   limit: do 50 znaków
   EN: The Fixer at the Crack of Dawn
   PL: Fikser o Brzasku
870. [[walpu10] Pasywka wroga [158004] — opis] 모든 수감자가 정신력 20 회복 (전투당 1회, 빼기 코인 인격은 감소로 적용)\n\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면, 효과가 강화 되어, [Combustion] 효과로 받는 피해량 -75%\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158004].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [PanicChangeLock]
   znaczenie tagów: [Combustion] = 화상 / Burn; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: All Sinners heal 20 SP (once per Encounter; Minus Coin Identities lose SP instead)\n\nTake -50% damage from [Combustion] (rounded down)\n- At lower than 50% HP, this effect is enhanced and this unit takes -75% damage from [Combustion]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: Wszyscy Grzesznicy odzyskują 20 pkt Poczytalności (1 raz na walkę; Tożsamości z monetami ujemnymi tracą ją)\n\nObrażenia otrzymywane od efektu [Combustion] -50% (z zaokrągleniem w dół)\n- Przy HP poniżej 50% efekt się wzmacnia: obrażenia od efektu [Combustion] -75%\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45
871. [[walpu10] Pasywka wroga [158101] — nazwa] 새벽 사무소 - 선배
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158101].name
   limit: do 40 znaków
   EN: Dawn Office - Seonbae
   PL: Biuro Jutrzenka - Starsza Koleżanka
872. [[walpu10] Pasywka wroga [158101] — opis] 턴 시작시 속도가 빠른 아군에게 [ParryingResultUp] 2 부여\n- 속도가 동일하면, 필립, 살바도르, 유나 순으로 부여함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 남은 체력이 30% 이하면,</color></mark></b></u> 같은 소속 아군의 스킬 3 적중 시 대상 적에게 ‘<noparse>연계</noparse>’ 사용 (턴당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158101].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, <noparse>, </noparse>, \n, [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn Start: Apply 2 [ParryingResultUp] to the ally with the fastest Speed\n- If Speed is equal, prioritize Philip, Salvador, then Yuna\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30%- HP,</color></mark></b></u> when an ally from the same faction hits using Skill 3, use "<noparse>Seconded Offensive</noparse>" against the targeted enemy (once per turn)
   PL: Na początku tury nakłada na szybkiego sojusznika: [ParryingResultUp] 2\n- Przy równej szybkości w kolejności: Philip, Salvador, Yuna\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli pozostałe HP wynosi 30% lub mniej,</color></mark></b></u> po trafieniu Umiejętnością 3 sojusznika z tej samej przynależności używa na tym wrogu ‘<noparse>Wspólne natarcie</noparse>’ (1 raz na turę)
873. [[walpu10] Pasywka wroga [158102] — nazwa] 포이어팔터[스티그마 공방]
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158102].name
   limit: do 50 znaków
   EN: Feuerfalter [Stigma Workshop]
   PL: Feuerfalter [Warsztat Stigma]
874. [[walpu10] Pasywka wroga [158102] — opis] 스테이지 첫 등장 시 [DawnOfficeStigmaYOne] 0 얻음\n\n아래 조건 만족 시 [DawnOfficeStigmaYOne] 얻음\n- 기본 스킬 적중시 3 얻음 (스킬당 1회)\n· <noparse>새벽 사무소</noparse> - 선배 패시브로 사용하는 ‘<noparse>연계</noparse>’이면, 1 추가로 얻음\n· 대상에게 [Combustion]이 있으면, 1 추가로 얻음\n- (자신이 보유한 [Combustion] 발동으로 인한 피해/2) 만큼 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[DawnOfficeStigmaYOne]이 30이면, 강력한 스킬을 사용함</color></mark></b></u>
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158102].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [DawnOfficeStigmaYOne], [Combustion]
   znaczenie tagów: [DawnOfficeStigmaYOne] = 불꽃나비의 관 / Fire Butterfly Coffin; [Combustion] = 화상 / Burn
   EN: Upon entering the Encounter for the first time: Gain 0 [DawnOfficeStigmaYOne]\n\nGain [DawnOfficeStigmaYOne] when the following conditions are met:\n- On Hit using Base Skills: Gain 3 Stacks (once per Skill)\n · If the said Skill is "<noparse>Seconded Offensive</noparse>" used via the <noparse>Dawn Office</noparse> - Seonbae Passive, gain 1 additional Stack\n · If target has [Combustion], gain 1 more\n- Gain Stacks equal to (damage taken from [Combustion] activation on self / 2)\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30 [DawnOfficeStigmaYOne], use a powerful Skill</color></mark></b></u>
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [DawnOfficeStigmaYOne] 0\n\nZyskuje: [DawnOfficeStigmaYOne], gdy spełnione są poniższe warunki:\n- Po trafieniu umiejętnością podstawową: 3 (1 raz na umiejętność)\n· Jeśli to ‘<noparse>Wspólne natarcie</noparse>’ z pasywki <noparse>Biuro Jutrzenka</noparse> - Starszy kolega, dodatkowo 1\n· Jeśli cel ma efekt [Combustion], dodatkowo 1\n- Tyle, ile wynosi (obrażenia od własnego efektu [Combustion] / 2)\n\n<color=#ff6000><mark color=#ff000040><b><u>Gdy [DawnOfficeStigmaYOne] wynosi 30, używa potężnej umiejętności</color></mark></b></u>
875. [[walpu10] Pasywka wroga [158102] — tekst klimatyczny] 캐리어 또는 악기 케이스와 같이 생긴 이 무기를 쓰는 이유는 명확하다. 첫 번째는 일상에 녹아들기 위함이다. 전투에서 활용하기 어렵고 복잡한 유형의 무기는 오히려 그 비효율성 때문에 무기로 인식되지 않을 확률이 높다.\n두 번째는 캐리어의 모양, 그 자체로 인해 생기는 수납력이다. 그렇기에 무언가를 담는 형태의 무기는 제뱌찌 협회에서 적극적으로 사용한다.\n다만, 이러한 장점과 별개로 공방 장비를 쓰는 이들 사이에서 평가는 좋지 않다. 이 무기를 다루기 위해 투자한 시간을 다른 무기에 쏟았다면, 더 강해졌을 것이라거나, 겉멋이나 든 요즘 해결사들이 쓰는 장비라는 말을 종종 들을 수 있다. \n이러한 까다로운 장비를 들고 있는 사람을 만났을 때, 그 사람이 고등급 해결사, 혹은 직책 높은 조직원이라는 것은… 역설적이게도 다른 의미를 가진다. 그렇기에 공방에서 이 장비의 명칭은 캐리어가 아닌 관, 코핀으로 불리고 있다. 그리고 관에는 으레 나비가 따라붙는다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158102].flavor
   limit: do 1730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The appeal of a weapon shaped like a suitcase or a musical instrument case is clear enough.\n\nFirst, the user may blend into the cover of daily life without raising alarm. Though arms of this sort are unwieldy and complicated to make use of in battle, that perceived shortcoming makes them less likely to be recognized as tools of killing.\n\nSecondly, weapons fashioned into the form of a case afford storage capacity. Container-shaped arms, for example, are actively used by the Fixers of the Devyat' Association.\n\nSuch convenience, however, does not automatically win favors from those who elect Workshop gear as their weapon of choice. The common opinion is that anyone who invests so much time in mastering this sort of weaponry would be better served by training with something else—in fact, the user would often hear snide remarks from other combatants, ranging from "Fixers these days" to "showy and pretentious."\n\nBut should one let this reputation for impracticality drop one's guard when facing an opponent armed with such a finicky piece of equipment, especially if they happen to be a high-ranking Fixer or a Syndicate officer, one will find that the laughable "containers" or "cases" carry quite a different weight—a weight grave enough for any Workshop worth its name to call them "coffins." And coffins, as a matter of fact, have a way of inviting butterflies.
   PL: Powód, dla którego używa się tej broni, przypominającej walizkę albo futerał na instrument, jest oczywisty. Po pierwsze: by wtopić się w codzienność. Broń trudna w użyciu i skomplikowana, właśnie przez swoją niewygodę, ma spore szanse w ogóle nie zostać wzięta za broń.\nPo drugie: pojemność, jaka wynika z samego kształtu walizki. Dlatego broń zdolną coś pomieścić chętnie stosuje Stowarzyszenie Devyat'.\nMimo tych zalet wśród użytkowników sprzętu warsztatowego nie cieszy się jednak dobrą opinią. Nieraz można usłyszeć, że gdyby czas poświęcony na jej opanowanie przeznaczyć na inną broń, byłoby się silniejszym, albo że to sprzęt dla dzisiejszych Fikserów na pokaz. \nLecz gdy spotyka się kogoś z tak kapryśnym sprzętem w ręku, to, że jest Fikserem wysokiej rangi albo wysoko postawionym członkiem Syndykatu… paradoksalnie znaczy już coś innego. Dlatego w warsztatach ten sprzęt nazywa się nie Carrier, lecz trumną, Coffin. A za trumną, jak to zwykle bywa, ciągną motyle.
876. [[walpu10] Pasywka wroga [158103] — nazwa] 스티그마 공방 무기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158103].name
   (powtórzenie elementu 867 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [[walpu10] Pasywka wroga [158103] — opis] 자신의 스킬로 [Combustion]을 부여할 때, 부여하는 [Combustion] 위력 및 횟수 수치 +1\n- 자신의 스킬이 적중한 적의 [Combustion] 횟수가 3 미만이면, 대상의 [Combustion] 횟수 1 증가
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158103].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
878. [[walpu10] Pasywka wroga [158104] — nazwa] 고독한 해결사
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158104].name
   limit: do 40 znaków
   EN: The Lone Fixer
   PL: Samotny Fikser
879. [[walpu10] Pasywka wroga [158104] — opis] <color=#ff6000><mark color=#ff000040><b><u>턴 종료시 다른 아군이 없으면 [LoneFixer]를 얻음</color></mark></b></u>\n\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면, 효과가 강화 되어, [Combustion] 효과로 받는 피해량 -75%\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158104].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [LoneFixer], [Combustion], [PanicChangeLock]
   znaczenie tagów: [LoneFixer] = 고독한 해결사 / The Lone Fixer; [Combustion] = 화상 / Burn; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: <color=#ff6000><mark color=#ff000040><b><u>Turn End: If there are no other allies remaining on the field, gain [LoneFixer]</color></mark></b></u>\n\nTake -50% damage from [Combustion] (rounded down)\n- At lower than 50% HP, this effect is enhanced and this unit takes -75% damage from [Combustion]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: <color=#ff6000><mark color=#ff000040><b><u>Jeśli na koniec tury nie ma innych sojuszników, zyskuje efekt [LoneFixer]</color></mark></b></u>\n\nObrażenia otrzymywane od efektu [Combustion] -50% (z zaokrągleniem w dół)\n- Przy HP poniżej 50% efekt się wzmacnia: obrażenia od efektu [Combustion] -75%\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45
880. [[walpu10] Pasywka wroga [158104] — tekst klimatyczny] “고독이 뭔지 알아? 소중했던 사람이 멀리 떠나버려서, 더 이상 함께 점심을 먹을 수 없다는 거. 나한텐 그게 고독이더라고. 되도록… 필립, 너는 고독이라는 걸 이해할 일이 없었으면 좋겠네.”
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158104].flavor
   limit: do 330 znaków
   EN: "Do you know what loneliness is? It's when someone you held dear has gone far away, and you can't sit down to lunch with them anymore. That's what loneliness means to me, anyway. I just hope... that you never have to find out what it feels like, Philip."
   PL: “Wiesz, czym jest samotność? Tym, że ktoś ci drogi odszedł daleko i już nigdy nie zjecie razem obiadu. Dla mnie to właśnie jest samotność. Chciałabym… żebyś ty, Philipie, nigdy nie musiał zrozumieć, co to takiego.”
881. [[walpu10] Pasywka wroga [158201] — nazwa] 스티그마 공방 무기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158201].name
   (powtórzenie elementu 867 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [[walpu10] Pasywka wroga [158201] — opis] 자신의 스킬로 [Combustion]을 부여할 때, 부여하는 [Combustion] 위력 및 횟수 수치 +1\n- 자신의 스킬이 적중한 적의 [Combustion] 횟수가 3 미만이면, 대상의 [Combustion] 횟수 1 증가
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158201].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [[walpu10] Pasywka wroga [158202] — nazwa] 격정
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158202].name
   limit: do 40 znaków
   EN: Passion
   PL: Namiętność
884. [[walpu10] Pasywka wroga [158202] — opis] <color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40 이상이면,</color></mark></b></u> 코인 위력이 1/2씩 증가
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>
   EN: <color=#ff6000><mark color=#ff000040><b><u>At 20+/40+ SP,</color></mark></b></u> Coin Power +1/+2
   PL: <color=#ff6000><mark color=#ff000040><b><u>Jeśli własna Poczytalność wynosi co najmniej 20/40,</color></mark></b></u> moc monety rośnie o 1/2
885. [[walpu10] Pasywka wroga [158203] — nazwa] 새벽 사무소 - 신입
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158203].name
   limit: do 40 znaków
   EN: Dawn Office - Rookie
   PL: Biuro Jutrzenka - Nowicjusz
886. [[walpu10] Pasywka wroga [158203] — opis] [Combustion] 효과로 받는 피해량 -40% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n체력이 0이 되면…
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158203].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [PanicChangeLock]
   znaczenie tagów: [Combustion] = 화상 / Burn; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: Take -40% damage from [Combustion] (rounded down)\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45\n\nWhen HP reaches 0...
   PL: Obrażenia otrzymywane od efektu [Combustion] -40% (z zaokrągleniem w dół)\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45\n\nGdy HP spadnie do 0…
887. [[walpu10] Pasywka wroga [158301] — nazwa] 불굴
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158301].name
   limit: do 40 znaków
   EN: Unrelenting
   PL: Niezłomność
888. [[walpu10] Pasywka wroga [158301] — opis] <color=#ff6000><mark color=#ff000040><b><u>이번 전투에서 체력이 0이 되는 피해를 받았을 때,</color></mark></b></u> 다음 효과가 발동 (전투당 1회)\n- 해당 피해를 받지 않고 해당 턴 동안 체력이 1 미만으로 감소하지 않음\n- 턴 종료 시, 최대 체력의 50%만큼 체력 회복\n- 이 효과가 발동되었으면, 이번 전투 동안 받는 피해량 -20%
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158301].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: <color=#ff6000><mark color=#ff000040><b><u>In this Encounter, when this unit takes damage that brings its HP down to 0,</color></mark></b></u> apply the following effects (once per Encounter):\n- Nullify that damage; then, this unit's HP cannot drop below 1 for the turn\n- Turn End: Heal 50% HP\n- If this effect was activated, take -20% damage for this Encounter
   PL: <color=#ff6000><mark color=#ff000040><b><u>Po otrzymaniu w tej walce obrażeń sprowadzających HP do 0,</color></mark></b></u> aktywuje się następujący efekt (1 raz na walkę):\n- Nie otrzymuje tych obrażeń, a HP nie spada w tej turze poniżej 1\n- Na koniec tury odzyskuje HP równe 50% maks. HP\n- Po aktywacji tego efektu otrzymywane obrażenia -20% do końca walki
889. [[walpu10] Pasywka wroga [158302] — nazwa] 쐐기 사무소
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158302].name
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
890. [[walpu10] Pasywka wroga [158302] — opis] 스테이지 첫 등장 시, 아래 효과 적용\n- 정신력 45 회복\n- 모든 쐐기 사무소 소속 아군에게 [WalpuTenWedgeOffice] 3 부여\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태인 아군이 있으면</color></mark></b></u> 쐐기 사무소 대표 오스카가 [SupportProtect] 2 얻음 (자신 제외)\n<color=#ff6000><mark color=#ff000040><b><u>전투 중 아군이 흐트러지면</color></mark></b></u>, 쐐기 사무소 대표 오스카가 [SupportProtect] 1 얻음 (턴당 1회, 상시 체크)\n- 위 두 효과로 [SupportProtect] 획득 시 쐐기 사무소 대표 오스카가 흐트러짐 상태면, 흐트러짐을 해제 (강제 흐트러짐 제외)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158302].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WalpuTenWedgeOffice], [SupportProtect], [TabExplain]
   znaczenie tagów: [WalpuTenWedgeOffice] = 쐐기 사무소 / Wedge Office; [SupportProtect] = 원호 방어 / Assist Defense
   EN: Upon entering the Encounter for the first time, activate the following effects:\n- Heal 45 SP\n- Apply 3 [WalpuTenWedgeOffice] to all Wedge Office[TabExplain] allies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If an ally is Staggered,</color></mark></b></u> Wedge Office[TabExplain] Rep Oscar gains 2 [SupportProtect] (excluding self)\n<color=#ff6000><mark color=#ff000040><b><u>When an ally becomes Staggered during combat,</color></mark></b></u> Wedge Office[TabExplain] Rep Oscar gains 1 [SupportProtect] (once per turn; checked continuously)\n- If Wedge Office[TabExplain] Rep Oscar is Staggered when gaining [SupportProtect] from the above two effects, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym pojawieniu się na etapie:\n- Odzyskuje 45 pkt Poczytalności\n- Nakłada na wszystkich sojuszników z Biura Klin: [WalpuTenWedgeOffice] 3\n\nNa początku tury, <color=#ff6000><mark color=#ff000040><b><u>jeśli któryś sojusznik jest przełamany,</color></mark></b></u> szef Biura Klin, Oscar, zyskuje: [SupportProtect] 2 (poza sobą)\n<color=#ff6000><mark color=#ff000040><b><u>Gdy sojusznik zostaje przełamany w walce,</color></mark></b></u> szef Biura Klin, Oscar, zyskuje: [SupportProtect] 1 (1 raz na turę, sprawdzane na bieżąco)\n- Jeśli przy zyskaniu [SupportProtect] z powyższych dwóch efektów Oscar jest przełamany, przełamanie ustaje (poza przełamaniem wymuszonym)
891. [[walpu10] Pasywka wroga [158303] — nazwa] 쐐기 원호
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158303].name
   limit: do 40 znaków
   EN: Assistance of the Wedge
   PL: Wsparcie Klina
892. [[walpu10] Pasywka wroga [158303] — opis] 자신을 포함한 아군이 아래 조건 만족시, [WalpuTenComboWedge] 1 얻음 (조건별로 캐릭터당 턴당 1회)\n해당 캐릭터가 쐐기 사무소 소속이면, 대신 [WalpuTenComboWedge] 2 얻음\n- 스킬 사용시\n- 합 승리시\n- 자신의 기본 스킬로 [VibrationExplosion] 발생시
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158303].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [WalpuTenComboWedge], [VibrationExplosion], [TabExplain]
   znaczenie tagów: [WalpuTenComboWedge] = 승기 / Momentum; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: When an ally, including this unit, meets the following conditions, gain 1 [WalpuTenComboWedge] (once per condition per character per turn)\nIf the said character is in "Wedge Office[TabExplain]", gain 2 [WalpuTenComboWedge] instead\n- On Skill Use\n- On Clash Win\n- When triggering [VibrationExplosion] using Base Skills
   PL: Gdy ta jednostka lub sojusznik spełni poniższy warunek, zyskuje: [WalpuTenComboWedge] 1 (dla każdego warunku 1 raz na postać na turę)\nJeśli ta postać należy do Biura Klin, zamiast tego zyskuje: [WalpuTenComboWedge] 2\n- Użycie umiejętności\n- Wygrane starcie\n- Wywołanie efektu [VibrationExplosion] własną umiejętnością podstawową
893. [[walpu10] Pasywka wroga [158303] — tekst klimatyczny] 대부분의 해결사 사무소는 협력을 통해 서로의 부족함을 보완한다.\n그중에서도 호흡이 잘 맞는 사무소들은 더 많은 정보를 교류하고 신뢰를 쌓아 형제처럼 지내기도 한다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158303].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Most Fixer Offices work together to make up for one another's shortcomings.\n\nSome Offices, however, find themselves so perfectly in sync that their partnership grows into something more. As they exchange information and forge deeper bonds of trust, they may eventually come to regard one another as siblings.
   PL: Większość biur Fikserów współpracuje, by wzajemnie uzupełniać swoje braki.\nTe, które szczególnie dobrze się zgrywają, wymieniają coraz więcej informacji, budują zaufanie i bywają jak rodzeństwo.
894. [[walpu10] Pasywka wroga [158304] — nazwa] 쐐기식 창술
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158304].name
   limit: do 40 znaków
   EN: Wedge-style Spearmanship
   PL: Włócznictwo Stylu Klina
895. [[walpu10] Pasywka wroga [158304] — opis] [VibrationExplosion]로 가하는 흐트러짐 피해량 +10%\n턴 시작 시 [PenetrateResultUp], [PenetrateDamageUp] 1 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>현재 체력 비율이 50% 이상이거나 보호막을 보유한 대상에게 가하는 피해량 +20%</color></mark></b></u>\n\n기본 스킬로 피해를 줄 때 대상의 방어 레벨이 적중한 스킬의 공격 레벨보다 높으면, 수치 차이 1당 피해량 +2% (최대 30%)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158304].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [VibrationExplosion], [PenetrateResultUp], [PenetrateDamageUp]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: +10% to Stagger Threshold raised by [VibrationExplosion]\nTurn Start: Gain 1 [PenetrateResultUp] and [PenetrateDamageUp]\n\n<color=#ff6000><mark color=#ff000040><b><u>Deal +20% damage to targets at 50%+ current HP and targets that have Shield</color></mark></b></u>\n\nWhen dealing damage using Base Skills, if the target's Defense Level is higher than the Offense Level of the Skill that hit, deal +2% damage for every 1 Level of difference (max 30%)
   PL: Obrażenia przełamania od efektu [VibrationExplosion] +10%\nNa początku tury zyskuje: [PenetrateResultUp], [PenetrateDamageUp] 1\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia zadawane celom z co najmniej 50% obecnego HP lub z Tarczą +20%</color></mark></b></u>\n\nPrzy zadawaniu obrażeń umiejętnością podstawową, jeśli poziom obrony celu przewyższa poziom ataku trafiającej umiejętności: obrażenia +2% za każdy 1 poziom różnicy (maks. 30%)
896. [[walpu10] Pasywka wroga [158304] — tekst klimatyczny] 창끝을 날카롭게 가는 것만으로는 관통력을 높이는 데 한계가 있고, 특허 받은 합금이나 유적에서 발견되는 재료로 만든 창은 어지간한 사무소의 몇년치 예산과 맞먹는다. 반면 주변에 흐르는 바람을 무기에 휘감는 기술은, 다루는 공방이 많고 들어가는 값에 비해 관통력 또한 뛰어나다.\n\n쐐기 사무소의 창도 이러한 기술을 다루는 공방에서 만들어졌다. 이는 회전을 적극적으로 섞는 쐐기 사무소의 창술과 합쳐져, 여태껏 수많은 적을 꿰뚫었다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158304].flavor
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There is only so much piercing power to be gained from sharpening a spearhead. Spears forged from Patented alloys or rare materials recovered from the Ruins may offer greater results, but their price can rival several years' worth of an ordinary Fixer Office's budget. A far more economical approach is to harness the surrounding currents of wind and coil them around the weapon, granting it formidable piercing power at a fraction of the cost. The technique is well-established, with many Workshops offering their own implementations.\n\nWedge Office's spears are the handiwork of one such Workshop. Combined with the Office's distinctive spearwork, which makes masterful use of twisting and rotational movements, these weapons have run countless foes through.
   PL: Samym ostrzeniem grotu nie da się w nieskończoność zwiększać przebicia, a włócznie z opatentowanych stopów albo materiałów znajdowanych w Ruinach kosztują tyle, ile kilkuletni budżet przeciętnego biura. Za to technika owijania broni krążącym wokół wiatrem jest znana w wielu warsztatach i jak na swoją cenę daje znakomite przebicie.\n\nWłócznie Biura Klin też powstały w warsztacie stosującym tę technikę. W połączeniu ze stylem walki włócznią Biura Klin, chętnie sięgającym po ruch obrotowy, przebiły już niezliczonych wrogów.
897. [[walpu10] Pasywka wroga [158401] — nazwa] 쐐기 박기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158401].name
   limit: do 40 znaków
   EN: Wedge Drive
   PL: Wbicie Klina
898. [[walpu10] Pasywka wroga [158401] — opis] 아래 조건 중 하나라도 만족하면 [WalpuTenBattleFieldKnow] 1 얻음 (턴당 1회)\n- 전투 중 적이 사망했거나 흐트러짐 상태가 될 경우\n- <color=#ff6000><mark color=#ff000040><b><u>부정적인 효과가 4종류 이상 있는 대상에게 공격 적중 시</color></mark></b></u>\n- [WalpuTenWedgeMarkSilver]가 있는 대상에게 공격 적중 시\n\n관통 스킬로 마지막 코인 적중 시 메인 타겟에게 [WalpuTenWedgeMarkGold] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158401].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WalpuTenBattleFieldKnow], [WalpuTenWedgeMarkSilver], [WalpuTenWedgeMarkGold]
   znaczenie tagów: [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [WalpuTenWedgeMarkSilver] = 은색 표식[쐐기] / Silver Mark [Wedge]; [WalpuTenWedgeMarkGold] = 금색 표식[쐐기] / Golden Mark [Wedge]
   EN: When any of the following conditions are met, gain 1 [WalpuTenBattleFieldKnow] (once per turn)\n- When an enemy is defeated or becomes Staggered during combat\n- <color=#ff6000><mark color=#ff000040><b><u>On Hit against a target that has 4 or more types of negative effect</color></mark></b></u>\n- On Hit against a target that has [WalpuTenWedgeMarkSilver]\n\nOn final Coin Hit using Pierce Skills, inflict 1 [WalpuTenWedgeMarkGold] on the main target (once per Skill)
   PL: Spełnienie któregokolwiek z poniższych warunków daje: [WalpuTenBattleFieldKnow] 1 (1 raz na turę)\n- Wróg ginie albo zostaje przełamany w walce\n- <color=#ff6000><mark color=#ff000040><b><u>Trafienie atakiem celu z co najmniej 4 rodzajami negatywnych efektów</color></mark></b></u>\n- Trafienie atakiem celu z efektem [WalpuTenWedgeMarkSilver]\n\nPo trafieniu ostatnią monetą umiejętności typu Przebicie nakłada na główny cel: [WalpuTenWedgeMarkGold] 1 (1 raz na umiejętność)
899. [[walpu10] Pasywka wroga [158402] — nazwa] 도시의 사냥꾼
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158402].name
   limit: do 40 znaków
   EN: Hunters of the City
   PL: Łowcy Miasta
900. [[walpu10] Pasywka wroga [158402] — opis] 스테이지 첫 등장시, 정신력 45 회복\n\n턴 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 25%)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158402].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Upon entering the Encounter for the first time, heal 45 SP\n\nTurn End: At 10+ [Breath] Potency, gain 1 [Agility] next turn\n\nAt 20+ [Breath] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 25%)
   PL: Przy pierwszym pojawieniu się na etapie odzyskuje 45 pkt Poczytalności\n\nJeśli na koniec tury moc efektu [Breath] na sobie wynosi co najmniej 10, zyskuje na następną turę: [Agility] 1\n\nJeśli moc efektu [Breath] na sobie przekracza 20: obrażenia krytyczne umiejętności podstawowych +(nadwyżka)% (maks. 25%)
901. [[walpu10] Pasywka wroga [158402] — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158402].flavor
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The streets of the City are never short of vile and savage company after dark. Rats desperate to turn their lives around, denizens of the Backstreets harboring dreams of revenge, Syndicates and Fingers embroiled in struggles over their interests... and, of course, the Sweepers.\n\nFor all the fortunes to be made from working after sundown, few Fixers are eager to accept such contracts. There are, however, those who find their greatest opportunities precisely where others dare not tread.\n\nThe discernment to read any situation with remarkable precision. The swiftness and thoroughness to bring a job to its conclusion without inviting further trouble. With these two qualities as its greatest assets, Wedge Office has weathered every contract and walked away with the handsome compensation that follows.
   PL: Nocne ulice Miasta zawsze roją się od tego, co podłe i dzikie.\nSzczury marzące o odmianie losu, mieszkańcy Zaułków śniący o zemście, Syndykaty i Palce szarpiące się o zyski, a do tego jeszcze Zamiatacze.\nDlatego zlecenia wykonywane nocą, choć zwykle sowicie płatne, nie cieszą się wzięciem.\nSą jednak tacy, którzy w owych północnych zleceniach widzą swoją szansę.\nZnakomity zmysł oceny sytuacji i szybkie, szczelne domknięcie sprawy, po którym nie zostaje żadne zmartwienie.\nUzbrojone w te dwie rzeczy Biuro Klin za każdym razem wychodziło cało i zgarniało sowitą zapłatę.
902. [[walpu10] Pasywka wroga [158501] — nazwa] 쐐기 박기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158501].name
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
903. [[walpu10] Pasywka wroga [158501] — opis] 합 시작 시 [WalpuTenBattleFieldKnow] 1 얻음 (턴당 1회)\n\n관통 스킬로 마지막 코인 적중 시 메인 타겟에게 [WalpuTenWedgeMarkSilver] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158501].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WalpuTenBattleFieldKnow], [WalpuTenWedgeMarkSilver]
   znaczenie tagów: [WalpuTenBattleFieldKnow] = 전장 파악 / Field Analysis; [WalpuTenWedgeMarkSilver] = 은색 표식[쐐기] / Silver Mark [Wedge]
   EN: Clash Start: Gain 1 [WalpuTenBattleFieldKnow] (once per turn)\n\nOn Pierce Skill final Coin Hit, inflict 1 [WalpuTenWedgeMarkSilver] on the main target (once per Skill)
   PL: Na początku starcia zyskuje: [WalpuTenBattleFieldKnow] 1 (1 raz na turę)\n\nPo trafieniu ostatnią monetą umiejętności typu Przebicie nakłada na główny cel: [WalpuTenWedgeMarkSilver] 1 (1 raz na umiejętność)
904. [[walpu10] Pasywka wroga [158502] — nazwa] 도시의 사냥꾼
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158502].name
   (powtórzenie elementu 899 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
905. [[walpu10] Pasywka wroga [158502] — opis] 스테이지 첫 등장시, 정신력 45 회복\n\n턴 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 25%)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158502].desc
   (powtórzenie elementu 900 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [[walpu10] Pasywka wroga [158502] — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158502].flavor
   (powtórzenie elementu 901 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
907. [[walpu10] Pasywka wroga [158601] — nazwa] 스티그마 공방 무기
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158601].name
   (powtórzenie elementu 867 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [[walpu10] Pasywka wroga [158601] — opis] 자신의 스킬로 [Combustion]을 부여할 때, 부여하는 [Combustion] 위력 및 횟수 수치 +1\n- 자신의 스킬이 적중한 적의 [Combustion] 횟수가 3 미만이면, 대상의 [Combustion] 횟수 1 증가
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158601].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
909. [[walpu10] Pasywka wroga [158602] — nazwa] 격정
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158602].name
   (powtórzenie elementu 883 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [[walpu10] Pasywka wroga [158602] — opis] <color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40 이상이면</color></mark></b></u>, 코인 위력이 1/2씩 증가\n\n<color=#ff6000><mark color=#ff000040><b><u>체력이 50% 이하면</color></mark></b></u>, 최종 위력 +1
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158602].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: <color=#ff6000><mark color=#ff000040><b><u>At 20+/40+ SP,</color></mark></b></u> Coin Power +1/+2\n\n<color=#ff6000><mark color=#ff000040><b><u>At 50%- HP,</color></mark></b></u> Final Power +1
   PL: <color=#ff6000><mark color=#ff000040><b><u>Poczytalność min. 20/40</color></mark></b></u>: moc monety +1/2\n\n<color=#ff6000><mark color=#ff000040><b><u>HP maks. 50%</color></mark></b></u>: moc końc. +1
911. [[walpu10] Pasywka wroga [158603] — nazwa] 새벽 사무소 - 신입
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158603].name
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
912. [[walpu10] Pasywka wroga [158603] — opis] 스테이지 첫 등장시, 정신력 45 회복\n[Combustion] 효과로 받는 피해량 -40% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n체력이 10이 되면…
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158603].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [PanicChangeLock]
   znaczenie tagów: [Combustion] = 화상 / Burn; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: Upon entering the Encounter for the first time, heal 45 SP\nTake -40% damage from [Combustion] (rounded down)\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 45\n\nAt 10 HP...
   PL: Przy pierwszym pojawieniu się na etapie odzyskuje 45 pkt Poczytalności\nObrażenia otrzymywane od efektu [Combustion] -40% (z zaokrągleniem w dół)\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45\n\nGdy HP spadnie do 10…
913. [[walpu10] Pasywka wroga [158701] — nazwa] 격정
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158701].name
   (powtórzenie elementu 883 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [[walpu10] Pasywka wroga [158701] — opis] 턴 종료시 흐트러짐 상태가 아니라면 모든 적에게 [Combustion] 2 부여\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40/45 이상이면</color></mark></b></u>, 최종 위력이 1/2/3씩 증가\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 체력이 50% 이하면</color></mark></b></u>, 최종 위력 +1
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158701].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Turn End: If this unit is not Staggered, inflict 2 [Combustion] on all enemies\n\n<color=#ff6000><mark color=#ff000040><b><u>At 20+/40+/45+ SP,</color></mark></b></u> Final Power +1/+2/+3\n\n<color=#ff6000><mark color=#ff000040><b><u>At 50%- HP,</color></mark></b></u> Final Power +1
   PL: Na koniec tury bez przełamania: [Combustion] 2 na wrogów\n\n<color=#ff6000><mark color=#ff000040><b><u>Poczytalność min. 20/40/45</color></mark></b></u>: moc końc. +1/2/3\n\n<color=#ff6000><mark color=#ff000040><b><u>HP maks. 50%</color></mark></b></u>: moc końc. +1
915. [[walpu10] Pasywka wroga [158702] — nazwa] 불안정한 자아의 껍질
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158702].name
   limit: do 40 znaków
   EN: Unstable Shell of Ego
   PL: Niestabilna Skorupa Ego
916. [[walpu10] Pasywka wroga [158702] — opis] 피격 시 공격자에게 [Combustion]을 부여하는 [PhilipShield] 상태와 공격 적중 시 대상에게 [Combustion]을 부여하는 [PhilipSword] 상태가 반복됨\n\n[PhilipReady]가 0이면, ‘타오르는 일격’을 사용함\n- 해당 턴 종료 후 다음 턴에 다시 [PhilipReady] 4 얻음
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158702].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [PhilipShield], [PhilipSword], [PhilipReady], [TabExplain]
   znaczenie tagów: [Combustion] = 화상 / Burn; [PhilipShield] = 깃털 방패 / Feather Shield; [PhilipSword] = 이글거리는 검 / Searing Sword; [PhilipReady] = 타오르는 일격 준비 / Readying Blazing Strike
   EN: Regularly shifts between [PhilipShield] and [PhilipSword] modes, inflicting [Combustion] after taking hits and upon attacking, respectively.\n\nAt 0 [PhilipReady], use "Blazing[TabExplain] Strike"\n- Gain 4 [PhilipReady] again next turn after the end of the turn this unit used "Blazing[TabExplain] Strike"
   PL: Na przemian powtarzają się stany: [PhilipShield], w którym po przyjęciu ciosu nakłada na atakującego: [Combustion], oraz [PhilipSword], w którym po trafieniu atakiem nakłada na cel: [Combustion]\n\nGdy [PhilipReady] wynosi 0, używa ‘Płonącego ciosu’\n- Po końcu tej tury w następnej znów zyskuje: [PhilipReady] 4
917. [[walpu10] Pasywka wroga [158703] — nazwa] 불안정 개화 E.G.O::밀랍날개
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158703].name
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [[walpu10] Pasywka wroga [158703] — opis] 스테이지 첫 등장시 정신력 45로 시작하고, [PhilipPower] 얻음\n\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면, 효과가 강화 되어, [Combustion] 효과로 받는 피해량 -75%\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158703].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [PhilipPower], [Combustion], [PanicChangeLock]
   znaczenie tagów: [PhilipPower] = 슬픔과 함께 일어설 수 있는 길 / Getting Back on One's Feet Amid Sadness; [Combustion] = 화상 / Burn; [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: Upon entering the Encounter for the first time, enter with 45 SP and gain [PhilipPower]\n\nTake -50% damage from [Combustion] (rounded down)\n- At lower than 50% HP, this effect is enhanced and this unit takes -75% damage from [Combustion]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: Przy pierwszym pojawieniu się na etapie zaczyna z 45 pkt Poczytalności i zyskuje: [PhilipPower]\n\nObrażenia otrzymywane od efektu [Combustion] -50% (z zaokrągleniem w dół)\n- Przy HP poniżej 50% efekt się wzmacnia: obrażenia od efektu [Combustion] -75%\n\nDziała efekt [PanicChangeLock], a jeśli na koniec tury trwa panika, Poczytalność zmienia się na 45
919. [[walpu10] Pasywka wroga [158703] — tekst klimatyczny] 날아오를 하늘을 아직 정하지 못한 어중간한 날개.
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158703].flavor
   limit: do 120 znaków
   EN: Half-formed wings, yet to choose the skies in which they shall soar.
   PL: Niedojrzałe skrzydła, które nie wybrały jeszcze nieba, w które wzlecą.
920. [[walpu10] Pasywka wroga [158704] — nazwa] 정해진 결말
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158704].name
   limit: do 40 znaków
   EN: The Conclusion Prewritten
   PL: Z Góry Przesądzone Zakończenie
921. [[walpu10] Pasywka wroga [158704] — opis] 체력이 10이 되면…
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158704].desc
   limit: do 120 znaków
   EN: At 10 HP...
   PL: Gdy HP spadnie do 10…

## [walpu2] Wróg / część: Enemies-walpu2
- plik gry: `Enemies-walpu2.json`

922. [[walpu2] Wróg / część [8147] — nazwa] 녹빛 여명 - 의문 - α
   źródło: Enemies-walpu2.json :: dataList[id=8147].name
   limit: do 40 znaków
   EN: Dawn of Green - Doubt - α
   PL: Zielony Świt - Zwątpienie - α
923. [[walpu2] Wróg / część [8147] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=8147].desc
   limit: do 120 znaków
   EN: Enemy Unit
   PL: Wrodzy szeregowcy
924. [[walpu2] Wróg / część [8148] — nazwa] 녹빛 여명 - 의문 - β
   źródło: Enemies-walpu2.json :: dataList[id=8148].name
   limit: do 40 znaków
   EN: Dawn of Green - Doubt - β
   PL: Zielony Świt - Zwątpienie - β
925. [[walpu2] Wróg / część [8148] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=8148].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [[walpu2] Wróg / część [8149] — nazwa] 녹빛 여명 - 의문 - γ
   źródło: Enemies-walpu2.json :: dataList[id=8149].name
   limit: do 40 znaków
   EN: Dawn of Green - Doubt - γ
   PL: Zielony Świt - Zwątpienie - γ
927. [[walpu2] Wróg / część [8149] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=8149].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [[walpu2] Wróg / część [8150] — nazwa] 녹빛 여명 - 의문 - δ
   źródło: Enemies-walpu2.json :: dataList[id=8150].name
   limit: do 40 znaków
   EN: Dawn of Green - Doubt - δ
   PL: Zielony Świt - Zwątpienie - δ
929. [[walpu2] Wróg / część [8150] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=8150].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [[walpu2] Wróg / część [814701] — nazwa] 몸통
   źródło: Enemies-walpu2.json :: dataList[id=814701].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [[walpu2] Wróg / część [814701] — opis] 부위
   źródło: Enemies-walpu2.json :: dataList[id=814701].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [[walpu2] Wróg / część [814801] — nazwa] 몸통
   źródło: Enemies-walpu2.json :: dataList[id=814801].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [[walpu2] Wróg / część [814801] — opis] 부위
   źródło: Enemies-walpu2.json :: dataList[id=814801].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
934. [[walpu2] Wróg / część [814901] — nazwa] 몸통
   źródło: Enemies-walpu2.json :: dataList[id=814901].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [[walpu2] Wróg / część [814901] — opis] 부위
   źródło: Enemies-walpu2.json :: dataList[id=814901].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [[walpu2] Wróg / część [815001] — nazwa] 몸통
   źródło: Enemies-walpu2.json :: dataList[id=815001].name
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [[walpu2] Wróg / część [815001] — opis] 부위
   źródło: Enemies-walpu2.json :: dataList[id=815001].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [[walpu2] Wróg / część [90106] — nazwa] 녹빛 여명 - 의문 - α
   źródło: Enemies-walpu2.json :: dataList[id=90106].name
   (powtórzenie elementu 922 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
939. [[walpu2] Wróg / część [90106] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=90106].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [[walpu2] Wróg / część [90107] — nazwa] 녹빛 여명 - 의문 - β
   źródło: Enemies-walpu2.json :: dataList[id=90107].name
   (powtórzenie elementu 924 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [[walpu2] Wróg / część [90107] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=90107].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [[walpu2] Wróg / część [90108] — nazwa] 녹빛 여명 - 의문 - γ
   źródło: Enemies-walpu2.json :: dataList[id=90108].name
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [[walpu2] Wróg / część [90108] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=90108].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [[walpu2] Wróg / część [90109] — nazwa] 녹빛 여명 - 의문 - δ
   źródło: Enemies-walpu2.json :: dataList[id=90109].name
   (powtórzenie elementu 928 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [[walpu2] Wróg / część [90109] — opis] 적 잡몹
   źródło: Enemies-walpu2.json :: dataList[id=90109].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu2] Umiejętności wrogów / Anomalii — Skills_Enemy-walpu2
- grupa rozdziału/trybu: `walpu2` · plik: `Skills_Enemy-walpu2.json`

946. [Umiejętność wroga [814701] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814701].levelList[level=1].name
   limit: do 40 znaków
   EN: Stab
   PL: Pchnięcie
947. [Umiejętność wroga [814701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여. 대상에게 출혈이 있으면 출혈 횟수 1 추가 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed. If target has Bleed, inflict +1 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2. Jeśli cel ma efekt Krwawienia, dodatkowo licznik Krwawienia +1
948. [Umiejętność wroga [814702] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814702].levelList[level=1].name
   limit: do 40 znaków
   EN: Pin Down
   PL: Przyszpilenie
949. [Umiejętność wroga [814702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +2)
950. [Umiejętność wroga [814702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 2
951. [Umiejętność wroga [814703] (ulepszenie 1) — nazwa] 고통
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814703].levelList[level=1].name
   limit: do 40 znaków
   EN: Pain
   PL: Ból
952. [Umiejętność wroga [814703] (ulepszenie 1) — opis] 출혈이 있는 대상 우선 공격
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814703].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes enemies with Bleed
   PL: Atakuje najpierw cel z efektem Krwawienia
953. [Umiejętność wroga [814703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 10%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, deal 10% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt Krwawienia, zadaje dodatkowe obrażenia równe 10% zadanych obrażeń
954. [Umiejętność wroga [814703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 10%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Umiejętność wroga [814703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈만큼 출혈 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Bleed by Bleed on target
   PL: [OnSucceedAttack] Nakłada Krwawienie równe Krwawieniu celu
956. [Umiejętność wroga [814704] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814704].levelList[level=1].name
   limit: do 40 znaków
   EN: Defend
   PL: Obrona
957. [Umiejętność wroga [814704] (ulepszenie 1) — opis] 보호막 체력이 있을 때, 피격 시 다음 턴에 출혈 2 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814704].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this unit has Shield HP, inflict 2 Bleed next turn On Hit
   PL: Gdy ma HP Tarczy, po przyjęciu ciosu nakłada na następną turę: Krwawienie 2
958. [Umiejętność wroga [814801] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814801].levelList[level=1].name
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Umiejętność wroga [814801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여. 대상에게 출혈이 있으면 출혈 횟수 2 추가 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed. If target has Bleed, inflict +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3. Jeśli cel ma efekt Krwawienia, dodatkowo licznik Krwawienia +2
960. [Umiejętność wroga [814802] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814802].levelList[level=1].name
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
961. [Umiejętność wroga [814802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 2 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 949 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Umiejętność wroga [814802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 5
963. [Umiejętność wroga [814803] (ulepszenie 1) — nazwa] 고통
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].name
   (powtórzenie elementu 951 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Umiejętność wroga [814803] (ulepszenie 1) — opis] 출혈이 있는 대상 우선 공격\n자신의 공격으로 대상을 처치했다면, 정신력이 가장 낮은 적 정신력 10 감소.
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritizes targets with Bleed\nWhen this unit defeats the target with an attack, enemy with the lowest SP loses 10 SP.
   PL: Atakuje najpierw cel z efektem Krwawienia\nPo zabiciu celu własnym atakiem wróg z najniższą Poczytalnością traci 10 pkt Poczytalności.
965. [Umiejętność wroga [814803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 10%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
966. [Umiejętność wroga [814803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 대상의 출혈만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Target loses (Bleed on target) SP
   PL: [OnSucceedAttackHead] Zadaje obrażenia Poczytalności równe Krwawieniu celu
967. [Umiejętność wroga [814803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 10%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Umiejętność wroga [814803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 대상의 출혈만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 966 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Umiejętność wroga [814803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈만큼 출혈 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 955 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Umiejętność wroga [814804] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814804].levelList[level=1].name
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Umiejętność wroga [814901] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814901].levelList[level=1].name
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
972. [Umiejętność wroga [814901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여. 대상에게 출혈이 있으면 출혈 횟수 2 추가 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [Umiejętność wroga [814902] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814902].levelList[level=1].name
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Umiejętność wroga [814902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +3)
975. [Umiejętność wroga [814902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Umiejętność wroga [814903] (ulepszenie 1) — nazwa] 고통
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].name
   (powtórzenie elementu 951 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Umiejętność wroga [814903] (ulepszenie 1) — opis] 출혈이 있는 대상 우선 공격\n자신의 공격으로 대상을 처치했다면, 정신력이 가장 낮은 적 정신력 10 감소.\n자신의 공격으로 대상을 처치했다면, 다른 대상에게 재사용.
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritizes targets with Bleed\nWhen this unit defeats the target with an attack, enemy with the lowest SP loses 10 SP.\nWhen this unit defeats the target with an attack, reuse Skill on a different target.
   PL: Atakuje najpierw cel z efektem Krwawienia\nPo zabiciu celu własnym atakiem wróg z najniższą Poczytalnością traci 10 pkt Poczytalności.\nPo zabiciu celu własnym atakiem używa tej umiejętności ponownie na innym celu.
978. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, deal 20% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt Krwawienia, zadaje dodatkowe obrażenia równe 20% zadanych obrażeń
979. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses (Bleed on target) SP
   PL: [OnSucceedAttack] Zadaje obrażenia Poczytalności równe Krwawieniu celu
980. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 978 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 979 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈만큼 출혈 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 955 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Umiejętność wroga [814903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈이 10 이상이라면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 10+ Bleed, Reuse this Coin once
   PL: [OnSucceedAttack] Jeśli Krwawienie celu wynosi co najmniej 10, ponownie używa tej monety (maks. 1 raz)
984. [Umiejętność wroga [814904] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-walpu2.json :: dataList[id=814904].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
985. [Umiejętność wroga [815001] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815001].levelList[level=1].name
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Umiejętność wroga [815001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 4 부여. 대상에게 출혈이 있으면 출혈 횟수 2 추가 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed. If target has Bleed, inflict +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 4. Jeśli cel ma efekt Krwawienia, dodatkowo licznik Krwawienia +2
987. [Umiejętność wroga [815001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 횟수 2 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +2 Bleed Count
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie (licznik +2)
988. [Umiejętność wroga [815001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3
989. [Umiejętność wroga [815001] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 출혈 횟수 2 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815001].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 987 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Umiejętność wroga [815002] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815002].levelList[level=1].name
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Umiejętność wroga [815002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 974 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
992. [Umiejętność wroga [815002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Umiejętność wroga [815002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 962 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Umiejętność wroga [815003] (ulepszenie 1) — nazwa] 고통
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].name
   (powtórzenie elementu 951 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
995. [Umiejętność wroga [815003] (ulepszenie 1) — opis] 출혈이 있는 대상 우선 공격\n자신의 공격으로 대상을 처치했다면, 정신력이 가장 낮은 적 정신력 15 감소.\n자신의 공격으로 대상을 처치했다면, 다른 대상에게 재사용.
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritizes targets with Bleed\nWhen this unit defeats the target with an attack, enemy with the lowest SP loses 15 SP.\nWhen this unit defeats the target with an attack, reuse Skill on a different target.
   PL: Atakuje najpierw cel z efektem Krwawienia\nPo zabiciu celu własnym atakiem wróg z najniższą Poczytalnością traci 15 pkt Poczytalności.\nPo zabiciu celu własnym atakiem używa tej umiejętności ponownie na innym celu.
996. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 978 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] (대상의 출혈/2)만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses (Bleed on target/2) SP
   PL: [OnSucceedAttack] Zadaje obrażenia Poczytalności równe (Krwawienie celu / 2)
998. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 978 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] (대상의 출혈/2)만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 997 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상에게 출혈이 있다면, 피해량의 20%만큼 추가 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 978 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] (대상의 출혈/2)만큼 정신력 피해
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 997 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈만큼 출혈 부여
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 955 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Umiejętność wroga [815003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 출혈이 7 이상이라면, 이 코인 재사용 (최대 1회)
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 7+ Bleed, Reuse this Coin once
   PL: [OnSucceedAttack] Jeśli Krwawienie celu wynosi co najmniej 7, ponownie używa tej monety (maks. 1 raz)
1004. [Umiejętność wroga [815004] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Enemy-walpu2.json :: dataList[id=815004].levelList[level=1].name
   (powtórzenie elementu 984 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu4] Wróg / część: Enemies-walpu4
- plik gry: `Enemies-walpu4.json`

1005. [[walpu4] Wróg / część [8363] — nazwa] 이해의 과실
   źródło: Enemies-walpu4.json :: dataList[id=8363].name
   limit: do 40 znaków
   EN: Fruit of Understanding
   PL: Owoc Zrozumienia
1006. [[walpu4] Wróg / część [8363] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=8363].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [[walpu4] Wróg / część [8364] — nazwa] 이해의 과실
   źródło: Enemies-walpu4.json :: dataList[id=8364].name
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [[walpu4] Wróg / część [8364] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=8364].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [[walpu4] Wróg / część [8365] — nazwa] 이해의 과실
   źródło: Enemies-walpu4.json :: dataList[id=8365].name
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [[walpu4] Wróg / część [8365] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=8365].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [[walpu4] Wróg / część [8366] — nazwa] 사랑을 주소서
   źródło: Enemies-walpu4.json :: dataList[id=8366].name
   limit: do 40 znaków
   EN: Grant Us Love
   PL: Obdarz Nas Miłością
1012. [[walpu4] Wróg / część [8366] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=8366].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [[walpu4] Wróg / część [836602] — nazwa] 왼팔
   źródło: Enemies-walpu4.json :: dataList[id=836602].name
   limit: do 40 znaków
   EN: Left Arm
   PL: Lewe ramię
1014. [[walpu4] Wróg / część [836602] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=836602].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [[walpu4] Wróg / część [836603] — nazwa] 오른팔
   źródło: Enemies-walpu4.json :: dataList[id=836603].name
   limit: do 40 znaków
   EN: Right Arm
   PL: Prawe ramię
1016. [[walpu4] Wróg / część [836603] — opis] 적 잡몹
   źródło: Enemies-walpu4.json :: dataList[id=836603].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu4] Umiejętności wrogów / Anomalii — Skills_Abnormality-walpu4
- grupa rozdziału/trybu: `walpu4` · plik: `Skills_Abnormality-walpu4.json`

1017. [Umiejętność wroga [836301] (ulepszenie 1) — nazwa] 이해
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836301].levelList[level=1].name
   limit: do 40 znaków
   EN: Understanding
   PL: Zrozumienie
1018. [Umiejętność wroga [836301] (ulepszenie 1) — opis] 대상의 정신력이 10 이하면 합 위력 +1\n[WhenUse] [VioletUnderstand] 1 얻음
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [VioletUnderstand]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [VioletUnderstand] = 이해 / Understanding
   EN: If target has 10- SP, Clash Power +1\n[WhenUse] Gain 1 [VioletUnderstand]
   PL: Jeśli Poczytalność celu wynosi 10 lub mniej: siła starcia +1\n[WhenUse] Zyskuje: [VioletUnderstand] 1
1019. [Umiejętność wroga [836301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MentalCrack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MentalCrack] = 정신 균열 / Mental Fracture
   EN: [OnSucceedAttack] Inflict 1 [MentalCrack]
   PL: [OnSucceedAttack] Nakłada: [MentalCrack] 1
1020. [Umiejętność wroga [836302] (ulepszenie 1) — nazwa] 인지
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836302].levelList[level=1].name
   limit: do 40 znaków
   EN: Perception
   PL: Postrzeganie
1021. [Umiejętność wroga [836302] (ulepszenie 1) — opis] 대상의 정신력이 10 이하면 합 위력 +1\n[WhenUse] [VioletUnderstand] 2 얻음
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [VioletUnderstand]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [VioletUnderstand] = 이해 / Understanding
   EN: If target has 10- SP, Clash Power +1\n[WhenUse] Gain 2 [VioletUnderstand]
   PL: Jeśli Poczytalność celu wynosi 10 lub mniej: siła starcia +1\n[WhenUse] Zyskuje: [VioletUnderstand] 2
1022. [Umiejętność wroga [836302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VioletTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VioletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VioletTakeDamageUp] = 질투 취약 / Envy Fragility
   EN: [OnSucceedAttack] Inflict 1 [VioletTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [VioletTakeDamageUp] 1
1023. [Umiejętność wroga [836302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Umiejętność wroga [836303] (ulepszenie 1) — nazwa] 구원
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836303].levelList[level=1].name
   limit: do 40 znaków
   EN: Salvation
   PL: Zbawienie
1025. [Umiejętność wroga [836303] (ulepszenie 1) — opis] 대상의 정신력이 10 이하면 합 위력 +1\n[WhenUse] [VioletUnderstand] 1 얻음
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836303].levelList[level=1].desc
   (powtórzenie elementu 1018 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Umiejętność wroga [836303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VioletTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Umiejętność wroga [836303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Umiejętność wroga [836304] (ulepszenie 1) — nazwa] 이해 불능
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836304].levelList[level=1].name
   limit: do 40 znaków
   EN: What is Incomprehensible
   PL: Niepojęte
1029. [Umiejętność wroga [836304] (ulepszenie 1) — opis] [WhenUse] [VioletUnderstand] 2 얻음
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [VioletUnderstand]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [VioletUnderstand] = 이해 / Understanding
   EN: [WhenUse] Gain 2 [VioletUnderstand]
   PL: [WhenUse] Zyskuje: [VioletUnderstand] 2
1030. [Umiejętność wroga [836305] (ulepszenie 1) — nazwa] 붕괴
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836305].levelList[level=1].name
   limit: do 40 znaków
   EN: Decay
   PL: Rozpad
1031. [Umiejętność wroga [836305] (ulepszenie 1) — opis] [CantDuel]\n[EndSkill] 사망
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\n[EndSkill] Dies
   PL: [CantDuel]\n[EndSkill] Ginie
1032. [Umiejętność wroga [836305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [VioletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VioletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VioletTakeDamageUp] = 질투 취약 / Envy Fragility
   EN: [OnSucceedAttack] Inflict 2 [VioletTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [VioletTakeDamageUp] 2
1033. [Umiejętność wroga [836305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 피해를 10 ~ 14 입힘
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10~14 SP damage
   PL: [OnSucceedAttack] Zadaje 10 ~ 14 pkt obrażeń Poczytalności
1034. [Umiejętność wroga [836601] (ulepszenie 1) — nazwa] 자비
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836601].levelList[level=1].name
   limit: do 40 znaków
   EN: Mercy
   PL: Miłosierdzie
1035. [Umiejętność wroga [836601] (ulepszenie 1) — opis] 대상의 정신력이 20 이하면 합 위력 +1
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836601].levelList[level=1].desc
   limit: do 120 znaków
   EN: If target has 20- SP, Clash Power +1
   PL: Jeśli Poczytalność celu wynosi 20 lub mniej: siła starcia +1
1036. [Umiejętność wroga [836601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VioletTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Umiejętność wroga [836601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Umiejętność wroga [836602] (ulepszenie 1) — nazwa] 사랑
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836602].levelList[level=1].name
   limit: do 40 znaków
   EN: Love
   PL: Miłość
1039. [Umiejętność wroga [836602] (ulepszenie 1) — opis] 대상의 정신력이 20 이하면 합 위력 +1
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836602].levelList[level=1].desc
   (powtórzenie elementu 1035 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Umiejętność wroga [836602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VioletTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Umiejętność wroga [836602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Umiejętność wroga [836603] (ulepszenie 1) — nazwa] 점멸하는 이해의 문자
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836603].levelList[level=1].name
   limit: do 50 znaków
   EN: Flickering Glyphs of Understanding
   PL: Migoczące Znaki Zrozumienia
1043. [Umiejętność wroga [836603] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
1044. [Umiejętność wroga [836603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Umiejętność wroga [836603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Umiejętność wroga [836604] (ulepszenie 1) — nazwa] 점멸하는 이해의 문자
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836604].levelList[level=1].name
   (powtórzenie elementu 1042 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Umiejętność wroga [836604] (ulepszenie 1) — opis] 대상의 정신력이 20 이하면 합 위력 +1
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836604].levelList[level=1].desc
   (powtórzenie elementu 1035 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Umiejętność wroga [836604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VioletTakeDamageUp] 2 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VioletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VioletTakeDamageUp] = 질투 취약 / Envy Fragility
   EN: [OnSucceedAttack] Inflict 2 [VioletTakeDamageUp]
   PL: [OnSucceedAttack] Nakłada: [VioletTakeDamageUp] 2
1049. [Umiejętność wroga [836604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [MentalCrack] 1 부여
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1019 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Umiejętność wroga [836605] (ulepszenie 1) — nazwa] 이해 불능
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836605].levelList[level=1].name
   (powtórzenie elementu 1028 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1051. [Umiejętność wroga [836605] (ulepszenie 1) — opis] [WhenUse] [Protection] 2 얻음
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 2 [Protection]
   PL: [WhenUse] Zyskuje: [Protection] 2
1052. [Umiejętność wroga [836606] (ulepszenie 1) — nazwa] 쇄도하는 안식의 팔
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836606].levelList[level=1].name
   limit: do 40 znaków
   EN: Rushing Arms of Rest
   PL: Nacierające Ramiona Spoczynku
1053. [Umiejętność wroga [836606] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836606].levelList[level=1].desc
   (powtórzenie elementu 1043 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Umiejętność wroga [836606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 체력 100 피해
   źródło: Skills_Abnormality-walpu4.json :: dataList[id=836606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 100 HP damage
   PL: [OnSucceedAttack] Zadaje 100 pkt obrażeń HP

## [walpu4] Pasywka wroga: Passives_Abnormality-walpu4
- plik gry: `Passives_Abnormality-walpu4.json`

1055. [[walpu4] Pasywka wroga [836301] — nazwa] BLACK 피해
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836301].name
   limit: do 40 znaków
   EN: BLACK Damage
   PL: Obrażenia BLACK
1056. [[walpu4] Pasywka wroga [836301] — opis] 이 유닛이 피해를 입힐 때, 정신력 1 ~ 3 피해
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836301].desc
   limit: do 120 znaków
   EN: When this unit deals damage, it also deals 1~3 SP damage
   PL: Gdy ta jednostka zadaje obrażenia, zadaje też 1 ~ 3 pkt obrażeń Poczytalności
1057. [[walpu4] Pasywka wroga [836401] — nazwa] 이해의 과실
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836401].name
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [[walpu4] Pasywka wroga [836401] — opis] 이 유닛은 일정 턴 뒤에 자멸함
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836401].desc
   limit: do 120 znaków
   EN: This unit self-terminates after a certain number of turns passes
   PL: Po określonej liczbie tur ta jednostka ulega samozniszczeniu
1059. [[walpu4] Pasywka wroga [836402] — nazwa] 이해의 과실
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836402].name
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [[walpu4] Pasywka wroga [836402] — opis] 이 유닛은 일정 턴 뒤에 자멸함
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836402].desc
   (powtórzenie elementu 1058 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [[walpu4] Pasywka wroga [836403] — nazwa] 이해의 과실
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836403].name
   (powtórzenie elementu 1005 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [[walpu4] Pasywka wroga [836403] — opis] 이 유닛은 일정 턴 뒤에 자멸함
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836403].desc
   (powtórzenie elementu 1058 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [[walpu4] Pasywka wroga [836601] — nazwa] 침식
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836601].name
   limit: do 40 znaków
   EN: Corrosion
   PL: Korozja
1064. [[walpu4] Pasywka wroga [836601] — opis] 턴 종료 시, 모든 적에게 3의 피해를 입힘
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836601].desc
   limit: do 120 znaków
   EN: Turn End: Deal 3 damage to all enemies
   PL: Na koniec tury zadaje wszystkim wrogom 3 pkt obrażeń
1065. [[walpu4] Pasywka wroga [836302] — nazwa] 붕괴 임박
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836302].name
   limit: do 40 znaków
   EN: Imminent Decay
   PL: Nieuchronny Rozpad
1066. [[walpu4] Pasywka wroga [836302] — opis] 이 유닛은 일정 턴 뒤에 자멸함
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836302].desc
   (powtórzenie elementu 1058 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1067. [[walpu4] Pasywka wroga [836602] — nazwa] 팔 부위 패시브
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836602].name
   limit: do 40 znaków
   EN: Passive for the Arm Part
   PL: Pasywka Części Ramię
1068. [[walpu4] Pasywka wroga [836602] — opis] 팔 부위 파괴 시 특정 스킬 사용 불가
   źródło: Passives_Abnormality-walpu4.json :: dataList[id=836602].desc
   limit: do 120 znaków
   EN: Break the Arm to disable certain Skills
   PL: Po zniszczeniu części ciała Ramię nie można używać niektórych umiejętności

## [walpu5] Wróg / część: Enemies-walpu5
- plik gry: `Enemies-walpu5.json`

1069. [[walpu5] Wróg / część [90178] — nazwa] 위협적인 톱니 신도
   źródło: Enemies-walpu5.json :: dataList[id=90178].name
   limit: do 40 znaków
   EN: Threatening Gear Worshipper
   PL: Groźny wyznawca Zębatki
1070. [[walpu5] Wróg / część [90178] — opis] 적 잡몹
   źródło: Enemies-walpu5.json :: dataList[id=90178].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [[walpu5] Wróg / część [90179] — nazwa] 기민한 톱니 신도
   źródło: Enemies-walpu5.json :: dataList[id=90179].name
   limit: do 40 znaków
   EN: Nimble Gear Worshipper
   PL: Czujny wyznawca Zębatki
1072. [[walpu5] Wróg / część [90179] — opis] 적 잡몹
   źródło: Enemies-walpu5.json :: dataList[id=90179].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1073. [[walpu5] Wróg / część [90180] — nazwa] 저돌적인 톱니 광신도
   źródło: Enemies-walpu5.json :: dataList[id=90180].name
   limit: do 40 znaków
   EN: Aggressive Gear Fanatic
   PL: Szarżujący fanatyk Zębatki
1074. [[walpu5] Wróg / część [90180] — opis] 적 잡몹
   źródło: Enemies-walpu5.json :: dataList[id=90180].desc
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu5] Umiejętności wrogów / Anomalii — Skills_Enemy-walpu5
- grupa rozdziału/trybu: `walpu5` · plik: `Skills_Enemy-walpu5.json`

1075. [Umiejętność wroga [9017801] (ulepszenie 1) — nazwa] 톱니가 이끄는 대로
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017801].levelList[level=1].name
   limit: do 40 znaków
   EN: Guidance of the Gears
   PL: Dokąd Prowadzi Zębatka
1076. [Umiejętność wroga [9017801] (ulepszenie 1) — opis] [WhenUse] [Smoke] 2 얻음
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017801].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Smoke]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Smoke] = 연기 / Smoke
   EN: [WhenUse] Gain 2 [Smoke]
   PL: [WhenUse] Zyskuje: [Smoke] 2
1077. [Umiejętność wroga [9017801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Smoke] 횟수 1 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Gain +1 [Smoke] Count
   PL: [OnSucceedAttack] Zyskuje: [Smoke] (licznik +1)
1078. [Umiejętność wroga [9017802] (ulepszenie 1) — nazwa] 고기 톱니: 멈추기
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].name
   limit: do 40 znaków
   EN: Meat Gear: Stop
   PL: Mięsna Zębatka: Zatrzymanie
1079. [Umiejętność wroga [9017802] (ulepszenie 1) — opis] [WhenUse] [Smoke] 4 얻음, 자신의 [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Smoke]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Smoke] = 연기 / Smoke
   EN: [WhenUse] Gain 4 [Smoke] and +2 [Smoke] Count
   PL: [WhenUse] Zyskuje: [Smoke] 4 (licznik +2)
1080. [Umiejętność wroga [9017802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 2 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict 2 [Smoke]
   PL: [OnSucceedAttack] Nakłada: [Smoke] 2
1081. [Umiejętność wroga [9017802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Paralysis] 1
1082. [Umiejętność wroga [9017802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Smoke] 2 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1080 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Umiejętność wroga [9017802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1081 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1084. [Umiejętność wroga [9017803] (ulepszenie 1) — nazwa] 증기
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017803].levelList[level=1].name
   limit: do 40 znaków
   EN: Vapour
   PL: Para
1085. [Umiejętność wroga [9017803] (ulepszenie 1) — opis] 대상의 [Smoke] 3당, 합 위력 +1 (최대 2)\n자신의 [Smoke] 3당, 피해량 +10% (최대 20%)\n[WhenUse] 자신의 [Smoke]가 10이면, 코인 위력 +2\n[EndSkill] 자신의 [Smoke] 전부 소모
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017803].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Smoke], [WhenUse], [EndSkill]
   znaczenie tagów: [Smoke] = 연기 / Smoke; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every 3 [Smoke] on the target (max 2)\nDeal +10% damage for every 3 [Smoke] on self (max 20%)\n[WhenUse] At 10 [Smoke], Coin Power +2\n[EndSkill] Consume all [Smoke] on self
   PL: Za każde 3 punkty efektu [Smoke] celu: siła starcia +1 (maks. 2)\nZa każde 3 punkty efektu [Smoke] na sobie: obrażenia +10% (maks. 20%)\n[WhenUse] Jeśli [Smoke] na sobie wynosi 10: moc monety +2\n[EndSkill] Zużywa cały efekt [Smoke] na sobie
1086. [Umiejętność wroga [9017803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 3 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict 3 [Smoke]
   PL: [OnSucceedAttack] Nakłada: [Smoke] 3
1087. [Umiejętność wroga [9017803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Smoke] 3 당, 코인 재사용 (최대 3회 발동)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Reuse Coin for every 3 [Smoke] on the target (3 times max)
   PL: [OnSucceedAttack] Za każde 3 punkty efektu [Smoke] celu ponownie używa monety (maks. 3 razy)
1088. [Umiejętność wroga [9017804] (ulepszenie 1) — nazwa] 회피 명령
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017804].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade Order
   PL: Rozkaz Uniku
1089. [Umiejętność wroga [9017804] (ulepszenie 1) — opis] [OnSucceedEvade] [Smoke] 3 얻음, [Smoke] 횟수 1 증가\n[OnSucceedEvade] 자신의 [Smoke]가 10이면, 다음 턴에 [ParryingResultUp] 1, [Protection] 3 얻음 (턴 당 1회)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017804].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedEvade], [Smoke], [ParryingResultUp], [Protection]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Smoke] = 연기 / Smoke; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Protection] = 보호 / Protection
   EN: [OnSucceedEvade] Gain 3 [Smoke] and +1 [Smoke] Count\n[OnSucceedEvade] At 10 [Smoke], gain 1 [ParryingResultUp] and 3 [Protection] next turn (once per turn)
   PL: [OnSucceedEvade] Zyskuje: [Smoke] 3 (licznik +1)\n[OnSucceedEvade] Jeśli [Smoke] na sobie wynosi 10, zyskuje na następną turę: [ParryingResultUp] 1, [Protection] 3 (1 raz na turę)
1090. [Umiejętność wroga [9017901] (ulepszenie 1) — nazwa] 톱니를 따라
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017901].levelList[level=1].name
   limit: do 40 znaków
   EN: Guided by Gears
   PL: Za Zębatką
1091. [Umiejętność wroga [9017901] (ulepszenie 1) — opis] [WhenUse] [Smoke] 2 얻음.
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Smoke]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Smoke] = 연기 / Smoke
   EN: [WhenUse] Gain 2 [Smoke]
   PL: [WhenUse] Zyskuje: [Smoke] 2.
1092. [Umiejętność wroga [9017901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Smoke] 횟수 1 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1077 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Umiejętność wroga [9017902] (ulepszenie 1) — nazwa] 고기 톱니: 부여잡기
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].name
   limit: do 40 znaków
   EN: Meat Gear: Grapple
   PL: Mięsna Zębatka: Pochwycenie
1094. [Umiejętność wroga [9017902] (ulepszenie 1) — opis] [WhenUse] [Smoke] 4 얻음, 자신의 [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].desc
   (powtórzenie elementu 1079 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1095. [Umiejętność wroga [9017902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 횟수 1 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict +1 [Smoke] Count
   PL: [OnSucceedAttack] Nakłada: [Smoke] (licznik +1)
1096. [Umiejętność wroga [9017902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Binding]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackHead] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Binding] 1
1097. [Umiejętność wroga [9017902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Smoke] 횟수 1 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1095 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1098. [Umiejętność wroga [9017902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 1096 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1099. [Umiejętność wroga [9017903] (ulepszenie 1) — nazwa] 기습 명령
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017903].levelList[level=1].name
   limit: do 40 znaków
   EN: Assault Order
   PL: Rozkaz Zasadzki
1100. [Umiejętność wroga [9017903] (ulepszenie 1) — opis] 대상의 [Smoke] 3당, 합 위력 +1 (최대 2)\n자신의 [Smoke] 3당, 피해량 +10% (최대 20%)\n[WhenUse] 자신의 [Smoke]가 10이면, 코인 위력 +2\n[EndSkill] 자신의 [Smoke] 전부 소모
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017903].levelList[level=1].desc
   (powtórzenie elementu 1085 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [Umiejętność wroga [9017903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict +2 [Smoke] Count
   PL: [OnSucceedAttack] Nakłada: [Smoke] (licznik +2)
1102. [Umiejętność wroga [9017903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Smoke] 3 당, 코인 재사용 (최대 3회 발동)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1087 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1103. [Umiejętność wroga [9017904] (ulepszenie 1) — nazwa] 회피 명령
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017904].levelList[level=1].name
   (powtórzenie elementu 1088 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1104. [Umiejętność wroga [9017904] (ulepszenie 1) — opis] [OnSucceedEvade] [Smoke] 3 얻음, [Smoke] 횟수 1 증가\n[OnSucceedEvade] 자신의 [Smoke]가 10이면, 다음 턴에 [ParryingResultUp] 1, [Protection] 3 얻음 (턴 당 1회)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9017904].levelList[level=1].desc
   (powtórzenie elementu 1089 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1105. [Umiejętność wroga [9018001] (ulepszenie 1) — nazwa] 고기 톱니: 명령
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018001].levelList[level=1].name
   limit: do 40 znaków
   EN: Meat Gear: Command
   PL: Mięsna Zębatka: Rozkaz
1106. [Umiejętność wroga [9018001] (ulepszenie 1) — opis] [WhenUse] [Smoke] 3 얻음, 자신의 [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Smoke]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Smoke] = 연기 / Smoke
   EN: [WhenUse] Gain 3 [Smoke] and +2 [Smoke] Count
   PL: [WhenUse] Zyskuje: [Smoke] 3 (licznik +2)
1107. [Umiejętność wroga [9018001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 3 부여, [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict 3 [Smoke] and +2 [Smoke] Count
   PL: [OnSucceedAttack] Nakłada: [Smoke] 3 (licznik +2)
1108. [Umiejętność wroga [9018002] (ulepszenie 1) — nazwa] 생각 톱니: 수급
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018002].levelList[level=1].name
   limit: do 40 znaków
   EN: Thought Gear: Collect
   PL: Myślowa Zębatka: Pobór
1109. [Umiejętność wroga [9018002] (ulepszenie 1) — opis] [WhenUse] [Smoke] 4 얻음, 자신의 [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018002].levelList[level=1].desc
   (powtórzenie elementu 1079 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1110. [Umiejętność wroga [9018002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 4 부여, [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Inflict 4 [Smoke] and +2 [Smoke] Count
   PL: [OnSucceedAttack] Nakłada: [Smoke] 4 (licznik +2)
1111. [Umiejętność wroga [9018002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 1081 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1112. [Umiejętność wroga [9018003] (ulepszenie 1) — nazwa] 고기 톱니: 제한
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018003].levelList[level=1].name
   limit: do 40 znaków
   EN: Meat Gear: Restrict
   PL: Mięsna Zębatka: Ograniczenie
1113. [Umiejętność wroga [9018003] (ulepszenie 1) — opis] 대상의 [Smoke] 3당, 코인 위력 +1\n자신의 [Smoke] 3당, 피해량 +10%\n이 스킬에서 코인 재사용 시 자신의 [Smoke] 3 소모\n[WhenUse] 자신의 [Smoke]가 10이면, 코인 위력 +1
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018003].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Smoke], [WhenUse]
   znaczenie tagów: [Smoke] = 연기 / Smoke; [WhenUse] = [사용시] / [On Use]
   EN: Coin Power +1 for every 3 [Smoke] on the target\nDeal +10% damage for every 3 [Smoke] on self\nConsume 3 [Smoke] on self every time this Skill Reuses Coin\n[WhenUse] At 10 [Smoke], Coin Power +1
   PL: Za każde 3 punkty efektu [Smoke] celu: moc monety +1\nZa każde 3 punkty efektu [Smoke] na sobie: obrażenia +10%\nPrzy ponownym użyciu monety tej umiejętności zużywa 3 punkty efektu [Smoke] na sobie\n[WhenUse] Jeśli [Smoke] na sobie wynosi 10: moc monety +1
1114. [Umiejętność wroga [9018003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 횟수 1 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1095 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1115. [Umiejętność wroga [9018003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Smoke] 5 당, 코인 재사용 (최대 2회 발동)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Smoke]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Smoke] = 연기 / Smoke
   EN: [OnSucceedAttack] Reuse Coin for every 5 [Smoke] on the target (2 times max)
   PL: [OnSucceedAttack] Za każde 5 punktów efektu [Smoke] celu ponownie używa monety (maks. 2 razy)
1116. [Umiejętność wroga [9018004] (ulepszenie 1) — nazwa] 생각 톱니: 해제
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018004].levelList[level=1].name
   limit: do 40 znaków
   EN: Thought Gear: Remove
   PL: Myślowa Zębatka: Zwolnienie
1117. [Umiejętność wroga [9018004] (ulepszenie 1) — opis] 대상의 [Smoke] 3당, 합 위력 +1\n자신의 [Smoke] 3당, 피해량 +20%\n[WhenUse] 자신의 [Smoke]가 10이면, 코인 위력 +2\n[EndSkill] 자신의 [Smoke] 전부 소모
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018004].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Smoke], [WhenUse], [EndSkill]
   znaczenie tagów: [Smoke] = 연기 / Smoke; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Clash Power +1 for every 3 [Smoke] on the target\nDeal +20% damage for every 3 [Smoke] on self\n[WhenUse] At 10 [Smoke], Coin Power +2\n[EndSkill] Consume all [Smoke] on self
   PL: Za każde 3 punkty efektu [Smoke] celu: siła starcia +1\nZa każde 3 punkty efektu [Smoke] na sobie: obrażenia +20%\n[WhenUse] Jeśli [Smoke] na sobie wynosi 10: moc monety +2\n[EndSkill] Zużywa cały efekt [Smoke] na sobie
1118. [Umiejętność wroga [9018004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Smoke] 3 부여
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1086 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1119. [Umiejętność wroga [9018004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Smoke] 횟수 2 증가
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 1101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1120. [Umiejętność wroga [9018004] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Smoke] 3 당, 코인 재사용 (최대 3회 발동)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018004].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 1087 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1121. [Umiejętność wroga [9018005] (ulepszenie 1) — nazwa] 생각 톱니: 증기
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018005].levelList[level=1].name
   limit: do 40 znaków
   EN: Thought Gear: Vapour
   PL: Myślowa Zębatka: Para
1122. [Umiejętność wroga [9018005] (ulepszenie 1) — opis] [WhenUse] [Smoke] 5 얻음, [Smoke] 횟수 2 증가\n[WhenUse] 자신의 [Smoke]가 10이면, 다음 턴에 [PlusCoinValueUp] 2, [Protection] 3 얻음 (턴 당 1회)
   źródło: Skills_Enemy-walpu5.json :: dataList[id=9018005].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Smoke], [PlusCoinValueUp], [Protection]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Smoke] = 연기 / Smoke; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost; [Protection] = 보호 / Protection
   EN: [WhenUse] Gain 5 [Smoke] and +2 [Smoke] Count\n[WhenUse] At 10 [Smoke], gain 2 [PlusCoinValueUp] and 3 [Protection] next turn (once per turn)
   PL: [WhenUse] Zyskuje: [Smoke] 5 (licznik +2)\n[WhenUse] Jeśli [Smoke] na sobie wynosi 10, zyskuje na następną turę: [PlusCoinValueUp] 2, [Protection] 3 (1 raz na turę)
