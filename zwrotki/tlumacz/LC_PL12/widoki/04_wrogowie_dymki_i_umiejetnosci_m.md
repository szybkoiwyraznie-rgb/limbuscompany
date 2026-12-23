# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część m) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [mowe-re] Umiejętności wrogów / Anomalii — Skills_Abnormality-mowe-re
- grupa rozdziału/trybu: `mowe-re` · plik: `Skills_Abnormality-mowe-re.json`

1. [Umiejętność wroga [130501] (ulepszenie 1) — nazwa] 의체 가동
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130501].levelList[level=1].name
   limit: do 40 znaków
   EN: Activate Prosthesis
   PL: Aktywacja protezy
2. [Umiejętność wroga [130501] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130501].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 10+ [Charge] Count, consume 3 [Charge] Count to gain Coin Power +1\n[WhenUse] At 15+ [Charge] Count, consume 3 additional [Charge] Count to deal +20% damage\n[WhenUse] At less than 5 [Charge] Count, lose 10% HP and gain +9 [Charge] Count
   PL: [WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10: zużywa: [Charge] (licznik 3) i moc monety +1\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 15: zużywa dodatkowo: [Charge] (licznik 3) i obrażenia +20%\n[WhenUse] Jeśli [Charge] na sobie ma licznik poniżej 5: HP -10% maks. HP i [Charge]: licznik +9
3. [Umiejętność wroga [130501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
4. [Umiejętność wroga [130501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
5. [Umiejętność wroga [130502] (ulepszenie 1) — nazwa] 경혈식 혈액 역류
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Reflux
   PL: Cofnięcie krwi Twardej Krwi
6. [Umiejętność wroga [130502] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
8. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2
9. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
10. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
11. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Umiejętność wroga [130502] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [Umiejętność wroga [130503] (ulepszenie 1) — nazwa] 생체 에너지 전환식 충전
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].name
   limit: do 40 znaków
   EN: Bioenergy Conversion Charge
   PL: Ładowanie z konwersji bioenergii
14. [Umiejętność wroga [130503] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume 10% HP on self to gain +15 [Charge] Count\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Zużywa HP równe 10% maks. HP i zyskuje: [Charge] (licznik +15)\n[DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
15. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
16. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 4
17. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
18. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 6 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 6
20. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
21. [Umiejętność wroga [130503] (ulepszenie 1) — moneta 2, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [AttackDown]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [AttackDown] 2
22. [Umiejętność wroga [130504] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130504].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
23. [Umiejętność wroga [130504] (ulepszenie 1) — opis] [WhenUse] 자신의 [Laceration] 횟수 3당, 기본 위력 +1 (최대 2)
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Base Power +1 for every 3 [Laceration] Count on self (max 2)
   PL: [WhenUse] Moc bazowa +1 za każde 3 pkt licznika efektu [Laceration] na sobie (maks. 2)
24. [Umiejętność wroga [130505] (ulepszenie 1) — nazwa] 경혈식 혈액 이전
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130505].levelList[level=1].name
   limit: do 40 znaków
   EN: Hardblood Transfusion
   PL: Transfuzja Twardej Krwi
25. [Umiejętność wroga [130505] (ulepszenie 1) — opis] [WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수 3을 소모하여 코인 위력 +1\n[WhenUse] [Charge] 횟수가 15 이상이면, [Charge] 횟수 3을 추가로 소모하여 피해량 + 20%\n[WhenUse] [Charge] 횟수가 5 미만이면, 최대 체력의 10%만큼 체력이 감소하고 [Charge] 횟수 9 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130505].levelList[level=1].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność wroga [130505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność wroga [130505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Umiejętność wroga [130505] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [130506] (ulepszenie 1) — nazwa] 생체 에너지 전환식 재충전
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].name
   limit: do 50 znaków
   EN: Bioenergy Conversion Recharge
   PL: Doładowanie z konwersji bioenergii
30. [Umiejętność wroga [130506] (ulepszenie 1) — opis] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vulnerable] 1 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vulnerable] 1
34. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가.
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
37. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가.
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
40. [Umiejętność wroga [130506] (ulepszenie 1) — moneta 3, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [AttackDown] 2 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130506].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [123804] (ulepszenie 1) — nazwa] 퍼레이드의 왕자
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].name
   limit: do 40 znaków
   EN: The Parade's Prince
   PL: Książę parady
42. [Umiejętność wroga [123804] (ulepszenie 1) — opis] [StartBattle] [Laceration]을 가진 대상만큼 가중치 증가 (최대 5)\n[WhenUse] 메인 타겟의 [Laceration]이 4 이상이면, 기본 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수가 3 이상이면, 코인 위력 +1\n[DefeatDuel] [KeptBlood] 1 감소
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration], [WhenUse], [DefeatDuel], [KeptBlood]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [StartBattle] Gain Atk Weight equal to the number of targets with [Laceration] (max 5)\n[WhenUse] If the main target has 4+ [Laceration], Base Power +1\n[WhenUse] If the main target has 3+ [Laceration] Count, Coin Power +1\n[DefeatDuel] Lose 1 [KeptBlood]
   PL: [StartBattle] Waga ataku rośnie o liczbę celów z efektem [Laceration] (maks. 5)\n[WhenUse] Jeśli [Laceration] głównego celu wynosi co najmniej 4: moc bazowa +1\n[WhenUse] Jeśli [Laceration] głównego celu ma licznik co najmniej 3: moc monety +1\n[DefeatDuel] [KeptBlood]: -1
43. [Umiejętność wroga [123804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
44. [Umiejętność wroga [123804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność wroga [123804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność wroga [123804] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [123804] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [KeptBlood] 1 얻음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123804].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [KeptBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [OnSucceedAttack] Gain 1 [KeptBlood]
   PL: [OnSucceedAttack] Zyskuje: [KeptBlood] 1
48. [Umiejętność wroga [123807] (ulepszenie 1) — nazwa] 나는... 이 행진의... 왕자이다...!
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].name
   limit: do 60 znaków
   EN: I Am... The Prince... of the Parade...!
   PL: Jestem… księciem… tej parady…!
49. [Umiejętność wroga [123807] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] [Paralysis] 4 얻음\n[WhenUse] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴 동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [CantDuel], [WhenUse], [Paralysis], [EndSkill], [KeptBlood], [TabExplain]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [CantDuel]\n[WhenUse] Gain 4 [Paralysis]\n[WhenUse] Double Hardblood[TabExplain] Glaive's heal effect\n[WhenUse] Reset SP to 0\n[EndSkill] Gain [KeptBlood] 10\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] Zyskuje: [Paralysis] 4\n[WhenUse] Leczenie <noparse>Glewii Twardej Krwi</noparse> jest podwojone\n[WhenUse] Poczytalność spada do 0\n[EndSkill] Zyskuje: [KeptBlood] 10\nW tej turze nie ulega przełamaniu, a po użyciu tej umiejętności kończy turę
50. [Umiejętność wroga [123807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2 (licznik +1)
51. [Umiejętność wroga [123807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [123807] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [123807] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [123808] (ulepszenie 1) — nazwa] 절대... 돌아가지 않아...!
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].name
   limit: do 50 znaków
   EN: I'm... Never... Going Back...!
   PL: Nigdy… nie wrócę…!
55. [Umiejętność wroga [123808] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Laceration] 5당, 합 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [Laceration] 횟수 4 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수당, 피해량 +5% (최대 20%)\n[WinDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[DefeatDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 발동하지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [KeptBlood] 10 얻음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Laceration], [WinDuel], [DefeatDuel], [EndSkill], [KeptBlood], [TabExplain]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [KeptBlood] = 머금은 피 / Stored Blood
   EN: [WhenUse] Clash Power +1 for every 5 [Laceration] on the main target (max 3)\n[WhenUse] At 4+ [Laceration] Count on the main target, Coin Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the main target (max 20%)\n[WinDuel] Double Hardblood[TabExplain] Glaive's heal effect\n[DefeatDuel] Hardblood[TabExplain] Glaive's heal effect does not activate\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Gain [KeptBlood] 10
   PL: [WhenUse] Siła starcia +1 za każde 5 pkt efektu [Laceration] głównego celu (maks. 3)\n[WhenUse] Jeśli [Laceration] głównego celu ma licznik co najmniej 4: moc monety +1\n[WhenUse] Obrażenia +5% za każdy punkt licznika efektu [Laceration] głównego celu (maks. 20%)\n[WinDuel] Leczenie <noparse>Glewii Twardej Krwi</noparse> jest podwojone\n[DefeatDuel] Leczenie <noparse>Glewii Twardej Krwi</noparse> nie działa\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zyskuje: [KeptBlood] 10
56. [Umiejętność wroga [123808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)
57. [Umiejętność wroga [123808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [123808] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność wroga [123808] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [123808] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration] and +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3 (licznik +1)

## [mowe-re] Pasywka wroga: Passives_Abnormality-mowe-re
- plik gry: `Passives_Abnormality-mowe-re.json`

61. [[mowe-re] Pasywka wroga [123806] — nazwa] 라만차랜드의 악몽
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123806].name
   limit: do 40 znaków
   EN: Nightmare of La Manchaland
   PL: Koszmar La Manchalandu
62. [[mowe-re] Pasywka wroga [123806] — opis] 적 중 라만차랜드 소속 혈귀가 있으면, 아래 효과 얻음\n- 라만차랜드 소속 혈귀와 합 진행 시, 합 위력 4 감소\n- 라만차랜드 소속 혈귀에게 공격 시, 정신력 5 감소 (스킬당 최대 1회. 턴당 최대 2회)\n- 라만차랜드 소속 혈귀에게 스킬로 가하는 피해량 20% 감소
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123806].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If there are La Manchaland Bloodfiends among the enemies, gain the following effects:\n- In a Clash against La Manchaland Bloodfiends, lose 4 Clash Power\n- When attacking La Manchaland Bloodfiends, lose 5 SP (once per Skill; 2 times per turn)\n- Deal -20% Skill damage against La Manchaland Bloodfiends
   PL: Jeśli wśród wrogów jest Krwiopijca z La Manchalandu, zyskuje poniższe efekty\n- W starciu z Krwiopijcą z La Manchalandu siła starcia -4\n- Przy ataku na Krwiopijcę z La Manchalandu: Poczytalność -5 (maks. 1 raz na umiejętność, maks. 2 razy na turę)\n- Obrażenia zadawane umiejętnościami Krwiopijcom z La Manchalandu -20%
63. [[mowe-re] Pasywka wroga [123801] — nazwa] 머금은 피
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123801].name
   limit: do 40 znaków
   EN: Stored Blood
   PL: Zatrzymana Krew
64. [[mowe-re] Pasywka wroga [123801] — opis] 턴 종료 시 [KeptBlood] 수치에 따라\n- 다음 턴에 1 당 [Laceration] 2, [Laceration] 횟수 1 얻음\n- 5 이하라면, 매 턴마다 (6 - 수치)만큼 다음 턴에 [Binding] 1, [Vulnerable] 1, [AttackDown] 1씩 얻고 정신력 5씩 감소 (이 효과로 인하여 정신력이 -20 미만으로 내려가지 않음)\n- 5 초과라면, 매 턴마다 (수치 - 5)만큼 다음 턴에 [AttackUp] 1, [DefenseUp] 1씩 얻고 정신력 8씩 회복 (이 효과로 인하여 정신력이 30 초과로 올라가지 않음)
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123801].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [KeptBlood], [Laceration], [Binding], [Vulnerable], [AttackDown], [AttackUp], [DefenseUp]
   znaczenie tagów: [KeptBlood] = 머금은 피 / Stored Blood; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: At Turn End, depending on the [KeptBlood] Stack on self:\n- Inflict +2 [Laceration] and +1 [Laceration] Count on self for every Stack\n- At 5 or fewer Stack: gain 1 [Binding], 1 [Vulnerable], 1 [AttackDown] and lose 5 SP next turn for every (6 - Stack) (this effect cannot reduce this unit's SP below -20)\n- At more than 5 Stack: gain 1 [AttackUp], 1 [DefenseUp], and heal 8 SP next turn for every (Stack - 5) (this effect cannot increase this unit's SP higher than 30)
   PL: Na koniec tury, zależnie od wartości efektu [KeptBlood]:\n- Za każdy 1 pkt wartości zyskuje na następną turę: [Laceration] 2 (licznik +1)\n- Przy 5 lub mniej: co turę za każdy punkt różnicy (6 - wartość) zyskuje na następną turę po [Binding] 1, [Vulnerable] 1, [AttackDown] 1, a Poczytalność -5 (ten efekt nie obniża Poczytalności poniżej -20)\n- Powyżej 5: co turę za każdy punkt różnicy (wartość - 5) zyskuje na następną turę po [AttackUp] 1, [DefenseUp] 1 i odzyskuje 8 pkt Poczytalności (ten efekt nie podnosi Poczytalności powyżej 30)
65. [[mowe-re] Pasywka wroga [123805] — nazwa] 혈식 - 경화
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123805].name
   limit: do 40 znaków
   EN: Sanguivore - Coagulation
   PL: Krwiopijstwo - Krzepnięcie
66. [[mowe-re] Pasywka wroga [123805] — opis] 등장 시 정신력 30 회복\n턴 시작 시 자신에게 [Laceration]이 있을 때,\n- [Laceration] 5 당 [AttackUp] 1, [DefenseUp] 1을 얻음 (최대 5)\n- [Laceration] 10 당 [ParryingResultUp] 1을 얻음 (최대 2)\n자신이 받는 [Laceration] 피해 50% 감소 (소수점 버림)
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=123805].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [AttackUp], [DefenseUp], [ParryingResultUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Upon entry, heal 30 SP\nTurn Start: if this unit has [Laceration],\n- Gain 1 [AttackUp] and 1 [DefenseUp] for every 5 [Laceration] (max 5)\n- Gain 1 [ParryingResultUp] for every 10 [Laceration] (max 2)\nTake -50% [Laceration] damage (rounded down)
   PL: Przy pojawieniu się odzyskuje 30 pkt Poczytalności\nJeśli na początku tury ma efekt [Laceration]:\n- Za każde 5 pkt efektu [Laceration] zyskuje: [AttackUp] 1, [DefenseUp] 1 (maks. 5)\n- Za każde 10 pkt efektu [Laceration] zyskuje: [ParryingResultUp] 1 (maks. 2)\nOtrzymywane obrażenia od efektu [Laceration] -50% (z zaokrągleniem w dół)
67. [[mowe-re] Pasywka wroga [130502] — nazwa] 의체 모델 - L37
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=130502].name
   limit: do 40 znaków
   EN: Prosthesis Model - L37
   PL: Proteza model L37
68. [[mowe-re] Pasywka wroga [130502] — opis] 등장 시 정신력 20 회복\n턴 시작 시 [Charge] 횟수 1당, 정신력 1 회복 (최대 15)\n턴 시작 시 [Charge] 횟수가 5 미만이면 자신에게 [Reduction] 1 부여\n턴 시작 시 [Charge] 횟수가 5 이상이면 [ParryingResultUp] 2 얻음\n턴 시작 시 [Charge] 횟수가 10 이상이면 [PlusCoinValueUp] 1 얻음\n턴 시작 시 [Charge] 횟수가 15 이상이면 기본 공격 스킬의 피해량이 (자신의 [Charge] 횟수 x 2)%만큼 추가로 증가
   źródło: Passives_Abnormality-mowe-re.json :: dataList[id=130502].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Reduction], [ParryingResultUp], [PlusCoinValueUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [Reduction] = 공격 위력 감소 / Attack Power Down; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: Upon entry, heal 20 SP\nTurn Start: For every 1 [Charge] Count, heal 1 SP (max 15)\nTurn Start: At less than 5 [Charge] Count, inflict 1 [Reduction] on self\nTurn Start: At 5+ [Charge] Count, gain 2 [ParryingResultUp]\nTurn Start: At 10+ [Charge] Count, gain 1 [PlusCoinValueUp]\nTurn Start: At 15+ [Charge] Count, deal +([Charge] Count on self x 2)% damage with Base Attack Skills
   PL: Przy pojawieniu się odzyskuje 20 pkt Poczytalności\nNa początku tury za każdy punkt licznika efektu [Charge] odzyskuje 1 pkt Poczytalności (maks. 15)\nJeśli na początku tury [Charge] na sobie ma licznik poniżej 5, nakłada na siebie: [Reduction] 1\nJeśli na początku tury [Charge] na sobie ma licznik co najmniej 5, zyskuje: [ParryingResultUp] 2\nJeśli na początku tury [Charge] na sobie ma licznik co najmniej 10, zyskuje: [PlusCoinValueUp] 1\nJeśli na początku tury [Charge] na sobie ma licznik co najmniej 15, obrażenia podstawowych umiejętności ataku dodatkowo +(licznik efektu [Charge] na sobie x 2)%

## [mr6] Pasywka wroga: Passives_Abnormality-mr6
- plik gry: `Passives_Abnormality-mr6.json`

69. [[mr6] Pasywka wroga [814201] — nazwa] 대결
   źródło: Passives_Abnormality-mr6.json :: dataList[id=814201].name
   limit: do 40 znaków
   EN: Dueling
   PL: Pojedynek
70. [[mr6] Pasywka wroga [814201] — opis] 체력이 50% 이하가 되면 특정 1명을 지정하는 특수 스킬 사용\n해당 턴 부터 다음 2턴 동안 흐트러짐, 패닉 상태가 되지 않음.\n대결 효과를 보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음\n이상이 대결에서 승리한 경우, 다음 턴에 모든 아군이 피해량 증가 3을 얻음.\n동백이 대결에서 승리한 경우, 정신력을 최대로 회복함.
   źródło: Passives_Abnormality-mr6.json :: dataList[id=814201].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When HP falls below 50%, uses a special skill to target 1 unit, then becomes immune to Stagger and Panic for the next 2 turns.\nIf Yi Sang has 'Dueling', Dongbaek gains 1 Attack Power Up.\nIf Yi Sang wins the duel, all allies gain 3 Damage Up next turn.\nIf Dongbaek wins the duel, Dongbaek fully heals SP.
   PL: Gdy HP spadnie do 50% lub mniej, używa specjalnej umiejętności wskazującej 1 konkretny cel\nPrzez tę i 2 następne tury nie ulega przełamaniu ani panice.\nJeśli Yi Sang ma efekt Pojedynek, Dongbaek zyskuje Wzrost Mocy Ataku 1\nGdy Yi Sang wygra pojedynek, w następnej turze wszyscy sojusznicy zyskują Wzrost Obrażeń 3.\nGdy Dongbaek wygra pojedynek, odzyskuje całą Poczytalność.
71. [[mr6] Pasywka wroga [118301] — nazwa] 나는 아직 듣지 못했다.
   źródło: Passives_Abnormality-mr6.json :: dataList[id=118301].name
   limit: do 50 znaków
   EN: I am yet to hear your answer.
   PL: Wciąż nie usłyszałem odpowiedzi.
72. [[mr6] Pasywka wroga [118301] — opis] 매 턴 시작 시, 본체와 부위에 보호막 900을 얻음.\n- 편성 순서가 가장 빠른 대상에게 [Teaching]이 있으면, 수치당 300을 감소해서 얻음\n- 편성 순서가 가장 빠른 대상에게 [Teaching] 3 이상있으면, 이후 전투동안 보호막을 얻지 않음
   źródło: Passives_Abnormality-mr6.json :: dataList[id=118301].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Teaching]
   znaczenie tagów: [Teaching] = 문답 / Dialogues
   EN: Every Turn Start: Core and Part gain 900 Shield.\n- When the unit with the earliest Deployment order has [Teaching], lose 300 Shield per Stack\n- When the unit with the earliest Deployment order has 3+ [Teaching], this unit does not gain Shield for the rest of the Encounter
   PL: Na początku każdej tury korpus i części zyskują 900 pkt Tarczy.\n- Jeśli cel pierwszy w składzie ma efekt [Teaching], za każdy punkt wartości zyskują o 300 mniej\n- Jeśli [Teaching] celu pierwszego w składzie wynosi co najmniej 3, do końca walki nie zyskują Tarczy
73. [[mr6] Pasywka wroga [118701] — nazwa] 소녀를 지켜봐주세요…!
   źródło: Passives_Abnormality-mr6.json :: dataList[id=118701].name
   limit: do 40 znaków
   EN: Watch this little girl...!
   PL: Patrzcie na tę dziewczynę…!
74. [[mr6] Pasywka wroga [118701] — opis] 턴 시작 시 자신이 소환한 유닛이 있으면 정신력 10 회복
   źródło: Passives_Abnormality-mr6.json :: dataList[id=118701].desc
   limit: do 120 znaków
   EN: If there are this unit's summoned units at Turn Start, heal 10 SP
   PL: Jeśli na początku tury są jednostki przyzwane przez tę jednostkę, odzyskuje 10 pkt Poczytalności
75. [[mr6] Pasywka wroga [124105] — nazwa] 호표탄 장전
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124105].name
   limit: do 40 znaków
   EN: Tigermark Round Reload
   PL: Ładowanie tygrysiego pocisku
76. [[mr6] Pasywka wroga [124105] — opis] 턴 종료 시점에 체력이 90% 이하가 되었거나 2번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124105].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [BulletPropellant]
   znaczenie tagów: [BulletPropellant] = 호표탄 / Tigermark Round
   EN: Turn End: at 90% or less HP, or at the end of the 2nd turn, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: Jeśli na koniec tury HP spadło do 90% lub mniej albo kończy się 2. tura, ładuje [BulletPropellant] i w następnej turze zmienia wzorzec\n- Jeśli trwa przełamanie, kończy je
77. [[mr6] Pasywka wroga [124106] — nazwa] 뇌횡 [雷橫]
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124106].name
   limit: do 40 znaków
   EN: Lei Heng [雷橫]
   PL: Lei Heng
78. [[mr6] Pasywka wroga [124106] — opis] 턴 종료 시점에 체력이 80% 이하가 되었거나 4번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124106].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [BattleSense]
   znaczenie tagów: [BattleSense] = 저력 [底力] / Inner Strength [底力]
   EN: Turn End: at 80% or less HP, or at the end of the 4th turn, gain a new pattern next turn\n- Use a powerful attack ('Tanglecleaver'), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: Jeśli na koniec tury HP spadło do 80% lub mniej albo kończy się 4. tura, w następnej turze zmienia wzorzec\n- Używa potężnego ataku (‘Przecięcie węzła gordyjskiego’), powtarzając go co 3. turę. W turach z tą umiejętnością minimalna i maksymalna szybkość +10\n- Na początku takiej tury zyskuje: [BattleSense] 25\n- Jeśli trwa przełamanie, kończy je
79. [[mr6] Pasywka wroga [124107] — nazwa] 천퇴성 [天退星]
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124107].name
   limit: do 40 znaków
   EN: Tiantui Star [天退星]
   PL: Gwiazda Odwrotu Niebios
80. [[mr6] Pasywka wroga [124107] — opis] 턴 종료 시점에 체력이 60% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 두 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124107].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [Irritation], [BulletPropellantSpecial], [BulletPropellant]
   znaczenie tagów: [Irritation] = 천퇴성[天退星] / Tiantui Star [天退星]; [BulletPropellantSpecial] = 맹호표탄 / Savage Tigermark Round; [BulletPropellant] = 호표탄 / Tigermark Round
   EN: If this unit's HP dropped to 60% or below at Turn End, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the second time this Encounter, gain a new pattern next turn\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: Jeśli na koniec tury HP spadło do 60% lub mniej albo w następnej turze ma po raz drugi w tej walce użyć potężnego ataku (‘Przecięcie węzła gordyjskiego’), w następnej turze zmienia wzorzec\n- Na początku takiej tury zyskuje: [Irritation] 1\n- Na początku takiej tury zyskuje: [BulletPropellantSpecial] 18 i od razu przeładowuje\n· Po zużyciu całego efektu [BulletPropellantSpecial] zmienia się on w: [BulletPropellant], a w następnej turze przyzywa 2 jednostki Surowy Soldato Kciuka, by uzupełniły zapas: [BulletPropellantSpecial]\n- Jeśli trwa przełamanie, kończy je
81. [[mr6] Pasywka wroga [124108] — nazwa] 소지 천퇴성 뇌횡
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124108].name
   limit: do 50 znaków
   EN: Lei Heng, The Pinky's Tiantui Star
   PL: Lei Heng, Gwiazda Odwrotu Niebios Małego Palca
82. [[mr6] Pasywka wroga [124108] — opis] 턴 종료 시점에 체력이 40% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 세 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [DerivativeHugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124108].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [BattleSense], [RestoredBattleSense], [Irritation], [DerivativeHugeIrritation]
   znaczenie tagów: [BattleSense] = 저력 [底力] / Inner Strength [底力]; [RestoredBattleSense] = 극력 [極力] / Extreme Strength [極力]; [Irritation] = 천퇴성[天退星] / Tiantui Star [天退星]; [DerivativeHugeIrritation] = 신(心) - 천퇴성[天退星] / Shin (心) - Tiantui Star [天退星]
   EN: Turn End: at 40% or less HP, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the third time this Encounter, gain a new pattern next turn\n- Replace the powerful attack 'Tanglecleaver' with 'Savage Tigerslayer's Perfected Flurry of Blades'. +15 to Min & Max Speed for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [DerivativeHugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: Jeśli na koniec tury HP spadło do 40% lub mniej albo w następnej turze ma po raz trzeci w tej walce użyć potężnego ataku (‘Przecięcie węzła gordyjskiego’), w następnej turze zmienia wzorzec\n- Potężny atak ‘Przecięcie węzła gordyjskiego’ zmienia się w ‘Doskonała nawała ostrzy Pogromcy Tygrysów’. W turach z tą umiejętnością minimalna i maksymalna szybkość +15\n- [BattleSense] zmienia się w: [RestoredBattleSense]\n- [Irritation] zmienia się w: [DerivativeHugeIrritation]\n- Jeśli trwa przełamanie, kończy je
