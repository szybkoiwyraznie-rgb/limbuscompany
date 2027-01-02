# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c10p3] Pasywka wroga: Passives_Abnormality-a1c10p3
- plik gry: `Passives_Abnormality-a1c10p3.json`

1. [[a1c10p3] Pasywka wroga [148504] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 발동하지 않음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148504].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger
   PL: Za każde łącznie zużyte w walce 10 pkt licznika [ChargeNoir] na sobie zyskuje: [ChargeNoir] (moc 1)\n\nEfekt [ChargeNoir], który na koniec tury zmniejsza licznik o 1, nie działa
2. [[a1c10p3] Pasywka wroga [148704] — opis] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n10 소모할 때마다 [ChargeNoir] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeNoir] 위력이 10, [ChargeNoir] 횟수가 10 미만이면,\n자신의 [ChargeNoir] 횟수 5 증가\n\n[ChargeNoir]의 턴 종료 시 횟수 1이 감소하는 효과가 적용되지 않음\n\n자신의 [ChargeNoir] 위력이 5/10 이상이면, 자신의 [ChargeNoir] 횟수 최대치 +5/+10
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148704].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoir]
   znaczenie tagów: [ChargeNoir] = 보존 / Preservation
   EN: Gain 1 [ChargeNoir] Potency for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter\n\nTurn Start: At fewer than 10 [ChargeNoir] Potency and fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n\nThe "Turn End: Lose 1 Count" effect on [ChargeNoir] does not trigger\n\nAt 5+/10+ [ChargeNoir] Potency, [ChargeNoir] Count max cap +5/+10
   PL: Za każde łącznie 10 zużytego w walce licznika efektu [ChargeNoir]\nna sobie zyskuje: moc efektu [ChargeNoir] 1\n\nJeśli na początku tury [ChargeNoir] na sobie ma moc 10 i licznik poniżej 10,\n[ChargeNoir] na sobie: licznik +5\n\nLicznik efektu [ChargeNoir] nie maleje o 1 na koniec tury\n\nJeśli moc efektu [ChargeNoir] na sobie wynosi co najmniej 5/10, maks. licznik tego efektu +5/+10

## [bossraid] Umiejętności wrogów / Anomalii — Skills_Abnormality-BossRaid
- grupa rozdziału/trybu: `bossraid` · plik: `Skills_Abnormality-BossRaid.json`

3. [Umiejętność wroga [502101] (ulepszenie 1) — nazwa] 전선참(前旋斬)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502101].levelList[level=1].name
   limit: do 40 znaków
   EN: Frontal Swirl (前旋斬)
   PL: Cięcie z obrotu
