# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [podstawowe] Wróg / część: Enemies-schema
- plik gry: `Enemies-schema.json`

1. [[podstawowe] Wróg / część [6001] — nazwa] 르루주 브랜드 디렉터
   źródło: Enemies-schema.json :: dataList[id=6001].name
   limit: do 40 znaków
   EN: Le Rouge Brand Director
   PL: Dyrektor marki Le Rouge
2. [[podstawowe] Wróg / część [600101] — nazwa] 몸통
   źródło: Enemies-schema.json :: dataList[id=600101].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
3. [[podstawowe] Wróg / część [600102] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600102].name
   limit: do 50 znaków
   EN: Le Rouge Signature Sleeve Hem
   PL: Rękaw Signature Le Rouge
4. [[podstawowe] Wróg / część [600103] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600103].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [[podstawowe] Wróg / część [600104] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600104].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
6. [[podstawowe] Wróg / część [600105] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600105].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [[podstawowe] Wróg / część [600106] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600106].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [[podstawowe] Wróg / część [600107] — nazwa] 르루주 시그니처 소맷자락
   źródło: Enemies-schema.json :: dataList[id=600107].name
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
9. [[podstawowe] Wróg / część [600301] — nazwa] 몸통
   źródło: Enemies-schema.json :: dataList[id=600301].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [[podstawowe] Wróg / część [6020] — nazwa] 르루주 점원
   źródło: Enemies-schema.json :: dataList[id=6020].name
   limit: do 40 znaków
   EN: Le Rouge Sales Associate
   PL: Sprzedawca Le Rouge

## [podstawowe] Dymek bojowy: BattleSpeechBubbleDlg
- plik gry: `BattleSpeechBubbleDlg.json`

