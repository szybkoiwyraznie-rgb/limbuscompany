# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część h) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c9p1] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c9p1
- grupa rozdziału/trybu: `a1c9p1` · plik: `Skills_Abnormality-a1c9p1.json`

1. [Umiejętność wroga [130601] (ulepszenie 1) — nazwa] 팔레르모 스파다
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130601].levelList[level=1].name
   limit: do 40 znaków
   EN: La Spada di Palermo
   PL: La Spada di Palermo
2. [Umiejętność wroga [130601] (ulepszenie 1) — opis] 대상의 [Vibration]이 6 이상이면, 합 위력 + 1
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If target has 6+ [Vibration], Clash Power +1
   PL: Jeśli [Vibration] celu wynosi co najmniej 6: siła starcia +1
3. [Umiejętność wroga [130601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
4. [Umiejętność wroga [130601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Umiejętność wroga [130602] (ulepszenie 1) — nazwa] 콜피 소타니
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].name
   limit: do 40 znaków
   EN: Colpi Sottani
   PL: Colpi Sottani
6. [Umiejętność wroga [130602] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당, 기본 위력 + 1 (최대 2)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Vibration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: Base Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)
   PL: Za każde 4 pkt sumy [Combustion] i [Vibration] celu: moc bazowa +1 (maks. 2)
7. [Umiejętność wroga [130602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가.
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2).
8. [Umiejętność wroga [130602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2, [Combustion] (licznik +2)
9. [Umiejętność wroga [130602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
10. [Umiejętność wroga [130602] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [Umiejętność wroga [130602] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130602].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
12. [Umiejętność wroga [130603] (ulepszenie 1) — nazwa] 카치아토레
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].name
   limit: do 40 znaków
   EN: Il Cacciatore
   PL: Il Cacciatore
13. [Umiejętność wroga [130603] (ulepszenie 1) — opis] 대상의 [Combustion]과 [Vibration]의 합 4당, 코인 위력 + 1 (최대 2)\n\n[WhenUse] 대상에게 [DuelEdge]가 있다면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [WhenUse], [DuelEdge], [SuperCoin]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [DuelEdge] = 결투 고조 / The Duel Escalates; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Coin Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n\n[WhenUse] If target has [DuelEdge], convert all Coins on this Skill to [SuperCoin]s
   PL: Za każde 4 pkt sumy [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)\n\n[WhenUse] Jeśli cel ma efekt [DuelEdge], wszystkie monety tej umiejętności zmieniają się w: [SuperCoin]
14. [Umiejętność wroga [130603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Umiejętność wroga [130603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność wroga [130603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [FusionVibration]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [FusionVibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [OnSucceedAttack] Trigger [FusionVibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [FusionVibration] (nowy rodzaj: [VibrationIgnition])
17. [Umiejętność wroga [130603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność wroga [130603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Agility]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttackHead] Gain 2 [Agility] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: [Agility] 2
19. [Umiejętność wroga [130604] (ulepszenie 1) — nazwa] 세치오나투라 디 체르보
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].name
   limit: do 40 znaków
   EN: Sezionatura di Cervo
   PL: Sezionatura di Cervo
20. [Umiejętność wroga [130604] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n\n이번 턴동안 <color=#ff6000><mark color=#ff000040><b><u>합 패배한 공격 스킬</color></mark></b></u> 1당, 최종 위력 -2, 가중치 -1\n(가중치 최소 1 이하로 내려가지 않음)\n\n[DefeatDuel] 피해량 90% 감소, 해당 피해로 흐트러짐이 발생하지 않음\n[DefeatDuel] 정신력 15 감소, 다음 턴 공격 레벨 감소 6 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [CantChangeTarget], [DefeatDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [CantChangeTarget]\nCannot be Staggered before using this Skill\n\nFor <color=#ff6000><mark color=#ff000040><b><u>every Attack Skill of this unit that lost a Clash this turn</color></mark></b></u>, Final Power -2 and Atk Weight -1\n(Min. Atk Weight: 1)\n\n[DefeatDuel] Deal -90% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Lose 15 SP; next turn, gain 6 Offense Level Down
   PL: [CantChangeTarget]\nPrzed użyciem tej umiejętności nie dochodzi do przełamania\n\nW tej turze za każdą <color=#ff6000><mark color=#ff000040><b><u>umiejętność ataku po przegranym starciu</color></mark></b></u>: moc końcowa -2, waga ataku -1\n(min. waga ataku: 1)\n\n[DefeatDuel] Obrażenia -90%, a te obrażenia nie wywołują przełamania\n[DefeatDuel] Poczytalność -15, w następnej turze zyskuje Spadek Poziomu Ataku 6
21. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
22. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 2, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [FusionVibration]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationIgnition], [FusionVibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [FusionVibration] into [VibrationIgnition]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [FusionVibration] (nowy rodzaj: [VibrationIgnition])
28. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
30. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność wroga [130604] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność wroga [130605] (ulepszenie 1) — nazwa] 검끝 재기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130605].levelList[level=1].name
   limit: do 40 znaków
   EN: Measuring Blade Reach
   PL: Mierzenie zasięgu ostrza
33. [Umiejętność wroga [130605] (ulepszenie 1) — opis] [DuelCounter]\n대상의 [DuelEdge]가 2 이상이면 피해량 +30%\n\n[WinDuel] 대상에게 [DuelEdge] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [DuelEdge], [WinDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DuelEdge] = 결투 고조 / The Duel Escalates; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\nIf target has 2+ [DuelEdge], deal +30% damage\n\n[WinDuel] Inflict 1 [DuelEdge]
   PL: [DuelCounter]\nJeśli [DuelEdge] celu wynosi co najmniej 2: obrażenia +30%\n\n[WinDuel] Nakłada: [DuelEdge] 1
34. [Umiejętność wroga [130605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność wroga [130605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [130701] (ulepszenie 1) — nazwa] 허무의 열매
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130701].levelList[level=1].name
   limit: do 40 znaków
   EN: Vain Fruit
   PL: Owoc marności
37. [Umiejętność wroga [130701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
38. [Umiejętność wroga [130702] (ulepszenie 1) — nazwa] 백설을 데려와라.
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130702].levelList[level=1].name
   limit: do 40 znaków
   EN: Bring Me Snow White.
   PL: Przyprowadźcie mi Królewnę Śnieżkę.
39. [Umiejętność wroga [130702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합이 5 이상이면 기본 위력 +5\n[WhenUse] 자신이 [HowDareYouApple]를 보유 중이면, 공격 가중치 +2
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130702].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Burst], [HowDareYouApple]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [HowDareYouApple] = 감히…! / The Audacity...!
   EN: [WhenUse] At 5+ ([Laceration] + [Burst]) on target, Base Power +5\n[WhenUse] If this unit has [HowDareYouApple], gain +2 Atk Weight
   PL: [WhenUse] Jeśli suma [Laceration] i [Burst] celu wynosi co najmniej 5: moc bazowa +5\n[WhenUse] Jeśli ma efekt [HowDareYouApple]: waga ataku +2
40. [Umiejętność wroga [130702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신 피해 10
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 10 pkt obrażeń Poczytalności
41. [Umiejętność wroga [130703] (ulepszenie 1) — nazwa] 감히 무엄하구나!
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].name
   limit: do 40 znaków
   EN: Such Insolence!
   PL: Cóż za zuchwałość!
42. [Umiejętność wroga [130703] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 코인 위력 +2 (최대 4)\n[WhenUse] 자신이 [HowDareYouApple]를 보유 중이면, 공격 가중치 +2\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [Burst], [HowDareYouApple], [DefeatDuel], [Paralysis]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [HowDareYouApple] = 감히…! / The Audacity...!; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: [WhenUse] Coin Power +2 for every 4 ([Laceration] + [Burst]) on target (max 4)\n[WhenUse] If this unit has [HowDareYouApple], gain +2 Atk Weight\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [WhenUse] Za każde 4 pkt sumy [Laceration] i [Burst] celu: moc monety +2 (maks. 4)\n[WhenUse] Jeśli ma efekt [HowDareYouApple]: waga ataku +2\n[DefeatDuel] Działają poniższe efekty:\n- Zyskuje: [Paralysis] 2\n- Obrażenia -80%\n- Ta umiejętność nie przełamuje celu\n- Nie wywołuje efektu [Burst] celu
43. [Umiejętność wroga [130703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność wroga [130703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
45. [Umiejętność wroga [130703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność wroga [130703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 정신 피해 5
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność wroga [130704] (ulepszenie 1) — nazwa] 조금만 더...
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130704].levelList[level=1].name
   limit: do 40 znaków
   EN: Just a Little More...
   PL: Jeszcze trochę…
48. [Umiejętność wroga [130705] (ulepszenie 1) — nazwa] 불신
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].name
   limit: do 40 znaków
   EN: Distrust
   PL: Nieufność
49. [Umiejętność wroga [130705] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 3당 코인 위력 +2 (최대 4)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] Coin Power +2 for every 3 ([Laceration] + [Burst]) on target (max 4)
   PL: [WhenUse] Za każde 3 pkt sumy [Laceration] i [Burst] celu: moc monety +2 (maks. 4)
50. [Umiejętność wroga [130705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
51. [Umiejętność wroga [130705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
52. [Umiejętność wroga [130705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
53. [Umiejętność wroga [130705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
54. [Umiejętność wroga [130706] (ulepszenie 1) — nazwa] 빛바랜 줄기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130706].levelList[level=1].name
   limit: do 40 znaków
   EN: Pale Stem
   PL: Wyblakła łodyga
55. [Umiejętność wroga [130706] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 최종 위력 +3 (최대 6)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] Final Power +3 for every 4 ([Laceration] + [Burst]) on target (max 6)
   PL: [WhenUse] Za każde 4 pkt sumy [Laceration] i [Burst] celu: moc końcowa +3 (maks. 6)
56. [Umiejętność wroga [130706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [130706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [130707] (ulepszenie 1) — nazwa] 가시 줄기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130707].levelList[level=1].name
   limit: do 40 znaków
   EN: Thorny Stem
   PL: Ciernista łodyga
59. [Umiejętność wroga [130707] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 최종 위력 +3 (최대 6)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130707].levelList[level=1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [130707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność wroga [130707] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130707].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Umiejętność wroga [130708] (ulepszenie 1) — nazwa] 모두의 아픔
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130708].levelList[level=1].name
   limit: do 40 znaków
   EN: Shared Pain
   PL: Ból wszystkich
63. [Umiejętność wroga [130708] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 최종 위력 +3 (최대 6)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130708].levelList[level=1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Umiejętność wroga [130708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [130708] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130708].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 3
66. [Umiejętność wroga [130709] (ulepszenie 1) — nazwa] 뿌리 가시
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].name
   limit: do 40 znaków
   EN: Root Spike
   PL: Korzeniowy kolec
67. [Umiejętność wroga [130709] (ulepszenie 1) — opis] [DefeatDuel] 아래 효과 적용\n- [Paralysis] 1 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [Paralysis], [Burst]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [Burst] = 파열 / Rupture
   EN: [DefeatDuel] Gain the following effects:\n- Gain 1 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [DefeatDuel] Działają poniższe efekty:\n- Zyskuje: [Paralysis] 1\n- Obrażenia -80%\n- Ta umiejętność nie przełamuje celu\n- Nie wywołuje efektu [Burst] celu
68. [Umiejętność wroga [130709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Umiejętność wroga [130709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Laceration] 횟수 5 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +5 [Laceration] Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Laceration] (licznik +5)
70. [Umiejętność wroga [130709] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 부정적인 효과 위력의 합 만큼 [Laceration] 혹은 [Burst] 부여 (최대 부여량 30)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict (sum of potency from all negative effects on target) [Laceration] or [Burst] (max 30)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada efekt [Laceration] lub [Burst] o wartości sumy mocy negatywnych efektów celu (maks. 30)
71. [Umiejętność wroga [130711] (ulepszenie 1) — nazwa] 질투하는 뿌리
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130711].levelList[level=1].name
   limit: do 40 znaków
   EN: Envying Roots
   PL: Zazdrosne korzenie
72. [Umiejętność wroga [130711] (ulepszenie 1) — opis] 이 스킬은 피해를 주지 않음\n[WhenUse] 자신의 [HowDareYouApple]를 전부 소모하여, 소모한만큼 코인을 재사용함 (최대 4회)\n[DefeatDuel] 이 스킬로 [Burst] 효과를 발동하지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130711].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [HowDareYouApple], [DefeatDuel], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [HowDareYouApple] = 감히…! / The Audacity...!; [DefeatDuel] = [합 패배] / [Clash Lose]; [Burst] = 파열 / Rupture
   EN: This Skill does not deal damage\n[WhenUse] Consume all [HowDareYouApple] on self and Reuse its Coins by [HowDareYouApple] Stack consumed (max 4)\n[DefeatDuel] This Skill does not activate [Burst] on target
   PL: Ta umiejętność nie zadaje obrażeń\n[WhenUse] Zużywa cały efekt [HowDareYouApple] i ponownie używa monety tyle razy, ile zużyto (maks. 4 razy)\n[DefeatDuel] Ta umiejętność nie wywołuje efektu [Burst]
73. [Umiejętność wroga [130711] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Umiejętność wroga [130711] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130711].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +2)
75. [Umiejętność wroga [130711] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130711].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +2)
76. [Umiejętność wroga [130712] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130712].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Roots
   PL: Wwiercające się korzenie
77. [Umiejętność wroga [130712] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 합 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130712].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: [WhenUse] Clash Power +1 for every 4 ([Laceration] + [Burst]) on target (max 2)
   PL: [WhenUse] Za każde 4 pkt sumy [Laceration] i [Burst] celu: siła starcia +1 (maks. 2)
78. [Umiejętność wroga [130712] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130712].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [130713] (ulepszenie 1) — nazwa] 허무의 열매
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130713].levelList[level=1].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność wroga [131901] (ulepszenie 1) — nazwa] 도축 - 갈비뼈
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131901].levelList[level=1].name
   limit: do 40 znaków
   EN: Butcher - Ribs
   PL: Ubój - żebra
81. [Umiejętność wroga [131901] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
82. [Umiejętność wroga [131901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność wroga [131901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
84. [Umiejętność wroga [131901] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131901].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 1
85. [Umiejętność wroga [131902] (ulepszenie 1) — nazwa] 회전분쇄
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131902].levelList[level=1].name
   limit: do 40 znaków
   EN: Rotator Crush
   PL: Obrotowe zmiażdżenie
86. [Umiejętność wroga [131902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131902].levelList[level=1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność wroga [131902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
88. [Umiejętność wroga [131902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
89. [Umiejętność wroga [131902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1
90. [Umiejętność wroga [131903] (ulepszenie 1) — nazwa] 힘줄파열
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].name
   limit: do 40 znaków
   EN: Tendon Tear
   PL: Zerwanie ścięgien
91. [Umiejętność wroga [131903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 2)
   PL: [WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc monety +1 (maks. 2)
92. [Umiejętność wroga [131903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
93. [Umiejętność wroga [131903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
94. [Umiejętność wroga [131903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultReduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultReduction] = 위력 감소 / Power Down
   EN: [OnSucceedAttack] Inflict 1 [ResultReduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ResultReduction] 1
95. [Umiejętność wroga [131903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultEnhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [OnSucceedAttack] Gain 1 [ResultEnhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [ResultEnhancement] 1
96. [Umiejętność wroga [131904] (ulepszenie 1) — nazwa] 파시아가 굶주렸어
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].name
   limit: do 40 znaków
   EN: Fascia Hungers
   PL: Fascia głoduje
97. [Umiejętność wroga [131904] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
98. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
100. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
102. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 5 SP damage
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
104. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5 SP on self
   PL: [OnSucceedAttack] Odzyskuje 5 pkt Poczytalności
105. [Umiejętność wroga [131904] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [HumanFleshTheRings] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131904].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HumanFleshTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HumanFleshTheRings] = 생체 재료 / Corpus Ingredient
   EN: [OnSucceedAttack] Gain 1 [HumanFleshTheRings]
   PL: [OnSucceedAttack] Zyskuje: [HumanFleshTheRings] 1
106. [Umiejętność wroga [131905] (ulepszenie 1) — nazwa] 억압당한 육체
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].name
   limit: do 40 znaków
   EN: Repressed Flesh
   PL: Stłamszone ciało
107. [Umiejętność wroga [131905] (ulepszenie 1) — opis] 이 스킬을 장착한 턴에 아래의 효과가 적용됨\n- 이 스킬 사용 전까지 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [UnsteadyTheRings] 1 얻음 (적 스킬당 1회, E.G.O 스킬 포함)\n- ‘아이언메이든[TabExplain]- 가시’ 효과가 발동되지 않음\n- 이 스킬 사용 전까지 흐트러짐 상태가 되지 않음\n\n이 스킬로 대상 처치 시, 정신력 15 회복\n[WhenUse] 대상의 [Laceration] 4당 코인 위력 +1 (최대 4)\n[WhenUse] 대상의 [Laceration] 2당 피해량 +10% (최대 100%)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [UnsteadyTheRings], [TabExplain], [WhenUse], [Laceration], [DefeatDuel], [EndSkill], [BoneBladeTheRings]
   znaczenie tagów: [UnsteadyTheRings] = 심하게 울리는 갑주 / Impact-rattled Armor; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [BoneBladeTheRings] = 작품명: 파시아 / Artwork: Fascia
   EN: During the turn this unit has this Skill equipped, gain the following effects:\n- <color=#ff6000><mark=#ff000040><b><u>When hit by Attack Skills</u></b></mark></color> before using this Skill, gain 1 [UnsteadyTheRings] (once per enemy Skill; including E.G.O Skills)\n- Does not trigger the effects of "Iron Maiden[TabExplain] - Spikes" Passive\n- This unit cannot be Staggered before using this Skill\n\nOn Kill with this Skill: heal 15 SP\n[WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 4)\n[WhenUse] Deal +10% damage for every 2 [Laceration] on target (max 100%)\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Lose [BoneBladeTheRings]
   PL: W turze, w której ta umiejętność jest wyposażona, działają poniższe efekty:\n- Przed jej użyciem <color=#ff6000><mark=#ff000040><b><u>po trafieniu umiejętnością ataku</u></b></mark></color> zyskuje: [UnsteadyTheRings] 1 (1 raz na umiejętność wroga, także E.G.O)\n- Efekt ‘Iron Maiden[TabExplain] - Kolce’ nie działa\n- Przed użyciem tej umiejętności nie dochodzi do przełamania\n\nPo zabiciu celu tą umiejętnością odzyskuje 15 pkt Poczytalności\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc monety +1 (maks. 4)\n[WhenUse] Za każde 2 pkt efektu [Laceration] celu: obrażenia +10% (maks. 100%)\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [BoneBladeTheRings]: efekt zanika
108. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
113. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
116. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp] 1
117. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 1
119. [Umiejętność wroga [131905] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [131906] (ulepszenie 1) — nazwa] 전시회 준비
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131906].levelList[level=1].name
   limit: do 40 znaków
   EN: Exhibition Arrangements
   PL: Przygotowania do wystawy
121. [Umiejętność wroga [131906] (ulepszenie 1) — opis] [StartBattle] 공격 스킬로 피격시, 공격자의 [Laceration] 횟수 1 증가 (E.G.O 스킬 포함)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131906].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] When hit by Attack Skills, inflict +1 [Laceration] Count on the attacker (including E.G.O Skills)
   PL: [StartBattle] Po trafieniu umiejętnością ataku: [Laceration] atakującego: licznik +1 (także E.G.O)
122. [Umiejętność wroga [131907] (ulepszenie 1) — nazwa] 철의 장막
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131907].levelList[level=1].name
   limit: do 40 znaków
   EN: Iron Curtain
   PL: Żelazna kurtyna
123. [Umiejętność wroga [131907] (ulepszenie 1) — opis] 이번 턴에 ‘아이언메이든[TabExplain]- 가시’ 효과로 <color=#ff6000><mark=#ff000040><b><u>적에게 주는 피해량 20배 증가</u></b></mark></color> (이 효과는 상쇄로 인하여 해제되지 않음)\n[StartBattle] 공격 스킬로 피격시, 공격자의 [Laceration] 횟수 1 증가 (E.G.O 스킬 포함)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131907].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TabExplain], [StartBattle], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed
   EN: <color=#ff6000><mark=#ff000040><b><u>Multiply the damage from the "Iron Maiden[TabExplain] - Spikes" Passive by 20</u></b></mark></color> (this effect cannot be disabled by Offsetting this Skill)\n[StartBattle] When hit by Attack Skills, inflict +1 [Laceration] Count against the attacker (including E.G.O Skills)
   PL: W tej turze efekt ‘Iron Maiden[TabExplain] - Kolce’ <color=#ff6000><mark=#ff000040><b><u>zwiększa obrażenia zadawane wrogom 20 razy</u></b></mark></color> (tego efektu nie usuwa kompensacja)\n[StartBattle] Po trafieniu umiejętnością ataku: [Laceration] atakującego: licznik +1 (także E.G.O)
124. [Umiejętność wroga [131801] (ulepszenie 1) — nazwa] 회[回]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131801].levelList[level=1].name
   limit: do 40 znaków
   EN: Swerve [回]
   PL: Zwrot
125. [Umiejętność wroga [131801] (ulepszenie 1) — opis] [StartBattle] [Breath] 8 얻음\n- 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 있으면 이 효과로 얻는 [Breath] 위력 4 감소\n\n[OnSucceedEvade] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131801].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Breath], [OnSucceedEvade]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [StartBattle] Gain 8 [Breath]\n- If the Skill Slot using this Skill is a main target of an Attack Skill, gain 4 fewer [Breath] Potency from this effect\n\n[OnSucceedEvade] Gain 1 [Breath]
   PL: [StartBattle] Zyskuje: [Breath] 8\n- Jeśli slot z tą umiejętnością jest głównym celem umiejętności ataku, zyskiwana tym efektem moc [Breath] -4\n\n[OnSucceedEvade] Zyskuje: [Breath] 1
126. [Umiejętność wroga [131802] (ulepszenie 1) — nazwa] 수[守]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131802].levelList[level=1].name
   limit: do 40 znaków
   EN: Defend [守]
   PL: Obrona
127. [Umiejętność wroga [131802] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 자신의 [Breath] 횟수 4 증가\n- 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 있으면 이 효과로 얻는 [Breath] 횟수 2 감소\n\n[WinDuel] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131802].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [Breath], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[StartBattle] Gain +4 [Breath] Count\n- If the Skill Slot using this Skill is a main target of an Attack Skill, gain 2 fewer [Breath] Count from this effect\n\n[WinDuel] Gain +1 [Breath] Count
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [Breath] (licznik +4)\n- Jeśli slot z tą umiejętnością jest głównym celem umiejętności ataku, zyskiwany tym efektem licznik [Breath] -2\n\n[WinDuel] Zyskuje: [Breath] (licznik +1)
128. [Umiejętność wroga [131802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [131803] (ulepszenie 1) — nazwa] 반[反]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131803].levelList[level=1].name
   limit: do 40 znaków
   EN: Reflect [反]
   PL: Odbicie
130. [Umiejętność wroga [131803] (ulepszenie 1) — opis] [DuelCounter]\n[DefeatDuel] 자신의 [Breath] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [DefeatDuel], [Breath]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Breath] = 호흡 / Poise
   EN: [DuelCounter]\n[DefeatDuel] Lose 1 [Breath] Count
   PL: [DuelCounter]\n[DefeatDuel] [Breath] na sobie: licznik -1
131. [Umiejętność wroga [131803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +2)
132. [Umiejętność wroga [131804] (ulepszenie 1) — nazwa] 무명섬[無名閃]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131804].levelList[level=1].name
   limit: do 40 znaków
   EN: Unnamed Cut [無名閃]
   PL: Bezimienne cięcie
133. [Umiejętność wroga [131804] (ulepszenie 1) — moneta 1, efekt 1 — opis] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +50% Damage on Critical Hit
   PL: Obrażenia krytyczne +50%
134. [Umiejętność wroga [131805] (ulepszenie 1) — nazwa] 연쇄참[連鎖斬]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131805].levelList[level=1].name
   limit: do 40 znaków
   EN: Chainslash [連鎖斬]
   PL: Łańcuchowe cięcie
135. [Umiejętność wroga [131805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [OnSucceedAttack] Inflict 1 [SlashTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashTakeDamageUp] 1
136. [Umiejętność wroga [131807] (ulepszenie 1) — nazwa] 낙성일살[落星一殺]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].name
   limit: do 40 znaków
   EN: Fallstar Slayer [落星一殺]
   PL: Cios spadającej gwiazdy
137. [Umiejętność wroga [131807] (ulepszenie 1) — opis] 속도에 관계없이 이 스킬과 합을 할 수 있음\n자신의 [DicipleLittleFinger] 1 당 피해량 +1%\n[WhenUse] 자신의 [DicipleLittleFinger] 10 당 코인 위력 +1\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [DicipleLittleFinger], [WhenUse], [DefeatDuel]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed\nDeal +1% damage for every [DicipleLittleFinger] on self\n[WhenUse] Coin Power +1 for every 10 [DicipleLittleFinger] on self\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Można wejść w starcie z tą umiejętnością bez względu na szybkość\nObrażenia +1% za każdy punkt efektu [DicipleLittleFinger] na sobie\n[WhenUse] Za każde 10 pkt efektu [DicipleLittleFinger] na sobie: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
138. [Umiejętność wroga [131807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność wroga [131807] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność wroga [131807] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량만큼 참격 피해
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal Slash damage equal to this Coin's final damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Cięcia równe obrażeniom końcowym tej monety
141. [Umiejętność wroga [131808] (ulepszenie 1) — nazwa] 수세[收勢]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131808].levelList[level=1].name
   limit: do 40 znaków
   EN: Retreat Form [收勢]
   PL: Forma odwrotu
142. [Umiejętność wroga [131808] (ulepszenie 1) — opis] [StartBattle] (자신의 [DicipleLittleFinger] x 10)만큼 보호막 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131808].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [DicipleLittleFinger]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: [StartBattle] Gain 10 x ([DicipleLittleFinger] Count on self) Shield HP
   PL: [StartBattle] Zyskuje ([DicipleLittleFinger] na sobie x 10) pkt Tarczy
143. [Umiejętność wroga [131809] (ulepszenie 1) — nazwa] 이격[二擊]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131809].levelList[level=1].name
   limit: do 40 znaków
   EN: Twinstrike [二擊]
   PL: Dwa ciosy
144. [Umiejętność wroga [131809] (ulepszenie 1) — opis] [WinDuel] [DicipleLittleFinger] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131809].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [DicipleLittleFinger]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: [WinDuel] Gain 1 [DicipleLittleFinger]
   PL: [WinDuel] Zyskuje: [DicipleLittleFinger] 1
145. [Umiejętność wroga [131809] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131809].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
146. [Umiejętność wroga [131809] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131809].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
147. [Umiejętność wroga [131810] (ulepszenie 1) — nazwa] 삼격[三擊]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131810].levelList[level=1].name
   limit: do 40 znaków
   EN: Triplestrike [三擊]
   PL: Trzy ciosy
148. [Umiejętność wroga [131810] (ulepszenie 1) — opis] [WinDuel] [DicipleLittleFinger] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131810].levelList[level=1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [131810] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131810].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność wroga [131810] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131810].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
151. [Umiejętność wroga [131810] (ulepszenie 1) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131810].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% Damage on Critical Hit
   PL: Obrażenia krytyczne +30%
152. [Umiejętność wroga [130801] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130801].levelList[level=1].name
   limit: do 40 znaków
   EN: Snagged Lure
   PL: Połknięta przynęta
153. [Umiejętność wroga [130801] (ulepszenie 1) — opis] [CantDuel]\n[FairyCharm]에 걸린 수감자를 우선으로 지정\n공격 가중치가 [FairyCharm]에 걸린 수감자 수만큼 적용됨
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130801].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [FairyCharm]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [FairyCharm] = 매혹 / Charmed
   EN: [CantDuel]\nPrioritizes Sinners who are [FairyCharm]\nThis Skill's Atk Weight = Number of Sinners who are [FairyCharm]
   PL: [CantDuel]\nWybiera najpierw Grzeszników z efektem [FairyCharm]\nWaga ataku równa liczbie Grzeszników z efektem [FairyCharm]
154. [Umiejętność wroga [130801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
155. [Umiejętność wroga [130801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [130801] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 15 회복
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130801].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core, Body heals 15 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 15 pkt HP
157. [Umiejętność wroga [130802] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130802].levelList[level=1].name
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność wroga [130802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [130802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność wroga [130803] (ulepszenie 1) — nazwa] 확산하는 뿌리
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130803].levelList[level=1].name
   limit: do 40 znaków
   EN: Expanding Roots
   PL: Rozrastające się korzenie
161. [Umiejętność wroga [130803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
162. [Umiejętność wroga [130803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
163. [Umiejętność wroga [130804] (ulepszenie 1) — nazwa] 침식하는 줄기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130804].levelList[level=1].name
   limit: do 40 znaków
   EN: Infusing Stems
   PL: Przenikające łodygi
164. [Umiejętność wroga [130804] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130804].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [130804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]\n[OnSucceedAttack] 대상의 [Burst] 수치당 피해량 +5% (최대 100%)
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [SuperCoin], [OnSucceedAttack], [Burst]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [SuperCoin]\n[OnSucceedAttack] Deal +5% damage for every [Burst] on target (max 100%)
   PL: [SuperCoin]\n[OnSucceedAttack] Obrażenia +5% za każdy punkt efektu [Burst] celu (maks. 100%)
166. [Umiejętność wroga [130805] (ulepszenie 1) — nazwa] 드러난 심연
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130805].levelList[level=1].name
   limit: do 40 znaków
   EN: Uncovered Abyss
   PL: Odsłonięta otchłań
167. [Umiejętność wroga [130805] (ulepszenie 1) — opis] 대상의 [Burst]이 5이상이면, 피해량 +100%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130805].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [DefeatDuel]
   znaczenie tagów: [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has 5+ [Burst], deal +100% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Burst] celu wynosi co najmniej 5: obrażenia +100%\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
168. [Umiejętność wroga [130805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [130806] (ulepszenie 1) — nazwa] 매혹된 자아
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130806].levelList[level=1].name
   limit: do 40 znaków
   EN: Charmed Consciousness
   PL: Oczarowana jaźń
170. [Umiejętność wroga [130806] (ulepszenie 1) — opis] 요정 초롱을 공격할 때 피해가 0으로 적용됨
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130806].levelList[level=1].desc
   limit: do 120 znaków
   EN: Attacking Faelantern deals 0 damage
   PL: Przy ataku na Wróżkowa Latarnia obrażenia wynoszą 0
171. [Umiejętność wroga [130807] (ulepszenie 1) — nazwa] 걸려든 미끼
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].name
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [130807] (ulepszenie 1) — opis] [CantDuel]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[FairyCharm]에 걸린 수감자를 우선으로 지정\n공격 가중치가 [FairyCharm]에 걸린 수감자 수만큼 적용됨
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [FairyCharm]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [FairyCharm] = 매혹 / Charmed
   EN: [CantDuel]\nCannot be Staggered before using this Skill\nPrioritizes Sinners who are [FairyCharm]\nThis Skill's Atk Weight = Number of Sinners who are [FairyCharm]
   PL: [CantDuel]\nPrzed użyciem tej umiejętności nie dochodzi do przełamania\nWybiera najpierw Grzeszników z efektem [FairyCharm]\nWaga ataku równa liczbie Grzeszników z efektem [FairyCharm]
173. [Umiejętność wroga [130807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여, [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 3 (licznik +3)
174. [Umiejętność wroga [130807] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +3)
175. [Umiejętność wroga [130807] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 본체, 몸통 체력 30 회복
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core and Body heal 30 HP
   PL: [OnSucceedAttack] Korpus i Tułów odzyskują po 30 pkt HP
176. [Umiejętność wroga [130901] (ulepszenie 1) — nazwa] 차원 베기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130901].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Slice
   PL: Przecięcie wymiaru
177. [Umiejętność wroga [130901] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +3 [Charge] Count\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +3)\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
178. [Umiejętność wroga [130901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność wroga [130902] (ulepszenie 1) — nazwa] 연속 차원 베기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130902].levelList[level=1].name
   limit: do 50 znaków
   EN: Consecutive Dimensional Slice
   PL: Seria przecięć wymiaru
180. [Umiejętność wroga [130902] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 3 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130902].levelList[level=1].desc
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność wroga [130902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 3 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 3
182. [Umiejętność wroga [130902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność wroga [130903] (ulepszenie 1) — nazwa] 부산물 뱉기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130903].levelList[level=1].name
   limit: do 40 znaków
   EN: Discharge Byproducts
   PL: Wyplucie produktów ubocznych
184. [Umiejętność wroga [130903] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 4 증가\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain +4 [Charge] Count\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +4)\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
185. [Umiejętność wroga [130903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Umiejętność wroga [130904] (ulepszenie 1) — nazwa] 공간 절단
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].name
   limit: do 40 znaków
   EN: Rip Space
   PL: Rozdarcie przestrzeni
187. [Umiejętność wroga [130904] (ulepszenie 1) — opis] [Charge] 횟수가 10 이상이면, [Charge] 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n[Charge] 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80%\n이 스킬의 효과로 자신의 체력이 0이 되지 않음.\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [DefeatDuel], [Paralysis], [Burst]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze; [Burst] = 파열 / Rupture
   EN: At 10+ [Charge] Count, consume 10 [Charge] Count to gain Clash Power +5 and deal +100% damage\nAt less than 10 [Charge] Count, consume 100 Core HP. Deal +80% damage\nThis unit's HP cannot drop to 0 due to this Skill's effect\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: Jeśli [Charge] ma licznik co najmniej 10, zużywa 10 licznika i: siła starcia +5, obrażenia +100%\nPrzy liczniku [Charge] poniżej 10 korpus traci 100 pkt HP; obrażenia +80%\nEfekt tej umiejętności nie obniża własnego HP do 0.\n[DefeatDuel] Działają poniższe efekty:\n- Zyskuje: [Paralysis] 2\n- Obrażenia -80%\n- Ta umiejętność nie przełamuje celu\n- Nie wywołuje efektu [Burst] celu
188. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Charge]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackHead] Gain +2 [Charge] Count
   PL: [OnSucceedAttackHead] Zyskuje: [Charge] (licznik +2)
190. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DimensionRift]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [DimensionRift]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [DimensionRift] 3
191. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [130904] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność wroga [130905] (ulepszenie 1) — nazwa] 준비된 반격
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130905].levelList[level=1].name
   limit: do 40 znaków
   EN: Prepared Retribution
   PL: Przygotowany odwet
195. [Umiejętność wroga [130905] (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +1 [Charge] Count
   PL: [WhenUse] Zyskuje: [Charge] (licznik +1)
196. [Umiejętność wroga [130905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Umiejętność wroga [130905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
198. [Umiejętność wroga [130906] (ulepszenie 1) — nazwa] 부산물 토하기
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130906].levelList[level=1].name
   limit: do 40 znaków
   EN: Vomit Byproducts
   PL: Zwymiotowanie produktów ubocznych
199. [Umiejętność wroga [130906] (ulepszenie 1) — opis] [WhenUse] 메인 타겟에게 [DimensionRift]이 있다면, 피해량 +10%\n[DefeatDuel] 자신의 [Charge] 횟수 2 소모
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130906].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DimensionRift], [DefeatDuel], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift; [DefeatDuel] = [합 패배] / [Clash Lose]; [Charge] = 충전 / Charge
   EN: [WhenUse] If the main target has [DimensionRift], deal +10% damage\n[DefeatDuel] Consume 2 [Charge] Count
   PL: [WhenUse] Jeśli główny cel ma efekt [DimensionRift]: obrażenia +10%\n[DefeatDuel] Zużywa: [Charge] (licznik 2)
200. [Umiejętność wroga [130906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Umiejętność wroga [130906] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [DimensionRift] 5 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130906].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DimensionRift]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [DimensionRift]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [DimensionRift] 5
202. [Umiejętność wroga [130907] (ulepszenie 1) — nazwa] 고속 공간 절단
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130907].levelList[level=1].name
   limit: do 40 znaków
   EN: High-speed Rip Space
   PL: Szybkie rozdarcie przestrzeni
203. [Umiejętność wroga [130907] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel]\n- [ResultReduction] 2, [Paralysis] 1 얻음\n- 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n가장 많이 가지고 있는 포탈 효과만큼 합 위력 증가\n자신이 가지고 있는 포탈 효과만큼 피해량 +10%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130907].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [ResultReduction], [Paralysis]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[DefeatDuel]\n- Gain 2 [ResultReduction] and 1 [Paralysis]\n- Deal -90% damage and damage dealt by this Skill cannot Stagger the target\nGain 1 Clash Power for every Dimension effect on self\nDeal +10% for every Dimension effect on self
   PL: Można z nią podjąć starcie niezależnie od szybkości; do jej użycia nie ulega przełamaniu\n[DefeatDuel]\n- Zyskuje: [ResultReduction] 2, [Paralysis] 1\n- Obrażenia -90%, a obrażenia tej umiejętności nie przełamują celu\nSiła starcia rośnie o wartość najliczniejszego efektu portalu\nObrażenia +10% za każdy punkt posiadanego efektu portalu
204. [Umiejętność wroga [130907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [130907] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130907].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 3
206. [Umiejętność wroga [130908] (ulepszenie 1) — nazwa] 기회 포착
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130908].levelList[level=1].name
   limit: do 40 znaków
   EN: Opportunity Spotted
   PL: Dostrzeżona okazja
207. [Umiejętność wroga [130908] (ulepszenie 1) — opis] [WhenUse] 대상에게 [DimensionRift]이 있다면, 피해량 +20%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130908].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DimensionRift]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [WhenUse] If target has [DimensionRift], deal +20% damage
   PL: [WhenUse] Jeśli cel ma efekt [DimensionRift]: obrażenia +20%
208. [Umiejętność wroga [130908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [130909] (ulepszenie 1) — nazwa] 틈새 공격
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130909].levelList[level=1].name
   limit: do 40 znaków
   EN: Rift Attack
   PL: Atak przez szczelinę
210. [Umiejętność wroga [130909] (ulepszenie 1) — opis] [WhenUse] 대상에게 [DimensionRift]이 있다면, 피해량 +10%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130909].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [DimensionRift]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [WhenUse] If target has [DimensionRift], deal +10% damage
   PL: [WhenUse] Jeśli cel ma efekt [DimensionRift]: obrażenia +10%
211. [Umiejętność wroga [130909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [DimensionRift] 3 부여
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [131001] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131001].levelList[level=1].name
   limit: do 40 znaków
   EN: Dimensional Leap
   PL: Skok międzywymiarowy
213. [Umiejętność wroga [131001] (ulepszenie 1) — opis] 이 차원이 남아있다면, 피해량이 10% 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131001].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, deal +10% damage
   PL: Jeśli ten wymiar pozostał: obrażenia +10%
214. [Umiejętność wroga [131101] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131101].levelList[level=1].name
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [131101] (ulepszenie 1) — opis] 이 차원이 남아있다면, 최대 체력이 20% 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131101].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, max HP +20%
   PL: Jeśli ten wymiar pozostał: maks. HP +20%
216. [Umiejętność wroga [131201] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131201].levelList[level=1].name
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [131201] (ulepszenie 1) — opis] 이 차원이 남아있다면, 속도 1 증가
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131201].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, gain 1 Speed
   PL: Jeśli ten wymiar pozostał: szybkość +1
218. [Umiejętność wroga [131301] (ulepszenie 1) — nazwa] 차원 이동
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131301].levelList[level=1].name
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [131301] (ulepszenie 1) — opis] 이 차원이 남아있다면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131301].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this 'Dimensional Rift' remains, Coin Power +1
   PL: Jeśli ten wymiar pozostał: moc monety +1

## [a1c9p1] Umiejętności wrogów / Anomalii — Skills_Enemy-a1c9p1
- grupa rozdziału/trybu: `a1c9p1` · plik: `Skills_Enemy-a1c9p1.json`

220. [Umiejętność wroga [9103601] (ulepszenie 1) — nazwa] 관통
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103601].levelList[level=1].name
   limit: do 40 znaków
   EN: Pierce
   PL: Przeszycie
221. [Umiejętność wroga [9103601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [9103602] (ulepszenie 1) — nazwa] 살찢기
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].name
   limit: do 40 znaków
   EN: Flesh Rip
   PL: Rozdarcie ciała
223. [Umiejętność wroga [9103602] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Base Power +1
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +1
224. [Umiejętność wroga [9103602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가\n대상에게 부정적인 효과가 3개 이상이면, 추가 1 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count\nIf target has 3+ types of negative effects, inflict +1 additional [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)\nJeśli cel ma co najmniej 3 negatywne efekty: dodatkowo licznik +1
225. [Umiejętność wroga [9103602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [DefenseDown]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttackHead] Inflict 2 [DefenseDown] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [DefenseDown] 2
226. [Umiejętność wroga [9103602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가\n대상에게 부정적인 효과가 3개 이상이면, 추가 1 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Umiejętność wroga [9103602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [DefenseDown] 2 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [9103603] (ulepszenie 1) — nazwa] 작품명: 심장박동 주기에 따른 뼈의 해방
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].name
   limit: do 80 znaków
   EN: Artwork: Liberation of Bones Contingent on Cardiac Rhythm
   PL: Tytuł dzieła: Wyzwolenie kości w rytmie bicia serca
229. [Umiejętność wroga [9103603] (ulepszenie 1) — opis] 자신의 잃은 본체 체력 20% 당, 기본 위력 + 1 (최대 4)\n대상의 [Laceration] 3 당, 코인 위력 +1 (최대 2)\n[WinDuel] 대상의 [Vibration] 횟수 2 증가\n[DefeatDuel] 다음 턴에 [Paralysis] 1 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel], [Vibration], [DefeatDuel], [Paralysis]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]; [Paralysis] = 마비 / Paralyze
   EN: Base Power +1 for every 20% missing HP percentage on this unit's Core (max 4)\nCoin Power +1 for every 3 [Laceration] on target (max 2)\n[WinDuel] Inflict +2 [Vibration] Count\n[DefeatDuel] Gain 1 [Paralysis] next turn
   PL: Moc bazowa +1 za każde 20% utraconego HP Korpusu (maks. 4)\nMoc monety +1 za każde 3 punkty efektu [Laceration] celu (maks. 2)\n[WinDuel] Nakłada: [Vibration] (licznik +2)\n[DefeatDuel] Zyskuje na następną turę: [Paralysis] 1
230. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
232. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnStartCoin] 현재 본체 체력의 30%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음, 소수점 버림)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] Lose 30% of this unit's current Core HP (does not get Staggered due to this effect; rounded down)
   PL: [OnStartCoin] Traci HP równe 30% obecnego HP Korpusu (ten efekt nie przełamuje; z zaokrągleniem w dół)
235. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 5 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Gain 5 [Laceration]
   PL: [OnSucceedAttack] Zyskuje: [Laceration] 5
236. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationBleeding]로 [Switch_Vibration]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationBleeding], [Switch_Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationBleeding] = 진동 - 과다출혈 / Tremor - Hemorrhage; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationBleeding]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationBleeding])
238. [Umiejętność wroga [9103603] (ulepszenie 1) — moneta 3, efekt 6 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#5].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
239. [Umiejętność wroga [9103605] (ulepszenie 1) — nazwa] 근육 수축
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103605].levelList[level=1].name
   limit: do 40 znaków
   EN: Muscular Contraction
   PL: Skurcz mięśni
240. [Umiejętność wroga [9103605] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [MuscleContraction] 1 얻음. 피격 시 추가로 1 얻음. (턴 당 1회)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103605].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [MuscleContraction]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [MuscleContraction] = 근섬유의 기계적 수축과 이완 / Automated Myofiber Activity
   EN: [CanDuelGuard]\n[StartBattle] Gain 1 [MuscleContraction] next turn. When hit, gain 1 additional [MuscleContraction] (once per turn)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje na następną turę: [MuscleContraction] 1. Po przyjęciu ciosu zyskuje dodatkowo 1. (1 raz na turę)
241. [Umiejętność wroga [9103605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [9103701] (ulepszenie 1) — nazwa] 꽂기
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103701].levelList[level=1].name
   limit: do 40 znaków
   EN: Jab
   PL: Wbicie
243. [Umiejętność wroga [9103701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność wroga [9103702] (ulepszenie 1) — nazwa] 혈관찢기
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103702].levelList[level=1].name
   limit: do 40 znaków
   EN: Vascular Tear
   PL: Rozdarcie naczyń
245. [Umiejętność wroga [9103702] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 기본 위력 +1\n대상에게 부정적인 효과가 3개 이상이면 피해량 +30%
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103702].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Base Power +1\nIf target has 3+ types of negative effects, deal +30% damage
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +1\nJeśli cel ma co najmniej 3 negatywne efekty: obrażenia +30%
246. [Umiejętność wroga [9103702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [9103702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [9103703] (ulepszenie 1) — nazwa] 작품명: 심장박동 주기에 따른 뼈의 해방
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].name
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność wroga [9103703] (ulepszenie 1) — opis] 자신의 잃은 본체 체력 20% 당, 기본 위력 + 1 (최대 4)\n대상의 [Laceration] 3 당, 코인 위력 +1 (최대 2)\n[WinDuel] 대상의 [Vibration] 횟수 2 증가\n[DefeatDuel] 다음 턴에 [Paralysis] 1 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].desc
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnStartCoin] 현재 본체 체력의 30%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음, 소수점 버림)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 5 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationBleeding]로 [Switch_Vibration]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [9103703] (ulepszenie 1) — moneta 3, efekt 6 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#5].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność wroga [9103705] (ulepszenie 1) — nazwa] 근육 수축
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103705].levelList[level=1].name
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [9103705] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [MuscleContraction] 1 얻음. 피격 시 추가로 1 얻음. (턴 당 1회)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103705].levelList[level=1].desc
   (powtórzenie elementu 240 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [9103705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [9103801] (ulepszenie 1) — nazwa] 묶인 근육
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103801].levelList[level=1].name
   limit: do 40 znaków
   EN: Bound Muscles
   PL: Związane mięśnie