4. [Umiejętność wroga [502101] (ulepszenie 1) — opis] [WhenUse] [Breath] 5 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 5 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 5
5. [Umiejętność wroga [502101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
6. [Umiejętność wroga [502101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
7. [Umiejętność wroga [502102] (ulepszenie 1) — nazwa] 인도주(咽道酒)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502102].levelList[level=1].name
   limit: do 60 znaków
   EN: Way of the Open-throat Chugging (咽道酒)
   PL: Picie na rozwartą gardziel
8. [Umiejętność wroga [502102] (ulepszenie 1) — opis] [WhenUse] [Breath] 횟수 3 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +3 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +3)
9. [Umiejętność wroga [502102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Umiejętność wroga [502102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [Umiejętność wroga [502103] (ulepszenie 1) — nazwa] 낙주(落酒)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].name
   limit: do 40 znaków
   EN: Waterfall (落酒)
   PL: Wodospad trunku
12. [Umiejętność wroga [502103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 3)\n[WhenUse] Gain 5 [Breath]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 3)\n[WhenUse] Zyskuje: [Breath] 5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
13. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
14. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność wroga [502103] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502103].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
20. [Umiejętność wroga [502104] (ulepszenie 1) — nazwa] 취(取)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunklaim (取)
   PL: Pochwycenie
21. [Umiejętność wroga [502104] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Breath], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 3)\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
22. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 3, efekt 2 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 20%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 20%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 20%)
28. [Umiejętność wroga [502104] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>이 코인 1회 재사용</color></mark></b></u> (스킬당 1회)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Reuse this Coin once</color></mark></b></u> (once per Skill)
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Ta moneta zostaje użyta ponownie 1 raz</color></mark></b></u> (1 raz na umiejętność)
29. [Umiejętność wroga [502105] (ulepszenie 1) — nazwa] 진진종참(眞鎭終斬)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502105].levelList[level=1].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow (眞鎭終斬)
   PL: Ostateczne ścięcie
30. [Umiejętność wroga [502105] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 4)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [DrunkBlood]가 있으면</color></mark></b></u>, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502105].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Laceration], [Breath], [DrunkBlood], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 4)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target has [DrunkBlood]</color></mark></b></u>, convert all Coins of this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 4)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli główny cel ma efekt [DrunkBlood]</color></mark></b></u>, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
31. [Umiejętność wroga [502105] (ulepszenie 1) — moneta 1, efekt 1 — opis] 메인 타겟의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the main target (max 100%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] głównego celu (maks. 100%)
32. [Umiejętność wroga [502105] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 [DrunkBlood] 1당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DrunkBlood]
   znaczenie tagów: [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Deal +10% damage for every 1 [DrunkBlood] on target (max 50%)
   PL: Obrażenia +10% za każdy punkt efektu [DrunkBlood] celu (maks. 50%)
33. [Umiejętność wroga [502105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [OnSucceedAttack] Deal (([DrunkBlood] on target x 5)% of this Coin's final damage) Lust damage
   PL: [OnSucceedAttack] Obrażenia od Żądzy równe ([DrunkBlood] celu x 5)% końcowych obrażeń tej monety
34. [Umiejętność wroga [502106] (ulepszenie 1) — nazwa] 취영보(醉影步)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502106].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking (醉影步)
   PL: Pijacki krok cienia
35. [Umiejętność wroga [502106] (ulepszenie 1) — opis] [WhenUse] <color=#ff6000><mark color=#ff000040><b><u>현재 생존한 자신 제외 아군 1명당</color></mark></b></u> 기본 위력 +3 (최대 12)\n[OnSucceedEvade] [Breath] 3 얻음\n[EndBattle] [Breath] 횟수 2 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502106].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [OnSucceedEvade], [Breath], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] Base Power +3 <color=#ff6000><mark color=#ff000040><b><u>for every other surviving ally</color></mark></b></u> (max 12)\n[OnSucceedEvade] Gain 3 [Breath]\n[EndBattle] Gain +2 [Breath] Count
   PL: [WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Za każdego żyjącego sojusznika poza sobą:</color></mark></b></u> moc bazowa +3 (maks. 12)\n[OnSucceedEvade] Zyskuje: [Breath] 3\n[EndBattle] Zyskuje: [Breath] (licznik +2)
36. [Umiejętność wroga [502107] (ulepszenie 1) — nazwa] 뱀 잡을 준비 하시게
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502107].levelList[level=1].name
   limit: do 50 znaków
   EN: Make Ready for the Snake Hunt!
   PL: Szykuj się na łowy na węże
37. [Umiejętność wroga [502107] (ulepszenie 1) — opis] [SupportAlly]\n체력이 가장 적은 <color=#ff6000><mark color=#ff000040><b><u>흑수 - 사</color></mark></b></u>를 타겟으로 함 (대상이 없으면 스킬 취소)\n[CantChangeTarget]\n[EndSkill] 대상이 아군이면, <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable] 5 부여</color></mark></b></u>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502107].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [SupportAlly], [CantChangeTarget], [EndSkill], [Vulnerable]
   znaczenie tagów: [SupportAlly] = 양극성 / Duality; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile
   EN: [SupportAlly]\nTargets the <color=#ff6000><mark color=#ff000040><b><u>Heishou Pack - Si</color></mark></b></u> ally with the lowest HP (cancel this Skill if there is no target)\n[CantChangeTarget]\n[EndSkill] If the target is an ally, <color=#ff6000><mark color=#ff000040><b><u>apply 5 [Vulnerable] to the target</color></mark></b></u>
   PL: [SupportAlly]\nCelem jest sojusznik <color=#ff6000><mark color=#ff000040><b><u>Wataha Heishou - Gałąź Si</color></mark></b></u> z najniższym HP (bez celu umiejętność przepada)\n[CantChangeTarget]\n[EndSkill] Jeśli cel to sojusznik, <color=#ff6000><mark color=#ff000040><b><u>nakłada: [Vulnerable] 5</color></mark></b></u>
38. [Umiejętność wroga [502301] (ulepszenie 1) — nazwa] 전선참(前旋斬)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502301].levelList[level=1].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [502301] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 4)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502301].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Breath], [SipOfAlcoholJin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 4)\n[WhenUse] Gain 1 [SipOfAlcoholJin]
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 4)\n[WhenUse] Zyskuje: [SipOfAlcoholJin] 1
40. [Umiejętność wroga [502301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [502301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność wroga [502302] (ulepszenie 1) — nazwa] 낙주(落酒)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].name
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność wroga [502302] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 4)\n[WhenUse] [SipOfAlcoholJin] 1 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Breath], [SipOfAlcoholJin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 4)\n[WhenUse] Gain 1 [SipOfAlcoholJin]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 4)\n[WhenUse] Zyskuje: [SipOfAlcoholJin] 1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
44. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [502302] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502302].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność wroga [502303] (ulepszenie 1) — nazwa] 취(取)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].name
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność wroga [502303] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 4)\n[WhenUse] [SipOfAlcoholJin] 1 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 3, efekt 2 — opis] 대상의 [Laceration] 위력과 [Laceration] 횟수의 합 당 피해량 +1% (최대 40%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] Potency + [Laceration] Count) on the target (max 40%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 40%)
59. [Umiejętność wroga [502303] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>이 코인 1회 재사용</color></mark></b></u> (스킬당 1회)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502303].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [502304] (ulepszenie 1) — nazwa] 진진종참(眞鎭終斬)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502304].levelList[level=1].name
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność wroga [502304] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 위력과 자신의 [Breath] 위력의 합 3당 최종 위력 +1 (최대 6)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [DrunkBlood]가 있으면</color></mark></b></u>, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502304].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Laceration], [Breath], [DrunkBlood], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 for every 3 ([Breath] Potency on self + [Laceration] Potency on target) (max 6)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target has [DrunkBlood]</color></mark></b></u>, convert all Coins of this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc końcowa +1 za każde 3 punkty sumy mocy [Laceration] celu i mocy [Breath] na sobie (maks. 6)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli główny cel ma efekt [DrunkBlood]</color></mark></b></u>, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
62. [Umiejętność wroga [502304] (ulepszenie 1) — moneta 1, efekt 1 — opis] 메인 타겟의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Umiejętność wroga [502304] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 [DrunkBlood] 1당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Umiejętność wroga [502304] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502304].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [502305] (ulepszenie 1) — nazwa] 진 - 진진종참(眞-眞鎭終斬)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬)
   PL: Prawda - Ostateczne ścięcie