11. [[podstawowe] Dymek bojowy [battle_s3_10910_1_1-02] — kwestia] 플루! 힘 좀 써줘!\n[출력 상승 요청 확인.]
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_10910_1_1-02].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Polu! Back me up a bit!\n[Output increase request acknowledged.]
   PL: Polu! Dodaj trochę mocy!\n[Potwierdzono żądanie zwiększenia mocy.]

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Enemy-schema
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Enemy-schema.json`

12. [Umiejętność wroga [600101] (ulepszenie 1) — nazwa] 터치
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].name
   limit: do 40 znaków
   EN: A Necessary Touch
   PL: Touch
13. [Umiejętność wroga [600101] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수 5 증가\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain +5 [ChargeRouge] Count\n[WhenUse] If target has 5+ [Laceration], Base Power +1
   PL: [WhenUse] Zyskuje: [ChargeRouge] (licznik +5)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +1
14. [Umiejętność wroga [600101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRouge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRouge] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +5 [ChargeRouge] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRouge] (licznik +5)
15. [Umiejętność wroga [600101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
16. [Umiejętność wroga [600102] (ulepszenie 1) — nazwa] 이게 아닙니다
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].name
   limit: do 50 znaków
   EN: Oh, not quite the style we want.
   PL: To nie to, proszę państwa
17. [Umiejętność wroga [600102] (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRouge] 횟수 3 증가\n[WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRouge], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain +3 [ChargeRouge] Count\n[WhenUse] If target has 5+ [Laceration], Coin Power +1
   PL: [WhenUse] Zyskuje: [ChargeRouge] (licznik +3)\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
18. [Umiejętność wroga [600102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność wroga [600102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
20. [Umiejętność wroga [600103] (ulepszenie 1) — nazwa] 피드백
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].name
   limit: do 40 znaków
   EN: Feedback
   PL: Feedback
21. [Umiejętność wroga [600103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 횟수 3당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [ChargeRouge], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Coin Power +1 for every 3 [Laceration] Count on target (max 2)\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to gain Coin Power +1; convert all Coins on this Skill into [SuperCoin]\n[WhenUse] Gain +5 [ChargeRouge] Count
   PL: [WhenUse] Za każde 3 licznika efektu [Laceration] celu: moc monety +1 (maks. 2)\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik (10): moc monety +1, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [ChargeRouge] (licznik +5)
22. [Umiejętność wroga [600103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
23. [Umiejętność wroga [600103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność wroga [600103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDown] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 2 [AttackDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [AttackDown] 2
25. [Umiejętność wroga [600104] (ulepszenie 1) — nazwa] 디렉팅
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].name
   limit: do 40 znaków
   EN: Directing
   PL: Directing
26. [Umiejętność wroga [600104] (ulepszenie 1) — opis] [WhenUse] <color=#ff6000><mark=#ff000040><b><u>파괴되지 않은 르루주 시그니처 소맷자락 부위 1개당</u></b></mark></color>, 최종 위력 +2 (최대 10), 가하는 피해량 +10% (최대 50%)\n[WinDuel] 자신의 [ChargeRouge] 횟수를 모두 소모하여, 소모한 횟수 1당 피해량 +5% (최대 100%)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [WinDuel], [ChargeRouge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [ChargeRouge] = 맥동 / Pulsation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Final Power +2 (max 10) and deal +10% damage (max 50%) <color=#ff6000><mark=#ff000040><b><u>for every Le Rouge Signature Sleeve Hem Part that is not destroyed</u></b></mark></color>\n[WinDuel] Consume all [ChargeRouge] Count on self and deal +5% damage for every [ChargeRouge] Count consumed (max 100%)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>Za każdą niezniszczoną część Rękaw Signature Le Rouge</u></b></mark></color>: moc końcowa +2 (maks. 10), zadawane obrażenia +10% (maks. 50%)\n[WinDuel] Zużywa cały licznik efektu [ChargeRouge] na sobie: za każdy zużyty punkt licznika obrażenia +5% (maks. 100%)\n[DefeatDuel] Obrażenia mniejsze o 80%, a obrażenia tej umiejętności nie przełamują celu
27. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
28. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [600104] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_Enemy-schema.json :: dataList[id=600104].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
35. [Umiejętność wroga [600105] (ulepszenie 1) — nazwa] 강력 피드백
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].name
   limit: do 40 znaków
   EN: Forceful Feedback
   PL: Mocny feedback
36. [Umiejętność wroga [600105] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 횟수 3당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [ChargeRouge] 횟수 5 증가\n[WinDuel] 자신의 [ChargeRouge] 횟수 5 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [ChargeRouge], [SuperCoin], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRouge] = 맥동 / Pulsation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 3 [Laceration] Count on target (max 2)\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to gain Coin Power +1; convert all Coins on this Skill into [SuperCoin]\n[WhenUse] Gain +5 [ChargeRouge] Count\n[WinDuel] Gain +5 [ChargeRouge] Count
   PL: [WhenUse] Za każde 3 licznika efektu [Laceration] celu: moc monety +1 (maks. 2)\n[WhenUse] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik (10): moc monety +1, wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [ChargeRouge] (licznik +5)\n[WinDuel] Zyskuje: [ChargeRouge] (licznik +5)
37. [Umiejętność wroga [600105] (ulepszenie 1) — tekst klimatyczny] 일 처리를 누가 이렇게 한 거죠?
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].flavor
   limit: do 120 znaków
   EN: Just <b>who</b> in their right mind considered this a job well done? Show of hands?
   PL: Kto tu w ten sposób załatwia sprawy?
38. [Umiejętność wroga [600105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [600105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
40. [Umiejętność wroga [600105] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Enemy-schema.json :: dataList[id=600105].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRouge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRouge] = 맥동 / Pulsation
   EN: [OnSucceedAttack] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count on self to Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli [ChargeRouge] na sobie ma licznik co najmniej 10, zużywa licznik (10): ta moneta zostaje użyta ponownie (1 raz na umiejętność)
41. [Umiejętność wroga [600106] (ulepszenie 1) — nazwa] 아아, 르루주 여러분! 브랜딩 방향 공지합니다.
   źródło: Skills_Enemy-schema.json :: dataList[id=600106].levelList[level=1].name
   limit: do 120 znaków
   EN: Your attention, please! I'd like to announce Le Rouge's branding direction going forward.
   PL: Halo, halo, drodzy Le Rouge! Ogłaszam kierunek naszego brandingu.
42. [Umiejętność wroga [600106] (ulepszenie 1) — opis] [CantDuel]\n[SupportEnemy]\n\n[WhenUse] 자신을 제외한 모든 아군의 [ChargeRouge] 횟수 10 증가
   źródło: Skills_Enemy-schema.json :: dataList[id=600106].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [SupportEnemy], [WhenUse], [ChargeRouge]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [SupportEnemy] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRouge] = 맥동 / Pulsation
   EN: [CantDuel]\n[SupportEnemy]\n\n[WhenUse] All other allies gain +10 [ChargeRouge] Count
   PL: [CantDuel]\n[SupportEnemy]\n\n[WhenUse] Wszyscy pozostali sojusznicy zyskują: [ChargeRouge] (licznik +10)
43. [Umiejętność wroga [600107] (ulepszenie 1) — nazwa] 리브랜딩
   źródło: Skills_Enemy-schema.json :: dataList[id=600107].levelList[level=1].name
   limit: do 40 znaków
   EN: Rebranding
   PL: Rebranding
44. [Umiejętność wroga [600107] (ulepszenie 1) — opis] [CantDuel]\n[CantIdentify]\n\n[WhenUse] 이번 턴 종료 시 살아 있는 르루주 고위 스태프를 모두 처치하고, 처치한 스태프 1명당 [RougeManagerInterior] 1 얻음\n- 해당 스태프의 남은 현재 체력 25%당 1 (최대 4) 추가로 얻음\n[EndBattle] 다음 턴에 르루주 고위 스태프 3명 소환
   źródło: Skills_Enemy-schema.json :: dataList[id=600107].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantIdentify], [WhenUse], [RougeManagerInterior], [EndBattle]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [RougeManagerInterior] = 붉은 신 맞이 / Welcoming the Crimson God; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CantDuel]\n[CantIdentify]\n\n[WhenUse] Turn End: Kill all remaining Le Rouge Senior Staff and gain 1 [RougeManagerInterior] for every Le Rouge Senior Staff killed\n- Gain 1 additional [RougeManagerInterior] Stack for every 25% current HP remaining on the said Le Rouge Senior Staff unit (max 4)\n[EndBattle] Summon 3 Le Rouge Senior Staff next turn
   PL: [CantDuel]\n[CantIdentify]\n\n[WhenUse] Na koniec tej tury zabija cały żyjący Starszy personel Le Rouge i za każdego zyskuje: [RougeManagerInterior] 1\n- Za każde 25% pozostałego aktualnego HP danej osoby z personelu zyskuje 1 dodatkowo (maks. 4)\n[EndBattle] W następnej turze przywołuje 3 jednostki: Starszy personel Le Rouge

## [podstawowe] Pasywka wroga: Passives_Enemy-schema
- plik gry: `Passives_Enemy-schema.json`

45. [[podstawowe] Pasywka wroga [600201] — opis] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n이번 전투에서 흑운회 제3조장 미네에게 다음 효과 적용\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬과 합 진행 시, 합 위력 -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬로 받는 피해량 +(150/코인 수)%</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PanicChangeLock], [Sinking]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [Sinking] = 침잠 / Sinking
   EN: Apply the [PanicChangeLock] effect\n\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nIn this Encounter, apply the following effects on Mine, Patriarch of the Kurokumo Clan's Third Family:\n- <color=#ff6000><mark=#ff000040><b><u>In a Clash against Slash E.G.O Skills, Clash Power -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Take +(150 / # of Coins)% damage from Slash E.G.O Skills</u></b></mark></color>
   PL: Działa efekt [PanicChangeLock],\na Poczytalność nie spada poniżej -15\nPrzy Poczytalności -15 zamiast utraty Poczytalności od efektu [Sinking] otrzymuje obrażenia od Przygnębienia\n\nW tej walce na Dowódcę 3. Oddziału Klanu Kurokumo Mine obowiązuje:\n- <color=#ff6000><mark=#ff000040><b><u>W starciu z umiejętnością E.G.O typu Cięcie siła starcia -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od umiejętności E.G.O typu Cięcie +(150/liczba monet)%</u></b></mark></color>
46. [[podstawowe] Pasywka wroga [600201] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].flavor
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "A series of representations, crafted in groupings of schema. There's a great deal you can experience through this training, so... bon courage, Manager. You in particular, well... I must say this suits you especially well."\n\n"If Sisyphe Tower were still standing, I wonder what form your iteration of the system would've taken?"
   PL: “Wyobrażenie zbudowane z ikon. Dzięki temu treningowi można wiele doświadczyć. Zwłaszcza pan, Kierowniku: ten trening pasuje do pana wyjątkowo dobrze.”\n“Gdyby Wieża Sisyphe wciąż stała, jaki byłby pański system?”
47. [[podstawowe] Pasywka wroga [600202] — opis] 세 번째 턴 시작 시, 스킬 슬롯에 ‘발도 자세’를 장착하고 이번 턴 동안 반복하여 사용\n- 해당 턴 시작 시, (25 + 자신의 잃은 체력 비율/2)만큼 [SharpSensibility] 얻음 (소수점 버림)\n- 해당 턴 동안 <color=#ff6000><mark=#ff000040><b><u>수감자의 기본 공격 가중치가 1인 E.G.O 스킬에 1회 피격되면, ‘발도 자세’가 취소되고</u></b></mark></color> 다음 효과 적용\n(피격 판정은 스킬당 1회)\n· [SharpSensibility]가 0으로 변경됨\n· 모든 E.G.O 자원 +1\n· 다음 턴 동안 [Vulnerable] 5 얻고 ‘쿠모기리’와 ‘공간참’의 합 위력 -5\n- 이후 두 턴마다 반복하며, <color=#ff6000><mark=#ff000040><b><u>패턴을 반복할 때마다 취소에 필요한 피격 횟수 +1 (최대 +3)</u></b></mark></color>\n\n‘발도 자세’를 장착한 턴 종료 이후 다음 턴 시작 시, ‘쿠모기리’ 사용\n\n이번 전투에서 처음으로 체력이 50% 이하가 되었을 때 턴이 즉시 종료되고,\n자신과 쥰을 제외한 자신 진영 흑운회 소속이 다섯 미만이면, 능숙한 흑운회 조직원, 나른한 흑운회 조직원을 합하여 다섯 명까지 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)\n\n패턴 변경 이후로는 다음의 효과가 적용됨\n- 가하는 피해량 +(자신의 잃은 체력 비율)% (최대 100%)\n- ‘쿠모기리’가 ‘공간참’으로 변경됨
   źródło: Passives_Enemy-schema.json :: dataList[id=600202].desc
   limit: do 1590 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SharpSensibility], [Vulnerable]
   znaczenie tagów: [SharpSensibility] = 칼질의 재미 / Delightful Swordbutchery; [Vulnerable] = 취약 / Fragile
   EN: Turn 3 Start: This unit equips "Battō Shisei" in its Skill Slots and uses it repeatedly during this turn\n- Said Turn Start: Gain (25 + (missing HP percentage on self) / 2)[SharpSensibility] (rounded down)\n- During said turn, <color=#ff6000><mark=#ff000040><b><u>when hit once by a Sinner's E.G.O Skill with 1 base Atk Weight, cancel "Battō Shisei"</u></b></mark></color> and activate the following effects (each Skill only counts as hitting once):\n  · Change [SharpSensibility] to 0\n  · Gain +1 for all E.G.O Resource\n  · Gain 5 [Vulnerable] for the next turn; Clash Power -5 for "Kumogiri" and "Rend Space"\n- Repeat the above every 2 turns. <color=#ff6000><mark=#ff000040><b><u>Every time this unit enters this pattern, +1 to the number of hits required to cancel "Battō Shisei" (max +3)</u></b></mark></color>\n\nTurn Start: If this unit had "Battō Shisei" equipped at last Turn End, use "Kumogiri"\n\nWhen this unit's HP drops to 50% or below for the first time in this Encounter, immediately end the turn; then, if there are fewer than 5 "Kurokumo Clan" allies other than this unit and Jun, summon up to 5 allies comprised of Adept Kurokumo Henchwoman and Tired Kurokumo Henchwoman.\n(above units are summoned at 30 SP)\n\nAfter entering a different pattern, gain the following effects:\n- Deal +(missing HP percentage on self)% damage (max 100%)\n- Replace "Kumogiri" with "Rend Space"
   PL: Na początku trzeciej tury zakłada w slocie umiejętności ‘Postawę dobycia’ i używa jej powtarzalnie przez tę turę\n- Na początku tej tury zyskuje (25 + procent utraconego HP/2) efektu [SharpSensibility] (z zaokrągleniem w dół)\n- Jeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>przyjmie 1 cios umiejętnością E.G.O Grzesznika z podstawową wagą ataku 1, ‘Postawa Dobycia’ zostaje anulowana</u></b></mark></color> i działają poniższe efekty\n(każda umiejętność liczy się jako 1 cios)\n· [SharpSensibility] spada do 0\n· Wszystkie zasoby E.G.O +1\n· Zyskuje na następną turę: [Vulnerable] 5, a siła starcia ‘Kumogiri’ i ‘Cięcia przestrzeni’ -5\n- Potem powtarza się to co dwie tury, a <color=#ff6000><mark=#ff000040><b><u>z każdym powtórzeniem liczba ciosów potrzebnych do anulowania rośnie o 1 (maks. +3)</u></b></mark></color>\n\nPo turze z założoną ‘Postawą dobycia’ na początku następnej tury używa ‘Kumogiri’\n\nGdy w tej walce HP po raz pierwszy spadnie do 50% lub mniej, tura natychmiast się kończy,\na jeśli sojuszników z Klanu Kurokumo (poza tą jednostką i Junem) jest mniej niż pięciu, wzywa członkinie Klanu Kurokumo: wprawne i znużone, łącznie do pięciu (nowi wrogowie pojawiają się z 30 pkt Poczytalności)\n\nPo zmianie wzorca działają poniższe efekty\n- Zadawane obrażenia +(procent utraconego HP)% (maks. 100%)\n- ‘Kumogiri’ zmienia się w ‘Cięcie Przestrzeni’
48. [[podstawowe] Pasywka wroga [601305] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=601305].flavor
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [[podstawowe] Pasywka wroga [600405] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600405].flavor
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [[podstawowe] Pasywka wroga [600508] — opis] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 -15 미만으로 내려가지 않음\n- 정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below -15\n- At -15 SP, take Gloom damage from [Sinking] instead of losing SP\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies
   PL: W tej walce na Ricarda działają efekty:\n- Maks. HP +25%, znika jeden próg przełamania (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od umiejętności typu Uderzenie +50% (od umiejętności E.G.O: 100%)</u></b></mark></color>\n- Poczytalność nie spada poniżej -15\n- Przy Poczytalności -15 zamiast utraty Poczytalności od efektu [Sinking] otrzymuje obrażenia od Przygnębienia\n- Za każdym razem, gdy ginie sojusznik ze Środkowego Palca, minimalna i maksymalna szybkość Ricarda +1 (maks. po 3)\n- Przy użyciu ‘Wszyscy na Zbiórkę’ wzywa dodatkowo 2 sojuszników
51. [[podstawowe] Pasywka wroga [600508] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].flavor
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [[podstawowe] Pasywka wroga [600605] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600605].flavor
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [[podstawowe] Pasywka wroga [600101] — nazwa] 더욱 비울수록, 더욱 채워질 것이랍니다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].name
   limit: do 70 znaków
   EN: The more you empty, the more shall you beget.
   PL: Im bardziej się opróżnicie, tym pełniej zostaniecie napełnieni.
54. [[podstawowe] Pasywka wroga [600101] — opis] 전투 중 누적으로 자신의 [ChargeRouge] 횟수를 20 소모할 때마다 [ChargeRouge] 위력 1 얻음\n\n자신의 [ChargeRouge] 위력이 3/5 이상이면, 모든 스킬의 코인 위력 +1/+2
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: Gain 1 [ChargeRouge] Potency for every 20 cumulative [ChargeRouge] Count this unit consumes in this Encounter\n\nAt 3+/5+ [ChargeRouge] Potency, all Skills gain Coin Power +1/+2
   PL: Za każde łącznie 20 punktów licznika efektu [ChargeRouge] zużytych w walce zyskuje: [ChargeRouge] (moc +1)\n\nJeśli [ChargeRouge] na sobie ma moc co najmniej 3/5, moc monety wszystkich umiejętności +1/+2
55. [[podstawowe] Pasywka wroga [600101] — podsumowanie] 맥동 위력에 따라 코인 위력 증가
   źródło: Passives_Enemy-schema.json :: dataList[id=600101].summary
   limit: do 120 znaków
   EN: Gain Coin Power based on Pulsation Potency
   PL: Moc monety rośnie zależnie od mocy Pulsowania
56. [[podstawowe] Pasywka wroga [600102] — nazwa] 요람을 떠받치는 손
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].name
   limit: do 50 znaków
   EN: The Hand That Bears the Cradle
   PL: Dłoń podtrzymująca kołyskę
57. [[podstawowe] Pasywka wroga [600102] — opis] 2페이즈에서 특정 턴마다 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성하고 정신력 15 회복\n- 생성된 소맷자락[TabExplain] 부위는 [RougeManagerTentacle] 얻음\n- 소맷자락[TabExplain] 부위가 있으면, 흐트러짐 상태가 되지 않음\n- 소맷자락[TabExplain] 부위가 파괴될 때마다 가장 적은 무작위 E.G.O 자원 +2, 부위를 파괴한 대상의 정신력 10 회복\n\n소맷자락[TabExplain] 부위를 생성한 턴 종료 시 <color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위가 하나라도 남아 있으면</u></b></mark></color>, 다음 턴에 ‘디렉팅’ 사용\n- 남은 소맷자락[TabExplain] 부위는 ‘디렉팅’을 사용한 턴 종료 시 모두 사라짐\n\n<color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위를 모두 파괴했거나 ‘디렉팅’이 합에서 패배</u></b></mark></color>하면, 다음 턴에 공격 슬롯이 줄어듦\n- 소맷자락[TabExplain] 부위를 모두 파괴한 경우, 다음 턴 동안 [Vulnerable] 3, [Binding] 2 얻음
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TabExplain], [RougeManagerTentacle], [Vulnerable], [Binding]
   znaczenie tagów: [RougeManagerTentacle] = 소맷자락 / Trailing Sleeve; [Vulnerable] = 취약 / Fragile; [Binding] = 속박 / Bind
   EN: On certain turns during Phase 2, spawn 6 Le Rouge Signature Sleeve Hem Parts and heal 15 SP\n- The spawned Sleeve Hem Parts gain [RougeManagerTentacle]\n- This unit cannot be Staggered while any Sleeve Hem Part remains\n- Every time a Sleeve Hem Part is destroyed, gain 2 random least-owned E.G.O resources; the unit that destroyed the Part heals 10 SP\n\n<color=#ff6000><mark=#ff000040><b><u>If at least 1 Sleeve Hem Part remains</u></b></mark></color> at the end of the turn it was spawned, use "Directing" next turn\n- All remaining Sleeve Hem Parts disappear at the end of the turn this unit uses "Directing"\n\n<color=#ff6000><mark=#ff000040><b><u>If all Sleeve Hem Parts are destroyed or "Directing" loses a Clash</u></b></mark></color>, this unit's Slots are reduced next turn\n- If all Sleeve Hem Parts are destroyed, this unit gains 3 [Vulnerable] and 2 [Binding] next turn
   PL: W 2. fazie w określonych turach tworzy 6 części Rękaw Signature Le Rouge[TabExplain] i odzyskuje 15 pkt Poczytalności\n- Utworzone części Rękaw Signature[TabExplain] zyskują: [RougeManagerTentacle]\n- Dopóki istnieje część Rękaw Signature[TabExplain], nie ulega przełamaniu\n- Za każdą zniszczoną część Rękaw Signature[TabExplain]: +2 losowe najmniej zgromadzone zasoby E.G.O, a ten, kto ją zniszczył, odzyskuje 10 pkt Poczytalności\n\nJeśli na koniec tury, w której powstały, <color=#ff6000><mark=#ff000040><b><u>zostanie choć jedna część Rękaw Signature[TabExplain]</u></b></mark></color>, w następnej turze używa ‘Directing’\n- Pozostałe części Rękaw Signature[TabExplain] znikają na koniec tury z ‘Directing’\n\nJeśli <color=#ff6000><mark=#ff000040><b><u>wszystkie części Rękaw Signature[TabExplain] zostaną zniszczone lub ‘Directing’ przegra starcie</u></b></mark></color>, w następnej turze ubywa slotów ataku\n- Po zniszczeniu wszystkich części zyskuje na następną turę: [Vulnerable] 3, [Binding] 2
58. [[podstawowe] Pasywka wroga [600102] — podsumowanie] 르루주 시그니처 소맷자락[TabExplain] 부위가 남으면 다음 턴에 ‘디렉팅’ 사용\n소맷자락[TabExplain] 부위를 모두 파괴하면 다음 턴에 공격 슬롯 감소
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: Use "Directing" next turn if any Sleeve Hem Part remains\nSlots are reduced next turn if all Sleeve Hem Parts are destroyed
   PL: Jeśli zostaną części Rękaw Signature Le Rouge[TabExplain], w następnej turze ‘Directing’\nZniszczenie wszystkich[TabExplain]: w następnej turze mniej slotów ataku
59. [[podstawowe] Pasywka wroga [600102] — tekst klimatyczny] 브랜드는 생명과 같죠… 계속 돌봐주고 보살펴줘야 한답니다. 특히 이번처럼 새로운 방향성이 태어나려 할 때는요.
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].flavor
   limit: do 230 znaków
   EN: I like to think of a brand as a living thing. It needs a nurturing hand, someone to care for it—all the more so <b>now</b>, with a new direction about to draw its very first breath.
   PL: Marka jest jak żywa istota… Trzeba ją stale pielęgnować i doglądać. Zwłaszcza teraz, gdy rodzi się nowy kierunek.
60. [[podstawowe] Pasywka wroga [600103] — nazwa] 시즌 교체 공지
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].name
   limit: do 40 znaków
   EN: Seasonal Change Notice
   PL: Ogłoszenie o zmianie sezonu
61. [[podstawowe] Pasywka wroga [600103] — opis] 1페이즈 동안, 턴 시작 시 <color=#ff6000><mark=#ff000040><b><u>르루주 고위 스태프가 모두 사망한 상태</u></b></mark></color>이면, 이번 턴 동안 공격 슬롯이 줄어들고 턴 종료 시 르루주 고위 스태프 3명을 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)\n\n이번 전투에서 처음으로 체력이 70% 미만이 되었을 때 턴이 즉시 종료되고, 2페이즈로 전환\n- 전장의 르루주 고위 스태프가 모두 퇴장함\n\n2페이즈에서 처음으로 체력이 35% 미만이 되었을 때 턴이 즉시 종료되고, 다음 턴에 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성\n- 소맷자락[TabExplain] 부위를 생성한 턴에는 발동하지 않음
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TabExplain]
   EN: Turn Start: During Phase 1, <color=#ff6000><mark=#ff000040><b><u>if all Le Rouge Senior Staff have been defeated</u></b></mark></color>, this unit's Slots are reduced for the turn, and this unit summons 3 Le Rouge Senior Staff at Turn End (newly-summoned units enter the field with 30 SP)\n\nIf this unit's HP drops below 70% for the first time in this Encounter, immediately end the turn and enter Phase 2\n- All Le Rouge Senior Staff on the field leave the battlefield\n\nIf this unit's HP drops below 35% for the first time in Phase 2, immediately end the turn and spawn 6 Le Rouge Signature Sleeve Hem Parts next turn\n- This effect does not activate on the turn when Le Rouge Signature Sleeve Hem Parts have been spawned
   PL: W 1. fazie, jeśli na początku tury <color=#ff6000><mark=#ff000040><b><u>cały Starszy personel Le Rouge nie żyje</u></b></mark></color>, w tej turze ubywa slotów ataku, a na koniec tury przywołuje 3 jednostki: Starszy personel Le Rouge (nowi wrogowie pojawiają się z 30 pkt Poczytalności)\n\nGdy w tej walce HP po raz pierwszy spadnie poniżej 70%, tura natychmiast się kończy i zaczyna się 2. faza\n- Cały Starszy personel Le Rouge schodzi z pola walki\n\nGdy w 2. fazie HP po raz pierwszy spadnie poniżej 35%, tura natychmiast się kończy, a w następnej turze powstaje 6 części Rękaw Signature Le Rouge[TabExplain]\n- Nie aktywuje się w turze, w której powstały części Rękaw Signature[TabExplain]
62. [[podstawowe] Pasywka wroga [600103] — podsumowanie] 르루주 고위 스태프가 모두 사망하면 공격 슬롯 감소\n체력 70% 미만 시 2페이즈로 전환
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Slots are reduced if all Le Rouge Senior Staff are defeated\nEnter Phase 2 when HP drops below 70%
   PL: Gdy zginie cały Starszy personel Le Rouge, mniej slotów ataku\nPrzy HP poniżej 70% przechodzi w 2. fazę
63. [[podstawowe] Pasywka wroga [600103] — tekst klimatyczny] 이번 시즌은 끝났습니다. 이제부터 러프아웃 시즌입니다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].flavor
   limit: do 120 znaków
   EN: This season has taken its final bow. Our new season begins now with Rough-out fashion theme.
   PL: Ten sezon dobiegł końca. Od tej chwili mamy sezon Rough-out.
64. [[podstawowe] Pasywka wroga [600104] — nazwa] 도상구축
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].name
   limit: do 40 znaków
   EN: Schemacraft
   PL: Budowa schematu
65. [[podstawowe] Pasywka wroga [600104] — opis] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n르루주 시그니처 소맷자락[TabExplain] 부위가 공격 스킬 사용 시 정신력 5 회복
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [Sinking], [TabExplain]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [Sinking] = 침잠 / Sinking
   EN: Apply the [PanicChangeLock] effect\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nWhen the Le Rouge Signature Sleeve Hem Part uses an Attack Skill, heal 5 SP
   PL: Działa efekt [PanicChangeLock],\na Poczytalność nie spada poniżej -15\nPrzy Poczytalności -15 zamiast utraty Poczytalności od efektu [Sinking] otrzymuje obrażenia od Przygnębienia\n\nGdy część Rękaw Signature Le Rouge[TabExplain] używa umiejętności ataku, odzyskuje 5 pkt Poczytalności
66. [[podstawowe] Pasywka wroga [600104] — tekst klimatyczny] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].flavor
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [[podstawowe] Pasywka wroga [600301] — nazwa] 느린 목을 노리는 낫
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].name
   limit: do 40 znaków
   EN: The Sickle Seeks the Slow
   PL: Sierp szuka powolnych szyj
68. [[podstawowe] Pasywka wroga [600301] — opis] 자신보다 속도가 느린 대상을 우선으로 지정\n스킬 사용 시 대상보다 속도가 빠르면, 대상과 자신의 속도 차이만큼 공격 레벨 증가\n턴 시작 시 자신의 [ChargeRouge] 위력이 2 이상, [ChargeRouge] 횟수가 10 이상이면, 강력한 스킬을 사용
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRouge]
   znaczenie tagów: [ChargeRouge] = 맥동 / Pulsation
   EN: Prioritize targets with slower Speed than self\n\nOn Skill Use, if this unit's Speed is faster than the target's, gain Offense Level equal to the Speed difference\n\nTurn Start: At 2+ [ChargeRouge] Potency and 10+ [ChargeRouge] Count, use a powerful Skill
   PL: Najpierw wskazuje cele wolniejsze od siebie\nJeśli przy użyciu umiejętności jest szybsza od celu, poziom ataku rośnie o różnicę szybkości\nJeśli na początku tury [ChargeRouge] na sobie ma moc co najmniej 2 i licznik co najmniej 10, używa potężnej umiejętności
69. [[podstawowe] Pasywka wroga [600301] — tekst klimatyczny] 맥동하는 포식자는 느린 목을 노리고, 그 차이만큼 치명적인 피해를 가한다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600301].flavor
   limit: do 180 znaków
   EN: Pulsating predators pursue the slow prey, seeking to sink their fangs into the neck. Their fatality is determined by the speed differential.
   PL: Pulsujący drapieżca celuje w powolne karki i tym dotkliwiej rani, im większa różnica.

## [refraction6] Pasywka wroga: Passives_Abnormality_Refraction6
- plik gry: `Passives_Abnormality_Refraction6.json`

70. [[refraction6] Pasywka wroga [955301] — opis] 턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955301].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [ObservedPerson], [Vibration]
   znaczenie tagów: [ObservedPerson] = 피관찰자 / Subject of Observation; [Vibration] = 진동 / Tremor
   EN: Turn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Na początku tury nakłada na cele bez efektu [ObservedPerson]: [ObservedPerson] 1\n\nZa każde 10 punktów efektu [ObservedPerson] celu moc i licznik efektu [Vibration] nakładane umiejętnościami +1 (maks. 3)