263. [Umiejętność wroga [9103801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność wroga [9103801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Desire] 1 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Desire]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Desire] = 욕망 / Urge
   EN: [OnSucceedAttackHead] Inflict 1 [Desire] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [Desire] 1
265. [Umiejętność wroga [9103802] (ulepszenie 1) — nazwa] 당겨서 찢기
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear and Rip
   PL: Naciągnięcie i rozdarcie
266. [Umiejętność wroga [9103802] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면, 기본 위력 +1
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].desc
   (powtórzenie elementu 223 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność wroga [9103802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가\n대상에게 부정적인 효과가 3개 이상이면, 추가 1 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność wroga [9103802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Desire] 1 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność wroga [9103802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가\n대상에게 부정적인 효과가 3개 이상이면, 추가 1 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność wroga [9103802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [Desire] 1 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [9103803] (ulepszenie 1) — nazwa] 욕망으로 꾸며진 작품
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].name
   limit: do 40 znaków
   EN: Artwork Adorned by Desire
   PL: Dzieło przyozdobione pożądaniem
272. [Umiejętność wroga [9103803] (ulepszenie 1) — opis] 자신의 잃은 본체 체력 20% 당, 기본 위력 + 1 (최대 4)\n대상의 [Laceration] 3 당, 코인 위력 +1 (최대 2)\n[WinDuel] 대상의 [Vibration] 횟수 2 증가\n[DefeatDuel] 다음 턴에 [Paralysis] 1 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].desc
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnStartCoin] 현재 본체 체력의 30%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음, 소수점 버림)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 5 얻음
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [Desire] 2 부여
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Desire]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Desire] = 욕망 / Urge
   EN: [OnSucceedAttack] Inflict 2 [Desire] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Desire] 2
280. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationBleeding]로 [Switch_Vibration]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 237 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [9103803] (ulepszenie 1) — moneta 3, efekt 6 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#5].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [9103805] (ulepszenie 1) — nazwa] 압박하는 리본
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103805].levelList[level=1].name
   limit: do 40 znaków
   EN: Tightening Ribbons
   PL: Zaciskające się wstążki
283. [Umiejętność wroga [9103805] (ulepszenie 1) — opis] [CanDuelGuard]\n피격 시 대상에게 [PinkRibbon_Ishmael] 1 부여 (스킬당 1회)\n[StartBattle] 다음 턴에 [MuscleContraction] 1 얻음. 피격 시 추가로 1 얻음. (턴 당 1회)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103805].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [PinkRibbon_Ishmael], [StartBattle], [MuscleContraction]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [PinkRibbon_Ishmael] = 분홍 리본 / Pink Ribbons; [StartBattle] = [전투 시작시] / [Combat Start]; [MuscleContraction] = 근섬유의 기계적 수축과 이완 / Automated Myofiber Activity
   EN: [CanDuelGuard]\nWhen hit, inflict 1 [PinkRibbon_Ishmael] against the attacker (once per Skill)\n[StartBattle] Gain 1 [MuscleContraction] next turn. When hit, gain 1 additional [MuscleContraction] (once per turn)
   PL: [CanDuelGuard]\nPo przyjęciu ciosu nakłada na cel: [PinkRibbon_Ishmael] 1 (1 raz na umiejętność)\n[StartBattle] Zyskuje na następną turę: [MuscleContraction] 1. Po przyjęciu ciosu zyskuje dodatkowo 1. (1 raz na turę)
284. [Umiejętność wroga [9103805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p1] Pasywka wroga: Passives_Abnormality-a1c9p1
- plik gry: `Passives_Abnormality-a1c9p1.json`

285. [[a1c9p1] Pasywka wroga [130601] — nazwa] 듀엘로
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130601].name
   limit: do 40 znaków
   EN: Duello
   PL: Duello
286. [[a1c9p1] Pasywka wroga [130601] — opis] 합 종료 시 합을 진행한 대상에게 [DuelEdge] 1 부여\n[DuelEdge]를 가진 대상과 합 진행 시 대상의 [DuelEdge] 수치 1당, 정신력 3 회복 (최대 15)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130601].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [DuelEdge]
   znaczenie tagów: [DuelEdge] = 결투 고조 / The Duel Escalates
   EN: After Clashing, inflict 1 [DuelEdge] against the target this unit Clashed against\nIn a Clash against targets with [DuelEdge], heal 3 SP for every [DuelEdge] Stack on target (max 15)
   PL: Po zakończeniu starcia nakłada na przeciwnika w starciu: [DuelEdge] 1\nW starciu z celem z efektem [DuelEdge] odzyskuje 3 pkt Poczytalności za każdy punkt efektu [DuelEdge] celu (maks. 15)
287. [[a1c9p1] Pasywka wroga [130602] — nazwa] 팔레르모 검술
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130602].name
   limit: do 40 znaków
   EN: Palermitan Style
   PL: Styl palermitański
288. [[a1c9p1] Pasywka wroga [130602] — opis] [DuelEdge] 수치에 따라 다음 효과를 얻음 (중복 적용)\n- 수치 1당 부여된 대상에게 가하는 피해량 +5%, 받는 피해량 -5% \n- 1 이상이면, 부여된 대상과 합 진행 시 합 위력 +1\n- 2 이상이면, 부여된 대상과 합 진행 시 기본 위력 +1\n- 3 이상이면, 부여된 대상과 합 진행 시 코인 위력 +1, 대상에게 공격 적중 시 [SeveredTendon] 3 부여\n- 4 이상이면, 부여된 대상과 합 진행 시 최종 위력 +1
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130602].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [DuelEdge], [SeveredTendon]
   znaczenie tagów: [DuelEdge] = 결투 고조 / The Duel Escalates; [SeveredTendon] = 힘줄 절단 / Severed Tendon
   EN: Gain the following effects based on the target's [DuelEdge] Stack\n- For every Stack, deal +5% damage against and take -5% damage from the target with [DuelEdge]\n- At 1+ Stack, in a Clash against targets with [DuelEdge], gain Clash Power +1\n- At 2+ Stack, in a Clash against targets with [DuelEdge], gain Base Power +1\n- At 3+ Stack, in a Clash against targets with [DuelEdge], gain Coin Power +1 and inflict 3 [SeveredTendon] On Hit\n- At 4+ Stack, in a Clash against targets with [DuelEdge], gain Final Power +1
   PL: Zależnie od wartości efektu [DuelEdge] zyskuje następujące efekty (kumulują się)\n- Za każdy punkt: obrażenia zadawane celowi z tym efektem +5%, otrzymywane od niego -5% \n- Od 1: w starciu z celem z tym efektem siła starcia +1\n- Od 2: w starciu z celem z tym efektem moc bazowa +1\n- Od 3: w starciu z celem z tym efektem moc monety +1, a przy trafieniu nakłada: [SeveredTendon] 3\n- Od 4: w starciu z celem z tym efektem moc końcowa +1
289. [[a1c9p1] Pasywka wroga [130603] — nazwa] 팔레르모식 레이피어 / 절참도
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130603].name
   limit: do 60 znaków
   EN: Palermitan Rapier / The Cleaving Blade
   PL: Rapier palermitański / Tnące ostrze
290. [[a1c9p1] Pasywka wroga [130603] — opis] 자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴 [AttackUp] 2 얻음 (턴 당 3회)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130603].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [AttackUp]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: If this unit's Skill effects triggered [VibrationExplosion], gain 2 [AttackUp] next turn (3 times per turn)
   PL: Gdy efekt własnej umiejętności wywoła [VibrationExplosion]: zyskuje na następną turę: [AttackUp] 2 (maks. 3 razy na turę)
291. [[a1c9p1] Pasywka wroga [130604] — nazwa] 사냥 표식
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130604].name
   limit: do 40 znaków
   EN: Hunter's Mark
   PL: Znak łowcy
292. [[a1c9p1] Pasywka wroga [130604] — opis] 3턴마다 료슈를 제외한 나머지 적들을 우선으로 무작위 1명을 지정하여, 속도를 1로 만들고 모든 스킬의 타겟으로 지정한다\n(흐트러짐으로 발동되지 못한 경우, 다음 턴에 발동한다)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130604].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every 3 turns, select a random enemy (except Ryōshū), reduce their Speed to 1, and target it with all of this unit's Skills\n(If this effect could not be activated due to Stagger, activate it next turn)
   PL: Co 3 tury wyznacza 1 losowego wroga (w pierwszej kolejności innego niż Ryōshū), ustawia mu szybkość na 1 i obiera go za cel wszystkich umiejętności\n(jeśli przełamanie uniemożliwia aktywację, aktywuje się w następnej turze)
293. [[a1c9p1] Pasywka wroga [130605] — nazwa] 하나만을 위해 만들어진 교본
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130605].name
   limit: do 50 znaków
   EN: A Textbook with a Singular Purpose
   PL: Podręcznik stworzony w jednym celu
294. [[a1c9p1] Pasywka wroga [130605] — opis] 스테이지 시작 시 [TeachersCommand] 얻음\n료슈와 합 진행 시 합 위력 -3, 기본 공격 스킬이 [SuperCoin]으로 변경되며,\n합 패배시 피해량이 80% 감소하고, 적중시 효과가 발동하지 않음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130605].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [TeachersCommand], [SuperCoin]
   znaczenie tagów: [TeachersCommand] = 엄지 아비의 명령 / The Thumb Nursefather's Command; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Encounter Start: gain [TeachersCommand]\nIn a Clash against Ryōshū, Clash Power -3 and convert the Coins on this unit's Base Attack Skills into [SuperCoin]s.\nAlso, on Clash Lose, deal -80% damage and any "On Hit" effects do not activate
   PL: Na początku etapu zyskuje: [TeachersCommand]\nW starciu z Ryōshū siła starcia -3, a bazowe umiejętności ataku zmieniają się w: [SuperCoin],\npo przegranym starciu obrażenia -80%, a efekty przy trafieniu się nie aktywują
295. [[a1c9p1] Pasywka wroga [130701] — nazwa] 무언가 찾는 팔 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130701].name
   limit: do 60 znaków
   EN: Searching Arm - Partial Deterrence Release
   PL: Szukające ramię - Częściowe zdjęcie blokady
296. [[a1c9p1] Pasywka wroga [130701] — opis] 다른 팔 부위가 파괴되었으면 남은 팔 부위의 모든 스킬이 [SuperCoin]이 되고, 공격 가중치 +1\n- 이 효과가 적용된 스킬 사용 시, [RapidGrowthApple] 1 얻음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130701].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [SuperCoin], [RapidGrowthApple]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [RapidGrowthApple] = 급한 성장 / Rapid Growth
   EN: If an Arm is Part Broken, convert the Coins on the remaining Arm's Skills to [SuperCoin]s, and they gain +1 Atk Weight\n- When using a Skill affected by this effect, gain 1 [RapidGrowthApple]
   PL: Jeśli zniszczono drugą część Ramię, wszystkie umiejętności pozostałej części zyskują: [SuperCoin], a waga ataku +1\n- Przy użyciu umiejętności z tym efektem zyskuje: [RapidGrowthApple] 1
297. [[a1c9p1] Pasywka wroga [130702] — nazwa] 흑단 여왕 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130702].name
   limit: do 60 znaków
   EN: Ebony Queen - Partial Deterrence Release
   PL: Hebanowa Królowa - Częściowe zdjęcie blokady
298. [[a1c9p1] Pasywka wroga [130702] — opis] 뿌리 부위가 있다면, 열매 부위 피격 후 [HowDareYouApple]를 1 획득함\n\n자신의 [HowDareYouApple]가 4라면 강력한 부정적인 효과 스킬을 사용함\n\n뿌리 부위가 없다면 [HowDareYouApple]를 획득하지 않고 소모하지 않음\n이후 열매 부위가 파괴되면 [HowDareYouApple]를 제거함
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130702].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [HowDareYouApple]
   znaczenie tagów: [HowDareYouApple] = 감히…! / The Audacity...!
   EN: If this unit has Roots, gain 1 [HowDareYouApple] after its Fruit Part is hit\n\nAt 4 [HowDareYouApple], use a powerful Skill that inflicts powerful negative effects\n\nIf this unit does not have Roots, neither gain nor lose [HowDareYouApple]\nWhen the Fruit Part gets broken, lose [HowDareYouApple]
   PL: Jeśli jest część Korzeń, po przyjęciu ciosu w część Owoc zyskuje: [HowDareYouApple] 1\n\nGdy [HowDareYouApple] na sobie wynosi 4, używa umiejętności o silnych negatywnych efektach\n\nBez części Korzeń nie zyskuje ani nie zużywa efektu [HowDareYouApple]\nPo zniszczeniu później części Owoc efekt [HowDareYouApple] zostaje usunięty
299. [[a1c9p1] Pasywka wroga [130703] — nazwa] 휘감는 뿌리
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130703].name
   limit: do 40 znaków
   EN: Entangling Roots
   PL: Oplatające korzenie
300. [[a1c9p1] Pasywka wroga [130703] — opis] 뿌리가 파괴되기 전까지 턴 시작 시 모든 적에게 [Binding] 2 부여함
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130703].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Turn Start: inflict 2 [Binding] on all enemies\nThis lasts until the Roots are broken
   PL: Dopóki część Korzeń nie zostanie zniszczona, na początku tury nakłada na wszystkich wrogów: [Binding] 2
301. [[a1c9p1] Pasywka wroga [130704] — nazwa] 단 하나의 뿌리
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130704].name
   limit: do 40 znaków
   EN: One Sole Root
   PL: Jedyny korzeń
302. [[a1c9p1] Pasywka wroga [130704] — opis] 파괴되지 않은 팔의 수만큼 뿌리가 [Enhancement] 3 얻음\n뿌리 부위가 파괴된 상태라면 얻지 않음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130704].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: The Roots Part gains 3 [Enhancement] for every unbroken Arm Part\nDoes not gain this effect if the Roots are broken
   PL: Korzeń zyskuje efekt [Enhancement] o wartości 3 za każde niezniszczone Ramię\nNie zyskuje go, gdy część Korzeń jest zniszczona
303. [[a1c9p1] Pasywka wroga [131901] — nazwa] 보호와 억제를 위한 갑주
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131901].name
   limit: do 50 znaków
   EN: Armor of Protection & Repression
   PL: Zbroja ochrony i tłamszenia
304. [[a1c9p1] Pasywka wroga [131901] — opis] 턴 시작 시, 자신이 흐트러짐 상태가 아니면 [Protection] 2, [DefenseUp] 10 얻고 보호막을 현재 체력의 10%만큼 얻음\n\n이번 전투에서 ‘억압당한 육체’ 사용 횟수 1당, 위 효과로 얻는 [Protection] 1, [DefenseUp] 5, 보호막 수치 5% 감소
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131901].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [DefenseUp]
   znaczenie tagów: [Protection] = 보호 / Protection; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Turn Start: if this unit isn't Staggered, gain 2 [Protection], 10 [DefenseUp], and Shield HP equal to 10% of this unit's current HP\n\nEvery time this unit uses "Repressed Flesh" Skill in this Encounter, gain 1 fewer [Protection], 5 fewer [DefenseUp], and reduce the percentage mentioned above by 5%
   PL: Na początku tury, jeśli nie jest w stanie przełamania, zyskuje: [Protection] 2, [DefenseUp] 10 oraz Tarczę równą 10% obecnego HP\n\nZa każde użycie ‘Stłamszone ciało’ w tej walce z powyższego: [Protection] -1, [DefenseUp] -5, wartość Tarczy -5%
305. [[a1c9p1] Pasywka wroga [131902] — nazwa] 아이언메이든- 가시
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131902].name
   limit: do 40 znaków
   EN: Iron Maiden - Spikes
   PL: Iron Maiden - Kolce
306. [[a1c9p1] Pasywka wroga [131902] — opis] 자신이 흐트러짐 상태가 아닐 때, 공격자의 마지막 코인으로 피격 시 효과 발동\n- 공격자에게 해당 코인으로 받은 피해량의 20%만큼 관통 피해를 입히고 출혈 2 부여 (스킬당 최대 피해 100)\n- 이 효과의 피해로 대상이 흐트러지지 않음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131902].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If this unit isn't Staggered, when hit by the last Coin of an attacker, activate the following:\n- Deal Pierce damage by 20% of the said Coin's damage and inflict 2 [Laceration] (max damage per Skill: 100)\n- Damage from this effect cannot Stagger the target
   PL: Gdy nie jest w stanie przełamania, efekt aktywuje się po przyjęciu ciosu ostatnią monetą atakującego\n- Zadaje atakującemu obrażenia od Przebicia równe 20% obrażeń otrzymanych od tej monety i nakłada Krwawienie 2 (maks. 100 obrażeń na umiejętność)\n- Obrażenia tego efektu nie przełamują celu
307. [[a1c9p1] Pasywka wroga [131903] — nazwa] 아이언메이든- 재세동
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131903].name
   limit: do 40 znaków
   EN: Iron Maiden - Defibrillation
   PL: Iron Maiden - Defibrylacja
308. [[a1c9p1] Pasywka wroga [131903] — opis] 등장 시 정신력 30 회복\n\n자신의 체력이 60% 남았을 때, 흐트러짐 상태를 해제하고 이번 턴을 종료함 (전투당 1회)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131903].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon entry, heal 30 SP\n\nAt 60% HP, recover from Stagger and end the turn (once per Encounter)
   PL: Na wejściu odzyskuje 30 pkt Poczytalności\n\nGdy zostaje 60% HP, kończy przełamanie i turę (1 raz na walkę)
309. [[a1c9p1] Pasywka wroga [131904] — nazwa] 이미 재료로 사용된 육체
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131904].name
   limit: do 40 znaków
   EN: Corpus Spent as Material
   PL: Ciało zużyte jako materiał
310. [[a1c9p1] Pasywka wroga [131904] — opis] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131904].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [Burst], [Sinking], [Laceration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed
   EN: Take -30% HP, SP damage from [Combustion], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Vibration], [Burst], [Sinking] -30%\nObrażenia otrzymywane od efektu [Laceration] -50%
311. [[a1c9p1] Pasywka wroga [131905] — nazwa] 소중한 작품 파시아
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131905].name
   limit: do 40 znaków
   EN: Fascia, My Precious Artwork
   PL: Fascia, moje cenne dzieło