66. [Umiejętność wroga [502305] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 가시춘을 우선 타겟으로 함</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>이 스킬을 장착한 턴에 공격 스킬로 피격 시, [ResultReduction] 1 얻음 (최대 7)</color></mark></b></u>\n[WhenUse] 자신에게 [DrunkIntoxication]가 있으면, 최종 위력 +1, 피해량 +30%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [DrunkIntoxication]를 제거하고 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ResultReduction], [WhenUse], [DrunkIntoxication], [DefeatDuel], [EndSkill]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down; [WhenUse] = [사용시] / [On Use]; [DrunkIntoxication] = 취운[醉雲] / Drunken Nimbus [醉雲]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <color=#ff6000><mark color=#ff000040><b><u>This Skill prioritizes Jia Xichun</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>During the turn this unit has this Skill equipped, gain 1 [ResultReduction] when hit by Attack Skills (max 7)</color></mark></b></u>\n[WhenUse] If this unit has [DrunkIntoxication], Final Power +1 and deal +30% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove this unit's [DrunkIntoxication] and end the current turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>Ta umiejętność najpierw celuje w Jia Xichun</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>W turze z tą umiejętnością, po przyjęciu ciosu umiejętnością ataku zyskuje: [ResultReduction] 1 (maks. 7)</color></mark></b></u>\n[WhenUse] Jeśli ma efekt [DrunkIntoxication]: moc końcowa +1, obrażenia +30%\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Usuwa własny efekt [DrunkIntoxication] i kończy tę turę
67. [Umiejętność wroga [502305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Umiejętność wroga [502305] (ulepszenie 1) — moneta 1, efekt 2 — opis] 메인 타겟의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Umiejętność wroga [502305] (ulepszenie 1) — moneta 1, efekt 3 — opis] 대상의 [DrunkBlood] 1 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DrunkBlood]
   znaczenie tagów: [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Deal +10% damage for every 1 [DrunkBlood] on target (max 50%)
   PL: Obrażenia +10% za każdy punkt efektu [DrunkBlood] celu (maks. 50%)
70. [Umiejętność wroga [502305] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
71. [Umiejętność wroga [502305] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] x 10)%만큼 색욕 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502305].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [UnBrokenCoinOnSucceedAttack] Deal (([DrunkBlood] on target x 10)% of this Coin's final damage) Lust damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Żądzy równe ([DrunkBlood] celu x 10)% końcowych obrażeń tej monety
72. [Umiejętność wroga [502306] (ulepszenie 1) — nazwa] 취고(醉靠)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502306].levelList[level=1].name
   limit: do 40 znaków
   EN: Intoxicated Leaning (醉靠)
   PL: Pijackie oparcie