83. [[mr6] Pasywka wroga [124112] — nazwa] 천퇴성도 오버히트
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124112].name
   limit: do 50 znaków
   EN: Tiantui Star's Blade - Overheat
   PL: Ostrze Gwiazdy Odwrotu Niebios - przegrzanie
84. [[mr6] Pasywka wroga [124112] — opis] 강력한 공격('쾌도난마', '초절맹호살격난참')을 사용하였다면, 이번 전투 동안 강력한 공격을 사용한 횟수만큼 다음 턴에 [Complacency] 얻음 (최대 5)
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124112].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [Complacency]
   znaczenie tagów: [Complacency] = 오버히트 / Overheat
   EN: If this unit used a powerful attack ('Tanglecleaver' or 'Savage Tigerslayer's Perfected Flurry of Blades'), gain [Complacency] next turn equal to the number of times those skills were used (max 5)
   PL: Po użyciu potężnego ataku (‘Przecięcie węzła gordyjskiego’, ‘Doskonała nawała ostrzy Pogromcy Tygrysów’) zyskuje na następną turę: [Complacency] w wartości równej liczbie użyć potężnych ataków w tej walce (maks. 5)
85. [[mr6] Pasywka wroga [124301] — nazwa] 더는 못 먹어
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124301].name
   limit: do 40 znaków
   EN: I'm Stuffed
   PL: Już nie mogę
86. [[mr6] Pasywka wroga [124301] — opis] [FullCharon]이 10이상 일 때\n- 턴 시작 시 강제 흐트러짐 발생(1턴 동안)\n- 턴이 종료되면 [HungryCharon], [FullCharon] 모두 제거
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124301].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [FullCharon], [HungryCharon]
   znaczenie tagów: [FullCharon] = 포만감 / Indulged; [HungryCharon] = 배고픔-분노 / Hunger-Rage
   EN: At 10+ [FullCharon]...\n- Turn Start: enter a forced Stagger State (for a turn)\n- Turn End: remove [HungryCharon] and [FullCharon] completely
   PL: Gdy [FullCharon] wynosi co najmniej 10:\n- Na początku tury następuje wymuszone przełamanie (na 1 turę)\n- Po zakończeniu tury [HungryCharon] i [FullCharon] znikają
87. [[mr6] Pasywka wroga [124302] — nazwa] 부릉부릉. 화났어
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124302].name
   limit: do 40 znaków
   EN: Vroom-vroom. Angry now
   PL: Brum-brum. Gniewa się
88. [[mr6] Pasywka wroga [124302] — opis] 전투 시작 시, 베르길리우스가 [HungryCharon]를 1얻음\n[HungryCharon]가 3에 도달하면 강력한 공격('부릉부릉')을 사용\n※[FullCharon]으로 발생한 흐트러짐에서는 전투 시작 시 발동하지 않음
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124302].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [HungryCharon], [FullCharon]
   znaczenie tagów: [HungryCharon] = 배고픔-분노 / Hunger-Rage; [FullCharon] = 포만감 / Indulged
   EN: Combat Start: Vergilius gains 1 [HungryCharon]\nAt 3 [HungryCharon], uses a devastating attack ("Vroom-Vroom")\n※ Does not activate at "Combat Start" if this unit is Staggered due to [FullCharon]
   PL: Na początku walki Vergilius zyskuje: [HungryCharon] 1\nGdy [HungryCharon] osiągnie 3, używa potężnego ataku (‘Brum-brum’)\n※Przy przełamaniu wywołanym przez [FullCharon] nie działa na początku walki
89. [[mr6] Pasywka wroga [124303] — nazwa] 사탕 있어?
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124303].name
   limit: do 40 znaków
   EN: Got Candy?
   PL: Masz cukierka?
90. [[mr6] Pasywka wroga [124303] — opis] 편성 순서가 가장 빠른 인격 순서로 [GiveMeCandy]이 없는 적 1명에게 턴 시작 시 [GiveMeCandy] 1을 부여함
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124303].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [GiveMeCandy]
   znaczenie tagów: [GiveMeCandy] = 사탕 / Candy
   EN: Turn Start: in Deployment Order, inflict 1 [GiveMeCandy] against 1 enemy without [GiveMeCandy]
   PL: Na początku tury nakłada: [GiveMeCandy] 1 na 1 wroga bez efektu [GiveMeCandy], wybieranego w kolejności składu Tożsamości
91. [[mr6] Pasywka wroga [124304] — nazwa] 꼬미 때려도 사탕 안나와
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124304].name
   limit: do 40 znaków
   EN: Kkomi's not a Piñata
   PL: Bicie Kkomi nie daje cukierków
92. [[mr6] Pasywka wroga [124304] — opis] 꼬미를 공격한 대상에게 [GiveMeCandy] 1 부여
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124304].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [GiveMeCandy]
   znaczenie tagów: [GiveMeCandy] = 사탕 / Candy
   EN: Inflict 1 [GiveMeCandy] to the target who attacked Kkomi
   PL: Nakłada: [GiveMeCandy] 1 na cel, który zaatakował Kkomi
93. [[mr6] Pasywka wroga [124001] — nazwa] 깨져 흩날리는 경혈
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124001].name
   limit: do 50 znaków
   EN: Shattering, Scattering Hardblood
   PL: Rozpryskująca się Twarda Krew
94. [[mr6] Pasywka wroga [124001] — opis] 적의 공격, 상태이상 피해로 사망 시 [BloodDinner] 30 증가. 스스로 제거된 경우 발동되지 않음.
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124001].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [BloodDinner]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast
   EN: When this unit is killed due to enemy attack or Status effect damage, increase [BloodDinner] by 30. Does not activate if this unit killed itself.
   PL: Po śmierci od ataku wroga lub obrażeń od statusów [BloodDinner] +30. Nie aktywuje się, gdy jednostka usunie się sama.
95. [[mr6] Pasywka wroga [124002] — nazwa] 지나온 모험의 기억들
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124002].name
   limit: do 50 znaków
   EN: Memories of the Journeys Past
   PL: Wspomnienia minionych przygód
96. [[mr6] Pasywka wroga [124002] — opis] 모든 아군에게 특수한 효과 부여
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124002].desc
   limit: do 120 znaków
   EN: Apply special effect to all allies
   PL: Nakłada specjalny efekt na wszystkich sojuszników
97. [[mr6] Pasywka wroga [124003] — nazwa] 지나온 모험의 기억들
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124003].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [[mr6] Pasywka wroga [124003] — opis] 턴 시작 시 모든 적에게 [Laceration] 3부여, [Laceration] 횟수 1 증가
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Turn Start: Inflict 3 [Laceration] and +1 [Laceration] Count against all enemies
   PL: Na początku tury nakłada na wszystkich wrogów: [Laceration] 3 (licznik +1)
99. [[mr6] Pasywka wroga [124004] — nazwa] 지나온 모험의 기억들
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124004].name
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [[mr6] Pasywka wroga [124004] — opis] 턴 종료 시 돈키호테에게  [RegainedStrength] 1 부여
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124004].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RegainedStrength]
   znaczenie tagów: [RegainedStrength] = 다시 도는 피의 충동 / Returning Bloodlust
   EN: Turn End: Apply 1 [RegainedStrength] on Don Quixote
   PL: Na koniec tury nakłada na Don Quixote: [RegainedStrength] 1

## [mr7] Pasywka wroga: Passives_Abnormality-mr7
- plik gry: `Passives_Abnormality-mr7.json`

101. [[mr7] Pasywka wroga [131911] — nazwa] 아이언메이든 - 재세동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=131911].name
   limit: do 40 znaków
   EN: Iron Maiden - Defibrillation
   PL: Iron Maiden - Defibrylacja
102. [[mr7] Pasywka wroga [131911] — opis] 등장 시 정신력 30 회복
   źródło: Passives_Abnormality-mr7.json :: dataList[id=131911].desc
   limit: do 120 znaków
   EN: Upon entry, heal 30 SP
   PL: Przy pojawieniu się odzyskuje 30 pkt Poczytalności
103. [[mr7] Pasywka wroga [135201] — nazwa] 사냥 표식
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135201].name
   limit: do 40 znaków
   EN: Hunter's Mark
   PL: Znak łowcy
104. [[mr7] Pasywka wroga [135201] — opis] 3턴마다 무작위 1명을 지정하여, 속도를 1로 만들고 모든 스킬의 타겟으로 지정함\n(흐트러짐으로 발동되지 못한 경우, 다음 턴에 발동함)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135201].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every 3 turns, select a random enemy, reduce their Speed to 1, and target it with all of this unit's Skills\n(If this effect could not be activated due to Stagger, activate it next turn)
   PL: Co 3 tury wyznacza 1 losowy cel, zmniejsza jego szybkość do 1 i obiera go za cel wszystkich umiejętności\n(jeśli przez przełamanie efekt nie zadziała, aktywuje się w następnej turze)
105. [[mr7] Pasywka wroga [135501] — nazwa] 단말기로 전해진 지령
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135501].name
   limit: do 50 znaków
   EN: Prescript Delivered on a Device
   PL: Nakaz przesłany na urządzenie
106. [[mr7] Pasywka wroga [135501] — opis] 스테이지 시작 시, 최대 체력의 20%만큼 보호막 얻음 (이번 전투 동안 유지)\n\n턴 시작 시\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- <color=#ff6000><mark=#ff000040><b><u>무작위 적에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함</u></b></mark></color>\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135501].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [UnlockBuff_Base], [IndexPrescript_Base_2nd], [IndexPrescriptTargetToPersonality], [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_Base_2nd] = 지령 / Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Encounter Start: Gain Shield equal to 20% of max HP (remains throughout this Encounter)\n\nTurn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- <color=#ff6000><mark=#ff000040><b><u>Inflict [IndexPrescriptTargetToPersonality] to a random enemy and prioritize attacking that enemy</u></b></mark></color>\n\nDeal +2.5% damage to [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage to all targets instead
   PL: Na początku etapu zyskuje Tarczę równą 20% maks. HP (trwa do końca tej walki)\n\nNa początku tury\n- Zależnie od etapu efektu [UnlockBuff_Base] zyskuje: [IndexPrescript_Base_2nd]\n- <color=#ff6000><mark=#ff000040><b><u>Nakłada na losowego wroga [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności</u></b></mark></color>\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%
107. [[mr7] Pasywka wroga [135503] — nazwa] 해금
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135503].name
   limit: do 40 znaków
   EN: Unlock
   PL: Odblokowanie
108. [[mr7] Pasywka wroga [135503] — opis] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 90%/70%/50% 이하면,\n- [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- 보유한 [PressureOfPrescript] 전부 소모, 흐트러짐 해제\n- 처음으로 [UnlockBuff_Base] 획득한 다음 턴에 [BlessingOfIndexPrescriptEnemy] 1 얻음\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135503].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [UnlockBuff_1], [UnlockBuff_2], [UnlockBuff_3], [PressureOfPrescript], [UnlockBuff_Base], [KarmaOfIndexStudent], [DefenseDown]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_1] = 해금 - I / Unlock - I; [UnlockBuff_2] = 해금 - II / Unlock - II; [UnlockBuff_3] = 해금 - III / Unlock - III; [PressureOfPrescript] = 압박감 / Onus; [UnlockBuff_Base] = 해금 / Unlock; [KarmaOfIndexStudent] = 카르마 / Karmic Consequence; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 90%-/70%-/50%- HP,\n- Gain [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- Consume all [PressureOfPrescript] and recover from Stagger\n- Gain 1 [BlessingOfIndexPrescriptEnemy] in the turn after [UnlockBuff_Base] was gained for the first time\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 3/6/9 if this unit had less than 3/6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] Stack gained
   PL: Jeśli na koniec tury [BlessingOfIndexPrescriptEnemy] wynosi 3/6/9 lub HP spadło do 90%/70%/50% lub mniej:\n- Zyskuje: [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Poczytalność rośnie do 45\n- Zużywa cały posiadany [PressureOfPrescript] i wychodzi z przełamania\n- W turze po pierwszym zdobyciu efektu [UnlockBuff_Base] zyskuje: [BlessingOfIndexPrescriptEnemy] 1\n\nPrzy zdobyciu efektu [UnlockBuff_Base] przez warunek HP\n- Zyskuje efekt [KarmaOfIndexStudent] równy (przyrost Poczytalności/15)\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 3/6/9, zmienia się na 3/6/9,\nza każdy punkt przyrostu na początku następnej tury zyskuje: [DefenseDown] 1, [KarmaOfIndexStudent] 2
109. [[mr7] Pasywka wroga [135505] — nazwa] 몰입
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135505].name
   limit: do 40 znaków
   EN: Concentration
   PL: Zatopienie
110. [[mr7] Pasywka wroga [135505] — opis] [UnlockBuff_3]을 얻으면 다음 효과 적용\n- [BlandishmentShinEnemyDelete], 최대 체력의 50%만큼 보호막 얻음 (이번 전투 동안 유지)\n- [PressureOfPrescript]이 [PressureOfPrescript_2nd]으로 변경되고, 최대로 증가\n- 턴 시작 시 [PressureOfPrescript_2nd] 1 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135505].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_3], [BlandishmentShinEnemyDelete], [PressureOfPrescript], [PressureOfPrescript_2nd]
   znaczenie tagów: [UnlockBuff_3] = 해금 - III / Unlock - III; [BlandishmentShinEnemyDelete] = 신(心) - ??? / Shin (心) - ???; [PressureOfPrescript] = 압박감 / Onus; [PressureOfPrescript_2nd] = 극심한 압박감 / Extreme Onus
   EN: At [UnlockBuff_3], apply the following effects:\n- [BlandishmentShinEnemyDelete], gain Shield equal to 50% of max HP (lasts for the rest of this Encounter)\n- Intensify [PressureOfPrescript] to [PressureOfPrescript_2nd] and max out its Stack\n- Turn Start: Gain 1 [PressureOfPrescript_2nd]
   PL: Po zdobyciu efektu [UnlockBuff_3] działają poniższe efekty\n- Wywołuje: [BlandishmentShinEnemyDelete], zyskuje Tarczę równą 50% maks. HP (trwa do końca tej walki)\n- [PressureOfPrescript] zmienia się w: [PressureOfPrescript_2nd] i rośnie do maksimum\n- Na początku tury zyskuje: [PressureOfPrescript_2nd] 1
111. [[mr7] Pasywka wroga [141801] — nazwa] 필사의 분전
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141801].name
   limit: do 40 znaków
   EN: Desperate Struggle
   PL: Rozpaczliwa walka
112. [[mr7] Pasywka wroga [141801] — opis] - 턴 시작 시 [SupportProtect] 3 얻음\n- 엄지 아비가 합에서 승리하면, 해당 공격 종료 시 '콜피 소타니'로 일방 공격 (턴당 2회)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141801].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [SupportProtect]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense
   EN: - Turn Start: Gain 3 [SupportProtect]\n- When the Thumb Nursefather wins a Clash, and uses an Attack against the target, follow up with "Colpi Sottani" as an Unopposed Attack against the same target (2 times per turn)
   PL: - Na początku tury zyskuje: [SupportProtect] 3\n- Gdy Ojciec Kciuka wygra starcie, po tym ataku atak jednostronny umiejętnością ‘Colpi Sottani’ (2 razy na turę)
113. [[mr7] Pasywka wroga [141801] — tekst klimatyczny] ‘지금이라면, 죽일 수 있지 않을까.’\n\n잠에 든 스승을 보며, 루치오는 항상 같은 상념에 빠졌다.\n그 생각을 행동으로 옮기지 않는 것은, 이미 학습된 공포와 뒷골목에서 자신을 데려와 준 은혜 때문이었다.\n하지만 쌓여버린 원한이 너무나 깊다. 진심을 다해 명령을 따르겠다 말하면서도 루치오는 다짐했다.\n이 전투가 끝나면 반드시 죽이자. 남은 눈 하나까지 베고 찔러 죽여버리자.\n온몸에 멍이 든 소년의 눈에 처음으로 생기가 돌기 시작했다.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141801].flavor
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Maybe I can kill her now. Maybe this is my chance.'\n\nOnce again, the same contemplation comes to seize Lucio as he looms over his master, who lies fast asleep.\nBut this impulse remains an unactioned thought, for he had both fear born from experience and gratitude for his deliverance from the Backstreets.\nYet, his resentment runs too deep. Lucio makes a promise with himself, even as he swears utter fealty without a trace of deception:\n'Once this battle is behind us, I will kill her. I will gouge out her other eye and stab and slash at her, again and again, until she no longer moves.'\nFor the first time, fire burns in the eyes of the boy whose body is covered in bruises.
   PL: ‘Czy teraz nie dałoby się jej zabić?’\n\nPatrząc na śpiącego mistrza, Lucio zawsze grzązł w tej samej myśli.\nNie wcielał jej w czyn z powodu wyuczonego już strachu i długu za to, że zabrano go z Zaułków.\nLecz nagromadzona uraza była zbyt głęboka. Mówiąc, że z całego serca wypełni rozkaz, Lucio przysiągł sobie:\ngdy ta walka się skończy, zabije na pewno. Potnie i przekłuje nawet to jedno pozostałe oko, aż do śmierci.\nW oczach posiniaczonego od stóp do głów chłopca po raz pierwszy zapłonęło życie.
114. [[mr7] Pasywka wroga [137901] — nazwa] 위신 유지
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137901].name
   limit: do 40 znaków
   EN: Authority Unbroken
   PL: Nienaruszony autorytet
115. [[mr7] Pasywka wroga [137901] — opis] 전투 내 ‘엄지 제자 - 루치오’가 있는 동안 받는 최종 피해량 -50%
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137901].desc
   limit: do 120 znaków
   EN: Take -50% final damage if "The Thumb Apprentice - Lucio" is on the field
   PL: Dopóki w walce jest ‘Uczeń Kciuka - Lucio’, otrzymywane obrażenia końcowe -50%
116. [[mr7] Pasywka wroga [137911] — nazwa] 예지안
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137911].name
   limit: do 40 znaków
   EN: The Eye of Precognition
   PL: Oko Przewidywania
117. [[mr7] Pasywka wroga [137911] — opis] 스테이지 등장 시, [FutureEyeOnMirror] 30 얻음\n[FutureEyeOnMirror] 수치가 0이 되면, [FutureEyeOnMirror]이 [FutureEyeOffMirror]로 변경됨
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137911].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOnMirror], [FutureEyeOffMirror]
   znaczenie tagów: [FutureEyeOnMirror] = 예지안 / Eye of Precognition; [FutureEyeOffMirror] = 예지안 과열 / Eye of Precognition - Overheat
   EN: When this unit enters the Encounter, gain 30 [FutureEyeOnMirror]\nAt 0 [FutureEyeOnMirror] Stack, convert [FutureEyeOnMirror] to [FutureEyeOffMirror]
   PL: Przy pojawieniu się na etapie zyskuje: [FutureEyeOnMirror] 30\nGdy wartość efektu [FutureEyeOnMirror] spadnie do 0, [FutureEyeOnMirror] zmienia się w: [FutureEyeOffMirror]
118. [[mr7] Pasywka wroga [137911] — tekst klimatyczny] 오딘의 눈이라 불린 이 유물은, 사실 세 갈래로 쪼개진 어떤 유물의 파편 중 하나다.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137911].flavor
   limit: do 140 znaków
   EN: This Relic, known as the Eye of Odin, is but a third of a whole Relic that was broken into three parts.
   PL: Ten relikt, zwany Okiem Odyna, to w istocie jeden z trzech odłamków pewnego rozbitego artefaktu.
119. [[mr7] Pasywka wroga [137902] — nazwa] 가속하는 미래
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137902].name
   limit: do 40 znaków
   EN: Accelerating Future
   PL: Przyspieszająca Przyszłość
120. [[mr7] Pasywka wroga [137902] — opis] 합 진행 시 <color=#ff6000><mark=#ff000040><b><u>매 합마다 자신에게 [LookingFuture] 1 부여</u></b></mark></color>\n[LookingFuture]는 턴당 (턴 시작 시 보유한 [FutureEyeOnMirror]/3)까지 얻을 수 있음\n[FutureEyeOnMirror]이 있을 때, <color=#ff6000><mark=#ff000040><b><u>일방공격을 당하거나 합 패배 시 ‘예지’ 스킬 발동</u></b></mark></color>
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137902].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [LookingFuture], [FutureEyeOnMirror]
   znaczenie tagów: [LookingFuture] = 가속하는 미래 / Accelerating Future; [FutureEyeOnMirror] = 예지안 / Eye of Precognition
   EN: In a Clash, <color=#ff6000><mark=#ff000040><b><u>gain 1 [LookingFuture] with every Clash</u></b></mark></color>\nCan gain up to ([FutureEyeOnMirror] Stack at Turn Start / 3) [LookingFuture] per turn\nWhile this unit has [FutureEyeOnMirror], <color=#ff6000><mark=#ff000040><b><u>getting attacked by Unopposed Attacks or losing a Clash activates the "Precognition" Skill</u></b></mark></color>
   PL: W starciu <color=#ff6000><mark=#ff000040><b><u>przy każdym starciu nakłada na siebie: [LookingFuture] 1</u></b></mark></color>\n[LookingFuture] na turę można zyskać najwyżej (wartość [FutureEyeOnMirror] na początku tury/3)\nGdy ma efekt [FutureEyeOnMirror], <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ataku jednostronnego lub przegranym starciu aktywuje się umiejętność ‘Przewidywanie’</u></b></mark></color>
121. [[mr7] Pasywka wroga [137902] — tekst klimatyczny] “맞대고 부딪힐수록 이 검은 가열되고, 내가 본 미래에 도달할 때까지 가속할 거다.”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137902].flavor
   limit: do 140 znaków
   EN: "The more we clash, the hotter my sword will become... and accelerate to bring us to the future I foresaw."
   PL: “Im częściej ten miecz ściera się z twoim, tym bardziej się rozgrzewa i będzie przyspieszał, aż dosięgnie przyszłości, którą widzę.”
122. [[mr7] Pasywka wroga [137908] — nazwa] 과부하
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137908].name
   limit: do 40 znaków
   EN: Overloaded
   PL: Przeciążenie
123. [[mr7] Pasywka wroga [137908] — opis] 다음 조건에 따라 [FutureEyeOnMirror] 감소\n- [LookingFuture]를 얻지 못하면, 매 합마다 [FutureEyeOnMirror] 1 감소\n- 일방 공격을 당할 시 [FutureEyeOnMirror] 1 감소\n- 합 패배 시 [FutureEyeOnMirror] 3 감소
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137908].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOnMirror], [LookingFuture]
   znaczenie tagów: [FutureEyeOnMirror] = 예지안 / Eye of Precognition; [LookingFuture] = 가속하는 미래 / Accelerating Future
   EN: The following causes this unit to lose [FutureEyeOnMirror] Stack:\n- If this unit fails to gain [LookingFuture], lose 1 [FutureEyeOnMirror] with every Clash\n- When this unit is attacked by an Unopposed Attack, lose 1 [FutureEyeOnMirror]\n- On Clash Lose, lose 3 [FutureEyeOnMirror]
   PL: [FutureEyeOnMirror] maleje w poniższych przypadkach\n- Bez zyskania [LookingFuture]: przy każdym starciu [FutureEyeOnMirror] -1\n- Po przyjęciu ataku jednostronnego: [FutureEyeOnMirror] -1\n- Po przegranym starciu: [FutureEyeOnMirror] -3
124. [[mr7] Pasywka wroga [137908] — tekst klimatyczny] ‘눈이 지끈거리며 뜨거워지고, 시야가 붉어진다’
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137908].flavor
   limit: do 120 znaków
   EN: 'The eye's heating up, its socket is starting to ache, and my vision is turning red.'
   PL: ‘Oko pulsuje i płonie, a pole widzenia zalewa czerwień.’
125. [[mr7] Pasywka wroga [137905] — nazwa] 팔레르모 스파다
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137905].name
   limit: do 40 znaków
   EN: La Spada di Palermo
   PL: La Spada di Palermo
126. [[mr7] Pasywka wroga [137905] — opis] 메인 타겟의 화상 1당, 보호막에 입히는 피해량 15% 증가 (최대 300%)\n스킬 사용 시 대상의 공격 스킬이 참격 혹은 관통 속성이면, 합 위력 +1\n자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴 [AttackDmgUp] 2 얻음 (턴당 3회)\n자신의 스킬 효과로 크리티컬이 발동되었다면, 정신력 5 회복
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137905].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [AttackDmgUp]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Deal +15% more damage against Shields for every Burn on the main target (max 300%)\nOn Skill Use, if target's Attack Skill is either a Slash or a Pierce Skill, Clash Power +1\nIf this unit's Skill effects triggered [VibrationExplosion], gain 2 [AttackDmgUp] next turn (3 times per turn)\nIf this unit hit Critically with its Skill effects, heal 5 SP
   PL: Za każdy punkt Oparzenia głównego celu obrażenia zadawane Tarczy +15% (maks. 300%)\nPrzy użyciu umiejętności, jeśli umiejętność ataku celu jest typu Cięcie lub Przebicie: siła starcia +1\nJeśli efekt własnej umiejętności wywołał [VibrationExplosion], zyskuje na następną turę: [AttackDmgUp] 2 (3 razy na turę)\nJeśli efekt własnej umiejętności wywołał trafienie krytyczne, odzyskuje 5 pkt Poczytalności
127. [[mr7] Pasywka wroga [137904] — nazwa] 보냐텔리 가문의 수치
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137904].name
   limit: do 50 znaków
   EN: The Shame of Famiglia Bognatelli
   PL: Hańba Rodu Bognatelli