312. [[a1c9p1] Pasywka wroga [131905] — opis] 턴 종료 시 [HumanFleshTheRings]가 2면, 다음 턴에 [HumanFleshTheRings] 소멸 후 [BoneBladeTheRings] 얻음\n\n턴 시작 시 [BoneBladeTheRings]가 있으면, 이번 턴에 강력한 공격 사용\n\n강력한 공격 사용 전에 공격 스킬로 피격 시, [UnsteadyTheRings] 1 얻음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131905].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [HumanFleshTheRings], [BoneBladeTheRings], [UnsteadyTheRings]
   znaczenie tagów: [HumanFleshTheRings] = 생체 재료 / Corpus Ingredient; [BoneBladeTheRings] = 작품명: 파시아 / Artwork: Fascia; [UnsteadyTheRings] = 심하게 울리는 갑주 / Impact-rattled Armor
   EN: Turn End: at 2 [HumanFleshTheRings], [HumanFleshTheRings] expires next turn; then, gain [BoneBladeTheRings]\n\nTurn Start: if this unit has [BoneBladeTheRings], use a powerful attack this turn\n\nIf this unit is hit by an Attack Skill before using the powerful attack, gain 1 [UnsteadyTheRings]
   PL: Jeśli na koniec tury [HumanFleshTheRings] wynosi 2, w następnej turze [HumanFleshTheRings] znika i zyskuje: [BoneBladeTheRings]\n\nJeśli na początku tury ma efekt [BoneBladeTheRings], w tej turze używa potężnego ataku\n\nPo przyjęciu ciosu umiejętnością ataku przed użyciem potężnego ataku zyskuje: [UnsteadyTheRings] 1
313. [[a1c9p1] Pasywka wroga [131801] — nazwa] 별의 이름을 받기 위한 수행
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131801].name
   limit: do 60 znaków
   EN: Training to Inherit the Name of a Star
   PL: Trening, by odziedziczyć imię gwiazdy
314. [[a1c9p1] Pasywka wroga [131801] — opis] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (해당 피해로는 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131801].desc
   limit: do 180 znaków
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target (cannot be Staggered due to this damage)
   PL: Po zakończeniu umiejętności ataku zadaje każdemu celowi obrażenia od Cięcia równe (liczba monet Cięcia z trafieniem krytycznym x 10) (te obrażenia nie przełamują)
315. [[a1c9p1] Pasywka wroga [131802] — nazwa] 정신일도
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131802].name
   limit: do 40 znaków
   EN: Singular Focus of the Mind
   PL: Umysł skupiony w jednym
316. [[a1c9p1] Pasywka wroga [131802] — opis] [Breath] 위력이 최대 25로 제한됨\n25를 초과하여 얻는 [Breath] 위력은 [DicipleLittleFinger]로 전환됨
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131802].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [DicipleLittleFinger]
   znaczenie tagów: [Breath] = 호흡 / Poise; [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: This unit's [Breath] Potency is capped at 25\nAny excess [Breath] Potency gained past 25 will be converted to [DicipleLittleFinger]
   PL: Moc efektu [Breath] jest ograniczona do 25\nMoc efektu [Breath] zyskana powyżej 25 zamienia się w: [DicipleLittleFinger]
317. [[a1c9p1] Pasywka wroga [131803] — nazwa] 정검[整劍]
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131803].name
   limit: do 40 znaków
   EN: The Orthodox Blade [整劍]
   PL: Ortodoksyjne ostrze
318. [[a1c9p1] Pasywka wroga [131803] — opis] 스테이지 시작시 [DicipleLittleFinger] 50을 얻음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131803].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DicipleLittleFinger]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: Encounter Start: gain 50 [DicipleLittleFinger]
   PL: Na początku etapu zyskuje: [DicipleLittleFinger] 50
319. [[a1c9p1] Pasywka wroga [131804] — nazwa] 정념[靜念]
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131804].name
   limit: do 40 znaków
   EN: Tranquility [靜念]
   PL: Spokój ducha
320. [[a1c9p1] Pasywka wroga [131804] — opis] 자신에게 [DicipleLittleFinger]가 있으면 아래 효과 적용\n- 정신력이 0 미만으로 감소하지 않음. 0 미만이었으면 0이 됨\n- 받는 정신력 피해가 우울 피해로 전환됨 (기본 정신력 증감조건 제외)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131804].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [DicipleLittleFinger]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: If this unit has [DicipleLittleFinger], gain the following effects:\n- SP does not drop below 0; if it was below 0, recover to 0\n- Convert any SP damage taken into Gloom damage (save for SP changes due to "Base factors increasing/decreasing Sanity")
   PL: Jeśli ma efekt [DicipleLittleFinger], działają poniższe efekty\n- Poczytalność nie spada poniżej 0. Jeśli była poniżej 0, wynosi 0\n- Otrzymywane obrażenia Poczytalności zamieniają się w obrażenia od Przygnębienia (z wyjątkiem bazowych warunków zmiany Poczytalności)
321. [[a1c9p1] Pasywka wroga [131805] — nazwa] 은혜
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131805].name
   limit: do 40 znaków
   EN: Grace
   PL: Łaska
322. [[a1c9p1] Pasywka wroga [131805] — opis] 료슈 외 대상과 합을 진행할 때, 합 위력 -2\n료슈 외 대상에게 받는 피해량 -20%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131805].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In a Clash against targets that aren't Ryōshū, Clash Power -2\nTake -20% damage from targets other than Ryōshū
   PL: W starciu z celem innym niż Ryōshū siła starcia -2\nObrażenia otrzymywane od celów innych niż Ryōshū -20%
323. [[a1c9p1] Pasywka wroga [130801] — nazwa] 매혹
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130801].name
   limit: do 40 znaków
   EN: Charmed
   PL: Oczarowanie
324. [[a1c9p1] Pasywka wroga [130801] — opis] 턴 시작 시 전투 참여 인원 수에 비례하여, 속도가 낮은 수감자들에게 [FairyCharm] 부여\n요정 부위가 재생될 때마다 [FairyCharm] 인원이 증가
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130801].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [FairyCharm]
   znaczenie tagów: [FairyCharm] = 매혹 / Charmed
   EN: Turn Start: based on the number of units in the Encounter, inflict [FairyCharm] on Sinners with the slowest Speed\nNumber of [FairyCharm] units increases every time the Fairy Part is restored
   PL: Na początku tury nakłada: [FairyCharm] na najwolniejszych Grzeszników w liczbie zależnej od liczby uczestników walki\nZ każdym odrodzeniem części Wróżka liczba osób z efektem [FairyCharm] rośnie
325. [[a1c9p1] Pasywka wroga [130802] — nazwa] 드러난 심연
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130802].name
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [[a1c9p1] Pasywka wroga [130802] — opis] 요정 부위를 파괴하면 몸통이 드러남\n몸통을 다시 숨길 때, 가지고 있는 버프 및 디버프 효과 전부 제거
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130802].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reveal body when the Fairy Part is broken\nAll Buffs and Debuffs expire when the Body hides again
   PL: Zniszczenie części Wróżka odsłania Tułów\nPo ponownym ukryciu Tułowia usuwa wszystkie posiadane buffy i debuffy
327. [[a1c9p1] Pasywka wroga [130803] — nazwa] 앞선 미끼
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130803].name
   limit: do 40 znaków
   EN: Leading Lure
   PL: Wysunięta przynęta
328. [[a1c9p1] Pasywka wroga [130803] — opis] 요정 부위를 공격당하여도 본체 체력이 소모되지 않음\n[FairyCharm]된 인원 수에 따라 특정 스킬의 공격 가중치가 증가
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130803].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [FairyCharm]
   znaczenie tagów: [FairyCharm] = 매혹 / Charmed
   EN: Cannot damage Core HP by damaging the Fairy\nA certain Skill gains Atk Weight based on the number of [FairyCharm] units
   PL: Ataki na część Wróżka nie zużywają HP Korpusu\nWaga ataku określonych umiejętności rośnie zależnie od liczby osób z efektem [FairyCharm]
329. [[a1c9p1] Pasywka wroga [130804] — nazwa] 파괴된 밑동
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130804].name
   limit: do 40 znaków
   EN: Broken Stump
   PL: Zniszczony pień
330. [[a1c9p1] Pasywka wroga [130804] — opis] 몸통 부위 파괴 시,\n- 요정이 재생될 때 체력이 60%인 상태로 적용됨\n- 스킬로 본체 체력을 회복할 때, 회복량 +20
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130804].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the Body is broken:\n- Fairy will have 60% of its max HP upon restoration\n- Core heals +20 more HP with Skill effects
   PL: Po zniszczeniu części Tułów\n- Wróżka odradza się z 60% HP\n- Odzyskiwanie HP Korpusu umiejętnością: +20
331. [[a1c9p1] Pasywka wroga [130805] — nazwa] 진화하는 미끼
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130805].name
   limit: do 40 znaków
   EN: Evolving Lure
   PL: Ewoluująca przynęta
332. [[a1c9p1] Pasywka wroga [130805] — opis] 요정 부위가 재생될 때마다 최대 체력 30% 증가
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130805].desc
   limit: do 120 znaków
   EN: Fairy gains 30% increased max HP with each restoration
   PL: Z każdym odrodzeniem części Wróżka maks. HP +30%
333. [[a1c9p1] Pasywka wroga [130806] — nazwa] 요정 가루
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130806].name
   limit: do 40 znaków
   EN: Fairy Dust
   PL: Wróżkowy pył
334. [[a1c9p1] Pasywka wroga [130806] — opis] 요정이 죽었을 때, 모든 인격이 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130806].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When the Fairy is killed, all Identities gain 5 [Breath] and +2 [Breath] Count next turn
   PL: Po śmierci Wróżki wszystkie Tożsamości zyskują w następnej turze: [Breath] 5 (licznik +2)
335. [[a1c9p1] Pasywka wroga [130807] — nazwa] 공격성 강화 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130807].name
   limit: do 70 znaków
   EN: Increased Aggression - Partial Deterrence Release
   PL: Wzmożona agresja - Częściowe zdjęcie blokady
336. [[a1c9p1] Pasywka wroga [130807] — opis] 요정이 2번 드러난 이후부터 한층 강화된 스킬을 사용
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130807].desc
   limit: do 120 znaków
   EN: Use more powerful Skills after the Fairy is restored for the second time
   PL: Gdy Wróżka odsłoni się 2 razy, od tej pory używa jeszcze silniejszych umiejętności
337. [[a1c9p1] Pasywka wroga [130901] — nazwa] 차원 도주
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130901].name
   limit: do 40 znaków
   EN: Dimensional Escape
   PL: Ucieczka w wymiar
338. [[a1c9p1] Pasywka wroga [130901] — opis] 두 번째 턴부터 일정 턴마다 4개의 무작위 차원을 소환하여 몸을 숨김.\n- 모든 부위가 흐트러짐 상태이면, 다음 턴에 발동\n- 차원으로 몸을 숨긴 상태에서는 흐트러짐 상태가 되지 않음.
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130901].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Starting from turn 2, this unit summons 4 random Dimensions and hides\n- When all Parts are Staggered, this effect activates next turn\n- Cannot be Staggered while hidden inside a 'Dimensional Rift'.
   PL: Od drugiej tury co określoną liczbę tur przywołuje 4 losowe wymiary i się ukrywa.\n- Jeśli wszystkie części są w stanie przełamania, aktywuje się w następnej turze\n- Ukryty w wymiarze nie ulega przełamaniu.
339. [[a1c9p1] Pasywka wroga [130902] — nazwa] 갇혀버린 차원 탈출
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130902].name
   limit: do 40 znaków
   EN: Trapped Dimensional Escape
   PL: Ucieczka z wymiaru, który uwięził
340. [[a1c9p1] Pasywka wroga [130902] — opis] 차원이 모두 파괴되면, 다음 턴에 차원에서 빠져나와 자신을 드러냄\n이후 [Charge] 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130902].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: When all 'Dimensional Rifts' are broken, this unit voluntarily emerges from a 'Dimensional Rift' next turn\nAfterward, this unit loses 5 [Charge] Count and all of its Parts' Stagger Thresholds are raised by 30
   PL: Po zniszczeniu wszystkich wymiarów w następnej turze wychodzi z wymiaru i się ujawnia\nNastępnie traci: [Charge] (licznik 5), a wszystkie części otrzymują 30 pkt obrażeń przełamania
341. [[a1c9p1] Pasywka wroga [130903] — nazwa] 차원 굴절 칼날 수복
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130903].name
   limit: do 60 znaków
   EN: Regenerate Dimensional Refraction Blade
   PL: Odnowa ostrza załamania wymiarowego
342. [[a1c9p1] Pasywka wroga [130903] — opis] 칼날 부위가 파괴되면, [Charge] 횟수 5를 잃음\n다음 턴 종료 시 [Charge] 횟수 2를 소모하여 파괴된 칼날 부위를 회복함.\n\n칼날 부위가 파괴된 상태면, 매 턴 시작 시 [AttackDown] 2를 얻음.
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130903].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [AttackDown]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: When the Blade Part is broken, lose 5 [Charge] Count\nAt the next Turn End, consume 2 [Charge] Count to restore the broken Blade.\n\nWhile the Blade Part is broken, gain 2 [AttackDown] at every Turn Start.
   PL: Po zniszczeniu części Ostrze traci: [Charge] (licznik 5)\nNa koniec następnej tury zużywa: [Charge] (licznik 2), by przywrócić zniszczoną część Ostrze.\n\nGdy część Ostrze jest zniszczona, na początku każdej tury zyskuje: [AttackDown] 2.
343. [[a1c9p1] Pasywka wroga [130904] — nazwa] 차원 강제 개방 시도 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130904].name
   limit: do 90 znaków
   EN: Forced Dimensional Breach Attempt - Partial Deterrence Release
   PL: Próba wymuszonego otwarcia wymiaru - Częściowe zdjęcie blokady
344. [[a1c9p1] Pasywka wroga [130904] — opis] 본체 체력이 60% 이하가 되면, 턴이 종료되고 패턴이 변경됨\n- '차원 도주' 패시브 비활성화\n- '갇혀버린 차원 탈출' 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130904].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 60% or less Core HP, end turn and gain a new pattern\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of its Arms are broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, tura się kończy i zmienia się wzorzec\n- Pasywka ‘Ucieczka w wymiar’ przestaje działać\n- Pasywka ‘Ucieczka z wymiaru, który uwięził’ przestaje działać\n- Jeśli oba ramiona nie są zniszczone, co kilka tur używa potężnej umiejętności
345. [[a1c9p1] Pasywka wroga [131001] — nazwa] 피가 흐르는 차원
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131001].name
   limit: do 40 znaków
   EN: Hemorrhaging Dimension
   PL: Krwawiący Wymiar
346. [[a1c9p1] Pasywka wroga [131001] — opis] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Deal +10% damage after passing through the Hemorrhaging Dimension[TabExplain]
   PL: Jeśli przejdzie przez Krwawiący Wymiar: obrażenia +10%
347. [[a1c9p1] Pasywka wroga [131101] — nazwa] 독이 들끓는 차원
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131101].name
   limit: do 40 znaków
   EN: Poisonous Dimension
   PL: Wymiar Wrzącej Trucizny
348. [[a1c9p1] Pasywka wroga [131101] — opis] 독이 들끓는 차원을 통과했다면, 기본 본체 최대 체력 +20%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Wrzącej Trucizny: bazowe maks. HP Korpusu +20%
349. [[a1c9p1] Pasywka wroga [131201] — nazwa] 끊임없이 진동하는 차원
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131201].name
   limit: do 40 znaków
   EN: Tremoring Dimension
   PL: Nieustannie Drżący Wymiar
350. [[a1c9p1] Pasywka wroga [131201] — opis] 끊임없이 진동하는 차원을 통과했다면, 속도 1 증가
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Gain 1 Speed after passing through the Tremoring Dimension[TabExplain]
   PL: Jeśli przejdzie przez Nieustannie Drżący Wymiar: szybkość +1
351. [[a1c9p1] Pasywka wroga [131301] — nazwa] 전류를 뿜어내는 차원
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131301].name
   limit: do 40 znaków
   EN: Electrifying Dimension
   PL: Wymiar Tryskający Prądem
352. [[a1c9p1] Pasywka wroga [131301] — opis] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131301].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Gain +1 Coin Power after passing through the Electrifying Dimension[TabExplain]
   PL: Jeśli przejdzie przez Wymiar Tryskający Prądem: moc monety +1

## [a1c9p1] Pasywka wroga: Passives_Enemy-a1c9p1
- plik gry: `Passives_Enemy-a1c9p1.json`

353. [[a1c9p1] Pasywka wroga [9103601] — nazwa] 약지 아비의 작품
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103601].name
   limit: do 50 znaków
   EN: The Ring Nursefather's Artwork
   PL: Dzieło Ojca Serdecznego Palca
354. [[a1c9p1] Pasywka wroga [9103601] — opis] 메인 타겟에게 부정적인 효과가 3개 이상이면, 최종 위력 +1
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103601].desc
   limit: do 120 znaków
   EN: If the main target has 3+ types of negative effects, Final Power +1
   PL: Jeśli główny cel ma co najmniej 3 negatywne efekty: moc końcowa +1
355. [[a1c9p1] Pasywka wroga [9103801] — nazwa] 뼈대에 묶인 매듭
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103801].name
   limit: do 40 znaków
   EN: Bonebound Knot
   PL: Węzeł zawiązany na kościach
356. [[a1c9p1] Pasywka wroga [9103801] — opis] 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고 [Binding] 2 얻음\n이후 매 턴 시작 시 [Vulnerable] 2 , [Enhancement] 1 얻음
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103801].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Vulnerable], [Enhancement]
   znaczenie tagów: [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: When Staggered, recover from Stagger next turn and gain 2 [Binding]\nEvery subsequent Turn Start: gain 2 [Vulnerable] and 1 [Enhancement]
   PL: Po przełamaniu w następnej turze wychodzi z niego i zyskuje: [Binding] 2\nOdtąd na początku każdej tury zyskuje: [Vulnerable] 2 , [Enhancement] 1
357. [[a1c9p1] Pasywka wroga [9103802] — nazwa] 분홍 리본
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103802].name
   limit: do 40 znaków
   EN: Pink Ribbons
   PL: Różowe wstążki
358. [[a1c9p1] Pasywka wroga [9103802] — opis] 합 승리시 [PinkRibbon_Ishmael] 1 부여
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PinkRibbon_Ishmael]
   znaczenie tagów: [PinkRibbon_Ishmael] = 분홍 리본 / Pink Ribbons
   EN: Clash Win: inflict 1 [PinkRibbon_Ishmael]
   PL: Po wygranym starciu nakłada: [PinkRibbon_Ishmael] 1

## [a1c9p2] Wróg / część: Enemies-a1c9p2
- plik gry: `Enemies-a1c9p2.json`

359. [[a1c9p2] Wróg / część [1325] — nazwa] 검지 제자 - 소라
   źródło: Enemies-a1c9p2.json :: dataList[id=1325].name
   limit: do 40 znaków
   EN: The Index Apprentice - Sora
   PL: Uczennica Wskaziciela - Sora
360. [[a1c9p2] Wróg / część [132501] — nazwa] 몸통
   źródło: Enemies-a1c9p2.json :: dataList[id=132501].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
361. [[a1c9p2] Wróg / część [132501] — opis] 부위
   źródło: Enemies-a1c9p2.json :: dataList[id=132501].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
362. [[a1c9p2] Wróg / część [1322] — nazwa] 소지 아비 - 시오미 요루
   źródło: Enemies-a1c9p2.json :: dataList[id=1322].name
   limit: do 50 znaków
   EN: The Pinky Nursefather - Shiomi Yoru
   PL: Ojciec Małego Palca - Shiomi Yoru
363. [[a1c9p2] Wróg / część [132201] — nazwa] 몸통
   źródło: Enemies-a1c9p2.json :: dataList[id=132201].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [[a1c9p2] Wróg / część [132201] — opis] 부위
   źródło: Enemies-a1c9p2.json :: dataList[id=132201].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p2] Dymek bojowy: BattleSpeechBubbleDlg-a1c9p2
- plik gry: `BattleSpeechBubbleDlg-a1c9p2.json`

365. [[a1c9p2] Dymek bojowy [9SV-BAT18-01] — opis] 검지 제자 턴 종료 시, 해금 - I 얻을 때
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-01].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 종료 시, 해금 - I 얻을 때
   PL: Uczennica Wskaziciela: na koniec tury, gdy zyskuje Odblokowanie - I
366. [[a1c9p2] Dymek bojowy [9SV-BAT18-01] — kwestia] 가족끼리는 서, 서로 돕는 거랬어요.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-01].dlg
   limit: do 120 znaków
   EN: I was told family should h-help each other.
   PL: Mówili, że rodzina p-powinna sobie pomagać.
367. [[a1c9p2] Dymek bojowy [9SV-BAT18-02] — opis] 검지 제자 턴 시작 시, 최초 E.G.O 발현 연출
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-02].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 시작 시, 최초 E.G.O 발현 연출
   PL: Uczennica Wskaziciela: na początku tury, inscenizacja pierwszego przejawienia E.G.O
368. [[a1c9p2] Dymek bojowy [9SV-BAT18-02] — kwestia] 대행. 시, 시작할게요.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-02].dlg
   limit: do 120 znaków
   EN: Procuration. C-commencing now.
   PL: Pełnomocnictwo. Z-zaczynam.
369. [[a1c9p2] Dymek bojowy [9SV-BAT18-03] — opis] 검지 제자 턴 시작 시, E.G.O 발현 연출
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-03].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 시작 시, E.G.O 발현 연출
   PL: Uczennica Wskaziciela: na początku tury, inscenizacja przejawienia E.G.O