73. [Umiejętność wroga [502306] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>보호막 1300 얻고</color></mark></b></u> [DrunkShieldTurn]를 제거함\n(이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음)\n[WhenUse] [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502306].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [StartBattle], [DrunkShieldTurn], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DrunkShieldTurn] = 호운[護雲] / Warding Nimbus [護雲]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>Gain 1300 Shield</u></b></mark></color> and remove [DrunkShieldTurn]\n(Shield gained from this effect does not expire at Turn End)\n[WhenUse] Gain 6 [Breath] Potency and +6 [Breath] Count
   PL: [StartBattle] <color=#ff6000><mark color=#ff000040><b><u>Zyskuje 1300 pkt Tarczy</color></mark></b></u> i usuwa efekt [DrunkShieldTurn]\n(Tarcza z tego efektu nie znika na koniec tury)\n[WhenUse] Zyskuje: [Breath] 6, [Breath] (licznik +6)
74. [Umiejętność wroga [502307] (ulepszenie 1) — nazwa] 취회공(醉回攻)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502307].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Returning Strike (醉回攻)
   PL: Pijacki kontratak z obrotu
75. [Umiejętność wroga [502307] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 대상에게 [DrunkBlood]가 있으면, 피해량 +50%
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502307].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [DrunkBlood]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [DuelCounter]\n[WhenUse] If target has [DrunkBlood], deal +50% damage
   PL: [DuelCounter]\n[WhenUse] Jeśli cel ma efekt [DrunkBlood]: obrażenia +50%
76. [Umiejętność wroga [502307] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashResistDown] 2
77. [Umiejętność wroga [502307] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502307].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [502201] (ulepszenie 1) — nazwa] 신장완(伸長腕)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502201].levelList[level=1].name
   limit: do 40 znaków
   EN: Elongating Arm (伸長腕)
   PL: Wydłużające się ramię
79. [Umiejętność wroga [502201] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 4 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502201].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)\n[WhenUse] Gain +4 [Breath] Count
   PL: [WhenUse] Moc końcowa +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +4)
80. [Umiejętność wroga [502201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 4
81. [Umiejętność wroga [502201] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502201].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [BurstPoison], inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Jeśli cel ma efekt [BurstPoison], nakłada: [Burst] (licznik +2)
82. [Umiejętność wroga [502202] (ulepszenie 1) — nazwa] 사감완(蛇噛腕)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502202].levelList[level=1].name
   limit: do 40 znaków
   EN: Gnawing Serpent Arm (蛇噛腕)
   PL: Ramię kąsającego węża
83. [Umiejętność wroga [502202] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [Breath] 위력 4 얻음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502202].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 3)\n[WhenUse] Gain 4 [Breath] Potency
   PL: [WhenUse] Moc końcowa +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 3)\n[WhenUse] Zyskuje: [Breath] (moc 4)