128. [[mr7] Pasywka wroga [137904] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[AccelBullet]이 1 이상이면, [AccelBullet]을 소모하는 스킬의 피해량 +30%, 보호막에 입히는 피해량 +150%\n[AccelBullet] 소모한 수치 1당, [Breath] 4 얻음\n[AccelBullet]을 소모하는 코인을 굴릴 때, 가속탄이 없는 경우에도 공격을 취소하지 않음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137904].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [AccelBullet], [Breath]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [AccelBullet] = 가속탄 / Acceleration Round; [Breath] = 호흡 / Poise
   EN: Take -30% HP, SP damage from [Combustion], [Laceration], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nAt 1+ [AccelBullet], Skills that spend [AccelBullet] deal +30% damage and deal +150% damage against Shields\nGain 4 [Breath] for every [AccelBullet] spent\nWhen flipping a Coin that spends [AccelBullet], does not cancel the attack even if this unit does not have Acceleration Round
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30%\nJeśli [AccelBullet] wynosi co najmniej 1: obrażenia umiejętności zużywających efekt [AccelBullet] +30%, obrażenia zadawane Tarczy +150%\nZa każdy zużyty punkt efektu [AccelBullet] zyskuje: [Breath] 4\nRzucając monetę zużywającą [AccelBullet], nie przerywa ataku nawet bez Naboju Przyspieszającego
129. [[mr7] Pasywka wroga [137904] — tekst klimatyczny] “팔레르모를 전수 받고, 가보까지 계승 받았음에도 이런 추태를 보이다니.”\n“네가 물려 받은 유물과 검은, 네 불명예스러운 잔향이 배어 있으니 회수하지 않겠다.”\n“언더보스로 승격한지 사흘 만에 파면 당한 건 발렌치나, 네가 유일할 테지.”\n“너는 가문의 수치다. 보냐텔리는 너에게서 사랑을 거두겠다.”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137904].flavor
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You were an inheritor of the Palermitan style and a wielder of our family heirloom—you had every privilege one could ever hope for. How dare you embarrass yourself like this?"\n"We'll let you keep the Relic and the sword, for they have been defiled by your dishonorable stench."\n"To be promoted to the station of a Sottocapo, an Underboss... only to be ousted in a mere 3 days. No one else has suffered such pathetic humiliation apart from you, Valencina."\n"You are the shame of our family. La Famiglia Bognatelli withdraws its love from you."
   PL: “Poznałaś styl palermitański, odziedziczyłaś nawet rodową pamiątkę, a mimo to taka żałosna kompromitacja.”\n“Reliktu i miecza, które ci przekazano, nie odbierzemy: przesiąkły już wonią twojej hańby.”\n“Wyrzucona trzy dni po awansie na Underbossa… Chyba tylko tobie mogło się to udać, Valencina.”\n“Jesteś hańbą rodu. Ród Bognatelli odbiera ci swoją miłość.”
130. [[mr7] Pasywka wroga [137909] — nazwa] 신(心) - 발렌치나
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137909].name
   limit: do 40 znaków
   EN: Shin (心) - Valencina
   PL: Shin - Valencina
131. [[mr7] Pasywka wroga [137909] — opis] 피격 시 혹은 ‘엄지 제자 - 루치오’가 전투 불능이 되면, 다음 턴에 [ObsessionAndGreed] 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137909].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [ObsessionAndGreed]
   znaczenie tagów: [ObsessionAndGreed] = 신(心) - 발렌치나 / Shin (心) - Valencina
   EN: When hit, or when "The Thumb Apprentice - Lucio" is defeated, gain [ObsessionAndGreed] next turn
   PL: Po przyjęciu ciosu albo gdy ‘Uczeń Kciuka - Lucio’ stanie się niezdolny do walki, zyskuje na następną turę: [ObsessionAndGreed]
132. [[mr7] Pasywka wroga [137909] — tekst klimatyczny] “후… 결국 그 광신도 놈이 짜 놓은 작전대로 들어가서 깽판을 치면 된다는 건데… 이런다고 진짜 티켓이 돌아오는 거 맞아?”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137909].flavor
   limit: do 230 znaków
   EN: "*sigh* Okay. So, you're saying we can get Ticket back by going in and wrecking the place according to that fanatic's plan... Is this really going to bring Ticket back to us?"
   PL: “Uff… Czyli koniec końców mam wejść tak, jak to uknuł ten fanatyczny gnojek, i narobić bajzlu… Ale czy od tego ten bilet naprawdę do mnie wróci?”
133. [[mr7] Pasywka wroga [137906] — nazwa] 루치오. 이 쓸모없는 것
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137906].name
   limit: do 50 znaków
   EN: Lucio, you useless little shit!
   PL: Lucio, ty bezużyteczny śmieciu
134. [[mr7] Pasywka wroga [137906] — opis] ‘엄지 제자 - 루치오’가 전투 불능이 되면, 패시브 ‘사냥 시간’이 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137906].desc
   limit: do 120 znaków
   EN: When "The Thumb Apprentice - Lucio" is defeated, activate "Time to Hunt" Passive
   PL: Gdy ‘Uczeń Kciuka - Lucio’ stanie się niezdolny do walki, aktywuje się pasywka ‘Godzina łowów’
135. [[mr7] Pasywka wroga [137910] — nazwa] 사냥 시간
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137910].name
   limit: do 40 znaków
   EN: Time to Hunt
   PL: Godzina łowów
136. [[mr7] Pasywka wroga [137910] — opis] 턴 시작 시 흐트러짐 상태면 흐트러짐을 해제\n\n무작위 수감자 1명을 지정하여, [TeachersPrey]을 부여\n- 이후 4턴마다 1번씩 발동\n- 스킬 ‘처분’으로 대상을 처치할 시 다음 턴에 다시 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137910].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [TeachersPrey]
   znaczenie tagów: [TeachersPrey] = 사냥 표적 / Game Target
   EN: Turn Start: If this unit is Staggered, recover from Stagger\n\nSelect a random Sinner and inflict [TeachersPrey]\n- Activates every 4 turns after the initial activation\n- If this unit kills the target with the Skill "Disposal," activate it again next turn
   PL: Na początku tury, w stanie przełamania, wychodzi z niego\n\nWyznacza 1 losowego Grzesznika i nakłada na niego: [TeachersPrey]\n- Później aktywuje się co 4 tury\n- Jeśli umiejętność ‘Usunięcie’ zabije cel, w następnej turze aktywuje się ponownie
137. [[mr7] Pasywka wroga [137910] — tekst klimatyczny] 팔레르모는 보냐텔리 가문의 성향을 그대로 빼닮은 검술이다.\n하나의 사냥감을 집요하게 노려, 사냥하고 해체한다. 은밀함은 배제한다. 명예롭고 당당하게, 모두의 시선 앞에서 상대를 죽인다.\n그 화려한 검술은 수많은 영예를 낳았고, 보냐텔리 가문을 뒷골목의 7대 명문가로 만들었다.\n팔레르모를 완전히 터득한 발렌치나는 연기전쟁에서 수많은 장교와 베테랑 병사들의 목을 떨구며 연기전쟁의 영웅 중 한 명이 되었다.\n하지만 누가 예상이나 했을까. 그 명성이 그녀의 발목을 잡을 줄이야.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137910].flavor
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Palermitan Style has much in common with the originator of the sword technique—La Famiglia Bognatelli.\nBoth the Famiglia and the sword style are renowned for relentlessly focusing on a single prey during a hunt, which is concluded with a Coup de Grâce that may as well be called a dissection. These executions are not carried out in the shadows, but instead, proudly put on display for all to behold.\nThe spectacular and formidable sword style has granted the Famiglia much honor and prestige, eventually securing them a place among the Sette Famiglie of the Backstreets.\nValencina, a master of the Palermitan Style, used it to hunt and execute many officers and so-called battle-hardened soldiers during the Smoke War, becoming a veritable "War Hero."\nIronically, no one could have imagined her fall would sink as low as her fame once soared.
   PL: Styl palermitański to szermierka, która jak w lustrze odbija charakter rodu Bognatelli.\nUparcie bierze na cel jedną zdobycz, poluje na nią i rozbiera ją na części. Skrytość jest wykluczona. Przeciwnika zabija się z honorem i z podniesionym czołem, na oczach wszystkich.\nTa widowiskowa sztuka miecza zrodziła niezliczone zaszczyty i uczyniła Bognatellich jednym z siedmiu wielkich rodów Zaułków.\nValencina, która opanowała styl palermitański do perfekcji, w Wojnie Dymnej ścięła głowy wielu oficerom i weteranom i stała się jednym z jej bohaterów.\nLecz kto mógł przewidzieć, że ta właśnie sława podetnie jej nogi.
138. [[mr7] Pasywka wroga [138201] — nazwa] 원한 문신 [<s>큰 형님</s>]
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138201].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: Vengeance Tattoos [<s>Great Brother</s>]
   PL: Tatuaż Zemsty [<s>Wielki brat</s>]
139. [[mr7] Pasywka wroga [138201] — opis] [Combustion], [Laceration], [Vibration], [Burst]로 받는 피해량 -30% (소수점 버림)\n받는 흐트러짐 피해량 -50% (소수점 버림)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138201].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture
   EN: Takes -30% damage from [Combustion], [Laceration], [Vibration], and [Burst] (rounded down)\n-50% to the amount of Stagger Threshold raised (rounded down)
   PL: Otrzymywane obrażenia od efektów [Combustion], [Laceration], [Vibration], [Burst] -30% (z zaokrągleniem w dół)\nOtrzymywane obrażenia przełamania -50% (z zaokrągleniem w dół)
140. [[mr7] Pasywka wroga [138202] — nazwa] 앙갚음 장부
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138202].name
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
141. [[mr7] Pasywka wroga [138202] — opis] 스테이지 시작시 모든 수감자에게 [VengeanceBookSpider]를 부여함\n\n이번 턴 적중한 스킬 수가 3개를 초과 했으면, 초과된 스킬 수만큼 다음 턴에 [ReinforcedTattooSpider] 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138202].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [VengeanceBookSpider], [ReinforcedTattooSpider]
   znaczenie tagów: [VengeanceBookSpider] = 앙갚음 장부 / The Book of Vengeance; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]
   EN: Encounter Start: Inflict [VengeanceBookSpider] on all Sinners\n\nIf this unit hit with more than 3 Skills this turn, gain 1 [ReinforcedTattooSpider] next turn for every excess Skill that hit
   PL: Na początku etapu nakłada na wszystkich Grzeszników: [VengeanceBookSpider]\n\nJeśli w tej turze trafiły więcej niż 3 umiejętności, w następnej turze zyskuje efekt [ReinforcedTattooSpider] równy nadwyżce
142. [[mr7] Pasywka wroga [138203] — nazwa] 딸램 교육
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138203].name
   limit: do 40 znaków
   EN: My Daughter's Education
   PL: Wychowanie córeczki
143. [[mr7] Pasywka wroga [138203] — opis] 합 승리시 [DaughterEducationSpider] 1 얻음\n\n스킬 적중시 [DaughterEducationSpider] 1 얻음 (스킬당 1회, 파괴된 코인일 경우 얻지 않음)\n\n턴의 가장 처음 사용하는 스킬의 합 승리시 [DaughterEducationSpider]을 1 추가로 얻고, 해당 스킬의 코인 위력 +1
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138203].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [DaughterEducationSpider]
   znaczenie tagów: [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: On Clash Win, gain 1 [DaughterEducationSpider]\n\nOn Hit with a Skill, gain 1 [DaughterEducationSpider] (once per Skill; this effect does not activate for Cracked Coins)\n\nOn Clash Win with the first-used Skill in a turn, gain 1 more [DaughterEducationSpider] and the Skill gains Coin Power +1
   PL: Po wygranym starciu zyskuje: [DaughterEducationSpider] 1\n\nPrzy trafieniu umiejętnością zyskuje: [DaughterEducationSpider] 1 (1 raz na umiejętność; nie przy zniszczonej monecie)\n\nPo wygranym starciu pierwszą umiejętnością użytą w turze zyskuje dodatkowo: [DaughterEducationSpider] 1, a moc monety tej umiejętności +1
144. [[mr7] Pasywka wroga [138204] — nazwa] 원한
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138204].name
   limit: do 40 znaków
   EN: Resentment
   PL: Uraza
145. [[mr7] Pasywka wroga [138204] — opis] 스킬 2회 피격 시 [ResentmentSpider] 1 획득, [DaughterEducationSpider] 1 감소 (피격 횟수는 누적됨)\n\n[ResentmentSpider]이 최댓값이면 강력한 공격을 사용함\n\n턴 종료시 체력이 90%, 60%, 40% 미만이면, [ResentmentSpider] 최댓값으로 획득함
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138204].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: When hit by 2 Skills, gain 1 [ResentmentSpider] and lose 1 [DaughterEducationSpider] (number of hits taken is always tracked)\n\nAt max [ResentmentSpider] Stack, use a powerful attack\n\nTurn End: At less than 90% / 60% / 40% HP, max out this unit's [ResentmentSpider] Stack
   PL: Po 2 ciosach umiejętnościami zyskuje: [ResentmentSpider] 1, [DaughterEducationSpider] -1 (liczba przyjętych ciosów się kumuluje)\n\nGdy [ResentmentSpider] osiągnie maksimum, używa potężnego ataku\n\nJeśli na koniec tury HP jest poniżej 90%, 60%, 40%, zyskuje [ResentmentSpider] do wartości maksymalnej
146. [[mr7] Pasywka wroga [138205] — nazwa] 원한 문신 최고 출력… 레바테인 봉인 해제다!
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138205].name
   limit: do 70 znaków
   EN: Vengeance Tattoos Max Output... Unseal Lævateinn!
   PL: Tatuaże Zemsty na pełną moc… Odpieczętować Lævateinn!
147. [[mr7] Pasywka wroga [138205] — opis] [MiddleFatherSwordFour] 해방 시 [MiddleFatherGutsMirror]을 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138205].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MiddleFatherSwordFour], [MiddleFatherGutsMirror]
   znaczenie tagów: [MiddleFatherSwordFour] = 레바테인 / Lævateinn; [MiddleFatherGutsMirror] = 초근성 / Ridiculous Grit
   EN: When [MiddleFatherSwordFour] is unsealed, this unit gains [MiddleFatherGutsMirror]
   PL: Po zdjęciu pieczęci i uzyskaniu efektu [MiddleFatherSwordFour] zyskuje: [MiddleFatherGutsMirror]
148. [[mr7] Pasywka wroga [138801] — nazwa] 이렇게 하면 되는거죠 아빠!
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138801].name
   limit: do 50 znaków
   EN: Am I doing this right, Papa?!
   PL: Tak się to robi, tato?!
149. [[mr7] Pasywka wroga [138801] — opis] 스테이지 시작시 [HeatingWireOffSpider]를 가지고 시작함\n\n턴 시작 시 자신이 보유한 [GotACompliment]가 3 이상이면 [HeatingWireOnSpider]으로 바뀌고, [Laceration]을 부여하는 스킬로 [Combustion]을 추가로 부여함\n- 턴 종료시 자신이 보유한 [GotACompliment]가 3 미만이면 [HeatingWireOnSpider]이 [HeatingWireOffSpider]로 전환됨\n\n중지 아비 - 마티아스가 [MiddleFatherSwordFour] 보유 시, [HeatingWireOffSpider] 상태가 되지 않음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138801].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOffSpider], [GotACompliment], [HeatingWireOnSpider], [Laceration], [Combustion], [MiddleFatherSwordFour]
   znaczenie tagów: [HeatingWireOffSpider] = 열선 OFF / Thermal Blades OFF; [GotACompliment] = 칭찬 받았다! / I Got Praised!; [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn; [MiddleFatherSwordFour] = 레바테인 / Lævateinn
   EN: Begins Encounter with [HeatingWireOffSpider]\n\nTurn Start: At 3+ [GotACompliment], gain [HeatingWireOnSpider] and also inflict [Combustion] with Skills that inflict [Laceration]\n- Turn End: At less than 3 [GotACompliment], convert this unit's [HeatingWireOnSpider] to [HeatingWireOffSpider]\n\nIf "The Middle Nursefather - Matthias" has [MiddleFatherSwordFour], this unit does not enter [HeatingWireOffSpider] state
   PL: Na początku etapu zaczyna z efektem [HeatingWireOffSpider]\n\nJeśli na początku tury [GotACompliment] na sobie wynosi co najmniej 3, efekt zmienia się w: [HeatingWireOnSpider], a umiejętności nakładające [Laceration] nakładają dodatkowo [Combustion]\n- Jeśli na koniec tury [GotACompliment] na sobie jest poniżej 3, [HeatingWireOnSpider] zmienia się w: [HeatingWireOffSpider]\n\nGdy Ojciec Środkowego Palca - Matthias ma efekt [MiddleFatherSwordFour], [HeatingWireOffSpider] nie powraca
150. [[mr7] Pasywka wroga [138801] — tekst klimatyczny] ‘아빠는 늘 칭찬해주고 만화책을 사줘서 좋아’
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138801].flavor
   limit: do 120 znaków
   EN: "I like my papa because he always praises me and buys me comic books."
   PL: ‘Lubię tatę, bo zawsze mnie chwali i kupuje mi komiksy’
151. [[mr7] Pasywka wroga [138802] — nazwa] 중지식 문신
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138802].name
   limit: do 40 znaków
   EN: The Middle Styled Tattoos
   PL: Tatuaże w stylu Środkowego Palca
152. [[mr7] Pasywka wroga [138802] — opis] 이번 턴 적중한 스킬 수가 2개를 초과했으면, 초과된 스킬 수만큼 다음 턴에 [ReinforcedTattooSpiderDaughter] 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138802].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReinforcedTattooSpiderDaughter]
   znaczenie tagów: [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos
   EN: If this unit hit with more than 2 Skills, gain 1 [ReinforcedTattooSpiderDaughter] next turn for every excess Skill that hit
   PL: Jeśli w tej turze trafiły więcej niż 2 umiejętności, w następnej turze zyskuje efekt [ReinforcedTattooSpiderDaughter] równy nadwyżce
153. [[mr7] Pasywka wroga [138802] — tekst klimatyczny] “나도 언젠간 중지에서 가족으로 인정받고, 누님이랑 형님들이랑 계속 같이 살 수 있는 거야?”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138802].flavor
   limit: do 160 znaków
   EN: 'Will the bigger Sisters and Brothers of the Middle accept me as their family one day, so I can continue to live with them?'
   PL: “Czy ja też kiedyś zostanę w Środkowym Palcu uznana za rodzinę i będę mogła dalej mieszkać ze starszymi siostrami i braćmi?”
154. [[mr7] Pasywka wroga [138803] — nazwa] 칭찬은 키라도 춤추게 한다
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138803].name
   limit: do 50 znaków
   EN: Praise is the Wind in Her Sail
   PL: Pochwała i Kirę porwie do tańca
155. [[mr7] Pasywka wroga [138803] — opis] 합 승리시 [GotACompliment] 1 얻음\n\n스킬 적중시 [GotACompliment] 1 얻음 (스킬당 1회, 파괴된 코인일 경우 얻지 않음)\n\n턴의 가장 처음 사용하는 스킬의 합 승리시 [GotACompliment]를 1 추가로 얻고, 해당 스킬의 코인 위력 +1
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138803].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [GotACompliment]
   znaczenie tagów: [GotACompliment] = 칭찬 받았다! / I Got Praised!
   EN: On Clash Win, gain 1 [GotACompliment]\n\nOn Hit with a Skill, gain 1 [GotACompliment] (once per Skill; this effect does not activate for Cracked Coins)\n\nOn Clash Win with the first-used Skill in a turn, gain 1 more [GotACompliment] and the Skill gains Coin Power +1
   PL: Po wygranym starciu zyskuje: [GotACompliment] 1\n\nPrzy trafieniu umiejętnością zyskuje: [GotACompliment] 1 (1 raz na umiejętność; nie przy zniszczonej monecie)\n\nPo wygranym starciu pierwszą umiejętnością użytą w turze zyskuje dodatkowo: [GotACompliment] 1, a moc monety tej umiejętności +1
156. [[mr7] Pasywka wroga [138804] — nazwa] 중지는 반드시 갚는 거라 했어
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138804].name
   limit: do 60 znaków
   EN: I'm pretty sure the Middle never forgets
   PL: Środkowy Palec zawsze się odpłaca, tak mówili
157. [[mr7] Pasywka wroga [138804] — opis] 스킬 2회 피격 시 [ResentmentSpiderDaughter] 1 얻음, [GotACompliment] 1 감소 (피격 횟수는 누적됨)\n\n자신의 [ResentmentSpiderDaughter]이 최댓값이면 강력한 공격을 사용함\n\n턴 종료시 자신의 체력이 80%, 60%, 40% 미만이면, [ResentmentSpiderDaughter] 최댓값으로 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138804].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ResentmentSpiderDaughter], [GotACompliment]
   znaczenie tagów: [ResentmentSpiderDaughter] = 중지 - 원한 / The Middle - Grudge; [GotACompliment] = 칭찬 받았다! / I Got Praised!
   EN: When hit by 2 Skills, gain 1 [ResentmentSpiderDaughter] and lose 1 [GotACompliment] (number of hits taken is always tracked)\n\nAt max [ResentmentSpiderDaughter] Stack, use a powerful attack\n\nTurn End: At less than 80% / 60% / 40% HP, max out this unit's [ResentmentSpiderDaughter] Stack
   PL: Po 2 ciosach umiejętnościami zyskuje: [ResentmentSpiderDaughter] 1, [GotACompliment] -1 (liczba przyjętych ciosów się kumuluje)\n\nGdy [ResentmentSpiderDaughter] osiągnie maksimum, używa potężnego ataku\n\nJeśli na koniec tury HP jest poniżej 80%, 60%, 40%, zyskuje [ResentmentSpiderDaughter] do wartości maksymalnej
158. [[mr7] Pasywka wroga [138001] — nazwa] 검지 아비 뤼엔
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138001].name
   limit: do 40 znaków
   EN: Rien, The Index Nursefather
   PL: Rien, Ojciec Wskaziciela
159. [[mr7] Pasywka wroga [138001] — opis] <color=#ff6000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -50%</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 15 미만이면, 정신력을 15까지 회복\n\n스테이지 시작 시, [BurningWoundRien_Mask] 얻고 정신력을 30까지 회복\n\n체력이 55% 이하면, 턴이 종료되고 페이즈 변경\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- [StackRienSpecialSkill]이 9 미만이면, 9로 변경
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138001].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [UnlockBuff_Base], [BurningWoundRien_Mask], [StackRienSpecialSkill]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [UnlockBuff_Base] = 해금 / Unlock; [BurningWoundRien_Mask] = 뤼엔의 가면 / Rien's Mask; [StackRienSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: <color=#ff6000><mark=#ff000040><b><u>Take -50% damage from Unopposed Attacks</u></b></mark></color>\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 15, heal SP up to 15\n\nEncounter Start: Gain [BurningWoundRien_Mask] and heal SP up to 30\n\nAt 55%- HP, end the turn and gain a new pattern\n- Remove all effects other than those exclusive to this unit\n- At less than 9 [StackRienSpecialSkill], change [StackRienSpecialSkill] Stack to 9
   PL: <color=#ff6000><mark=#ff000040><b><u>Otrzymywane obrażenia od ataków jednostronnych -50%</u></b></mark></color>\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\nPrzy odzyskiwaniu Poczytalności dzięki efektowi [UnlockBuff_Base], jeśli Poczytalność jest poniżej 15, odzyskuje ją do 15\n\nNa początku etapu zyskuje: [BurningWoundRien_Mask] i odzyskuje Poczytalność do 30\n\nGdy HP spada do 55% lub mniej, tura się kończy i zmienia się faza\n- Znikają wszystkie efekty poza własnymi unikalnymi\n- Jeśli [StackRienSpecialSkill] jest poniżej 9, zmienia się na 9
160. [[mr7] Pasywka wroga [138001] — tekst klimatyczny] 지령이 말한 대로 그때를 기다렸다고.\n딸이 나가도 기다리고 기다렸지.\n\n그러다 림버스 컴퍼니에서 연락이 왔고 뒷문이 열려있더구나.\n그리고 단말기가 울려서 딸을 데리러 가야 할 때가 되었다는 것을 알았지.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138001].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I waited for "the moment" as the Prescript told me to.\nEven after my darling daughter left, I waited.\n\nAnd after a while, I was contacted by Limbus Company, and saw that the Backdoor was open.\nThat's when the device beeped and let me know that it was finally time to bring my daughter home.
   PL: Czekałem na tę chwilę, jak kazał Nakaz.\nCórka odeszła, a ja czekałem i czekałem.\n\nAż przyszła wiadomość z Limbus Company i zastałem tylne drzwi otwarte.\nWtedy zadzwoniło urządzenie i pojąłem, że czas iść po córkę.
161. [[mr7] Pasywka wroga [138002] — nazwa] 신탁 단말기 [카두세우스]
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138002].name
   limit: do 40 znaków
   EN: Oracle Device [Caduceus]
   PL: Urządzenie wyroczni [Kaduceusz]