370. [[a1c9p2] Dymek bojowy [9SV-BAT18-03] — kwestia] 결정. 해금. 초월.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-03].dlg
   limit: do 120 znaków
   EN: Decide. Unlock. Transcend.
   PL: Decyzja. Odblokowanie. Transcendencja.
371. [[a1c9p2] Dymek bojowy [9SV-BAT18-04] — opis] 검지 제자 턴 종료 시, 해금 - II 얻을 때
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-04].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 종료 시, 해금 - II 얻을 때
   PL: Uczennica Wskaziciela: na koniec tury, gdy zyskuje Odblokowanie - II
372. [[a1c9p2] Dymek bojowy [9SV-BAT18-04] — kwestia] 지령은… 거, 거스를 수 없어요.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-04].dlg
   limit: do 120 znaków
   EN: The Prescript... c-cannot be defied.
   PL: Nakazowi… n-nie można się sprzeciwić.
373. [[a1c9p2] Dymek bojowy [9SV-BAT18-05] — opis] 검지 제자 턴 종료 시, 해금 - III 얻을 때
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-05].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 종료 시, 해금 - III 얻을 때
   PL: Uczennica Wskaziciela: na koniec tury, gdy zyskuje Odblokowanie - III
374. [[a1c9p2] Dymek bojowy [9SV-BAT18-05] — kwestia] <i><color=#50acff>(비프음)</color></i> 저, 저도 그렇게 생각해요. <i><color=#50acff>(비프음)</color></i>
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-05].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#50acff>, </color>, </i>
   EN: <i><color=#50acff>*beep*</color></i> I... I think so, too.<i><color=#50acff>*beep*</color></i>
   PL: <i><color=#50acff>(bip)</color></i> J-ja też tak myślę. <i><color=#50acff>(bip)</color></i>
375. [[a1c9p2] Dymek bojowy [9SV-BAT18-06] — opis] 검지 제자 턴 시작 시, 압박감 또는 압박감-신이 처음으로 3이 되었을 때 <중>
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-06].desc
   limit: do 120 znaków
   EN: 검지 제자 턴 시작 시, 압박감 또는 압박감-신이 처음으로 3이 되었을 때 <중>
   PL: Uczennica Wskaziciela: na początku tury, gdy Presja lub Presja-Shin po raz pierwszy osiągnie 3 <walka środkowa>
376. [[a1c9p2] Dymek bojowy [9SV-BAT18-06] — kwestia] <i><color=#50acff>(비프음)</color></i> 별. 시선. 거울. 벌레. …벼려진 검. 마, 맞는 것 같아요. 지령은, 여, 여러분을 가리키고 있어요.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-06].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#50acff>, </color>, </i>
   EN: <i><color=#50acff>*beep*</color></i> "Star," "Gaze," "Mirror," "Bugs"... "Tempered Sword." I... I think it's correct! The Prescript p-points toward you.
   PL: <i><color=#50acff>(bip)</color></i> Gwiazda. Spojrzenie. Lustro. Robak. …Hartowany miecz. T-to chyba się zgadza. Nakaz w-wskazuje na was.
377. [[a1c9p2] Dymek bojowy [9SV-BAT18-07] — opis] 검지 제자 검지의 지령 대상을 공격하여 대상 처치 시
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-07].desc
   limit: do 120 znaków
   EN: 검지 제자 검지의 지령 대상을 공격하여 대상 처치 시
   PL: Uczennica Wskaziciela: po zabiciu atakiem celu Nakazu Wskaziciela
378. [[a1c9p2] Dymek bojowy [9SV-BAT18-07] — kwestia] 나, 나쁘게 생각하지 말아주세요.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-07].dlg
   limit: do 120 znaków
   EN: D-don't think too ill of me, please.
   PL: P-proszę nie myśleć o mnie źle.
379. [[a1c9p2] Dymek bojowy [9SV-BAT18-11] — opis] 검지 제자 수갑 스킬 4 - 필살기 (132504) 또는 E.G.O 발현 스킬 4 - 필살기 (132508) 사용 시
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-11].desc
   limit: do 120 znaków
   EN: 검지 제자 수갑 스킬 4 - 필살기 (132504) 또는 E.G.O 발현 스킬 4 - 필살기 (132508) 사용 시
   PL: Uczennica Wskaziciela: superatak: umiejętność 4 w kajdankach (132504) lub z E.G.O (132508)
380. [[a1c9p2] Dymek bojowy [9SV-BAT18-11] — kwestia] <i><color=#50acff>(비프음)</color></i> 운명적. 절대적.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-11].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#50acff>, </color>, </i>
   EN: <i><color=#50acff>*beep*</color></i> Preordained. Absolute.
   PL: <i><color=#50acff>(bip)</color></i> Przeznaczone. Absolutne.
381. [[a1c9p2] Dymek bojowy [9SV-BAT18-12] — opis] 검지 제자 수갑 스킬 4 - 필살기 (132504) 또는 E.G.O 발현 스킬 4 - 필살기 (132508) 사용하여 합 패배 이후 파괴불가코인으로 공격 시
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-12].desc
   limit: do 120 znaków
   EN: 검지 제자 수갑 스킬 4 - 필살기 (132504) 또는 E.G.O 발현 스킬 4 - 필살기 (132508) 사용하여 합 패배 이후 파괴불가코인으로 공격 시
   PL: Uczennica Wskaziciela: atak Niezniszczalną Monetą po przegranym starciu superatakiem (132504/132508)
382. [[a1c9p2] Dymek bojowy [9SV-BAT18-12] — kwestia] 운명은, 이, 이미 정해졌어요!
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-12].dlg
   limit: do 120 znaków
   EN: O-our fates are a-already determined!
   PL: Los j-już został przesądzony!
383. [[a1c9p2] Dymek bojowy [9SV-BAT18-13-1] — opis] 검지 제자 E.G.O 발현 스킬 5 - 초필살기 (132509) 사용 시
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-13-1].desc
   limit: do 120 znaków
   EN: 검지 제자 E.G.O 발현 스킬 5 - 초필살기 (132509) 사용 시
   PL: Uczennica Wskaziciela: przy użyciu umiejętności 5 z przejawionym E.G.O - ostatecznego ataku (132509)
384. [[a1c9p2] Dymek bojowy [9SV-BAT18-13-1] — kwestia] <i><color=#50acff>(비프음)</color></i> 나, 나아가야 해. 그, 그림자를 따라...!
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-13-1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#50acff>, </color>, </i>
   EN: <i><color=#50acff>*beep*</color></i> I... I have to move forward... F-follow the shadow...!
   PL: <i><color=#50acff>(bip)</color></i> M-muszę iść naprzód. Z-za cieniem…!
385. [[a1c9p2] Dymek bojowy [9SV-BAT18-13-2] — opis] 검지 제자 E.G.O 발현 스킬 5 - 초필살기 (132509) 사용 시
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-13-2].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [[a1c9p2] Dymek bojowy [9SV-BAT18-13-2] — kwestia] 그림자를 따라… 보, 본망으로.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT18-13-2].dlg
   limit: do 120 znaków
   EN: Follow the shadow... toward my immanent yearning, from which this Mang is born.
   PL: Za cieniem… ku n-najgłębszemu pragnieniu.
387. [[a1c9p2] Dymek bojowy [9SV-BAT1-01] — opis] 등장 대사 (중 전투에서만 사용)
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-01].desc
   limit: do 120 znaków
   EN: 등장 대사 (중 전투에서만 사용)
   PL: Kwestia na wejście (tylko w walce środkowej)
388. [[a1c9p2] Dymek bojowy [9SV-BAT1-01] — kwestia] 오래 걸리지는 않을 겁니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-01].dlg
   limit: do 120 znaków
   EN: This won't take long.
   PL: To nie potrwa długo.
389. [[a1c9p2] Dymek bojowy [9SV-BAT1-02] — opis] 4스킬을 사용한 다음 턴 시작시 (중 전투에서만 사용)
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-02].desc
   limit: do 120 znaków
   EN: 4스킬을 사용한 다음 턴 시작시 (중 전투에서만 사용)
   PL: Na początku tury po użyciu umiejętności 4 (tylko w walce środkowej)
390. [[a1c9p2] Dymek bojowy [9SV-BAT1-02] — kwestia] 이제 결착을 낼 시간입니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-02].dlg
   limit: do 120 znaków
   EN: Time to end this.
   PL: Czas to rozstrzygnąć.
391. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2] — opis] 3스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2].desc
   limit: do 120 znaków
   EN: 3스킬
   PL: Umiejętność 3
392. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2] — kwestia] 궁니르.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2].dlg
   limit: do 120 znaków
   EN: Gungnir.
   PL: Gungnir.
393. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_1] — opis] 4스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_1].desc
   limit: do 120 znaków
   EN: 4스킬
   PL: Umiejętność 4
394. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_1] — kwestia] 빈틈을 만들겠습니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_1].dlg
   limit: do 120 znaków
   EN: Allow me to carve out an opening.
   PL: Zrobię wyłom.
395. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_2] — opis] 4스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_2].desc
   (powtórzenie elementu 393 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_2] — kwestia] 지금입니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_2].dlg
   limit: do 120 znaków
   EN: Now.
   PL: Teraz.
397. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2] — opis] 5스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2].desc
   limit: do 120 znaków
   EN: 5스킬
   PL: Umiejętność 5
398. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2] — kwestia] 회수.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2].dlg
   limit: do 120 znaków
   EN: Return to me.
   PL: Wracaj.
399. [[a1c9p2] Dymek bojowy [9SV-BAT1-08] — opis] 가드(원호방어) 1
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-08].desc
   limit: do 120 znaków
   EN: 가드(원호방어) 1
   PL: Garda (Osłanianie) 1
400. [[a1c9p2] Dymek bojowy [9SV-BAT1-08] — kwestia] 여기는 제가 맡겠습니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-08].dlg
   limit: do 120 znaków
   EN: I'll take it from here.
   PL: Tu ja przejmę.
401. [[a1c9p2] Dymek bojowy [9SV-BAT1-09] — opis] 가드(원호방어) 2
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-09].desc
   limit: do 120 znaków
   EN: 가드(원호방어) 2
   PL: Garda (Osłanianie) 2
402. [[a1c9p2] Dymek bojowy [9SV-BAT1-09] — kwestia] 잠시 뒤로 물러나시겠습니까.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-09].dlg
   limit: do 120 znaków
   EN: Could you step back for a moment?
   PL: Proszę się na chwilę cofnąć.
403. [[a1c9p2] Dymek bojowy [9SV-BAT1-10] — opis] 가드(원호방어) 3
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-10].desc
   limit: do 120 znaków
   EN: 가드(원호방어) 3
   PL: Garda (Osłanianie) 3
404. [[a1c9p2] Dymek bojowy [9SV-BAT1-10] — kwestia] 주어진 일을 했을 뿐입니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-10].dlg
   limit: do 120 znaków
   EN: Only doing my duties.
   PL: Robię tylko, co do mnie należy.
405. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-01] — opis] 5스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-01].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-01] — kwestia] 회수.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-01].dlg
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-02] — opis] 5스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-02].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-02] — kwestia] 회수.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-02].dlg
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-03] — opis] 5스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-03].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [[a1c9p2] Dymek bojowy [9SV-BAT1-06_2-03] — kwestia] 회수.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-06_2-03].dlg
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2-01] — opis] 3스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2-01].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2-01] — kwestia] 궁니르.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2-01].dlg
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2-02] — opis] 3스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2-02].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [[a1c9p2] Dymek bojowy [9SV-BAT1-04_2-02] — kwestia] 궁니르.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-04_2-02].dlg
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_1-01] — opis] 4스킬
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_1-01].desc
   (powtórzenie elementu 393 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [[a1c9p2] Dymek bojowy [9SV-BAT1-05_1-01] — kwestia] 빈틈을 만들겠습니다.
   źródło: BattleSpeechBubbleDlg-a1c9p2.json :: dataList[id=9SV-BAT1-05_1-01].dlg
   (powtórzenie elementu 394 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p2] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c9p2
- grupa rozdziału/trybu: `a1c9p2` · plik: `Skills_Abnormality-a1c9p2.json`

417. [Umiejętność wroga [132001] (ulepszenie 1) — nazwa] 화염 강타
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132001].levelList[level=1].name
   limit: do 40 znaków
   EN: Flame Strike
   PL: Płomienne uderzenie
418. [Umiejętność wroga [132001] (ulepszenie 1) — opis] [WhenUse] [MRcAiBa] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132001].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [MRcAiBa]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [MRcAiBa] = 불씨 / Ember
   EN: [WhenUse] Gain 1 [MRcAiBa]
   PL: [WhenUse] Zyskuje: [MRcAiBa] 1
419. [Umiejętność wroga [132001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여, [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5 (licznik +3)
420. [Umiejętność wroga [132002] (ulepszenie 1) — nazwa] 홍염익
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132002].levelList[level=1].name
   limit: do 40 znaków
   EN: Ardor Blossom Pinions
   PL: Skrzydła Płomiennego Kwiatu
421. [Umiejętność wroga [132002] (ulepszenie 1) — opis] [WhenUse] [MRcAiBa] 2 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [MRcAiBa]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [MRcAiBa] = 불씨 / Ember
   EN: [WhenUse] Gain 2 [MRcAiBa]
   PL: [WhenUse] Zyskuje: [MRcAiBa] 2
422. [Umiejętność wroga [132002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonResistDown] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CrimsonResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrimsonResistDown] = 분노 내성 약화 / Wrath Resist Down
   EN: [OnSucceedAttack] Inflict 2 [CrimsonResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [CrimsonResistDown] 2
423. [Umiejętność wroga [132003] (ulepszenie 1) — nazwa] 점화
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].name
   limit: do 40 znaków
   EN: Spark
   PL: Podpalenie
424. [Umiejętność wroga [132003] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 횟수 2 증가\n[WinDuel] 대상의 [Combustion]만큼 [Combustion] 부여\n[DefeatDuel] 아래 효과 적용\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬이 분노 속성 스킬이면, 대상의 [Combustion] 제거\n- [Combustion], [Combustion] 횟수 부여량이 절반으로 감소함
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [WinDuel], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Inflict +2 [Combustion] Count\n[WinDuel] Inflict [Combustion] equal to [Combustion] on target\n[DefeatDuel] Gain the following effects:\n- Damage dealt by this Skill cannot Stagger the target\n- If this is a Wrath Skill, remove [Combustion] on the target\n- Halve the amount of [Combustion] and [Combustion] Count this Skill inflicts
   PL: [WhenUse] [Combustion] celu: licznik +2\n[WinDuel] Nakłada: [Combustion] równe wartości efektu [Combustion] celu\n[DefeatDuel] Działają poniższe efekty\n- Obrażenia tej umiejętności nie przełamują celu\n- Jeśli umiejętność jest typu Gniew, usuwa efekt [Combustion] celu\n- Nakładany [Combustion] i jego licznik są o połowę mniejsze
425. [Umiejętność wroga [132003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Umiejętność wroga [132003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [MRcAiBb]가 3 이상이면,\n- [Combustion] 10 부여\n- [Combustion] 횟수 2 증가\n- [MRcAiBc] 2 부여\n- [MRcAiBb] 전부 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [MRcAiBb], [Combustion], [MRcAiBc]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [MRcAiBb] = 아른거리는 불씨 / Shimmering Ember; [Combustion] = 화상 / Burn; [MRcAiBc] = 점화 / Spark
   EN: [UnBrokenCoinOnSucceedAttack] If target has 3+ [MRcAiBb]...\n- Inflict 10 [Combustion]\n- Inflict +2 [Combustion] Count\n- Inflict 2 [MRcAiBc]\n- [MRcAiBb] expires completely
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli [MRcAiBb] celu wynosi co najmniej 3:\n- Nakłada: [Combustion] 10\n- Nakłada: [Combustion] (licznik +2)\n- Nakłada: [MRcAiBc] 2\n- Usuwa cały efekt [MRcAiBb]
427. [Umiejętność wroga [132003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność wroga [132003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 6 부여, [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion] and +4 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 6 (licznik +4)
429. [Umiejętność wroga [132003] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [CrimsonResistDown] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 422 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Umiejętność wroga [132004] (ulepszenie 1) — nazwa] 분진 폭발
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].name
   limit: do 40 znaków
   EN: Dust Explosion
   PL: Wybuch pyłu
431. [Umiejętność wroga [132004] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion]이 5이상이면, 이 스킬의 합 위력 +2
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] If target has 5+ [Combustion], this Skill gains Clash Power +2
   PL: [WhenUse] Jeśli [Combustion] celu wynosi co najmniej 5: siła starcia tej umiejętności +2
432. [Umiejętność wroga [132004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] Licznik efektu [Combustion] celu rośnie o liczbę umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze
433. [Umiejętność wroga [132004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 홍염 나방이 사용하는 분노 스킬 수만큼 [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Against the enemy with the slowest Speed, inflict [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] Licznik efektu [Combustion] najwolniejszego wroga rośnie o liczbę umiejętności typu Gniew używanych przez Ćmę Płomiennego Kwiatu
434. [Umiejętność wroga [132004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttack] Nakłada: [Combustion] o wartości równej liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze
435. [Umiejętność wroga [132004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 가장 느린 적에게 홍염 나방이 사용하는 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] Against the enemy with the lowest Speed, inflict [Combustion] equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [OnSucceedAttackHead] Nakłada na najwolniejszego wroga: [Combustion] o wartości równej liczbie umiejętności typu Gniew używanych przez Ćmę Płomiennego Kwiatu
436. [Umiejętność wroga [132005] (ulepszenie 1) — nazwa] 홍염살
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].name
   limit: do 40 znaków
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu
437. [Umiejętność wroga [132005] (ulepszenie 1) — opis] (이번 턴에 홍염 나방이 사용할 분노 스킬 수 x 2)만큼 합 위력 증가\n[WhenUse] 모든 적에게 (홍염 나방이 사용하는 분노 스킬 수 x 2)만큼 [Combustion] 부여\n[DefeatDuel] 아래 효과 적용\n- 이 공격 스킬이 가하는 피해는 0이 됨\n- 모든 대상의 [Combustion] 제거\n- 이 스킬의 [Combustion], [Combustion] 횟수 부여량이 절반으로 감소함
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Gain Clash Power equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2)\n[WhenUse] Inflict (# of Wrath Skills that the Ardor Blossom Moth will use this turn x2) [Combustion] to all enemies\n[DefeatDuel] Gain the following effects:\n- This Attack Skill deals 0 damage\n- Remove [Combustion] from all targets\n- Halve the amount of [Combustion] and [Combustion] Count this Skill inflicts
   PL: Siła starcia rośnie o (liczba umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze, x 2)\n[WhenUse] Nakłada na wszystkich wrogów: [Combustion] o wartości (liczba umiejętności typu Gniew Ćmy x 2)\n[DefeatDuel] Działają poniższe efekty\n- Obrażenia zadawane tą umiejętnością ataku wynoszą 0\n- Usuwa efekt [Combustion] wszystkich celów\n- Nakładany przez tę umiejętność [Combustion] i jego licznik są o połowę mniejsze
438. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Against the enemy with the slowest Speed, Inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na najwolniejszego wroga: [Combustion] równy liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze, i zwiększa licznik tego efektu
441. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 피해량의 70%만큼 흐트러짐 손상 입힘
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Raise the target's Stagger Threshold by 70% of damage dealt
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje obrażenia przełamania równe 70% zadanych obrażeń
446. [Umiejętność wroga [132005] (ulepszenie 1) — moneta 3, efekt 3 — opis] - 이 피해로 흐트러짐 상태가 된 적에게 [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: - Inflict 10 [Combustion] against targets that have been Staggered by this
   PL: - Nakłada: [Combustion] 10 na wrogów przełamanych tymi obrażeniami
447. [Umiejętność wroga [132006] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132006].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
448. [Umiejętność wroga [132006] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion] 4당 기본 위력 +1 (최대 3)\n[WhenUse] 대상에게 [Combustion] 4 부여\n[OnSucceedEvade] 다음 턴에 [MRcAiBa] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132006].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Combustion], [OnSucceedEvade], [MRcAiBa]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [MRcAiBa] = 불씨 / Ember
   EN: [WhenUse] Base Power +1 for every 4 [Combustion] on target (max 3)\n[WhenUse] Inflict 4 [Combustion]\n[OnSucceedEvade] Gain 1 [MRcAiBa] next turn
   PL: [WhenUse] Moc bazowa +1 za każde 4 punkty efektu [Combustion] celu (maks. 3)\n[WhenUse] Nakłada: [Combustion] 4\n[OnSucceedEvade] Zyskuje na następną turę: [MRcAiBa] 1
449. [Umiejętność wroga [132007] (ulepszenie 1) — nazwa] 불씨 지피기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132007].levelList[level=1].name
   limit: do 40 znaków
   EN: Stoke the Flames
   PL: Podsycanie ognia
450. [Umiejętność wroga [132007] (ulepszenie 1) — opis] [CantDuel] [CantChangeTarget]\n이 공격 스킬이 가하는 피해는 0이 됨
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132007].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantDuel] [CantChangeTarget]\nDamage dealt by this Attack Skill is fixed to 0
   PL: [CantDuel] [CantChangeTarget]\nObrażenia zadawane tą umiejętnością ataku wynoszą 0
451. [Umiejętność wroga [132007] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [MRcAiBb] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132007].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MRcAiBb]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MRcAiBb] = 아른거리는 불씨 / Shimmering Ember
   EN: [OnSucceedAttack] Inflict 2 [MRcAiBb] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [MRcAiBb] 2
452. [Umiejętność wroga [132101] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132101].levelList[level=1].name
   limit: do 40 znaków
   EN: Bite
   PL: Rozszarpanie zębami
453. [Umiejętność wroga [132101] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 2 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 기본 위력 +2\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132101].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 2 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Base Power +2\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 2\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Zużywa: [SelfCharge] 1
454. [Umiejętność wroga [132101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [132102] (ulepszenie 1) — nazwa] 꼬리찌르기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132102].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Poke
   PL: Dźgnięcie ogonem
456. [Umiejętność wroga [132102] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 2 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132102].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 2 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 2\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\n[DefeatDuel] Zużywa: [SelfCharge] 1
457. [Umiejętność wroga [132102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [132102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 2
459. [Umiejętność wroga [132103] (ulepszenie 1) — nazwa] 감아 조이기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132103].levelList[level=1].name
   limit: do 40 znaków
   EN: Wrapping Coil
   PL: Oplecenie i ściśnięcie
460. [Umiejętność wroga [132103] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 3 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 기본 위력 +2\n[DefeatDuel] [SelfCharge] 1 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132103].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 3 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Base Power +2\n[DefeatDuel] Lose 1 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 3\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Zużywa: [SelfCharge] 1
461. [Umiejętność wroga [132103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Umiejętność wroga [132103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 2
463. [Umiejętność wroga [132103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Binding] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Binding] 2
464. [Umiejętność wroga [132104] (ulepszenie 1) — nazwa] 전류 주입
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132104].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Load
   PL: Ładunek elektryczny
465. [Umiejętność wroga [132104] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n대상에게 [Paralysis]가 있다면 피해량 +30%\n[DefeatDuel] [SelfCharge] 2 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132104].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [Paralysis], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 1 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\nIf target has [Paralysis], deal +30% damage\n[DefeatDuel] Lose 2 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%\n[DefeatDuel] Zużywa: [SelfCharge] 2
466. [Umiejętność wroga [132104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [132104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 3
468. [Umiejętność wroga [132105] (ulepszenie 1) — nazwa] 전기 방류
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132105].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie prądu
469. [Umiejętność wroga [132105] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n[WhenUse] 자신의 [SelfCharge]이 5 이상이면, 코인 위력 +1\n대상에게 [Paralysis]가 있다면 피해량 +30%\n[DefeatDuel] [SelfCharge] 3 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132105].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [WhenUse], [Paralysis], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [Paralysis] = 마비 / Paralyze; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 1 [SelfCharge]\n[WhenUse] At 5+ [SelfCharge], Coin Power +1\nIf target has [Paralysis], deal +30% damage\n[DefeatDuel] Lose 3 [SelfCharge]
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\n[WhenUse] Jeśli [SelfCharge] na sobie wynosi co najmniej 5: moc monety +1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%\n[DefeatDuel] Zużywa: [SelfCharge] 3
470. [Umiejętność wroga [132105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [132105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [132105] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132105].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [132106] (ulepszenie 1) — nazwa] 전기 방출
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132106].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Discharge
   PL: Wyładowanie elektryczne
474. [Umiejętność wroga [132106] (ulepszenie 1) — opis] [StartBattle] [SelfCharge] 1 얻음\n대상에게 [Paralysis]가 있다면 피해량 +30%
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132106].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SelfCharge], [Paralysis]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SelfCharge] = 자가 충전 / Self-charge; [Paralysis] = 마비 / Paralyze
   EN: [StartBattle] Gain 1 [SelfCharge]\nIf target has [Paralysis], deal +30% damage
   PL: [StartBattle] Zyskuje: [SelfCharge] 1\nJeśli cel ma efekt [Paralysis]: obrażenia +30%
475. [Umiejętność wroga [132106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 462 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [132106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 5 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 5 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 5
477. [Umiejętność wroga [132107] (ulepszenie 1) — nazwa] 초고압 전기 방출
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].name
   limit: do 50 znaków
   EN: High-voltage Electric Discharge
   PL: Wysokonapięciowe wyładowanie
478. [Umiejętność wroga [132107] (ulepszenie 1) — opis] [WhenUse] 가지고 있는 [SelfCharge] 전부 소모하고, 소모한 [SelfCharge]이 10 이상이면, 합 위력 +5\n[DefeatDuel] 이 공격 스킬이 가하는 피해는 0이 됨
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SelfCharge], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SelfCharge] = 자가 충전 / Self-charge; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Lose all [SelfCharge] on self; if this unit lost 10+ [SelfCharge], gain Clash Power +5\n[DefeatDuel] This Attack Skill deals 0 damage
   PL: [WhenUse] Zużywa cały posiadany efekt [SelfCharge]; jeśli zużyty [SelfCharge] wynosi co najmniej 10: siła starcia +5\n[DefeatDuel] Obrażenia zadawane tą umiejętnością ataku wynoszą 0
479. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 메인 대상에게 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vulnerable] on the main target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na główny cel: [Vulnerable] 2
481. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ElectricStorage] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ElectricStorage]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ElectricStorage] = 축전 / Capacitor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ElectricStorage]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [ElectricStorage] 1
483. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 메인 대상에게 [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis] on the main target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na główny cel: [Paralysis] 3
484. [Umiejętność wroga [132107] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] 대상이 [ElectricStorage] 상태일 때, 최종 피해량의 40%만큼 고정 피해
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132107].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ElectricStorage]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ElectricStorage] = 축전 / Capacitor
   EN: [OnSucceedAttack] If target has [ElectricStorage], deal 40% of final damage dealt as fixed damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [ElectricStorage]: stałe obrażenia równe 40% końcowych obrażeń
485. [Umiejętność wroga [132108] (ulepszenie 1) — nazwa] 똬리틀기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132108].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
486. [Umiejętność wroga [132108] (ulepszenie 1) — opis] [StartBattle] 머리 부위 현재 체력만큼 보호막 얻음\n[EndBattle] 머리 부위에 보호막이 있으면, 다음 턴에 [SelfCharge] 10 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132108].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [EndBattle], [SelfCharge]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [EndBattle] = [턴 종료 시] / [Turn End]; [SelfCharge] = 자가 충전 / Self-charge
   EN: [StartBattle] The Head Part gains Shield by its current HP\n[EndBattle] If the Head Part has Shield, gain 10 [SelfCharge] next turn
   PL: [StartBattle] Zyskuje Tarczę równą obecnemu HP części Głowa\n[EndBattle] Jeśli część Głowa ma Tarczę: zyskuje na następną turę: [SelfCharge] 10