84. [Umiejętność wroga [502202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
85. [Umiejętność wroga [502202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 [BurstPoison]이 있으면, [Burst] 2 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] If target has [BurstPoison], inflict 2 [Burst]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [BurstPoison], nakłada: [Burst] 2
86. [Umiejętność wroga [502203] (ulepszenie 1) — nazwa] 음격관사(陰擊貫蛇)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].name
   limit: do 50 znaków
   EN: Serpent's Shadowed Puncture (陰擊貫蛇)
   PL: Cieniste pchnięcie węża
87. [Umiejętność wroga [502203] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>자신에게 [SnakeStance], 대상에게 [BurstPoison]이 있다면 합 불가 스킬이 됨</color></mark></b></u>\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 최종 위력 +2 (최대 10)\n[WinDuel] 대상의 [Burst] 횟수 2, 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [SnakeStance], [BurstPoison], [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: <color=#ff6000><mark color=#ff000040><b><u>If this unit has [SnakeStance] and target has [BurstPoison], this Skill becomes an Unclashable Skill</color></mark></b></u>\n[WhenUse] Final Power +2 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 10)\n[WinDuel] Inflict +2 [Burst] Count and gain +2 [Breath] Count
   PL: <color=#ff6000><mark color=#ff000040><b><u>Jeśli ma efekt [SnakeStance], a cel efekt [BurstPoison], staje się umiejętnością, z którą nie można podjąć starcia</color></mark></b></u>\n[WhenUse] Moc końcowa +2 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 10)\n[WinDuel] Nakłada: [Burst] (licznik +2). Zyskuje: [Breath] (licznik +2)
88. [Umiejętność wroga [502203] (ulepszenie 1) — moneta 1, efekt 1 — opis] 자신의 [SnakeStance]당 피해량 +25% (최대 50%)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SnakeStance]
   znaczenie tagów: [SnakeStance] = 사완 / Serpent Arm
   EN: Deal +25% damage for every [SnakeStance] on self (max 50%)
   PL: Obrażenia +25% za każdy punkt efektu [SnakeStance] na sobie (maks. 50%)
89. [Umiejętność wroga [502203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 8 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 8 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 8
90. [Umiejętność wroga [502203] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 [SnakeStance]당 [BurstPoison] 3 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Consume 3 [BurstPoison] for every [SnakeStance] on self
   PL: [OnSucceedAttack] Za każdy punkt efektu [SnakeStance] na sobie zużywa: [BurstPoison] 3
91. [Umiejętność wroga [502203] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502203].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison]
   PL: [OnSucceedAttack] Nakłada: [BurstPoison]
92. [Umiejętność wroga [502204] (ulepszenie 1) — nazwa] 기회를 찾지
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502204].levelList[level=1].name
   limit: do 40 znaków
   EN: Observe for a Chance
   PL: Szukanie okazji
93. [Umiejętność wroga [502204] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] [SnakeStance] 3 얻음 (스킬당 1회)\n[WhenUse] 대상의 [Burst] 4당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502204].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [SnakeStance], [WhenUse], [Burst]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SnakeStance] = 사완 / Serpent Arm; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [SnakeStance] (once per Skill)\n[WhenUse] Final Power +1 for every 4 [Burst] on target (max 2)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [SnakeStance] 3 (1 raz na umiejętność)\n[WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Burst] celu (maks. 2)
94. [Umiejętność wroga [502204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [502205] (ulepszenie 1) — nazwa] 뱀 휩쓸기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].name
   limit: do 40 znaków
   EN: Serpentine Sweep
   PL: Wymiatanie węży
96. [Umiejętność wroga [502205] (ulepszenie 1) — opis] [WhenUse] 모든 공격 대상의 [Burst] 위력의 합 4당 최종 위력 +1, 피해량 +15% (최대 5/75%)\n[DefeatDuel] 피해량이 75%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +1 and deal +15% damage for every 4 total sum of [Burst] Potency on all targets (max 5 / 75%)\n[DefeatDuel] Deal -75% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 4 punkty sumy mocy [Burst] wszystkich celów: moc końcowa +1, obrażenia +15% (maks. 5/75%)\n[DefeatDuel] Obrażenia -75%, a obrażenia tej umiejętności nie przełamują celu
97. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
99. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 15 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 15 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 15
100. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Umiejętność wroga [502205] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 전부 소모
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502205].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Consume all [BurstPoison] on target
   PL: [OnSucceedAttack] Zużywa cały efekt [BurstPoison]
103. [Umiejętność wroga [40004401] (ulepszenie 1) — nazwa] 조기[調息]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004401].levelList[level=1].name
   limit: do 40 znaków
   EN: Equilibrium of Breaths [調息]
   PL: Wyrównanie oddechu