162. [[mr7] Pasywka wroga [138002] — opis] <color=#ff6000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2를 초과하여 얻을 수 없음)\n\n<color=#ff6000><mark=#ff000040><b><u>턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬 사용</u></b></mark></color>\n- 첫 사용 후 공격 종료 시, [Shin_Rien] 얻음\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +15\n- 턴 종료 시 다음 턴에, [Vulnerable] 1, [ResultReduction] 2 얻음\n\n세 번째 턴 시작 시, [StackRienSpecialSkill]가 9 미만이면, 9까지 증가하고 (증가한 수치 x 3)만큼 [KarmaOfIndexRien] 얻음\n- 이후 세 턴마다 이 효과 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138002].desc
   limit: do 1140 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RienWeapon01Hatchet], [RienWeapon02Stiletto], [RienWeapon03Greatsword], [RienWeapon04Rapier], [RienWeapon05Sledgehammer], [RienWeapon06Ultragreatsword], [RienWeapon07Lance], [RienWeapon08Chain], [RienWeapon09Scythe], [StackRienSpecialSkill], [Shin_Rien], [Vulnerable], [ResultReduction], [KarmaOfIndexRien]
   znaczenie tagów: [RienWeapon01Hatchet] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [RienWeapon02Stiletto] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [RienWeapon03Greatsword] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [RienWeapon04Rapier] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [RienWeapon05Sledgehammer] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [RienWeapon06Ultragreatsword] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a greatsword...; [RienWeapon07Lance] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [RienWeapon08Chain] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: <color=#ff6000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n\n<color=#ff6000><mark=#ff000040><b><u>Turn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill</u></b></mark></color>\n- Attack End: After using the powerful Skill for the first time, gain [Shin_Rien]\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +15\n- Turn End: Gain 1 [Vulnerable] and 2 [ResultReduction] next turn\n\nTurn 3 Start: At less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 3) [KarmaOfIndexRien]\n- Then, activate this effect every 3 turns
   PL: <color=#ff6000><mark=#ff000040><b><u>Każdej monecie losowo przypada broń ze specjalnym efektem</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nPrzy użyciu umiejętności ataku zyskuje: [StackRienSpecialSkill] 1 (maks. 9)\n- 1 raz na umiejętność (tą samą umiejętnością nie można zyskać więcej niż 2)\n\n<color=#ff6000><mark=#ff000040><b><u>Jeśli na początku tury [StackRienSpecialSkill] wynosi 9, używa potężnej umiejętności</u></b></mark></color>\n- Po ataku przy pierwszym użyciu zyskuje: [Shin_Rien]\n- Zeruje się to, które rodzaje umiejętności dały już efekt [StackRienSpecialSkill]\n- Minimalna i maksymalna szybkość +15\n- Na koniec tury zyskuje na następną turę: [Vulnerable] 1, [ResultReduction] 2\n\nJeśli na początku trzeciej tury [StackRienSpecialSkill] jest poniżej 9, rośnie do 9 i zyskuje efekt [KarmaOfIndexRien] równy (przyrost x 3)\n- Potem efekt aktywuje się co trzy tury
163. [[mr7] Pasywka wroga [138002] — tekst klimatyczny] 단말기 안에는 특이점과 유사한 기술을 이용해 형태와 질량을 변동시킬 수 있는, 금속 같은 액체가 들어 있다.\n이 액체는 단말기가 수령한 지령에 따라 모습을 바꾸며, 살해 대상의 정보와 주어진 제한 시간에 맞춰 무기로 변환된다.\n어느 날에는 지나치게 작은 단검이 배정되어 다른 무기로 바뀌기를 기다렸지만, 살해 제한 시간이 다가올 때까지 쓸만한 무기가 나오지 않았다. 결국, 마지막까지 기다려 나온 것이 포크였기에, 그 포크로 대상을 죽여야만 했다.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138002].flavor
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A vial of what looks like liquid metal capable of changing its shape and mass, its qualities almost like those of Singularities, swishes inside the Device.\nThe form the fluid takes is contingent on the Prescript the Device receives. The weapons it produces depend on the information regarding the target and the time limit given to carry out the assassination.\nOne day, as he received a dagger too small for the task, he elected to wait until it produced a different weapon. However, despite the approaching deadline, it refused to provide him a proper weapon; he had no choice but to kill his target with a fork.
   PL: W urządzeniu znajduje się ciecz przypominająca metal, która dzięki technologii pokrewnej Osobliwościom potrafi zmieniać kształt i masę.\nPłyn przybiera postać zależną od Nakazu, który otrzymało urządzenie, i zmienia się w broń stosownie do danych o celu i wyznaczonego terminu.\nPewnego dnia przypadł mu stanowczo za mały sztylet, więc czekał, aż zamieni się w inną broń, lecz termin zabójstwa się zbliżał, a nic użytecznego się nie pojawiało. Czekał do ostatniej chwili, aż wyłonił się widelec, i tym widelcem musiał zabić cel.
164. [[mr7] Pasywka wroga [138003] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138003].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
165. [[mr7] Pasywka wroga [138003] — opis] 턴 시작 시,\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff6000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n\n공격 시 [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우,\n<color=#ff6000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 무작위 수감자에게 사용\n- 현재 체력이 가장 낮은 대상 우선 (체력 1인 경우 제외)</u></b></mark></color>\n- 무작위로 선택된 수감자가 사망하거나 체력이 1이 될 경우, 다른 수감자에게 반복\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138003].desc
   limit: do 1090 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [UnlockBuff_Base], [IndexPrescript_Base_2nd], [IndexPrescriptTargetToPersonality], [SuperCoin], [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_Base_2nd] = 지령 / Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Turn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- Apply [IndexPrescriptTargetToPersonality] against a random Sinner, and prioritize attacking them\n<color=#ff6000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n\nWhen attacking, if [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff6000><mark=#ff000040><b><u>use the remaining Skills against a random other Sinner\n- Prioritizes targets with the least current HP, unless they have 1 HP</u></b></mark></color>\n- When the randomly chosen Sinner is killed, or if the said Sinner's HP is brought down to 1, repeat this effect on another Sinner\n\nDeal +2.5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage against all targets
   PL: Na początku tury\n- Zależnie od etapu efektu [UnlockBuff_Base] zyskuje: [IndexPrescript_Base_2nd]\n- Nakłada na losowego Grzesznika [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności\n<color=#ff6000><mark=#ff000040><b><u>- Wszystkie monety umiejętności używanych na celu z efektem [IndexPrescriptTargetToPersonality] to monety typu: [SuperCoin]</u></b></mark></color>\n\nJeśli podczas ataku cel z efektem [IndexPrescriptTargetToPersonality] zginie lub nie da się go zaatakować,\n<color=#ff6000><mark=#ff000040><b><u>pozostałych niewykorzystanych umiejętności używa na losowym Grzeszniku\n- Najpierw cel z najniższym obecnym HP (z pominięciem tych z 1 pkt HP)</u></b></mark></color>\n- Jeśli losowo wybrany Grzesznik zginie lub spadnie do 1 pkt HP, powtarza to na innym Grzeszniku\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%
166. [[mr7] Pasywka wroga [138003] — tekst klimatyczny] 제가 가족을 꾸리길 원하십니까. \n\n“당신 같은 남편을 어쩜 이렇게 운명적으로 만날 수 있었을까요.”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138003].flavor
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do you wish me to raise a family?\n\n"It must've been fate that brought us together. To think that I'd ever meet a husband like you..."
   PL: Czy pragniesz, abym założył rodzinę? \n\n“Jak to możliwe, że los postawił na mojej drodze takiego męża jak ty?”
167. [[mr7] Pasywka wroga [138004] — nazwa] 지령 수행
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138004].name
   limit: do 40 znaków
   EN: Undertake Prescript
   PL: Wykonanie Nakazu
168. [[mr7] Pasywka wroga [138004] — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 10 회복, [BlessingOfIndexPrescriptEnemy] 3 얻음 (턴당 1회)\n\n이번 턴에<color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien] 8 얻음</u></b></mark></color>\n- [UnlockBuff_Base]이 없으면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음\n- [BlessingOfIndexPrescriptEnemy]가 9면, [KarmaOfIndexRien]를 얻지 않음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138004].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptEnemy], [KarmaOfIndexRien], [UnlockBuff_Base]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexRien] = 카르마 / Karmic Consequence; [UnlockBuff_Base] = 해금 / Unlock
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 10 SP and gain 3 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff6000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 8 [KarmaOfIndexRien]</u></b></mark></color>\n- If this unit does not have [UnlockBuff_Base], gain 1 [BlessingOfIndexPrescriptEnemy] at Turn End\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexRien]
   PL: Jeśli w tej turze wypełniono efekt [IndexPrescript_Base_2nd]:\nkoniec tury: Poczytalność +10, zyskuje: [BlessingOfIndexPrescriptEnemy] 3 (1 raz na turę)\n\nJeśli w tej turze<color=#ff6000><mark=#ff000040><b><u>efektu [IndexPrescript_Base_2nd] nie wypełniono:\nkoniec tury: zyskuje: [KarmaOfIndexRien] 8</u></b></mark></color>\n- Bez efektu [UnlockBuff_Base] na koniec tury zyskuje: [BlessingOfIndexPrescriptEnemy] 1\n- Gdy [BlessingOfIndexPrescriptEnemy] wynosi 9, nie zyskuje efektu [KarmaOfIndexRien]
169. [[mr7] Pasywka wroga [138004] — tekst klimatyczny] 제가 가족을 잃기를 원하십니까.\n\n“여보. 잠시 북부에 좀 다녀올게.”\n“아, 오후에 택배가 오기로 했으니 대신 받아줄 수 있겠니, 딸?”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138004].flavor
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do you wish me to lose my family?\n\n"Honey, I gotta take a quick trip up north today."\n"Ah, also—hey, buddy. I'm expecting a package this afternoon, so would you be a dear and pick it up for me, sweetheart?"
   PL: Czy pragniesz, abym stracił rodzinę?\n\n“Kochanie. Skoczę na chwilę na północ.”\n“A, po południu ma przyjść paczka. Odbierzesz za mnie, córciu?”
170. [[mr7] Pasywka wroga [138005] — nazwa] 해금
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138005].name
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [[mr7] Pasywka wroga [138005] — opis] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 95%/85%/75% 이하면,\n- [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3] 얻음\n\n첫 번째/두 번째 턴 종료 시 [UnlockBuff_Base] 단계가 1/2 미만이면,\n[UnlockBuff_Rien1]/[UnlockBuff_Rien2] 얻음\n\n[UnlockBuff_Base]을 보유하지 않은 상태에서 처음으로 획득할 때\n정신력이 15 미만이면, 정신력을 15까지 회복\n\n\n체력 또는 턴 조건으로 [UnlockBuff_Base] 시,\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [KarmaOfIndexRien] 5 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138005].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [UnlockBuff_Rien1], [UnlockBuff_Rien2], [UnlockBuff_Rien3], [UnlockBuff_Base], [KarmaOfIndexRien]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_Rien1] = 해금 - I / Unlock - I; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [UnlockBuff_Base] = 해금 / Unlock; [KarmaOfIndexRien] = 카르마 / Karmic Consequence
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 95%-/85%-/75%- HP,\n- Gain [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nTurn 1 End: At lower than [UnlockBuff_Base] stage 1, gain [UnlockBuff_Rien1]\nTurn 2 End: At lower than [UnlockBuff_Base] stage 2, gain [UnlockBuff_Rien2]\n\nWhen gaining [UnlockBuff_Base] for the first time, if this unit's SP is below 15, heal up to 15 SP\n\nWhen [UnlockBuff_Base] is activated due to HP or Turn conditionals:\n- At less than 3/6/9 [BlessingOfIndexPrescriptEnemy] Stack, raise the Stack to 3/6/9 and gain 5 [KarmaOfIndexRien] at the next Turn Start for every Stack gained
   PL: Jeśli na koniec tury [BlessingOfIndexPrescriptEnemy] wynosi 3/6/9 lub HP wynosi 95%/85%/75% albo mniej:\n- Zyskuje: [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nJeśli na koniec pierwszej/drugiej tury stopień efektu [UnlockBuff_Base] jest niższy niż 1/2:\nzyskuje: [UnlockBuff_Rien1]/[UnlockBuff_Rien2]\n\nPrzy pierwszym zyskaniu efektu [UnlockBuff_Base], gdy go jeszcze nie ma,\njeśli Poczytalność jest poniżej 15, odzyskuje ją do 15\n\n\nPrzy zyskaniu efektu [UnlockBuff_Base] dzięki warunkowi HP lub tury:\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 3/6/9, zmienia się na 3/6/9;\nza każdy zyskany punkt na początku następnej tury zyskuje: [KarmaOfIndexRien] 5
172. [[mr7] Pasywka wroga [138005] — tekst klimatyczny] “지령을 따라가다 보면 닫힌 것들이 풀리기 마련.”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138005].flavor
   limit: do 120 znaków
   EN: "Following the Prescripts is to unlock what is locked."
   PL: “Kto idzie za Nakazami, temu w końcu otwiera się to, co zamknięte.”
173. [[mr7] Pasywka wroga [138101] — nazwa] 아비 뤼엔 [모조품]
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138101].name
   limit: do 40 znaków
   EN: Rien, the Father [Imitation]
   PL: Ojciec Rien [Imitacja]
174. [[mr7] Pasywka wroga [138101] — opis] <color=#ff6000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -75%</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -75%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 15 미만이면, 정신력을 15까지 회복\n\n체력이 55% 이하가 되어 페이즈 변경 시, 다음 효과 적용\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- [IndexPrescript_RienSecondPhase] 얻음\n- [BurningWoundRien_Mask]이 [BurningWoundRien]로 변경\n- [KarmaOfIndexRien]가 [KarmaOfIndexRien_2Phase]로 변경되고 10 얻음\n- [Shin_Rien]이 없으면 즉시 얻음\n\n체력이 25% 이하면 패턴이 변경되어 특정 스킬이 더욱 강력해짐
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138101].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [UnlockBuff_Base], [IndexPrescript_RienSecondPhase], [BurningWoundRien_Mask], [BurningWoundRien], [KarmaOfIndexRien], [KarmaOfIndexRien_2Phase], [Shin_Rien]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_RienSecondPhase] = 지령[단말기] - 경고 / Prescript: [Device] - Warning; [BurningWoundRien_Mask] = 뤼엔의 가면 / Rien's Mask …
   EN: <color=#ff6000><mark=#ff000040><b><u>Take -75% damage from Unopposed Attacks</u></b></mark></color>\nTake -75% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 15, heal up to 15 SP\n\nWhen this unit enters a new phase at 55% HP, gain the following effects:\n- Remove all effects other than those exclusive to this unit\n- Gain [IndexPrescript_RienSecondPhase]\n- Convert [BurningWoundRien_Mask] to [BurningWoundRien]\n- Convert [KarmaOfIndexRien] to [KarmaOfIndexRien_2Phase]; then gain 10 Stacks of that effect\n- If this unit does not have [Shin_Rien], immediately gain that effect\n\nAt 25% or lower HP, gain a new pattern and greatly enhance a certain Skill
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od ataków jednostronnych -75%</u></b></mark></color>\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -75%\nPrzy odzyskiwaniu Poczytalności dzięki [UnlockBuff_Base]: jeśli jest poniżej 15, odzyskuje ją do 15\n\nGdy HP spadnie do 55% lub mniej i faza się zmieni:\n- Znikają wszystkie efekty poza własnymi efektami jednostki\n- Zyskuje: [IndexPrescript_RienSecondPhase]\n- [BurningWoundRien_Mask] zmienia się w [BurningWoundRien]\n- [KarmaOfIndexRien] zmienia się w [KarmaOfIndexRien_2Phase]; zyskuje 10\n- Bez efektu [Shin_Rien] natychmiast go zyskuje\n\nPrzy HP 25% lub mniej wzorzec się zmienia, a pewna umiejętność staje się dużo silniejsza
175. [[mr7] Pasywka wroga [138101] — tekst klimatyczny] 누군가를 따라해야 하는 것만 같았고 그게 누군지 몰라 지령을 의심하고 거스를 뻔했지만, 뒤늦게 자신이 누구를 닮게 되었는지 깨닫고, 지령의 뜻을 받아들여 완성된 거짓 아비.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138101].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once, he harbored a suspicion that he was being shaped into an imitation of someone; he doubted the Will and nearly defied it, for he did not know whom he was to mimic. Only when it was too late did he understand its intent and come to accept the Prescript's will.\nOnly then was the false father completed.
   PL: Zdawało mu się, że musi kogoś naśladować, a nie wiedząc kogo, zwątpił w Nakaz i o mało mu się nie sprzeciwił. Lecz po czasie pojął, do kogo się upodobnił, przyjął wolę Nakazu i tak dopełnił się fałszywy Ojciec.
176. [[mr7] Pasywka wroga [138102] — nazwa] 신탁 단말기 [카두세우스] - 완전 해금
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138102].name
   limit: do 60 znaków
   EN: Oracle Device [Caduceus] - Full Unlock
   PL: Urządzenie wyroczni [Kaduceusz] - Pełne odblokowanie
177. [[mr7] Pasywka wroga [138102] — opis] <color=#ff6000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2 이상 획득 불가)\n- 특수 패턴에서만 사용하는 스킬로는 얻지 않음\n\n턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬 사용\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +15\n- 턴 종료 시 다음 턴에, [Vulnerable] 2, [ResultReduction] 3 얻음\n\n페이즈가 변경된 턴부터 효과 발동\n- 세 턴마다 [StackRienSpecialSkill]가 9 미만이면,\n9까지 증가하고 (증가한 수치 x 5)만큼 [KarmaOfIndexRien_2Phase] 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138102].desc
   limit: do 1240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RienWeapon01Hatchet2phase], [RienWeapon02Stiletto2phase], [RienWeapon03Greatsword2phase], [RienWeapon04Rapier2phase], [RienWeapon05Sledgehammer2phase], [RienWeapon06Ultragreatsword2phase], [RienWeapon07Lance2phase], [RienWeapon08Chain2phase], [RienWeapon09Scythe2phase], [StackRienSpecialSkill], [Vulnerable], [ResultReduction], [KarmaOfIndexRien_2Phase]
   znaczenie tagów: [RienWeapon01Hatchet2phase] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [RienWeapon02Stiletto2phase] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [RienWeapon03Greatsword2phase] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [RienWeapon04Rapier2phase] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [RienWeapon05Sledgehammer2phase] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [RienWeapon06Ultragreatsword2phase] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a great sword...; [RienWeapon07Lance2phase] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [RienWeapon08Chain2phase] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: <color=#ff6000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n- Does not gain Stack from a Skill used only in a special pattern\n\nTurn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +15\n- Turn End: Gain 2 [Vulnerable] and 3 [ResultReduction] next turn\n\nActivate the following, starting from the turn in which the phase changed\n- Every 3 turns, at less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 5) [KarmaOfIndexRien_2Phase]
   PL: <color=#ff6000><mark=#ff000040><b><u>Każdej monecie przypada losowa broń ze specjalnym efektem</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nPrzy użyciu umiejętności ataku zyskuje: [StackRienSpecialSkill] 1 (maks. 9)\n- Raz za każdą umiejętność (ta sama nie daje więcej niż raz)\n- Umiejętności używane tylko w specjalnym wzorcu tego nie dają\n\nJeśli na początku tury [StackRienSpecialSkill] wynosi 9, używa potężnej umiejętności\n- Zapis, które umiejętności dały [StackRienSpecialSkill], zeruje się\n- Minimalna i maks. szybkość +15\n- Na koniec tury zyskuje na następną turę: [Vulnerable] 2, [ResultReduction] 3\n\nDziała od tury zmiany fazy\n- Co 3 tury, jeśli [StackRienSpecialSkill] jest poniżej 9:\nrośnie do 9, a jednostka zyskuje: [KarmaOfIndexRien_2Phase] o wartości (przyrost x 5)
178. [[mr7] Pasywka wroga [138102] — tekst klimatyczny] 전파를 통해 지령을 보내는 도시의 신, 헤르메스가 선사한 최고의 무기이자 저주.
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138102].flavor
   limit: do 160 znaków
   EN: An unparalleled weapon and a curse bestowed by Hermes, a god of the City whose Prescripts are distributed by radio waves.
   PL: Najdoskonalsza broń i zarazem klątwa od Hermesa, boga Miasta, który rozsyła Nakazy falami radiowymi.
179. [[mr7] Pasywka wroga [138103] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138103].name
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [[mr7] Pasywka wroga [138103] — opis] 턴 시작 시,\n- 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff6000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n- [BlessingOfIndexPrescriptEnemy]만큼 [Protection] 얻음 (최대 9)\n<color=#ff6000><mark=#ff000040><b><u>· [KarmaOfIndexRien_2Phase] 20당, 1 감소</u></b></mark></color>\n\n공격 시 [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우,\n<color=#ff6000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 다른 무작위 수감자에게 사용\n- 현재 체력이 가장 낮은 대상 우선 (체력 1인 경우 제외)\n- 무작위로 선택된 수감자가 사망하거나 체력이 1이 될 경우, 다른 수감자에게 반복</u></b></mark></color>\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +5% (최대 40%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +50%\n\n페이즈가 변경된 턴부터 효과 발동\n- 턴 시작 시 [BlackNightmare] 얻음\n· 직전 턴에 강력한 스킬을 사용하였으면, 해당 턴에는 [BlackNightmare] 사라짐\n- [BlackNightmare]을 얻을 때 [StackRienSpecialSkill]가 9 미만이면, 특수 패턴 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138103].desc
   limit: do 1570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescriptTargetToPersonality], [SuperCoin], [BlessingOfIndexPrescriptEnemy], [Protection], [KarmaOfIndexRien_2Phase], [BlackNightmare], [StackRienSpecialSkill]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [Protection] = 보호 / Protection; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [StackRienSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: Turn Start:\n- Apply [IndexPrescriptTargetToPersonality] against a random Sinner, and prioritize attacking them\n<color=#ff6000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n- Gain [Protection] equal to [BlessingOfIndexPrescriptEnemy] (max 9)\n<color=#ff6000><mark=#ff000040><b><u>\n· Lose 1 Stack for every 20 [KarmaOfIndexRien_2Phase]</u></b></mark></color>\n\nWhen attacking, if [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff6000><mark=#ff000040><b><u>use the remaining Skills against a random other Sinner\n- Prioritizes targets with the least current HP, unless they have 1 HP\n- When the randomly chosen Sinner is killed, or if the said Sinner's HP is brought down to 1, repeat this effect on another Sinner</u></b></mark></color>\n\nDeal +5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 40%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +50% damage against all targets\n\nStarting from the first turn after the phase change, activate the following effects:\n- Turn Start: Gain [BlackNightmare]\n· If this unit used a powerful attack in the previous turn, lose [BlackNightmare] for that turn\n- When gaining [BlackNightmare], if this unit has fewer than 9 [StackRienSpecialSkill] Stacks, activate a unique pattern
   PL: Na początku tury:\n- Nakłada na losowego Grzesznika: [IndexPrescriptTargetToPersonality], i atakuje go najpierw\n<color=#ff6000><mark=#ff000040><b><u>- Wszystkie monety umiejętności użytych przeciw celowi z efektem [IndexPrescriptTargetToPersonality] zmieniają się w [SuperCoin]</u></b></mark></color>\n- Zyskuje: [Protection] o wartości efektu [BlessingOfIndexPrescriptEnemy] (maks. 9)\n<color=#ff6000><mark=#ff000040><b><u>· Za każde 20 pkt efektu [KarmaOfIndexRien_2Phase] maleje o 1</u></b></mark></color>\n\nJeśli podczas ataku cel z efektem [IndexPrescriptTargetToPersonality] ginie lub nie można go już atakować:\n<color=#ff6000><mark=#ff000040><b><u>pozostałych, niezużytych umiejętności używa przeciw innemu losowemu Grzesznikowi\n- Najpierw cel z najniższym obecnym HP (poza tymi z HP 1)\n- Jeśli wylosowany Grzesznik ginie lub jego HP spada do 1, powtarza to na kolejnym</u></b></mark></color>\n\nObrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +5% za każdy punkt efektu [BlessingOfIndexPrescriptEnemy] (maks. 40%)\n- Gdy [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +50%\n\nDziała od tury zmiany fazy\n- Na początku tury zyskuje: [BlackNightmare]\n· Jeśli w poprzedniej turze użyto potężnej umiejętności, [BlackNightmare] w tej turze znika\n- Jeśli przy zyskaniu efektu [BlackNightmare] [StackRienSpecialSkill] jest poniżej 9, aktywuje specjalny wzorzec
181. [[mr7] Pasywka wroga [138103] — tekst klimatyczny] 가족을 꾸렸습니다.\n\n“당신은 지금 이곳에 있으면 안될 텐데.”\n“아직 작업이 한창이다. 무엇보다 섬세하고 아름답게 장식하고 있거든.”\n“…네놈, 설마 지령을 거스를 셈인가.”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138103].flavor
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I raised a family.\n\n"You're not supposed to be here right now."\n"My work is still much underway, and I'd like to carve them up in peace so they can attain the most exquisite beauty I can sculpt."\n"... Don't tell me, are you here to defy the Prescript?"
   PL: Założyłem rodzinę.\n\n“Nie powinno cię tu teraz być.”\n“Praca wciąż wre. A przede wszystkim ozdabiam ich z niezwykłą finezją i pięknem.”\n“…Czyżbyś zamierzał sprzeciwić się Nakazowi, draniu?”
182. [[mr7] Pasywka wroga [138104] — nazwa] 지령 수행
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138104].name
   (powtórzenie elementu 167 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [[mr7] Pasywka wroga [138104] — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 15 회복, [BlessingOfIndexPrescriptEnemy] 1 얻음 (턴당 1회)\n\n이번 턴에 <color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien_2Phase] 8 얻고 [BlessingOfIndexPrescriptEnemy] 1 잃음</u></b></mark></color>\n- 강력한 스킬을 사용한 턴일 경우, 대신 [KarmaOfIndexRien_2Phase] 12 얻고 [BlessingOfIndexPrescriptEnemy] 2 잃음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138104].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptEnemy], [KarmaOfIndexRien_2Phase]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 15 SP and gain 1 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff6000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 8 [KarmaOfIndexRien_2Phase] and lose 1 [BlessingOfIndexPrescriptEnemy]</u></b></mark></color>\n- If this unit used a powerful Skill this turn, gain 12 [KarmaOfIndexRien_2Phase] and lose 2 [BlessingOfIndexPrescriptEnemy] instead
   PL: Jeśli w tej turze wypełniono efekt [IndexPrescript_Base_2nd]:\nkoniec tury: odzyskuje 15 pkt Poczytalności, zyskuje: [BlessingOfIndexPrescriptEnemy] 1 (1 raz na turę)\n\nJeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>efektu [IndexPrescript_Base_2nd] nie wypełniono:\nkoniec tury: zyskuje: [KarmaOfIndexRien_2Phase] 8, traci: [BlessingOfIndexPrescriptEnemy] 1</u></b></mark></color>\n- W turze z potężną umiejętnością zamiast tego zyskuje: [KarmaOfIndexRien_2Phase] 12, traci: [BlessingOfIndexPrescriptEnemy] 2