487. [Umiejętność wroga [132109] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132109].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Head
   PL: Wijąca się głowa
488. [Umiejętność wroga [132109] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n<color=#ff6000><mark color=#ff000040><b><u>대상이 수비 스킬을 사용했으면 피해량 -100%</color></mark></b></u>\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[EndSkill] 일방 공격이었으면, [SelfCharge] 1 소모\n- 공격한 대상이 수비 스킬을 사용했으면, [SelfCharge] 1 추가 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132109].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Paralysis], [SelfCharge], [WhenUse], [EndSkill]
   znaczenie tagów: [Paralysis] = 마비 / Paralyze; [SelfCharge] = 자가 충전 / Self-charge; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Prioritizes targets with the least HP\nIf target has [Paralysis], deal +50% damage\n<color=#ff6000><mark color=#ff000040><b><u>If target has used a Defense Skill, deal -100% damage</color></mark></b></u>\nBase Power +1 for every [SelfCharge]\n[WhenUse] Lose 1 [SelfCharge]\n[EndSkill] If it was an Unopposed Attack, lose 1 [SelfCharge]\n- If the target attacked by this Skill used a Defense Skill, lose 1 more [SelfCharge]
   PL: Atakuje najpierw wroga z najniższym HP\nJeśli cel ma efekt [Paralysis]: obrażenia +50%\n<color=#ff6000><mark color=#ff000040><b><u>Jeśli cel użył umiejętności obronnej: obrażenia -100%</color></mark></b></u>\nMoc bazowa +1 za każdy punkt efektu [SelfCharge]\n[WhenUse] Zużywa: [SelfCharge] 1\n[EndSkill] Po ataku jednostronnym zużywa: [SelfCharge] 1\n- Jeśli atakowany cel użył umiejętności obronnej, dodatkowo zużywa: [SelfCharge] 1
489. [Umiejętność wroga [132109] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132109].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [132109] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132109].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność wroga [132110] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132110].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Tail
   PL: Wijący się ogon
492. [Umiejętność wroga [132110] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n대상에게 [Paralysis]가 있다면 피해량 +50%\n<color=#ff6000><mark color=#ff000040><b><u>대상이 수비 스킬을 사용했으면 피해량 -100%</color></mark></b></u>\n[SelfCharge] 1당 기본 위력 +1\n[WhenUse] [SelfCharge] 1 소모\n[EndSkill] 일방 공격이었으면, [SelfCharge] 1 소모\n- 공격한 대상이 수비 스킬을 사용했으면, [SelfCharge] 1 추가 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132110].levelList[level=1].desc
   (powtórzenie elementu 488 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność wroga [132110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
494. [Umiejętność wroga [132110] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132110].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność wroga [132110] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132110].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [132201] (ulepszenie 1) — nazwa] 이연[二連]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132201].levelList[level=1].name
   limit: do 40 znaków
   EN: Twinslash [二連]
   PL: Podwójne cięcie
497. [Umiejętność wroga [132201] (ulepszenie 1) — opis] [WhenUse] [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
498. [Umiejętność wroga [132201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Umiejętność wroga [132201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Umiejętność wroga [132202] (ulepszenie 1) — nazwa] 삼연[三連]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132202].levelList[level=1].name
   limit: do 40 znaków
   EN: Tripleslash [三連]
   PL: Potrójne cięcie
501. [Umiejętność wroga [132202] (ulepszenie 1) — opis] [WhenUse] [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +3 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +3)
502. [Umiejętność wroga [132202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [132202] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [132202] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132202].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [132203] (ulepszenie 1) — nazwa] 쾌섬[快閃]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].name
   limit: do 40 znaków
   EN: Swift Glimmer [快閃]
   PL: Szybki błysk
506. [Umiejętność wroga [132203] (ulepszenie 1) — opis] [OnDirectAttack] [Breath] 5 얻음\n[DefeatDuel] 가중치 -2
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnDirectAttack], [Breath], [DefeatDuel]
   znaczenie tagów: [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]; [Breath] = 호흡 / Poise; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [OnDirectAttack] Gain 5 [Breath]\n[DefeatDuel] -2 Atk Weight
   PL: [OnDirectAttack] Zyskuje: [Breath] 5\n[DefeatDuel] Waga ataku -2
507. [Umiejętność wroga [132203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność wroga [132203] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: +30% Damage on Critical Hit
   PL: Obrażenia krytyczne +30%
509. [Umiejętność wroga [132203] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [132203] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [PhantomIncision] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict 1 [PhantomIncision]
   PL: [OnSucceedAttack] Nakłada: [PhantomIncision] 1
511. [Umiejętność wroga [132203] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [PhantomIncision] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132203].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [PhantomIncision]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [PhantomIncision] 1
512. [Umiejętność wroga [132204] (ulepszenie 1) — nazwa] 무형참[無形斬]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].name
   limit: do 40 znaków
   EN: Formless Cut [無形斬]
   PL: Bezkształtne cięcie
513. [Umiejętność wroga [132204] (ulepszenie 1) — opis] [WideAreaRampage]\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [DefeatDuel]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WideAreaRampage]\nCan Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WideAreaRampage]\nMożna z nią podjąć starcie niezależnie od szybkości; do końca umiejętności nie ulega przełamaniu\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
514. [Umiejętność wroga [132204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Umiejętność wroga [132204] (ulepszenie 1) — moneta 1, efekt 2 — opis] 이 코인 재사용 (최대 4회)
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: Reuse this Coin (4 times max)
   PL: Ponownie używa tej monety (maks. 4 razy)
516. [Umiejętność wroga [132204] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Umiejętność wroga [132204] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [PhantomIncision] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [132204] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] [PhantomIncision] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Umiejętność wroga [132205] (ulepszenie 1) — nazwa] 공간참[空間斬]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].name
   limit: do 40 znaków
   EN: Rend Space [空間斬]
   PL: Cięcie przestrzeni
520. [Umiejętność wroga [132205] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel], [EndSkill]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: Można z nią podjąć starcie niezależnie od szybkości; do końca umiejętności nie ulega przełamaniu\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Kończy tę turę
521. [Umiejętność wroga [132205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [132205] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: +100% Damage on Critical Hit
   PL: Obrażenia krytyczne +100%
523. [Umiejętność wroga [132205] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision]을 모두 소모</u></b></mark></color>하여, 각 대상 최대 체력의 (소모값)% 만큼 체력 피해
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Consume all [PhantomIncision] on target</u></b></mark></color> and deal ([PhantomIncision] consumed)% HP damage against each target, respectively
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Zużywa cały efekt [PhantomIncision]</u></b></mark></color> celu i zadaje każdemu celowi obrażenia HP równe (zużyta wartość)% jego maks. HP
524. [Umiejętność wroga [132206] (ulepszenie 1) — nazwa] 잔상보[殘像步]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132206].levelList[level=1].name
   limit: do 40 znaków
   EN: Phantom Step [殘像步]
   PL: Krok widma
525. [Umiejętność wroga [132206] (ulepszenie 1) — opis] [DefeatDuel] 대상의 <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision]이 절반으로 감소</u></b></mark></color> (소수점 버림)
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132206].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuel], [PhantomIncision]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Halve the [PhantomIncision] Stack on target</u></b></mark></color> (rounded down)
   PL: [DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision] celu zmniejsza się o połowę</u></b></mark></color> (z zaokrągleniem w dół)
526. [Umiejętność wroga [132207] (ulepszenie 1) — nazwa] 관망
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132207].levelList[level=1].name
   limit: do 40 znaków
   EN: Silent Regard
   PL: Obserwacja z Dystansu
527. [Umiejętność wroga [132207] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] [Reduction] 2 얻음</u></b></mark></color>\n[DefeatDuel] 대상의 정신력 5 회복
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132207].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [Reduction]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Gain 2 [Reduction]</u></b></mark></color>\n[DefeatDuel] Target heals 5 SP
   PL: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Zyskuje: [Reduction] 2</u></b></mark></color>\n[DefeatDuel] Cel odzyskuje 5 pkt Poczytalności
528. [Umiejętność wroga [132207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Umiejętność wroga [132208] (ulepszenie 1) — nazwa] 절명[絶命]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132208].levelList[level=1].name
   limit: do 40 znaków
   EN: Deathedge [絶命]
   PL: Kres życia
530. [Umiejętność wroga [132208] (ulepszenie 1) — opis] 이 스킬은 대상의 수비 스킬을 발동시키지 않음\n현재 체력 비율이 가장 낮은 대상 공격\n- 료슈 외 수감자를 우선 공격
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132208].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This Skill does not trigger the target's Defense Skill\nPrioritizes the target with the least HP percentage\n- Prioritizes targets that aren't Ryōshū
   PL: Ta umiejętność nie aktywuje umiejętności obronnych celu\nAtakuje cel z najniższym procentem HP\n- W pierwszej kolejności atakuje Grzeszników innych niż Ryōshū
531. [Umiejętność wroga [132208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 잃은 체력 1%당 [PhantomIncision] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict 1 [PhantomIncision] for every 1% missing HP on target
   PL: [OnSucceedAttack] Nakłada: [PhantomIncision] 1 za każdy 1% utraconego HP celu
532. [Umiejętność wroga [132208] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision]을 모두 소모</u></b></mark></color>하여, 대상 최대 체력의 (소모값)% 만큼 체력 피해
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132208].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Consume all [PhantomIncision] on target</u></b></mark></color> and deal ([PhantomIncision] consumed)% HP damage
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Zużywa cały efekt [PhantomIncision]</u></b></mark></color> celu i zadaje mu obrażenia HP równe (zużyta wartość)% maks. HP
533. [Umiejętność wroga [132209] (ulepszenie 1) — nazwa] 공간참-연[空間斬-緣]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].name
   limit: do 60 znaków
   EN: Rend Space - String Connection [空間斬-緣]
   PL: Cięcie przestrzeni - Więź
534. [Umiejętność wroga [132209] (ulepszenie 1) — opis] [WhenUse] 자신의 정신력이 10 이상이면 망을 1개 생성. 최종 위력 +5\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이 스킬에서 망을 생성했으면, 정신력 -10\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] At 10+ SP, generate 1 Mang. Final Power +5\nCan Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] If this skill generated 1 Mang, lose 10 SP\n[EndSkill] End this turn
   PL: [WhenUse] Jeśli Poczytalność wynosi co najmniej 10, tworzy 1 Mang. Moc końcowa +5\nMożna z nią podjąć starcie niezależnie od szybkości; do jej użycia nie ulega przełamaniu\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Jeśli ta umiejętność stworzyła Mang: Poczytalność -10\n[EndSkill] Kończy tę turę
535. [Umiejętność wroga [132209] (ulepszenie 1) — tekst klimatyczny] 공간을 베는 기술. 공간참. 공간을 베고자하는 마음은 검사들의 숙원이었고 다양한 방식으로 그 숙원에 도달했다.
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].flavor
   limit: do 240 znaków
   EN: A technique that cuts through space itself. Sundering the fabric of space has long been the ambition of those who live by the sword—a hard-won feat reached through divergent disciplines.
   PL: Technika cięcia przestrzeni. Cięcie przestrzeni. Pragnienie, by rozciąć przestrzeń, było odwiecznym marzeniem szermierzy, a dochodzili do niego różnymi drogami.
536. [Umiejętność wroga [132209] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [132209] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [132209] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision]을 모두 소모</u></b></mark></color>하여, 각 대상 최대 체력의 (소모값)% 만큼 체력 피해
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Umiejętność wroga [132209] (ulepszenie 1) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Breath]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise
   EN: [CriticalOnSucceedAttack] Gain 1 [Breath]
   PL: [CriticalOnSucceedAttack] Zyskuje: [Breath] 1
540. [Umiejętność wroga [132501] (ulepszenie 1) — nazwa] 머리 으깨기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132501].levelList[level=1].name
   limit: do 40 znaków
   EN: Skull Crushing
   PL: Miażdżenie czaszki