104. [Umiejętność wroga [40004401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 횟수 2 증가\n[WhenUse] 모든 수감자에게 [Breath] 5 부여, [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004401].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [WhenUse] Inflict +2 [Burst] Count\n[WhenUse] Apply 5 [Breath] and +3 [Breath] Count on all Sinners
   PL: [WhenUse] Nakłada: [Burst] (licznik +2)\n[WhenUse] Nakłada na wszystkich Grzeszników: [Breath] 5, [Breath] (licznik +3)
105. [Umiejętność wroga [40004401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 6 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 6
106. [Umiejętność wroga [40004402] (ulepszenie 1) — nazwa] 조력[助力]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004402].levelList[level=1].name
   limit: do 40 znaków
   EN: Might in Accord [助力]
   PL: Pomocna dłoń
107. [Umiejętność wroga [40004402] (ulepszenie 1) — opis] [SupportAlly]\n[CantChangeTarget]\n<color=#ff6000><mark color=#ff000040><b><u>편성 순서가 빠른 행동 가능한 수감자</color></mark></b></u>를 타겟으로 지정함\n[EndSkill] 대상이 아군이면, [AttackDmgUp] 2, [AttackUp] 3 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004402].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [SupportAlly], [CantChangeTarget], [EndSkill], [AttackDmgUp], [AttackUp], [TabExplain]
   znaczenie tagów: [SupportAlly] = 양극성 / Duality; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EndSkill] = [공격 종료시] / [Attack End]; [AttackDmgUp] = 피해량 증가 / Damage Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [SupportAlly]\n[CantChangeTarget]\nThis Skill targets <color=#ff6000><mark color=#ff000040><b><u>the Sinner with the earliest Deployment order that is not immobilized[TabExplain]</color></mark></b></u>\n[EndSkill] If target is an ally, apply 2 [AttackDmgUp] and 3 [AttackUp]
   PL: [SupportAlly]\n[CantChangeTarget]\nCelem jest <color=#ff6000><mark color=#ff000040><b><u>zdolny do działania Grzesznik o najwcześniejszej pozycji w składzie[TabExplain]</color></mark></b></u>\n[EndSkill] Jeśli cel to sojusznik, nakłada: [AttackDmgUp] 2, [AttackUp] 3
108. [Umiejętność wroga [40004403] (ulepszenie 1) — nazwa] 파훼[破毀]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004403].levelList[level=1].name
   limit: do 40 znaków
   EN: Formbreaker [破毀]
   PL: Rozbicie formy
109. [Umiejętność wroga [40004403] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst] 횟수 2 증가\n[WhenUse] 모든 수감자에게 [Breath] 5 부여, [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004403].levelList[level=1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [40004403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 6 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [40004403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VulnerableShieldChun] 4 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VulnerableShieldChun]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VulnerableShieldChun] = 호운-춘[護雲-春] / Warding Nimbus - Spring [護雲-春]
   EN: [OnSucceedAttack] Inflict 4 [VulnerableShieldChun]
   PL: [OnSucceedAttack] Nakłada: [VulnerableShieldChun] 4
112. [Umiejętność wroga [40004404] (ulepszenie 1) — nazwa] 취수낭랑[醉睡浪浪]
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004404].levelList[level=1].name
   limit: do 60 znaków
   EN: Plastered Sleep, Unrestrained Ripples [醉睡浪浪]
   PL: Pijacki sen, rozkołysane fale