184. [[mr7] Pasywka wroga [138104] — tekst klimatyczny] 가족을… 잃었습니다.\n \n“가지마…”\n“이대로 가지마… 아빠…  우리… 살려줘…”
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138104].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I... lost my family.\n\n"Don't go..."\n"Don't go... Not... like this... Daddy... Please... help us..."
   PL: Straciłem… rodzinę.\n \n“Nie idź…”\n“Nie idź tak… tato…  ratuj… nas…”
185. [[mr7] Pasywka wroga [138301] — nazwa] 제 모든 신체 요소는 이미 티비아에
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138301].name
   limit: do 60 znaków
   EN: All of My Corpus has been Given to Tibia
   PL: Całe moje ciało należy już do Tibii
186. [[mr7] Pasywka wroga [138301] — opis] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138301].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [Burst], [Sinking], [Laceration], [CrimsonTakeDamageUp], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: Obrażenia HP i Poczytalności otrzymywane od efektów [Combustion], [Vibration], [Burst], [Sinking] -30%\nObrażenia otrzymywane od efektu [Laceration] -50%\n\nNa początku tury, w stanie przełamania, wychodzi z niego. Następnie zyskuje: [CrimsonTakeDamageUp] 2 i do następnej tury nie może używać umiejętności ‘Instalacja nr 3: “Prowizoryczna klatka żeber”’ (1 raz na walkę)\n\nNa koniec tury za każde 4 punkty efektu [Combustion] na sobie zyskuje na następną turę: [DefenseDown] 1 (maks. 15)
187. [[mr7] Pasywka wroga [138306] — nazwa] 제자의 전시를 잠시 감상해 볼까요
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138306].name
   limit: do 70 znaków
   EN: Allow Me to Briefly Enjoy My Pupil's Exhibition
   PL: Pozwolę sobie obejrzeć wystawę ucznia
188. [[mr7] Pasywka wroga [138306] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138306].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [SupportProtect]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense
   EN: If this unit has [SupportProtect], <color=#ff6000><mark=#ff000040><b><u>lose 1 [SupportProtect] on Clash Start</u></b></mark></color> (once per Skill)
   PL: Jeśli ma efekt [SupportProtect], <color=#ff6000><mark=#ff000040><b><u>na początku starcia [SupportProtect] -1</u></b></mark></color> (1 raz na umiejętność)
189. [[mr7] Pasywka wroga [141704] — nazwa] 갤러리에서는 갤러리만의 감상 규칙이 있는 법
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141704].name
   limit: do 70 znaków
   EN: Visitors Must Respect the Rules of the Gallery
   PL: Galeria ma własne zasady zwiedzania
190. [[mr7] Pasywka wroga [141704] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141704].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [[mr7] Pasywka wroga [141706] — nazwa] 마에스트로님의 앞에서 작품으로 증명해 보이겠어
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141706].name
   limit: do 80 znaków
   EN: With this Artwork, I will Prove Myself before the Maestro
   PL: Dziełem dowiodę swej wartości przed Maestro
192. [[mr7] Pasywka wroga [141706] — opis] 약지 아비 등장 시 자신의 정신력이 20미만이면, 정신력이 20이 됨
   źródło: Passives_Abnormality-mr7.json :: dataList[id=141706].desc
   limit: do 120 znaków
   EN: At less than 20 SP when the Ring Nursefather enters the Encounter, heal SP to 20
   PL: Gdy pojawia się Ojciec Serdecznego Palca, a Poczytalność jest poniżej 20, rośnie do 20
193. [[mr7] Pasywka wroga [138302] — nazwa] 뛰어다니는 관객은 의자에 앉아 감상하시죠
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138302].name
   limit: do 60 znaków
   EN: Please, Do Stop Running and Be Seated
   PL: Biegających widzów prosimy o zajęcie miejsc
194. [[mr7] Pasywka wroga [138302] — opis] 턴 종료 시 속도가 가장 빠른 수감자에게 다음 턴에 [RedemptionTheRings] 부여
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138302].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RedemptionTheRings]
   znaczenie tagów: [RedemptionTheRings] = 재료가 떨어지는 상처 / Ingredient-shedding Wound
   EN: Turn End: Inflict [RedemptionTheRings] next turn to the Sinner with the fastest Speed
   PL: Na koniec tury nakłada na następną turę na najszybszego Grzesznika: [RedemptionTheRings]

## [mr8] Pasywka wroga: Passives_Abnormality-mr8
- plik gry: `Passives_Abnormality-mr8.json`

195. [[mr8] Pasywka wroga [155101] — nazwa] 요리를 잘한다는 거예요
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155101].name
   limit: do 70 znaków
   EN: I can cook up delicious dishes so good, you hear?
   PL: Gotuję pysznie, słyszysz?
196. [[mr8] Pasywka wroga [155101] — opis] <color=#ff6000><mark=#ff000040><b><u>[SapsareeCooking] 보유 시, 턴의 마지막 순서에 ‘앗! 제 식사시간인거예요’ 스킬 사용</u></b></mark></color>\n(자신을 제외한 모든 대상이 사망했거나, 흐트러짐 상태에서는 발동하지 않음)\n턴 종료 시 ‘앗! 제 식사시간인거예요’ 스킬을 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155101].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SapsareeCooking], [SapsareeHungry]
   znaczenie tagów: [SapsareeCooking] = 토막난 요리재료 / Chopped Ingredients; [SapsareeHungry] = 배고픈 거예요 / Got an appetite, you hear?
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [SapsareeCooking], use the "Aah! I'm on lunch break, you hear?" Skill at the very end of the turn</u></b></mark></color>\n(does not activate if all other targets are defeated, or if this unit is Staggered)\nTurn End: If this unit failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: <color=#ff6000><mark=#ff000040><b><u>Z efektem [SapsareeCooking] na końcu kolejności tury używa umiejętności ‘Ach! Mam przerwę na posiłek, słyszysz?’</u></b></mark></color>\n(nie działa, gdy wszystkie inne cele nie żyją lub gdy ma stan przełamania)\nJeśli do końca tury nie użyje ‘Ach! Mam przerwę na posiłek, słyszysz?’, zyskuje: [SapsareeHungry] 1
197. [[mr8] Pasywka wroga [155101] — tekst klimatyczny] 5층 레스토랑에서 이런 건 요리라 불러주지도 않는다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155101].flavor
   limit: do 120 znaków
   EN: The restaurant on 5F would not dignify this with the word "cooking."
   PL: W restauracji na 5. piętrze czegoś takiego nawet nie nazwaliby gotowaniem.
198. [[mr8] Pasywka wroga [155702] — nazwa] 핸드메이드
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155702].name
   limit: do 40 znaków
   EN: Handmade
   PL: Handmade
199. [[mr8] Pasywka wroga [155702] — opis] 전장의 바늘이[TabExplain] 1개당 스킬 최종 위력 +1
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155702].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Skill Final Power +1 for every Needlekin[TabExplain] on the field
   PL: Moc końcowa umiejętności +1 za każdego Igiełka[TabExplain] na polu walki
200. [[mr8] Pasywka wroga [155702] — tekst klimatyczny] 손 바느질은 숙련된 기능공들의 수가 생명이다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155702].flavor
   limit: do 150 znaków
   EN: No hand sewing survives on one pair of hands alone. A host of practiced artisans are needed to breathe life into it.
   PL: W szyciu ręcznym o wszystkim decyduje liczba wprawnych rzemieślników.
201. [[mr8] Pasywka wroga [156301] — nazwa] 르누아르 개버딘 원단
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156301].name
   limit: do 40 znaków
   EN: Le Noir: Gabardine Fabric
   PL: Le Noir: gabardyna
202. [[mr8] Pasywka wroga [156301] — opis] 스테이지 시작 시, [NoirSuit] 30 얻음\n\n턴 시작 시,\n- 자신의 최대 체력의 ([NoirSuit]/5)%만큼 보호막 얻음 (흐트러진 경우 제외)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156301].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [NoirSuit]
   znaczenie tagów: [NoirSuit] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat
   EN: Encounter Start: Gain 30 [NoirSuit]\n\nTurn Start: Gain Shield equal to ([NoirSuit] / 5)% of this unit's max HP (unless Staggered)
   PL: Na początku etapu zyskuje: [NoirSuit] 30\n\nNa początku tury:\n- zyskuje Tarczę równą ([NoirSuit]/5)% maks. HP (chyba że ma stan przełamania)
203. [[mr8] Pasywka wroga [156301] — tekst klimatyczny] 포멀하면서도 탄탄함을 지향하는 르누아르가 선보이는 플래그쉽 원단.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156301].flavor
   limit: do 120 znaków
   EN: The Noirs' flagship gabardine, tailored toward formality without sacrificing firmness.
   PL: Flagowa tkanina Le Noir, stawiającego na elegancję i solidność zarazem.
204. [[mr8] Pasywka wroga [156403] — nazwa] 진형 보존
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156403].name
   limit: do 40 znaków
   EN: Formation Conservation
   PL: Zachowanie szyku
205. [[mr8] Pasywka wroga [156403] — opis] 르누아르 소속 아군의 레벨이 대폭 증가\n\n전장에 생존한 르누아르 소속 아군 1명당 모든 르누아르 소속 아군이 받는 피해량 -5%\n르누아르 소속 아군 사망시, 이번 전투 동안 모든 르누아르 소속 아군이 [NoirSquareCollapse] 1 얻음 (새로 등장하는 유닛 포함)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156403].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [NoirSquareCollapse]
   znaczenie tagów: [NoirSquareCollapse] = 진형 붕괴 / Formation Collapse
   EN: Boost the level of "Le Noir" allies\n\nAll "Le Noir" allies take -5% damage for every living "Le Noir" ally on the field\nOn death of a "Le Noir" ally, all "Le Noir" allies gain 1 [NoirSquareCollapse] for the rest of this Encounter (including newly summoned units)
   PL: Znacznie zwiększa poziom sojuszników z Le Noir\n\nZa każdego żyjącego sojusznika z Le Noir na polu walki obrażenia otrzymywane przez wszystkich sojuszników z Le Noir -5%\nGdy zginie sojusznik z Le Noir, do końca tej walki wszyscy sojusznicy z Le Noir zyskują: [NoirSquareCollapse] 1 (także nowo pojawiające się jednostki)
206. [[mr8] Pasywka wroga [156403] — tekst klimatyczny] 하나하나 자리를 지켜 업무를 수행하고 그 모습들이 모여 하나의 진형이되고 그 진형은 전체를 보존하기 위한 도상이되니, 각자의 자리에서 맡은 바를 충실히 이행하라.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156403].flavor
   limit: do 300 znaków
   EN: Each stays at their post and faithfully performs the duty entrusted to them. Together, they form a formation, and that formation becomes an image that preserves the whole. Fulfill thy charge faithfully, each in thine appointed place.
   PL: Każdy trzyma swoje miejsce i pełni swe obowiązki, a te obrazy składają się w jeden szyk, który staje się ikoną zachowania całości, niechaj więc każdy wiernie wypełnia powinność na swoim posterunku.
207. [[mr8] Pasywka wroga [156404] — nazwa] 전투 속행
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156404].name
   limit: do 40 znaków
   EN: The Battle Continues
   PL: Walka trwa dalej
208. [[mr8] Pasywka wroga [156404] — opis] 스테이지 시작시, 정신력이 45인 상태로 시작
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156404].desc
   limit: do 120 znaków
   EN: Start this Encounter with 45 SP
   PL: Zaczyna etap z 45 pkt Poczytalności

## [night-clean-up-re] Pasywka wroga: Passives_Abnormality-night-clean-up-re
- plik gry: `Passives_Abnormality-night-clean-up-re.json`

209. [[night-clean-up-re] Pasywka wroga [9018601] — nazwa] 하달받은 명령
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=9018601].name
   limit: do 40 znaków
   EN: Received Mission
   PL: Otrzymany rozkaz
210. [[night-clean-up-re] Pasywka wroga [9018601] — opis] 스테이지 시작 시, [RepressedMurderousIntendHard]를 얻음
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=9018601].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RepressedMurderousIntendHard]
   znaczenie tagów: [RepressedMurderousIntendHard] = 억눌린 살기 / Repressed Bloodthirst
   EN: Encounter Start: Gain [RepressedMurderousIntendHard]
   PL: Na początku etapu zyskuje: [RepressedMurderousIntendHard]
211. [[night-clean-up-re] Pasywka wroga [9018705] — nazwa] 뒷골목의 밤
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=9018705].name
   limit: do 40 znaków
   EN: Night in the Backstreets
   PL: Noc w Zaułkach
212. [[night-clean-up-re] Pasywka wroga [9018705] — opis] 2웨이브 이후로 등장할 경우, 정신력 30으로 등장함\n이 전투에 참여중인 모든 유닛은 퇴각 불가
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=9018705].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When joining after Wave 2, enter with 30 SP\nAll units participating in this battle cannot retreat
   PL: Pojawiając się od 2. fali, wchodzi z 30 pkt Poczytalności\nŻadna jednostka w tej walce nie może się wycofać
213. [[night-clean-up-re] Pasywka wroga [142001] — nazwa] 부여받은 명령
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=142001].name
   limit: do 40 znaków
   EN: Bestowed Mission
   PL: Powierzona misja
214. [[night-clean-up-re] Pasywka wroga [142001] — opis] 스테이지 시작 시, [WeighedMurderousIntendHard]를 얻음
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=142001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WeighedMurderousIntendHard]
   znaczenie tagów: [WeighedMurderousIntendHard] = 짓눌린 살기 / Crushed Bloodthirst
   EN: Encounter Start: Gain [WeighedMurderousIntendHard]
   PL: Na początku etapu zyskuje: [WeighedMurderousIntendHard]
215. [[night-clean-up-re] Pasywka wroga [142101] — nazwa] 전투 부상
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=142101].name
   limit: do 40 znaków
   EN: Wounded in Battle
   PL: Rany odniesione w walce
216. [[night-clean-up-re] Pasywka wroga [142101] — opis] 최대 체력의 10% 만큼 체력이 감소한 상태로 전투 시작 (부위 포함)
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=142101].desc
   limit: do 120 znaków
   EN: Begins Encounter with 10% less HP (including Parts)
   PL: Zaczyna walkę z HP obniżonym o 10% maks. HP (także części)

## [pilgrimage] Wróg / część: Enemies-pilgrimage
- plik gry: `Enemies-pilgrimage.json`

217. [[pilgrimage] Wróg / część [91027] — nazwa] 해안의 폭주자
   źródło: Enemies-pilgrimage.json :: dataList[id=91027].name
   limit: do 40 znaków
   EN: Shell Sea Runner
   PL: Szaleniec z Wybrzeża
218. [[pilgrimage] Wróg / część [91027] — opis] 일반 적
   źródło: Enemies-pilgrimage.json :: dataList[id=91027].desc
   limit: do 120 znaków
   EN: Regular Enemy
   PL: Zwykły wróg
219. [[pilgrimage] Wróg / część [91028] — nazwa] 저해의 활주자
   źródło: Enemies-pilgrimage.json :: dataList[id=91028].name
   limit: do 40 znaków
   EN: Deep Sea Slider
   PL: Ślizgacz z Dna Morza
220. [[pilgrimage] Wróg / część [91028] — opis] 일반 적
   źródło: Enemies-pilgrimage.json :: dataList[id=91028].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [[pilgrimage] Wróg / część [91029] — nazwa] 발해의 수확자
   źródło: Enemies-pilgrimage.json :: dataList[id=91029].name
   limit: do 40 znaków
   EN: Basin Sea Reaper
   PL: Żniwiarz z Zatoki
222. [[pilgrimage] Wróg / część [91029] — opis] 일반 적
   źródło: Enemies-pilgrimage.json :: dataList[id=91029].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [[pilgrimage] Wróg / część [91030] — nazwa] 심해의 정초자
   źródło: Enemies-pilgrimage.json :: dataList[id=91030].name
   limit: do 40 znaków
   EN: Nethersea Founder
   PL: Fundator z Głębin
224. [[pilgrimage] Wróg / część [91030] — opis] 일반 적
   źródło: Enemies-pilgrimage.json :: dataList[id=91030].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [[pilgrimage] Wróg / część [91031] — nazwa] 심해의 분출자
   źródło: Enemies-pilgrimage.json :: dataList[id=91031].name
   limit: do 40 znaków
   EN: Nethersea Spewer
   PL: Miotacz z Głębin
226. [[pilgrimage] Wróg / część [91031] — opis] 일반 적
   źródło: Enemies-pilgrimage.json :: dataList[id=91031].desc
   (powtórzenie elementu 218 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [[pilgrimage] Wróg / część [91032] — nazwa] 성도의 손
   źródło: Enemies-pilgrimage.json :: dataList[id=91032].name
   limit: do 40 znaków
   EN: Hand of the Saint
   PL: Dłoń Świętego
228. [[pilgrimage] Wróg / część [91032] — opis] 기믹용
   źródło: Enemies-pilgrimage.json :: dataList[id=91032].desc
   limit: do 120 znaków
   EN: Gimmick
   PL: Do mechaniki
229. [[pilgrimage] Wróg / część [1292] — nazwa] 해안의 폭주자
   źródło: Enemies-pilgrimage.json :: dataList[id=1292].name
   (powtórzenie elementu 217 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [[pilgrimage] Wróg / część [1292] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1292].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
231. [[pilgrimage] Wróg / część [1293] — nazwa] 저해의 활주자
   źródło: Enemies-pilgrimage.json :: dataList[id=1293].name
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [[pilgrimage] Wróg / część [1293] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1293].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [[pilgrimage] Wróg / część [1294] — nazwa] 발해의 수확자
   źródło: Enemies-pilgrimage.json :: dataList[id=1294].name
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [[pilgrimage] Wróg / część [1294] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1294].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [[pilgrimage] Wróg / część [1295] — nazwa] 심해의 정초자
   źródło: Enemies-pilgrimage.json :: dataList[id=1295].name
   (powtórzenie elementu 223 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [[pilgrimage] Wróg / część [1295] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1295].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [[pilgrimage] Wróg / część [1296] — nazwa] 심해의 분출자
   źródło: Enemies-pilgrimage.json :: dataList[id=1296].name
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [[pilgrimage] Wróg / część [1296] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1296].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [[pilgrimage] Wróg / część [1289] — nazwa] 날렵한 심해 신도
   źródło: Enemies-pilgrimage.json :: dataList[id=1289].name
   limit: do 40 znaków
   EN: Swift Cultist of the Deep
   PL: Zwinny wyznawca Głębin
240. [[pilgrimage] Wróg / część [1289] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1289].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [[pilgrimage] Wróg / część [1290] — nazwa] 끈질긴 심해 신도
   źródło: Enemies-pilgrimage.json :: dataList[id=1290].name
   limit: do 50 znaków
   EN: Steadfast Cultist of the Deep
   PL: Wytrwały wyznawca Głębin
242. [[pilgrimage] Wróg / część [1290] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1290].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [[pilgrimage] Wróg / część [1291] — nazwa] 파비우스
   źródło: Enemies-pilgrimage.json :: dataList[id=1291].name
   limit: do 40 znaków
   EN: Fabius
   PL: Fabius
244. [[pilgrimage] Wróg / część [1291] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1291].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [[pilgrimage] Wróg / część [1298] — nazwa] 파비우스
   źródło: Enemies-pilgrimage.json :: dataList[id=1298].name
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [[pilgrimage] Wróg / część [1298] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1298].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [[pilgrimage] Wróg / część [1288] — nazwa] 마지막 기사
   źródło: Enemies-pilgrimage.json :: dataList[id=1288].name
   limit: do 40 znaków
   EN: The Last Knight
   PL: Ostatni Rycerz
248. [[pilgrimage] Wróg / część [1288] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1288].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [[pilgrimage] Wróg / część [1297] — nazwa] 선망하여 표류하는 메이어스
   źródło: Enemies-pilgrimage.json :: dataList[id=1297].name
   limit: do 40 znaków
   EN: Mayors, the Yearning Flotsam
   PL: Mayors, Tęskniący Rozbitek
250. [[pilgrimage] Wróg / część [1297] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1297].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [[pilgrimage] Wróg / część [1299] — nazwa] 성도의 손
   źródło: Enemies-pilgrimage.json :: dataList[id=1299].name
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [[pilgrimage] Wróg / część [1299] — opis] 본체
   źródło: Enemies-pilgrimage.json :: dataList[id=1299].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [[pilgrimage] Wróg / część [129901] — nazwa] 장치
   źródło: Enemies-pilgrimage.json :: dataList[id=129901].name
   limit: do 40 znaków
   EN: Device
   PL: Urządzenie
254. [[pilgrimage] Wróg / część [129901] — opis] 부위
   źródło: Enemies-pilgrimage.json :: dataList[id=129901].desc
   limit: do 120 znaków
   EN: Part
   PL: Część

## [pilgrimage] Umiejętności wrogów / Anomalii — Skills_Abnormality-pilgrimage
- grupa rozdziału/trybu: `pilgrimage` · plik: `Skills_Abnormality-pilgrimage.json`

255. [Umiejętność wroga [128801] (ulepszenie 1) — nazwa] 파도를 꿰뚫는 창
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128801].levelList[level=1].name
   limit: do 40 znaków
   EN: Tidepiercer Lance
   PL: Lanca przebijająca fale
256. [Umiejętność wroga [128801] (ulepszenie 1) — opis] [WhenUse] [ColdAirDOQ]를 보유한 적 2명 당, 합 위력 +1 (최대 2)\n[WhenUse] 대상의 [ColdAirDOQ] 1당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128801].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ColdAirDOQ]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ColdAirDOQ] = 냉기 / Cold
   EN: [WhenUse] Clash Power +1 for every 2 enemies with [ColdAirDOQ] (max 2)\n[WhenUse] Final Power +1 for every [ColdAirDOQ] on target (max 2)
   PL: [WhenUse] Siła starcia +1 za każdych 2 wrogów z efektem [ColdAirDOQ] (maks. 2)\n[WhenUse] Moc końcowa +1 za każdy punkt efektu [ColdAirDOQ] celu (maks. 2)