541. [Umiejętność wroga [132501] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132501].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] Gain +2 [Breath] Count
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +2)
542. [Umiejętność wroga [132501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
543. [Umiejętność wroga [132501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Umiejętność wroga [132502] (ulepszenie 1) — nazwa] 앗, 조용히 해주세요
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].name
   limit: do 40 znaków
   EN: Ah, Please be Quiet
   PL: Ach, proszę być cicho
545. [Umiejętność wroga [132502] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [Sinking], [StartBattle], [PressureOfPrescript], [IndexPrescriptTargetToPersonality], [SuperCoin], [DefeatDuel], [WhenUse]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [PressureOfPrescript] = 압박감 / Onus; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [WhenUse] = [사용시] / [On Use]
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> ostatnia moneta zmienia się w: [SuperCoin]\n[DefeatDuel] Obrażenia -50%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[WhenUse] Zyskuje: [Breath] 2
546. [Umiejętność wroga [132502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Umiejętność wroga [132502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [132502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking] and +1 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2 (licznik +1)
549. [Umiejętność wroga [132503] (ulepszenie 1) — nazwa] 빠,빨리 지령을 수행해야만…
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].name
   limit: do 60 znaków
   EN: I-I Have to Execute the Prescript Soon...!
   PL: T-trzeba czym prędzej wykonać Nakaz…
550. [Umiejętność wroga [132503] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 2이면, 대상 변경 불가</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>수비 스킬 발동 불가</u></b></mark></color>\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PressureOfPrescript], [Breath], [Sinking], [StartBattle], [IndexPrescriptTargetToPersonality], [SuperCoin], [DefeatDuel], [WhenUse]
   znaczenie tagów: [PressureOfPrescript] = 압박감 / Onus; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [WhenUse] = [사용시] / [On Use]
   EN: <color=#ff6000><mark=#ff000040><b><u>At 2 [PressureOfPrescript], cannot change target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>Does not trigger Defense Skills</u></b></mark></color>\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: <color=#ff6000><mark=#ff000040><b><u>Jeśli [PressureOfPrescript] wynosi 2: nie można zmienić celu</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>Umiejętności obronne wyłączone</u></b></mark></color>\nMoc końcowa +1 za każde 6 pkt sumy efektu [Breath] na sobie i [Sinking] celu (maks. 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> wszystkie monety zmieniają się w: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, trafienia nie przełamują i nie wywołują [Sinking]\n[WhenUse] Zyskuje: [Breath] 2 (licznik +2)
551. [Umiejętność wroga [132503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 1
552. [Umiejętność wroga [132503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Umiejętność wroga [132503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
554. [Umiejętność wroga [132503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 피해량 +20%
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal +20% damage
   PL: [CriticalOnSucceedAttack] Obrażenia +20%
555. [Umiejętność wroga [132504] (ulepszenie 1) — nazwa] 얌전히 으깨져주세요
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].name
   limit: do 70 znaków
   EN: Please Don't Resist and just be Crushed to Death
   PL: Proszę się nie opierać i dać się zmiażdżyć
556. [Umiejętność wroga [132504] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [ResultReduction], [Paralysis], [Sinking], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>Można z nią podjąć starcie niezależnie od szybkości</u></b></mark></color>\n[DefeatDuel] Zyskuje: [ResultReduction] 3, [Paralysis] 4\n[DefeatDuel] Obrażenia -90%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[EndSkill] Zużywa cały efekt [PressureOfPrescript]
557. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [Breath]
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 1
559. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 558 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 558 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Umiejętność wroga [132504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 558 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [132505] (ulepszenie 1) — nazwa] 이 손으로 대신…
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132505].levelList[level=1].name
   limit: do 50 znaków
   EN: Let These Hands be the Proxy...
   PL: Te ręce w zastępstwie…
566. [Umiejętność wroga [132505] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132505].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] Gain +2 [Breath] Count\n[EndSkill] Lose 3 SP
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[EndSkill] Poczytalność -3
567. [Umiejętność wroga [132505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
568. [Umiejętność wroga [132505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
569. [Umiejętność wroga [132506] (ulepszenie 1) — nazwa] 파헤치고, 파헤치겠어요
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].name
   limit: do 40 znaków
   EN: Disembowel, Eviscerate...
   PL: Rozpruję, wypatroszę…
570. [Umiejętność wroga [132506] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [Sinking], [StartBattle], [PressureOfPrescript], [IndexPrescriptTargetToPersonality], [SuperCoin], [DefeatDuel], [WhenUse], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [PressureOfPrescript] = 압박감 / Onus; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [WhenUse] = [사용시] / [On Use] …
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]\n[EndSkill] Lose 3 SP
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> ostatnia moneta zmienia się w: [SuperCoin]\n[DefeatDuel] Obrażenia -50%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[WhenUse] Zyskuje: [Breath] 2\n[EndSkill] Poczytalność -3
571. [Umiejętność wroga [132506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Umiejętność wroga [132506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [132506] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Umiejętność wroga [132507] (ulepszenie 1) — nazwa] 대행: 새기기
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132507].levelList[level=1].name
   limit: do 40 znaków
   EN: Procuration: Engrave
   PL: Pełnomocnictwo: Wyryj
575. [Umiejętność wroga [132507] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +50%</u></b></mark></color>\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 6 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132507].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [Sinking], [StartBattle], [PressureOfPrescript], [IndexPrescriptTargetToPersonality], [SuperCoin], [WhenUse], [DefeatDuel], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [PressureOfPrescript] = 압박감 / Onus; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose] …
   EN: Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +50% damage</u></b></mark></color>\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 6 SP
   PL: Moc monety +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli cel to [IndexPrescriptTargetToPersonality]: obrażenia +50%</u></b></mark></color>\n[WhenUse] Zyskuje: [Breath] 3 (licznik +3)\n[DefeatDuel] Obrażenia -80%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[EndSkill] Poczytalność -6
576. [Umiejętność wroga [132507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
577. [Umiejętność wroga [132507] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132507].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
578. [Umiejętność wroga [132508] (ulepszenie 1) — nazwa] 대행: 말살
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].name
   limit: do 40 znaków
   EN: Procuration: Annihilate
   PL: Pełnomocnictwo: Zgładź
579. [Umiejętność wroga [132508] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +100%</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 15 감소\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [IndexPrescriptTargetToPersonality], [DefeatDuel], [ResultReduction], [Paralysis], [Sinking], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +100% damage</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 15 SP\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>Można z nią podjąć starcie niezależnie od szybkości</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli cel to [IndexPrescriptTargetToPersonality]: obrażenia +100%</u></b></mark></color>\n[DefeatDuel] Zyskuje: [ResultReduction] 3, [Paralysis] 4\n[DefeatDuel] Obrażenia -90%, trafienia nie przełamują i nie wywołują [Sinking]\n[EndSkill] Poczytalność -15\n[EndSkill] Zużywa cały efekt [PressureOfPrescript]
580. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Umiejętność wroga [132508] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Umiejętność wroga [132509] (ulepszenie 1) — nazwa] 대행: 말살 - 본망[本望]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].name
   limit: do 80 znaków
   EN: Procuration: Annihilation - Mang of Immanent Yearning [本望]
   PL: Pełnomocnictwo: Zgładź - Najgłębsze pragnienie
589. [Umiejętność wroga [132509] (ulepszenie 1) — opis] [WhenUse] <color=#ff6000><mark=#ff000040><b><u>정신력이 0 이상이면, 망 1개 생성</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +20%, 최종 위력과 코인 위력 각각 +2</u></b></mark></color>\n[EndSkill] 정신력 15 감소\n[EndSkill] 망을 생성했으면, 정신력 20 소모\n[EndSkill] [PressureOfPrescript] 전부 소모, 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>At 0+ SP, generate 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Deal +20% damage, Final Power +2, Coin Power +2</u></b></mark></color>\n[EndSkill] Lose 15 SP\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] Consume all [PressureOfPrescript] and end this turn
   PL: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia +20%, moc końcowa i monety +2</u></b></mark></color>\n[EndSkill] Poczytalność -15\n[EndSkill] Jeśli stworzyła Mang: zużywa 20 pkt Poczytalności\n[EndSkill] Zużywa cały efekt [PressureOfPrescript], kończy tę turę
590. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Umiejętność wroga [132509] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132509].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [877311] (ulepszenie 1) — nazwa] 질투하는 뿌리
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877311].levelList[level=1].name
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [877311] (ulepszenie 1) — opis] 이 스킬은 피해를 주지 않음\n[WhenUse] 자신의 [HowDareYouApple]를 전부 소모하여, 소모한만큼 코인을 재사용함 (최대 4회)\n[DefeatDuel] 이 스킬로 [Burst] 효과를 발동하지 않음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877311].levelList[level=1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [877311] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [877205] (ulepszenie 1) — nazwa] 홍염살
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].name
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Umiejętność wroga [877205] (ulepszenie 1) — opis] (이번 턴에 홍염 나방이 사용할 분노 스킬 수 x 2)만큼 합 위력 증가\n[WhenUse] 모든 적에게 (홍염 나방이 사용하는 분노 스킬 수 x 2)만큼 [Combustion] 부여\n[DefeatDuel] 아래 효과 적용\n- 이 공격 스킬이 가하는 피해는 0이 됨\n- 모든 대상의 [Combustion] 제거\n- 이 스킬의 [Combustion], [Combustion] 횟수 부여량이 절반으로 감소함
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].desc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
608. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 가장 느린 적에게 이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 [Combustion] 부여, [Combustion] 횟수 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Against the enemy with the slowest Speed, inflict [Combustion] and [Combustion] Count equal to the number of Wrath Skills that the Ardor Blossom Moth will use this turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na najwolniejszego wroga: [Combustion] równy liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze, i zwiększa licznik tego efektu
611. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 피해량의 70%만큼 흐트러짐 손상 입힘
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Umiejętność wroga [877205] (ulepszenie 1) — moneta 3, efekt 3 — opis] - 이 피해로 흐트러짐 상태가 된 적에게 [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=877205].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 446 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p2] Pasywka wroga: Passives_Abnormality-a1c9p2
- plik gry: `Passives_Abnormality-a1c9p2.json`

614. [[a1c9p2] Pasywka wroga [132203] — nazwa] 중첩된 잔상
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132203].name
   limit: do 40 znaków
   EN: Superposed Afterimage
   PL: Nałożone powidoki
615. [[a1c9p2] Pasywka wroga [132203] — opis] 스테이지 시작시, [TimeEntangleFour] 얻음\n패턴의 첫 턴 시작시 [TimeGapAb]를 ([TimeEntangleDesc] 단계 x 400)만큼 얻음\n([TimeEntangleDesc] 단계 당 1회)\n\n[TimeEntangleDesc] 3, 4단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경되고, 다음 턴 동안 흐트러짐</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132203].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TimeEntangleFour], [TimeGapAb], [TimeEntangleDesc], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [TimeEntangleFour] = 4중 잔상 얽힘 / Fourfold Afterimage Entanglement; [TimeGapAb] = 괴리 / Disjunction; [TimeEntangleDesc] = 잔상 얽힘 / Afterimage Entanglement; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Encounter Start: Gain [TimeEntangleFour]\nAt the start of the first turn of each pattern, gain [TimeGapAb] equal to ([TimeEntangleDesc] stage x 400) (once per [TimeEntangleDesc] stage)\n\nAt stage 3 and 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes and become Staggered for the next turn</u></b></mark></color>\n\nTake -30% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]
   PL: Na początku etapu zyskuje: [TimeEntangleFour]\nNa początku pierwszej tury wzorca zyskuje efekt [TimeGapAb] o wartości (etap efektu [TimeEntangleDesc] x 400)\n(1 raz na każdy etap efektu [TimeEntangleDesc])\n\nNa 3. i 4. etapie efektu [TimeEntangleDesc] <color=#ff6000><mark=#ff000040><b><u>po utracie całego efektu [TimeGapAb] wzorzec się zmienia, a przez następną turę trwa przełamanie</u></b></mark></color>\n\nObrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30%
616. [[a1c9p2] Pasywka wroga [132204] — nazwa] 잔상 반향
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132204].name
   limit: do 40 znaków
   EN: Afterimage Reverberation
   PL: Echo powidoku
617. [[a1c9p2] Pasywka wroga [132204] — opis] 자신의 코인 적중 시, (해당 코인 최종 피해량 / 10)만큼 참격 피해 (자신의 [TimeEntangleDesc] 단계만큼 발동. 이 피해로 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132204].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [TimeEntangleDesc]
   znaczenie tagów: [TimeEntangleDesc] = 잔상 얽힘 / Afterimage Entanglement
   EN: On hit with this unit's Coin, deal Slash damage equal to (the Coin's final damage / 10)\n- This effect activates ([TimeEntangleDesc] stage) times; damage from this effect cannot Stagger target
   PL: Po trafieniu własną monetą zadaje obrażenia od Cięcia równe (końcowe obrażenia tej monety / 10) (tyle razy, ile wynosi etap efektu [TimeEntangleDesc] na sobie; te obrażenia nie przełamują)
618. [[a1c9p2] Pasywka wroga [132204] — podsumowanie] 참격 추가 피해
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132204].summary
   limit: do 120 znaków
   EN: Deal Slash bonus damage
   PL: Dodatkowe obrażenia od Cięcia
619. [[a1c9p2] Pasywka wroga [132205] — nazwa] 여러 시간에서 베여오는 잔상
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132205].name
   limit: do 60 znaków
   EN: Lacerating Afterimages from Myriad Moments
   PL: Powidoki tnące z wielu chwil
620. [[a1c9p2] Pasywka wroga [132205] — opis] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (이 피해로 흐트러지지 않음)\n\n공격 스킬 종료시, 자신이 보유한 20을 초과하는 [Breath]을 전부 소모하여 소모값만큼 대상에게 [PhantomIncision] 부여
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132205].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [PhantomIncision]
   znaczenie tagów: [Breath] = 호흡 / Poise; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target) (damage from this effect cannot Stagger target)\n\nAttack Skill End: Consume every surplus [Breath] Potency past 20 on self and inflict [PhantomIncision] to target by [Breath] Potency consumed
   PL: Po zakończeniu umiejętności ataku zadaje każdemu celowi obrażenia od Cięcia równe (liczba monet Cięcia z trafieniem krytycznym x 10) (te obrażenia nie przełamują)\n\nPo zakończeniu umiejętności ataku zużywa cały posiadany [Breath] ponad 20 i nakłada na cel: [PhantomIncision] o zużytej wartości
621. [[a1c9p2] Pasywka wroga [132208] — nazwa] 지혜성도 발도
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132208].name
   limit: do 50 znaków
   EN: Unsheathing Dihui Star's Blade
   PL: Dobycie Ostrza Gwiazdy Mądrości Ziemi
622. [[a1c9p2] Pasywka wroga [132208] — opis] 4턴마다 강력한 스킬 사용\n- 자신의 [PhantomIncisionTotal] 수치가 50 이상이면 사용하는 스킬이 강화됨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132208].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [PhantomIncisionTotal]
   znaczenie tagów: [PhantomIncisionTotal] = 지혜성도 / Dihui Star's Blade
   EN: Use a powerful attack pattern every 4 turns\n- At 50+ [PhantomIncisionTotal], the pattern above becomes empowered
   PL: Co 4 tury używa potężnej umiejętności\n- Gdy [PhantomIncisionTotal] na sobie wynosi co najmniej 50, użyta umiejętność zostaje wzmocniona
623. [[a1c9p2] Pasywka wroga [132208] — tekst klimatyczny] ‘…지긋지긋한 낙인과도 같은 검.’
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132208].flavor
   limit: do 120 znaków
   EN: '... I'm weary of this stigma of a blade.'
   PL: ‘…Ten miecz jest jak znienawidzone piętno.’
624. [[a1c9p2] Pasywka wroga [132216] — nazwa] ‘적당히 겨뤄주마’
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132216].name
   limit: do 50 znaków
   EN: 'I Shall Give You Some Quarter'
   PL: “Potraktuję cię łagodnie”
625. [[a1c9p2] Pasywka wroga [132216] — opis] 수비 스킬을 사용한 대상에게 가하는 자신의 스킬 최종 피해량 -50%\n\n4턴마다 턴 종료시, 이번 전투 동안 [Vulnerable] 2, [AttackDmgUp] 2 얻음 (전투 당 최대 2회 누적)
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132216].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable], [AttackDmgUp]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Deal -50% final damage with this unit's Skill against targets that used Defense Skill\n\nTurn End: Gain 2 [Vulnerable] and 2 [AttackDmgUp] every 4 turn in this Encounter (applies cumulatively; max 2 times per Encounter)
   PL: Końcowe obrażenia własnych umiejętności przeciw celom, które użyły umiejętności obronnej, -50%\n\nCo 4 tury na koniec tury zyskuje na tę walkę: [Vulnerable] 2, [AttackDmgUp] 2 (maks. 2 kumulacje na walkę)
626. [[a1c9p2] Pasywka wroga [132101] — nazwa] 살아있는 신경 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132101].name
   limit: do 60 znaków
   EN: Living Nerves - Partial Deterrence Release
   PL: Żywe nerwy - Częściowe zdjęcie blokady
627. [[a1c9p2] Pasywka wroga [132101] — opis] 죽음을 맞이하면 해당 턴 스킬 전부 취소\n위 효과 발동 시 [SelfCharge] 10 얻음
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132101].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [SelfCharge]
   znaczenie tagów: [SelfCharge] = 자가 충전 / Self-charge
   EN: Upon death, all Skills are cancelled for the turn\nGain 10 [SelfCharge] when the effect above activates
   PL: W chwili śmierci anuluje wszystkie umiejętności z tej tury\nGdy ten efekt się aktywuje, zyskuje: [SelfCharge] 10
628. [[a1c9p2] Pasywka wroga [132102] — nazwa] 끈질긴 생명력
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132102].name
   limit: do 40 znaków
   EN: Undying Persistence
   PL: Niezłomna żywotność
629. [[a1c9p2] Pasywka wroga [132102] — opis] 5턴마다 머리 부위 체력만큼 보호막을 얻음
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132102].desc
   limit: do 120 znaków
   EN: Every 5 turns, gains a Shield equal to the head's HP
   PL: Co 5 tur zyskuje Tarczę równą HP części Głowa
630. [[a1c9p2] Pasywka wroga [132103] — nazwa] 끊겨버린 생명력
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132103].name
   limit: do 40 znaków
   EN: Terminated Persistence
   PL: Przerwana żywotność
631. [[a1c9p2] Pasywka wroga [132103] — opis] 똬리 틀기 사용 후 보호막을 전부 소모할 시 [SelfCharge] 전부 소모\n모든 부위가 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132103].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [SelfCharge]
   znaczenie tagów: [SelfCharge] = 자가 충전 / Self-charge
   EN: After using 'Coil Up', if the Shield is exhausted, spend all [SelfCharge]\nAll parts become Staggered next turn
   PL: Jeśli po użyciu ‘Zwinięcie się w kłębek’ cała Tarcza zostanie zużyta, zużywa cały efekt [SelfCharge]\nW następnej turze przełamanie wszystkich części
632. [[a1c9p2] Pasywka wroga [132001] — nazwa] 마지막 불씨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132001].name
   limit: do 40 znaków
   EN: The Last Ember
   PL: Ostatnia iskra
633. [[a1c9p2] Pasywka wroga [132001] — opis] 체력이 30% 이하가 되었을 때, 얻는 [MRcAiBa] +1
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132001].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAiBa]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember
   EN: At 30%- HP, gain +1 more [MRcAiBa]
   PL: Gdy HP spadnie do 30% lub mniej, zyskiwany [MRcAiBa] +1
634. [[a1c9p2] Pasywka wroga [132002] — nazwa] 불씨 지피기
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132002].name
   (powtórzenie elementu 449 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [[a1c9p2] Pasywka wroga [132002] — opis] 날개 부위 파괴 시, 마지막 공격자에게 자신의 [MRcAiBa]만큼\n[MRcAiBb]를 부여하고, 자신의 [MRcAiBa]를 소멸함\n\n‘홍염살’을 사용할 때, [MRcAiBa]가 0개면 ‘불씨[TabExplain] 지피기’를 추가로 사용함
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132002].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [MRcAiBa], [MRcAiBb], [TabExplain]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember; [MRcAiBb] = 아른거리는 불씨 / Shimmering Ember
   EN: When the Wings Part is broken, inflict [MRcAiBb] equal to [MRcAiBa] Stack to the last attacker; then, all [MRcAiBa] on self expires.\n\nWhen using 'Ardor Blossom Star' at 0 [MRcAiBa], use 'Stoke the Flames' as well
   PL: Po zniszczeniu części Skrzydło nakłada na ostatniego atakującego tyle\nefektu [MRcAiBb], ile wynosi własny [MRcAiBa], po czym własny [MRcAiBa] znika\n\nPrzy użyciu ‘Gwiazda Płomiennego Kwiatu’, jeśli [MRcAiBa] wynosi 0, dodatkowo używa ‘Podsycanie[TabExplain] ognia’
636. [[a1c9p2] Pasywka wroga [132003] — nazwa] 타오르는 불씨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132003].name
   limit: do 40 znaków
   EN: Flaming Ember
   PL: Płonąca iskra
637. [[a1c9p2] Pasywka wroga [132003] — opis] [MRcAiBa] 수만큼 다른 속성의 스킬을 분노 속성으로 변경함
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132003].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MRcAiBa]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember
   EN: Convert a number of non-Wrath Skills equal to [MRcAiBa] Stack into Wrath Skills
   PL: Tyle umiejętności innych typów, ile wynosi [MRcAiBa], zmienia typ na Gniew
638. [[a1c9p2] Pasywka wroga [132004] — nazwa] 맞물리는 홍염
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132004].name
   limit: do 40 znaków
   EN: Interlocking Ardor Blossom
   PL: Zazębiające się płomienie kwiatu
639. [[a1c9p2] Pasywka wroga [132004] — opis] 자신에게 [MRcAiBa]가 있으면, 분노 속성이 아닌 스킬이 수치만큼 분노 속성이 됨\n\n이번 턴에 홍염 나방이 사용할 분노 스킬 수만큼 스킬 적중시 [Combustion]을 부여함\n\n스킬 적중시 (이번 턴에 홍염 나방이 사용할 분노 스킬 수 x 2)만큼 체력을 회복함
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132004].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [MRcAiBa], [Combustion]
   znaczenie tagów: [MRcAiBa] = 불씨 / Ember; [Combustion] = 화상 / Burn
   EN: If this unit has [MRcAiBa], convert a number of non-Wrath Skills equal to [MRcAiBa] Stack into Wrath Skills\n\nOn Hit, inflict [Combustion] equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn)\n\nOn Hit, heal HP equal to (# of Wrath Skills that the Ardor Blossom Moth will use this turn x 2)
   PL: Jeśli ma efekt [MRcAiBa], tyle umiejętności innych niż typu Gniew, ile wynosi jego wartość, staje się typu Gniew\n\nPrzy trafieniu umiejętnością nakłada [Combustion] o wartości równej liczbie umiejętności typu Gniew, których Ćma Płomiennego Kwiatu użyje w tej turze\n\nPrzy trafieniu umiejętnością odzyskuje HP równe (liczba tych umiejętności x 2)
640. [[a1c9p2] Pasywka wroga [132005] — nazwa] 자원 보급
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132005].name
   limit: do 40 znaków
   EN: Supply Resources
   PL: Dostawa zasobów
641. [[a1c9p2] Pasywka wroga [132005] — opis] 날개 부위 파괴 시 모든 속성의 E.G.O 자원 +2, 모든 수감자 정신력 15 회복
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132005].desc
   limit: do 130 znaków
   EN: When the Wings Part is broken, gain 2 E.G.O Resource of all Affinity and heal all Sinners' SP by 15
   PL: Po zniszczeniu części Skrzydło zasoby E.G.O wszystkich typów +2, wszyscy Grzesznicy odzyskują 15 pkt Poczytalności
642. [[a1c9p2] Pasywka wroga [132006] — nazwa] 불타는 날개 - 억지력 부분해제
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132006].name
   limit: do 60 znaków
   EN: Flaming Wings - Partial Deterrence Release
   PL: Płonące skrzydła - Częściowe zdjęcie blokady
643. [[a1c9p2] Pasywka wroga [132006] — opis] [Combustion]으로 인한 피해를 받지 않음\n\n턴 종료시 자신이 보유한 [Combustion] x 5 만큼 본체 체력 회복
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132006].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Does not take [Combustion] damage\n\nTurn End: Heal Core by ([Combustion] on self x 5)
   PL: Nie otrzymuje obrażeń od efektu [Combustion]\n\nNa koniec tury odzyskuje HP Korpusu równe [Combustion] na sobie x 5
644. [[a1c9p2] Pasywka wroga [132501] — nazwa] 단말기로 전해진 지령
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132501].name
   limit: do 50 znaków
   EN: Prescript Delivered on a Device
   PL: Nakaz przesłany na urządzenie