113. [Umiejętność wroga [40004404] (ulepszenie 1) — opis] [CantChangeTarget]\n<color=#ff6000><mark color=#ff000040><b><u>이 스킬은 취수야객을 타겟으로 함</color></mark></b></u>\n[WhenUse] 대상의 [Burst] 횟수 2 증가\n[WhenUse] [Breath] 10 얻음, [Breath] 횟수 2 증가\n[StartDuel] 자신의 코인 앞면 확률 100% 고정
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004404].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [CantChangeTarget], [WhenUse], [Burst], [Breath], [StartDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise; [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [CantChangeTarget]\n<color=#ff6000><mark color=#ff000040><b><u>This Skill targets the Night Drifter</color></mark></b></u>\n[WhenUse] Inflict +2 [Burst] Count\n[WhenUse] Gain 10 [Breath] and +2 [Breath] Count\n[StartDuel] This unit has 100% chance to flip Heads
   PL: [CantChangeTarget]\n<color=#ff6000><mark color=#ff000040><b><u>Celem tej umiejętności jest Nocny Wędrowiec Pijanej Dłoni</color></mark></b></u>\n[WhenUse] Nakłada: [Burst] (licznik +2)\n[WhenUse] Zyskuje: [Breath] 10, [Breath] (licznik +2)\n[StartDuel] Szansa na orła własnych monet: 100%
114. [Umiejętność wroga [40004404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 7 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 7 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 7 (licznik +2)
115. [Umiejętność wroga [40004404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 4 부여
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 4 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 4
116. [Umiejętność wroga [40004404] (ulepszenie 1) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 피해량 +300%
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=40004404].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal +300% damage
   PL: [CriticalOnSucceedAttack] Obrażenia +300%

## [cultivation] Umiejętności wrogów / Anomalii — Skills_Enemy-cultivation
- grupa rozdziału/trybu: `cultivation` · plik: `Skills_Enemy-cultivation.json`

117. [Umiejętność wroga [9102302] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)\n[BeforeAttack] 자신에게 [SnakeStance]이 있으면, 공격 가중치 2 증가\n- [WideAreaRampage] 스킬이 됨.\n- 같은 대상을 공격했을 경우, 대상의 [Burst] 횟수가 1 이하면, [Burst] 횟수 1 증가, [BurstPoison] 1 소모\n[WinDuel] 모든 대상에게 [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [BeforeAttack], [SnakeStance], [WideAreaRampage], [BurstPoison], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SnakeStance] = 사완 / Serpent Arm; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 3)\n[BeforeAttack] If this unit has [SnakeStance], gain +2 Atk Weight\n- Becomes a [WideAreaRampage] Skill\n- When attacking the same target, if target has 1 or fewer [Burst] Count, inflict +1 [Burst] Count and consume 1 [BurstPoison]\n[WinDuel] Inflict +1 [Burst] Count on all targets
   PL: [WhenUse] Moc monety +1 za każde 8 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 3)\n[BeforeAttack] Jeśli ma efekt [SnakeStance], waga ataku +2\n- Staje się umiejętnością [WideAreaRampage].\n- Przy ataku na ten sam cel, jeśli [Burst] celu ma licznik 1 lub mniej, [Burst] (licznik +1) i zużywa: [BurstPoison] 1\n[WinDuel] Nakłada na wszystkie cele: [Burst] (licznik +1)
118. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신에게 [SnakeStance]이 있으면, [BurstPoison] 5 소모
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] If this unit has [SnakeStance], consume 5 [BurstPoison]
   PL: [OnSucceedAttack] Jeśli ma efekt [SnakeStance], zużywa: [BurstPoison] 5

## [cultivation] Pasywka wroga: Passives_Enemy-cultivation
- plik gry: `Passives_Enemy-cultivation.json`

119. [[cultivation] Pasywka wroga [9102603] — opis] 체력이 70%가 되면, 아래 효과 발동\n- 이번 턴에 체력 피해를 받지 않음\n- 자신의 해제 가능한 부정적인 효과 전부 제거\n- 해당 턴을 종료함\n\n턴 시작 시, 체력이 70% 이하면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 흐트러짐 구간이 남아있는 경우 흐트러짐 구간 제거\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [StudySignSinclair]
   znaczenie tagów: [StudySignSinclair] = 어느 표지 / A Sign
   EN: At 70% HP, activate the following effects\n- Does not take HP damage for this turn\n- Remove all removable negative effect on self\n- End the turn\n\nTurn Start: if this unit is at 70% HP or lower, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- If this unit has remaining Stagger Thresholds, remove them\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: Gdy HP spadnie do 70%:\n- W tej turze nie otrzymuje obrażeń HP\n- Usuwa wszystkie swoje usuwalne negatywne efekty\n- Kończy tę turę\n\nJeśli na początku tury HP wynosi 70% lub mniej, wychodzi z przełamania i zyskuje efekt [StudySignSinclair] (1 raz na walkę)\n- Pozostałe progi przełamania znikają\n- Od tej chwili każda używana umiejętność ma Niezniszczalne Monety