257. [Umiejętność wroga [128801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
258. [Umiejętność wroga [128802] (ulepszenie 1) — nazwa] 파도를 부수는 창
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].name
   limit: do 40 znaków
   EN: Tidebreaker Lance
   PL: Lanca krusząca fale
259. [Umiejętność wroga [128802] (ulepszenie 1) — opis] [WhenUse] [ColdAirDOQ]를 보유한 적 2명 당, 기본 위력 +1 (최대 2)\n[WhenUse] 메인 타겟에게 [ColdAirDOQ]가 존재할 시 가중치 + 1\n[WhenUse] 메인 타겟의 [ColdAirDOQ] 1당 최종 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ColdAirDOQ], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ColdAirDOQ] = 냉기 / Cold; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +1 for every 2 enemies with [ColdAirDOQ] (max 2)\n[WhenUse] If the main target has [ColdAirDOQ], gain +1 Atk Weight\n[WhenUse] Final Power +1 for every [ColdAirDOQ] on the main target (max 2)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc bazowa +1 za każdych 2 wrogów z efektem [ColdAirDOQ] (maks. 2)\n[WhenUse] Jeśli główny cel ma efekt [ColdAirDOQ]: waga ataku + 1\n[WhenUse] Moc końcowa +1 za każdy punkt efektu [ColdAirDOQ] głównego celu (maks. 2)\n[DefeatDuel] Obrażenia -50%; obrażenia tej umiejętności nie przełamują celu
260. [Umiejętność wroga [128802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가\n- 대상이 [ColdAirDOQ]를 보유하고 있으면 [Sinking] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Sinking], [ColdAirDOQ]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [ColdAirDOQ] = 냉기 / Cold
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count\n- If target has [ColdAirDOQ], inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)\n- Jeśli cel ma efekt [ColdAirDOQ], nakłada: [Sinking] 1
261. [Umiejętność wroga [128802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [128802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
263. [Umiejętność wroga [128803] (ulepszenie 1) — nazwa] 파도 사냥
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].name
   limit: do 40 znaków
   EN: Tide-Hunt
   PL: Polowanie na fale
264. [Umiejętność wroga [128803] (ulepszenie 1) — opis] [FreezingDOQ]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [FreezingDOQ]을 보유한 대상을 공격할 시 공격 가중치 + 2\n[WhenUse] [ColdAirDOQ]를 보유한 적 2명당, 코인 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [FreezingDOQ], [WhenUse], [ColdAirDOQ], [DefeatDuel]
   znaczenie tagów: [FreezingDOQ] = 빙결 / Frozen; [WhenUse] = [사용시] / [On Use]; [ColdAirDOQ] = 냉기 / Cold; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [FreezingDOQ]\nCan Clash with this Skill regardless of Speed\n[WhenUse] When attacking targets with [FreezingDOQ], gain +2 Atk Weight\n[WhenUse] Coin Power +1 for every 2 enemies with [ColdAirDOQ] (max 2)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: Najpierw bierze na cel jednostkę z efektem [FreezingDOQ]\nMożna podjąć z tą umiejętnością starcie bez względu na szybkość\n[WhenUse] Przy ataku na cel z efektem [FreezingDOQ]: waga ataku + 2\n[WhenUse] Moc monety +1 za każdych 2 wrogów z efektem [ColdAirDOQ] (maks. 2)\n[DefeatDuel] Obrażenia -50%; obrażenia tej umiejętności nie przełamują celu
265. [Umiejętność wroga [128803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
266. [Umiejętność wroga [128803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [AttackUp] 3 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AttackUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttackHead] Gain 3 [AttackUp] (once per turn)
   PL: [OnSucceedAttackHead] Zyskuje: [AttackUp] 3 (1 raz na turę)
267. [Umiejętność wroga [128803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [128803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [EnemyKill] 대상이 [FreezingDOQ]을 보유한 상태라면 정신력 20 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [FreezingDOQ]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [FreezingDOQ] = 빙결 / Frozen
   EN: [EnemyKill] If target has [FreezingDOQ], heal 20 SP
   PL: [EnemyKill] Jeśli cel miał efekt [FreezingDOQ], odzyskuje 20 pkt Poczytalności
269. [Umiejętność wroga [128804] (ulepszenie 1) — nazwa] 바다를 죽여라, 바다를 죽여!!
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].name
   limit: do 50 znaków
   EN: Slay the Ocean, Slay the Ocean!!
   PL: Zabić morze, zabić morze!!
270. [Umiejętność wroga [128804] (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] [ColdAirDOQ]를 보유한 적 1명 당, 피해량 +5% (최대 30%)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [ColdAirDOQ]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [ColdAirDOQ] = 냉기 / Cold
   EN: [CantDuel]\n[WhenUse] Deal +5% damage for every enemy with [ColdAirDOQ] (max 30%)
   PL: [CantDuel]\n[WhenUse] Obrażenia +5% za każdego wroga z efektem [ColdAirDOQ] (maks. 30%)
271. [Umiejętność wroga [128804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
272. [Umiejętność wroga [128804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
273. [Umiejętność wroga [128804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [AttackUp] 3 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [128804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] (1 + 대상의 [ColdAirDOQ] 수치) x 10 만큼 추가 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ColdAirDOQ]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ColdAirDOQ] = 냉기 / Cold
   EN: [OnSucceedAttack] Inflict 10(1 + [ColdAirDOQ] on target) bonus Gloom damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Przygnębienia: (1 + wartość [ColdAirDOQ] celu) x 10
275. [Umiejętność wroga [128804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [EnemyKill] 대상이 [FreezingDOQ]을 보유한 상태라면 정신력 20 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [128805] (ulepszenie 1) — nazwa] 바다를 죽여라, 바다를 죽여!!
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].name
   (powtórzenie elementu 269 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [128805] (ulepszenie 1) — opis] [FreezingDOQ]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [ColdAirDOQ]를 보유한 걸린 적 1명 당, 피해량 +5% (최대 30%)\n[WhenUse] [ColdAirDOQ]를 보유한 적 2명 당, 코인 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [FreezingDOQ], [WhenUse], [ColdAirDOQ], [DefeatDuel]
   znaczenie tagów: [FreezingDOQ] = 빙결 / Frozen; [WhenUse] = [사용시] / [On Use]; [ColdAirDOQ] = 냉기 / Cold; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes targets with [FreezingDOQ]\nCan Clash with this Skill regardless of Speed\n[WhenUse] Deal +5% damage for every enemy with [ColdAirDOQ] (max 30%)\n[WhenUse] Coin Power +1 for every 2 enemies with [ColdAirDOQ] (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Najpierw bierze na cel jednostkę z efektem [FreezingDOQ]\nMożna podjąć z tą umiejętnością starcie bez względu na szybkość\n[WhenUse] Obrażenia +5% za każdego wroga z efektem [ColdAirDOQ] (maks. 30%)\n[WhenUse] Moc monety +1 za każdych 2 wrogów z efektem [ColdAirDOQ] (maks. 3)\n[DefeatDuel] Obrażenia -80%; obrażenia tej umiejętności nie przełamują celu
278. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 5
280. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +1)
282. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttackHead] [AttackUp] 3 얻음 (턴 당 1회)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] (1 + 대상의 [ColdAirDOQ] 수치) x 10 만큼 추가 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ColdAirDOQ]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ColdAirDOQ] = 냉기 / Cold
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10(1 + [ColdAirDOQ] on target) bonus Gloom damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Przygnębienia: (1 + wartość [ColdAirDOQ] celu) x 10
285. [Umiejętność wroga [128805] (ulepszenie 1) — moneta 3, efekt 3 — opis] [EnemyKill] 대상이 [FreezingDOQ]을 보유한 상태라면 정신력 20 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [128806] (ulepszenie 1) — nazwa] 굴복하지 않는 기사
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128806].levelList[level=1].name
   limit: do 40 znaków
   EN: The Indomitable Knight
   PL: Nieugięty rycerz
287. [Umiejętność wroga [128806] (ulepszenie 1) — opis] [CanDuelGuard]\n[WhenUse] 다음 턴에 [Agility] 2 얻음 (턴 당 1회)\n[WinDuel] 정신력 15 회복\n[DefeatDuel] 정신력 10 감소
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128806].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WhenUse], [Agility], [WinDuel], [DefeatDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WhenUse] = [사용시] / [On Use]; [Agility] = 신속 / Haste; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CanDuelGuard]\n[WhenUse] Gain 2 [Agility] next turn (once per turn)\n[WinDuel] Heal 15 SP\n[DefeatDuel] Lose 10 SP
   PL: [CanDuelGuard]\n[WhenUse] Następna tura: [Agility] 2 (1 raz na turę)\n[WinDuel] Poczytalność +15\n[DefeatDuel] Poczytalność -10
288. [Umiejętność wroga [128806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [128901] (ulepszenie 1) — nazwa] 세포 주입
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128901].levelList[level=1].name
   limit: do 40 znaków
   EN: Cell Injection
   PL: Wstrzyknięcie komórek
290. [Umiejętność wroga [128901] (ulepszenie 1) — opis] [OnDirectAttack] 이 스킬 코인 위력 +2
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnDirectAttack]
   znaczenie tagów: [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]
   EN: [OnDirectAttack] Coin Power +2 for this Skill
   PL: [OnDirectAttack] Moc monety tej umiejętności +2
291. [Umiejętność wroga [128901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność wroga [128901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [NervousImpairment] 5 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [NervousImpairment]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [NervousImpairment] 5
293. [Umiejętność wroga [128901] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [SeaTerrorCell] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128901].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [SeaTerrorCell]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [SeaTerrorCell] = 시테러 동화 / Sea Terror Assimilation
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [SeaTerrorCell]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [SeaTerrorCell] 1
294. [Umiejętność wroga [128902] (ulepszenie 1) — nazwa] 찢어베기
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128902].levelList[level=1].name
   limit: do 40 znaków
   EN: Ripping Slice
   PL: Cięcie rozrywające
295. [Umiejętność wroga [128902] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당, 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128902].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Final Power +1 for every 6 [Sinking] on target (max 2)
   PL: Moc końcowa +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)
296. [Umiejętność wroga [128902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Umiejętność wroga [128902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność wroga [128903] (ulepszenie 1) — nazwa] 휘둘러 베기
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128903].levelList[level=1].name
   limit: do 40 znaków
   EN: Swinging Slice
   PL: Cięcie z zamachu
299. [Umiejętność wroga [128903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Binding] 1 당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: [WhenUse] Coin Power +1 for every 1 [Binding] on target (max 2)
   PL: [WhenUse] Moc monety +1 za każdy punkt efektu [Binding] celu (maks. 2)
300. [Umiejętność wroga [128903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [128903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [128903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [128904] (ulepszenie 1) — nazwa] 연속 찌르기
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128904].levelList[level=1].name
   limit: do 40 znaków
   EN: Multiple Jabs
   PL: Szybkie dźgnięcia
304. [Umiejętność wroga [128904] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당, 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128904].levelList[level=1].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [128904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [128904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [NervousImpairment]만큼 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict Gloom damage equal to [NervousImpairment] on target
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe wartości [NervousImpairment] celu
307. [Umiejętność wroga [129101] (ulepszenie 1) — nazwa] 하나된 의지
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].name
   limit: do 40 znaków
   EN: United Will
   PL: Zjednoczona wola
308. [Umiejętność wroga [129101] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[StartBattle] 속도가 가장 느린 아군 심해신도에게 다음 턴에 [Agility] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [Agility]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [Agility] = 신속 / Haste
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[StartBattle] Apply 2 [Agility] next turn to the allied Cultist of the Deep with the slowest Speed
   PL: Moc monety +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[StartBattle] Nakłada na następną turę na najwolniejszego sojuszniczego wyznawcę Głębin: [Agility] 2
309. [Umiejętność wroga [129101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [129101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict 1 [NervousImpairment]
   PL: [OnSucceedAttack] Nakłada: [NervousImpairment] 1
311. [Umiejętność wroga [129101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [129102] (ulepszenie 1) — nazwa] 퍼지는 환희
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129102].levelList[level=1].name
   limit: do 40 znaków
   EN: Propagating Bliss
   PL: Szerząca się błogość
313. [Umiejętność wroga [129102] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[StartBattle] 속도가 가장 빠른 아군 심해신도에게 [Enhancement] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129102].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [Enhancement]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[StartBattle] Apply 2 [Enhancement] next turn to the allied Cultist of the Deep with the fastest Speed
   PL: Moc monety +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[StartBattle] Nakłada na najszybszego sojuszniczego wyznawcę Głębin: [Enhancement] 2
314. [Umiejętność wroga [129102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [129102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict 2 [NervousImpairment]
   PL: [OnSucceedAttack] Nakłada: [NervousImpairment] 2
316. [Umiejętność wroga [129103] (ulepszenie 1) — nazwa] 해방의 의식
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].name
   limit: do 40 znaków
   EN: Rite of Liberation
   PL: Obrzęd wyzwolenia
317. [Umiejętność wroga [129103] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[WhenUse] 대상에게 [Binding]이 있으면, 최종 위력 +2\n[WinDuel] [Sinking] 6 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse], [Binding], [WinDuel]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Coin Power +1 for every 6 [Sinking] on target (max 2)\n[WhenUse] If target has [Binding], Final Power +2\n[WinDuel] Inflict 6 [Sinking]
   PL: Moc monety +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[WhenUse] Jeśli cel ma efekt [Binding]: moc końcowa +2\n[WinDuel] Nakłada: [Sinking] 6
318. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
320. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
321. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 3 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict 3 [NervousImpairment]
   PL: [OnSucceedAttack] Nakłada: [NervousImpairment] 3
323. [Umiejętność wroga [129103] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129103].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [NervousImpairment]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [NervousImpairment] 2
324. [Umiejętność wroga [129104] (ulepszenie 1) — nazwa] 환경 적응
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129104].levelList[level=1].name
   limit: do 40 znaków
   EN: Environmental Adaptation
   PL: Przystosowanie do środowiska
325. [Umiejętność wroga [129104] (ulepszenie 1) — opis] 대상의 [Sinking] 6 당 최종 위력 +1 (최대 2)\n[StartBattle] 보호막 50 얻음\n[EndBattle] 자신에게 보호막이 남아있으면, 다음 턴에 [Enhancement] 2 얻음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129104].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [EndBattle], [Enhancement]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Final Power +1 for every 6 [Sinking] on target (max 2)\n[StartBattle] Gain 50 Shield\n[EndBattle] If this unit has remaining Shield, gain 2 [Enhancement] next turn
   PL: Moc końcowa +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)\n[StartBattle] Zyskuje 50 pkt Tarczy\n[EndBattle] Jeśli ma jeszcze Tarczę, zyskuje na następną turę: [Enhancement] 2
326. [Umiejętność wroga [129105] (ulepszenie 1) — nazwa] 육지의 동포를 위하여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].name
   limit: do 40 znaków
   EN: For the Landbound Kins
   PL: Dla współbraci na lądzie
327. [Umiejętność wroga [129105] (ulepszenie 1) — opis] [WhenUse] 현재 맵에 [NetherseaBrandUnit]이 활성화되어있으면, 최종 위력 +3\n- [NetherseaBrandUnit] 단계 1 당 추가로 최종 위력 +1\n\n[WhenUse] 메인 대상의 [Sinking] 6 당 코인 위력 +1 (최대 2)\n[NetherseaBrandUnit]이 2단계 이상이면. 이 스킬에서 부여하는 [NervousImpairment] +1
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [NetherseaBrandUnit], [Sinking], [NervousImpairment]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [Sinking] = 침잠 / Sinking; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [WhenUse] If [NetherseaBrandUnit] is activated here, Final Power +3\n- Gain additional 1 Final Power for every 1 Stage of [NetherseaBrandUnit]\n\n[WhenUse] Coin Power +1 for every 6 [Sinking] on the main target (max 2)\nAt Stage 2 or higher [NetherseaBrandUnit], inflict +1 more [NervousImpairment] with this Skill
   PL: [WhenUse] Jeśli na mapie aktywny jest efekt [NetherseaBrandUnit]: moc końcowa +3\n- Za każde stadium efektu [NetherseaBrandUnit] dodatkowo moc końcowa +1\n\n[WhenUse] Moc monety +1 za każde 6 punktów efektu [Sinking] głównego celu (maks. 2)\nJeśli [NetherseaBrandUnit] jest co najmniej w 2. stadium, nakładane przez tę umiejętność [NervousImpairment] +1
328. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [SeaTerrorCell] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [SeaTerrorCell] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Umiejętność wroga [129105] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [SeaTerrorCell] 1 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129105].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Umiejętność wroga [129701] (ulepszenie 1) — nazwa] 조급한 자아의 샛길
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129701].levelList[level=1].name
   limit: do 40 znaków
   EN: The Impatient Ego's Byway
   PL: Boczna ścieżka niecierpliwego ego
338. [Umiejętność wroga [129701] (ulepszenie 1) — opis] [CantDuel]\n이 스킬로 대상에게 피해를 입히지 않음\n[EndSkill] [AbyssalVitality] 100 얻음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129701].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [EndSkill], [AbyssalVitality]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality
   EN: [CantDuel]\nThis Skill does not deal damage against targets\n[EndSkill] Gain 100 [AbyssalVitality]
   PL: [CantDuel]\nTa umiejętność nie zadaje celowi obrażeń\n[EndSkill] Zyskuje: [AbyssalVitality] 100
339. [Umiejętność wroga [129702] (ulepszenie 1) — nazwa] 안식의 메아리
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129702].levelList[level=1].name
   limit: do 40 znaków
   EN: Echoes of Respite
   PL: Echa wytchnienia
340. [Umiejętność wroga [129702] (ulepszenie 1) — opis] [CantIdentify]\n아군을 우선으로 지정하며, 그 중 현재 체력이 가장 낮은 아군을 메인 타겟으로 지정\n대상이 아군이면 피해량이 0으로 고정\n대상의 [Sinking] 3당 합 위력 +1 (최대 4)\n[StartBattle] 대상이 아군이면, 대상의 최대 체력 20%만큼 체력 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129702].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Sinking], [StartBattle]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [CantIdentify]\nPrioritizes allies; among them, prioritize allies with the least current HP\nWhen targeting allies, deal 0 damage\nClash Power +1 for every 3 [Sinking] on target (max 4)\n[StartBattle] When targeting allies, heal (20% of target's max HP) HP
   PL: [CantIdentify]\nNajpierw bierze na cel sojuszników, a jako główny cel sojusznika z najniższym obecnym HP\nWobec sojusznika obrażenia wynoszą 0\nSiła starcia +1 za każde 3 punkty efektu [Sinking] celu (maks. 4)\n[StartBattle] Jeśli cel to sojusznik, odzyskuje on HP równe 20% maks. HP
341. [Umiejętność wroga [129702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면, 대상 소환 시 소모한 [AbyssalVitality] 4당, 이번 턴과 다음 턴에 [DefenseUp] 1 부여 (최대 5)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AbyssalVitality], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] When targeting an ally, apply 1 [DefenseUp] this turn and next turn for every 4 [AbyssalVitality] consumed to summon the target (max 5)
   PL: [OnSucceedAttack] Jeśli cel to sojusznik: za każde 4 pkt efektu [AbyssalVitality] zużyte na jego przywołanie nakłada w tej i następnej turze: [DefenseUp] 1 (maks. 5)
342. [Umiejętność wroga [129702] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 3, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] When targeting an enemy, inflict 3 [Sinking] and 2 [NervousImpairment]
   PL: [OnSucceedAttack] Jeśli cel to wróg, nakłada: [Sinking] 3, [NervousImpairment] 2
343. [Umiejętność wroga [129703] (ulepszenie 1) — nazwa] 상승의 메아리
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129703].levelList[level=1].name
   limit: do 40 znaków
   EN: Echoes of Ascending
   PL: Echa wznoszenia
344. [Umiejętność wroga [129703] (ulepszenie 1) — opis] [CantIdentify]\n현재 체력이 가장 높은 아군을 우선으로 지정\n대상이 아군이면 피해량이 0으로 고정\n대상의 [Sinking] 3당 합 위력 +1 (최대 4)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129703].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Sinking]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Sinking] = 침잠 / Sinking
   EN: [CantIdentify]\nPrioritize allies with the most current HP\nWhen targeting an ally, deal 0 damage\nClash Power +1 for every 3 [Sinking] on target (max 4)
   PL: [CantIdentify]\nNajpierw bierze na cel sojusznika z najwyższym obecnym HP\nWobec sojusznika obrażenia wynoszą 0\nSiła starcia +1 za każde 3 punkty efektu [Sinking] celu (maks. 4)
345. [Umiejętność wroga [129703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면, 대상 소환 시 소모한 [AbyssalVitality] 4당, 이번 턴과 다음 턴에 [AttackUp] 1 부여 (최대 5)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AbyssalVitality], [AttackUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [OnSucceedAttack] When targeting an ally, apply 1 [AttackUp] this turn and next turn for every 4 [AbyssalVitality] consumed to summon the target (max 5)
   PL: [OnSucceedAttack] Jeśli cel to sojusznik: za każde 4 pkt efektu [AbyssalVitality] zużyte na jego przywołanie nakłada w tej i następnej turze: [AttackUp] 1 (maks. 5)
346. [Umiejętność wroga [129703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 3, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Umiejętność wroga [129704] (ulepszenie 1) — nazwa] 순환하는 생태계
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129704].levelList[level=1].name
   limit: do 40 znaków
   EN: Cyclical Ecosystem
   PL: Ekosystem w obiegu
348. [Umiejętność wroga [129704] (ulepszenie 1) — opis] [CanDuelGuard]\n[EndBattle] 생존한 아군 수만큼 [AbyssalVitality]을 소모하는 대신, 모든 아군에게 대상이 생존한 턴 수만큼 다음 턴에 [AttackDmgUp] 부여 (최대 3)\n- [DefeatDuel] 다음 턴에 [AttackDmgUp]를 부여하지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129704].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [EndBattle], [AbyssalVitality], [AttackDmgUp], [DefeatDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [EndBattle] = [턴 종료 시] / [Turn End]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [AttackDmgUp] = 피해량 증가 / Damage Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CanDuelGuard]\n[EndBattle] Consume [AbyssalVitality] for every surviving ally; however, apply (# of turns target survived) [AttackDmgUp] next turn to all allies (max 3)\n- [DefeatDuel] Does not apply [AttackDmgUp] next turn
   PL: [CanDuelGuard]\n[EndBattle] Zużywa [AbyssalVitality] o wartości równej liczbie żywych sojuszników i daje wszystkim sojusznikom na następną turę [AttackDmgUp] równy liczbie przeżytych tur celu (maks. 3)\n- [DefeatDuel] Nie nakłada w następnej turze efektu [AttackDmgUp]
349. [Umiejętność wroga [129704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [129705] (ulepszenie 1) — nazwa] 짙푸른 온정으로.
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].name
   limit: do 40 znaków
   EN: With Deep Blue Charity.
   PL: Z głęboko błękitną życzliwością.
351. [Umiejętność wroga [129705] (ulepszenie 1) — opis] [CantIdentify]\n메인 타겟 대상의 [NervousImpairment] 3당 기본 위력 +1 (최대 9)\n대상이 아군이면 피해량이 0으로 고정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[DefeatDuel]\n- [ResultReduction] 3, [Paralysis] 3 얻음\n- 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬로 부여하는 [NervousImpairment] 부여량이 절반으로 감소하고 [Sinking], [Sinking] 횟수를 부여하지 않음\n- 이 스킬로 얻는 [AbyssalVitality]이 절반으로 감소\n[EndSkill] [AbyssalVitality] 100 얻음\n[EndBattle] 다음 턴 시작 시 아군 전장에 [NetherseaBrandUnit] 생성
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [NervousImpairment], [DefeatDuel], [ResultReduction], [Paralysis], [Sinking], [AbyssalVitality], [EndSkill], [EndBattle], [NetherseaBrandUnit]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [NervousImpairment] = 신경 손상 / Nervous Impairment; [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [CantIdentify]\nBase Power +1 for every 3 [NervousImpairment] on the main target (max 9)\nWhen targeting allies, deal 0 damage\nCan Clash with this Skill regardless of Speed\n\n[DefeatDuel]\n- Gain 3 [ResultReduction] and 3 [Paralysis]\n- Deal -80% damage, and damage dealt by this Skill cannot Stagger the target\n- Halve the amount of [NervousImpairment] inflicted by this Skill, and does not inflict [Sinking] or [Sinking] Count\n- Halve the amount of [AbyssalVitality] gained from this Skill\n[EndSkill] Gain 100 [AbyssalVitality]\n[EndBattle] At the start of the next turn, generate [NetherseaBrandUnit] in the ally territory
   PL: [CantIdentify]\nMoc bazowa +1 za każde 3 punkty efektu [NervousImpairment] głównego celu (maks. 9)\nWobec sojusznika obrażenia wynoszą 0\nMożna podjąć z tą umiejętnością starcie bez względu na szybkość\n[DefeatDuel]\n- Zyskuje: [ResultReduction] 3, [Paralysis] 3\n- Obrażenia -80%; obrażenia tej umiejętności nie przełamują celu\n- Nakładane przez tę umiejętność [NervousImpairment] zmniejsza się o połowę; nie nakłada efektu [Sinking] ani jego licznika\n- Zyskiwana przez tę umiejętność [AbyssalVitality] zmniejsza się o połowę\n[EndSkill] Zyskuje: [AbyssalVitality] 100\n[EndBattle] Na początku następnej tury tworzy po stronie sojuszników: [NetherseaBrandUnit]
352. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] When targeting an ally, heal 10% of their max HP
   PL: [OnSucceedAttack] Jeśli cel to sojusznik, odzyskuje on 10% maks. HP
354. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] When targeting an enemy, inflict 2 [NervousImpairment]
   PL: [OnSucceedAttack] Jeśli cel to wróg, nakłada: [NervousImpairment] 2
355. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 354 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [129705] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 4, [Sinking] 횟수 4, [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] When targeting an enemy, inflict 4 [Sinking], +4 [Sinking] Count, and 4 [NervousImpairment]
   PL: [OnSucceedAttack] Jeśli cel to wróg, nakłada: [Sinking] 4, [Sinking] (licznik +4), [NervousImpairment] 4
361. [Umiejętność wroga [129706] (ulepszenie 1) — nazwa] 파도의 궤적
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].name
   limit: do 40 znaków
   EN: Tidal Arc
   PL: Łuk przypływu
362. [Umiejętność wroga [129706] (ulepszenie 1) — opis] [WhenUse] [AbyssalVitality]이 50 이상이면, 수치를 5 소모하여 이 스킬에서 부여하는 신경 손상 부여값 +2\n[WhenUse] 대상의 [NervousImpairment] 5당, [AbyssalVitality]을 1 소모하여 합 위력 +1 (최대 5)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AbyssalVitality], [NervousImpairment]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [WhenUse] At 50+ [AbyssalVitality], consume 5 [AbyssalVitality] to inflict +2 more [NervousImpairment] with this Skill's effects\n[WhenUse] For every 5 [NervousImpairment] on target, consume 1 [AbyssalVitality] to gain Clash Power +1 (max 5)
   PL: [WhenUse] Jeśli [AbyssalVitality] wynosi co najmniej 50: zużywa 5, a nakładane przez tę umiejętność Uszkodzenie nerwów +2\n[WhenUse] Za każde 5 punktów efektu [NervousImpairment] celu zużywa [AbyssalVitality] o wartości 1: siła starcia +1 (maks. 5)