645. [[a1c9p2] Pasywka wroga [132501] — opis] 스테이지 시작 시, 최대 체력의 20%만큼 보호막 얻음 (이번 전투 동안 유지)\n\n턴 시작 시\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- <color=#ff6000><mark=#ff000040><b><u>무작위 적에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함</u></b></mark></color> (특정 패턴 제외)\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132501].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [UnlockBuff_Base], [IndexPrescript_Base_2nd], [IndexPrescriptTargetToPersonality], [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_Base_2nd] = 지령 / Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Encounter Start: Gain Shield equal to 20% of max HP (remains throughout this Encounter)\n\nTurn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- <color=#ff6000><mark=#ff000040><b><u>Inflict [IndexPrescriptTargetToPersonality] to a random enemy and prioritize attacking that enemy</u></b></mark></color> (excluding certain pattern)\n\nDeal +2.5% damage to [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage to all targets instead
   PL: Na początku etapu zyskuje Tarczę równą 20% maks. HP (trwa do końca tej walki)\n\nNa początku tury\n- Zależnie od etapu efektu [UnlockBuff_Base] zyskuje: [IndexPrescript_Base_2nd]\n- <color=#ff6000><mark=#ff000040><b><u>Nakłada na losowego wroga [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności</u></b></mark></color> (poza częścią wzorców)\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%
646. [[a1c9p2] Pasywka wroga [132502] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132502].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
647. [[a1c9p2] Pasywka wroga [132502] — opis] 이번 턴에 <color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행했으면,</u></b></mark></color>\n턴 종료 시 정신력 15 회복, ([UnlockBuff_Base] 단계+1)만큼 [BlessingOfIndexPrescriptEnemy] 얻음(턴당 1회)\n\n이번 턴에 <color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,</u></b></mark></color>\n턴 종료 시 [PressureOfPrescript] 1, [KarmaOfIndexStudent] 5 얻음\n- [UnlockBuff_Base]이 없으면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음\n- [BlessingOfIndexPrescriptEnemy]가 9면, [KarmaOfIndexStudent]를 얻지 않음\n- 개화[TabExplain] E.G.O::대행 상태면, 얻는 [KarmaOfIndexStudent] 2배 증가
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132502].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescript_Base_2nd], [UnlockBuff_Base], [BlessingOfIndexPrescriptEnemy], [PressureOfPrescript], [KarmaOfIndexStudent], [TabExplain]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [UnlockBuff_Base] = 해금 / Unlock; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [PressureOfPrescript] = 압박감 / Onus; [KarmaOfIndexStudent] = 카르마 / Karmic Consequence
   EN: Turn End: <color=#ff6000><mark=#ff000040><b><u>If [IndexPrescript_Base_2nd] was executed this turn,</u></b></mark></color> heal 15 SP and gain [BlessingOfIndexPrescriptEnemy] by ([UnlockBuff_Base] stage + 1) (once per turn)\n\nTurn End: <color=#ff6000><mark=#ff000040><b><u>If [IndexPrescript_Base_2nd] was not executed this turn</u></b></mark></color>, gain 1 [PressureOfPrescript] and 5 [KarmaOfIndexStudent]\n- If this unit does not have [UnlockBuff_Base], gain 1 [BlessingOfIndexPrescriptEnemy] at Turn End\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexStudent]\n- If this unit is under the effect of Effloresced[TabExplain] E.G.O::Procuration, double [KarmaOfIndexStudent] this unit will gain
   PL: Jeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>wykonano efekt [IndexPrescript_Base_2nd],</u></b></mark></color>\nna koniec tury odzyskuje 15 pkt Poczytalności i zyskuje efekt [BlessingOfIndexPrescriptEnemy] równy (etap efektu [UnlockBuff_Base] + 1) (1 raz na turę)\n\nJeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>nie wykonano efektu [IndexPrescript_Base_2nd],</u></b></mark></color>\nna koniec tury zyskuje: [PressureOfPrescript] 1, [KarmaOfIndexStudent] 5\n- Bez efektu [UnlockBuff_Base] zyskuje na koniec tury: [BlessingOfIndexPrescriptEnemy] 1\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, nie zyskuje efektu [KarmaOfIndexStudent]\n- W stanie Rozkwitłe[TabExplain] E.G.O::Pełnomocnictwo zyskiwany [KarmaOfIndexStudent] x2
648. [[a1c9p2] Pasywka wroga [132503] — nazwa] 해금
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132503].name
   limit: do 40 znaków
   EN: Unlock
   PL: Odblokowanie
649. [[a1c9p2] Pasywka wroga [132503] — opis] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 90%/75%/60% 이하면,\n- [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- <color=#ff6000><mark=#ff000040><b><u>보유한 [PressureOfPrescript] 전부 소모</u></b></mark></color>, 흐트러짐 해제\n- 처음으로 [UnlockBuff_Base] 획득한 다음 턴에 [BlessingOfIndexPrescriptEnemy] 1 얻음\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음\n\n강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +10
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132503].desc
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlessingOfIndexPrescriptEnemy], [UnlockBuff_1], [UnlockBuff_2], [UnlockBuff_3], [PressureOfPrescript], [UnlockBuff_Base], [KarmaOfIndexStudent], [DefenseDown]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_1] = 해금 - I / Unlock - I; [UnlockBuff_2] = 해금 - II / Unlock - II; [UnlockBuff_3] = 해금 - III / Unlock - III; [PressureOfPrescript] = 압박감 / Onus; [UnlockBuff_Base] = 해금 / Unlock; [KarmaOfIndexStudent] = 카르마 / Karmic Consequence; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 90%-/75%-/60%- HP,\n- Gain [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- <color=#ff6000><mark=#ff000040><b><u>Consume all [PressureOfPrescript]</u></b></mark></color> and recover from Stagger\n- Gain 1 [BlessingOfIndexPrescriptEnemy] in the turn after [UnlockBuff_Base] was gained for the first time\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 3/6/9 if this unit had less than 3/6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] Stack gained\n\nMin & Max Speed +10 in the turn this unit uses its powerful attack
   PL: Jeśli na koniec tury [BlessingOfIndexPrescriptEnemy] wynosi 3/6/9 lub HP spadło do 90%/75%/60% lub mniej:\n- Zyskuje: [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Poczytalność rośnie do 45\n- <color=#ff6000><mark=#ff000040><b><u>Zużywa cały posiadany [PressureOfPrescript]</u></b></mark></color> i wychodzi z przełamania\n- W turze po pierwszym zdobyciu efektu [UnlockBuff_Base] zyskuje: [BlessingOfIndexPrescriptEnemy] 1\n\nPrzy zdobyciu efektu [UnlockBuff_Base] przez warunek HP\n- Zyskuje efekt [KarmaOfIndexStudent] równy (przyrost Poczytalności/15)\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 3/6/9, zmienia się na 3/6/9,\nza każdy punkt przyrostu na początku następnej tury zyskuje: [DefenseDown] 1, [KarmaOfIndexStudent] 2\n\nW turach z potężnym atakiem minimalna i maksymalna szybkość +10
650. [[a1c9p2] Pasywka wroga [132503] — tekst klimatyczny] “지령이 전해주는 검과 천은 지령이 수행될 때 비로소 그 힘이 해금되며 발현된다고 하더군.”
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132503].flavor
   limit: do 160 znaków
   EN: "It is said that the blade and fabric granted by the Prescript unlock their power only when the Prescript is executed."
   PL: “Podobno moc ostrza i materiału przekazanych przez Nakaz odblokowuje się i ujawnia dopiero wtedy, gdy Nakaz zostaje wykonany.”
651. [[a1c9p2] Pasywka wroga [132504] — nazwa] 개화 E.G.O::대행
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132504].name
   limit: do 50 znaków
   EN: Effloresced E.G.O::Procuration
   PL: Rozkwitłe E.G.O::Pełnomocnictwo
652. [[a1c9p2] Pasywka wroga [132504] — opis] 턴 시작 시 [UnlockBuff_Base]이 있고, 정신력이 25 이상이면,\n정신력을 15 소모하여 개화[TabExplain] E.G.O::대행 상태가 되고, 흐트러짐 해제\n- 해당 상태 동안 내성 변경, [Blandishment_Enemy] 얻음\n- 턴 시작 시 정신력이 0 이하면, 개화[TabExplain] E.G.O::대행 상태 해제
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132504].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [TabExplain], [Blandishment_Enemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [Blandishment_Enemy] = 당연한 믿음 / Faith Beyond Question
   EN: Turn Start: if this unit has [UnlockBuff_Base] and is at 25+ SP, consume 15 SP to enter Effloresced[TabExplain] E.G.O::Procuration state and recover from Stagger\n- Gain [Blandishment_Enemy] and a different set of Resistance values while in this state\n- Turn Start: at 0 or less SP, exit Effloresced[TabExplain] E.G.O::Procuration state
   PL: Jeśli na początku tury ma efekt [UnlockBuff_Base] i Poczytalność wynosi co najmniej 25:\nzużywa 15 pkt Poczytalności, przechodzi w stan Rozkwitłe[TabExplain] E.G.O::Pełnomocnictwo i wychodzi z przełamania\n- W tym stanie zmieniają się odporności i zyskuje: [Blandishment_Enemy]\n- Jeśli na początku tury Poczytalność wynosi 0 lub mniej, stan Rozkwitłe[TabExplain] E.G.O::Pełnomocnictwo się kończy
653. [[a1c9p2] Pasywka wroga [132505] — nazwa] 말살 태세
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132505].name
   limit: do 40 znaków
   EN: Annihilation Form
   PL: Postawa zgładzenia
654. [[a1c9p2] Pasywka wroga [132505] — opis] 전장에 베스파 등장 시,\n- 특정 턴이 되어 등장 시 [UnlockBuff_Base] 단계가 2 미만이면, [UnlockBuff_3] 얻고, 정신력을 45까지 회복, 흐트러짐 해제\n- [Blandishment_Shin_Enemy], 최대 체력의 50%만큼 보호막 얻음 (이번 전투 동안 유지)\n- '해금[TabExplain]' 패시브의 [PressureOfPrescript] 소모 효과 비활성화\n- [PressureOfPrescript]이 [PressureOfPrescript_2nd]으로 변경되고, 최대로 증가\n- 턴 시작 시 [PressureOfPrescript_2nd] 1 얻음\n- 이후 정신력이 0 미만으로 감소하지 않음\n\n체력이 20% 이하가 될 때, [PressureOfPrescript_2nd]이 최대로 증가
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132505].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [UnlockBuff_3], [Blandishment_Shin_Enemy], [TabExplain], [PressureOfPrescript], [PressureOfPrescript_2nd]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [UnlockBuff_3] = 해금 - III / Unlock - III; [Blandishment_Shin_Enemy] = 신(心) - 소라 / Shin (心) - Sora; [PressureOfPrescript] = 압박감 / Onus; [PressureOfPrescript_2nd] = 극심한 압박감 / Extreme Onus
   EN: When Vespa enters the battlefield:\n- If [UnlockBuff_Base] is below stage II, gain [UnlockBuff_3], heal SP to 45, and recover from Stagger\n- Gain 1 [Blandishment_Shin_Enemy] and gain Shield equal to 50% of max HP (lasts for the rest of this Encounter)\n- Disable the [PressureOfPrescript] cost of activating the 'Unlock[TabExplain]' Passive\n- Intensify [PressureOfPrescript] to [PressureOfPrescript_2nd] and max out its Stack\n- Turn Start: Gain 1 [PressureOfPrescript_2nd]\n- Then, this unit's SP does not drop below 0\n\nAt 20% or less HP, max out [PressureOfPrescript_2nd] Stack
   PL: Gdy na polu bitwy pojawi się Vespa:\n- Jeśli przy pojawieniu się w danej turze etap efektu [UnlockBuff_Base] jest poniżej 2, zyskuje: [UnlockBuff_3], odzyskuje Poczytalność do 45 i wychodzi z przełamania\n- Zyskuje: [Blandishment_Shin_Enemy] oraz Tarczę równą 50% maks. HP (trwa do końca tej walki)\n- Zużywanie efektu [PressureOfPrescript] z pasywki ‘Odblokowanie[TabExplain]’ przestaje działać\n- [PressureOfPrescript] zmienia się w: [PressureOfPrescript_2nd] i rośnie do maksimum\n- Na początku tury zyskuje: [PressureOfPrescript_2nd] 1\n- Odtąd Poczytalność nie spada poniżej 0\n\nGdy HP spadnie do 20% lub mniej, [PressureOfPrescript_2nd] rośnie do maksimum
655. [[a1c9p2] Pasywka wroga [132505] — tekst klimatyczny] ‘위, 위험한 사람... 지령이 수행되지 모, 못할 수도 있겠어요.’
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132505].flavor
   limit: do 120 znaków
   EN: 'W-what a dangerous person... The Prescript could go unfulfilled at this rate.'
   PL: ‘N-niebezpieczna osoba… Nakaz może zostać n-niewykonany.’
656. [[a1c9p2] Pasywka wroga [132230] — nazwa] 패닉 회복
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132230].name
   limit: do 40 znaków
   EN: Panic Recovery
   PL: Wyjście z paniki
657. [[a1c9p2] Pasywka wroga [132230] — opis] 턴 종료 시 패닉 상태라면 정신력이 30이 됨.
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132230].desc
   limit: do 120 znaków
   EN: Turn End: if in Panic, reset SP to 30.
   PL: Jeśli na koniec tury panikuje, Poczytalność wynosi 30.

## [a1c9p3] Wróg / część: Enemies-a1c9p3
- plik gry: `Enemies-a1c9p3.json`

658. [[a1c9p3] Wróg / część [1314] — nazwa] 엄지 아비 - 발렌치나
   źródło: Enemies-a1c9p3.json :: dataList[id=1314].name
   limit: do 50 znaków
   EN: The Thumb Nursefather - Valencina
   PL: Ojciec Kciuka - Valencina
659. [[a1c9p3] Wróg / część [1314] — opis] 엄지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1314].desc
   limit: do 120 znaków
   EN: The Thumb Nursefather
   PL: Ojciec Kciuka
660. [[a1c9p3] Wróg / część [131401] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=131401].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [[a1c9p3] Wróg / część [131401] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=131401].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [[a1c9p3] Wróg / część [1327] — nazwa] 중지 아비 - 마티아스
   źródło: Enemies-a1c9p3.json :: dataList[id=1327].name
   limit: do 50 znaków
   EN: The Middle Nursefather - Matthias
   PL: Ojciec Środkowego Palca - Matthias
663. [[a1c9p3] Wróg / część [1327] — opis] 중지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1327].desc
   limit: do 120 znaków
   EN: The Middle Nursefather
   PL: Ojciec Środkowego Palca
664. [[a1c9p3] Wróg / część [132701] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=132701].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [[a1c9p3] Wróg / część [132701] — opis] 중지 아비 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=132701].desc
   limit: do 120 znaków
   EN: The Middle Nursefather Part
   PL: Część Ojca Środkowego Palca
666. [[a1c9p3] Wróg / część [1328] — nazwa] 중지 제자 - 키라
   źródło: Enemies-a1c9p3.json :: dataList[id=1328].name
   limit: do 40 znaków
   EN: The Middle Apprentice - Kira
   PL: Uczennica Środkowego Palca - Kira
667. [[a1c9p3] Wróg / część [1328] — opis] 중지 제자
   źródło: Enemies-a1c9p3.json :: dataList[id=1328].desc
   limit: do 120 znaków
   EN: The Middle Apprentice
   PL: Uczeń Środkowego Palca
668. [[a1c9p3] Wróg / część [132801] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=132801].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [[a1c9p3] Wróg / część [132801] — opis] 중지 제자 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=132801].desc
   limit: do 120 znaków
   EN: The Middle Apprentice Part
   PL: Część Ucznia Środkowego Palca
670. [[a1c9p3] Wróg / część [1347] — nazwa] 검지 아비 - 뤼엔
   źródło: Enemies-a1c9p3.json :: dataList[id=1347].name
   limit: do 40 znaków
   EN: The Index Nursefather - Rien
   PL: Ojciec Wskaziciela - Rien
671. [[a1c9p3] Wróg / część [1347] — opis] 검지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1347].desc
   limit: do 120 znaków
   EN: The Index Nursefather
   PL: Ojciec Wskaziciela
672. [[a1c9p3] Wróg / część [134701] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=134701].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [[a1c9p3] Wróg / część [134701] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=134701].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [[a1c9p3] Wróg / część [1348] — nazwa] 검지 아비 - 뤼엔
   źródło: Enemies-a1c9p3.json :: dataList[id=1348].name
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [[a1c9p3] Wróg / część [1348] — opis] 검지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1348].desc
   (powtórzenie elementu 671 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [[a1c9p3] Wróg / część [134801] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=134801].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [[a1c9p3] Wróg / część [134801] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=134801].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [[a1c9p3] Wróg / część [1331] — nazwa] 약지 아비 - 칼리스토
   źródło: Enemies-a1c9p3.json :: dataList[id=1331].name
   limit: do 50 znaków
   EN: The Ring Nursefather - Callisto
   PL: Ojciec Serdecznego Palca - Callisto
679. [[a1c9p3] Wróg / część [1331] — opis] 약지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1331].desc
   limit: do 120 znaków
   EN: The Ring Nursefather
   PL: Ojciec Serdecznego Palca
680. [[a1c9p3] Wróg / część [133101] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=133101].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [[a1c9p3] Wróg / część [133101] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=133101].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [[a1c9p3] Wróg / część [1332] — nazwa] 신체관극
   źródło: Enemies-a1c9p3.json :: dataList[id=1332].name
   limit: do 40 znaków
   EN: Corpus Theater
   PL: Teatr Ciał
683. [[a1c9p3] Wróg / część [1332] — opis] 약지 아비 스킬로 생성되는 유닛
   źródło: Enemies-a1c9p3.json :: dataList[id=1332].desc
   limit: do 120 znaków
   EN: Unit spawned by The Ring Nursefather's Skill
   PL: Jednostka tworzona umiejętnością Ojca Serdecznego Palca
684. [[a1c9p3] Wróg / część [133201] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=133201].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [[a1c9p3] Wróg / część [133201] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=133201].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [[a1c9p3] Wróg / część [1339] — nazwa] 바퀴 황제
   źródło: Enemies-a1c9p3.json :: dataList[id=1339].name
   limit: do 40 znaków
   EN: The Roach Emperor
   PL: Karaluchowy Cesarz
687. [[a1c9p3] Wróg / część [1339] — opis] G사의 무기
   źródło: Enemies-a1c9p3.json :: dataList[id=1339].desc
   limit: do 120 znaków
   EN: G Corp. Weapon
   PL: Broń G Corp.
688. [[a1c9p3] Wróg / część [133901] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=133901].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [[a1c9p3] Wróg / część [133901] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=133901].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [[a1c9p3] Wróg / część [1323] — nazwa] 소지 아비 - 시오미 요루
   źródło: Enemies-a1c9p3.json :: dataList[id=1323].name
   (powtórzenie elementu 362 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [[a1c9p3] Wróg / część [1323] — opis] 소지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1323].desc
   limit: do 120 znaków
   EN: The Pinky Nursefather
   PL: Ojciec Małego Palca
692. [[a1c9p3] Wróg / część [1324] — nazwa] 소지 아비 - ???
   źródło: Enemies-a1c9p3.json :: dataList[id=1324].name
   limit: do 40 znaków
   EN: The Pinky Nursefather - ???
   PL: Ojciec Małego Palca - ???
693. [[a1c9p3] Wróg / część [1324] — opis] 소지 아비
   źródło: Enemies-a1c9p3.json :: dataList[id=1324].desc
   (powtórzenie elementu 691 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [[a1c9p3] Wróg / część [1343] — nazwa] 료슈
   źródło: Enemies-a1c9p3.json :: dataList[id=1343].name
   limit: do 40 znaków
   EN: Ryōshū
   PL: Ryōshū
695. [[a1c9p3] Wróg / część [1343] — opis] 료슈
   źródło: Enemies-a1c9p3.json :: dataList[id=1343].desc
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [[a1c9p3] Wróg / część [134301] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=134301].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [[a1c9p3] Wróg / część [134301] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=134301].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [[a1c9p3] Wróg / część [1337] — nazwa] 검지 제자 - 소라
   źródło: Enemies-a1c9p3.json :: dataList[id=1337].name
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [[a1c9p3] Wróg / część [1337] — opis] 료슈
   źródło: Enemies-a1c9p3.json :: dataList[id=1337].desc
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [[a1c9p3] Wróg / część [133701] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=133701].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [[a1c9p3] Wróg / część [133701] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=133701].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [[a1c9p3] Wróg / część [1338] — nazwa] 소지 제자 - 렌
   źródło: Enemies-a1c9p3.json :: dataList[id=1338].name
   limit: do 40 znaków
   EN: The Pinky Apprentice - Ren
   PL: Uczeń Małego Palca - Ren
703. [[a1c9p3] Wróg / część [1338] — opis] 료슈
   źródło: Enemies-a1c9p3.json :: dataList[id=1338].desc
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [[a1c9p3] Wróg / część [133801] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=133801].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [[a1c9p3] Wróg / część [133801] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=133801].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [[a1c9p3] Wróg / część [1378] — nazwa] 뒤틀린 호엔하임
   źródło: Enemies-a1c9p3.json :: dataList[id=1378].name
   limit: do 40 znaków
   EN: Distorted Hohenheim
   PL: Zniekształcony Hohenheim
707. [[a1c9p3] Wróg / część [1378] — opis] 본체
   źródło: Enemies-a1c9p3.json :: dataList[id=1378].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
708. [[a1c9p3] Wróg / część [137801] — nazwa] 몸통
   źródło: Enemies-a1c9p3.json :: dataList[id=137801].name
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [[a1c9p3] Wróg / część [137801] — opis] 부위
   źródło: Enemies-a1c9p3.json :: dataList[id=137801].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