363. [Umiejętność wroga [129706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [129706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [129706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [129706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 4
367. [Umiejętność wroga [129706] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129706].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict 4 [NervousImpairment]
   PL: [OnSucceedAttack] Nakłada: [NervousImpairment] 4
368. [Umiejętność wroga [129707] (ulepszenie 1) — nazwa] 거센 난류
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].name
   limit: do 40 znaków
   EN: Fierce Currents
   PL: Gwałtowne prądy
369. [Umiejętność wroga [129707] (ulepszenie 1) — opis] [WhenUse] [AbyssalVitality]이 50 이상이면, 수치를 4 소모하여 코인 위력 +1\n[WhenUse] 대상의 [NervousImpairment] 10당, [AbyssalVitality]을 3 소모하여 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AbyssalVitality], [NervousImpairment]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [WhenUse] At 50+ [AbyssalVitality], consume 4 [AbyssalVitality] to gain Coin Power +1\n[WhenUse] For every 10 [NervousImpairment] on target, consume 3 [AbyssalVitality] to gain Coin Power +1 (max 2)
   PL: [WhenUse] Jeśli [AbyssalVitality] wynosi co najmniej 50: zużywa 4, moc monety +1\n[WhenUse] Za każde 10 punktów efektu [NervousImpairment] celu zużywa [AbyssalVitality] o wartości 3: moc monety +1 (maks. 2)
370. [Umiejętność wroga [129707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [129707] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność wroga [129707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [129707] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
374. [Umiejętność wroga [129707] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129707].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Umiejętność wroga [129708] (ulepszenie 1) — nazwa] 일렁이는 파도
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129708].levelList[level=1].name
   limit: do 40 znaków
   EN: Undulating Waves
   PL: Kołyszące się fale
376. [Umiejętność wroga [129708] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [NervousImpairment] 3당 코인 위력 +1 (최대 9)\n[EndBattle] [AbyssalVitality]을 최대 10만큼 소모하는 대신, 소모한 수치의 절반 만큼 다음 턴에 [AttackUp] 얻음 (최대 5, 소수점 올림)\n- [DefeatDuel] 다음 턴에 [AttackUp]를 얻지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129708].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [NervousImpairment], [EndBattle], [AbyssalVitality], [AttackUp], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [NervousImpairment] = 신경 손상 / Nervous Impairment; [EndBattle] = [턴 종료 시] / [Turn End]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 3 [NervousImpairment] on the main target (max 9)\n[EndBattle] Consume up to 10 [AbyssalVitality] and gain half of consumed Stack as [AttackUp] next turn (max 5, rounded up)\n- [DefeatDuel] Does not gain [AttackUp] next turn
   PL: [WhenUse] Moc monety +1 za każde 3 punkty efektu [NervousImpairment] głównego celu (maks. 9)\n[EndBattle] Zużywa maks. 10 [AbyssalVitality] i zyskuje na następną turę [AttackUp] równy połowie zużytej wartości (maks. 5, zaokr. w górę)\n- [DefeatDuel] Nie zyskuje w następnej turze efektu [AttackUp]
377. [Umiejętność wroga [129708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [129708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3, [Sinking] 횟수 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking] and +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +2)
379. [Umiejętność wroga [129708] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 6 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129708].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NervousImpairment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [OnSucceedAttack] Inflict 6 [NervousImpairment]
   PL: [OnSucceedAttack] Nakłada: [NervousImpairment] 6
380. [Umiejętność wroga [129709] (ulepszenie 1) — nazwa] 저들이 믿는 선의가 가치를 잃기 전에.
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].name
   limit: do 80 znaków
   EN: Before the compassion they believe in loses its worth.
   PL: Zanim dobroć, w którą wierzą, straci wartość.
381. [Umiejętność wroga [129709] (ulepszenie 1) — opis] [NervousImpairment]이 제일 높은 대상을 우선으로 지정\n메인 타겟 대상의 [NervousImpairment] 3당 기본 위력 +1 (최대 9)\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[DefeatDuel] \n- [ResultReduction] 3, [Paralysis] 3 얻음\n- 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬로 부여하는 [NervousImpairment] 부여량이 절반으로 감소하고 [Sinking], [Sinking] 횟수를 부여하지 않음\n- 이 스킬로 얻는 [AbyssalVitality], 보호막이 절반으로 감소\n[EndSkill]\n- [AbyssalVitality] 100 얻음\n- 최대 체력의 20%만큼 보호막 얻음\n- 이번 턴 종료\n[EndBattle] 다음 턴 시작 시 전장 전체에 [NetherseaBrandUnit] 생성
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n, [NervousImpairment], [DefeatDuel], [ResultReduction], [Paralysis], [Sinking], [AbyssalVitality], [EndSkill], [EndBattle], [NetherseaBrandUnit]
   znaczenie tagów: [NervousImpairment] = 신경 손상 / Nervous Impairment; [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [EndSkill] = [공격 종료시] / [Attack End]; [EndBattle] = [턴 종료 시] / [Turn End] …
   EN: Prioritizes targets with the most [NervousImpairment]\nBase Power +1 for every 3 [NervousImpairment] on the main target (max 9)\nCan Clash with this Skill regardless of Speed\n\n[DefeatDuel]\n- Gain 3 [ResultReduction] and 3 [Paralysis]\n- Deal -80% damage, and damage dealt by this Skill cannot Stagger the target\n- Halve the amount of [NervousImpairment] inflicted by this Skill, and does not inflict [Sinking] or [Sinking] Count\n- Halve the amount of [AbyssalVitality] and Shield gained from this Skill\n[EndSkill]\n- Gain 100 [AbyssalVitality]\n- Gain Shield equal to 20% of this unit's max HP\n- Ends this turn\n[EndBattle] At the start of the next turn, generate [NetherseaBrandUnit] in the ally territory
   PL: Najpierw bierze na cel jednostkę z najwyższym efektem [NervousImpairment]\nMoc bazowa +1 za każde 3 punkty efektu [NervousImpairment] głównego celu (maks. 9)\nMożna podjąć z tą umiejętnością starcie bez względu na szybkość\n[DefeatDuel] \n- Zyskuje: [ResultReduction] 3, [Paralysis] 3\n- Obrażenia -80%; obrażenia tej umiejętności nie przełamują celu\n- Nakładane przez tę umiejętność [NervousImpairment] zmniejsza się o połowę; nie nakłada efektu [Sinking] ani jego licznika\n- Zyskiwana przez tę umiejętność [AbyssalVitality] i Tarcza zmniejszają się o połowę\n[EndSkill]\n- Zyskuje: [AbyssalVitality] 100\n- Zyskuje Tarczę równą 20% maks. HP\n- Kończy tę turę\n[EndBattle] Na początku następnej tury tworzy na całym polu walki: [NetherseaBrandUnit]
382. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 4 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +4 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +4)
387. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 4, [Sinking] 횟수 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Sinking] and +4 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 4, [Sinking] (licznik +4)
390. [Umiejętność wroga [129709] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 6 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 379 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Umiejętność wroga [130301] (ulepszenie 1) — nazwa] 조급한 자아의 샛길
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130301].levelList[level=1].name
   (powtórzenie elementu 337 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Umiejętność wroga [130301] (ulepszenie 1) — opis] [CantDuel]\n이 스킬로 대상에게 피해를 입히지 않음\n[EndSkill] [AbyssalVitality] 100 얻음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130301].levelList[level=1].desc
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Umiejętność wroga [130302] (ulepszenie 1) — nazwa] 안식의 메아리
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130302].levelList[level=1].name
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Umiejętność wroga [130302] (ulepszenie 1) — opis] [CantIdentify]\n아군을 우선으로 지정하며, 그 중 현재 체력이 가장 낮은 아군을 메인 타겟으로 지정\n대상이 아군이면 피해량이 0으로 고정\n대상의 [Sinking] 3당 합 위력 +1 (최대 4)\n[StartBattle] 대상이 아군이면, 대상의 최대 체력 20%만큼 체력 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130302].levelList[level=1].desc
   (powtórzenie elementu 340 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [130302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면, 대상 소환 시 소모한 [AbyssalVitality] 4당, 이번 턴과 다음 턴에 [DefenseUp] 1 부여 (최대 5)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 341 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Umiejętność wroga [130302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 3, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Umiejętność wroga [130303] (ulepszenie 1) — nazwa] 상승의 메아리
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130303].levelList[level=1].name
   (powtórzenie elementu 343 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Umiejętność wroga [130303] (ulepszenie 1) — opis] [CantIdentify]\n현재 체력이 가장 높은 아군을 우선으로 지정\n대상이 아군이면 피해량이 0으로 고정\n대상의 [Sinking] 3당 합 위력 +1 (최대 4)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130303].levelList[level=1].desc
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Umiejętność wroga [130303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 아군이면, 대상 소환 시 소모한 [AbyssalVitality] 4당, 이번 턴과 다음 턴에 [AttackUp] 1 부여 (최대 5)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność wroga [130303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 3, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
401. [Umiejętność wroga [130304] (ulepszenie 1) — nazwa] 순환하는 생태계
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130304].levelList[level=1].name
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność wroga [130304] (ulepszenie 1) — opis] [CanDuelGuard]\n[EndBattle] 생존한 아군 수만큼 [AbyssalVitality]을 소모하는 대신, 모든 아군에게 대상이 생존한 턴 수만큼 다음 턴에 [AttackDmgUp] 부여 (최대 3)\n- [DefeatDuel] 다음 턴에 [AttackDmgUp]를 부여하지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130304].levelList[level=1].desc
   (powtórzenie elementu 348 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Umiejętność wroga [130304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Umiejętność wroga [130305] (ulepszenie 1) — nazwa] 짙푸른 온정으로.
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].name
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [Umiejętność wroga [130305] (ulepszenie 1) — opis] [CantIdentify]\n메인 타겟 대상의 [NervousImpairment] 3당 기본 위력 +1 (최대 9)\n대상이 아군이면 피해량이 0으로 고정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[DefeatDuel]\n- [ResultReduction] 3, [Paralysis] 3 얻음\n- 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬로 부여하는 [NervousImpairment] 부여량이 절반으로 감소하고 [Sinking], [Sinking] 횟수를 부여하지 않음\n- 이 스킬로 얻는 [AbyssalVitality]이 절반으로 감소\n[EndSkill] [AbyssalVitality] 100 얻음\n[EndBattle] 다음 턴 시작 시 아군 전장에 [NetherseaBrandUnit] 생성
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].desc
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 354 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 354 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상이 아군이면, 대상의 최대 체력 10% 회복
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność wroga [130305] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상이 적이면, [Sinking] 4, [Sinking] 횟수 4, [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130305].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność wroga [130306] (ulepszenie 1) — nazwa] 파도의 궤적
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].name
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Umiejętność wroga [130306] (ulepszenie 1) — opis] [WhenUse] [AbyssalVitality]이 50 이상이면, 수치를 5 소모하여 이 스킬에서 부여하는 신경 손상 부여값 +2\n[WhenUse] 대상의 [NervousImpairment] 10당, [AbyssalVitality]을 1 소모하여 합 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [AbyssalVitality], [NervousImpairment]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: [WhenUse] At 50+ [AbyssalVitality], consume 5 [AbyssalVitality] to inflict +2 more [NervousImpairment] with this Skill's effects\n[WhenUse] For every 10 [NervousImpairment] on target, consume 1 [AbyssalVitality] to gain Clash Power +1 (max 2)
   PL: [WhenUse] Jeśli [AbyssalVitality] wynosi co najmniej 50: zużywa 5, a nakładane przez tę umiejętność Uszkodzenie nerwów +2\n[WhenUse] Za każde 10 punktów efektu [NervousImpairment] celu zużywa [AbyssalVitality] o wartości 1: siła starcia +1 (maks. 2)
417. [Umiejętność wroga [130306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Umiejętność wroga [130306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
419. [Umiejętność wroga [130306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
420. [Umiejętność wroga [130306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [130307] (ulepszenie 1) — nazwa] 거센 난류
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].name
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność wroga [130307] (ulepszenie 1) — opis] [WhenUse] [AbyssalVitality]이 50 이상이면, 수치를 4 소모하여 코인 위력 +1\n[WhenUse] 대상의 [NervousImpairment] 10당, [AbyssalVitality]을 3 소모하여 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Umiejętność wroga [130307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność wroga [130307] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Umiejętność wroga [130307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Umiejętność wroga [130307] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [Umiejętność wroga [130307] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130307].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [130308] (ulepszenie 1) — nazwa] 일렁이는 파도
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130308].levelList[level=1].name
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
429. [Umiejętność wroga [130308] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [NervousImpairment] 5당 코인 위력 +1 (최대 5)\n[EndBattle] [AbyssalVitality]을 최대 10만큼 소모하는 대신, 소모한 수치의 절반 만큼 다음 턴에 [AttackUp] 얻음 (최대 5, 소수점 올림)\n- [DefeatDuel] 다음 턴에 [AttackUp]를 얻지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130308].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [NervousImpairment], [EndBattle], [AbyssalVitality], [AttackUp], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [NervousImpairment] = 신경 손상 / Nervous Impairment; [EndBattle] = [턴 종료 시] / [Turn End]; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 5 [NervousImpairment] on the main target (max 5)\n[EndBattle] Consume up to 10 [AbyssalVitality] and gain half of consumed Stack as [AttackUp] next turn (max 5, rounded up)\n- [DefeatDuel] Does not gain [AttackUp] next turn
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [NervousImpairment] głównego celu (maks. 5)\n[EndBattle] Zużywa maks. 10 [AbyssalVitality] i zyskuje na następną turę [AttackUp] równy połowie zużytej wartości (maks. 5, zaokr. w górę)\n- [DefeatDuel] Nie zyskuje w następnej turze efektu [AttackUp]
430. [Umiejętność wroga [130308] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130308].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność wroga [130308] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3, [Sinking] 횟수 2 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130308].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 378 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Umiejętność wroga [130308] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=130308].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [pilgrimage] Umiejętności wrogów / Anomalii — Skills_Enemy-pilgrimage
- grupa rozdziału/trybu: `pilgrimage` · plik: `Skills_Enemy-pilgrimage.json`

433. [Umiejętność wroga [9102701] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102701].levelList[level=1].name
   limit: do 40 znaków
   EN: Bite
   PL: Rozszarpanie zębami
434. [Umiejętność wroga [9102701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
435. [Umiejętność wroga [9102701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność wroga [9102702] (ulepszenie 1) — nazwa] 강습
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102702].levelList[level=1].name
   limit: do 40 znaków
   EN: Assault
   PL: Natarcie
437. [Umiejętność wroga [9102702] (ulepszenie 1) — opis] 대상의 [Sinking]이 6 이상이면, 합 위력 +1
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: If target has 6+ [Sinking], Clash Power +1
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: siła starcia +1
438. [Umiejętność wroga [9102702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2 (licznik +2)
439. [Umiejętność wroga [9102801] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102801].levelList[level=1].name
   limit: do 40 znaków
   EN: Slam Down
   PL: Grzmotnięcie
440. [Umiejętność wroga [9102801] (ulepszenie 1) — opis] 대상의 [Sinking]이 6 이상이면, 합 위력 +1\n[StartBattle] 체력이 33% 이하면, 이 스킬의 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102801].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [SuperCoin]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: If target has 6+ [Sinking], Clash Power +1\n[StartBattle] At 33%- HP, convert all Coins on this Skill to [SuperCoin]s
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: siła starcia +1\n[StartBattle] Przy HP 33% lub mniej monety tej umiejętności zmieniają się w [SuperCoin]
441. [Umiejętność wroga [9102801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność wroga [9102801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [9102802] (ulepszenie 1) — nazwa] 찢어 발기기
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].name
   limit: do 40 znaków
   EN: Ripping Mutilation
   PL: Rozszarpanie
444. [Umiejętność wroga [9102802] (ulepszenie 1) — opis] 대상의 [Sinking]이 6 이상이면, 합 위력 +1\n[StartBattle] 체력이 33% 이하면, 이 스킬의 마지막 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [SuperCoin]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: If target has 6+ [Sinking], Clash Power +1\n[StartBattle] At 33%- HP, convert the final Coin on this Skill to [SuperCoin]
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: siła starcia +1\n[StartBattle] Przy HP 33% lub mniej ostatnia moneta zmienia się w [SuperCoin]
445. [Umiejętność wroga [9102802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [9102802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [9102802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2
448. [Umiejętność wroga [9102802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [Umiejętność wroga [9102901] (ulepszenie 1) — nazwa] 생명 절삭
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].name
   limit: do 40 znaków
   EN: Incision of Life
   PL: Nacięcie życia
450. [Umiejętność wroga [9102901] (ulepszenie 1) — opis] 대상의 [Sinking] 6당, 최종 위력 +1 (최대 3)\n[StartBattle] 체력이 50% 이하면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [StartBattle], [SuperCoin]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Final Power +1 for every 6 [Sinking] on target (max 3)\n[StartBattle] At 50%- HP, convert all Coins on this Skill to [SuperCoin]s
   PL: Moc końcowa +1 za każde 6 punktów efektu [Sinking] celu (maks. 3)\n[StartBattle] Przy HP 50% lub mniej wszystkie monety zmieniają się w [SuperCoin]
451. [Umiejętność wroga [9102901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 447 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Umiejętność wroga [9102901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
453. [Umiejętność wroga [9102901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Umiejętność wroga [9102901] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [9102901] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102901].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [9102902] (ulepszenie 1) — nazwa] 광란
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].name
   limit: do 40 znaków
   EN: Frenzy
   PL: Szał
457. [Umiejętność wroga [9102902] (ulepszenie 1) — opis] 대상의 [Sinking] 6당, 최종 위력 +1 (최대 3)\n[StartBattle] 체력이 50% 이하면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].desc
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 447 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 6 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 6 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 6
464. [Umiejętność wroga [9102902] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102902].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Umiejętność wroga [9102903] (ulepszenie 1) — nazwa] 영양분 수확
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102903].levelList[level=1].name
   limit: do 40 znaków
   EN: Reap Nutrients
   PL: Zbiór pożywienia
466. [Umiejętność wroga [9102903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [9102903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9102903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Umiejętność wroga [9103001] (ulepszenie 1) — nazwa] 베어물기
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].name
   limit: do 40 znaków
   EN: Lacerating Bite
   PL: Rozdzierające ugryzienie
469. [Umiejętność wroga [9103001] (ulepszenie 1) — opis] 대상의 [Sinking] 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Final Power +1 for every 6 [Sinking] on target (max 2)
   PL: Moc końcowa +1 za każde 6 punktów efektu [Sinking] celu (maks. 2)
470. [Umiejętność wroga [9103001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [9103001] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [9103001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [9103001] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
474. [Umiejętność wroga [9103001] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103001].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [9103002] (ulepszenie 1) — nazwa] 연속 포식
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].name
   limit: do 40 znaków
   EN: Persistent Devouring
   PL: Nieustanne pożeranie
476. [Umiejętność wroga [9103002] (ulepszenie 1) — opis] 대상의 [Sinking] 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].desc
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [9103002] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [NervousImpairment] 3 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103002].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [9103101] (ulepszenie 1) — nazwa] 생명 관통
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].name
   limit: do 40 znaków
   EN: Puncturing of Life
   PL: Przebicie życia
485. [Umiejętność wroga [9103101] (ulepszenie 1) — opis] 메인 타겟 대상의 [Sinking] 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Final Power +1 for every 6 [Sinking] on the main target (max 2)
   PL: Moc końcowa +1 za każde 6 punktów efektu [Sinking] głównego celu (maks. 2)
486. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 447 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 1 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking] and +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3, [Sinking] (licznik +2)
491. [Umiejętność wroga [9103101] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103101].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność wroga [9103102] (ulepszenie 1) — nazwa] 분출
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].name
   limit: do 40 znaków
   EN: Discharge
   PL: Wytrysk
493. [Umiejętność wroga [9103102] (ulepszenie 1) — opis] 메인 타겟 대상의 [Sinking] 6당, 최종 위력 +1 (최대 2)
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 2 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 281 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 3 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking] and +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +3)
499. [Umiejętność wroga [9103102] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [NervousImpairment] 4 부여
   źródło: Skills_Enemy-pilgrimage.json :: dataList[id=9103102].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [pilgrimage] Pasywka wroga: Passives_Abnormality-pilgrimage
- plik gry: `Passives_Abnormality-pilgrimage.json`

500. [[pilgrimage] Pasywka wroga [128801] — nazwa] 고투
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128801].name
   limit: do 40 znaków
   EN: Struggle
   PL: Zmaganie
501. [[pilgrimage] Pasywka wroga [128801] — opis] 전투 시작 시 [Protection] 8 얻음\n- 전투 시작 시 사기 저하 상태인 경우, 얻는 [Protection] 수치가 절반으로 감소\n- 전투 시작 시 흐트러짐 혹은 패닉 상태인 경우, [Protection]를 얻지 않음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128801].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Combat Start: gain 8 [Protection]\n- Combat Start: if this unit has Low Morale, halve the amount of [Protection] gained\n- Combat Start: if this unit is Staggered or Panicked, it does not gain [Protection]
   PL: Na początku walki zyskuje: [Protection] 8\n- Przy niskim morale na początku walki zyskiwany [Protection] o połowę mniejszy\n- W przełamaniu lub panice na początku walki nie zyskuje efektu [Protection]
502. [[pilgrimage] Pasywka wroga [128802] — nazwa] 격랑의 포효
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128802].name
   limit: do 40 znaków
   EN: Roar of the Rogue Waves
   PL: Ryk wzburzonych fal
503. [[pilgrimage] Pasywka wroga [128802] — opis] 피격 시 대상에게 [ColdAirDOQ] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ColdAirDOQ]
   znaczenie tagów: [ColdAirDOQ] = 냉기 / Cold
   EN: When hit, inflict 1 [ColdAirDOQ] against the attacker (once per Skill)
   PL: Po przyjęciu ciosu nakłada na cel: [ColdAirDOQ] 1 (1 raz na umiejętność)
504. [[pilgrimage] Pasywka wroga [128803] — nazwa] 내려다보는 창생
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128803].name
   limit: do 40 znaków
   EN: Overlook of All-life
   PL: Spojrzenie z góry na wszelkie życie
505. [[pilgrimage] Pasywka wroga [128803] — opis] 패시브 '운명의 총아'가 발동되면 다음 효과 발동\n- 턴 종료 시 다음 턴에 [Binding] 1 얻음\n- 피격 시 대상에게 [ColdAirDOQ] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128803].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [ColdAirDOQ]
   znaczenie tagów: [Binding] = 속박 / Bind; [ColdAirDOQ] = 냉기 / Cold
   EN: When the Passive "Fate's Favored Child" triggers, activate the following:\n- Turn End: gain 1 [Binding] next turn\n- When hit, inflict 1 [ColdAirDOQ] against the target (once per Skill)
   PL: Gdy aktywuje się pasywka ‘Wybraniec losu’:\n- Na koniec tury zyskuje na następną turę: [Binding] 1\n- Po przyjęciu ciosu nakłada na cel: [ColdAirDOQ] 1 (1 raz na umiejętność)
506. [[pilgrimage] Pasywka wroga [128804] — nazwa] 파도의 대적자
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128804].name
   limit: do 40 znaków
   EN: Adversary of the Tides
   PL: Wróg fal
507. [[pilgrimage] Pasywka wroga [128804] — opis] [FreezingDOQ]을 보유한 적 공격 시 피해량 +175%
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128804].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [FreezingDOQ]
   znaczenie tagów: [FreezingDOQ] = 빙결 / Frozen
   EN: When attacking targets with [FreezingDOQ], deal +175% damage
   PL: Obrażenia zadawane wrogom z efektem [FreezingDOQ] +175%
508. [[pilgrimage] Pasywka wroga [128805] — nazwa] 운명의 총아
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128805].name
   limit: do 40 znaków
   EN: Fate's Favored Child
   PL: Wybraniec losu
509. [[pilgrimage] Pasywka wroga [128805] — opis] 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고 체력과 정신력이 최대치로 회복되며 패턴이 변경됨 (전투 당 1회)
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128805].desc
   limit: do 230 znaków
   EN: When this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit is healed back to 100% HP and SP, and gains a new pattern (once per Encounter)
   PL: Gdy obrażenia sprowadziłyby HP do 0, nie otrzymuje ich, w pełni odzyskuje HP i Poczytalność, a wzorzec się zmienia (1 raz na walkę)
510. [[pilgrimage] Pasywka wroga [128806] — nazwa] 파도를 향한 분노
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128806].name
   limit: do 40 znaków
   EN: Rage Against the Waves
   PL: Gniew na fale
511. [[pilgrimage] Pasywka wroga [128806] — opis] 턴 시작 시 [ColdAirDOQ]를 보유한 적이 1명 당 [AttackUp] 1 얻음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128806].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ColdAirDOQ], [AttackUp]
   znaczenie tagów: [ColdAirDOQ] = 냉기 / Cold; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start: gain 1 [AttackUp] for every enemy with [ColdAirDOQ]
   PL: Na początku tury zyskuje: [AttackUp] 1 za każdego wroga z efektem [ColdAirDOQ]
512. [[pilgrimage] Pasywka wroga [128807] — nazwa] 질주하는 로시난테
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128807].name
   limit: do 40 znaków
   EN: Galloping Rocinante
   PL: Rosynant w galopie
513. [[pilgrimage] Pasywka wroga [128807] — opis] 턴 시작 시 [ColdAirDOQ]를 보유한 적이 6명 이상이라면 [ParryingResultUp] 2 얻음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128807].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ColdAirDOQ], [ParryingResultUp]
   znaczenie tagów: [ColdAirDOQ] = 냉기 / Cold; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn Start: if there are 6+ enemies with [ColdAirDOQ], gain 2 [ParryingResultUp]
   PL: Jeśli na początku tury co najmniej 6 wrogów ma efekt [ColdAirDOQ], zyskuje: [ParryingResultUp] 2
514. [[pilgrimage] Pasywka wroga [128808] — nazwa] 기사의 망념
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128808].name
   limit: do 40 znaków
   EN: The Knight's Delusion
   PL: Urojenie rycerza
515. [[pilgrimage] Pasywka wroga [128808] — opis] 스테이지 시작 시 [WeakenDOQ] 얻음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128808].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WeakenDOQ]
   znaczenie tagów: [WeakenDOQ] = 재난과 시련 / Misery and Calamity
   EN: Encounter Start: gain [WeakenDOQ]
   PL: Na początku etapu zyskuje: [WeakenDOQ]
516. [[pilgrimage] Pasywka wroga [129101] — nazwa] 신경 손상
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129101].name
   limit: do 40 znaków
   EN: Nervous Impairment
   PL: Uszkodzenie Nerwów
517. [[pilgrimage] Pasywka wroga [129101] — opis] 대상의 [NervousImpairment] 1 당, 자신의 스킬 피해량 +1%
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NervousImpairment]
   znaczenie tagów: [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: This unit's Skills deal +1% damage for every 1 [NervousImpairment] on target
   PL: Obrażenia własnych umiejętności +1% za każdy punkt efektu [NervousImpairment] celu
518. [[pilgrimage] Pasywka wroga [129102] — nazwa] 시본
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129102].name
   limit: do 40 znaków
   EN: Seaborn
   PL: Seaborn
519. [[pilgrimage] Pasywka wroga [129102] — opis] 스테이지 시작 시, [SeaTerrorCell] 5 얻음\n[SeaTerrorCell] 버프의 [AttackDown], [DefenseDown]를 얻지 않고 대신 [AttackUp], [DefenseUp]를 얻음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129102].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [SeaTerrorCell], [AttackDown], [DefenseDown], [AttackUp], [DefenseUp]
   znaczenie tagów: [SeaTerrorCell] = 시테러 동화 / Sea Terror Assimilation; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Encounter Start: gain 5 [SeaTerrorCell]\nInstead of [AttackDown] and [DefenseDown] effects of [SeaTerrorCell], gain [AttackUp] and [DefenseUp]
   PL: Na początku etapu zyskuje: [SeaTerrorCell] 5\nZamiast [AttackDown] i [DefenseDown] ze wzmocnienia [SeaTerrorCell] zyskuje: [AttackUp], [DefenseUp]
520. [[pilgrimage] Pasywka wroga [129104] — nazwa] 동포의 부름
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129104].name
   limit: do 40 znaków
   EN: Call of the Bloodkin
   PL: Wezwanie współbraci
521. [[pilgrimage] Pasywka wroga [129104] — opis] 턴 종료 시, 생존한 아군이 2명 이하면 자신의 정신력을 10 소모하여 “해안의 폭주자” 2개체를 전장에 부름\n\n턴 종료시 현재 스테이지에 [NetherseaBrandUnit]이 존재하면, 다음 턴에 모든 시테러 개체에게 [Enhancement] 2 부여\n- [NetherseaBrandUnit] 단계 당 추가로 [AttackUp] 1 부여
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129104].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [NetherseaBrandUnit], [Enhancement], [AttackUp]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn End: if there are 2 or fewer surviving allies, consume 10 SP on self to summon 2 "Shell Sea Runner" units to the battlefield\n\nTurn End: if [NetherseaBrandUnit] exists in this Stage, apply 2 [Enhancement] next turn to all Sea Terror units\n- Apply 1 [AttackUp] as well for every Stage of [NetherseaBrandUnit]
   PL: Jeśli na koniec tury żyje najwyżej 2 sojuszników, zużywa 10 pkt Poczytalności i przywołuje na pole walki 2 jednostki “Szaleniec z Wybrzeża”\n\nJeśli na koniec tury na etapie jest [NetherseaBrandUnit], nakłada na następną turę na wszystkie Sea Terrory: [Enhancement] 2\n- Za każde stadium efektu [NetherseaBrandUnit] dodatkowo: [AttackUp] 1
522. [[pilgrimage] Pasywka wroga [129104] — podsumowanie] [NetherseaBrandUnit]이 존재하면, 다음 턴에 모든 시테러 개체에게 공격 버프 부여
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129104].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: If there is [NetherseaBrandUnit] on the field, apply offensive buff next turn to all Sea Terror units
   PL: Jeśli jest [NetherseaBrandUnit], w następnej turze wzmacnia atak wszystkich Sea Terrorów
523. [[pilgrimage] Pasywka wroga [129701] — nazwa] 주광성 행렬
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129701].name
   limit: do 40 znaków
   EN: Phototaxic Procession
   PL: Fototaktyczny pochód
524. [[pilgrimage] Pasywka wroga [129701] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -90%\n턴 시작 시, [Protection] 10 얻음\n\n턴 종료 시, [AbyssalVitality]을 소모하여 시테러 무리를 불러옴\n- 해안의 폭주자 또는 저해의 활주자가 전장에 셋 미만이면, 다음 턴에 대상의 합이 셋이 될 때까지 무작위로 불러오고 (소환한 수 x 4)만큼 소모\n- 심해의 정초자가 전장에 없으면, 다음 턴에 불러오고 8 소모\n- 심해의 분출자가 전장에 없으면, 다음 턴에 불러오고 12 소모\n- 발해의 수확자가 전장에 없으면, 다음 턴에 불러오고 20 소모
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129701].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [Protection], [AbyssalVitality]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Protection] = 보호 / Protection; [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality
   EN: Take -90% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking]\nTurn Start: gain 10 [Protection]\n\nTurn End: consume [AbyssalVitality] to summon Sea Terror horde\n- If there are fewer than 3 Shell Sea Runners or Deep Sea Sliders on the battlefield, randomly summon either of those units until there are a sum of 3 of them next turn and consume (# of summoned units x 4) [AbyssalVitality]\n- If Nethersea Founder isn't on the battlefield, consume 8 [AbyssalVitality] to summon it next turn\n- If Nethersea Spewer isn't on the battlefield, consume 12 [AbyssalVitality] to summon it next turn\n- If Basin Sea Reaper isn't on the battlefield, consume 20 [AbyssalVitality] to summon it next turn
   PL: Obrażenia od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -90%\nNa początku tury zyskuje: [Protection] 10\n\nNa koniec tury zużywa [AbyssalVitality], by przywołać stado Sea Terrorów\n- Jeśli na polu walki są mniej niż 3 jednostki Szaleńców z Wybrzeża lub Ślizgaczy z Dna Morza, w następnej turze przywołuje losowe, aż będzie ich 3, i zużywa (liczba przywołanych x 4)\n- Jeśli brak Fundatora z Głębin, przywołuje go w następnej turze i zużywa 8\n- Jeśli brak Miotacza z Głębin, przywołuje go w następnej turze i zużywa 12\n- Jeśli brak Żniwiarza z Zatoki, przywołuje go w następnej turze i zużywa 20
525. [[pilgrimage] Pasywka wroga [129701] — podsumowanie] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 감소
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129701].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Take less damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Mniejsze obrażenia od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
526. [[pilgrimage] Pasywka wroga [129702] — nazwa] 책임 자아
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129702].name
   limit: do 40 znaków
   EN: Ego of Responsibility
   PL: Ego odpowiedzialności
527. [[pilgrimage] Pasywka wroga [129702] — opis] 자신이 불러온 시테러가 사망할 때마다, 대상의 최대 체력 100%만큼 고정 체력 피해를 입음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129702].desc
   limit: do 140 znaków
   EN: Every time a Sea Terror this unit summoned is killed, take fixed HP damage equal to the unit's max HP
   PL: Po każdej śmierci przywołanego przez siebie Sea Terrora otrzymuje stałe obrażenia HP równe 100% jego maks. HP
528. [[pilgrimage] Pasywka wroga [129703] — nazwa] 표류하는 선의
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129703].name
   limit: do 40 znaków
   EN: Adrift Compassion
   PL: Dryfująca życzliwość
529. [[pilgrimage] Pasywka wroga [129703] — opis] 체력이 50% 이하가 되면, 전투가 즉시 종료되고 패턴이 변경됨\n- '주광성 행렬' 패시브 비활성화\n- [AbyssalVitality] 100 얻음\n- 이 패시브를 얻거나 혹은 흐트러짐 상태에서 해제되면, 잃은 체력 만큼의 보호막 얻음 (턴당 최대 1회)\n- 자신이 보호막 획득 시, [IndelibleGoodwill] 효과가 적용됨\n\n턴 시작 시,\n- [NervousImpairment]이 15 미만인 모든 적에게 [NervousImpairment] 5 부여\n- ('저들이 믿는 선의가 가치를 잃기 전에'를 이번 전투 동안 사용한 횟수 x 2)만큼 [Vulnerable] 얻음 (최대 6)\n\n패턴 변경 이후에는 매 턴마다 흐트러진 적 수만큼 자신의 스킬 슬롯 수 감소 (최대 6, 강력한 스킬 사용하는 턴에는 적용되지 않음)
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129703].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n, [AbyssalVitality], [IndelibleGoodwill], [NervousImpairment], [Vulnerable]
   znaczenie tagów: [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality; [IndelibleGoodwill] = 지워지지 않을 선의 / Indelible Compassion; [NervousImpairment] = 신경 손상 / Nervous Impairment; [Vulnerable] = 취약 / Fragile
   EN: At 50%- HP, immediately ends combat phase and gains a new pattern\n- Disable the Phototaxic Procession Passive\n- Gain 100 [AbyssalVitality]\n- When gaining this Passive, or when recovering from Stagger, gain Shield equal to the amount of HP lost (once per turn)\n- When gaining Shield, activate the effects of [IndelibleGoodwill]\n\nTurn Start:\n- Apply 5 [NervousImpairment] to all enemies with less than 15 [NervousImpairment]\n- Gain [Vulnerable] equal to double the number of times ("Before the compassion they believe in loses its worth.") was used during this Encounter. (max 6)\n\nAfter gaining a new pattern: reduce this unit's Skill Slots by the number of Staggered enemies every turn (by 6 max; does not apply to turns when this unit uses a powerful Skill)
   PL: Gdy HP spadnie do 50% lub mniej, walka natychmiast się kończy, a wzorzec się zmienia\n- Pasywka ‘Fototaktyczny pochód’ przestaje działać\n- Zyskuje: [AbyssalVitality] 100\n- Po zyskaniu tej pasywki lub wyjściu z przełamania zyskuje Tarczę równą utraconemu HP (maks. 1 raz na turę)\n- Gdy jednostka zyskuje Tarczę, działa efekt [IndelibleGoodwill]\n\nNa początku tury:\n- Nakłada na wszystkich wrogów z [NervousImpairment] poniżej 15: [NervousImpairment] 5\n- Zyskuje: [Vulnerable] o wartości (liczba użyć umiejętności ‘Zanim dobroć, w którą wierzą, straci wartość’ w tej walce x 2) (maks. 6)\n\nPo zmianie wzorca co turę liczba własnych slotów umiejętności maleje o liczbę przełamanych wrogów (maks. 6; nie dotyczy tur z potężną umiejętnością)
530. [[pilgrimage] Pasywka wroga [129703] — podsumowanie] [AbyssalVitality]을 소모할 때, 정신력 회복
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129703].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AbyssalVitality]
   znaczenie tagów: [AbyssalVitality] = 깊은 바다의 생명력 / Abyssal Vitality
   EN: When consuming [AbyssalVitality], heal SP
   PL: Zużywając [AbyssalVitality], odzyskuje Poczytalność
531. [[pilgrimage] Pasywka wroga [129704] — nazwa] 명흔 낙원
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129704].name
   limit: do 40 znaków
   EN: Nethersea Brand Utopia
   PL: Raj Znamienia Głębin
532. [[pilgrimage] Pasywka wroga [129704] — opis] [NetherseaBrandUnit] 위에 있을 경우, 최종 위력과 코인 위력이 각각 3만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129704].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit], [NervousImpairment]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: When on top of [NetherseaBrandUnit]: gain Final Power +3 and Coin Power +3, and double the amount of [NervousImpairment] inflicted On Hit
   PL: Stojąc na efekcie [NetherseaBrandUnit]: moc końcowa i moc monety po +3, a nakładane przy trafieniu [NervousImpairment] podwaja się
533. [[pilgrimage] Pasywka wroga [129705] — nazwa] 동족 회유
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129705].name
   limit: do 40 znaków
   EN: Coaxing Kins
   PL: Kuszenie pobratymców
534. [[pilgrimage] Pasywka wroga [129705] — opis] 발해의 수확자에게 자신의 스킬 적중 시, 발해의 수확자가 [WaitingforCommandMod] 상태에서 [ParticipationMod] 상태로 전환됨
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129705].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [WaitingforCommandMod], [ParticipationMod]
   znaczenie tagów: [WaitingforCommandMod] = 명령 대기 / Standby State; [ParticipationMod] = 참전 / Combat-Ready State
   EN: When hitting a Basin Sea Reaper with this unit's Skill, convert it from [WaitingforCommandMod] to [ParticipationMod]
   PL: Gdy własna umiejętność trafi Żniwiarza z Zatoki, przechodzi on ze stanu [WaitingforCommandMod] w stan [ParticipationMod]
535. [[pilgrimage] Pasywka wroga [129103] — nazwa] 세포막
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129103].name
   limit: do 40 znaków
   EN: Cell Membrane
   PL: Błona komórkowa
536. [[pilgrimage] Pasywka wroga [129103] — opis] 자신이 피격당한 후 자신에게 보호막이 남아있으면, 대상에게 [Sinking] 2 부여
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129103].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: If this unit has remaining Shield after getting hit, inflict 2 [Sinking] against the target
   PL: Jeśli po przyjęciu ciosu ma jeszcze Tarczę, nakłada na cel: [Sinking] 2

## [pilgrimage] Pasywka wroga: Passives_Enemy-pilgrimage
- plik gry: `Passives_Enemy-pilgrimage.json`

537. [[pilgrimage] Pasywka wroga [128901] — nazwa] 주의 분산
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128901].name
   limit: do 40 znaków
   EN: Diversion
   PL: Odwrócenie uwagi
538. [[pilgrimage] Pasywka wroga [128901] — opis] 턴 종료 시, 자신이 이번 턴에 피해를 받지 않았으면 다음 턴에 [Agility] 2 얻음\n자신이 공격 대상보다 속도가 빠르면, 속도 차이 1 당 스킬 피해량 +5% (최대 50%)
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128901].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Turn End: if this unit did not take damage this turn, gain 2 [Agility] next turn\nIf this unit's Speed is faster than the attack target's, deal +5% damage for every 1 Speed difference (max 50%)
   PL: Jeśli na koniec tury brak obrażeń w tej turze, zyskuje na następną turę: [Agility] 2\nJeśli jest szybsza od celu ataku, obrażenia umiejętności +5% za każdy punkt różnicy szybkości (maks. 50%)
539. [[pilgrimage] Pasywka wroga [128902] — nazwa] 도포된 검
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128902].name
   limit: do 40 znaków
   EN: Dipped Blade
   PL: Zatrute ostrze
540. [[pilgrimage] Pasywka wroga [128902] — opis] 일방 공격 적중 시, [NervousImpairment] 1 부여
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128902].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NervousImpairment]
   znaczenie tagów: [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: On Hit with an Unopposed Attack, inflict 1 [NervousImpairment]
   PL: Po trafieniu atakiem jednostronnym nakłada: [NervousImpairment] 1
541. [[pilgrimage] Pasywka wroga [128903] — nazwa] 심해 숭배
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128903].name
   limit: do 40 znaków
   EN: Abyssal Worship
   PL: Kult Głębin
542. [[pilgrimage] Pasywka wroga [128903] — opis] 턴 시작시 생존한 아군 1명 당 정신력 3 회복
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128903].desc
   limit: do 120 znaków
   EN: Turn Start: heal 3 SP for every surviving ally
   PL: Na początku tury odzyskuje 3 pkt Poczytalności za każdego żywego sojusznika
543. [[pilgrimage] Pasywka wroga [9102701] — nazwa] 심해의 공포
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102701].name
   limit: do 40 znaków
   EN: Abyssal Horror
   PL: Groza Głębin
544. [[pilgrimage] Pasywka wroga [9102701] — opis] [Sinking]이 없는 대상에게 공격 적중 시 부여하는 [Sinking] 위력 부여값 +1
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict +1 more [Sinking] Potency On Hit against targets without [Sinking]
   PL: Przy trafieniu celu bez efektu [Sinking] nakładana moc [Sinking] +1
545. [[pilgrimage] Pasywka wroga [9102801] — nazwa] 심해의 공포
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102801].name
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [[pilgrimage] Pasywka wroga [9102801] — opis] [Sinking]이 없는 대상에게 공격 적중 시 부여하는 [Sinking] 위력 부여값 +2
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict +2 more [Sinking] Potency On Hit against targets without [Sinking]
   PL: Przy trafieniu celu bez efektu [Sinking] nakładana moc [Sinking] +2
547. [[pilgrimage] Pasywka wroga [9102802] — nazwa] 명흔 낙원
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102802].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [[pilgrimage] Pasywka wroga [9102802] — opis] [NetherseaBrandUnit] 위에 있을 경우, 합 위력이 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102802].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit], [NervousImpairment]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: When on top of [NetherseaBrandUnit]: gain Clash Power +2 and double the amount of [NervousImpairment] inflicted On Hit
   PL: Stojąc na efekcie [NetherseaBrandUnit]: siła starcia +2, a nakładane przy trafieniu [NervousImpairment] podwaja się
549. [[pilgrimage] Pasywka wroga [9102901] — nazwa] 명령 대기
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102901].name
   limit: do 40 znaków
   EN: Standby
   PL: Oczekiwanie na Rozkaz
550. [[pilgrimage] Pasywka wroga [9102901] — opis] [WaitingforCommandMod] 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음\n\n[WaitingforCommandMod] 상태에서 피해를 입을 시, [ParticipationMod] 상태에 돌입하여 다음 턴부터 공격 스킬을 사용
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102901].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WaitingforCommandMod], [ParticipationMod]
   znaczenie tagów: [WaitingforCommandMod] = 명령 대기 / Standby State; [ParticipationMod] = 참전 / Combat-Ready State
   EN: When in [WaitingforCommandMod], does not use Attack Skills until taking damage.\n\nWhen this unit takes damage while in [WaitingforCommandMod], enter [ParticipationMod] and start using Attack Skills starting next turn
   PL: W stanie [WaitingforCommandMod] nie używa umiejętności ataku, dopóki nie otrzyma obrażeń\n\nPo obrażeniach w stanie [WaitingforCommandMod] przechodzi w stan [ParticipationMod] i od następnej tury używa umiejętności ataku
551. [[pilgrimage] Pasywka wroga [9102902] — nazwa] 참전
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102902].name
   limit: do 40 znaków
   EN: Combat-Ready
   PL: Wejście do Walki
552. [[pilgrimage] Pasywka wroga [9102902] — opis] [ParticipationMod] 상태에서 턴 시작 시,\n- [NervousImpairment]이 15 미만인 모든 적에게 [NervousImpairment] 3 부여\n- 속도 최솟값, 최댓값 3 증가\n- 잃은 체력 10%당 [AttackUp] 1 얻음 (최대 8)\n\n[ParticipationMod] 상태에서 턴 종료 시, 최대 체력의 10%만큼 고정 체력 피해를 입음
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102902].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [ParticipationMod], [NervousImpairment], [AttackUp]
   znaczenie tagów: [ParticipationMod] = 참전 / Combat-Ready State; [NervousImpairment] = 신경 손상 / Nervous Impairment; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start in [ParticipationMod]:\n- Inflict 3 [NervousImpairment] to all enemies with less than 15 [NervousImpairment]\n- Min & Max Speed +3\nGain 1 [AttackUp] for every 10% missing HP (max 8)\n\nTurn End in [ParticipationMod]: take fixed damage equal to 10% HP
   PL: Na początku tury w stanie [ParticipationMod]:\n- Nakłada na wszystkich wrogów z [NervousImpairment] poniżej 15: [NervousImpairment] 3\n- Minimalna i maks. szybkość +3\n- Zyskuje: [AttackUp] 1 za każde 10% utraconego HP (maks. 8)\n\nNa koniec tury w stanie [ParticipationMod] otrzymuje stałe obrażenia HP równe 10% maks. HP
553. [[pilgrimage] Pasywka wroga [9102903] — nazwa] 생존 반사
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102903].name
   limit: do 40 znaków
   EN: Survival Reflexes
   PL: Odruch przetrwania
554. [[pilgrimage] Pasywka wroga [9102903] — opis] 대상과 합을 진행하거나 일방 공격 적중 시, 대상에게 [NervousImpairment] 2 부여\n- 자신이 [NetherseaBrandUnit] 위에 있을 경우, [NervousImpairment] 1 추가로 부여
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102903].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [NervousImpairment], [NetherseaBrandUnit]
   znaczenie tagów: [NervousImpairment] = 신경 손상 / Nervous Impairment; [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: When Clashing with the target, or On Hit with an Unopposed attack, inflict 2 [NervousImpairment]\n- If this unit is on top of [NetherseaBrandUnit], inflict 1 more [NervousImpairment]
   PL: Przy starciu lub trafieniu atakiem jednostronnym nakłada na cel: [NervousImpairment] 2\n- Stojąc na efekcie [NetherseaBrandUnit], nakłada dodatkowo: [NervousImpairment] 1
555. [[pilgrimage] Pasywka wroga [9102904] — nazwa] 명흔 낙원
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102904].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [[pilgrimage] Pasywka wroga [9102904] — opis] [NetherseaBrandUnit] 위에 있을 경우, 최종 위력과 코인 위력이 각각 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102904].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit], [NervousImpairment]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: When on top of [NetherseaBrandUnit]: gain Final Power +2 and Coin Power +2, and double the amount of [NervousImpairment] inflicted On Hit
   PL: Stojąc na efekcie [NetherseaBrandUnit]: moc końcowa i moc monety po +2, a nakładane przy trafieniu [NervousImpairment] podwaja się
557. [[pilgrimage] Pasywka wroga [9103001] — nazwa] 심층 인지
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103001].name
   limit: do 40 znaków
   EN: In-depth Cognition
   PL: Głębokie poznanie
558. [[pilgrimage] Pasywka wroga [9103001] — opis] 모든 속성 내성 -0.5
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103001].desc
   limit: do 120 znaków
   EN: -0.5 to all Affinity Resistances
   PL: Odporności na wszystkie typy -0,5
559. [[pilgrimage] Pasywka wroga [9103002] — nazwa] 확산 본능
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103002].name
   limit: do 40 znaków
   EN: Propagatory Instinct
   PL: Instynkt rozprzestrzeniania
560. [[pilgrimage] Pasywka wroga [9103002] — opis] 사망 시 다음 턴에 자신의 진영에 [NetherseaBrandUnit]을 생성한다.
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103002].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: On death, generate [NetherseaBrandUnit] in the allied units' territory next turn.
   PL: Po śmierci w następnej turze tworzy po swojej stronie: [NetherseaBrandUnit].
561. [[pilgrimage] Pasywka wroga [9103003] — nazwa] 명흔 낙원
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103003].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [[pilgrimage] Pasywka wroga [9103003] — opis] [NetherseaBrandUnit] 위에 있을 경우, 최종 위력과 코인 위력이 각각 1만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103003].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit], [NervousImpairment]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: When on top of [NetherseaBrandUnit]: gain Final Power +1 and Coin Power +1, and double the amount of [NervousImpairment] inflicted On Hit
   PL: Stojąc na efekcie [NetherseaBrandUnit]: moc końcowa i moc monety po +1, a nakładane przy trafieniu [NervousImpairment] podwaja się
563. [[pilgrimage] Pasywka wroga [9103101] — nazwa] 명흔 낙원
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103101].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [[pilgrimage] Pasywka wroga [9103101] — opis] 공격 스킬이 가장 가까운 대상을 메인 타겟으로 지정하며, 앞에 있는 순서대로 서브 타겟을 지정\n\n\n[NetherseaBrandUnit] 위에 있을 경우,\n- 제일 멀리 떨어진 대상을 타겟으로 지정하고 모든 스킬 코인이 [SuperCoin]으로 변경됨\n- 최종 위력과 코인 위력이 각각 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103101].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [NetherseaBrandUnit], [SuperCoin], [NervousImpairment]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [NervousImpairment] = 신경 손상 / Nervous Impairment
   EN: Attack Skills designate the closest enemy as the main target, and select sub-targets from the front\n\n\nWhen on top of [NetherseaBrandUnit]...\n- Designates the furthest enemy as the target, and converts all coins to [SuperCoin]s\n- Gain Final Power +2 and Coin Power +2; double the amount of [NervousImpairment] inflicted On Hit
   PL: Umiejętność ataku bierze na główny cel najbliższą jednostkę, a cele poboczne wybiera kolejno od przodu\n\n\nStojąc na efekcie [NetherseaBrandUnit]:\n- Bierze na cel najdalszą jednostkę, a wszystkie monety umiejętności zmieniają się w [SuperCoin]\n- Moc końcowa i moc monety po +2, a nakładane przy trafieniu [NervousImpairment] podwaja się
565. [[pilgrimage] Pasywka wroga [9103101] — podsumowanie] [NetherseaBrandUnit] 위에 있을 경우, 스킬이 강화됨
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103101].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: When on top of [NetherseaBrandUnit], enhance Skills
   PL: Stojąc na efekcie [NetherseaBrandUnit], wzmacnia umiejętności
566. [[pilgrimage] Pasywka wroga [9103201] — nazwa] 잔해 제거
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].name
   limit: do 40 znaków
   EN: Debris Removal
   PL: Usuwanie szczątków
567. [[pilgrimage] Pasywka wroga [9103201] — opis] 속도가 1로 고정되며, [NetherseaBrandUnit]이 등장할 수 있는 전투에서 비활성화 상태로 배치됨\n\n전장에 [NetherseaBrandUnit]이 등장하면 활성화되어 피해를 받을 수 있는 상태로 변경됨\n- 피해를 받아 체력이 1이 되면, 성도의 손이 가동되어 전장의 [NetherseaBrandUnit]을 전부 제거. 이 효과 발동 시, 다음 턴 동안 성도의 손이 비활성화됨\n- 자신을 메인 타겟으로 한 스킬의 피해만 받으며, 그 외의 피해를 받지 않음\n- 비활성화 상태가 되면 보유한 효과를 전부 제거하고 체력이 최대로 변경
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n, [NetherseaBrandUnit]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: This unit's Speed is fixed to 1. Spawns in an inactive state in battles that [NetherseaBrandUnit] may appear.\n\nWhen [NetherseaBrandUnit] appears on the battlefield, this unit becomes active and damageable.\n- When this unit's HP drops to 1 from damage, trigger Hand of the Saint and remove all [NetherseaBrandUnit] from the battlefield. When this effect triggers, Hand of the Saint becomes inactive for the next turn.\n- This unit takes damage only from Skills mainly targeting this unit, and it takes no other damage.\n- When it becomes inactive, it removes all effects from self and heals back to max HP.
   PL: Szybkość stała: 1. W walkach, w których może pojawić się [NetherseaBrandUnit], zaczyna nieaktywna\n\nGdy na polu walki pojawi się [NetherseaBrandUnit], aktywuje się i może otrzymywać obrażenia\n- Gdy HP spadnie od obrażeń do 1, działa Dłoń Świętego i usuwa z pola wszystkie efekty [NetherseaBrandUnit]. Potem Dłoń Świętego jest nieaktywna przez następną turę\n- Otrzymuje obrażenia tylko od umiejętności, których jest głównym celem\n- Stając się nieaktywna, usuwa wszystkie swoje efekty i odzyskuje pełne HP
568. [[pilgrimage] Pasywka wroga [9103201] — podsumowanie] 전장의 [NetherseaBrandUnit]을 전부 제거
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NetherseaBrandUnit]
   znaczenie tagów: [NetherseaBrandUnit] = 명흔 / Nethersea Brand
   EN: Remove all [NetherseaBrandUnit] on the battlefield
   PL: Usuwa z pola walki wszystkie efekty [NetherseaBrandUnit]
