# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część j) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c9p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c9p3 (część 1/2)
- grupa rozdziału/trybu: `a1c9p3` · plik: `Skills_Abnormality-a1c9p3.json`

1. [Umiejętność wroga [131401] (ulepszenie 1) — nazwa] 콜피 디 탈리오
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].name
   limit: do 40 znaków
   EN: Colpi di Taglio
   PL: Colpi di Taglio
2. [Umiejętność wroga [131401] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n대상의 [Vibration]이 6 이상이면, 합 위력 + 1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Vibration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: At 6+ [Breath], Coin Power +1\nIf target has 6+ [Vibration], Clash Power +1
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\nJeśli [Vibration] celu wynosi co najmniej 6: starcie +1
3. [Umiejętność wroga [131401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2, [Combustion] (licznik +2)
4. [Umiejętność wroga [131401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
5. [Umiejętność wroga [131401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
6. [Umiejętność wroga [131401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
7. [Umiejętność wroga [131401] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 [Combustion] 위력만큼 분노 속성 피해를 줌.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131401].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict Wrath damage equal to [Combustion] on target
   PL: [OnSucceedAttack] Zadaje obrażenia typu Gniew równe mocy efektu [Combustion] celu.
8. [Umiejętność wroga [131402] (ulepszenie 1) — nazwa] 코포 디 푼토
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].name
   limit: do 40 znaków
   EN: Colpo di Punta
   PL: Colpo di Punta
9. [Umiejętność wroga [131402] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 기본 위력 + 1 (최대 2)\n[WhenUse] [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: At 6+ [Breath], Coin Power +1\n[WhenUse] Base Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] Gain +2 [Breath] Count
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[WhenUse] Moc bazowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +2)
10. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccelBullet]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round
   EN: Spend [AccelBullet]
   PL: Zużywa: [AccelBullet]
11. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Umiejętność wroga [131402] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131402].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność wroga [131403] (ulepszenie 1) — nazwa] 세치오나투라 디 코닐리오
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].name
   limit: do 40 znaków
   EN: Sezionatura di Coniglio
   PL: Sezionatura di Coniglio
17. [Umiejętność wroga [131403] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 기본 위력 + 1 (최대 2)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: At 6+ [Breath], Coin Power +1\n[WhenUse] Base Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[WhenUse] Moc bazowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 2)
18. [Umiejętność wroga [131403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3, [Combustion] (licznik +3)
19. [Umiejętność wroga [131403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +3)
20. [Umiejętność wroga [131403] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
21. [Umiejętność wroga [131403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Combustion] 위력만큼 분노 속성 피해를 줌.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Umiejętność wroga [131403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
23. [Umiejętność wroga [131404] (ulepszenie 1) — nazwa] 세치오나투라 디 체르보
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].name
   limit: do 40 znaków
   EN: Sezionatura di Cervo
   PL: Sezionatura di Cervo
24. [Umiejętność wroga [131404] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n대상의 [Combustion]과 [Vibration]의 합 4당, 코인 위력 + 1 (최대 2)\n[WhenUse] 정신력이 0 이상이면, 망(望) 하나를 생성함\n- 기본 위력 + 4\n[WhenUse] [Breath] 횟수 3 증가\n[WinDuel] [Breath] 5 얻음\n[EndSkill] 망을 생성했으면, 정신력 10만큼 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Combustion], [Vibration], [WhenUse], [WinDuel], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: At 6+ [Breath], Coin Power +1\nCoin Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] At 0+ SP, generate 1 Mang (望)\n- Base Power +4\n[WhenUse] Gain +3 [Breath] Count\n[WinDuel] Gain 5 [Breath]\n[EndSkill] If this Skill generated Mang, lose 10 SP
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\nMoc monety +1 za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu (maks. 2)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang\n- Moc bazowa +4\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WinDuel] Zyskuje: [Breath] 5\n[EndSkill] Po Mang: zużywa 10 pkt Poczytalności
25. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
26. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
27. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] twice; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
30. [Umiejętność wroga [131404] (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [VibrationExplosion] 1회. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131404].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion] (1 raz). [Vibration] celu: licznik -1
31. [Umiejętność wroga [131405] (ulepszenie 1) — nazwa] 기꺼이 이 탄환으로 꿰뚫어주지
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].name
   limit: do 50 znaków
   EN: I'll Gladly Blast a Hole Through You
   PL: Z Przyjemnością Przestrzelę Cię na Wylot
32. [Umiejętność wroga [131405] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n대상의 [Combustion]과 [Vibration]의 합 4당, 코인 위력 + 1 (최대 2)\n[WhenUse] [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Combustion], [Vibration], [WhenUse]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]
   EN: At 6+ [Breath], Coin Power +1\nCoin Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] Gain +3 [Breath] Count
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\nMoc monety +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +3)
33. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 2, efekt 1 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Combustion] 위력만큼 분노 속성 피해를 줌.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność wroga [131405] (ulepszenie 1) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131405].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
42. [Umiejętność wroga [131406] (ulepszenie 1) — nazwa] 세치오나투라 디 엘레판테
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].name
   limit: do 40 znaków
   EN: Sezionatura di Elefante
   PL: Sezionatura di Elefante
43. [Umiejętność wroga [131406] (ulepszenie 1) — opis] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n대상의 [Combustion]과 [Vibration]의 합 4당, 코인 위력 + 1 (최대 2)\n[WhenUse] [Breath] 횟수 3 증가\n[DefeatDuel] 최종 피해량이 50%만큼 감소하고, 크리티컬이 발동하지 않음.\n이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Combustion], [Vibration], [WhenUse], [DefeatDuel]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: At 6+ [Breath], Coin Power +1\nCoin Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] Gain +3 [Breath] Count\n[DefeatDuel] Deal -50% final damage and does not hit Critically.\nDamage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Breath] na sobie wynosi co najmniej 6: moc monety +1\nMoc monety +1 za każde 4 punkty sumy efektów [Combustion] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[DefeatDuel] Końcowe obrażenia -50%, a trafienie krytyczne się nie aktywuje.\nObrażenia tej umiejętności nie przełamują celu
44. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
45. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 1, efekt 2 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 4
47. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
48. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 2, efekt 2 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +4 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +4)
51. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Vibration] 횟수 4 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +4 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +4)
52. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 3, efekt 2 — opis] [AccelBullet] 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
55. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [Combustion] 위력만큼 분노 속성 피해를 줌.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [131406] (ulepszenie 1) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].coinlist[#3].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CriticalOnSucceedAttack] Trigger [VibrationExplosion] twice; then, reduce target's [Vibration] Count by 2
   PL: [CriticalOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
59. [Umiejętność wroga [131407] (ulepszenie 1) — nazwa] 처분
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].name
   limit: do 40 znaków
   EN: Disposal
   PL: Usunięcie
60. [Umiejętność wroga [131407] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n<color=#ff6000><mark color=#ff000040><b><u>[FutureEyeOn] 수치 1당, 기본 위력 + 1, 피해량 + 10%</color></mark></b></u>\n[WhenUse] 대상의 현재 체력이 50% 이하면, 피해량 + 100%\n[WhenUse] 정신력이 0 이상이면, 망(望) 하나를 생성함\n- 기본 위력 + 4\n[WhenUse] [Breath] 횟수 3 증가\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 최종 피해량이 50%만큼 감소하고, 크리티컬이 발동하지 않음.\n이 스킬의 피해로 대상이 흐트러지지 않음\n[EnemyKill] 다음 턴에 무작위 수감자 1명에게 [TeachersPrey] 부여\n[EndSkill] [FullReload] (턴당 1회)\n[EndSkill] 망을 생성했으면, 정신력 10만큼 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [CantChangeTarget], [FutureEyeOn], [WhenUse], [Breath], [WinDuel], [DefeatDuel], [EnemyKill], [TeachersPrey], [EndSkill], [FullReload]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [FutureEyeOn] = 예지안 / Eye of Precognition; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [EnemyKill] = [적 처치 시] / [On Kill]; [TeachersPrey] = 사냥 표적 / Game Target …
   EN: [CantChangeTarget]\nCannot be Staggered before using this Skill\n<color=#ff6000><mark color=#ff000040><b><u>Base Power +1 and deal +10% damage for every [FutureEyeOn] Stack</color></mark></b></u>\n[WhenUse] If target has 50% or less HP, deal +100% damage\n[WhenUse] At 0+ SP, generate 1 Mang (望)\n- Base Power +4\n[WhenUse] Gain +3 [Breath] Count\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Deal -50% final damage and does not hit Critically.\nDamage dealt by this Skill cannot Stagger the target\n[EnemyKill] Inflict [TeachersPrey] against a random Sinner next turn\n[EndSkill] [FullReload] (once per turn)\n[EndSkill] If this Skill generated Mang, lose 10 SP
   PL: [CantChangeTarget]\nDo jej użycia brak przełamania\n<color=#ff6000><mark color=#ff000040><b><u>Za każdy punkt efektu [FutureEyeOn]: moc bazowa +1, obrażenia +10%</color></mark></b></u>\n[WhenUse] Jeśli obecne HP celu wynosi 50% lub mniej: obrażenia +100%\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang\n- Moc bazowa +4\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WinDuel] Zyskuje: [Breath] 5\n[DefeatDuel] Końcowe obrażenia -50%, a trafienie krytyczne się nie aktywuje.\nJej obrażenia nie przełamują\n[EnemyKill] Nakłada na następną turę na 1 losowego Grzesznika: [TeachersPrey]\n[EndSkill] Wywołuje: [FullReload] (1 raz na turę)\n[EndSkill] Jeśli stworzyła Mang: zużywa 10 pkt Poczytalności
61. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 6 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +6 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +6)
69. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 6 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +6 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +6)
70. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 5, efekt 2 — opis] [AccelBullet] 전부 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccelBullet]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round
   EN: Spend all [AccelBullet]
   PL: Zużywa cały efekt [AccelBullet]
74. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 5, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion] 3회. 대상의 [Vibration] 횟수 3 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#4].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion] 3 times; then, reduce target's [Vibration] Count by 3
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion] (3 razy). Licznik [Vibration] celu -3
75. [Umiejętność wroga [131407] (ulepszenie 1) — moneta 5, efekt 4 — opis] [CriticalOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].coinlist[#4].coindescs[#3].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Umiejętność wroga [131408] (ulepszenie 1) — nazwa] 예지
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131408].levelList[level=1].name
   limit: do 40 znaków
   EN: Precognition
   PL: Przewidywanie
77. [Umiejętność wroga [131408] (ulepszenie 1) — opis] 스킬의 모든 코인을 회피 성공할 시, 공격한 대상에게 ‘세치오나투라 디 코닐리오’으로 일방 공격함\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[FutureEyeOn] 수치 2당, 기본 위력 +1</u></b></mark></color>\n[WhenUse] [FullReload] (턴당 1회)\n[OnSucceedEvade] [Breath] 3 얻음 (턴당 2회)\n[OnSucceedEvade] 정신력 2 회복 (턴당 5회)\n[OnDefeatEvade] 정신력 5 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131408].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [FutureEyeOn], [FullReload], [OnSucceedEvade], [Breath], [OnDefeatEvade]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FutureEyeOn] = 예지안 / Eye of Precognition; [FullReload] = 재장전 / Reload; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: Upon successfully evading all Coins on a Skill, use "Sezionatura di Coniglio" as an Unopposed Attack against the attacker\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Base Power +1 for every 2 [FutureEyeOn] Stack</u></b></mark></color>\n[WhenUse] [FullReload] (once per turn)\n[OnSucceedEvade] Gain 3 [Breath] (2 times per turn)\n[OnSucceedEvade] Heal 2 SP (5 times per turn)\n[OnDefeatEvade] Lose 5 SP
   PL: Po uniku przed wszystkimi monetami atakuje jednostronnie atakującego przez ‘Sezionatura di Coniglio’\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Moc bazowa +1 za każde 2 punkty efektu [FutureEyeOn]</u></b></mark></color>\n[WhenUse] Wywołuje: [FullReload] (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] 3 (2 razy na turę)\n[OnSucceedEvade] Odzyskuje 2 pkt Poczytalności (5 razy na turę)\n[OnDefeatEvade] Poczytalność -5
78. [Umiejętność wroga [130606] (ulepszenie 1) — nazwa] 지키겠습니다.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=130606].levelList[level=1].name
   limit: do 40 znaków
   EN: I Will Protect.
   PL: Obronię.
79. [Umiejętność wroga [130606] (ulepszenie 1) — opis] [CanDuelGuard]\n[SupportProtect]전용 스킬\n[SupportProtect] 수치 1당, 받는 피해량 20% 감소\n[WhenUse] 아군의 정신력 8 증가\n[DefeatDuel] 다음 턴에 [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=130606].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportProtect], [WhenUse], [DefeatDuel], [Vulnerable]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [CanDuelGuard]\n[SupportProtect] Exclusive Skill\nTake -20% damage for every [SupportProtect] Stack\n[WhenUse] Heal allies by 8 SP\n[DefeatDuel] Gain 1 [Vulnerable] next turn
   PL: [CanDuelGuard]\nTylko dla efektu [SupportProtect]\nOtrzymywane obrażenia -20% za każdy punkt efektu [SupportProtect]\n[WhenUse] Poczytalność sojuszników +8\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 1
80. [Umiejętność wroga [130606] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=130606].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Umiejętność wroga [133101] (ulepszenie 1) — nazwa] 설치 미술 제 3호 ‘간이늑골’
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].name
   limit: do 60 znaków
   EN: Installation Art no. 3: Improvised Ribcage
   PL: Instalacja nr 3: “Prowizoryczna klatka żeber”
82. [Umiejętność wroga [133101] (ulepszenie 1) — opis] [CantDuel] [CantChangeTarget]\n레벨이 높은 적 우선 지정\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 대상의 [Laceration] 8당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [WhenUse], [Laceration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [CantDuel] [CantChangeTarget]\nPrioritizes enemy with the highest level\nThis Skill does not trigger Defense Skills\n[WhenUse] Coin Power +1 for every 8 [Laceration] on target (max 2)
   PL: [CantDuel] [CantChangeTarget]\nW pierwszej kolejności obiera za cel wroga o wyższym poziomie\nTa umiejętność nie aktywuje umiejętności obronnych\n[WhenUse] Moc monety +1 za każde 8 punktów efektu [Laceration] celu (maks. 2)
83. [Umiejętność wroga [133101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 체력 피해 대신 정신력 피해를 입힘
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal SP damage instead of HP damage
   PL: [OnSucceedAttack] Zadaje obrażenia Poczytalności zamiast obrażeń HP
84. [Umiejętność wroga [133101] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 정신력 15 회복
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 15 SP on self
   PL: [OnSucceedAttack] Odzyskuje 15 pkt Poczytalności
85. [Umiejętność wroga [133101] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [LivingSpecimenTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LivingSpecimenTheRings] = 신체관극 / Corpus Theater
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings] next turn</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Przełamuje cel i w następnej turze zmienia go w: [LivingSpecimenTheRings]</u></b></mark></color>
86. [Umiejętność wroga [133102] (ulepszenie 1) — nazwa] 해체
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].name
   limit: do 40 znaków
   EN: Anatomize
   PL: Rozbiór
87. [Umiejętność wroga [133102] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
88. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 4 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 4
90. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
91. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
93. [Umiejętność wroga [133102] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 1
94. [Umiejętność wroga [133103] (ulepszenie 1) — nazwa] 재료획득 - 피로 목욕하는 오브제
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].name
   limit: do 60 znaków
   EN: Gather Ingredient - Blood-bathed Objet
   PL: Pozyskanie Materiału - Objet Skąpany we Krwi
95. [Umiejętność wroga [133103] (ulepszenie 1) — opis] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: W pierwszej kolejności obiera za cel Teatr Ciał\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
96. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +1)
98. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
99. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultReduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultReduction] = 위력 감소 / Power Down
   EN: [OnSucceedAttack] Inflict 1 [ResultReduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [ResultReduction] 1
101. [Umiejętność wroga [133103] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ResultEnhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [OnSucceedAttack] Gain 1 [ResultEnhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [ResultEnhancement] 1
102. [Umiejętność wroga [133104] (ulepszenie 1) — nazwa] 티비아의 멜로디 - 해체된 것이 해체되지 않은 것을 해체하는 것
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].name
   limit: do 90 znaków
   EN: Tibia's Melody - Anatomization of the Unanatomized by the Anatomized
   PL: Melodia Tibii - Rozebrane Rozbiera Nierozebrane
103. [Umiejętność wroga [133104] (ulepszenie 1) — opis] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [EndSkill], [MineTheRings]
   znaczenie tagów: [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MineTheRings] expires
   PL: W turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia -60%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [MineTheRings] znika
104. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 5 SP damage
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
106. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5 SP (once per Skill)
   PL: [OnSucceedAttack] Odzyskuje 5 pkt Poczytalności (1 raz na umiejętność)
107. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vulnerable]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vulnerable] = 취약 / Fragile
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
109. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 1 [Protection] next turn (once per Skill)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 1 (1 raz na umiejętność)
110. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [AttackDmgDown] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [AttackDmgDown] 1
112. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn (once per Skill)
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp] 1 (1 raz na umiejętność)
113. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [133104] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
115. [Umiejętność wroga [133105] (ulepszenie 1) — nazwa] 우린 피와 살을 사랑해요
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].name
   limit: do 60 znaków
   EN: Oh, How We Love the Flesh and the Blood
   PL: Kochamy Krew i Ciało
116. [Umiejętność wroga [133105] (ulepszenie 1) — opis] 약지 제자 - 알비나를 대상으로 우선 지정함\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[AttackDmgDown] 4 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [AttackDmgDown]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: Prioritizes The Ring Apprentice - Albina\n[DefeatDuel] Gain <color=#ff6000><mark=#ff000040><b><u>4 [AttackDmgDown]</u></b></mark></color>
   PL: W pierwszej kolejności obiera za cel: Uczennica Serdecznego Palca - Albina\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [AttackDmgDown] 4</u></b></mark></color>
117. [Umiejętność wroga [133105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [133105] (ulepszenie 1) — moneta 1, efekt 2 — opis] 이 코인은 체력 피해를 입히지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin does not deal HP damage
   PL: Ta moneta nie zadaje obrażeń HP
119. [Umiejętność wroga [133105] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [133105] (ulepszenie 1) — moneta 1, efekt 4 — opis] - 대상이 아군이면 이 효과를 대신하여 다음 턴까지 [AttackUp] 6 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133105].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: - If target is an ally, apply 6 [AttackUp] instead of the effect above
   PL: - Jeśli cel to sojusznik, zamiast tego efektu nakłada do następnej tury: [AttackUp] 6
121. [Umiejętność wroga [133106] (ulepszenie 1) — nazwa] 전시회 주최
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133106].levelList[level=1].name
   limit: do 40 znaków
   EN: Curating the Exhibition
   PL: Kuratorowanie Wystawy
122. [Umiejętność wroga [133106] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[SupportProtect] 2 얻음</u></b></mark></color>\n[WhenUse] 공격자의 공격 종료 전까지 공격자가 보유한 [Laceration] 횟수가 감소하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133106].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [SupportProtect], [WhenUse], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Gain 2 [SupportProtect]</u></b></mark></color>\n[WhenUse] The attacker does not lose [Laceration] Count before Attack End
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [SupportProtect] 2</u></b></mark></color>\n[WhenUse] Do końca ataku atakującego licznik jego efektu [Laceration] nie spada
123. [Umiejętność wroga [133107] (ulepszenie 1) — nazwa] 반달리즘은 사절이랍니다
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].name
   limit: do 50 znaków
   EN: Please. Vandalism is Prohibited.
   PL: Wandalizmu Prosimy nie Uprawiać
124. [Umiejętność wroga [133107] (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 1 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse], [Protection], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nCannot be Staggered before using this Skill\n[WhenUse] Gain 1 [Protection]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [DuelCounter]\nUmiejętność wyłącznie dla efektu [SupportProtect]\nDo użycia tej umiejętności nie ulega przełamaniu\n[WhenUse] Zyskuje: [Protection] 1\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
125. [Umiejętność wroga [133107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność wroga [133107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność wroga [133107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [133107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [133108] (ulepszenie 1) — nazwa] 폐장 - 설치미술 제 1호 ‘당신들이 흩뿌린 살과 뼈가 객석이 되어’
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133108].levelList[level=1].name
   limit: do 110 znaków
   EN: Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats
   PL: Zamknięcie - Instalacja nr 1: “Widownia z waszych rozsianych ciał i kości”
130. [Umiejętność wroga [133108] (ulepszenie 1) — opis] [CantDuel]\n레벨이 높은 적을 대상으로 우선 지정함\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 대상의 [Laceration] 8당, 코인 위력 +1 (최대 2)\n[EndSkill] 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133108].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Laceration], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\nPrioritizes enemy with the highest level\nThis Skill does not trigger Defense Skills\n[WhenUse] Coin Power +1 for every 8 [Laceration] on target (max 2)\n[EndSkill] End this turn
   PL: [CantDuel]\nW pierwszej kolejności obiera za cel wroga o wyższym poziomie\nTa umiejętność nie aktywuje umiejętności obronnych\n[WhenUse] Moc monety +1 za każde 8 punktów efektu [Laceration] celu (maks. 2)\n[EndSkill] Kończy turę
131. [Umiejętność wroga [133108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 현재 체력이 최대 체력의 60% 미만이면, 체력 피해 대신 정신력 피해를 입힘
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] At less than 60% HP, deal SP damage instead of HP damage
   PL: [OnSucceedAttack] Jeśli obecne HP jest poniżej 60% maks. HP, zadaje obrażenia Poczytalności zamiast obrażeń HP
132. [Umiejętność wroga [133108] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [133601] (ulepszenie 1) — nazwa] 도축 - 갈비뼈
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133601].levelList[level=1].name
   limit: do 40 znaków
   EN: Butcher - Ribs
   PL: Ubój - Żebra
134. [Umiejętność wroga [133601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1
135. [Umiejętność wroga [133601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [133601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [133601] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [133602] (ulepszenie 1) — nazwa] 회전분쇄
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133602].levelList[level=1].name
   limit: do 40 znaków
   EN: Rotator Crush
   PL: Obrotowe Zmiażdżenie
139. [Umiejętność wroga [133602] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133602].levelList[level=1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność wroga [133602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
141. [Umiejętność wroga [133602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
142. [Umiejętność wroga [133602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1
143. [Umiejętność wroga [133603] (ulepszenie 1) — nazwa] 힘줄파열
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].name
   limit: do 40 znaków
   EN: Tendon Tear
   PL: Zerwanie Ścięgien
144. [Umiejętność wroga [133603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 2)
   PL: [WhenUse] Moc monety +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)
145. [Umiejętność wroga [133603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 6 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 6
146. [Umiejętność wroga [133603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Umiejętność wroga [133603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność wroga [133603] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [133604] (ulepszenie 1) — nazwa] 파시아 식사 시간이야
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Eat, Fascia
   PL: Fascia, pora jeść
150. [Umiejętność wroga [133604] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
151. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
153. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
155. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje 5 pkt obrażeń Poczytalności
157. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 10 회복
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 SP on self
   PL: [OnSucceedAttack] Odzyskuje 10 pkt Poczytalności
158. [Umiejętność wroga [133604] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [HumanFleshTheRings] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HumanFleshTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HumanFleshTheRings] = 생체 재료 / Corpus Ingredient
   EN: [OnSucceedAttack] Gain 1 [HumanFleshTheRings]
   PL: [OnSucceedAttack] Zyskuje: [HumanFleshTheRings] 1
159. [Umiejętność wroga [133605] (ulepszenie 1) — nazwa] 억압당한 육체의 해방
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].name
   limit: do 50 znaków
   EN: Liberation of the Repressed Flesh
   PL: Wyzwolenie Stłamszonego Ciała
160. [Umiejętność wroga [133605] (ulepszenie 1) — opis] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [EndSkill], [BoneBladeTheRings]
   znaczenie tagów: [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [BoneBladeTheRings] expires
   PL: W turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia -60%, a obrażenia tej umiejętności nie przełamują celu\n[EndSkill] [BoneBladeTheRings] znika
161. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność wroga [133605] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [133606] (ulepszenie 1) — nazwa] 시작된 전시회
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133606].levelList[level=1].name
   limit: do 40 znaków
   EN: The Exhibition Begins
   PL: Wystawa się Zaczyna
173. [Umiejętność wroga [133606] (ulepszenie 1) — opis] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[SupportProtect] 1 얻음</u></b></mark></color>\n[StartBattle] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133606].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [StartBattle], [SupportProtect], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [Agility] = 신속 / Haste
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u> Gain 1 [SupportProtect]</u></b></mark></color>\n[StartBattle] Gain 1 [Agility] next turn
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>Zyskuje: [SupportProtect] 1</u></b></mark></color>\n[StartBattle] Zyskuje na następną turę: [Agility] 1
174. [Umiejętność wroga [133607] (ulepszenie 1) — nazwa] 반달리즘은 사절이야
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].name
   limit: do 50 znaków
   EN: You there. Vandalism is Prohibited.
   PL: Żadnego Wandalizmu
175. [Umiejętność wroga [133607] (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 1 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [133607] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność wroga [133607] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność wroga [133607] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność wroga [133607] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133607].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność wroga [132701] (ulepszenie 1) — nazwa] 짓밟기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].name
   limit: do 40 znaków
   EN: Stomping
   PL: Deptanie
181. [Umiejętność wroga [132701] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 4+ [Laceration], Coin Power +1
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1
182. [Umiejętność wroga [132701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
183. [Umiejętność wroga [132701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Umiejętność wroga [132701] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Umiejętność wroga [132701] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132701].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ReinforcedTattooSpider], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] If this unit has [ReinforcedTattooSpider], inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpider], nakłada: [Paralysis] 2
186. [Umiejętność wroga [132702] (ulepszenie 1) — nazwa] 걷어차기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132702].levelList[level=1].name
   limit: do 40 znaków
   EN: Punting
   PL: Kopniak
187. [Umiejętność wroga [132702] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132702].levelList[level=1].desc
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność wroga [132702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5
   PL: [OnSucceedAttack] Zadaje 5 pkt obrażeń przełamania
189. [Umiejętność wroga [132702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność wroga [132703] (ulepszenie 1) — nazwa] 원한 스탬핑
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].name
   limit: do 40 znaków
   EN: Stamp of Vengeance
   PL: Stempel Zemsty
191. [Umiejętność wroga [132703] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [EndSkill], [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc bazowa +1 za każde 3 punkty efektu [Laceration] celu (maks. 3)\n[EndSkill] Zużywa cały efekt [ResentmentSpider] na sobie i zyskuje: [DaughterEducationSpider] 1
192. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 3
198. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Umiejętność wroga [132703] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132703].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Umiejętność wroga [132704] (ulepszenie 1) — nazwa] 고작 이거에 부서지지 말라고!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].name
   limit: do 60 znaków
   EN: Don't Let Somethin' Like This Break Ya!
   PL: Nie daj się złamać byle czemu!
202. [Umiejętność wroga [132704] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 타격 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ReinforcedTattooSpider]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 5 Blunt bonus damage On Coin Hit
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Uderzenia: 5
203. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 2 [Binding]
   PL: [OnSucceedAttack] Nakłada: [Binding] 2
205. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 10
207. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Umiejętność wroga [132704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 2
209. [Umiejętność wroga [132705] (ulepszenie 1) — nazwa] 규칙 위반
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132705].levelList[level=1].name
   limit: do 40 znaków
   EN: Rule Violation
   PL: Złamanie Zasad
210. [Umiejętność wroga [132705] (ulepszenie 1) — opis] 피격 시 자신의 [ReinforcedTattooSpider] 1당 이 스킬 1회 재사용 (최대 1회)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132705].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [ReinforcedTattooSpider], [WhenUse], [Laceration]
   znaczenie tagów: [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: When hit, Reuse this Skill once for every [ReinforcedTattooSpider] on self (1 time max)\n[WhenUse] If this unit has [ReinforcedTattooSpider], On Coin Hit, inflict +1 [Laceration] Count
   PL: Po przyjęciu ciosu ta umiejętność jest używana ponownie 1 raz za każdy punkt efektu [ReinforcedTattooSpider] na sobie (maks. 1 raz)\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą [Laceration] celu: licznik +1
211. [Umiejętność wroga [132705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [132705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 10
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 10
213. [Umiejętność wroga [132706] (ulepszenie 1) — nazwa] 포장 하나 뜯는다!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].name
   limit: do 50 znaków
   EN: Gonna Unbox a Layer of Packaging!
   PL: Zrywam jedną warstwę opakowania!
214. [Umiejętność wroga [132706] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 타격 피해 10\n[EndSkill] [MiddleFatherSwordOne]이 [MiddleFatherSwordTwo] 상태가 됨
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [ReinforcedTattooSpider], [EndSkill], [MiddleFatherSwordOne], [MiddleFatherSwordTwo]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordOne] = 봉인된 검 / Sealed Sword; [MiddleFatherSwordTwo] = 1단계 봉인 해제 / First Seal Removed
   EN: [CantChangeTarget]\n[WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage on Coin Hit\n[EndSkill] [MiddleFatherSwordOne] becomes [MiddleFatherSwordTwo]
   PL: [CantChangeTarget]\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Uderzenia: 10\n[EndSkill] [MiddleFatherSwordOne] zmienia się w stan: [MiddleFatherSwordTwo]
215. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [132706] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132706].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [132707] (ulepszenie 1) — nazwa] 짓밟기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].name
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [132707] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 다음 턴에 [ParryingResultUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [ParryingResultUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Gain 1 [ParryingResultUp] next turn (2 times per turn)
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Zyskuje na następną turę: [ParryingResultUp] 1 (2 razy na turę)
223. [Umiejętność wroga [132707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [132707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [132707] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Umiejętność wroga [132707] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132707].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Umiejętność wroga [132708] (ulepszenie 1) — nazwa] 걷어차기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132708].levelList[level=1].name
   (powtórzenie elementu 186 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [132708] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 다음 턴에 [VioletDamageUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132708].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [VioletDamageUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Gain 1 [VioletDamageUp] next turn (2 times per turn)
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Zyskuje na następną turę: [VioletDamageUp] 1 (2 razy na turę)
229. [Umiejętność wroga [132708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
230. [Umiejętność wroga [132708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [132709] (ulepszenie 1) — nazwa] 원한 스탬핑
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].name
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [132709] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [EndSkill], [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc bazowa +1 za każde 3 punkty efektu [Laceration] celu (maks. 3)\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[EndSkill] Zużywa cały efekt [ResentmentSpider] na sobie i zyskuje: [DaughterEducationSpider] 1
233. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność wroga [132709] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132709].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność wroga [132710] (ulepszenie 1) — nazwa] 후끈해지지 않나?!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].name
   limit: do 40 znaków
   EN: Are Ya Feelin' the Heat?!
   PL: Robi się gorąco, co?!
243. [Umiejętność wroga [132710] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 타격 피해 10\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Coin Hit\n[BeforeAttack] At 50% or less HP, deal +40% damage
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Uderzenia: 10\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: obrażenia +40%
244. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 추가 타격 피해 15
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 15
250. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność wroga [132710] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132710].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 3
253. [Umiejętność wroga [132711] (ulepszenie 1) — nazwa] 규칙 위반
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132711].levelList[level=1].name
   (powtórzenie elementu 209 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [132711] (ulepszenie 1) — opis] 피격 시 <color=#ff6000><mark=#ff000040><b><u>자신의 [ReinforcedTattooSpider] 1당 이 스킬 1회 재사용</u></b></mark></color> (최대 1회)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132711].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ReinforcedTattooSpider], [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: When hit, <color=#ff6000><mark=#ff000040><b><u>Reuse this Skill once for every [ReinforcedTattooSpider] on self</u></b></mark></color> (1 time max)\n[WhenUse] If this unit has [ReinforcedTattooSpider], On Coin Hit, inflict +1 [Laceration] Count\n[BeforeAttack] At 50% or less HP, deal +40% damage
   PL: Po przyjęciu ciosu <color=#ff6000><mark=#ff000040><b><u>ta umiejętność jest używana ponownie 1 raz za każdy punkt efektu [ReinforcedTattooSpider] na sobie</u></b></mark></color> (maks. 1 raz)\n[WhenUse] Z efektem [ReinforcedTattooSpider]: przy trafieniu monetą [Laceration] celu: licznik +1\n[BeforeAttack] Przy HP 50% lub mniej: obrażenia +40%
255. [Umiejętność wroga [132711] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [132711] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność wroga [132712] (ulepszenie 1) — nazwa] 두번째 포장지까지 벗기게 되는군.
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].name
   limit: do 70 znaków
   EN: Looks Like I Gotta Unbox the Second Layer, too.
   PL: Przyjdzie zerwać i drugie opakowanie.
258. [Umiejętność wroga [132712] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 타격 피해 10\n[EndSkill] [MiddleFatherSwordTwo] 상태가 [MiddleFatherSwordThree] 상태가 됨
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [ReinforcedTattooSpider], [EndSkill], [MiddleFatherSwordTwo], [MiddleFatherSwordThree]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordTwo] = 1단계 봉인 해제 / First Seal Removed; [MiddleFatherSwordThree] = 2단계 봉인 해제 / Second Seal Removed
   EN: [CantChangeTarget]\n[WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage on Coin Hit\n[EndSkill] [MiddleFatherSwordTwo] becomes [MiddleFatherSwordThree]
   PL: [CantChangeTarget]\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Uderzenia: 10\n[EndSkill] [MiddleFatherSwordTwo] zmienia się w stan: [MiddleFatherSwordThree]
259. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność wroga [132712] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132712].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 5 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 5
267. [Umiejętność wroga [132801] (ulepszenie 1) — nazwa] 몸 좀 풀어볼까?
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].name
   limit: do 40 znaków
   EN: Time for Some Warm-up!
   PL: Rozgrzejemy się?
268. [Umiejętność wroga [132801] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면 기본 위력 +2\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefeatDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: If target has 5+ [Laceration], Base Power +2\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +2\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
269. [Umiejętność wroga [132801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
270. [Umiejętność wroga [132801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 269 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [132801] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność wroga [132801] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 3
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 3 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 3
273. [Umiejętność wroga [132801] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ReinforcedTattooSpiderDaughter], [Binding]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [Binding] = 속박 / Bind
   EN: [UnBrokenCoinOnSucceedAttack] If this unit has [ReinforcedTattooSpiderDaughter], inflict 2 [Binding]
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpiderDaughter], nakłada: [Binding] 2
274. [Umiejętność wroga [132802] (ulepszenie 1) — nazwa] 욜라 패기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].name
   limit: do 40 znaków
   EN: Totally Badass Ass-kicking
   PL: Kozackie Skopanie Tyłka
275. [Umiejętność wroga [132802] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면 기본 위력 +2\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 [Laceration] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpiderDaughter]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos
   EN: If target has 5+ [Laceration], Base Power +2\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict 2 [Laceration] On Coin Hit
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc bazowa +2\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą nakłada: [Laceration] 2
276. [Umiejętność wroga [132802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
277. [Umiejętność wroga [132802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [132802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 추가 타격 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [132802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [132802] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 [GotACompliment]가 4 이상이면, 이 코인 3회 재사용
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132802].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [GotACompliment]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GotACompliment] = 칭찬 받았다! / I Got Praised!
   EN: [OnSucceedAttack] At 4+ [GotACompliment], Reuse this Coin 3 times
   PL: [OnSucceedAttack] Jeśli [GotACompliment] na sobie wynosi co najmniej 4: ta moneta jest używana ponownie 3 razy
281. [Umiejętność wroga [132803] (ulepszenie 1) — nazwa] 해결사 배 가르기!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132803].levelList[level=1].name
   limit: do 40 znaków
   EN: Fixer Disemboweling!
   PL: Patroszenie Fiksera!
282. [Umiejętność wroga [132803] (ulepszenie 1) — opis] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[EndSkill] 자신의 [GotACompliment]가 2 이상이면, 다음 턴에 [VioletDamageUp] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132803].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOnSpider], [TabExplain], [Laceration], [WhenUse], [ReinforcedTattooSpiderDaughter], [EndSkill], [GotACompliment], [VioletDamageUp]
   znaczenie tagów: [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [EndSkill] = [공격 종료시] / [Attack End]; [GotACompliment] = 칭찬 받았다! / I Got Praised!; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nIf target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[EndSkill] At 2+ [GotACompliment], gain 1 [VioletDamageUp] next turn
   PL: W stanie [HeatingWireOnSpider] ta umiejętność ma efekt Rozgrzanych Ostrzy[TabExplain]\nJeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą [Laceration] celu: licznik +1\n[EndSkill] Jeśli [GotACompliment] na sobie wynosi co najmniej 2: zyskuje na następną turę: [VioletDamageUp] 1
283. [Umiejętność wroga [132803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność wroga [132803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [132804] (ulepszenie 1) — nazwa] 십자난무!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].name
   limit: do 40 znaków
   EN: Crossing Dervish!
   PL: Krzyżowy wir!
286. [Umiejętność wroga [132804] (ulepszenie 1) — opis] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOnSpider], [TabExplain], [Laceration], [WhenUse], [ReinforcedTattooSpiderDaughter], [DefeatDuel]
   znaczenie tagów: [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nIf target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: W stanie [HeatingWireOnSpider] ta umiejętność ma efekt Rozgrzanych Ostrzy[TabExplain]\nJeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą [Laceration] celu: licznik +1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
287. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 5 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 5
295. [Umiejętność wroga [132804] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [132805] (ulepszenie 1) — nazwa] 바이올렛 브레이크 슬램!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].name
   limit: do 40 znaków
   EN: Violet~ Breaking Slam!
   PL: Violet Break Slam!
297. [Umiejętność wroga [132805] (ulepszenie 1) — opis] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[WhenUse] 자신의 체력이 40% 이하일 때, 피해량 +60%\n[WhenUse] 자신의 [GotACompliment]가 5 이상이면, 코인 적중시 50% 확률로 [Paralysis] 1 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpiderDaughter]을 전부 소모하고, [GotACompliment] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOnSpider], [TabExplain], [WhenUse], [ReinforcedTattooSpiderDaughter], [Laceration], [GotACompliment], [Paralysis], [DefeatDuel], [EndSkill], [ResentmentSpiderDaughter]
   znaczenie tagów: [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [Laceration] = 출혈 / Bleed; [GotACompliment] = 칭찬 받았다! / I Got Praised!; [Paralysis] = 마비 / Paralyze; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[WhenUse] At 40% or less HP, deal +60% damage\n[WhenUse] At 5+ [GotACompliment], 50% chance to inflict 1 [Paralysis] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpiderDaughter] on self and gain 1 [GotACompliment]
   PL: W stanie [HeatingWireOnSpider] ta umiejętność ma efekt Rozgrzanych Ostrzy[TabExplain]\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą [Laceration] celu: licznik +1\n[WhenUse] Jeśli własne HP wynosi 40% lub mniej: obrażenia +60%\n[WhenUse] Jeśli [GotACompliment] na sobie wynosi co najmniej 5: przy trafieniu monetą 50% szans na nałożenie: [Paralysis] 1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[EndSkill] Zużywa cały efekt [ResentmentSpiderDaughter] na sobie i zyskuje: [GotACompliment] 1
298. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 5
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje 5 pkt obrażeń przełamania
307. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [132805] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 182 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [132806] (ulepszenie 1) — nazwa] 가만 안둬
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132806].levelList[level=1].name
   limit: do 50 znaków
   EN: I'll Get You Back for This...!
   PL: Nie daruję ci!
310. [Umiejętność wroga [132806] (ulepszenie 1) — opis] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n피격 시 <color=#ff6000><mark=#ff000040><b><u>자신의 [ReinforcedTattooSpiderDaughter] 1당 이 스킬 1회 재사용</u></b></mark></color> (최대 2회)\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 [Laceration] 1 부여\n[WhenUse] 자신의 체력이 40% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132806].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HeatingWireOnSpider], [TabExplain], [ReinforcedTattooSpiderDaughter], [WhenUse], [Laceration]
   znaczenie tagów: [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nWhen Hit, <color=#ff6000><mark=#ff000040><b><u>Reuse this Skill once for every [ReinforcedTattooSpiderDaughter] on self</u></b></mark></color> (2 times max)\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict 1 [Laceration] On Coin Hit\n[WhenUse] At 40% or less HP, deal +40% damage
   PL: W stanie [HeatingWireOnSpider] ta umiejętność ma efekt Rozgrzanych Ostrzy[TabExplain]\nPo przyjęciu ciosu <color=#ff6000><mark=#ff000040><b><u>ta umiejętność jest używana ponownie 1 raz za każdy punkt efektu [ReinforcedTattooSpiderDaughter] na sobie</u></b></mark></color> (maks. 2 razy)\n[WhenUse] Z efektem [ReinforcedTattooSpiderDaughter]: przy trafieniu monetą nakłada: [Laceration] 1\n[WhenUse] Przy HP 40% lub mniej: obrażenia +40%
311. [Umiejętność wroga [132806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [132806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
313. [Umiejętność wroga [132806] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132806].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność wroga [134101] (ulepszenie 1) — nazwa] 짓밟기!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].name
   limit: do 40 znaków
   EN: Stomping!
   PL: Deptanie!
315. [Umiejętność wroga [134101] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 다음 턴에 [SkillPowerUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WhenUse], [ReinforcedTattooSpider], [DefeatDuel], [SkillPowerUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [DefeatDuel] = [합 패배] / [Clash Lose]; [SkillPowerUp] = 기본 위력 증가 / Base Power Up
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Gain 1 [SkillPowerUp] next turn (2 times per turn)
   PL: Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowo nakłada: [Laceration] 1\n[DefeatDuel] Zyskuje na następną turę: [SkillPowerUp] 1 (2 razy na turę)
316. [Umiejętność wroga [134101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
317. [Umiejętność wroga [134101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [134101] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [134101] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134101].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność wroga [134102] (ulepszenie 1) — nazwa] 걷어차기!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134102].levelList[level=1].name
   limit: do 40 znaków
   EN: Punting!
   PL: Kopniak!
321. [Umiejętność wroga [134102] (ulepszenie 1) — opis] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 다음 턴에 [VioletDamageUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134102].levelList[level=1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Umiejętność wroga [134102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 15
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 15
   PL: [OnSucceedAttack] Zadaje 15 pkt obrażeń przełamania
323. [Umiejętność wroga [134102] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 15
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [134103] (ulepszenie 1) — nazwa] 즉결 처형 스탬핑!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].name
   limit: do 60 znaków
   EN: Stamp of Complete and Total Extermination!
   PL: Stempel doraźnej egzekucji!
325. [Umiejętność wroga [134103] (ulepszenie 1) — opis] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].desc
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 5
332. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
334. [Umiejętność wroga [134103] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134103].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Umiejętność wroga [134104] (ulepszenie 1) — nazwa] 슬슬 녹아 죽을 차례다
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Melt Away and Die
   PL: Pora się Roztopić na Śmierć
336. [Umiejętność wroga [134104] (ulepszenie 1) — opis] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 참격 피해 10\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ReinforcedTattooSpider], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Slash bonus damage On Coin Hit\n[BeforeAttack] At 50% or less HP, deal +40% damage
   PL: [WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Cięcia: 10\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: obrażenia +40%
337. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Binding] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 추가 참격 피해 15
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 15 Slash bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Cięcia: 15
343. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Umiejętność wroga [134104] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134104].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [134105] (ulepszenie 1) — nazwa] 규칙 위반!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134105].levelList[level=1].name
   limit: do 40 znaków
   EN: Rule Violation!
   PL: Złamanie zasad!
347. [Umiejętność wroga [134105] (ulepszenie 1) — opis] 피격 시 <color=#ff6000><mark=#ff000040><b><u>자신의 [ReinforcedTattooSpider] 1당 이 스킬 1회 재사용</u></b></mark></color> (최대 1회)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134105].levelList[level=1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Umiejętność wroga [134105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 316 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [134105] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 212 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Umiejętność wroga [134106] (ulepszenie 1) — nazwa] 레바테인 - 여기까지 꺼내는 것도 오랜만이군!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].name
   limit: do 90 znaków
   EN: Lævateinn - Been a While Since I Had to Unbox the Whole Thing!
   PL: Lævateinn - Dawno nie trzeba było go tak rozpakowywać!
351. [Umiejętność wroga [134106] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 추가 참격 피해 10\n[EndSkill] [MiddleFatherSwordThree] 상태가 [MiddleFatherSwordFour]이 됨
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [ReinforcedTattooSpider], [EndSkill], [MiddleFatherSwordThree], [MiddleFatherSwordFour]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [EndSkill] = [공격 종료시] / [Attack End]; [MiddleFatherSwordThree] = 2단계 봉인 해제 / Second Seal Removed; [MiddleFatherSwordFour] = 레바테인 / Lævateinn
   EN: [CantChangeTarget]\n[WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Slash bonus damage on Coin Hit\n[EndSkill] [MiddleFatherSwordThree] becomes [MiddleFatherSwordFour]
   PL: [CantChangeTarget]\n[WhenUse] Jeśli ma efekt [ReinforcedTattooSpider]: przy trafieniu monetą dodatkowe obrażenia od Cięcia: 10\n[EndSkill] [MiddleFatherSwordThree] zmienia się w stan: [MiddleFatherSwordFour]
352. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 10 Slash bonus damage
   PL: [OnSucceedAttack] Dodatkowe obrażenia od Cięcia: 10
354. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [134106] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Vulnerable] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134106].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 10 [Vulnerable]
   PL: [OnSucceedAttack] Nakłada: [Vulnerable] 10
360. [Umiejętność wroga [134107] (ulepszenie 1) — nazwa] 배떼지를 갈라주지
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Gut Ya Like a Fish
   PL: Wypatroszę Cię jak Rybę
361. [Umiejętność wroga [134107] (ulepszenie 1) — opis] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [SkillPowerUp] 1 얻음 (턴당 2회)\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [DefeatDuel], [SkillPowerUp], [BeforeAttack], [Combustion]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [SkillPowerUp] = 기본 위력 증가 / Base Power Up; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [SkillPowerUp] next turn (2 times per turn)\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] Traci 10 pkt Poczytalności\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[DefeatDuel] Zyskuje na następną turę: [SkillPowerUp] 1 (2 razy na turę)\n[BeforeAttack] Zyskuje efekt [Combustion] równy (liczba monet tej umiejętności x 2)
362. [Umiejętność wroga [134107] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Umiejętność wroga [134107] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 10
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje 10 pkt obrażeń przełamania
364. [Umiejętność wroga [134107] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [134107] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [134107] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10 (licznik +2)
367. [Umiejętność wroga [134108] (ulepszenie 1) — nazwa] 칼빵 [레바테인]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].name
   limit: do 40 znaków
   EN: Gut Stab [Lævateinn]
   PL: Kosa w bebechy [Lævateinn]
368. [Umiejętność wroga [134108] (ulepszenie 1) — opis] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [DefeatDuel], [BeforeAttack], [Combustion]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] Traci 10 pkt Poczytalności\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Przy HP 50% lub mniej: obrażenia +40%\n[BeforeAttack] Zyskuje efekt [Combustion] równy (liczba monet tej umiejętności x 2)
369. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 10 Blunt bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Uderzenia: 10
371. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 10
375. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 4 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [134108] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Combustion]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Combustion] 10
379. [Umiejętność wroga [134109] (ulepszenie 1) — nazwa] ...즉결처형[레바테인]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].name
   limit: do 70 znaków
   EN: ... Complete and Total Extermination [Lævateinn]
   PL: …Doraźna egzekucja [Lævateinn]
380. [Umiejętność wroga [134109] (ulepszenie 1) — opis] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +60%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [DefeatDuel], [BeforeAttack], [Combustion]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +60% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] Traci 10 pkt Poczytalności\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu\n[BeforeAttack] Przy HP 50% lub mniej: obrażenia +60%\n[BeforeAttack] Zyskuje efekt [Combustion] równy (liczba monet tej umiejętności x 2)
381. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
383. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
385. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 10 Slash bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Cięcia: 10
386. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 추가 참격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
391. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 추가 관통 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal 10 Pierce bonus damage
   PL: [UnBrokenCoinOnSucceedAttack] Dodatkowe obrażenia od Przebicia: 10
393. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 5, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 추가 타격 피해 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#4].coindescs[#2].desc
   (powtórzenie elementu 370 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Umiejętność wroga [134109] (ulepszenie 1) — moneta 5, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 자신에게 [ReinforcedTattooSpider]이 있으면, [Paralysis] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].coinlist[#4].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ReinforcedTattooSpider], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] If this unit has [ReinforcedTattooSpider], inflict 5 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli ma efekt [ReinforcedTattooSpider], nakłada: [Paralysis] 5
395. [Umiejętność wroga [134110] (ulepszenie 1) — nazwa] 규칙 위반!!
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134110].levelList[level=1].name
   limit: do 40 znaków
   EN: Rule Violation!!
   PL: Złamanie zasad!!
396. [Umiejętność wroga [134110] (ulepszenie 1) — opis] 피격 시 자신의 [ReinforcedTattooSpider] 1당 이 스킬 1회 재사용 (최대 1회)\n[BeforeUse] 자신의 정신력 10 감소\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134110].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [ReinforcedTattooSpider], [BeforeUse], [BeforeAttack], [Combustion]
   znaczenie tagów: [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]; [BeforeUse] = [사용전] / [Before Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Combustion] = 화상 / Burn
   EN: When Hit, Reuse this Skill once for every [ReinforcedTattooSpider] on self (1 time max)\n[BeforeUse] Lose 10 SP\n[BeforeAttack] At 50% or less HP, deal +40% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: Po przyjęciu ciosu: za każdy punkt efektu [ReinforcedTattooSpider] na sobie ponowne użycie tej umiejętności (maks. 1 raz)\n[BeforeUse] Traci 10 pkt Poczytalności\n[BeforeAttack] Przy HP 50% lub mniej: obrażenia +40%\n[BeforeAttack] Zyskuje efekt [Combustion] równy (liczba monet tej umiejętności x 2)
397. [Umiejętność wroga [134110] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Umiejętność wroga [134110] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134110].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
399. [Umiejętność wroga [133901] (ulepszenie 1) — nazwa] 황제의 주먹
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133901].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Fist
   PL: Cesarska Pięść
400. [Umiejętność wroga [133901] (ulepszenie 1) — opis] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133901].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OffenseBug]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target
   PL: Obrażenia +20% za każdy rodzaj negatywnego efektu celu (maks. 100%)\nObrażenia +10% za każde 2 punkty efektu [OffenseBug] celu
401. [Umiejętność wroga [133901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 2 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 Potency and +2 Count of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt spośród: [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (moc 2, licznik +2)
402. [Umiejętność wroga [133901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 2 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Umiejętność wroga [133902] (ulepszenie 1) — nazwa] 황제의 채찍과 주먹
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Whip & Fist
   PL: Cesarski Bicz i Pięść
404. [Umiejętność wroga [133902] (ulepszenie 1) — opis] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [OffenseBug], [DefeatDuel]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +20% za każdy rodzaj negatywnego efektu celu (maks. 100%)\nObrażenia +10% za każde 2 punkty efektu [OffenseBug] celu\n[DefeatDuel] Obrażenia -80%, a te obrażenia nie przełamują celu
405. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 3 부여, 3 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 Potency and +3 Count of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt spośród: [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (moc 3, licznik +3)
407. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 3 부여, 3 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Umiejętność wroga [133902] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 5 얻음, 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 5 [Breath] and +3 [Breath] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 5, [Breath] (licznik +3)
411. [Umiejętność wroga [133903] (ulepszenie 1) — nazwa] 황제의 포식
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Devouring
   PL: Cesarskie Pożarcie
412. [Umiejętność wroga [133903] (ulepszenie 1) — opis] [WhenUse] 합을 진행한 스킬의 <color=#ff6000><mark color=#ff000040><b><u>[SuperCoin] 1개당, 기본 위력 + 10</color></mark></b></u>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [WhenUse], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Base Power +10 for every [SuperCoin] on the Skill</color></mark></b></u> this unit Clashed with
   PL: [WhenUse] W starciu <color=#ff6000><mark color=#ff000040><b><u>za każdą monetę typu: [SuperCoin] moc bazowa +10</color></mark></b></u>
413. [Umiejętność wroga [133903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ExtractCoin]
   znaczenie tagów: [ExtractCoin] = 적출 코인 / Excision Coin
   EN: [ExtractCoin]
   PL: [ExtractCoin]
414. [Umiejętność wroga [133903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 이로운 효과 모두 흡수
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Absorb all positive effects from the target
   PL: [UnBrokenCoinOnSucceedAttack] Wchłania wszystkie korzystne efekty celu
415. [Umiejętność wroga [133903] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark color=#ff000040><b><u>[OffenseBug] 절반 감소</color></mark></b></u> (소수점 버림)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [OnSucceedAttack], [OffenseBug]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: [OnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Halve the [OffenseBug] Stack on target</color></mark></b></u> (rounded down)
   PL: [OnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>[OffenseBug] celu: -50%</color></mark></b></u> (z zaokrągleniem w dół)
416. [Umiejętność wroga [133903] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 부정적인 효과 모두 흡수\n- 해당 효과 발동 후 자신에게 [DefenseBug]이 없으면, 다음 턴에 [ResultReduction] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133903].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [DefenseBug], [ResultReduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseBug] = 방어 해충[바퀴] / Protecting Pest [Roaches]; [ResultReduction] = 위력 감소 / Power Down
   EN: [OnSucceedAttack] Absorb all negative effects from the target\n- After activating the above effect, if this unit does not have [DefenseBug], gain 2 [ResultReduction] next turn
   PL: [OnSucceedAttack] Wchłania wszystkie negatywne efekty celu\n- Jeśli po tym efekcie nie ma na sobie efektu [DefenseBug], zyskuje na następną turę: [ResultReduction] 2
417. [Umiejętność wroga [133904] (ulepszenie 1) — nazwa] 황제의 태형
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Flogging
   PL: Cesarska Chłosta
418. [Umiejętność wroga [133904] (ulepszenie 1) — opis] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[WhenUse] 자신의 [Charge] 횟수 10 증가\n[StartDuel] 자신의 [Charge] 횟수 5 감소\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [OffenseBug], [WhenUse], [Charge], [StartDuel], [DefeatDuel]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [StartDuel] = [합 시작 시] / [Clash Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[WhenUse] Gain +10 [Charge] Count\n[StartDuel] Lose 5 [Charge] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +20% za każdy rodzaj negatywnego efektu celu (maks. 100%)\nObrażenia +10% za każde 2 punkty efektu [OffenseBug] celu\n[WhenUse] Zyskuje: [Charge] (licznik +10)\n[StartDuel] [Charge] na sobie: licznik -5\n[DefeatDuel] Obrażenia -80%, a te obrażenia nie przełamują celu
419. [Umiejętność wroga [133904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Umiejętność wroga [133904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 3 부여, 3 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [133904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność wroga [133904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수를 모두 소모하여 + 피해량 (소모한 [Charge] 횟수 x 20)%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Consume all [Charge] Count on self and deal +([Charge] Count consumed x 20)% damage
   PL: [OnSucceedAttack] Zużywa: [Charge] (cały licznik); za każdy punkt zużytego licznika efektu [Charge] obrażenia +20%
423. [Umiejętność wroga [133905] (ulepszenie 1) — nazwa] 바퀴행진
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133905].levelList[level=1].name
   limit: do 40 znaków
   EN: March of Roaches
   PL: Marsz Karaluchów
424. [Umiejętność wroga [133905] (ulepszenie 1) — opis] 대상의 [OffenseBug] 2당, 피해량 +10%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133905].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OffenseBug]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: Deal +10% damage for every 2 [OffenseBug] on target
   PL: Obrażenia +10% za każde 2 punkty efektu [OffenseBug] celu
425. [Umiejętność wroga [133905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [OffenseBug] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [OffenseBug]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: [OnSucceedAttack] Inflict 2 [OffenseBug]
   PL: [OnSucceedAttack] Nakłada: [OffenseBug] 2
426. [Umiejętność wroga [133905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [OffenseBug] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 425 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [Umiejętność wroga [133905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [OffenseBug] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [OffenseBug]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: [OnSucceedAttack] Inflict 3 [OffenseBug]
   PL: [OnSucceedAttack] Nakłada: [OffenseBug] 3
428. [Umiejętność wroga [133906] (ulepszenie 1) — nazwa] 황제의 울림
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Quaking
   PL: Cesarski Wstrząs
429. [Umiejętność wroga [133906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
430. [Umiejętność wroga [133906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 429 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność wroga [133906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
432. [Umiejętność wroga [133906] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 무작위 [Vibration]으로 [Switch_Vibration]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into a random [Vibration] type
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: losowy [Vibration])
433. [Umiejętność wroga [133906] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133906].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Umiejętność wroga [133907] (ulepszenie 1) — nazwa] 황제의 적출
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Excision
   PL: Cesarskie Wycięcie
435. [Umiejętność wroga [133907] (ulepszenie 1) — opis] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[WhenUse] 합을 진행한 스킬의 <color=#ff6000><mark color=#ff000040><b><u>[SuperCoin] 1개당, 기본 위력 + 20</color></mark></b></u>\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [OffenseBug], [WhenUse], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Base Power +20 for every [SuperCoin] on the Skill</color></mark></b></u> this unit Clashed with\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +20% za każdy rodzaj negatywnego efektu celu (maks. 100%)\nObrażenia +10% za każde 2 punkty efektu [OffenseBug] celu\n[WhenUse] W umiejętności, z którą toczy starcie, <color=#ff6000><mark color=#ff000040><b><u>za każdą monetę typu: [SuperCoin] moc bazowa +20</color></mark></b></u>\n[DefeatDuel] Obrażenia -80%, a te obrażenia nie przełamują celu
436. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 3 부여, 3 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [AttackDown] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AttackDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [AttackDown]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [AttackDown] 5
439. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 3 부여, 3 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Umiejętność wroga [133907] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [DefenseDown] 5 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DefenseDown]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [DefenseDown]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [DefenseDown] 5
442. [Umiejętność wroga [133908] (ulepszenie 1) — nazwa] 황제의 만찬
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Feast
   PL: Cesarska Uczta
443. [Umiejętność wroga [133908] (ulepszenie 1) — opis] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[WhenUse] 합을 진행한 스킬의 <color=#ff6000><mark color=#ff000040><b><u>[SuperCoin] 1개당, 기본 위력 + 20</color></mark></b></u>\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].desc
   (powtórzenie elementu 435 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Umiejętność wroga [133908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Umiejętność wroga [133908] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 보호막 제거
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Remove target's Shield
   PL: [UnBrokenCoinOnSucceedAttack] Usuwa Tarczę celu
446. [Umiejętność wroga [133908] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność wroga [133908] (ulepszenie 1) — moneta 2, efekt 1 — opis] [ExtractCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Umiejętność wroga [133908] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 본체와 부위 최대 체력의 25% 만큼 체력 회복
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133908].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] The Core and the Part both heal 25% of their respective max HP
   PL: [UnBrokenCoinOnSucceedAttack] Odzyskuje HP równe 25% maks. HP Korpusu i części
449. [Umiejętność wroga [133909] (ulepszenie 1) — nazwa] ‘…아들, 심장을 노려야지’
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].name
   limit: do 60 znaków
   EN: 'Son, don't forget to go for the heart.'
   PL: “…Synu, celuj w serce”
450. [Umiejętność wroga [133909] (ulepszenie 1) — opis] [CantChangeTarget]\n[WhenUse] [Breath] 10 얻음, 자신의 [Breath] 횟수 4 증가\n[WinDuel] [Breath] 10 얻음\n[DefeatDuel] 피해량 80% 감소하고, 크리티컬이 발동하지 않음.\n해당 피해로 흐트러짐이 발생하지 않음\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [Breath], [WinDuel], [DefeatDuel], [Vulnerable]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: [CantChangeTarget]\n[WhenUse] Gain 10 [Breath] and +4 [Breath] Count\n[WinDuel] Gain 10 [Breath]\n[DefeatDuel] Deal -80% damage and does not hit Critically\nDamage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 5 [Vulnerable] next turn
   PL: [CantChangeTarget]\n[WhenUse] Zyskuje: [Breath] 10, [Breath] (licznik +4)\n[WinDuel] Zyskuje: [Breath] 10\n[DefeatDuel] Obrażenia -80%, a trafienie krytyczne się nie aktywuje.\nTe obrażenia nie przełamują celu\n[DefeatDuel] Zyskuje na następną turę: [Vulnerable] 5
451. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 5 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 Potency and +2 Count of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: [OnSucceedAttack] Nakłada 1 losowy efekt spośród: [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (moc 5, licznik +2)
453. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 최대 체력 25% 만큼 오만 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal Pride damage equal to 25% of target's max HP
   PL: [CriticalOnSucceedAttack] Zadaje obrażenia od Pychy równe 25% maks. HP celu
454. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 5 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 최대 체력 25% 만큼 오만 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 5 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 최대 체력 25% 만큼 오만 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 5 부여, 2 횟수 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Umiejętność wroga [133909] (ulepszenie 1) — moneta 4, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 최대 체력 25% 만큼 오만 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność wroga [133910] (ulepszenie 1) — nazwa] 황제의 방패
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133910].levelList[level=1].name
   limit: do 40 znaków
   EN: The Emperor's Shield
   PL: Cesarska Tarcza
464. [Umiejętność wroga [133910] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>지정한 대상에게 이번 턴 동안 공격 스킬로 받는 피해 50% 감소</u></b></mark></color>\n[WinDuel] 다음 턴에 [Binding] 3 부여\n[DefeatDuel] 대상의 정신력 15 회복
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133910].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WinDuel], [Binding], [DefeatDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Binding] = 속박 / Bind; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <color=#ff6000><mark=#ff000040><b><u>For this turn, take -50% damage from the targeted unit's Attack Skills</u></b></mark></color>\n[WinDuel] Inflict 3 [Binding] next turn\n[DefeatDuel] Target heals 15 SP
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od umiejętności ataku przez wskazany cel w tej turze -50%</u></b></mark></color>\n[WinDuel] Nakłada na następną turę: [Binding] 3\n[DefeatDuel] Cel odzyskuje 15 pkt Poczytalności
465. [Umiejętność wroga [133910] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133910].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Umiejętność wroga [134502] (ulepszenie 1) — nazwa] 해체
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].name
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność wroga [134502] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
468. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [134502] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność wroga [134503] (ulepszenie 1) — nazwa] 재료획득 - 피로 목욕하는 오브제
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].name
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [134503] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].desc
   (powtórzenie elementu 467 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [ResultReduction] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność wroga [134503] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134503].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [134504] (ulepszenie 1) — nazwa] 티비아의 멜로디 - 해체된 것이 해체되지 않은 것을 해체하는 것
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].name
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność wroga [134504] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] [MineTheRings] 소멸\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [MineTheRings], [EndSkill]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose] …
   EN: [CantChangeTarget]\nDuring the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] [MineTheRings] expires\n[EndSkill] [MineTheRings] expires
   PL: [CantChangeTarget]\nW turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia -60%, a obrażenia tej umiejętności nie przełamują celu\n[DefeatDuel] [MineTheRings] znika\n[EndSkill] [MineTheRings] znika
484. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność wroga [134504] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność wroga [134508] (ulepszenie 1) — nazwa] 폐장 - 설치미술 제 1호 ‘당신들이 흩뿌린 살과 뼈가 객석이 되어’
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134508].levelList[level=1].name
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [134508] (ulepszenie 1) — opis] [CantDuel]\n레벨이 높은 적을 대상으로 우선 지정함\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 대상의 [Laceration] 8당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134508].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Laceration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [CantDuel]\nPrioritizes enemy with the highest level\nThis Skill does not trigger Defense Skills\n[WhenUse] Coin Power +1 for every 8 [Laceration] on target (max 2)
   PL: [CantDuel]\nW pierwszej kolejności obiera za cel wroga o wyższym poziomie\nTa umiejętność nie aktywuje umiejętności obronnych\n[WhenUse] Moc monety +1 za każde 8 punktów efektu [Laceration] celu (maks. 2)
497. [Umiejętność wroga [134508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 현재 체력이 최대 체력의 60% 미만이면, 체력 피해 대신 정신력 피해를 입힘
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Umiejętność wroga [134508] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [OnSucceedAttack], [LivingSpecimenTheRings]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LivingSpecimenTheRings] = 신체관극 / Corpus Theater
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings]</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Przełamuje cel i zmienia go w: [LivingSpecimenTheRings]</u></b></mark></color>
499. [Umiejętność wroga [134605] (ulepszenie 1) — nazwa] 억압당한 육체의 해방
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].name
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Umiejętność wroga [134605] (ulepszenie 1) — opis] [CantChangeTarget]\n이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] [BoneBladeTheRings] 소멸\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [CantChangeTarget], [PlusCoinValueDown], [ResultReduction], [StartBattle], [Protection], [WhenUse], [Laceration], [DefeatDuel], [BoneBladeTheRings], [EndSkill]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DefeatDuel] = [합 패배] / [Clash Lose] …
   EN: [CantChangeTarget]\nDuring the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] [BoneBladeTheRings] expires\n[EndSkill] [BoneBladeTheRings] expires
   PL: [CantChangeTarget]\nW turze z założoną tą umiejętnością <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku</u></b></mark></color> zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1 (1 raz na umiejętność, maks. 3 razy na turę)\nDo użycia tej umiejętności nie ulega przełamaniu\nZa każdy cel zabity tą umiejętnością odzyskuje 15 pkt Poczytalności\n[StartBattle] Zyskuje: [Protection] 4\n[WhenUse] Obrażenia +3% za każde 6 punktów sumy efektu [Laceration] głównego celu i celu pobocznego (maks. 30%)\n[DefeatDuel] Obrażenia -60%, a obrażenia tej umiejętności nie przełamują celu\n[DefeatDuel] [BoneBladeTheRings] znika\n[EndSkill] [BoneBladeTheRings] znika
501. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 정신력 피해 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음 (스킬당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Umiejętność wroga [134605] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [132210] (ulepszenie 1) — nazwa] 극 공간참 - 절연[空間斬 - 絕緣]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].name
   limit: do 70 znaków
   EN: Uttermost Rend Space - String Severance [空間斬 - 絕緣]
   PL: Ostateczne Cięcie Przestrzeni - Zerwanie Więzi
513. [Umiejętność wroga [132210] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[WhenUse] 자신의 정신력이 20 이상이면 망을 3개 생성, 최종 위력 +10\n[EndSkill] 이 스킬에서 망을 생성했으면, 정신력 -20\n[WinDuel] [SlashDamageUp] 2 얻음\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EndSkill], [WinDuel], [SlashDamageUp], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [WinDuel] = [합 승리시] / [Clash Win]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed; this unit cannot be Staggered until this Skill ends\n[WhenUse] At 20+ SP, generate 3 Mang. Final Power +10\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[WinDuel] Gain 2 [SlashDamageUp]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Można z nią podjąć starcie niezależnie od szybkości, a do końca tej umiejętności nie ulega przełamaniu\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 20, tworzy 3 Mang, moc końcowa +10\n[EndSkill] Po stworzeniu Mang tą umiejętnością: Poczytalność -20\n[WinDuel] Zyskuje: [SlashDamageUp] 2\n[DefeatDuel] Końcowe obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
514. [Umiejętność wroga [132210] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Umiejętność wroga [132210] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +100% Damage on Critical Hit
   PL: Obrażenia krytyczne +100%
516. [Umiejętność wroga [132210] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[PhantomIncision]을 모두 소모</u></b></mark></color>하여, 각 피격자의 최대 체력의 (소모값)% 만큼 체력 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [PhantomIncision]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncision] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Consume all [PhantomIncision] on target</u></b></mark></color> and deal ([PhantomIncision] consumed)% HP damage against each target hit, respectively
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Zużywa cały efekt [PhantomIncision]</u></b></mark></color> celu i zadaje każdemu trafionemu obrażenia HP równe (zużyta wartość)% jego maks. HP
517. [Umiejętność wroga [132211] (ulepszenie 1) — nazwa] 확정된 상대
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132211].levelList[level=1].name
   limit: do 40 znaków
   EN: Destinated Opponent
   PL: Przesądzony Przeciwnik
518. [Umiejętność wroga [132211] (ulepszenie 1) — opis] [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree] 중 <color=#ff6000><mark=#ff000040><b><u>대응되는 버프를 보유한 대상만 합 가능</u></b></mark></color>\n이 스킬은 수비 스킬을 발동시키지 않음\n\n[DefeatDuel] [Vulnerable] 1 얻음\n[DefeatDuel] 대상의 [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree] 소멸\n\n[OnDirectAttack] 최종 위력 +10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132211].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree], [DefeatDuel], [Vulnerable], [OnDirectAttack]
   znaczenie tagów: [SojiAbiBuffOne] = 계명(雞鳴) / Dawn's First Crow (雞鳴); [SojiAbiBuffTwo] = 일입(日入) / The Sun's Descent (日入); [SojiAbiBuffThree] = 황혼(黃昏) / Eventide Glow (黃昏); [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile; [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]
   EN: <color=#ff6000><mark=#ff000040><b><u>Only targets with the corresponding buff</u></b></mark></color> among [SojiAbiBuffOne], [SojiAbiBuffTwo], or [SojiAbiBuffThree] can Clash with this Skill\nThis Skill does not trigger the target's Defense Skill\n\n[DefeatDuel] Gain 1 [Vulnerable]\n[DefeatDuel] Remove [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree] from target\n\n[OnDirectAttack] Final Power +10
   PL: Spośród efektów [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree] <color=#ff6000><mark=#ff000040><b><u>starcie mogą podjąć tylko cele z odpowiadającym wzmocnieniem</u></b></mark></color>\nTa umiejętność nie aktywuje umiejętności obronnych\n\n[DefeatDuel] Zyskuje: [Vulnerable] 1\n[DefeatDuel] Znikają efekty celu: [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree]\n\n[OnDirectAttack] Moc końcowa +10
519. [Umiejętność wroga [132212] (ulepszenie 1) — nazwa] 미래를 막지 못했군 - 잔흔참[殘痕斬]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132212].levelList[level=1].name
   limit: do 80 znaków
   EN: You Have Failed to Stop the Future - Scartrail Slash [殘痕斬]
   PL: Nie Powstrzymałeś Przyszłości - Cięcie Blizny
520. [Umiejętność wroga [132212] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[StartBattle] 이번 턴에 수비 스킬을 장착한 적 1명당 [AttackDmgDown] 1 얻음 (최대 5)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132212].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackDmgDown], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackDmgDown] = 피해량 감소 / Damage Down; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[StartBattle] Gain 1 [AttackDmgDown] for every enemy that has equipped Defense Skill this turn (max 5)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Można z nią podjąć starcie niezależnie od szybkości, a do końca tej umiejętności nie ulega przełamaniu\n[StartBattle] Za każdego wroga z założoną w tej turze umiejętnością obronną zyskuje: [AttackDmgDown] 1 (maks. 5)\n[DefeatDuel] Końcowe obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
521. [Umiejętność wroga [132212] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree]이 있으면,</u></b></mark></color> (이 코인 최종 위력) x 5의 오만 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132212].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack], [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SojiAbiBuffOne] = 계명(雞鳴) / Dawn's First Crow (雞鳴); [SojiAbiBuffTwo] = 일입(日入) / The Sun's Descent (日入); [SojiAbiBuffThree] = 황혼(黃昏) / Eventide Glow (黃昏)
   EN: [OnSucceedAttack] If target has <color=#ff6000><mark=#ff000040><b><u>[SojiAbiBuffOne], [SojiAbiBuffTwo], or [SojiAbiBuffThree],</u></b></mark></color> deal (this Coin's Final Power x 5) Pride damage to target
   PL: [OnSucceedAttack] Jeśli cel ma <color=#ff6000><mark=#ff000040><b><u>efekt [SojiAbiBuffOne], [SojiAbiBuffTwo], [SojiAbiBuffThree],</u></b></mark></color> zadaje obrażenia od Pychy równe (moc końcowa tej monety) x 5
522. [Umiejętność wroga [132213] (ulepszenie 1) — nazwa] 이연 - 잔[二連 - 殘]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132213].levelList[level=1].name
   limit: do 50 znaków
   EN: Twinslash - Echoshear [二連 - 殘]
   PL: Podwójne Cięcie - Echo
523. [Umiejętność wroga [132213] (ulepszenie 1) — opis] [DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132213].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Końcowe obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
524. [Umiejętność wroga [132213] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132213].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Umiejętność wroga [132213] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttackHead] 이 코인 재사용 (스킬 당 1회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132213].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttackHead]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]
   EN: [CriticalOnSucceedAttackHead] Reuse this Coin (once per Skill)
   PL: [CriticalOnSucceedAttackHead] Ponowne użycie tej monety (1 raz na umiejętność)
526. [Umiejętność wroga [132214] (ulepszenie 1) — nazwa] 필연쇄[必然殺]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132214].levelList[level=1].name
   limit: do 40 znaków
   EN: Inevitable Termination [必然殺]
   PL: Nieuniknione Zakończenie
527. [Umiejętność wroga [132214] (ulepszenie 1) — opis] [EndSkill] 대상이 사망했거나 흐트러지면 이 스킬 재사용 (턴 당 3회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132214].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Reuse this Skill if target is defeated or Staggered (3 times per turn)
   PL: [EndSkill] Jeśli cel zginął lub uległ przełamaniu, ponowne użycie tej umiejętności (3 razy na turę)
528. [Umiejętność wroga [132215] (ulepszenie 1) — nazwa] 132215
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132215].levelList[level=1].name
   limit: do 40 znaków
   EN: 132215
   PL: 132215
529. [Umiejętność wroga [132215] (ulepszenie 1) — opis] 사용하지 않는 스킬
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132215].levelList[level=1].desc
   limit: do 120 znaków
   EN: UNUSED SKILL
   PL: Nieużywana umiejętność
530. [Umiejętność wroga [133701] (ulepszenie 1) — nazwa] 이 손으로 대신…
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133701].levelList[level=1].name
   limit: do 50 znaków
   EN: Let These Hands be the Proxy...
   PL: Te ręce w zastępstwie…
531. [Umiejętność wroga [133701] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133701].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] Gain +2 [Breath] Count\n[EndSkill] Lose 3 SP
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[EndSkill] Poczytalność -3
532. [Umiejętność wroga [133701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
533. [Umiejętność wroga [133701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
534. [Umiejętność wroga [133702] (ulepszenie 1) — nazwa] 파헤치고, 파헤치겠어요
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].name
   limit: do 40 znaków
   EN: Disembowel, Eviscerate...
   PL: Rozpruję, wypatroszę…
535. [Umiejętność wroga [133702] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [Sinking], [StartBattle], [PressureOfPrescript], [IndexPrescriptTargetToPersonality], [SuperCoin], [DefeatDuel], [WhenUse], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [PressureOfPrescript] = 압박감 / Onus; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]; [WhenUse] = [사용시] / [On Use] …
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]\n[EndSkill] Lose 3 SP
   PL: Moc końcowa +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> ostatnia moneta zmienia się w: [SuperCoin]\n[DefeatDuel] Obrażenia -50%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[WhenUse] Zyskuje: [Breath] 2\n[EndSkill] Poczytalność -3
536. [Umiejętność wroga [133702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
537. [Umiejętność wroga [133702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Umiejętność wroga [133702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
539. [Umiejętność wroga [133703] (ulepszenie 1) — nazwa] 대행: 새기기
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133703].levelList[level=1].name
   limit: do 40 znaków
   EN: Procuration: Engrave
   PL: Pełnomocnictwo: Wyryj
540. [Umiejętność wroga [133703] (ulepszenie 1) — opis] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +50%</u></b></mark></color>\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 6 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133703].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [Sinking], [StartBattle], [PressureOfPrescript], [IndexPrescriptTargetToPersonality], [SuperCoin], [WhenUse], [DefeatDuel], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [PressureOfPrescript] = 압박감 / Onus; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose] …
   EN: Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +50% damage</u></b></mark></color>\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 6 SP
   PL: Moc monety +1 za każde 6 punktów sumy efektu [Breath] na sobie i [Sinking] celu (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>Jeśli jest efekt [PressureOfPrescript] lub [IndexPrescriptTargetToPersonality],</u></b></mark></color> wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli cel to [IndexPrescriptTargetToPersonality]: obrażenia +50%</u></b></mark></color>\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +3)\n[DefeatDuel] Obrażenia -80%, przy trafieniu nie przełamuje celu i nie wywołuje efektu [Sinking]\n[EndSkill] Poczytalność -6
541. [Umiejętność wroga [133703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 3
542. [Umiejętność wroga [133703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +3)
543. [Umiejętność wroga [133704] (ulepszenie 1) — nazwa] 대행: 말살
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].name
   limit: do 40 znaków
   EN: Procuration: Annihilate
   PL: Pełnomocnictwo: Zgładź
544. [Umiejętność wroga [133704] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +100%</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 15 감소\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [IndexPrescriptTargetToPersonality], [DefeatDuel], [ResultReduction], [Paralysis], [Sinking], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [DefeatDuel] = [합 패배] / [Clash Lose]; [ResultReduction] = 위력 감소 / Power Down; [Paralysis] = 마비 / Paralyze; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +100% damage</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 15 SP\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>Można z nią podjąć starcie niezależnie od szybkości</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli cel to [IndexPrescriptTargetToPersonality]: obrażenia +100%</u></b></mark></color>\n[DefeatDuel] Zyskuje: [ResultReduction] 3, [Paralysis] 4\n[DefeatDuel] Obrażenia -90%, trafienia nie przełamują i nie wywołują [Sinking]\n[EndSkill] Poczytalność -15\n[EndSkill] Zużywa cały efekt [PressureOfPrescript]
545. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 1
547. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Umiejętność wroga [133704] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Umiejętność wroga [133705] (ulepszenie 1) — nazwa] 대행: 말살 - 본망[本望]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].name
   limit: do 80 znaków
   EN: Procuration: Annihilation - Mang of Immanent Yearning [本望]
   PL: Pełnomocnictwo: Zgładź - Najgłębsze Pragnienie
554. [Umiejętność wroga [133705] (ulepszenie 1) — opis] [WhenUse] <color=#ff6000><mark=#ff000040><b><u>정신력이 0 이상이면, 망 1개 생성</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +20%, 최종 위력과 코인 위력 각각 +2</u></b></mark></color>\n[EndSkill] 정신력 15 감소\n[EndSkill] 망을 생성했으면, 정신력 20 소모\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [EndSkill], [PressureOfPrescript]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]; [PressureOfPrescript] = 압박감 / Onus
   EN: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>At 0+ SP, generate 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Deal +20% damage, Final Power +2, Coin Power +2</u></b></mark></color>\n[EndSkill] Lose 15 SP\n[EndSkill] If this Skill generated 1 Mang, lose 20 SP\n[EndSkill] Consume all [PressureOfPrescript]
   PL: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia +20%, moc końcowa i moc monety +2</u></b></mark></color>\n[EndSkill] Poczytalność -15\n[EndSkill] Po stworzeniu Mang: zużywa 20 pkt Poczytalności\n[EndSkill] Zużywa cały efekt [PressureOfPrescript]
555. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
557. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Umiejętność wroga [133705] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133705].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [133706] (ulepszenie 1) — nazwa] 모든 것을 듣고, 모든 것을 바라고, 모든 것을 이 손으로…
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].name
   limit: do 70 znaków
   EN: Hear all. Hope all. With these Hands, all will...
   PL: Wszystko słyszeć, wszystkiego pragnąć, wszystko tymi rękami…
566. [Umiejętność wroga [133706] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>료슈를 지정하며 대상 변경 불가</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>망 1개 생성</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +20%, 최종 위력과 코인 위력 각각 +2</u></b></mark></color>\n[EndSkill] 정신력 15 감소\n[EndSkill] 망을 생성했으면, 정신력 20 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WhenUse], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <color=#ff6000><mark=#ff000040><b><u>Targets Ryōshū and cannot change target</u></b></mark></color>\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>Generate 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Deal +20% damage, Final Power +2, Coin Power +2</u></b></mark></color>\n[EndSkill] Lose 15 SP\n[EndSkill] If this Skill generated 1 Mang, lose 20 SP
   PL: <color=#ff6000><mark=#ff000040><b><u>Wskazuje Ryōshū i nie można zmienić celu</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Tworzy 1 Mang</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia +20%, moc końcowa i moc monety +2</u></b></mark></color>\n[EndSkill] Poczytalność -15\n[EndSkill] Po stworzeniu Mang: zużywa 20 pkt Poczytalności
567. [Umiejętność wroga [133706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [Umiejętność wroga [133706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Umiejętność wroga [133706] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [Umiejętność wroga [133706] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Umiejętność wroga [133706] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133706].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Umiejętność wroga [133801] (ulepszenie 1) — nazwa] 수[守]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133801].levelList[level=1].name
   limit: do 40 znaków
   EN: Defend [守]
   PL: Obrona
573. [Umiejętność wroga [133801] (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 자신의 [Breath] 횟수 4 증가\n- 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 있으면 이 효과로 얻는 [Breath] 횟수 2 감소\n\n[WinDuel] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133801].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [Breath], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[StartBattle] Gain +4 [Breath] Count\n- If the Skill Slot using this Skill is a main target of an Attack Skill, gain 2 fewer [Breath] Count from this effect\n\n[WinDuel] Gain +1 [Breath] Count
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [Breath] (licznik +4)\n- Jeśli slot z tą umiejętnością jest głównym celem umiejętności ataku, zyskiwany tym efektem licznik [Breath] -2\n\n[WinDuel] Zyskuje: [Breath] (licznik +1)
574. [Umiejętność wroga [133801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Umiejętność wroga [133802] (ulepszenie 1) — nazwa] 반[反]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133802].levelList[level=1].name
   limit: do 40 znaków
   EN: Reflect [反]
   PL: Odbicie
576. [Umiejętność wroga [133802] (ulepszenie 1) — opis] [DuelCounter]\n[DefeatDuel] 자신의 [Breath] 횟수 1 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [DefeatDuel], [Breath]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Breath] = 호흡 / Poise
   EN: [DuelCounter]\n[DefeatDuel] Lose 1 [Breath] Count
   PL: [DuelCounter]\n[DefeatDuel] [Breath] na sobie: licznik -1
577. [Umiejętność wroga [133802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +2)
578. [Umiejętność wroga [133803] (ulepszenie 1) — nazwa] 무명섬[無名閃]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133803].levelList[level=1].name
   limit: do 40 znaków
   EN: Unnamed Cut [無名閃]
   PL: Bezimienne Cięcie
579. [Umiejętność wroga [133803] (ulepszenie 1) — moneta 1, efekt 1 — opis] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +50% Damage on Critical Hit
   PL: Obrażenia krytyczne +50%
580. [Umiejętność wroga [133804] (ulepszenie 1) — nazwa] 연쇄참[連鎖斬]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133804].levelList[level=1].name
   limit: do 40 znaków
   EN: Chainslash [連鎖斬]
   PL: Łańcuchowe Cięcie
581. [Umiejętność wroga [133804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [OnSucceedAttack] Inflict 1 [SlashTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashTakeDamageUp] 1
582. [Umiejętność wroga [133805] (ulepszenie 1) — nazwa] 이격[二擊]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133805].levelList[level=1].name
   limit: do 40 znaków
   EN: Twinstrike [二擊]
   PL: Dwa Ciosy
583. [Umiejętność wroga [133805] (ulepszenie 1) — opis] [WinDuel] [DicipleLittleFinger] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133805].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [DicipleLittleFinger]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: [WinDuel] Gain 1 [DicipleLittleFinger]
   PL: [WinDuel] Zyskuje: [DicipleLittleFinger] 1
584. [Umiejętność wroga [133805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
585. [Umiejętność wroga [133805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
586. [Umiejętność wroga [133806] (ulepszenie 1) — nazwa] 삼격[三擊]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133806].levelList[level=1].name
   limit: do 40 znaków
   EN: Triplestrike [三擊]
   PL: Trzy Ciosy
587. [Umiejętność wroga [133806] (ulepszenie 1) — opis] [WinDuel] [DicipleLittleFinger] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133806].levelList[level=1].desc
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Umiejętność wroga [133806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [133806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
590. [Umiejętność wroga [133806] (ulepszenie 1) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% Damage on Critical Hit
   PL: Obrażenia krytyczne +30%
591. [Umiejętność wroga [133807] (ulepszenie 1) — nazwa] 낙성일살[落星一殺]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].name
   limit: do 40 znaków
   EN: Fallstar Slayer [落星一殺]
   PL: Cios Spadającej Gwiazdy
592. [Umiejętność wroga [133807] (ulepszenie 1) — opis] 속도에 관계없이 이 스킬과 합을 할 수 있음\n자신의 [DicipleLittleFinger] 1 당 피해량 +1%\n[WhenUse] 자신의 [DicipleLittleFinger] 10 당 코인 위력 +1\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [DicipleLittleFinger], [WhenUse], [DefeatDuel]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade; [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Can Clash with this Skill regardless of Speed\nDeal +1% damage for every [DicipleLittleFinger] on self\n[WhenUse] Coin Power +1 for every 10 [DicipleLittleFinger] on self\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Można wejść w starcie z tą umiejętnością bez względu na szybkość\nObrażenia +1% za każdy punkt efektu [DicipleLittleFinger] na sobie\n[WhenUse] Za każde 10 pkt efektu [DicipleLittleFinger] na sobie: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
593. [Umiejętność wroga [133807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [133807] (ulepszenie 1) — moneta 1, efekt 2 — opis] 크리티컬 피해량 +50%
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [133807] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량만큼 참격 피해
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]
   EN: [UnBrokenCoinOnSucceedAttack] Deal Slash damage equal to this Coin's final damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Cięcia równe obrażeniom końcowym tej monety
596. [Umiejętność wroga [133808] (ulepszenie 1) — nazwa] 공간참 - 청[空間斬 - 靑]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].name
   limit: do 50 znaków
   EN: Rend Space - Azureslash [空間斬 - 靑]
   PL: Cięcie Przestrzeni - Lazur
597. [Umiejętność wroga [133808] (ulepszenie 1) — opis] 자신의 [DicipleLittleFinger] 1 당 피해량 +1%\n[WhenUse] 자신의 [DicipleLittleFinger] 10 당 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [DicipleLittleFinger], [WhenUse]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade; [WhenUse] = [사용시] / [On Use]
   EN: Deal +1% damage for every [DicipleLittleFinger] on self\n[WhenUse] Coin Power +1 for every 10 [DicipleLittleFinger] on self
   PL: Obrażenia +1% za każdy punkt efektu [DicipleLittleFinger] na sobie\n[WhenUse] Za każde 10 pkt efektu [DicipleLittleFinger] na sobie: moc monety +1
598. [Umiejętność wroga [133808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Umiejętność wroga [133808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [133808] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [133808] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [133808] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133808].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [134701] (ulepszenie 1) — nazwa] 무게를 실어 내려쳐, 몸을 무너뜨리고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134701].levelList[level=1].name
   limit: do 60 znaków
   EN: Slam Down with Weight, Topple the Body
   PL: Uderz z całym ciężarem, obal ciało
604. [Umiejętność wroga [134701] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +20%\n- 타격 무기가 아닐 경우, 피해량 -10%\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134701].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +20% damage\n- Non-Blunt weapons deal -10% damage\n[WhenUse] Gain +1 [Breath] Count
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +20%\n- Broń innego typu niż Uderzenie: obrażenia -10%\n[WhenUse] Zyskuje: [Breath] (licznik +1)
605. [Umiejętność wroga [134701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Umiejętność wroga [134702] (ulepszenie 1) — nazwa] 끝을 세워, 심지까지 밀어 넣고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134702].levelList[level=1].name
   limit: do 60 znaków
   EN: Lay Vertical The End, Insert Up to the Wick
   PL: Postaw ostrze pionowo, wbij po sam knot
607. [Umiejętność wroga [134702] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +20%\n- 관통 무기가 아닐 경우, 피해량 -10%\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134702].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +20% damage\n- Non-Pierce weapons deal -10% damage\n[WhenUse] Gain +1 [Breath] Count
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +20%\n- Broń innego typu niż Przebicie: obrażenia -10%\n[WhenUse] Zyskuje: [Breath] (licznik +1)
608. [Umiejętność wroga [134702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [134702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Umiejętność wroga [134703] (ulepszenie 1) — nazwa] 날을 눕혀, 숨결이 갈라지듯 잘라내고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134703].levelList[level=1].name
   limit: do 80 znaków
   EN: Lay the Blade on its Side, Slice Like a Severed Breath
   PL: Połóż ostrze płasko, tnij jak urwany oddech
611. [Umiejętność wroga [134703] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +20%\n- 참격 무기가 아닐 경우, 피해량 -10%\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134703].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +20% damage\n- Non-Slash weapons deal -10% damage\n[WhenUse] Gain +1 [Breath] Count
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +20%\n- Broń innego typu niż Cięcie: obrażenia -10%\n[WhenUse] Zyskuje: [Breath] (licznik +1)
612. [Umiejętność wroga [134703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Umiejętność wroga [134703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Umiejętność wroga [134704] (ulepszenie 1) — nazwa] 휘둘러 떨어뜨려, 땅과 하나로 만들며
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].name
   limit: do 60 znaków
   EN: Swing to Fell, Have it Meet the Ground
   PL: Zamachnij się i powal, zrównaj z ziemią
615. [Umiejętność wroga [134704] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +30%\n- 타격 무기가 아닐 경우, 피해량 -15%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 마지막 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 10만큼 흐트러짐 회복\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +30% damage\n- Non-Blunt weapons deal -15% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the final Coin to [SuperCoin]\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, lower user's Stagger Threshold by 10\n[WhenUse] Gain 2 [Breath]
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +30%\n- Broń innego typu niż Uderzenie: obrażenia -15%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: ostatnia moneta zmienia się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością obniża własny próg przełamania o 10\n[WhenUse] Zyskuje: [Breath] 2
616. [Umiejętność wroga [134704] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
617. [Umiejętność wroga [134704] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Umiejętność wroga [134704] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +1)
619. [Umiejętność wroga [134705] (ulepszenie 1) — nazwa] 점 하나를 겨눠, 안쪽에서 울리며
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].name
   limit: do 60 znaków
   EN: Aim Toward a Point, Let it Echo Within
   PL: Wyceluj w jeden punkt, niech zadudni w środku
620. [Umiejętność wroga [134705] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +30%\n- 관통 무기가 아닐 경우, 피해량 -15%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 마지막 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 다음 턴에 [ResultReduction] 1 부여\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [ResultReduction], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [ResultReduction] = 위력 감소 / Power Down; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +30% damage\n- Non-Pierce weapons deal -15% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the final Coin to [SuperCoin]\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, inflict 1 [ResultReduction] next turn\n[WhenUse] Gain 2 [Breath]
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +30%\n- Broń innego typu niż Przebicie: obrażenia -15%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: ostatnia moneta zmienia się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością nakłada na następną turę: [ResultReduction] 1\n[WhenUse] Zyskuje: [Breath] 2
621. [Umiejętność wroga [134705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
622. [Umiejętność wroga [134705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
623. [Umiejętność wroga [134705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Umiejętność wroga [134705] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Umiejętność wroga [134706] (ulepszenie 1) — nazwa] 결을 낮게 깔아, 남은 것을 벗겨내고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].name
   limit: do 60 znaków
   EN: Carve at a Low Slant, Peel What Remains
   PL: Tnij nisko wzdłuż słojów, zedrzyj resztę
626. [Umiejętność wroga [134706] (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +30%\n- 참격 무기가 아닐 경우, 피해량 -15%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 마지막 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 다음 턴에 [ResultEnhancement] 1 얻음\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [ResultEnhancement], [WhenUse], [Breath]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [ResultEnhancement] = 위력 증가 / Power Up; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +30% damage\n- Non-Slash weapons deal -15% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the final Coin to [SuperCoin]\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, gain 1 [ResultEnhancement] next turn\n[WhenUse] Gain 2 [Breath]
   PL: Moc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 2)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +30%\n- Broń innego typu niż Cięcie: obrażenia -15%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: ostatnia moneta zmienia się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością zyskuje na następną turę: [ResultEnhancement] 1\n[WhenUse] Zyskuje: [Breath] 2
627. [Umiejętność wroga [134706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Umiejętność wroga [134706] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Umiejętność wroga [134706] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Umiejętność wroga [134706] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134706].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Umiejętność wroga [134707] (ulepszenie 1) — nazwa] 소리를 부수고, 생각을 납작하게 짓이겨라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].name
   limit: do 60 znaków
   EN: Destroy the Sound, Crush Flat the Thought
   PL: Roztrzaskaj dźwięk, zgnieć myśl na płasko
632. [Umiejętność wroga [134707] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +50%\n- 타격 무기가 아닐 경우, 피해량 -25%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 3,4번째 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 15만큼 흐트러짐 피해\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Can Clash with this Skill regardless of Speed\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +50% damage\n- Non-Blunt weapons deal -25% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the 3rd and 4th Coins to [SuperCoin]s\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, raise target's Stagger Threshold by 15\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: Można z nią podjąć starcie niezależnie od szybkości\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +50%\n- Broń innego typu niż Uderzenie: obrażenia -25%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: 3. i 4. moneta zmieniają się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością zadaje 15 pkt obrażeń przełamania\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)
633. [Umiejętność wroga [134707] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 2
634. [Umiejętność wroga [134707] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Umiejętność wroga [134707] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 2 [Breath]
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 2
636. [Umiejętność wroga [134707] (ulepszenie 1) — moneta 4, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain +2 [Breath] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] (licznik +2)
637. [Umiejętność wroga [134708] (ulepszenie 1) — nazwa] 고요의 중심을 찌르고, 기억을 꿰뚫어라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].name
   limit: do 70 znaków
   EN: Stab the Silence's Heart, Penetrate the Memory
   PL: Pchnij w serce ciszy, przeszyj wspomnienie
638. [Umiejętność wroga [134708] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +50%\n- 관통 무기가 아닐 경우, 피해량 -25%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 3,4번째 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 다음 턴에 [AttackDmgUp] 1 얻음\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [AttackDmgUp], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [AttackDmgUp] = 피해량 증가 / Damage Up; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Can Clash with this Skill regardless of Speed\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +50% damage\n- Non-Pierce weapons deal -25% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the 3rd and 4th Coins to [SuperCoin]s\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, gain 1 [AttackDmgUp] next turn\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: Można z nią podjąć starcie niezależnie od szybkości\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +50%\n- Broń innego typu niż Przebicie: obrażenia -25%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: 3. i 4. moneta zmieniają się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością zyskuje na następną turę: [AttackDmgUp] 1\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)
639. [Umiejętność wroga [134708] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [134708] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [134708] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [134708] (ulepszenie 1) — moneta 4, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134708].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Umiejętność wroga [134709] (ulepszenie 1) — nazwa] 날카롭게 벼린 비밀로, 형태를 베어내라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].name
   limit: do 50 znaków
   EN: With Tempered Secret, Cut the Form
   PL: Wytnij Kształt Ostro Wykutym Sekretem
644. [Umiejętność wroga [134709] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +50%\n- 참격 무기가 아닐 경우, 피해량 -25%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 마지막 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 최종 위력 +2\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [UnlockBuff_Rien2], [SuperCoin], [UnlockBuff_Rien3], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Can Clash with this Skill regardless of Speed\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +50% damage\n- Non-Slash weapons deal -25% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the final Coin to [SuperCoin]\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, Final Power +2\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: Można z nią podjąć starcie niezależnie od szybkości\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +50%\n- Broń innego typu niż Cięcie: obrażenia -25%\n[StartBattle] Poniższe efekty się kumulują\n- Jeśli ma efekt [UnlockBuff_Rien2]: ostatnia moneta zmienia się w: [SuperCoin]\n- Jeśli ma efekt [UnlockBuff_Rien3]: po wygranym starciu tą umiejętnością moc końcowa +2\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)
645. [Umiejętność wroga [134709] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Umiejętność wroga [134709] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [134709] (ulepszenie 1) — moneta 3, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Umiejętność wroga [134709] (ulepszenie 1) — moneta 4, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134709].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Umiejętność wroga [134710] (ulepszenie 1) — nazwa] 부족한 것을 세 번 채워넣는다
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134710].levelList[level=1].name
   limit: do 50 znaków
   EN: Fill Three Times What is Wanting
   PL: Trzykroć Uzupełnić Braki
650. [Umiejętność wroga [134710] (ulepszenie 1) — opis] [DuelCounter]\n\n[BeforeUse] 공격 스킬 9종 중 무작위 스킬로 발동됨\n- 사용되지 않은 스킬이 있으면, 해당 스킬 우선으로 발동
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134710].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [BeforeUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [BeforeUse] = [사용전] / [Before Use]
   EN: [DuelCounter]\n\n[BeforeUse] Activates as one of the 9 Attack Skills, randomly selected\n- Prioritizes Skills that haven't been used yet
   PL: [DuelCounter]\n\n[BeforeUse] Aktywuje się jako losowa spośród 9 umiejętności ataku\n- Jeśli są jeszcze nieużyte, w pierwszej kolejności aktywuje jedną z nich
651. [Umiejętność wroga [134710] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134710].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Umiejętność wroga [134710] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134710].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Umiejętność wroga [134711] (ulepszenie 1) — nazwa] Furioso-Replica
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].name
   limit: do 40 znaków
   EN: Furioso-Replica
   PL: Furioso-Replica
654. [Umiejętność wroga [134711] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 합 위력 +5 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien] 10당 1씩 감소, 최소 0</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 1개 생성\n- 피해량이 40%만큼 증가하고 최종 위력 +4\n[WinDuel] \n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 3, [Binding] 1, [Vulnerable] 1 부여\n[DefeatDuel] \n- [AttackDmgDown] 4, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 20만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [AttackDmgDown], [Paralysis], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien] = 카르마 / Karmic Consequence; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Clash Power +5 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 10 [KarmaOfIndexRien] on self, down to 0</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 1 Mang\n- Deal +40% damage; Final Power +4\n\n[WinDuel]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Attack End: Inflict 3 [Laceration], 1 [Binding], and 1 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 4 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n[WhenUse]\n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n- Siła starcia +5 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 10 pkt efektu [KarmaOfIndexRien] na sobie, min. 0</u></b></mark></color>)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 1 Mang\n- Obrażenia +40%, moc końcowa +4\n[WinDuel] \n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 3, [Binding] 1, [Vulnerable] 1\n[DefeatDuel] \n- Zyskuje: [AttackDmgDown] 4, [Paralysis] 9\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -20\n[EndSkill] Kończy tę turę
655. [Umiejętność wroga [134711] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [134711] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [Umiejętność wroga [134711] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Reuse this Coin (7 times max)</u></b></mark></color>
   PL: [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Ponowne użycie tej monety (maks. 7 razy)</u></b></mark></color>
658. [Umiejętność wroga [134711] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Umiejętność wroga [134801] (ulepszenie 1) — nazwa] 무게를 실어 내려쳐, 몸을 무너뜨리고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134801].levelList[level=1].name
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Umiejętność wroga [134801] (ulepszenie 1) — opis] 타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +30%\n- 타격 무기가 아닐 경우, 피해량 -15%\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134801].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [WhenUse], [Breath]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Blunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +30% damage\n- Non-Blunt weapons deal -15% damage\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count
   PL: Broń typu Uderzenie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +30%\n- Broń innego typu niż Uderzenie: obrażenia -15%\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +1)
661. [Umiejętność wroga [134801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Umiejętność wroga [134801] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134801].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [134802] (ulepszenie 1) — nazwa] 끝을 세워, 심지까지 밀어 넣고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].name
   (powtórzenie elementu 606 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Umiejętność wroga [134802] (ulepszenie 1) — opis] 관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +30%\n- 관통 무기가 아닐 경우, 피해량 -15%\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [WhenUse], [Breath]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Pierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +30% damage\n- Non-Pierce weapons deal -15% damage\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count
   PL: Broń typu Przebicie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +30%\n- Broń innego typu niż Przebicie: obrażenia -15%\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +1)
665. [Umiejętność wroga [134802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Umiejętność wroga [134802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Umiejętność wroga [134802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Umiejętność wroga [134802] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Umiejętność wroga [134803] (ulepszenie 1) — nazwa] 날을 눕혀, 숨결이 갈라지듯 잘라내고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].name
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [Umiejętność wroga [134803] (ulepszenie 1) — opis] 참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +30%\n- 참격 무기가 아닐 경우, 피해량 -15%\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [WhenUse], [Breath]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: Slash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +30% damage\n- Non-Slash weapons deal -15% damage\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count
   PL: Broń typu Cięcie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +30%\n- Broń innego typu niż Cięcie: obrażenia -15%\n[WhenUse] Zyskuje: [Breath] 1, [Breath] (licznik +1)
671. [Umiejętność wroga [134803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Umiejętność wroga [134803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Umiejętność wroga [134803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Umiejętność wroga [134803] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134803].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Umiejętność wroga [134804] (ulepszenie 1) — nazwa] 휘둘러 떨어뜨려, 땅과 하나로 만들며
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].name
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [134804] (ulepszenie 1) — opis] 타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +40%\n- 타격 무기가 아닐 경우, 피해량 -20%\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 1 증가\n[WinDuel] 15만큼 흐트러짐 회복\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Blunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +40% damage\n- Non-Blunt weapons deal -20% damage\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[WinDuel] Lower user's Stagger Threshold by 15\n- At 75+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Broń typu Uderzenie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +40%\n- Broń innego typu niż Uderzenie: obrażenia -20%\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +1)\n[WinDuel] Obniża własny próg przełamania o 15\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75
677. [Umiejętność wroga [134804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
678. [Umiejętność wroga [134804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Umiejętność wroga [134804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [134804] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Umiejętność wroga [134805] (ulepszenie 1) — nazwa] 점 하나를 겨눠, 안쪽에서 울리며
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].name
   (powtórzenie elementu 619 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Umiejętność wroga [134805] (ulepszenie 1) — opis] 관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +40%\n- 관통 무기가 아닐 경우, 피해량 -20%\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 1 증가\n[WinDuel] 다음 턴에 [ResultReduction] 2 부여\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel], [ResultReduction]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [ResultReduction] = 위력 감소 / Power Down
   EN: Pierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +40% damage\n- Non-Pierce weapons deal -20% damage\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[WinDuel] Inflict 2 [ResultReduction] next turn\n- At 75+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Broń typu Przebicie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +40%\n- Broń innego typu niż Przebicie: obrażenia -20%\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +1)\n[WinDuel] Nakłada na następną turę: [ResultReduction] 2\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75
683. [Umiejętność wroga [134805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [134805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 622 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Umiejętność wroga [134805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Umiejętność wroga [134805] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Umiejętność wroga [134805] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134805].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Umiejętność wroga [134806] (ulepszenie 1) — nazwa] 결을 낮게 깔아, 남은 것을 벗겨내고
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Umiejętność wroga [134806] (ulepszenie 1) — opis] 참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n[UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 3)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +40%\n- 참격 무기가 아닐 경우, 피해량 -20%  \n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 1 증가\n[WinDuel] 다음 턴에 [ResultEnhancement] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexRien_2Phase], [UnlockBuff_Base], [WhenUse], [Breath], [WinDuel], [ResultEnhancement]
   znaczenie tagów: [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [UnlockBuff_Base] = 해금 / Unlock; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Slash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nFinal Power +1 for every [UnlockBuff_Base] stage (max 3)\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +40% damage\n- Non-Pierce weapons deal -20% damage\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[WinDuel] Gain 2 [ResultEnhancement] next turn\n- At 75+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Broń typu Cięcie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nMoc końcowa +1 za każdy etap efektu [UnlockBuff_Base] (maks. 3)\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +40%\n- Broń innego typu niż Cięcie: obrażenia -20%\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +1)\n[WinDuel] Zyskuje na następną turę: [ResultEnhancement] 2\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75
690. [Umiejętność wroga [134806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Umiejętność wroga [134806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Umiejętność wroga [134806] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [Umiejętność wroga [134806] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [Umiejętność wroga [134806] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134806].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Umiejętność wroga [134807] (ulepszenie 1) — nazwa] 소리를 부수고, 생각을 납작하게 짓이겨라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].name
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Umiejętność wroga [134807] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 타격 스킬 또는 료슈가 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 타격 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +60%\n- 타격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 25만큼 흐트러짐 피해\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].desc
   limit: do 1130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Blunt Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Blunt Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nBlunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +60% damage\n- Non-Blunt weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Raise target's Stagger Threshold by 25\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Uderzenie ani Ryōshū</u></b></mark></color>: moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Uderzenie lub z Ryōshū: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Uderzenie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Uderzenie: obrażenia +60%\n- Broń innego typu niż Uderzenie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Zadaje 25 pkt obrażeń przełamania\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
697. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p3] Umiejętności wrogów / Anomalii — Skills_Abnormality-a1c9p3 (część 2/2)
- grupa rozdziału/trybu: `a1c9p3` · plik: `Skills_Abnormality-a1c9p3.json`

701. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [Umiejętność wroga [134807] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Umiejętność wroga [134808] (ulepszenie 1) — nazwa] 고요의 중심을 찌르고, 기억을 꿰뚫어라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].name
   limit: do 70 znaków
   EN: Stab the Heart of Silence, Penetrate the Memory
   PL: Pchnij w serce ciszy, przeszyj wspomnienie
704. [Umiejętność wroga [134808] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 관통 스킬 또는 료슈가 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 관통 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +60%\n- 관통 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 다음 턴에 [AttackDmgUp] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].desc
   limit: do 1130 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel], [AttackDmgUp]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Pierce Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Pierce Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nPierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +60% damage\n- Non-Pierce weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Gain 2 [AttackDmgUp] next turn\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Przebicie ani Ryōshū</u></b></mark></color>: moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Przebicie lub z Ryōshū: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Przebicie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Przebicie: obrażenia +60%\n- Broń innego typu niż Przebicie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Zyskuje na następną turę: [AttackDmgUp] 2\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
705. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain 3 [Breath]
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] 3
707. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Umiejętność wroga [134808] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Umiejętność wroga [134809] (ulepszenie 1) — nazwa] 날카롭게 벼린 비밀로, 형태를 베어내라
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].name
   limit: do 50 znaków
   EN: With Tempered Secret, Sever the Form
   PL: Wytnij Kształt Ostro Wykutym Sekretem
712. [Umiejętność wroga [134809] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 참격 스킬 또는 료슈가 아니면,</u></b></mark></color> 코인 위력 +2, 피해량 +50%\n- 참격 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +60%\n- 참격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 최종 위력 +3\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].desc
   limit: do 1100 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [BlackNightmare], [SuperCoin], [Sinking], [KarmaOfIndexRien_2Phase], [WhenUse], [Breath], [WinDuel]
   znaczenie tagów: [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Slash Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Slash Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nSlash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +60% damage\n- Non-Slash weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Final Power +3\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: Można z nią podjąć starcie niezależnie od szybkości\nJeśli ma efekt [BlackNightmare]:\n- Wszystkie monety zmieniają się w: [SuperCoin]\n- <color=#ff6000><mark=#ff000040><b><u>Jeśli przeciwnik wskazany do starcia to nie umiejętność typu Cięcie ani Ryōshū,</u></b></mark></color> moc monety +2, obrażenia +50%\n- Po przegranym starciu z umiejętnością typu Cięcie lub z Ryōshū: moc monety -2, obrażenia -50%, obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n\nBroń typu Cięcie pojawia się częściej\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 75: szansa na jej pojawienie się maleje\n- Jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150: szansa maleje jeszcze bardziej\nEfekt zależy od typu ataku używanej broni\n- Broń typu Cięcie: obrażenia +60%\n- Broń innego typu niż Cięcie: obrażenia -30%\n[WhenUse] Zyskuje: [Breath] 3, [Breath] (licznik +2)\n[WinDuel] Moc końcowa +3\n- Nie aktywuje się, jeśli [KarmaOfIndexRien_2Phase] wynosi co najmniej 150
713. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 1, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 706 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 2, efekt 1 — opis] [UnBrokenCoinOnSucceedAttack] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Breath]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Breath] = 호흡 / Poise
   EN: [UnBrokenCoinOnSucceedAttack] Gain +3 [Breath] Count
   PL: [UnBrokenCoinOnSucceedAttack] Zyskuje: [Breath] (licznik +3)
715. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Umiejętność wroga [134809] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Umiejętność wroga [134810] (ulepszenie 1) — nazwa] 딸, 기억해? 이번 건 아마 너만 받아낼 수 있을 거야
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].name
   limit: do 90 znaków
   EN: Remember This, Sweetheart? Only You Can Clash Against This Move.
   PL: Pamiętasz, córeczko? Ten cios chyba tylko ty przyjmiesz
720. [Umiejętność wroga [134810] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>료슈 이외의 대상이 합 불가능\n- 료슈는 속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n일방 공격 시, 코인 위력 +2, 피해량 +50%\n[DefeatDuel]\n- 코인 위력 -2, 피해량 -50%\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>합에서 패배했으면, [BurningWoundRien] 1 얻음</u></b></mark></color>\n- [BlackNightmare] 관련 특수 효과가 있는 스킬 3종이 이번 턴 동안 전부 합에서 패배했으면, 대신 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefeatDuel], [Sinking], [EndBattle], [BurningWoundRien], [BlackNightmare]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking; [EndBattle] = [턴 종료 시] / [Turn End]; [BurningWoundRien] = 이글거리는 상처 / Sizzling Wound; [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts
   EN: <color=#ff6000><mark=#ff000040><b><u>Only Ryōshū can Clash against this Skill</u></b></mark></color>\n- Ryōshū can Clash with this Skill regardless of Speed\nOn Unopposed Attack, Coin Power +2 and deal +50% damage\n\n[DefeatDuel]\n- Coin Power -2 and deal -50% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit lost the Clash, gain 1 [BurningWoundRien]</u></b></mark></color>\n- If all 3 Skills with [BlackNightmare]-related unique effects lost the Clash this turn, gain 2 [BurningWoundRien] instead
   PL: <color=#ff6000><mark=#ff000040><b><u>Cele inne niż Ryōshū nie mogą podjąć starcia\n- Ryōshū może podjąć starcie z tą umiejętnością niezależnie od szybkości</u></b></mark></color>\nPrzy ataku jednostronnym: moc monety +2, obrażenia +50%\n[DefeatDuel]\n- Moc monety -2, obrażenia -50%\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>Po przegranym starciu zyskuje: [BurningWoundRien] 1</u></b></mark></color>\n- Jeśli w tej turze wszystkie 3 umiejętności ze specjalnymi efektami związanymi z [BlackNightmare] przegrały starcia, zamiast tego zyskuje 2
721. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Umiejętność wroga [134810] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Umiejętność wroga [134811] (ulepszenie 1) — nazwa] Furioso [Crescendo]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].name
   limit: do 40 znaków
   EN: Furioso [Crescendo]
   PL: Furioso [Crescendo]
728. [Umiejętność wroga [134811] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가\n- 합 위력 +10 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien_2Phase] 20당 1씩 감소</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 2개 생성\n- 피해량이 70%만큼 증가하고 최종 위력 +6\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 4, [Binding] 2, [Vulnerable] 2 부여\n[DefeatDuel] \n- [AttackDmgDown] 6, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 25만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien_2Phase], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [AttackDmgDown], [Paralysis], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 6 [Breath] and +6 [Breath] Count\n- Clash Power +10 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 20 [KarmaOfIndexRien_2Phase] on self</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 2 Mangs\n- Deal +70% damage; Final Power +6\n\n[WinDuel]\n- Attack End: Inflict 4 [Laceration], 2 [Binding], and 2 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 6 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 25 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n[WhenUse]\n- Zyskuje: [Breath] 6, [Breath] (licznik +6)\n- Siła starcia +10 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 20 pkt efektu [KarmaOfIndexRien_2Phase] na sobie</u></b></mark></color>)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 2 Mang\n- Obrażenia +70%, moc końcowa +6\n[WinDuel]\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 4, [Binding] 2, [Vulnerable] 2\n[DefeatDuel] \n- Zyskuje: [AttackDmgDown] 6, [Paralysis] 9\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -25\n[EndSkill] Kończy tę turę
729. [Umiejętność wroga [134811] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Umiejętność wroga [134811] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Umiejętność wroga [134811] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Umiejętność wroga [134811] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Umiejętność wroga [134812] (ulepszenie 1) — nazwa] Furioso [Lacrimosa-Crescendo]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].name
   limit: do 50 znaków
   EN: Furioso [Lacrimosa-Crescendo]
   PL: Furioso [Lacrimosa-Crescendo]
734. [Umiejętność wroga [134812] (ulepszenie 1) — opis] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n<color=#ff6000><mark=#ff000040><b><u>- 료슈의 기본 E.G.O와 합 진행 시, 합 위력 -20</u></b></mark></color>\n[WhenUse]\n- [Breath] 9 얻음, 자신의 [Breath] 횟수 9 증가\n- 합 위력 +15 (자신의 [KarmaOfIndexRien_2Phase] 20당 1씩 감소)\n[WhenUse] 정신력이 0 이상이면, 망 3개 생성\n- 피해량이 100%만큼 증가하고 최종 위력 +12\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 5, [Binding] 3, [Vulnerable] 3 부여\n[DefeatDuel] \n- [AttackDmgDown] 8, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음  \n[EndSkill] 망을 생성했으면, 정신력 30만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [WideAreaRampage], [WhenUse], [Breath], [KarmaOfIndexRien_2Phase], [WinDuel], [Laceration], [Binding], [Vulnerable], [DefeatDuel], [AttackDmgDown], [Paralysis], [Sinking], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [WinDuel] = [합 승리시] / [Clash Win]; [Laceration] = 출혈 / Bleed; [Binding] = 속박 / Bind; [Vulnerable] = 취약 / Fragile …
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n<color=#ff6000><mark=#ff000040><b><u>- When Clashing against Ryōshū's base E.G.O, Clash Power -20</u></b></mark></color>\n\n[WhenUse]\n- Gain 9 [Breath] and +9 [Breath] Count\n- Clash Power +15 (Clash Power gained is reduced by 1 for every 20 [KarmaOfIndexRien_2Phase] on self)\n[WhenUse] At 0+ SP, generate 3 Mangs\n- Deal +100% damage; Final Power +12\n\n[WinDuel]\n- Attack End: Inflict 5 [Laceration], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 8 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 30 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>Ta umiejętność nie aktywuje umiejętności obronnych celu</u></b></mark></color>\nMożna z nią podjąć starcie niezależnie od szybkości\n<color=#ff6000><mark=#ff000040><b><u>- W starciu z podstawowym E.G.O Ryōshū: siła starcia -20</u></b></mark></color>\n[WhenUse]\n- Zyskuje: [Breath] 9, [Breath] (licznik +9)\n- Siła starcia +15 (maleje o 1 za każde 20 pkt efektu [KarmaOfIndexRien_2Phase] na sobie)\n[WhenUse] Jeśli Poczytalność wynosi co najmniej 0, tworzy 3 Mang\n- Obrażenia +100%, moc końcowa +12\n[WinDuel]\n- Po ataku nakłada na wszystkie trafione cele na następną turę: [Laceration] 5, [Binding] 3, [Vulnerable] 3\n[DefeatDuel] \n- Zyskuje: [AttackDmgDown] 8, [Paralysis] 9\n- Obrażenia tej umiejętności nie przełamują celu, a przy trafieniu nie działa efekt [Sinking] celu\n[EndSkill] Po stworzeniu Mang: Poczytalność -30\n[EndSkill] Kończy tę turę
735. [Umiejętność wroga [134812] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [Umiejętność wroga [134812] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [Umiejętność wroga [134812] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>이 코인 재사용 (최대 7회)</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Umiejętność wroga [134812] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Umiejętność wroga [132216] (ulepszenie 1) — nazwa] 원망[怨望]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132216].levelList[level=1].name
   limit: do 40 znaków
   EN: Resentment [怨望]
   PL: Żal
740. [Umiejętność wroga [132216] (ulepszenie 1) — opis] [StartBattle] 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 있으면 자신의 [Breath] 위력 10 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132216].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise
   EN: [StartBattle] If the Skill Slot using this Skill is a main target of an Attack Skill, lose 10 [Breath] Potency
   PL: [StartBattle] Jeśli slot z tą umiejętnością jest głównym celem umiejętności ataku: [Breath] na sobie: moc -10
741. [Umiejętność wroga [132217] (ulepszenie 1) — nazwa] 비망[非望]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132217].levelList[level=1].name
   limit: do 40 znaków
   EN: Futility [非望]
   PL: Daremność
742. [Umiejętność wroga [132217] (ulepszenie 1) — opis] [StartBattle] 이 스킬을 사용하는 슬롯에 메인 타겟으로 지정된 공격 스킬이 있으면 자신의 정신력 5 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132217].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] If the Skill Slot using this Skill is a main target of an Attack Skill, lose 5 SP
   PL: [StartBattle] Jeśli slot z tą umiejętnością jest głównym celem umiejętności ataku: Poczytalność -5
743. [Umiejętność wroga [132218] (ulepszenie 1) — nazwa] 낙망[落望]
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132218].levelList[level=1].name
   limit: do 40 znaków
   EN: Dismay [落望]
   PL: Zwątpienie
744. [Umiejętność wroga [132218] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] [Reduction] 3 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132218].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuel], [Reduction]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Gain 3 [Reduction]</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Zyskuje: [Reduction] 3</u></b></mark></color>
745. [Umiejętność wroga [132218] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132218].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Gain 1 [Vulnerable]
   PL: [OnSucceedAttack] Zyskuje: [Vulnerable] 1
746. [Umiejętność wroga [132219] (ulepszenie 1) — nazwa] 당신이 원망스러워, 하지만...
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132219].levelList[level=1].name
   limit: do 40 znaków
   EN: I resent you so. But...
   PL: Mam do ciebie żal, ale…
747. [Umiejętność wroga [132219] (ulepszenie 1) — opis] <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] [Vulnerable] 2 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132219].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [DefeatDuel], [Vulnerable]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]; [Vulnerable] = 취약 / Fragile
   EN: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Gain 2 [Vulnerable]</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[DefeatDuel] Zyskuje: [Vulnerable] 2</u></b></mark></color>
748. [Umiejętność wroga [132219] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vulnerable] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132219].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 745 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p3] Pasywka wroga: Passives_Abnormality-a1c9p3
- plik gry: `Passives_Abnormality-a1c9p3.json`

749. [[a1c9p3] Pasywka wroga [133303] — nazwa] 아이언메이든- 재세동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133303].name
   limit: do 40 znaków
   EN: Iron Maiden - Defibrillation
   PL: Iron Maiden - Defibrylacja
750. [[a1c9p3] Pasywka wroga [133303] — opis] 흐트러짐 상태가 되면, 흐트러짐 상태를 해제하고 이번 턴을 종료함 (전투당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133303].desc
   limit: do 120 znaków
   EN: When Staggered, recover from Stagger and end this turn (once per Encounter)
   PL: W stanie przełamania wychodzi z niego i kończy tę turę (1 raz na walkę)
751. [[a1c9p3] Pasywka wroga [133101] — nazwa] 제 모든 신체 요소는 이미 티비아에
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133101].name
   limit: do 60 znaków
   EN: All of My Corpus has been Given to Tibia
   PL: Całe Moje Ciało Należy Już do Tibii
752. [[a1c9p3] Pasywka wroga [133101] — opis] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133101].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [Burst], [Sinking], [Laceration], [CrimsonTakeDamageUp], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: Obrażenia HP i Poczytalności otrzymywane od efektów [Combustion], [Vibration], [Burst], [Sinking] -30%\nObrażenia otrzymywane od efektu [Laceration] -50%\n\nNa początku tury, w stanie przełamania, wychodzi z niego. Następnie zyskuje: [CrimsonTakeDamageUp] 2 i do następnej tury nie może używać umiejętności ‘Instalacja nr 3: “Prowizoryczna klatka żeber”’ (1 raz na walkę)\n\nNa koniec tury za każde 4 punkty efektu [Combustion] na sobie zyskuje na następną turę: [DefenseDown] 1 (maks. 15)
753. [[a1c9p3] Pasywka wroga [133102] — nazwa] 신체중심미술
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133102].name
   limit: do 40 znaków
   EN: Corpus-centric Art
   PL: Sztuka Skupiona na Ciele
754. [[a1c9p3] Pasywka wroga [133102] — opis] 등장 시 정신력 30 회복\n\n공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 공격 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133102].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [ResultEnhancement]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up
   EN: When this unit enters the Encounter, heal 30 SP\n\nOn Hit with Attack Skill: If this unit inflicts negative effect and gains beneficial effect simultaneously, heal 4 SP at Attack End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (once per turn)
   PL: Przy pojawieniu się odzyskuje 30 pkt Poczytalności\n\nGdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, po ataku odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [ResultEnhancement] 1 (1 raz na turę)
755. [[a1c9p3] Pasywka wroga [133102] — tekst klimatyczny] 현장에서 상대의 뼈와 근육을 재료로 삼아 전투를 조형하고, 그 과정이 이어질수록 작은 뼛조각마저 정교한 무기가 되어가는 미술.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133102].flavor
   limit: do 260 znaków
   EN: A form of art that sculpts and exhibits artworks using bones and muscles as the material. Each act of creation incorporates even the tiniest of bone shards into the artist's intricately-crafted weapon.
   PL: Sztuka, która na polu walki rzeźbi starcie z kości i mięśni przeciwnika; im dłużej to trwa, tym bardziej nawet drobny odłamek kości staje się misterną bronią.
756. [[a1c9p3] Pasywka wroga [133103] — nazwa] 재료는 언제나 현장에서 수급하고 가공하는 것이 미학
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133103].name
   limit: do 90 znaków
   EN: The Aesthetics of Harvesting and Trimming the Ingredient On-site
   PL: Estetyka Pozyskiwania i Obróbki Materiału na Miejscu
757. [[a1c9p3] Pasywka wroga [133103] — opis] 스킬 종료 시 자신의 스킬로 피해를 줬으면, 대상 하나당 [HumanBoneTheRings] 30, [HumanBloodTheRings] 1 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133103].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [HumanBoneTheRings], [HumanBloodTheRings]
   znaczenie tagów: [HumanBoneTheRings] = 생체 재료(뼈) / Corpus Ingredient (Bones); [HumanBloodTheRings] = 생체 재료(피) / Corpus Ingredient (Blood)
   EN: After using a Skill, gain 30 [HumanBoneTheRings] and 1 [HumanBloodTheRings] for every target damaged by this unit's Skill
   PL: Po zakończeniu umiejętności, jeśli zadała nią obrażenia, za każdy cel zyskuje: [HumanBoneTheRings] 30, [HumanBloodTheRings] 1
758. [[a1c9p3] Pasywka wroga [133104] — nazwa] 일생의 작품 티비아
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133104].name
   limit: do 40 znaków
   EN: Magnum Opus: Tibia
   PL: Dzieło Życia: Tibia
759. [[a1c9p3] Pasywka wroga [133104] — opis] 턴 종료시 [HumanBoneTheRings]가 206이고 [HumanBloodTheRings]가 5면 각각 수치만큼 감소하고 [MineTheRings] 1 얻음\n\n턴 시작시 [MineTheRings]가 있으면, 이번 턴에 강력한 공격 사용\n\n강력한 공격 사용 전에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음</u></b></mark></color> (스킬당 1회. 턴당 최대 3회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133104].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HumanBoneTheRings], [HumanBloodTheRings], [MineTheRings], [PlusCoinValueDown], [ResultReduction]
   znaczenie tagów: [HumanBoneTheRings] = 생체 재료(뼈) / Corpus Ingredient (Bones); [HumanBloodTheRings] = 생체 재료(피) / Corpus Ingredient (Blood); [MineTheRings] = 작품명: 티비아 / Artwork: Tibia; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down
   EN: Turn End: At 206 [HumanBoneTheRings] and 5 [HumanBloodTheRings], reduce the Stack of each effect equal to those numbers respectively and gain 1 [MineTheRings]\n\nTurn Start: If this unit has [MineTheRings], use a powerful attack this turn\n\n<color=#ff6000><mark=#ff000040><b><u>When hit by an Attack Skill before using the powerful attack, gain 1 [PlusCoinValueDown] and 1 [ResultReduction]</u></b></mark></color> (once per Skill; max 3 times per turn)
   PL: Jeśli na koniec tury [HumanBoneTheRings] wynosi 206, a [HumanBloodTheRings] 5: obie wartości maleją o te liczby i zyskuje: [MineTheRings] 1\n\nJeśli na początku tury ma efekt [MineTheRings], w tej turze używa potężnego ataku\n\nPrzed użyciem potężnego ataku <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1</u></b></mark></color> (1 raz na umiejętność, maks. 3 razy na turę)
760. [[a1c9p3] Pasywka wroga [133104] — tekst klimatyczny] 자신의 모든 육체를 쏟아붓고 깎아내어 완성한 역작, 티비아
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133104].flavor
   limit: do 180 znaków
   EN: Tibia, the work of the artist's life, completed by breaking his own corpus and pouring his blood to the last drop—in the most literal sense.
   PL: Arcydzieło, na które poszło całe własne ciało, wyrzeźbione i dokończone: Tibia.
761. [[a1c9p3] Pasywka wroga [133105] — nazwa] 만족스러운 예술
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133105].name
   limit: do 50 znaków
   EN: Artwork Pleasing to the Senses
   PL: Sztuka, która cieszy zmysły
762. [[a1c9p3] Pasywka wroga [133105] — opis] [MineTheRings] 소멸 시 아래 대상의 정신력을 30 회복하고 다음 턴에 아래 대상이 [AttackUp] 2, [DefenseUp] 2 얻음\n- 약지 아비 - 칼리스토\n- 약지 제자 - 알비나\n- 신체관극[TabExplain]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133105].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [MineTheRings], [AttackUp], [DefenseUp], [TabExplain]
   znaczenie tagów: [MineTheRings] = 작품명: 티비아 / Artwork: Tibia; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: When [MineTheRings] expires, the following units heal 30 SP and gain 2 [AttackUp] and 2 [DefenseUp] next turn:\n- The Ring Nursefather - Callisto\n- The Ring Apprentice - Albina\n- Corpus Theater[TabExplain]
   PL: Gdy [MineTheRings] znika, poniższe cele odzyskują 30 pkt Poczytalności i w następnej turze zyskują: [AttackUp] 2, [DefenseUp] 2\n- Ojciec Serdecznego Palca - Callisto\n- Uczennica Serdecznego Palca - Albina\n- Teatr Ciał[TabExplain]
763. [[a1c9p3] Pasywka wroga [133106] — nazwa] 제자의 전시를 잠시 감상해 볼까요
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133106].name
   limit: do 70 znaków
   EN: Allow Me to Briefly Enjoy My Pupil's Exhibition
   PL: Pozwolę Sobie Obejrzeć Wystawę Ucznia
764. [[a1c9p3] Pasywka wroga [133106] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133106].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, [SupportProtect]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense
   EN: If this unit has [SupportProtect], <color=#ff6000><mark=#ff000040><b><u>lose 1 [SupportProtect] on Clash Start</u></b></mark></color> (once per Skill)
   PL: Jeśli ma efekt [SupportProtect], <color=#ff6000><mark=#ff000040><b><u>na początku starcia [SupportProtect] -1</u></b></mark></color> (1 raz na umiejętność)
765. [[a1c9p3] Pasywka wroga [133107] — nazwa] 신체극복
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133107].name
   limit: do 40 znaków
   EN: Transcend the Corpus
   PL: Przekroczyć Ciało
766. [[a1c9p3] Pasywka wroga [133107] — opis] 자신의 체력이 50% 미만인 경우, 흐트러짐 상태를 해제하고 이번 턴을 종료함\n- 이 효과가 발동한 다음 턴 시작 시 마지막 스킬 슬롯에 ‘폐장 - 설치미술 제 1호 ‘당신들이 흩뿌린 살과 뼈가 객석이 되어’’ 장착
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133107].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At less than 50% HP, recover from Stagger and end this turn\n- Following the activation of this effect, equip 'Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats' on this unit's last Skill Slot at the start of the next turn
   PL: Jeśli HP jest poniżej 50%, wychodzi z przełamania i kończy tę turę\n- Na początku tury po aktywacji tego efektu ostatni slot umiejętności otrzymuje ‘Zamknięcie - Instalacja nr 1: “Widownia z waszych rozsianych ciał i kości”’
767. [[a1c9p3] Pasywka wroga [133109] — nazwa] 뛰어다니는 관객은 의자에 앉아 감상하시죠
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133109].name
   limit: do 60 znaków
   EN: Please, Do Stop Running and Be Seated
   PL: Biegających Widzów Prosimy o Zajęcie Miejsc
768. [[a1c9p3] Pasywka wroga [133109] — opis] 턴 종료 시 속도가 가장 빠른 수감자 및 조력자에게 다음 턴에 [RedemptionTheRings] 부여
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133109].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [RedemptionTheRings]
   znaczenie tagów: [RedemptionTheRings] = 재료가 떨어지는 상처 / Ingredient-shedding Wound
   EN: Turn End: Inflict [RedemptionTheRings] next turn to the Sinner and Assist Unit with the fastest Speed
   PL: Na koniec tury nakłada na następną turę na najszybszego Grzesznika i najszybszą jednostkę wsparcia: [RedemptionTheRings]
769. [[a1c9p3] Pasywka wroga [133201] — nazwa] 구속
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133201].name
   limit: do 40 znaków
   EN: Bondage
   PL: Więzy
770. [[a1c9p3] Pasywka wroga [133201] — opis] 신체관극과 연결된 캐릭터에게 아래의 효과가 적용됨\n- 행동 불가능 상태가 됨\n- 버프, 체력, 정신력이 갱신되지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133201].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effects to the unit tethered to Corpus Theater:\n- Become 'immobilized'\n- This unit's buffs, HP, and SP cannot be changed
   PL: Na postać połączoną z Teatrem Ciał działają poniższe efekty:\n- Nie może działać\n- Wzmocnienia, HP i Poczytalność nie są aktualizowane
771. [[a1c9p3] Pasywka wroga [133202] — nazwa] 재료 수확
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133202].name
   limit: do 40 znaków
   EN: Ingredient Harvest
   PL: Zbiór Materiału
772. [[a1c9p3] Pasywka wroga [133202] — opis] 신체관극이 약지 아비에게 처치되면, 연결된 캐릭터는 전투 불가 상태가 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133202].desc
   limit: do 150 znaków
   EN: If Corpus Theater is destroyed by the Ring Nursefather, the tethered unit becomes unavailable for the Encounter
   PL: Jeśli Teatr Ciał zniszczy Ojciec Serdecznego Palca, połączona postać staje się niezdolna do walki
773. [[a1c9p3] Pasywka wroga [133203] — nazwa] 예술로부터의 생존
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133203].name
   limit: do 40 znaków
   EN: Escape from the Art
   PL: Ocalenie przed Sztuką
774. [[a1c9p3] Pasywka wroga [133203] — opis] 신체관극이 약지 아비 외 다른 캐릭터에게 처치되면, 아래의 효과가 발동됨\n- 다음 턴에 연결된 캐릭터가 전투에 복귀하고 정신력이 10 미만이면, 정신력이 10이 됨\n- 약지 아비와 약지 제자의 정신력 10 감소\n- 모든 E.G.O 자원 2개씩 획득
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133203].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If Corpus Theater is destroyed by units other than the Ring Nursefather, activate the following effects:\n- The tethered unit returns to battle next turn; if the unit is at less than 10 SP, heal SP to 10\n- The Ring Nursefather and The Ring Apprentice lose 10 SP\n- Gain 2 E.G.O Resource for all Affinities
   PL: Jeśli Teatr Ciał zniszczy ktoś inny niż Ojciec Serdecznego Palca, działają poniższe efekty:\n- W następnej turze połączona postać wraca do walki; jeśli jej Poczytalność jest poniżej 10, rośnie do 10\n- Poczytalność Ojca Serdecznego Palca i Uczennicy Serdecznego Palca -10\n- Zyskuje po 2 wszystkie zasoby E.G.O
775. [[a1c9p3] Pasywka wroga [133204] — nazwa] 가연성 소재
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133204].name
   limit: do 40 znaków
   EN: Flammable Material
   PL: Materiał Łatwopalny
776. [[a1c9p3] Pasywka wroga [133204] — opis] [Combustion]으로 받는 피해가 2배가 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Take x2 damage from [Combustion]
   PL: Obrażenia otrzymywane od efektu [Combustion] x2
777. [[a1c9p3] Pasywka wroga [133601] — nazwa] 재료가 된 육체의 맥동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133601].name
   limit: do 70 znaków
   EN: The Pulse and Beat of Corpus-turned-Ingredient
   PL: Puls ciała, które stało się materiałem
778. [[a1c9p3] Pasywka wroga [133601] — opis] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133601].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [Burst], [Sinking], [Laceration], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Vibration], [Burst], [Sinking] -30%\nObrażenia otrzymywane od efektu [Laceration] -50%\n\nNa koniec tury za każde 4 punkty efektu [Combustion] na sobie zyskuje na następną turę: [DefenseDown] 1 (maks. 15)
779. [[a1c9p3] Pasywka wroga [133601] — tekst klimatyczny] 알비나의 피와 살로 만들어진 파시아.\n뇌만 남은 알비나와, 뇌만 없는 파시아.\n어떤 존재가 진정한 육체를 소유하고 있는가에 대한 질문을 던진다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133601].flavor
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Fascia is made of Albina's flesh and blood.\nNow, Albina has only the brain, while Fascia lacks only the brain.\nFood for thought: Which of them possesses the true corpus?
   PL: Fascia, stworzona z krwi i ciała Albiny.\nAlbina, z której został tylko mózg, i Fascia, której brak tylko mózgu.\nKtóra z nich posiada prawdziwe ciało?
780. [[a1c9p3] Pasywka wroga [133602] — nazwa] 신체파
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133602].name
   limit: do 40 znaków
   EN: Corporism
   PL: Korporyzm
781. [[a1c9p3] Pasywka wroga [133602] — opis] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [Agility] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133602].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains beneficial effect simultaneously, heal 4 SP\n- If this unit is at max SP when healing SP with the above effect, gain 1 [Agility] next turn (2 times per turn)
   PL: Gdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [Agility] 1 (2 razy na turę)
782. [[a1c9p3] Pasywka wroga [133603] — nazwa] 소중한 작품 파시아
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133603].name
   limit: do 40 znaków
   EN: Fascia, My Precious Artwork
   PL: Fascia, moje cenne dzieło
783. [[a1c9p3] Pasywka wroga [133603] — opis] 턴 종료 시 [HumanFleshTheRings]가 2면, 다음 턴에 [HumanFleshTheRings] 소멸 후 [BoneBladeTheRings] 얻음\n\n턴 시작 시 [BoneBladeTheRings]가 있으면, 이번 턴에 강력한 공격 사용\n\n강력한 공격 사용 전에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음</u></b></mark></color> (스킬당 1회. 턴당 최대 3회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133603].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HumanFleshTheRings], [BoneBladeTheRings], [PlusCoinValueDown], [ResultReduction]
   znaczenie tagów: [HumanFleshTheRings] = 생체 재료 / Corpus Ingredient; [BoneBladeTheRings] = 작품명: 파시아 / Artwork: Fascia; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down
   EN: Turn End: At 2 [HumanFleshTheRings], remove [HumanFleshTheRings] and gain [BoneBladeTheRings] next turn\n\nTurn Start: If this unit has [BoneBladeTheRings], use a powerful attack this turn\n\n<color=#ff6000><mark=#ff000040><b><u>When hit by an Attack Skill before using the powerful attack, gain 1 [PlusCoinValueDown] and 1 [ResultReduction]</u></b></mark></color> (once per Skill; max 3 times per turn)
   PL: Jeśli na koniec tury [HumanFleshTheRings] wynosi 2, w następnej turze [HumanFleshTheRings] znika i zyskuje: [BoneBladeTheRings]\n\nJeśli na początku tury ma efekt [BoneBladeTheRings], w tej turze używa potężnego ataku\n\nPrzed użyciem potężnego ataku <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1</u></b></mark></color> (1 raz na umiejętność, maks. 3 razy na turę)
784. [[a1c9p3] Pasywka wroga [133604] — nazwa] 갤러리에서는 갤러리만의 감상 규칙이 있는 법
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133604].name
   limit: do 70 znaków
   EN: Visitors Must Respect the Rules of the Gallery
   PL: Galeria Ma Własne Zasady Zwiedzania
785. [[a1c9p3] Pasywka wroga [133604] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133604].desc
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [[a1c9p3] Pasywka wroga [133606] — nazwa] 마에스트로님의 앞에서 작품으로 증명해 보이겠어
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133606].name
   limit: do 80 znaków
   EN: With this Artwork, I will Prove Myself before the Maestro
   PL: Dziełem Dowiodę Swej Wartości przed Maestro
787. [[a1c9p3] Pasywka wroga [133606] — opis] 약지 아비 등장 시 자신의 정신력이 20미만이면, 정신력이 20이 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133606].desc
   limit: do 120 znaków
   EN: At less than 20 SP when the Ring Nursefather enters the Encounter, heal SP to 20
   PL: Gdy pojawia się Ojciec Serdecznego Palca, a Poczytalność jest poniżej 20, rośnie do 20
788. [[a1c9p3] Pasywka wroga [132701] — nazwa] 원한 문신 [<s>큰 형님</s>]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132701].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: Vengeance Tattoos [<s>Great Brother</s>]
   PL: Tatuaż Zemsty [<s>Wielki brat</s>]
789. [[a1c9p3] Pasywka wroga [132701] — opis] [Combustion], [Laceration], [Vibration], [Burst]로 받는 피해량 -30% (소수점 버림)\n받는 흐트러짐 피해량 - 50% (소수점 버림)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132701].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture
   EN: Takes -30% damage from [Combustion], [Laceration], [Vibration], and [Burst] (rounded down)\n-50% to the amount of Stagger Threshold raised (rounded down)
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst] -30% (z zaokrągleniem w dół)\nOtrzymywane obrażenia przełamania -50% (z zaokrągleniem w dół)
790. [[a1c9p3] Pasywka wroga [132702] — nazwa] 앙갚음 장부
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132702].name
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
791. [[a1c9p3] Pasywka wroga [132702] — opis] 스테이지 시작시 모든 수감자와 LCD 캐릭터에게 [VengeanceBookSpider]를 부여함\n\n이번 턴 적중한 스킬 수가 3개를 초과 했으면, 초과된 스킬 수만큼 다음 턴에 [ReinforcedTattooSpider] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132702].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [VengeanceBookSpider], [ReinforcedTattooSpider]
   znaczenie tagów: [VengeanceBookSpider] = 앙갚음 장부 / The Book of Vengeance; [ReinforcedTattooSpider] = 중지 - 원한 문신 [큰 형님] / The Middle - Vengeance Tattoo [Great Brother]
   EN: Encounter Start: Inflict [VengeanceBookSpider] on all Sinners and LCD units\n\nIf this unit hit with more than 3 Skills this turn, gain 1 [ReinforcedTattooSpider] next turn for every excess Skill that hit
   PL: Na początku etapu nakłada na wszystkich Grzeszników i postacie LCD: [VengeanceBookSpider]\n\nJeśli w tej turze trafiły więcej niż 3 umiejętności, w następnej turze zyskuje efekt [ReinforcedTattooSpider] równy nadwyżce
792. [[a1c9p3] Pasywka wroga [132703] — nazwa] 딸램 교육
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132703].name
   limit: do 40 znaków
   EN: My Daughter's Education
   PL: Wychowanie Córeczki
793. [[a1c9p3] Pasywka wroga [132703] — opis] 합 승리시 [DaughterEducationSpider] 1 얻음\n\n스킬 적중시 [DaughterEducationSpider] 1 얻음 (스킬당 1회, 파괴된 코인일 경우 얻지 않음)\n\n턴의 가장 처음 사용하는 스킬의 합 승리시 [DaughterEducationSpider]을 1 추가로 얻고, 해당 스킬의 코인 위력 +1
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132703].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [DaughterEducationSpider]
   znaczenie tagów: [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: On Clash Win, gain 1 [DaughterEducationSpider]\n\nOn Hit with a Skill, gain 1 [DaughterEducationSpider] (once per Skill; this effect does not activate for Cracked Coins)\n\nOn Clash Win with the first-used Skill in a turn, gain 1 more [DaughterEducationSpider] and the Skill gains Coin Power +1
   PL: Po wygranym starciu zyskuje: [DaughterEducationSpider] 1\n\nPrzy trafieniu umiejętnością zyskuje: [DaughterEducationSpider] 1 (1 raz na umiejętność; nie przy zniszczonej monecie)\n\nPo wygranym starciu pierwszą umiejętnością użytą w turze zyskuje dodatkowo: [DaughterEducationSpider] 1, a moc monety tej umiejętności +1
794. [[a1c9p3] Pasywka wroga [132704] — nazwa] 원한
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132704].name
   limit: do 40 znaków
   EN: Resentment
   PL: Uraza
795. [[a1c9p3] Pasywka wroga [132704] — opis] 스킬 2회 피격 시 [ResentmentSpider] 1 얻음, [DaughterEducationSpider] 1 감소 (피격 횟수는 누적됨)\n\n자신의 [ResentmentSpider]이 최댓값이면 강력한 공격을 사용함\n\n턴 종료시 자신의 체력이 80%, 60%, 40% 미만이면, [ResentmentSpider] 최댓값으로 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132704].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [ResentmentSpider], [DaughterEducationSpider]
   znaczenie tagów: [ResentmentSpider] = 중지 - 원한 / The Middle - Grudge; [DaughterEducationSpider] = 잘 봐둬라 딸! / Check This Out, Kiddo!
   EN: When hit by 2 Skills, gain 1 [ResentmentSpider] and lose 1 [DaughterEducationSpider] (number of hits taken is always tracked)\n\nAt max [ResentmentSpider] Stack, use a powerful attack\n\nTurn End: At less than 80% / 60% / 40% HP, max out this unit's [ResentmentSpider] Stack
   PL: Po 2 ciosach umiejętnościami zyskuje: [ResentmentSpider] 1, [DaughterEducationSpider] -1 (liczba przyjętych ciosów się kumuluje)\n\nGdy [ResentmentSpider] osiągnie maksimum, używa potężnego ataku\n\nJeśli na koniec tury HP jest poniżej 80%, 60%, 40%, zyskuje [ResentmentSpider] do wartości maksymalnej
796. [[a1c9p3] Pasywka wroga [132706] — nazwa] ???
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132706].name
   limit: do 40 znaków
   EN: ???
   PL: ???
797. [[a1c9p3] Pasywka wroga [132706] — opis] ???
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132706].desc
   (powtórzenie elementu 796 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [[a1c9p3] Pasywka wroga [134101] — nazwa] 원한 문신 최고 출력… 레바테인 봉인 해제다!
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134101].name
   limit: do 70 znaków
   EN: Vengeance Tattoos Max Output... Unseal Lævateinn!
   PL: Tatuaże Zemsty na pełną moc… Odpieczętować Lævateinn!
799. [[a1c9p3] Pasywka wroga [134101] — opis] [MiddleFatherSwordFour] 해방 시 [MiddleFatherGuts]을 얻음\n\n[MosesRedBreathCharge]을 보유한 캐릭터를 타겟팅함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134101].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFour], [MiddleFatherGuts], [MosesRedBreathCharge]
   znaczenie tagów: [MiddleFatherSwordFour] = 레바테인 / Lævateinn; [MiddleFatherGuts] = 초근성 / Ridiculous Grit; [MosesRedBreathCharge] = 깊은 숨 - 붉은색 / Deep Breath - Red
   EN: When [MiddleFatherSwordFour] is unsealed, this unit gains [MiddleFatherGuts]\n\nTargets the unit with [MosesRedBreathCharge]
   PL: Po uwolnieniu efektu [MiddleFatherSwordFour] zyskuje: [MiddleFatherGuts]\n\nObiera za cel postać z efektem [MosesRedBreathCharge]
800. [[a1c9p3] Pasywka wroga [132801] — nazwa] 이렇게 하면 되는거죠 아빠!
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132801].name
   limit: do 50 znaków
   EN: Am I doing this right, Papa?!
   PL: Tak się to robi, tato?!
801. [[a1c9p3] Pasywka wroga [132801] — opis] 스테이지 시작시 [HeatingWireOffSpider]를 가지고 시작함\n\n턴 시작 시 자신이 보유한 [GotACompliment]가 3 이상이면 해당 턴 동안 [HeatingWireOnSpider]으로 바뀌고, [Laceration]을 부여하는 스킬로 [Combustion]을 추가로 부여함\n\n턴 종료시 자신이 보유한 [GotACompliment]가 3 미만이면 [HeatingWireOnSpider]이 [HeatingWireOffSpider]로 전환됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132801].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [HeatingWireOffSpider], [GotACompliment], [HeatingWireOnSpider], [Laceration], [Combustion]
   znaczenie tagów: [HeatingWireOffSpider] = 열선 OFF / Thermal Blades OFF; [GotACompliment] = 칭찬 받았다! / I Got Praised!; [HeatingWireOnSpider] = 열선 ON / Thermal Blades ON; [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn
   EN: Begins Encounter with [HeatingWireOffSpider]\n\nTurn Start: At 3+ [GotACompliment], gain [HeatingWireOnSpider] for the turn and also inflict [Combustion] with Skills that inflict [Laceration]\n\nTurn End: At less than 3 [GotACompliment], convert this unit's [HeatingWireOnSpider] to [HeatingWireOffSpider]
   PL: Rozpoczyna etap z efektem [HeatingWireOffSpider]\n\nJeśli na początku tury [GotACompliment] wynosi co najmniej 3, na tę turę efekt zmienia się w: [HeatingWireOnSpider], a umiejętności z nakładaniem: [Laceration] nakładają też: [Combustion]\n\nJeśli na koniec tury [GotACompliment] jest poniżej 3, [HeatingWireOnSpider] zmienia się w: [HeatingWireOffSpider]
802. [[a1c9p3] Pasywka wroga [132801] — tekst klimatyczny] ‘아빠는 늘 칭찬해 주고 만화책도 사줘서 좋아.’
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132801].flavor
   limit: do 120 znaków
   EN: 'I like my papa because he always praises me and buys me comic books.'
   PL: ‘Tata zawsze mnie chwali i kupuje mi komiksy, więc go lubię.’
803. [[a1c9p3] Pasywka wroga [132802] — nazwa] 중지식 문신
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132802].name
   limit: do 40 znaków
   EN: The Middle Styled Tattoos
   PL: Tatuaże w Stylu Środkowego Palca
804. [[a1c9p3] Pasywka wroga [132802] — opis] 이번 턴 적중한 스킬 수가 2개를 초과했으면, 초과된 스킬 수만큼 다음 턴에 [ReinforcedTattooSpiderDaughter] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132802].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReinforcedTattooSpiderDaughter]
   znaczenie tagów: [ReinforcedTattooSpiderDaughter] = 중지식 강화 문신 / The Middle Styled Augmentation Tattoos
   EN: If this unit hit with more than 2 Skills, gain 1 [ReinforcedTattooSpiderDaughter] next turn for every excess Skill that hit
   PL: Jeśli w tej turze trafiły więcej niż 2 umiejętności, w następnej turze zyskuje efekt [ReinforcedTattooSpiderDaughter] równy nadwyżce
805. [[a1c9p3] Pasywka wroga [132802] — tekst klimatyczny] “나도 언젠간 중지에서 가족으로 인정받고, 누님이랑 형님들이랑 계속 같이 살 수 있는 거야?”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132802].flavor
   limit: do 160 znaków
   EN: 'Will the bigger Sisters and Brothers of the Middle accept me as their family one day, so I can continue to live with them?'
   PL: “Czy ja też kiedyś zostanę w Środkowym Palcu uznana za rodzinę i będę mogła dalej mieszkać ze starszymi siostrami i braćmi?”
806. [[a1c9p3] Pasywka wroga [132803] — nazwa] 칭찬은 키라도 춤추게 한다
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132803].name
   limit: do 50 znaków
   EN: Praise is the Wind in Her Sail
   PL: Pochwała i Kirę Porwie do Tańca
807. [[a1c9p3] Pasywka wroga [132803] — opis] 합 승리시 [GotACompliment] 1 얻음\n\n스킬 적중시 [GotACompliment] 1 얻음 (스킬당 1회, 파괴된 코인일 경우 얻지 않음)\n\n턴의 가장 처음 사용하는 스킬의 합 승리시 [GotACompliment]를 1 추가로 얻고, 해당 스킬의 코인 위력 +1
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132803].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [GotACompliment]
   znaczenie tagów: [GotACompliment] = 칭찬 받았다! / I Got Praised!
   EN: On Clash Win, gain 1 [GotACompliment]\n\nOn Hit with a Skill, gain 1 [GotACompliment] (once per Skill; this effect does not activate for Cracked Coins)\n\nOn Clash Win with the first-used Skill in a turn, gain 1 more [GotACompliment] and the Skill gains Coin Power +1
   PL: Po wygranym starciu zyskuje: [GotACompliment] 1\n\nPrzy trafieniu umiejętnością zyskuje: [GotACompliment] 1 (1 raz na umiejętność; nie przy zniszczonej monecie)\n\nPo wygranym starciu pierwszą umiejętnością użytą w turze zyskuje dodatkowo: [GotACompliment] 1, a moc monety tej umiejętności +1
808. [[a1c9p3] Pasywka wroga [132804] — nazwa] 중지는 반드시 갚는 거라 했어
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132804].name
   limit: do 60 znaków
   EN: I'm pretty sure the Middle never forgets
   PL: Środkowy Palec zawsze się odpłaca, tak mówili
809. [[a1c9p3] Pasywka wroga [132804] — opis] 스킬 2회 피격 시 [ResentmentSpiderDaughter] 1 얻음, [GotACompliment] 1 감소 (피격 횟수는 누적됨)\n\n자신의 [ResentmentSpiderDaughter]이 최댓값이면 강력한 공격을 사용함\n\n턴 종료시 자신의 체력이 80%, 60%, 40% 미만이면, [ResentmentSpiderDaughter] 최댓값으로 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132804].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ResentmentSpiderDaughter], [GotACompliment]
   znaczenie tagów: [ResentmentSpiderDaughter] = 중지 - 원한 / The Middle - Grudge; [GotACompliment] = 칭찬 받았다! / I Got Praised!
   EN: When hit by 2 Skills, gain 1 [ResentmentSpiderDaughter] and lose 1 [GotACompliment] (number of hits taken is always tracked)\n\nAt max [ResentmentSpiderDaughter] Stack, use a powerful attack\n\nTurn End: At less than 80% / 60% / 40% HP, max out this unit's [ResentmentSpiderDaughter] Stack
   PL: Po 2 ciosach umiejętnościami zyskuje: [ResentmentSpiderDaughter] 1, [GotACompliment] -1 (liczba przyjętych ciosów się kumuluje)\n\nGdy [ResentmentSpiderDaughter] osiągnie maksimum, używa potężnego ataku\n\nJeśli na koniec tury HP jest poniżej 80%, 60%, 40%, zyskuje [ResentmentSpiderDaughter] do wartości maksymalnej
810. [[a1c9p3] Pasywka wroga [134201] — nazwa] 이렇게 하면 되는거죠 아빠!
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134201].name
   (powtórzenie elementu 800 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [[a1c9p3] Pasywka wroga [134201] — opis] 스테이지 시작시 [HeatingWireOffSpider]를 가지고 시작함\n\n턴 시작 시 자신이 보유한 [GotACompliment]가 3 이상이면 해당 턴 동안 [HeatingWireOnSpider]으로 바뀌고, [Laceration]을 부여하는 스킬로 [Combustion]을 추가로 부여함\n\n턴 종료시 자신이 보유한 [GotACompliment]가 3 미만이면 [HeatingWireOnSpider]이 [HeatingWireOffSpider]로 전환됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134201].desc
   (powtórzenie elementu 801 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [[a1c9p3] Pasywka wroga [134202] — nazwa] 저거... 욜라 위험해보이는데?
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134202].name
   limit: do 50 znaków
   EN: Whoa... That looks mad dangerous!
   PL: To… wygląda mega groźnie?
813. [[a1c9p3] Pasywka wroga [134202] — opis] 중지 아비가 [MiddleFatherSwordFour] 보유 시, [HeatingWireOffSpider] 상태가 되지 않음\n\n[MosesRedBreathCharge]을 보유한 캐릭터를 타겟팅함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134202].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFatherSwordFour], [HeatingWireOffSpider], [MosesRedBreathCharge]
   znaczenie tagów: [MiddleFatherSwordFour] = 레바테인 / Lævateinn; [HeatingWireOffSpider] = 열선 OFF / Thermal Blades OFF; [MosesRedBreathCharge] = 깊은 숨 - 붉은색 / Deep Breath - Red
   EN: If the Middle Nursefather has [MiddleFatherSwordFour], does not enter [HeatingWireOffSpider] state\n\nTargets the unit with [MosesRedBreathCharge]
   PL: Jeśli Ojciec Środkowego Palca ma efekt [MiddleFatherSwordFour], [HeatingWireOffSpider] się nie włącza\n\nObiera za cel postać z efektem [MosesRedBreathCharge]
814. [[a1c9p3] Pasywka wroga [134202] — tekst klimatyczny] 그녀의 동물적인 직감과 선천적인 전투 센스가 본능적으로 말하고 있다. 저게 뭔지는 몰라도, 당하면 반드시 죽는다고.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134202].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The combination of her animalistic instincts and battle experience is screaming at her in unison:\nWhatever that red thing is, if she can't stop that attack from going off, it <b>will</b> kill.
   PL: Mówi jej to zwierzęca intuicja i wrodzony zmysł walki: nie wiadomo, co to jest, ale kto tym oberwie, zginie na pewno.
815. [[a1c9p3] Pasywka wroga [132601] — nazwa] 고된 전투
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132601].name
   limit: do 40 znaków
   EN: Grueling Battle
   PL: Wyczerpująca Walka
816. [[a1c9p3] Pasywka wroga [132601] — opis] 최대 체력의 20%가 감소한 상태로 전투를 시작\n스테이지 시작 시 3턴간 [ResultReduction] 2 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132601].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [ResultReduction]
   znaczenie tagów: [ResultReduction] = 위력 감소 / Power Down
   EN: Begins battle with 20% missing HP\nFor the first 3 turns of the Encounter, gain 2 [ResultReduction]
   PL: Rozpoczyna walkę z HP pomniejszonym o 20% maks. HP\nNa początku etapu zyskuje na 3 tury: [ResultReduction] 2
817. [[a1c9p3] Pasywka wroga [132601] — tekst klimatyczny] 특색과의 전투는 그를 분명 강하게 만들었을것이다.\n살아남아 그 경험을 양분으로 삼을수만 있다면
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132601].flavor
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Meeting a Color Fixer in battle is doubtless an experience that will elevate his skills to the next level.\nIf he survives this battle, that is.
   PL: Walka z Barwnym Fikserem z pewnością uczyniła go silniejszym.\nOby tylko przeżył i zdołał się tym doświadczeniem nakarmić.
818. [[a1c9p3] Pasywka wroga [132602] — nazwa] 무너져가는 자세
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132602].name
   limit: do 40 znaków
   EN: Crumbling Form
   PL: Rozpadająca się Postawa
819. [[a1c9p3] Pasywka wroga [132602] — opis] [DuelEdge] 수치에 따라 다음 효과를 얻음 (중복 적용)\n- 수치 1당 부여된 대상에게 가하는 피해량 +10%, 받는 피해량 +10%\n- 3 이상이면, 부여된 대상과 합 진행 시 합 위력 +1\n- 5 이상이면, 부여된 대상과 합 진행 시 기본 위력 +1\n- 7 이상이면, 부여된 대상과 합 진행 시 코인 위력 +1\n- 10 이상이면, 부여된 대상과 합 진행 시 최종 위력 +1
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132602].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [DuelEdge]
   znaczenie tagów: [DuelEdge] = 결투 고조 / The Duel Escalates
   EN: Gain the following effects based on the target's [DuelEdge] Stack\n- For every Stack, deal +10% damage against and take -10% damage from the target with [DuelEdge]\n- At 3+ Stack, in a Clash against targets with [DuelEdge], gain Clash Power +1\n- At 5+ Stack, in a Clash against targets with [DuelEdge], gain Base Power +1\n- At 7+ Stack, in a Clash against targets with [DuelEdge], gain Coin Power +1\n- At 10+ Stack, in a Clash against targets with [DuelEdge], gain Final Power +1
   PL: Zależnie od wartości efektu [DuelEdge] zyskuje następujące efekty (kumulują się)\n- Za każdy punkt: obrażenia zadawane celowi z tym efektem +10%, otrzymywane od niego +10%\n- Od 3: w starciu z celem z tym efektem siła starcia +1\n- Od 5: w starciu z celem z tym efektem moc bazowa +1\n- Od 7: w starciu z celem z tym efektem moc monety +1\n- Od 10: w starciu z celem z tym efektem moc końcowa +1
820. [[a1c9p3] Pasywka wroga [132603] — nazwa] 필사의 분전
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132603].name
   limit: do 40 znaków
   EN: Desperate Struggle
   PL: Rozpaczliwa Walka
821. [[a1c9p3] Pasywka wroga [132603] — opis] 엄지 아비가 참전한 이후부터 패시브‘사냥 표식’을 사용하지 않으며, 다음 효과가 추가됨\n- 정신력이 30미만인 경우 정신력이 30으로 회복\n- 턴 시작 시 [SupportProtect] 3 얻음\n<color=#ff6000><mark=#ff000040><b><u>- 속도에 관계없이 합을 할 수 있음\n- 베르길리우스와 우선으로 합을 진행</u></b></mark></color>\n- 엄지 아비가 합에서 승리하면, 해당 공격 종료 시 '콜피 소타니'로 일방 공격 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132603].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [SupportProtect]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense
   EN: After the Thumb Nursefather enters the field, deactivate the "Hunter's Mark" Passive and gain the following effects instead:\n- At less than 30 SP, heal up to 30 SP\n- Turn Start: Gain 3 [SupportProtect]\n<color=#ff6000><mark=#ff000040><b><u>- Can Clash regardless of Speed\n- Prioritize Clashing against Vergilius</u></b></mark></color>\n- When the Thumb Nursefather wins a Clash, and uses an Attack against the target, follow up with "Colpi Sottani" as an Unopposed Attack against the same target (2 times per turn)
   PL: Po dołączeniu Ojca Kciuka do walki przestaje używać pasywki ‘Znak Łowcy’ i zyskuje poniższe efekty\n- Jeśli Poczytalność jest poniżej 30, rośnie do 30\n- Na początku tury zyskuje: [SupportProtect] 3\n<color=#ff6000><mark=#ff000040><b><u>- Może podjąć starcie niezależnie od szybkości\n- W pierwszej kolejności toczy starcie z Vergiliusem</u></b></mark></color>\n- Gdy Ojciec Kciuka wygra starcie, po tym ataku atak jednostronny umiejętnością ‘Colpi Sottani’ (2 razy na turę)
822. [[a1c9p3] Pasywka wroga [132603] — tekst klimatyczny] ‘지금이라면, 죽일 수 있지 않을까.’\n\n잠에 든 스승을 보며, 루치오는 항상 같은 상념에 빠졌다.\n그 생각을 행동으로 옮기지 않는 것은, 이미 학습된 공포와 뒷골목에서 자신을 데려와 준 은혜 때문이었다.\n하지만 쌓여버린 원한이 너무나 깊다. 진심을 다해 명령을 따르겠다 말하면서도 루치오는 다짐했다.\n이 전투가 끝나면 반드시 죽이자. 남은 눈 하나까지 베고 찔러 죽여버리자.\n온몸에 멍이 든 소년의 눈에 처음으로 생기가 돌기 시작했다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132603].flavor
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Maybe I can kill her now. Maybe this is my chance.'\n\nOnce again, the same contemplation comes to seize Lucio as he looms over his master, who lies fast asleep.\nBut this impulse remains an unactioned thought, for he had both fear born from experience and gratitude for his deliverance from the Backstreets.\nYet, his resentment runs too deep. Lucio makes a promise with himself, even as he swears utter fealty without a trace of deception:\n'Once this battle is behind us, I will kill her. I will gouge out her other eye and stab and slash at her, again and again, until she no longer moves.'\nFor the first time, fire burns in the eyes of the boy whose body is covered in bruises.
   PL: ‘Czy teraz nie dałoby się jej zabić?’\n\nPatrząc na śpiącego mistrza, Lucio zawsze grzązł w tej samej myśli.\nNie wcielał jej w czyn z powodu wyuczonego już strachu i długu za to, że zabrano go z Zaułków.\nLecz nagromadzona uraza była zbyt głęboka. Mówiąc, że z całego serca wypełni rozkaz, Lucio przysiągł sobie:\ngdy ta walka się skończy, zabije na pewno. Potnie i przekłuje nawet to jedno pozostałe oko, aż do śmierci.\nW oczach posiniaczonego od stóp do głów chłopca po raz pierwszy zapłonęło życie.
823. [[a1c9p3] Pasywka wroga [132604] — nazwa] 사냥 표식
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132604].name
   limit: do 40 znaków
   EN: Hunter's Mark
   PL: Znak Łowcy
824. [[a1c9p3] Pasywka wroga [132604] — opis] 무작위 적 1명을 지정하여, 속도를 1로 만들고 모든 스킬의 타겟으로 지정한다\n이후 4턴마다 발동한다
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132604].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Randomly select an enemy, reduce their Speed to 1, and target it with all of this unit's Skills\nActivates every 4 turns after the initial activation
   PL: Wyznacza 1 losowego wroga, ustawia mu szybkość na 1 i obiera go za cel wszystkich umiejętności\nPóźniej aktywuje się co 4 tury
825. [[a1c9p3] Pasywka wroga [132606] — nazwa] 듀엘로 디스페라토
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132606].name
   limit: do 40 znaków
   EN: Duello Disperato
   PL: Duello Disperato
826. [[a1c9p3] Pasywka wroga [132606] — opis] 합 종료 시 합을 진행한 대상에게 [DuelEdge] 1 부여\n[DuelEdge]를 가진 대상과 합 진행 시 대상의 [DuelEdge] 수치 1당, 정신력 2 증가 (최대 10)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132606].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [DuelEdge]
   znaczenie tagów: [DuelEdge] = 결투 고조 / The Duel Escalates
   EN: After Clashing, inflict 1 [DuelEdge] against the target this unit Clashed against\nIn a Clash against targets with [DuelEdge], heal 2 SP for every [DuelEdge] Stack on target (max 10)
   PL: Po zakończeniu starcia nakłada na przeciwnika w starciu: [DuelEdge] 1\nW starciu z celem z efektem [DuelEdge] Poczytalność +2 za każdy punkt efektu [DuelEdge] celu (maks. 10)
827. [[a1c9p3] Pasywka wroga [131401] — nazwa] 예지안
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131401].name
   limit: do 40 znaków
   EN: The Eye of Precognition
   PL: Oko Przewidywania
828. [[a1c9p3] Pasywka wroga [131401] — opis] 스테이지 등장 시, [FutureEyeOn] 30 얻음\n[FutureEyeOn] 수치가 0이 되면, [FutureEyeOn]이 [FutureEyeOff]로 변경됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131401].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOn], [FutureEyeOff]
   znaczenie tagów: [FutureEyeOn] = 예지안 / Eye of Precognition; [FutureEyeOff] = 예지안 과열 / Eye of Precognition - Overheat
   EN: When this unit enters the Encounter, gain 30 [FutureEyeOn]\nAt 0 [FutureEyeOn] Stack, convert [FutureEyeOn] to [FutureEyeOff]
   PL: Przy pojawieniu się na etapie zyskuje: [FutureEyeOn] 30\nGdy wartość efektu [FutureEyeOn] spadnie do 0, [FutureEyeOn] zmienia się w: [FutureEyeOff]
829. [[a1c9p3] Pasywka wroga [131401] — tekst klimatyczny] 오딘의 눈이라 불린 이 유물은, 사실 세 갈래로 쪼개진 어떤 유물의 파편 중 하나다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131401].flavor
   limit: do 140 znaków
   EN: This Relic, known as the Eye of Odin, is but a third of a whole Relic that was broken into three parts.
   PL: Ten relikt, zwany Okiem Odyna, to w istocie jeden z trzech odłamków pewnego rozbitego artefaktu.
830. [[a1c9p3] Pasywka wroga [131402] — nazwa] 가속하는 미래
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131402].name
   limit: do 40 znaków
   EN: Accelerating Future
   PL: Przyspieszająca Przyszłość
831. [[a1c9p3] Pasywka wroga [131402] — opis] 합 진행 시 <color=#ff6000><mark=#ff000040><b><u>매 합마다 자신에게 [LookingFuture] 1 부여</u></b></mark></color>\n[LookingFuture]는 턴당 (턴 시작 시 보유한 [FutureEyeOn]/3)까지 얻을 수 있음\n[FutureEyeOn]이 있을 때, <color=#ff6000><mark=#ff000040><b><u>일방공격을 당하거나 합 패배 시 ‘예지’ 스킬 발동</u></b></mark></color>
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131402].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [LookingFuture], [FutureEyeOn]
   znaczenie tagów: [LookingFuture] = 가속하는 미래 / Accelerating Future; [FutureEyeOn] = 예지안 / Eye of Precognition
   EN: In a Clash, <color=#ff6000><mark=#ff000040><b><u>gain 1 [LookingFuture] with every Clash</u></b></mark></color>\nCan gain up to ([FutureEyeOn] Stack at Turn Start / 3) [LookingFuture] per turn\nWhile this unit has [FutureEyeOn], <color=#ff6000><mark=#ff000040><b><u>getting attacked by Unopposed Attacks or losing a Clash activates the "Precognition" Skill</u></b></mark></color>
   PL: W starciu <color=#ff6000><mark=#ff000040><b><u>przy każdym starciu nakłada na siebie: [LookingFuture] 1</u></b></mark></color>\nLimit na turę: [LookingFuture] (wartość [FutureEyeOn] na początku tury / 3)\nDopóki ma efekt [FutureEyeOn], <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ataku jednostronnego lub przegranym starciu aktywuje umiejętność ‘Przewidywanie’</u></b></mark></color>
832. [[a1c9p3] Pasywka wroga [131402] — tekst klimatyczny] “맞대고 부딪힐수록 이 검은 가열되고, 내가 본 미래에 도달할 때까지 가속할 거다.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131402].flavor
   limit: do 140 znaków
   EN: "The more we clash, the hotter my sword will become... and accelerate to bring us to the future I foresaw."
   PL: “Im częściej ten miecz ściera się z twoim, tym bardziej się rozgrzewa i będzie przyspieszał, aż dosięgnie przyszłości, którą widzę.”
833. [[a1c9p3] Pasywka wroga [131408] — nazwa] 과부하
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131408].name
   limit: do 40 znaków
   EN: Overloaded
   PL: Przeciążenie
834. [[a1c9p3] Pasywka wroga [131408] — opis] 다음 조건에 따라 [FutureEyeOn] 감소\n- [LookingFuture]를 얻지 못하면, 매 합마다 [FutureEyeOn] 1 감소\n- 일방 공격을 당할 시 [FutureEyeOn] 1 감소\n- 합 패배 시 [FutureEyeOn] 3 감소
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131408].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOn], [LookingFuture]
   znaczenie tagów: [FutureEyeOn] = 예지안 / Eye of Precognition; [LookingFuture] = 가속하는 미래 / Accelerating Future
   EN: The following causes this unit to lose [FutureEyeOn] Stack:\n- If this unit fails to gain [LookingFuture], lose 1 [FutureEyeOn] with every Clash\n- When this unit is attacked by an Unopposed Attack, lose 1 [FutureEyeOn]\n- On Clash Lose, lose 3 [FutureEyeOn]
   PL: [FutureEyeOn] maleje zgodnie z poniższymi warunkami\n- Bez zyskania efektu [LookingFuture]: przy każdym starciu [FutureEyeOn] -1\n- Po przyjęciu ataku jednostronnego: [FutureEyeOn] -1\n- Po przegranym starciu: [FutureEyeOn] -3
835. [[a1c9p3] Pasywka wroga [131408] — tekst klimatyczny] ‘눈이 지끈거리며 뜨거워지고, 시야가 붉어진다’
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131408].flavor
   limit: do 120 znaków
   EN: 'The eye's heating up, its socket is starting to ache, and my vision is turning red.'
   PL: ‘Oko pulsuje i płonie, a pole widzenia zalewa czerwień.’
836. [[a1c9p3] Pasywka wroga [131405] — nazwa] 팔레르모 스파다
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131405].name
   limit: do 40 znaków
   EN: La Spada di Palermo
   PL: La Spada di Palermo
837. [[a1c9p3] Pasywka wroga [131405] — opis] 메인 타겟의 화상 1당, 보호막에 입히는 피해량 15% 증가 (최대 300%)\n스킬 사용 시 대상의 공격 스킬이 참격 혹은 관통 속성이면, 합 위력 +1\n자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴 [AttackDmgUp] 2 얻음 (턴당 3회)\n자신의 스킬 효과로 크리티컬이 발동되었다면, 정신력 5 회복
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131405].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [AttackDmgUp]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Deal +15% more damage against Shields for every Burn on the main target (max 300%)\nOn Skill Use, if target's Attack Skill is either a Slash or a Pierce Skill, Clash Power +1\nIf this unit's Skill effects triggered [VibrationExplosion], gain 2 [AttackDmgUp] next turn (3 times per turn)\nIf this unit hit Critically with its Skill effects, heal 5 SP
   PL: Za każdy punkt Oparzenia głównego celu obrażenia zadawane Tarczy +15% (maks. 300%)\nPrzy użyciu umiejętności, jeśli umiejętność ataku celu jest typu Cięcie lub Przebicie: siła starcia +1\nJeśli efekt własnej umiejętności wywołał [VibrationExplosion], zyskuje na następną turę: [AttackDmgUp] 2 (3 razy na turę)\nJeśli efekt własnej umiejętności wywołał trafienie krytyczne, odzyskuje 5 pkt Poczytalności
838. [[a1c9p3] Pasywka wroga [131404] — nazwa] 보냐텔리 가문의 수치
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131404].name
   limit: do 50 znaków
   EN: The Shame of Famiglia Bognatelli
   PL: Hańba Rodu Bognatelli
839. [[a1c9p3] Pasywka wroga [131404] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[AccelBullet]이 1 이상이면, [AccelBullet]을 소모하는 스킬의 피해량 +30%, 보호막에 입히는 피해량 +150%\n[AccelBullet] 소모한 수치 1당, [Breath] 4 얻음\n[AccelBullet]을 소모하는 코인을 굴릴 때, 가속탄이 없는 경우에도 공격을 취소하지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131404].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [AccelBullet], [Breath]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [AccelBullet] = 가속탄 / Acceleration Round; [Breath] = 호흡 / Poise
   EN: Take -30% HP, SP damage from [Combustion], [Laceration], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nAt 1+ [AccelBullet], Skills that spend [AccelBullet] deal +30% damage and deal +150% damage against Shields\nGain 4 [Breath] for every [AccelBullet] spent\nWhen flipping a Coin that spends [AccelBullet], does not cancel the attack even if this unit does not have Acceleration Round
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -30%\nJeśli [AccelBullet] wynosi co najmniej 1: obrażenia umiejętności zużywających efekt [AccelBullet] +30%, obrażenia zadawane Tarczy +150%\nZa każdy zużyty punkt efektu [AccelBullet] zyskuje: [Breath] 4\nRzucając monetę zużywającą [AccelBullet], nie przerywa ataku nawet bez Naboju Przyspieszającego
840. [[a1c9p3] Pasywka wroga [131404] — tekst klimatyczny] “팔레르모를 전수 받고, 가보까지 계승 받았음에도 이런 추태를 보이다니.”\n“네가 물려 받은 유물과 검은, 네 불명예스러운 잔향이 배어 있으니 회수하지 않겠다.”\n“언더보스로 승격한지 사흘 만에 파면 당한 건 발렌치나, 네가 유일할 테지.”\n“너는 가문의 수치다. 보냐텔리는 너에게서 사랑을 거두겠다.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131404].flavor
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You were an inheritor of the Palermitan style and a wielder of our family heirloom—you had every privilege one could ever hope for. How dare you embarrass yourself like this?"\n"We'll let you keep the Relic and the sword, for they have been defiled by your dishonorable stench."\n"To be promoted to the station of a Sottocapo, an Underboss... only to be ousted in a mere 3 days. No one else has suffered such pathetic humiliation apart from you, Valencina."\n"You are the shame of our family. La Famiglia Bognatelli withdraws its love from you."
   PL: “Poznałaś styl palermitański, odziedziczyłaś nawet rodową pamiątkę, a mimo to taka żałosna kompromitacja.”\n“Reliktu i miecza, które ci przekazano, nie odbierzemy: przesiąkły już wonią twojej hańby.”\n“Wyrzucona trzy dni po awansie na Underbossa… Chyba tylko tobie mogło się to udać, Valencina.”\n“Jesteś hańbą rodu. Ród Bognatelli odbiera ci swoją miłość.”
841. [[a1c9p3] Pasywka wroga [131409] — nazwa] 신(心) - 발렌치나
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131409].name
   limit: do 40 znaków
   EN: Shin (心) - Valencina
   PL: Shin - Valencina
842. [[a1c9p3] Pasywka wroga [131409] — opis] 피격 시 혹은 ‘엄지 제자 - 루치오’가 전투 불능이 되면, 다음 턴에 [ObsessionAndGreed] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131409].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [ObsessionAndGreed]
   znaczenie tagów: [ObsessionAndGreed] = 신(心) - 발렌치나 / Shin (心) - Valencina
   EN: When hit, or when "The Thumb Apprentice - Lucio" is defeated, gain [ObsessionAndGreed] next turn
   PL: Po przyjęciu ciosu albo gdy ‘Uczeń Kciuka - Lucio’ stanie się niezdolny do walki, zyskuje na następną turę: [ObsessionAndGreed]
843. [[a1c9p3] Pasywka wroga [131409] — tekst klimatyczny] “후… 결국 그 광신도 놈이 짜 놓은 작전대로 들어가서 깽판을 치면 된다는 건데… 이런다고 진짜 티켓이 돌아오는 거 맞아?”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131409].flavor
   limit: do 230 znaków
   EN: "*sigh* Okay. So, you're saying we can get Ticket back by going in and wrecking the place according to that fanatic's plan... Is this really going to bring Ticket back to us?"
   PL: “Uff… Czyli koniec końców mam wejść tak, jak to uknuł ten fanatyczny gnojek, i narobić bajzlu… Ale czy od tego ten bilet naprawdę do mnie wróci?”
844. [[a1c9p3] Pasywka wroga [131406] — nazwa] 루치오. 이 쓸모없는 것
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131406].name
   limit: do 50 znaków
   EN: Lucio, you useless little shit!
   PL: Lucio, ty bezużyteczny śmieciu
845. [[a1c9p3] Pasywka wroga [131406] — opis] ‘엄지 제자 - 루치오’가 전투 불능이 되면, 패시브 ‘사냥 시간’이 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131406].desc
   limit: do 120 znaków
   EN: When "The Thumb Apprentice - Lucio" is defeated, activate "Time to Hunt" Passive
   PL: Gdy ‘Uczeń Kciuka - Lucio’ stanie się niezdolny do walki, aktywuje się pasywka ‘Godzina Łowów’
846. [[a1c9p3] Pasywka wroga [131410] — nazwa] 사냥 시간
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131410].name
   limit: do 40 znaków
   EN: Time to Hunt
   PL: Godzina Łowów
847. [[a1c9p3] Pasywka wroga [131410] — opis] 턴 시작 시 흐트러짐 상태면 흐트러짐을 해제\n\n무작위 수감자 1명을 지정하여, [TeachersPrey]을 부여\n- 이후 4턴마다 1번씩 발동\n- 스킬 ‘처분’으로 대상을 처치할 시 다음 턴에 다시 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131410].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [TeachersPrey]
   znaczenie tagów: [TeachersPrey] = 사냥 표적 / Game Target
   EN: Turn Start: If this unit is Staggered, recover from Stagger\n\nSelect a random Sinner and inflict [TeachersPrey]\n- Activates every 4 turns after the initial activation\n- If this unit kills the target with the Skill "Disposal," activate it again next turn
   PL: Na początku tury, w stanie przełamania, wychodzi z niego\n\nWyznacza 1 losowego Grzesznika i nakłada na niego: [TeachersPrey]\n- Później aktywuje się co 4 tury\n- Jeśli umiejętność ‘Usunięcie’ zabije cel, w następnej turze aktywuje się ponownie
848. [[a1c9p3] Pasywka wroga [131410] — tekst klimatyczny] 팔레르모는 보냐텔리 가문의 성향을 그대로 빼닮은 검술이다.\n하나의 사냥감을 집요하게 노려, 사냥하고 해체한다. 은밀함은 배제한다. 명예롭고 당당하게, 모두의 시선 앞에서 상대를 죽인다.\n그 화려한 검술은 수많은 영예를 낳았고, 보냐텔리 가문을 뒷골목의 7대 명문가로 만들었다.\n팔레르모를 완전히 터득한 발렌치나는 연기전쟁에서 수많은 장교와 베테랑 병사들의 목을 떨구며 연기전쟁의 영웅 중 한 명이 되었다.\n하지만 누가 예상이나 했을까. 그 명성이 그녀의 발목을 잡을 줄이야.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131410].flavor
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Palermitan Style has much in common with the originator of the sword technique—La Famiglia Bognatelli.\nBoth the Famiglia and the sword style are renowned for relentlessly focusing on a single prey during a hunt, which is concluded with a Coup de Grâce that may as well be called a dissection. These executions are not carried out in the shadows, but instead, proudly put on display for all to behold.\nThe spectacular and formidable sword style has granted the Famiglia much honor and prestige, eventually securing them a place among the Sette Famiglie of the Backstreets.\nValencina, a master of the Palermitan Style, used it to hunt and execute many officers and so-called battle-hardened soldiers during the Smoke War, becoming a veritable "War Hero."\nIronically, no one could have imagined her fall would sink as low as her fame once soared.
   PL: Styl palermitański to szermierka, która jak w lustrze odbija charakter rodu Bognatelli.\nUparcie bierze na cel jedną zdobycz, poluje na nią i rozbiera ją na części. Skrytość jest wykluczona. Przeciwnika zabija się z honorem i z podniesionym czołem, na oczach wszystkich.\nTa widowiskowa sztuka miecza zrodziła niezliczone zaszczyty i uczyniła Bognatellich jednym z siedmiu wielkich rodów Zaułków.\nValencina, która opanowała styl palermitański do perfekcji, w Wojnie Dymnej ścięła głowy wielu oficerom i weteranom i stała się jednym z jej bohaterów.\nLecz kto mógł przewidzieć, że ta właśnie sława podetnie jej nogi.
849. [[a1c9p3] Pasywka wroga [134501] — nazwa] 제 모든 신체 요소는 이미 티비아에
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134501].name
   (powtórzenie elementu 751 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [[a1c9p3] Pasywka wroga [134501] — opis] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻음 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134501].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [Burst], [Sinking], [Laceration], [CrimsonTakeDamageUp], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Laceration] = 출혈 / Bleed; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Vibration], [Burst], [Sinking] -30%\nObrażenia otrzymywane od efektu [Laceration] -50%\n\nNa początku tury, w stanie przełamania, wychodzi z niego. Następnie zyskuje: [CrimsonTakeDamageUp] 2 (1 raz na walkę)\n\nNa koniec tury za każde 4 punkty efektu [Combustion] na sobie zyskuje na następną turę: [DefenseDown] 1 (maks. 15)
851. [[a1c9p3] Pasywka wroga [134501] — tekst klimatyczny] 거미집의 존재 이유이자, 손가락이 그토록 기다려 온 걸작이 곧 완성될 것 같군요.\n황금가지는 흥미로운 물건이지만, 사실 작품을 완성하는 데 필요한 재료는 아니었답니다.\n림버스 컴퍼니라는 회사를 적으로 돌리면서까지 가져온 이유는 여전히 모르겠지만… \n결과가 확실하니 이 난잡한 과정도 납득할 수 밖에 없네요.\n이 모든 상황은 뤼엔… 아니, 그자가 신봉하는 신이 원한 것.\n신이라 불리는 존재의 사랑을 한몸에 받는다면, 그것은 과연 축복일까요, 아니면 저주일까요. 후훗.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134501].flavor
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Soon, the masterpiece shall be completed—the raison d'être of the House of Spiders.\nThe Golden Boughs are... interesting objet, to be sure, but the fact remains that they are not essential to the perfection of the masterpiece.\nI doubt if it was truly necessary to seize them and risk making an enemy out of Limbus Company... although I do admit these sloppy dance steps did, in the end, come together to form a rather acceptable finale.\nIn any case, this series of circumstances we find ourselves in was Rien's desire—or more precisely, the pleasure of the so-called god he puts his faith in.\nOne must wonder, however... Is it a blessing or a curse to be so compellingly <i>loved</i> by such a thing referred to as "god"? Fuhuhu...
   PL: Wygląda na to, że racja istnienia Domu Pająków, arcydzieło, którego Palce tak długo wyczekiwały, wkrótce będzie gotowe.\nZłota Gałąź to ciekawy przedmiot, choć prawdę mówiąc, wcale nie była materiałem potrzebnym do ukończenia dzieła.\nWciąż nie pojmuję, po co ją sprowadzono, nawet za cenę zrobienia sobie wroga z firmy Limbus Company… \nAle skoro wynik jest pewny, trudno nie przystać i na ten chaotyczny proces.\nTego wszystkiego chciał Rien… a nie, bóg, którego ten człowiek wyznaje.\nCzy być skąpanym w całej miłości istoty zwanej bogiem to błogosławieństwo, czy może klątwa? Hu, hu.
852. [[a1c9p3] Pasywka wroga [134502] — nazwa] 신체파
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134502].name
   (powtórzenie elementu 780 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
853. [[a1c9p3] Pasywka wroga [134502] — opis] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 공격 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134502].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [ResultEnhancement]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains positive effect simultaneously, heal 4 SP at Attack End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (once per turn)
   PL: Gdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, po ataku odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [ResultEnhancement] 1 (1 raz na turę)
854. [[a1c9p3] Pasywka wroga [134506] — nazwa] 제자의 전시를 잠시 감상해 볼까요
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134506].name
   (powtórzenie elementu 763 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
855. [[a1c9p3] Pasywka wroga [134506] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134506].desc
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
856. [[a1c9p3] Pasywka wroga [134509] — nazwa] 좋은 소재는 좋은 육체로부터
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134509].name
   limit: do 60 znaków
   EN: Healthy Corpus Leads to Healthy Ingredient
   PL: Dobry Materiał Bierze się z Dobrego Ciała
857. [[a1c9p3] Pasywka wroga [134509] — opis] 이 캐릭터는 레벨이 가장 높은 수감자 및 조력자에게 가하는 피해량이 150% 증가하고 우선 공격함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134509].desc
   limit: do 150 znaków
   EN: This unit deals +150% damage to the Sinner and Assist Unit with the highest level and prioritizes attacking them
   PL: Obrażenia zadawane Grzesznikowi i jednostce wsparcia o najwyższym poziomie +150%; atakuje ich w pierwszej kolejności
858. [[a1c9p3] Pasywka wroga [134509] — tekst klimatyczny] “하지만 예술적인 감각이 어느 정도 무르익었다면, 가장 뛰어난 신체를 먼저 노리는 게 좋답니다.”\n“좋은 신체에서 떨어진 살점과 뼛조각을 베이스로, 작품의 스케일을 크게 잡을 수 있거든요.”\n“기대되지 않나요, 알비나?”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134509].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "But once you have reached a certain level of mastery, it is best to aim for the most robust corpus among your ingredients."\n"You see, a healthy corpus may provide ample pieces of muscles and bones to broaden the scope and scale of the artwork."\n"Such exciting prospects, yes, dear Albina?"
   PL: “Ale gdy artystyczne wyczucie już trochę dojrzeje, najlepiej w pierwszej kolejności celować w najwspanialsze ciało.”\n“Skrawki mięsa i odłamki kości z dobrego ciała dają bazę, na której można rozbudować skalę dzieła.”\n“Czyż nie budzi to w tobie niecierpliwości, Albina?”
859. [[a1c9p3] Pasywka wroga [134510] — nazwa] 일생의 작품 티비아
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134510].name
   (powtórzenie elementu 758 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [[a1c9p3] Pasywka wroga [134510] — opis] 턴 종료시 [HumanBoneTheRings]가 206이고 [HumanBloodTheRings]가 5면 각각 수치만큼 감소하고 [MineTheRings] 1 얻음\n\n턴 시작시 [MineTheRings]가 있으면, 이번 턴에 강력한 공격 사용\n\n강력한 공격 사용 전에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음</u></b></mark></color> (스킬당 1회. 턴당 최대 3회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134510].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [HumanBoneTheRings], [HumanBloodTheRings], [MineTheRings], [PlusCoinValueDown], [ResultReduction]
   znaczenie tagów: [HumanBoneTheRings] = 생체 재료(뼈) / Corpus Ingredient (Bones); [HumanBloodTheRings] = 생체 재료(피) / Corpus Ingredient (Blood); [MineTheRings] = 작품명: 티비아 / Artwork: Tibia; [PlusCoinValueDown] = 더하기 코인 약화 / Plus Coin Drop; [ResultReduction] = 위력 감소 / Power Down
   EN: Turn End: At 206 [HumanBoneTheRings] and 5 [HumanBloodTheRings], reduce Stack of each effect equal to those numbers and gain 1 [MineTheRings]\n\nTurn Start: If this unit has [MineTheRings], use a powerful attack this turn\n\n<color=#ff6000><mark=#ff000040><b><u>When hit by an Attack Skill before using the powerful attack, gain 1 [PlusCoinValueDown] and 1 [ResultReduction]</u></b></mark></color> (once per Skill; max 3 times per turn)
   PL: Jeśli na koniec tury [HumanBoneTheRings] wynosi 206, a [HumanBloodTheRings] 5: obie wartości maleją o te liczby i zyskuje: [MineTheRings] 1\n\nJeśli na początku tury ma efekt [MineTheRings], w tej turze używa potężnego ataku\n\nPrzed użyciem potężnego ataku <color=#ff6000><mark=#ff000040><b><u>po przyjęciu ciosu umiejętnością ataku zyskuje: [PlusCoinValueDown] 1, [ResultReduction] 1</u></b></mark></color> (1 raz na umiejętność, maks. 3 razy na turę)
861. [[a1c9p3] Pasywka wroga [134510] — tekst klimatyczny] 자신의 모든 육체를 쏟아붓고 깎아내어 완성한 역작, 티비아
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134510].flavor
   (powtórzenie elementu 760 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
862. [[a1c9p3] Pasywka wroga [134604] — nazwa] 갤러리에서는 갤러리만의 감상 규칙이 있는 법
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134604].name
   (powtórzenie elementu 784 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [[a1c9p3] Pasywka wroga [134604] — opis] 자신에게 [SupportProtect]가 있으면, <color=#ff6000><mark=#ff000040><b><u>합 시작 시 [SupportProtect] 1 감소</u></b></mark></color> (스킬당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134604].desc
   (powtórzenie elementu 764 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [[a1c9p3] Pasywka wroga [134605] — nazwa] 재료선정
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134605].name
   limit: do 40 znaków
   EN: Ingredient Selection
   PL: Dobór Materiału
865. [[a1c9p3] Pasywka wroga [134605] — opis] 이 캐릭터는 레벨이 가장 낮은 수감자 및 조력자를 우선 공격함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134605].desc
   limit: do 120 znaków
   EN: This character prioritizes attacking the Sinner and Assist Unit with the lowest level
   PL: Ta postać w pierwszej kolejności atakuje Grzesznika i jednostkę wsparcia o najniższym poziomie
866. [[a1c9p3] Pasywka wroga [134605] — tekst klimatyczny] “제일 약한 사람의 근육과 뼈부터 꺼내야겠어.”\n“보잘것없는 재료일 테지만, 그렇게 하나씩 작품을 만들고 전시하다 보면 더 좋은 재료도 얻을 수 있을 거야.”\n“기대되지 않니, 파시아?”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134605].flavor
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I'll harvest the muscles and bones of the weakest one first."\n"The ingredients might not cut it, but I'll be able to harvest better ones as I craft and display more artworks."\n"What an exciting prospect, right, dear Fascia?"
   PL: “Zacznę od wyjęcia mięśni i kości najsłabszego.”\n“Pewnie będzie z tego marny materiał, ale jak tak krok po kroku będziemy tworzyć i wystawiać dzieła, zdobędziemy też lepszy.”\n“Nie możesz się doczekać, co, Fascia?”
867. [[a1c9p3] Pasywka wroga [132218] — nazwa] 132218
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132218].name
   limit: do 40 znaków
   EN: 132218
   PL: 132218
868. [[a1c9p3] Pasywka wroga [132218] — opis] (미사용 패시브)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132218].desc
   limit: do 120 znaków
   EN: (미사용 패시브)
   PL: (Nieużywana pasywka)
869. [[a1c9p3] Pasywka wroga [132214] — nazwa] 미래 잔상
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132214].name
   limit: do 40 znaków
   EN: Afterimage of the Future
   PL: Powidok Przyszłości
870. [[a1c9p3] Pasywka wroga [132214] — opis] 특정 턴마다 '확정된 상대' 스킬 사용\n<color=#ff6000><mark=#ff000040><b><u>공격 대상으로 지정된 대상만 해당 스킬에 합 가능</u></b></mark></color>\n\n자신의 '확정된 상대' 스킬이 합에서 패배하면, 36 ~ 60의 고정 피해 받음\n\n전투 종료시 자신이 이번 턴에 사용한 <color=#ff6000><mark=#ff000040><b><u>모든 '확정된 상대' 스킬이 합에서 패배</u></b></mark></color>했다면, 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132214].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Every few turns, use the "Destinated Opponent" Skill\n<color=#ff6000><mark=#ff000040><b><u>Only the target of this unit's attack can Clash with the said Skill Slot</u></b></mark></color>\n\nIf this unit's "Destinated Opponent" Skill loses a Clash, take 36 ~ 60 fixed damage\n\nCombat End: <color=#ff6000><mark=#ff000040><b><u>If every "Destinated Opponent" Skill this unit used in this turn lost a Clash</u></b></mark></color>, gain 1 [Vulnerable] next turn
   PL: W określonych turach używa umiejętności ‘Przesądzony Przeciwnik’\n<color=#ff6000><mark=#ff000040><b><u>Starcie z tą umiejętnością może podjąć tylko cel wskazany do ataku</u></b></mark></color>\n\nJeśli własna umiejętność ‘Przesądzony Przeciwnik’ przegra starcie, otrzymuje 36 ~ 60 stałych obrażeń\n\nJeśli na koniec walki <color=#ff6000><mark=#ff000040><b><u>wszystkie umiejętności ‘Przesądzony Przeciwnik’ przegrały starcia</u></b></mark></color> spośród użytych w tej turze, zyskuje na następną turę: [Vulnerable] 1
871. [[a1c9p3] Pasywka wroga [132217] — nazwa] 132217
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132217].name
   limit: do 40 znaków
   EN: 132217
   PL: 132217
872. [[a1c9p3] Pasywka wroga [132217] — opis] (미사용 패시브)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132217].desc
   (powtórzenie elementu 868 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
873. [[a1c9p3] Pasywka wroga [132219] — nazwa] 천살성상[天殺星傷]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132219].name
   limit: do 50 znaków
   EN: Tiansha Star's Bladewound [天殺星傷]
   PL: Rana Gwiazdy Niebobójczej
874. [[a1c9p3] Pasywka wroga [132219] — opis] 스테이지 시작시, [LvDownLittleFingerBossTwo], [TimeEntangleUnstable] 4 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132219].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LvDownLittleFingerBossTwo], [TimeEntangleUnstable]
   znaczenie tagów: [LvDownLittleFingerBossTwo] = 천살성상[天殺星傷] / Tiansha Star's Bladewound [天殺星傷]; [TimeEntangleUnstable] = 폭주 - 잔상 얽힘 / Paroxysm - Afterimage Entanglement
   EN: Encounter Start: Gain [LvDownLittleFingerBossTwo] and 4 [TimeEntangleUnstable]
   PL: Na początku etapu zyskuje: [LvDownLittleFingerBossTwo], [TimeEntangleUnstable] 4
875. [[a1c9p3] Pasywka wroga [132222] — nazwa] 새벽에서 황혼까지
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132222].name
   limit: do 40 znaków
   EN: From Dawn till Dusk
   PL: Od Świtu do Zmierzchu
876. [[a1c9p3] Pasywka wroga [132222] — opis] 턴 시작시 정신력이 0 이상이면, [SojiAbiAgeFuture] 1 얻음\n0보다 높은 정신력 2당, [SojiAbiAgeFuture] 1 얻음\n\n턴 시작시 정신력이 0 미만이면, [SojiAbiAgePast] 1 얻음\n0보다 낮은 정신력 2당, [SojiAbiAgePast] 1 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132222].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [SojiAbiAgeFuture], [SojiAbiAgePast]
   znaczenie tagów: [SojiAbiAgeFuture] = 순행 - 연민 / Forward Flow - Compassion; [SojiAbiAgePast] = 역행 - 미움 / Backward Flow - Bitterness
   EN: Turn Start: At 0+ SP, gain 1 [SojiAbiAgeFuture]\nGain 1 [SojiAbiAgeFuture] for every 2 SP above 0\n\nTurn Start: At less than 0 SP, gain 1 [SojiAbiAgePast]\nGain 1 [SojiAbiAgePast] for every 2 SP below 0
   PL: Jeśli na początku tury Poczytalność wynosi co najmniej 0, zyskuje: [SojiAbiAgeFuture] 1\nZa każde 2 pkt Poczytalności powyżej 0 zyskuje: [SojiAbiAgeFuture] 1\n\nJeśli na początku tury Poczytalność jest poniżej 0, zyskuje: [SojiAbiAgePast] 1\nZa każde 2 pkt Poczytalności poniżej 0 zyskuje: [SojiAbiAgePast] 1
877. [[a1c9p3] Pasywka wroga [132222] — tekst klimatyczny] 과거와 현재, 미래가 하나로 겹쳐지며 시간의 구분은 의미를 잃고, 어린 시절이든 세월을 보낸 어느 시점이든, 모든 때는 한곳으로 불려 와진다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132222].flavor
   limit: do 290 znaków
   EN: The past, the present, the future—the myriad moments converge together, rendering the distinction of time meaningless. Youthful and aged selves alike are pulled into the here and now from every point along the continuum of time.
   PL: Przeszłość, teraźniejszość i przyszłość nakładają się w jedno, podziały czasu tracą sens, a dzieciństwo i każda chwila przeżytych lat zostają przywołane w jedno miejsce.
878. [[a1c9p3] Pasywka wroga [132223] — nazwa] 시공간 잔상 분열
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132223].name
   limit: do 50 znaków
   EN: Spacetime Afterimage Collapse
   PL: Rozpad Czasoprzestrzennego Powidoku
879. [[a1c9p3] Pasywka wroga [132223] — opis] 턴 종료시, 이번 턴 시작시와의 정신력 차이 5당 [TimeEntangleUnstable] 1 증가 (턴당 최대 5 증가)\n누적으로 피해 100을 받을 때마다 [TimeEntangleUnstable] 1 감소 (보호막 피해 포함)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132223].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [TimeEntangleUnstable]
   znaczenie tagów: [TimeEntangleUnstable] = 폭주 - 잔상 얽힘 / Paroxysm - Afterimage Entanglement
   EN: Turn End: Gain 1 [TimeEntangleUnstable] for every 5 SP difference between this unit's current SP and SP at Turn Start (max 5 per turn)\n\nFor every 100 damage taken cumulatively, lose 1 [TimeEntangleUnstable] (including Shield damage)
   PL: Na koniec tury za każde 5 pkt różnicy Poczytalności względem początku tury: [TimeEntangleUnstable] +1 (maks. +5 na turę)\nZa każde 100 łącznie otrzymanych obrażeń: [TimeEntangleUnstable] -1 (wliczając obrażenia Tarczy)
880. [[a1c9p3] Pasywka wroga [132223] — tekst klimatyczny] ‘나를 감싼 잔상들이 한 꺼풀씩 벗겨질 때마다 상실과 후련함이 동시에 찾아와’
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132223].flavor
   limit: do 190 znaków
   EN: 'The afterimages that have long wrapped me in their folds are stripped away, layer by layer... and I am left standing in both loss and liberation.'
   PL: ‘Gdy oblepiające mnie powidoki opadają warstwa po warstwie, poczucie straty i ulga przychodzą naraz.’
881. [[a1c9p3] Pasywka wroga [133701] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133701].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
882. [[a1c9p3] Pasywka wroga [133701] — opis] 스테이지 시작 시, 최대 체력의 20%만큼 보호막 얻음 (이번 전투 동안 유지)\n\n턴 시작 시\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- 무작위 적에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함 (특정 패턴 제외)\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133701].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [IndexPrescript_Base_2nd], [IndexPrescriptTargetToPersonality], [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_Base_2nd] = 지령 / Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Encounter Start: Gain Shield equal to 20% of max HP (remains throughout this Encounter)\n\nTurn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- Inflict [IndexPrescriptTargetToPersonality] to a random enemy and prioritize attacking that enemy (excluding certain pattern)\n\nDeal +2.5% damage to [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage to all targets instead
   PL: Na początku etapu zyskuje Tarczę równą 20% maks. HP (trwa do końca tej walki)\n\nNa początku tury\n- Zależnie od etapu efektu [UnlockBuff_Base] zyskuje: [IndexPrescript_Base_2nd]\n- Nakłada na losowego wroga [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności (poza częścią wzorców)\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%
883. [[a1c9p3] Pasywka wroga [133702] — nazwa] 지령 수행
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133702].name
   limit: do 40 znaków
   EN: Undertake Prescript
   PL: Wykonanie Nakazu
884. [[a1c9p3] Pasywka wroga [133702] — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 15 회복, ([UnlockBuff_Base] 단계+1)만큼 [BlessingOfIndexPrescriptEnemy] 얻음 (턴당 1회)\n\n이번 턴에 [IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [PressureOfPrescript] 1, [KarmaOfIndexStudent] 10 얻음\n- [UnlockBuff_Base] 단계가 2 미만이면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음\n- [BlessingOfIndexPrescriptEnemy]가 9면, [KarmaOfIndexStudent]를 얻지 않음\n\n- [PressureOfPrescript]을 얻을 때마다 그 수치만큼 [EsteemNeeds]를 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133702].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescript_Base_2nd], [UnlockBuff_Base], [BlessingOfIndexPrescriptEnemy], [PressureOfPrescript], [KarmaOfIndexStudent], [EsteemNeeds]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [UnlockBuff_Base] = 해금 / Unlock; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [PressureOfPrescript] = 압박감 / Onus; [KarmaOfIndexStudent] = 카르마 / Karmic Consequence; [EsteemNeeds] = 인정 욕구 / Desire for Acknowledgement
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 15 SP and gain [BlessingOfIndexPrescriptEnemy] by ([UnlockBuff_Base] stage + 1) (once per turn)\n\nTurn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 1 [PressureOfPrescript] and 10 [KarmaOfIndexStudent]\n- If this unit's [UnlockBuff_Base] stage is below 2, gain 1 [BlessingOfIndexPrescriptEnemy]\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexStudent]\n\n- Gain [EsteemNeeds] equal to [PressureOfPrescript] gained every time this unit gains [PressureOfPrescript]
   PL: Jeśli w tej turze wykonano efekt [IndexPrescript_Base_2nd],\nna koniec tury odzyskuje 15 pkt Poczytalności i zyskuje efekt [BlessingOfIndexPrescriptEnemy] równy (etap efektu [UnlockBuff_Base] + 1) (1 raz na turę)\n\nJeśli w tej turze nie wykonano efektu [IndexPrescript_Base_2nd],\nna koniec tury zyskuje: [PressureOfPrescript] 1, [KarmaOfIndexStudent] 10\n- Jeśli etap efektu [UnlockBuff_Base] jest niższy niż 2, na koniec tury zyskuje: [BlessingOfIndexPrescriptEnemy] 1\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, nie zyskuje efektu [KarmaOfIndexStudent]\n\n- Przy każdym zdobyciu efektu [PressureOfPrescript] zyskuje efekt [EsteemNeeds] o tej samej wartości
885. [[a1c9p3] Pasywka wroga [133703] — nazwa] 해금
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133703].name
   limit: do 40 znaków
   EN: Unlock
   PL: Odblokowanie
886. [[a1c9p3] Pasywka wroga [133703] — opis] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 6/9거나 체력이 80%/60% 이하면,\n- [UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- 보유한 [PressureOfPrescript] 전부 소모, 흐트러짐 해제\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 6/9 미만이면, 6/9로 변경\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음\n\n강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +10
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133703].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [UnlockBuff_2], [UnlockBuff_3], [PressureOfPrescript], [UnlockBuff_Base], [KarmaOfIndexStudent], [DefenseDown]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_2] = 해금 - II / Unlock - II; [UnlockBuff_3] = 해금 - III / Unlock - III; [PressureOfPrescript] = 압박감 / Onus; [UnlockBuff_Base] = 해금 / Unlock; [KarmaOfIndexStudent] = 카르마 / Karmic Consequence; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn End: At 6/9 [BlessingOfIndexPrescriptEnemy] or at 80%-/60%- HP,\n- Gain [UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- Consume all [PressureOfPrescript] and recover from Stagger\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 6/9 if this unit had less than 6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] gained\n\nMin & Max Speed +10 in the turn this unit uses its powerful attack
   PL: Jeśli na koniec tury [BlessingOfIndexPrescriptEnemy] wynosi 6/9 lub HP spadło do 80%/60% lub mniej:\n- Zyskuje: [UnlockBuff_2]/[UnlockBuff_3]\n- Poczytalność rośnie do 45\n- Zużywa cały posiadany [PressureOfPrescript] i wychodzi z przełamania\n\nPrzy zdobyciu efektu [UnlockBuff_Base] przez warunek HP\n- Zyskuje efekt [KarmaOfIndexStudent] równy (przyrost Poczytalności/15)\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 6/9, zmienia się na 6/9\nZa każdy punkt przyrostu na początku następnej tury zyskuje: [DefenseDown] 1, [KarmaOfIndexStudent] 2\n\nW turach z potężnym atakiem minimalna i maksymalna szybkość +10
887. [[a1c9p3] Pasywka wroga [133704] — nazwa] 개화 E.G.O::대행
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133704].name
   limit: do 50 znaków
   EN: Effloresced E.G.O::Procuration
   PL: Rozkwitłe E.G.O::Pełnomocnictwo
888. [[a1c9p3] Pasywka wroga [133704] — opis] 이번 전투 동안 개화[TabExplain] E.G.O::대행 상태로 전투를 진행함\n- 스테이지 시작 시, [UnlockBuff_1], [BlessingOfIndexPrescriptEnemy] 3 얻음\n- 해당 상태 동안 내성 변경, [Blandishment_Enemy] 얻음\n- 정신력이 0 미만으로 내려가지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133704].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [UnlockBuff_1], [BlessingOfIndexPrescriptEnemy], [Blandishment_Enemy]
   znaczenie tagów: [UnlockBuff_1] = 해금 - I / Unlock - I; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [Blandishment_Enemy] = 당연한 믿음 / Faith Beyond Question
   EN: For this Encounter, maintain Effloresced[TabExplain] E.G.O::Procuration state\n- Encounter Start: Gain [UnlockBuff_1] and 3 [BlessingOfIndexPrescriptEnemy]\n- Gain [Blandishment_Enemy] and a different set of Resistance values while in this state\n- SP does not drop below 0
   PL: Przez tę walkę działa w stanie Rozkwitłe[TabExplain] E.G.O::Pełnomocnictwo\n- Na początku etapu zyskuje: [UnlockBuff_1], [BlessingOfIndexPrescriptEnemy] 3\n- W tym stanie zmieniają się odporności i zyskuje: [Blandishment_Enemy]\n- Poczytalność nie spada poniżej 0
889. [[a1c9p3] Pasywka wroga [133705] — nazwa] 몰입
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133705].name
   limit: do 40 znaków
   EN: Concentration
   PL: Zatopienie
890. [[a1c9p3] Pasywka wroga [133705] — opis] [UnlockBuff_3]을 얻으면 다음 효과 적용\n- [Blandishment_Shin_Enemy], 최대 체력의 50%만큼 보호막 얻음 (이번 전투 동안 유지)\n- [PressureOfPrescript]이 [PressureOfPrescript_2nd]으로 변경되고, 최대로 증가\n- 턴 시작 시 [PressureOfPrescript_2nd] 1 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133705].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_3], [Blandishment_Shin_Enemy], [PressureOfPrescript], [PressureOfPrescript_2nd]
   znaczenie tagów: [UnlockBuff_3] = 해금 - III / Unlock - III; [Blandishment_Shin_Enemy] = 신(心) - 소라 / Shin (心) - Sora; [PressureOfPrescript] = 압박감 / Onus; [PressureOfPrescript_2nd] = 극심한 압박감 / Extreme Onus
   EN: At [UnlockBuff_3], apply the following effects:\n- [Blandishment_Shin_Enemy], gain Shield equal to 50% of max HP (lasts for the rest of this Encounter)\n- Intensify [PressureOfPrescript] to [PressureOfPrescript_2nd] and max out its Stack\n- Turn Start: Gain 1 [PressureOfPrescript_2nd]
   PL: Po zyskaniu efektu [UnlockBuff_3] działają poniższe efekty\n- Zyskuje: [Blandishment_Shin_Enemy] i Tarczę równą 50% maks. HP (trwa do końca tej walki)\n- Następuje zmiana efektu [PressureOfPrescript]; nowy efekt: [PressureOfPrescript_2nd] (maksymalna wartość)\n- Na początku tury zyskuje: [PressureOfPrescript_2nd] 1
891. [[a1c9p3] Pasywka wroga [133801] — nazwa] 정검[整劍]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133801].name
   limit: do 40 znaków
   EN: The Orthodox Blade [整劍]
   PL: Ortodoksyjne Ostrze
892. [[a1c9p3] Pasywka wroga [133801] — opis] 스테이지 시작시 [DicipleLittleFinger] 50을 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DicipleLittleFinger]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: Encounter Start: gain 50 [DicipleLittleFinger]
   PL: Na początku etapu zyskuje: [DicipleLittleFinger] 50
893. [[a1c9p3] Pasywka wroga [133802] — nazwa] 별의 이름을 받기 위한 수행
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133802].name
   limit: do 60 znaków
   EN: Training to Inherit the Name of a Star
   PL: Trening, by odziedziczyć imię gwiazdy
894. [[a1c9p3] Pasywka wroga [133802] — opis] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (해당 피해로는 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133802].desc
   limit: do 180 znaków
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target (cannot be Staggered due to this damage)
   PL: Po zakończeniu umiejętności ataku zadaje każdemu celowi obrażenia od Cięcia równe (liczba monet Cięcia z trafieniem krytycznym x 10) (te obrażenia nie przełamują)
895. [[a1c9p3] Pasywka wroga [133803] — nazwa] 정신일도
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133803].name
   limit: do 40 znaków
   EN: Singular Focus of the Mind
   PL: Umysł Skupiony w Jednym
896. [[a1c9p3] Pasywka wroga [133803] — opis] [Breath] 위력이 최대 25로 제한됨\n25를 초과하여 얻는 [Breath] 위력은 [DicipleLittleFinger]로 전환됨\n\n[DicipleLittleFinger]가 감소할 때마다 그 수치만큼 [Fugacious]을 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133803].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [DicipleLittleFinger], [Fugacious]
   znaczenie tagów: [Breath] = 호흡 / Poise; [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade; [Fugacious] = 검의 길 / Way of the Blade
   EN: This unit's [Breath] Potency is capped at 25\nAny excess [Breath] Potency gained past 25 will be converted to [DicipleLittleFinger]\n\nGain [Fugacious] equal to [DicipleLittleFinger] lost every time this unit loses [DicipleLittleFinger] Stack
   PL: Moc efektu [Breath] ograniczona do 25\nNadwyżka mocy efektu [Breath] ponad 25 zamienia się w efekt [DicipleLittleFinger]\n\nPrzy każdym spadku efektu [DicipleLittleFinger] zyskuje efekt [Fugacious] o tej samej wartości
897. [[a1c9p3] Pasywka wroga [133804] — nazwa] 정념[靜念]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133804].name
   limit: do 40 znaków
   EN: Tranquility [靜念]
   PL: Spokój Ducha
898. [[a1c9p3] Pasywka wroga [133804] — opis] 자신에게 [DicipleLittleFinger]가 있으면 아래 효과 적용\n- 정신력이 0 미만으로 감소하지 않음. 0 미만이었으면 0이 됨\n- 받는 정신력 피해가 우울 피해로 전환됨 (기본 정신력 증감조건 제외)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133804].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [DicipleLittleFinger]
   znaczenie tagów: [DicipleLittleFinger] = 월하청도 / Moonlit Azure Blade
   EN: If this unit has [DicipleLittleFinger], gain the following effects:\n- SP does not drop below 0; if it was below 0, recover to 0\n- Convert any SP damage taken into Gloom damage (save for SP changes due to "Base factors increasing/decreasing Sanity")
   PL: Jeśli ma efekt [DicipleLittleFinger], działają poniższe efekty\n- Poczytalność nie spada poniżej 0. Jeśli była poniżej 0, wynosi 0\n- Otrzymywane obrażenia Poczytalności zamieniają się w obrażenia od Przygnębienia (z wyjątkiem bazowych warunków zmiany Poczytalności)
899. [[a1c9p3] Pasywka wroga [133805] — nazwa] 은혜
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133805].name
   limit: do 40 znaków
   EN: Grace
   PL: Łaska
900. [[a1c9p3] Pasywka wroga [133805] — opis] 료슈 외 대상과 합을 진행할 때, 합 위력 -2\n료슈 외 대상에게 받는 피해량 -20%
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133805].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In a Clash against targets that aren't Ryōshū, Clash Power -2\nTake -20% damage from targets other than Ryōshū
   PL: W starciu z celem innym niż Ryōshū siła starcia -2\nObrażenia otrzymywane od celów innych niż Ryōshū -20%
901. [[a1c9p3] Pasywka wroga [133901] — nazwa] 황제의 백성
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133901].name
   limit: do 40 znaków
   EN: The Emperor's Subjects
   PL: Cesarscy Poddani
902. [[a1c9p3] Pasywka wroga [133901] — opis] 턴 시작 시 [DefenseBug]를 50 얻음 (턴당 얻는 수치 3 감소, 최대 20 감소)\n- 자신에게 [Combustion], [Laceration], [Vibration], [Burst], [Sinking]이 있으면,\n<color=#ff6000><mark=#ff000040><b><u>위력을 무작위로 감소시키고, 감소된 수치만큼 [DefenseBug] 감소</u></b></mark></color>\n- 해당 효과의 위력이 1이고 횟수가 2 이상이면, 대신 횟수 감소\n\n전투 중 <color=#ff6000><mark=#ff000040><b><u>[DefenseBug]가 모두 감소되면,</u></b></mark></color> 다음 턴에 아래 효과 적용\n- [DefenseBug] 대신 [DefenseDown] 10 얻음\n- 적에게 가장 부족한 속성의 E.G.O 자원 3종을 2개씩 생성\n- 턴 종료 시 자신의 부정적인 효과 모두 제거. [DefenseBug] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133901].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [DefenseBug], [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [DefenseDown]
   znaczenie tagów: [DefenseBug] = 방어 해충[바퀴] / Protecting Pest [Roaches]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: Gain 50 [DefenseBug] (Gain 3 fewer [DefenseBug] with every subsequent turn; max reduction 20)\n- If this unit has [Combustion], [Laceration], [Vibration], [Burst], or [Sinking], <color=#ff6000><mark=#ff000040><b><u>reduce their Potency by a random value; then, lose the same Stacks of [DefenseBug] as that random value</u></b></mark></color>\n- If the above effects are at 1 Potency but has 2+ Count, reduce their Count instead\n\n<color=#ff6000><mark=#ff000040><b><u>If all [DefenseBug] was lost</u></b></mark></color> during the combat phase, gain the following effects next turn:\n- Gain 10 [DefenseDown] instead of gaining [DefenseBug]\n- Generate 2 E.G.O resources for each of the 3 least-owned Affinities\n- Turn End: Remove all negative effects from this unit and start gaining [DefenseBug] again
   PL: Na początku tury zyskuje: [DefenseBug] 50 (zysk z każdą turą mniejszy o 3, maks. o 20)\n- Jeśli ma efekt [Combustion], [Laceration], [Vibration], [Burst], [Sinking],\n<color=#ff6000><mark=#ff000040><b><u>losowo zmniejsza ich moc i traci tyle samo efektu [DefenseBug]</u></b></mark></color>\n- Jeśli moc takiego efektu wynosi 1, a licznik co najmniej 2, zamiast tego zmniejsza licznik\n\nJeśli w walce <color=#ff6000><mark=#ff000040><b><u>cały efekt [DefenseBug] zostanie utracony,</u></b></mark></color> w następnej turze działają poniższe efekty\n- Zamiast efektu [DefenseBug] zyskuje: [DefenseDown] 10\n- Wytwarza dla wrogów po 2 zasoby E.G.O z 3 typów, których brakuje im najbardziej\n- Na koniec tury usuwa z siebie wszystkie negatywne efekty. Zyskuje: [DefenseBug]
903. [[a1c9p3] Pasywka wroga [133901] — tekst klimatyczny] 어느 곳에서나 어느 순간에나, 그들은 면과 면이 만나는 선으로부터 기어 나온다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133901].flavor
   limit: do 120 znaków
   EN: They crawl out unheralded from betwixt all the lines that form where walls meet.
   PL: Wszędzie i w każdej chwili wypełzają z linii, w których płaszczyzna styka się z płaszczyzną.
904. [[a1c9p3] Pasywka wroga [133902] — nazwa] 황제의 망토
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133902].name
   limit: do 40 znaków
   EN: The Emperor's Mantle
   PL: Cesarski Płaszcz
905. [[a1c9p3] Pasywka wroga [133902] — opis] 턴 시작 시 ([DefenseBug] x 40)만큼 보호막 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133902].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefenseBug]
   znaczenie tagów: [DefenseBug] = 방어 해충[바퀴] / Protecting Pest [Roaches]
   EN: Turn Start: Gain ([DefenseBug] x 40) Shield
   PL: Na początku tury zyskuje Tarczę równą ([DefenseBug] x 40)
906. [[a1c9p3] Pasywka wroga [133902] — tekst klimatyczny] 바퀴벌레들의 군집은, 황제 단 하나만을 위해 움직인다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133902].flavor
   limit: do 120 znaków
   EN: The Legion of Roaches moves for no one but its Emperor.
   PL: Rój karaluchów porusza się tylko dla jednego: dla cesarza.
907. [[a1c9p3] Pasywka wroga [133903] — nazwa] 황제의 군세
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133903].name
   limit: do 40 znaków
   EN: The Emperor's Legion
   PL: Cesarskie Zastępy
908. [[a1c9p3] Pasywka wroga [133903] — opis] - 합 승리 시 대상에게 [OffenseBug] 3 부여\n- 스킬 적중 시 대상에게 [OffenseBug] 1 부여
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133903].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OffenseBug]
   znaczenie tagów: [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: - On Clash Win, inflict 3 [OffenseBug] on target\n- On Hit with a Skill, inflict 1 [OffenseBug] on target
   PL: - Po wygranym starciu nakłada na cel: [OffenseBug] 3\n- Przy trafieniu umiejętnością nakłada na cel: [OffenseBug] 1
909. [[a1c9p3] Pasywka wroga [133903] — tekst klimatyczny] 파고들고 스며들고 침투하여, 갉아내고 뜯어내고 포식한다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133903].flavor
   limit: do 120 znaków
   EN: Rip, seep, trickle, carve, tear, devour.
   PL: Drążą, wsiąkają, przenikają; wygryzają, wyszarpują, pożerają.
910. [[a1c9p3] Pasywka wroga [133904] — nazwa] 황제의 피
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133904].name
   limit: do 40 znaków
   EN: The Emperor's Blood
   PL: Cesarska Krew
911. [[a1c9p3] Pasywka wroga [133904] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n해당 피해로는 흐트러짐이 발생하지 않음\n본체 잃은 체력 25%당, 턴 시작 시 [ResultReduction] 2 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133904].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [ResultReduction]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [ResultReduction] = 위력 감소 / Power Down
   EN: Take -50% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\nCannot be Staggered due to this damage\nTurn Start: Gain 2 [ResultReduction] for every 25% missing HP on the Core
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\nTe obrażenia nie przełamują\nZa każde 25% utraconego HP Korpusu na początku tury zyskuje: [ResultReduction] 2
912. [[a1c9p3] Pasywka wroga [133904] — tekst klimatyczny] ‘모든 것에 적응하고 무뎌진다’
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133904].flavor
   limit: do 120 znaków
   EN: 'Become dulled and inured to all things.'
   PL: ‘Do wszystkiego przywyka i na wszystko tępieje’
913. [[a1c9p3] Pasywka wroga [133905] — nazwa] 뜯겨진 포장지
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133905].name
   limit: do 40 znaków
   EN: The Unwrapped Present
   PL: Zerwane Opakowanie
914. [[a1c9p3] Pasywka wroga [133905] — opis] 정신력과 무관하게 코인 확률이 50%로 고정\n\n<color=#ff6000><mark=#ff000040><b><u>수감자와의 합에서 승리 시,</u></b></mark></color> 정신력 5 감소, 수감자에게 가하는 피해량 -40%\n\n<color=#ff6000><mark=#ff000040><b><u>사기저하 또는 패닉 상태가 되면,</u></b></mark></color> [ParryingResultDown], [ResultReduction] 얻음\n패닉 상태 해제 시 [ResultReduction] 2 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133905].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [ParryingResultDown], [ResultReduction]
   znaczenie tagów: [ParryingResultDown] = 합 위력 감소 / Clash Power Down; [ResultReduction] = 위력 감소 / Power Down
   EN: This unit's SP value cannot affect the outcome of Coin flips, which is fixed to 50-50\n\n<color=#ff6000><mark=#ff000040><b><u>On Clash Win against Sinners,</u></b></mark></color> lose 5 SP and deal -40% damage against them\n\n<color=#ff6000><mark=#ff000040><b><u>When in Low Morale or Panic states</u></b></mark></color>, gain [ParryingResultDown] and [ResultReduction]\nWhen recovering from Panic, gain 2 [ResultReduction]
   PL: Szansa monet zawsze wynosi 50%, niezależnie od Poczytalności\n\n<color=#ff6000><mark=#ff000040><b><u>Po wygraniu starcia z Grzesznikiem</u></b></mark></color> traci 5 pkt Poczytalności, a obrażenia zadawane Grzesznikom -40%\n\n<color=#ff6000><mark=#ff000040><b><u>W stanie niskiego morale lub paniki</u></b></mark></color> zyskuje: [ParryingResultDown], [ResultReduction]\nPo wyjściu z paniki zyskuje: [ResultReduction] 2
915. [[a1c9p3] Pasywka wroga [133905] — tekst klimatyczny] ‘하지만 이게 정말 다 뜯어진 걸까?’
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133905].flavor
   limit: do 120 znaków
   EN: 'Are there really no more wrappings underneath?'
   PL: ‘Tylko czy to naprawdę już całe opakowanie zostało zdarte?’
916. [[a1c9p3] Pasywka wroga [133906] — nazwa] 황제의 진노
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133906].name
   limit: do 40 znaków
   EN: The Emperor's Wrath
   PL: Cesarski Gniew
917. [[a1c9p3] Pasywka wroga [133906] — opis] 체력이 50%가 되거나 흐트러짐 상태가 되면, 자신에게 걸린 부정적인 효과와 흐트러짐 상태를 해제하고 패턴이 변경됨\n이후 다음 효과 적용\n- 정신력이 0이 됨\n- [DefenseBug] 50 얻음\n- 패시브‘황제의 군세’를 통한 [OffenseBug] 부여량이 2배로 증가함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133906].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [DefenseBug], [OffenseBug]
   znaczenie tagów: [DefenseBug] = 방어 해충[바퀴] / Protecting Pest [Roaches]; [OffenseBug] = 공격 해충[바퀴] / Hurting Pest [Roaches]
   EN: At 50% HP, or when Staggered, recover from Stagger and remove all negative effects on this unit and gain a new pattern\nThen, gain the following effects:\n- Reset SP to 0\n- Gain 50 [DefenseBug]\n- Double the amount of [OffenseBug] inflicted by the Passive "The Emperor's Legion"
   PL: Gdy HP spada do 50% lub następuje przełamanie, usuwa z siebie negatywne efekty i stan przełamania, a wzorzec się zmienia\nPotem działają poniższe efekty\n- Poczytalność wynosi 0\n- Zyskuje: [DefenseBug] 50\n- Wartość efektu [OffenseBug] nakładana przez pasywkę ‘Cesarskie Zastępy’ rośnie dwukrotnie
918. [[a1c9p3] Pasywka wroga [134701] — nazwa] 검지 아비 뤼엔
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134701].name
   limit: do 40 znaków
   EN: Rien, The Index Nursefather
   PL: Rien, Ojciec Wskaziciela
919. [[a1c9p3] Pasywka wroga [134701] — opis] <color=#ff6000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -50%</u></b></mark></color>\n[Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 0 미만이면, 정신력을 0까지 회복\n\n스테이지 시작 시, [BurningWoundRien_Mask] 얻음\n\n체력이 55% 이하면, 페이즈 변경\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- [StackRienSpecialSkill] 0으로 초기화
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134701].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vibration], [Burst], [Sinking], [UnlockBuff_Base], [BurningWoundRien_Mask], [StackRienSpecialSkill]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [UnlockBuff_Base] = 해금 / Unlock; [BurningWoundRien_Mask] = 뤼엔의 가면 / Rien's Mask; [StackRienSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: <color=#ff6000><mark=#ff000040><b><u>Take -50% damage from Unopposed Attacks</u></b></mark></color>\nTake -50% damage from [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 0, heal up to 0 SP\n\nEncounter Start: Gain [BurningWoundRien_Mask]\n\nAt 55% HP, gain a new pattern\n- Remove all effects other than those exclusive to this unit\n- Reset [StackRienSpecialSkill] Stack to 0
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od ataków jednostronnych -50%</u></b></mark></color>\nObrażenia otrzymywane od efektów [Vibration], [Burst], [Sinking] -50%\nPrzy odzyskiwaniu Poczytalności dzięki efektowi [UnlockBuff_Base], jeśli Poczytalność jest poniżej 0, odzyskuje ją do 0\n\nNa początku etapu zyskuje: [BurningWoundRien_Mask]\n\nGdy HP spada do 55% lub mniej, zmienia się faza\n- Znikają wszystkie efekty poza własnymi unikalnymi\n- [StackRienSpecialSkill]: zerowanie
920. [[a1c9p3] Pasywka wroga [134701] — tekst klimatyczny] 지령이 말한 대로 그때를 기다렸다고.\n딸이 나가도 기다리고 기다렸지.\n\n그러다 림버스 컴퍼니에서 연락이 왔고 뒷문이 열려있더구나.\n그리고 단말기가 울려서 딸을 데리러 가야 할 때가 되었다는 것을 알았지.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134701].flavor
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I waited for "the moment" as the Prescript told me to.\nEven after my darling daughter left, I waited.\n\nAnd after a while, I was contacted by Limbus Company, and saw that the Backdoor was open.\nThat's when the device beeped and let me know that it was finally time to bring my daughter home.
   PL: Czekałem na tę chwilę, jak kazał Nakaz.\nCórka odeszła, a ja czekałem i czekałem.\n\nAż przyszła wiadomość z Limbus Company i zastałem tylne drzwi otwarte.\nWtedy zadzwoniło urządzenie i pojąłem, że czas iść po córkę.
921. [[a1c9p3] Pasywka wroga [134702] — nazwa] 신탁 단말기 [카두세우스]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134702].name
   limit: do 40 znaków
   EN: Oracle Device [Caduceus]
   PL: Urządzenie wyroczni [Kaduceusz]
922. [[a1c9p3] Pasywka wroga [134702] — opis] <color=#ff6000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2를 초과하여 얻을 수 없음)\n\n<color=#ff6000><mark=#ff000040><b><u>턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬 사용</u></b></mark></color>\n- 첫 사용 후 공격 종료 시, [Shin_Rien] 얻음\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +25\n- 턴 종료 시 다음 턴에, [Vulnerable] 1, [ResultReduction] 2 얻음\n\n다섯 번째 턴 시작 시, [StackRienSpecialSkill]가 9 미만이면, 9까지 증가하고 (증가한 수치 x 5)만큼 [KarmaOfIndexRien] 얻음\n- 이후 네 턴마다 이 효과 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134702].desc
   limit: do 1140 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RienWeapon01Hatchet], [RienWeapon02Stiletto], [RienWeapon03Greatsword], [RienWeapon04Rapier], [RienWeapon05Sledgehammer], [RienWeapon06Ultragreatsword], [RienWeapon07Lance], [RienWeapon08Chain], [RienWeapon09Scythe], [StackRienSpecialSkill], [Shin_Rien], [Vulnerable], [ResultReduction], [KarmaOfIndexRien]
   znaczenie tagów: [RienWeapon01Hatchet] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [RienWeapon02Stiletto] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [RienWeapon03Greatsword] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [RienWeapon04Rapier] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [RienWeapon05Sledgehammer] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [RienWeapon06Ultragreatsword] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a greatsword...; [RienWeapon07Lance] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [RienWeapon08Chain] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: <color=#ff6000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n\n<color=#ff6000><mark=#ff000040><b><u>Turn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill</u></b></mark></color>\n- Attack End: After using the powerful Skill for the first time, gain [Shin_Rien]\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +25\n- Turn End: Gain 1 [Vulnerable] and 2 [ResultReduction] next turn\n\nTurn 5 Start: At less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 5) [KarmaOfIndexRien]\n- Then, activate this effect every 4 turns
   PL: <color=#ff6000><mark=#ff000040><b><u>Każdej monecie losowo przypada broń ze specjalnym efektem</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nPrzy użyciu umiejętności ataku zyskuje: [StackRienSpecialSkill] 1 (maks. 9)\n- 1 raz na umiejętność (tą samą umiejętnością nie można zyskać więcej niż 2)\n\n<color=#ff6000><mark=#ff000040><b><u>Jeśli na początku tury [StackRienSpecialSkill] wynosi 9, używa potężnej umiejętności</u></b></mark></color>\n- Po ataku przy pierwszym użyciu zyskuje: [Shin_Rien]\n- Zeruje się to, które rodzaje umiejętności dały już efekt [StackRienSpecialSkill]\n- Minimalna i maksymalna szybkość +25\n- Na koniec tury zyskuje na następną turę: [Vulnerable] 1, [ResultReduction] 2\n\nJeśli na początku piątej tury [StackRienSpecialSkill] jest poniżej 9, rośnie do 9 i zyskuje efekt [KarmaOfIndexRien] równy (przyrost x 5)\n- Potem efekt aktywuje się co cztery tury
923. [[a1c9p3] Pasywka wroga [134702] — tekst klimatyczny] 단말기 안에는 특이점과 유사한 기술을 이용해 형태와 질량을 변동시킬 수 있는, 금속 같은 액체가 들어 있다.\n이 액체는 단말기가 수령한 지령에 따라 모습을 바꾸며, 살해 대상의 정보와 주어진 제한 시간에 맞춰 무기로 변환된다.\n어느 날에는 지나치게 작은 단검이 배정되어 다른 무기로 바뀌기를 기다렸지만, 살해 제한 시간이 다가올 때까지 쓸만한 무기가 나오지 않았다. 결국, 마지막까지 기다려 나온 것이 포크였기에, 그 포크로 대상을 죽여야만 했다.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134702].flavor
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A vial of what looks like liquid metal capable of changing its shape and mass, its qualities almost like those of Singularities, swishes inside the Device.\nThe form the fluid takes is contingent on the Prescript the Device receives. The weapons it produces depend on the information regarding the target and the time limit given to carry out the assassination.\nOne day, as he received a dagger too small for the task, he elected to wait until it produced a different weapon. However, despite the approaching deadline, it refused to provide him a proper weapon; he had no choice but to kill his target with a fork.
   PL: W urządzeniu znajduje się ciecz przypominająca metal, która dzięki technologii pokrewnej Osobliwościom potrafi zmieniać kształt i masę.\nPłyn przybiera postać zależną od Nakazu, który otrzymało urządzenie, i zmienia się w broń stosownie do danych o celu i wyznaczonego terminu.\nPewnego dnia przypadł mu stanowczo za mały sztylet, więc czekał, aż zamieni się w inną broń, lecz termin zabójstwa się zbliżał, a nic użytecznego się nie pojawiało. Czekał do ostatniej chwili, aż wyłonił się widelec, i tym widelcem musiał zabić cel.
924. [[a1c9p3] Pasywka wroga [134703] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134703].name
   (powtórzenie elementu 881 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
925. [[a1c9p3] Pasywka wroga [134703] — opis] 턴 시작 시,\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- 료슈를 제외한 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff6000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n· [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우,\n<color=#ff6000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 료슈 제외 무작위 수감자 한 명에게 사용\n(현재 체력이 가장 낮은 대상 우선)</u></b></mark></color>\n· 다른 모든 수감자 사망 시, 료슈에게 부여\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134703].desc
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [UnlockBuff_Base], [IndexPrescript_Base_2nd], [IndexPrescriptTargetToPersonality], [SuperCoin], [BlessingOfIndexPrescriptEnemy]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescript_Base_2nd] = 지령 / Prescript; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript
   EN: Turn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- Apply [IndexPrescriptTargetToPersonality] against a random non-Ryōshū Sinner, and prioritize attacking them\n<color=#ff6000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n· If [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff6000><mark=#ff000040><b><u>use the remaining Skills against a random non-Ryōshū Sinner (prioritizes targets with the least current HP)</u></b></mark></color>\n· When all other Sinners are killed, apply it to Ryōshū\n\nDeal +2.5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage against all targets
   PL: Na początku tury\n- Zależnie od etapu efektu [UnlockBuff_Base] zyskuje: [IndexPrescript_Base_2nd]\n- Nakłada na losowego Grzesznika poza Ryōshū [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności\n<color=#ff6000><mark=#ff000040><b><u>- Wszystkie monety umiejętności używanych na celu z efektem [IndexPrescriptTargetToPersonality] to monety typu: [SuperCoin]</u></b></mark></color>\n· Jeśli cel z efektem [IndexPrescriptTargetToPersonality] zginie lub nie da się go zaatakować,\n<color=#ff6000><mark=#ff000040><b><u>pozostałych niewykorzystanych umiejętności używa na 1 losowym Grzeszniku poza Ryōshū\n(najpierw cel z najniższym obecnym HP)</u></b></mark></color>\n· Gdy zginą wszyscy pozostali Grzesznicy, nakłada ten efekt na Ryōshū\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +2,5% (maks. 20%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +30%
926. [[a1c9p3] Pasywka wroga [134703] — tekst klimatyczny] 제가 가족을 꾸리길 원하십니까. \n\n“당신 같은 남편을 어쩜 이렇게 운명적으로 만날 수 있었을까요.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134703].flavor
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do you wish me to raise a family?\n\n"It must've been fate that brought us together. To think that I'd ever meet a husband like you..."
   PL: Czy pragniesz, abym założył rodzinę? \n\n“Jak to możliwe, że los postawił na mojej drodze takiego męża jak ty?”
927. [[a1c9p3] Pasywka wroga [134704] — nazwa] 지령 수행
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134704].name
   (powtórzenie elementu 883 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [[a1c9p3] Pasywka wroga [134704] — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 10 회복, [BlessingOfIndexPrescriptEnemy] 3 얻음 (턴당 1회)\n\n이번 턴에<color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien] 8 얻고,\n[IndexPrescriptTargetToPersonality]이었던 수감자가 다음 턴에 [ParryingResultUp] 1 얻음</u></b></mark></color>\n- [UnlockBuff_Base]이 없으면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음\n- [BlessingOfIndexPrescriptEnemy]가 9면, [KarmaOfIndexRien]를 얻지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134704].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptEnemy], [KarmaOfIndexRien], [IndexPrescriptTargetToPersonality], [ParryingResultUp], [UnlockBuff_Base]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexRien] = 카르마 / Karmic Consequence; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [UnlockBuff_Base] = 해금 / Unlock
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 10 SP and gain 3 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff6000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 8 [KarmaOfIndexRien], and the Sinner who had [IndexPrescriptTargetToPersonality] gains 1 [ParryingResultUp] next turn</u></b></mark></color>\n- If this unit does not have [UnlockBuff_Base], gain 1 [BlessingOfIndexPrescriptEnemy] at Turn End\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexRien]
   PL: Jeśli w tej turze wykonano efekt [IndexPrescript_Base_2nd],\nna koniec tury odzyskuje 10 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptEnemy] 3 (1 raz na turę)\n\nJeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>nie wykonano efektu [IndexPrescript_Base_2nd],\nna koniec tury zyskuje: [KarmaOfIndexRien] 8,\na Grzesznik, który miał efekt [IndexPrescriptTargetToPersonality], zyskuje na następną turę: [ParryingResultUp] 1</u></b></mark></color>\n- Bez efektu [UnlockBuff_Base] na koniec tury zyskuje: [BlessingOfIndexPrescriptEnemy] 1\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, nie zyskuje efektu [KarmaOfIndexRien]
929. [[a1c9p3] Pasywka wroga [134704] — tekst klimatyczny] 제가 가족을 잃기를 원하십니까.\n\n“여보. 잠시 북부에 좀 다녀올게.”\n“아, 오후에 택배가 오기로 했으니 대신 받아줄 수 있겠니, 딸?”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134704].flavor
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do you wish me to lose my family?\n\n"Honey, I gotta take a quick trip up north today."\n"Ah, also—hey, buddy. I'm expecting a package this afternoon, so would you be a dear and pick it up for me, sweetheart?"
   PL: Czy pragniesz, abym stracił rodzinę?\n\n“Kochanie. Skoczę na chwilę na północ.”\n“A, po południu ma przyjść paczka. Odbierzesz za mnie, córciu?”
930. [[a1c9p3] Pasywka wroga [134705] — nazwa] 해금
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134705].name
   (powtórzenie elementu 885 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [[a1c9p3] Pasywka wroga [134705] — opis] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 95%/85%/75% 이하면,\n- [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3] 얻음\n\n첫 번째 턴 종료 시 [UnlockBuff_Base] 단계가 1 미만이면, [UnlockBuff_Rien1] 얻음\n네 번째 턴 종료 시 [UnlockBuff_Base] 단계가 2 미만이면, [UnlockBuff_Rien2] 얻음\n\n체력 또는 턴 조건으로 [UnlockBuff_Base] 시,\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [KarmaOfIndexRien] 10 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134705].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptEnemy], [UnlockBuff_Rien1], [UnlockBuff_Rien2], [UnlockBuff_Rien3], [UnlockBuff_Base], [KarmaOfIndexRien]
   znaczenie tagów: [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_Rien1] = 해금 - I / Unlock - I; [UnlockBuff_Rien2] = 해금 - II / Unlock - II; [UnlockBuff_Rien3] = 해금 - III / Unlock - III; [UnlockBuff_Base] = 해금 / Unlock; [KarmaOfIndexRien] = 카르마 / Karmic Consequence
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 95%-/85%-/75%- HP,- Gain [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nTurn 1 End: At lower than [UnlockBuff_Base] stage 1, gain [UnlockBuff_Rien1]\nTurn 4 End: At lower than [UnlockBuff_Base] stage 2, gain [UnlockBuff_Rien2]\n\nWhen [UnlockBuff_Base] is activated due to HP or Turn conditionals:\n- At less than 3/6/9 [BlessingOfIndexPrescriptEnemy] Stack, raise them to 3/6/9\nGain 10 [KarmaOfIndexRien] at the next Turn Start for every Stack gained
   PL: Jeśli na koniec tury [BlessingOfIndexPrescriptEnemy] wynosi 3/6/9 lub HP spadło do 95%/85%/75% lub mniej:\n- Zyskuje: [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nJeśli na koniec pierwszej tury etap efektu [UnlockBuff_Base] jest niższy niż 1, zyskuje: [UnlockBuff_Rien1]\nJeśli na koniec czwartej tury etap efektu [UnlockBuff_Base] jest niższy niż 2, zyskuje: [UnlockBuff_Rien2]\n\nPrzy zdobyciu efektu [UnlockBuff_Base] przez warunek HP lub tury\n- Jeśli [BlessingOfIndexPrescriptEnemy] jest poniżej 3/6/9, zmienia się na 3/6/9,\nza każdy punkt przyrostu na początku następnej tury zyskuje: [KarmaOfIndexRien] 10
932. [[a1c9p3] Pasywka wroga [134705] — tekst klimatyczny] “지령을 따라가다 보면 닫힌 것들이 풀리기 마련.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134705].flavor
   limit: do 120 znaków
   EN: "Following the Prescripts is to unlock what is locked."
   PL: “Kto idzie za Nakazami, temu w końcu otwiera się to, co zamknięte.”
933. [[a1c9p3] Pasywka wroga [134801] — nazwa] 아비 뤼엔 [모조품]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134801].name
   limit: do 40 znaków
   EN: Rien, the Father [Imitation]
   PL: Ojciec Rien [Imitacja]
934. [[a1c9p3] Pasywka wroga [134801] — opis] <color=#ff6000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -75%</u></b></mark></color>\n[Vibration], [Burst], [Sinking]으로 받는 피해량 -75%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 15 미만이면, 정신력을 15까지 회복\n\n체력이 55% 이하가 되어 페이즈 변경 시, 다음 효과 적용\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- [StackRienSpecialSkill] 0으로 초기화\n- [IndexPrescript_RienSecondPhase] 얻음\n- [BurningWoundRien_Mask]이 [BurningWoundRien]로 변경\n- [KarmaOfIndexRien]가 [KarmaOfIndexRien_2Phase]로 변경되고 10 얻음\n- [Shin_Rien]이 없으면 즉시 얻음\n\n체력이 25% 이하면 패턴이 변경되어 특정 스킬이 더욱 강력해짐
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134801].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vibration], [Burst], [Sinking], [UnlockBuff_Base], [StackRienSpecialSkill], [IndexPrescript_RienSecondPhase], [BurningWoundRien_Mask], [BurningWoundRien], [KarmaOfIndexRien], [KarmaOfIndexRien_2Phase], [Shin_Rien]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [UnlockBuff_Base] = 해금 / Unlock; [StackRienSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]; [IndexPrescript_RienSecondPhase] = 지령[단말기] - 경고 / Prescript: [Device] - Warning; [BurningWoundRien_Mask] = 뤼엔의 가면 / Rien's Mask; [BurningWoundRien] = 이글거리는 상처 / Sizzling Wound …
   EN: <color=#ff6000><mark=#ff000040><b><u>Take -75% damage from Unopposed Attacks</u></b></mark></color>\nTake -75% damage from [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 15, heal up to 15 SP\n\nWhen this unit enters a new phase at 55% HP, gain the following effects:\n- Remove all effects other than those exclusive to this unit\n- Reset [StackRienSpecialSkill] Stack to 0\n- Gain [IndexPrescript_RienSecondPhase]\n- Convert [BurningWoundRien_Mask] to [BurningWoundRien]\n- Convert [KarmaOfIndexRien] to [KarmaOfIndexRien_2Phase]; then gain 10 Stacks of that effect\n- If this unit does not have [Shin_Rien], immediately gain that effect\n\nAt 25% or lower HP, gain a new pattern and greatly enhance a certain Skill
   PL: <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od ataków jednostronnych -75%</u></b></mark></color>\nObrażenia otrzymywane od efektów [Vibration], [Burst], [Sinking] -75%\nPrzy odzyskiwaniu Poczytalności dzięki efektowi [UnlockBuff_Base], jeśli Poczytalność jest poniżej 15, odzyskuje ją do 15\n\nGdy HP spada do 55% lub mniej i zmienia się faza, działają poniższe efekty\n- Znikają wszystkie efekty poza własnymi unikalnymi\n- [StackRienSpecialSkill]: zerowanie\n- Zyskuje: [IndexPrescript_RienSecondPhase]\n- Następuje zmiana efektu [BurningWoundRien_Mask]; nowy efekt: [BurningWoundRien]\n- Następuje zmiana efektu [KarmaOfIndexRien]; nowy efekt: [KarmaOfIndexRien_2Phase] (zyskuje 10)\n- Jeśli nie ma efektu [Shin_Rien], natychmiast go zyskuje\n\nGdy HP spada do 25% lub mniej, wzorzec się zmienia i określona umiejętność staje się jeszcze potężniejsza
935. [[a1c9p3] Pasywka wroga [134801] — tekst klimatyczny] 누군가를 따라해야 하는 것만 같았고 그게 누군지 몰라 지령을 의심하고 거스를 뻔했지만, 뒤늦게 자신이 누구를 닮게 되었는지 깨닫고, 지령의 뜻을 받아들여 완성된 거짓 아비.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134801].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once, he harbored a suspicion that he was being shaped into an imitation of someone; he doubted the Will and nearly defied it, for he did not know whom he was to mimic. Only when it was too late did he understand its intent and come to accept the Prescript's will.\nOnly then was the false father completed.
   PL: Zdawało mu się, że musi kogoś naśladować, a nie wiedząc kogo, zwątpił w Nakaz i o mało mu się nie sprzeciwił. Lecz po czasie pojął, do kogo się upodobnił, przyjął wolę Nakazu i tak dopełnił się fałszywy Ojciec.
936. [[a1c9p3] Pasywka wroga [134802] — nazwa] 신탁 단말기 [카두세우스] - 완전 해금
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134802].name
   limit: do 60 znaków
   EN: Oracle Device [Caduceus] - Full Unlock
   PL: Urządzenie wyroczni [Kaduceusz] - Pełne odblokowanie
937. [[a1c9p3] Pasywka wroga [134802] — opis] <color=#ff6000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2 이상 획득 불가)\n- 특수 패턴에서만 사용하는 스킬로는 얻지 않음\n\n턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬 사용\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +25\n- 턴 종료 시 다음 턴에, [Vulnerable] 2, [ResultReduction] 3 얻음\n\n페이즈가 변경된 턴부터 효과 발동\n- 네 턴마다 [StackRienSpecialSkill]가 9 미만이면,\n9까지 증가하고 (증가한 수치 x 5)만큼 [KarmaOfIndexRien_2Phase] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134802].desc
   limit: do 1240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [RienWeapon01Hatchet2phase], [RienWeapon02Stiletto2phase], [RienWeapon03Greatsword2phase], [RienWeapon04Rapier2phase], [RienWeapon05Sledgehammer2phase], [RienWeapon06Ultragreatsword2phase], [RienWeapon07Lance2phase], [RienWeapon08Chain2phase], [RienWeapon09Scythe2phase], [StackRienSpecialSkill], [Vulnerable], [ResultReduction], [KarmaOfIndexRien_2Phase]
   znaczenie tagów: [RienWeapon01Hatchet2phase] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [RienWeapon02Stiletto2phase] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [RienWeapon03Greatsword2phase] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [RienWeapon04Rapier2phase] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [RienWeapon05Sledgehammer2phase] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [RienWeapon06Ultragreatsword2phase] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a great sword...; [RienWeapon07Lance2phase] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [RienWeapon08Chain2phase] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: <color=#ff6000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n- Does not gain Stack from a Skill used only in a special pattern\n\nTurn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +25\n- Turn End: Gain 2 [Vulnerable] and 3 [ResultReduction] next turn\n\nActivate the following, starting from the turn in which the phase changed\n- Every 4 turns, at less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 5) [KarmaOfIndexRien_2Phase]
   PL: <color=#ff6000><mark=#ff000040><b><u>Każdej monecie losowo przypada broń ze specjalnym efektem</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nPrzy użyciu umiejętności ataku zyskuje: [StackRienSpecialSkill] 1 (maks. 9)\n- 1 raz na umiejętność (tą samą umiejętnością nie można zyskać 2 lub więcej)\n- Umiejętności używane tylko w specjalnych wzorcach nie dają tego efektu\n\nJeśli na początku tury [StackRienSpecialSkill] wynosi 9, używa potężnej umiejętności\n- Zeruje się to, które rodzaje umiejętności dały już efekt [StackRienSpecialSkill]\n- Minimalna i maksymalna szybkość +25\n- Na koniec tury zyskuje na następną turę: [Vulnerable] 2, [ResultReduction] 3\n\nEfekt działa od tury, w której zmieniła się faza\n- Co cztery tury, jeśli [StackRienSpecialSkill] jest poniżej 9,\nrośnie do 9 i zyskuje efekt [KarmaOfIndexRien_2Phase] równy (przyrost x 5)
938. [[a1c9p3] Pasywka wroga [134802] — tekst klimatyczny] 전파를 통해 지령을 보내는 도시의 신, 헤르메스가 선사한 최고의 무기이자 저주.
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134802].flavor
   limit: do 160 znaków
   EN: An unparalleled weapon and a curse bestowed by Hermes, a god of the City whose Prescripts are distributed by radio waves.
   PL: Najdoskonalsza broń i zarazem klątwa od Hermesa, boga Miasta, który rozsyła Nakazy falami radiowymi.
939. [[a1c9p3] Pasywka wroga [134803] — nazwa] 지령의 뜻
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134803].name
   (powtórzenie elementu 881 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [[a1c9p3] Pasywka wroga [134803] — opis] 턴 시작 시,\n- 료슈를 제외한 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff6000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n· [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우,<color=#ff6000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 료슈 제외 무작위 수감자 한 명에게 사용 (현재 체력이 가장 낮은 대상 우선, 체력 1인 경우 제외)</u></b></mark></color>\n· 다른 모든 수감자 사망 시, 료슈에게 부여\n- [BlessingOfIndexPrescriptEnemy]만큼 [Protection] 얻음 (최대 9)\n<color=#ff6000><mark=#ff000040><b><u>· [KarmaOfIndexRien_2Phase] 20당, 1 감소</u></b></mark></color>\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +5% (최대 40%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +50%\n\n페이즈가 변경된 턴부터 효과 발동\n- 두 턴마다 [BlackNightmare] 얻음.\n- [BlackNightmare]을 얻을 때 [StackRienSpecialSkill]가 9 미만이면, 특수 패턴 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134803].desc
   limit: do 1360 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescriptTargetToPersonality], [SuperCoin], [BlessingOfIndexPrescriptEnemy], [Protection], [KarmaOfIndexRien_2Phase], [BlackNightmare], [StackRienSpecialSkill]
   znaczenie tagów: [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [Protection] = 보호 / Protection; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [BlackNightmare] = 지령 탐닉 / Indulgence in Prescripts; [StackRienSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: Turn Start:\n- Apply [IndexPrescriptTargetToPersonality] against a random non-Ryōshū Sinner, and prioritize attacking them\n<color=#ff6000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n· If [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff6000><mark=#ff000040><b><u>use the remaining Skills against a random non-Ryōshū Sinner (prioritizes targets with the least current HP, unless they have 1 HP)</u></b></mark></color>\n· When all other Sinners are killed, apply it to Ryōshū\n- Gain [Protection] equal to [BlessingOfIndexPrescriptEnemy] (max 9)\n<color=#ff6000><mark=#ff000040><b><u>· Lose 1 Stack for every 20 [KarmaOfIndexRien_2Phase]</u></b></mark></color>\n\nDeal +5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 40%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +50% damage against all targets\n\nStarting from the first turn after the phase change, activate the following effects:\n- Gain [BlackNightmare] every 2 turns.\n- When gaining [BlackNightmare], if this unit has fewer than 9 [StackRienSpecialSkill] Stack, activate a unique pattern
   PL: Na początku tury\n- Nakłada na losowego Grzesznika poza Ryōshū [IndexPrescriptTargetToPersonality] i atakuje go w pierwszej kolejności\n<color=#ff6000><mark=#ff000040><b><u>- Wszystkie monety umiejętności używanych na celu z efektem [IndexPrescriptTargetToPersonality] to monety typu: [SuperCoin]</u></b></mark></color>\n· Jeśli cel z efektem [IndexPrescriptTargetToPersonality] zginie lub nie da się go zaatakować,<color=#ff6000><mark=#ff000040><b><u>pozostałych niewykorzystanych umiejętności używa na 1 losowym Grzeszniku poza Ryōshū (najpierw cel z najniższym obecnym HP, z pominięciem tych z 1 pkt HP)</u></b></mark></color>\n· Gdy zginą wszyscy pozostali Grzesznicy, nakłada ten efekt na Ryōshū\n- Zyskuje efekt [Protection] równy efektowi [BlessingOfIndexPrescriptEnemy] (maks. 9)\n<color=#ff6000><mark=#ff000040><b><u>· Za każde 20 punktów efektu [KarmaOfIndexRien_2Phase] mniej o 1</u></b></mark></color>\n\nZa każdy punkt efektu [BlessingOfIndexPrescriptEnemy] obrażenia zadawane celowi z efektem [IndexPrescriptTargetToPersonality] +5% (maks. 40%)\n- Jeśli [BlessingOfIndexPrescriptEnemy] wynosi 9, zamiast tego obrażenia zadawane wszystkim celom +50%\n\nEfekt działa od tury, w której zmieniła się faza\n- Co dwie tury zyskuje: [BlackNightmare].\n- Jeśli przy zdobyciu efektu [BlackNightmare] [StackRienSpecialSkill] jest poniżej 9, aktywuje się specjalny wzorzec
941. [[a1c9p3] Pasywka wroga [134803] — tekst klimatyczny] 가족을 꾸렸습니다.\n\n“당신은 지금 이곳에 있으면 안될 텐데.”\n“아직 작업이 한창이다. 무엇보다 섬세하고 아름답게 장식하고 있거든.”\n“…네놈, 설마 지령을 거스를 셈인가.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134803].flavor
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I raised a family.\n\n"You're not supposed to be here right now."\n"My work is still much underway, and I'd like to carve them up in peace so they can attain the most exquisite beauty I can sculpt."\n"... Don't tell me, are you here to defy the Prescript?"
   PL: Założyłem rodzinę.\n\n“Nie powinno cię tu teraz być.”\n“Praca wciąż wre. A przede wszystkim ozdabiam ich z niezwykłą finezją i pięknem.”\n“…Czyżbyś zamierzał sprzeciwić się Nakazowi, draniu?”
942. [[a1c9p3] Pasywka wroga [134804] — nazwa] 지령 수행
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134804].name
   (powtórzenie elementu 883 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [[a1c9p3] Pasywka wroga [134804] — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 15 회복, [BlessingOfIndexPrescriptEnemy] 1 얻음 (턴당 1회)\n\n이번 턴에 <color=#ff6000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien_2Phase] 10 얻고 [BlessingOfIndexPrescriptEnemy] 1 잃음,\n[IndexPrescriptTargetToPersonality]이었던 수감자가 다음 턴에 [ParryingResultUp] 2 얻음</u></b></mark></color>\n- 강력한 스킬을 사용한 턴일 경우, 대신 [KarmaOfIndexRien_2Phase] 15 얻고 [BlessingOfIndexPrescriptEnemy] 3 잃음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134804].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptEnemy], [KarmaOfIndexRien_2Phase], [IndexPrescriptTargetToPersonality], [ParryingResultUp]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptEnemy] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexRien_2Phase] = 카르마 [포르투나] / Karmic Consequence [Fortuna]; [IndexPrescriptTargetToPersonality] = 검지의 지령 대상 / The Prescript's Target - The Index; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 15 SP and gain 1 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff6000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 10 [KarmaOfIndexRien_2Phase], lose 1 [BlessingOfIndexPrescriptEnemy], and the Sinner who had [IndexPrescriptTargetToPersonality] gains 2 [ParryingResultUp] next turn</u></b></mark></color>\n- If this unit used a powerful Skill this turn, gain 15 [KarmaOfIndexRien_2Phase] and lose 3 [BlessingOfIndexPrescriptEnemy] instead
   PL: Jeśli w tej turze wykonano efekt [IndexPrescript_Base_2nd],\nna koniec tury odzyskuje 15 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptEnemy] 1 (1 raz na turę)\n\nJeśli w tej turze <color=#ff6000><mark=#ff000040><b><u>nie wykonano efektu [IndexPrescript_Base_2nd],\nna koniec tury zyskuje: [KarmaOfIndexRien_2Phase] 10 i traci 1 pkt efektu [BlessingOfIndexPrescriptEnemy],\na Grzesznik, który miał efekt [IndexPrescriptTargetToPersonality], zyskuje na następną turę: [ParryingResultUp] 2</u></b></mark></color>\n- Jeśli w tej turze użyto potężnej umiejętności, zamiast tego zyskuje: [KarmaOfIndexRien_2Phase] 15 i traci 3 pkt efektu [BlessingOfIndexPrescriptEnemy]
944. [[a1c9p3] Pasywka wroga [134804] — tekst klimatyczny] 가족을… 잃었습니다.\n \n“가지마…”\n“이대로 가지마… 아빠…  우리… 살려줘…”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134804].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I... lost my family.\n\n"Don't go..."\n"Don't go... Not... like this... Daddy... Please... help us..."
   PL: Straciłem… rodzinę.\n \n“Nie idź…”\n“Nie idź tak… tato…  ratuj… nas…”
945. [[a1c9p3] Pasywka wroga [132224] — nazwa] 마지막 전투
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132224].name
   limit: do 40 znaków
   EN: The Final Battle
   PL: Ostatnia Walka
946. [[a1c9p3] Pasywka wroga [132224] — opis] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고 아래 효과를 적용 (전투 당 1회)\n- 체력을 최대로 회복하고, 자신의 해제 가능한 모든 부정적인 효과를 해제\n- 이번 전투 동안 [Vulnerable] 1을 얻고, [TimeEntangleUnstable]이 1로 고정됨.\n- 매 턴 종료시 (현재 턴 수 x 10)만큼 고정 피해 받음\n- 이후 턴을 종료하고, 패턴이 강화됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132224].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [Vulnerable], [TimeEntangleUnstable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile; [TimeEntangleUnstable] = 폭주 - 잔상 얽힘 / Paroxysm - Afterimage Entanglement
   EN: In this Encounter, when this unit takes damage that brings their HP down to 0, nullify that damage and apply the following effects (once per Encounter):\n- Heal max HP and remove all removable negative effects from this unit\n- For this Encounter, gain 1 [Vulnerable] and fix [TimeEntangleUnstable] to 1. Take (# of current turn x 10) fixed damage at the end of every turn\n- Afterward, end turn and the attack pattern becomes empowered
   PL: Gdy w tej walce obrażenia miałyby sprowadzić HP do 0, nie otrzymuje ich i działają poniższe efekty (1 raz na walkę)\n- Odzyskuje całe HP i usuwa z siebie wszystkie usuwalne negatywne efekty\n- Do końca tej walki zyskuje: [Vulnerable] 1, a wartość efektu [TimeEntangleUnstable] zostaje zablokowana na 1.\n- Na koniec każdej tury otrzymuje (numer obecnej tury x 10) stałych obrażeń\n- Potem tura się kończy, a wzorzec zostaje wzmocniony
947. [[a1c9p3] Pasywka wroga [132224] — tekst klimatyczny] “당신은 잊었고, 나는 모든 걸 기억하게 됐어.”
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132224].flavor
   limit: do 120 znaków
   EN: "You have been made to forget all, and I to remember all."
   PL: “Twoja pamięć przepadła, a ja pamiętam już wszystko.”
948. [[a1c9p3] Pasywka wroga [137801] — nazwa] 관찰
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137801].name
   limit: do 40 znaków
   EN: Observation
   PL: Obserwacja
949. [[a1c9p3] Pasywka wroga [137801] — opis] 스테이지 시작 시, 모든 적에게 [ObservedPerson] 1을 부여하고\n[ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137801].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [ObservedPerson], [Breath], [Vibration]
   znaczenie tagów: [ObservedPerson] = 피관찰자 / Subject of Observation; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: Encounter Start: Apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Na początku etapu nakłada na wszystkich wrogów: [ObservedPerson] 1,\nzyskuje moc efektu [Breath] równą liczbie osób z efektem [ObservedPerson] i zwiększa licznik efektu [Breath]\n\nNa początku tury nakłada na cele bez efektu [ObservedPerson]: [ObservedPerson] 1\n\nZa każde 10 punktów efektu [ObservedPerson] celu umiejętności nakładają o 1 więcej mocy i licznika efektu [Vibration] (maks. 3)
950. [[a1c9p3] Pasywka wroga [137802] — nazwa] 적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137802].name
   limit: do 40 znaków
   EN: Adaptation
   PL: Adaptacja
951. [[a1c9p3] Pasywka wroga [137802] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137802].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [ObservedPerson], [ResultReduction]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation; [ResultReduction] = 위력 감소 / Power Down
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken\n\n<color=#ff6000><mark=#ff000040><b><u>Turn Start: Inflict 3 [ResultReduction] and 5 [ObservedPerson] to the Sinner who dealt the most damage to this unit in the previous turn\n- If the target has 30 [ObservedPerson], inflict 5 [ResultReduction] instead</u></b></mark></color>
   PL: Za każdym razem, gdy zadaje obrażenia efektem własnej umiejętności ataku, zyskuje: [Breath] (moc 1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, zyskuje dodatkowo: [Breath] (moc 1)\n\nZa każdym razem, gdy otrzymuje obrażenia od efektu umiejętności ataku Grzesznika, zyskuje: [Breath] (licznik +1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, zyskuje dodatkowo: [Breath] (licznik +1)\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku tury nakłada na Grzesznika zadającego tej jednostce najwięcej obrażeń w poprzedniej turze: [ResultReduction] 3, [ObservedPerson] 5\n- Jeśli [ObservedPerson] celu wynosi 30, zamiast tego nakłada: [ResultReduction] 5</u></b></mark></color>
952. [[a1c9p3] Pasywka wroga [137803] — nazwa] 방어기제
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137803].name
   limit: do 40 znaków
   EN: Defense Mechanism
   PL: Mechanizm Obronny
953. [[a1c9p3] Pasywka wroga [137803] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137803].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 25% of the max HP)</u></b></mark></color>\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>zyskuje Tarczę równą 30% utraconego HP (nie więcej niż 25% maks. HP)</u></b></mark></color>\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 1,5)%\n- Tarcza otrzymuje dodatkowe 100% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 1, proporcjonalnie do liczby zniszczeń (maks. 5)
954. [[a1c9p3] Pasywka wroga [137804] — nazwa] 확증편향
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137804].name
   limit: do 40 znaków
   EN: Confirmation Bias
   PL: Efekt Potwierdzenia
955. [[a1c9p3] Pasywka wroga [137804] — opis] 턴 종료 시, <color=#ff6000><mark=#ff000040><b><u>수감자의 정신력을 10만큼 빼앗음</u></b></mark></color> (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)\n\n<color=#ff6000><mark=#ff000040><b><u>자신의 정신력이 15 미만으로 내려가지 않음</u></b></mark></color>
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137804].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: Turn End: <color=#ff6000><mark=#ff000040><b><u>Siphon 10 SP from Sinners</u></b></mark></color> (max 3 Sinners in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)\n\n<color=#ff6000><mark=#ff000040><b><u>This unit's SP does not drop below 15</u></b></mark></color>
   PL: Na koniec tury <color=#ff6000><mark=#ff000040><b><u>odbiera Grzesznikom po 10 pkt Poczytalności</u></b></mark></color> (maks. 3, od najwyższej Poczytalności, bez kumulacji na tym samym celu)\n(nie aktywuje się, gdy Hohenheim jest w panice)\n\n<color=#ff6000><mark=#ff000040><b><u>Własna Poczytalność nie spada poniżej 15</u></b></mark></color>
956. [[a1c9p3] Pasywka wroga [137805] — nazwa] 가설 정립
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137805].name
   limit: do 40 znaków
   EN: Establish Hypothesis
   PL: Postawienie Hipotezy
957. [[a1c9p3] Pasywka wroga [137805] — opis] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137805].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: W trzeciej turze wzorzec się zmienia i zaczynają się przygotowania do potężnej umiejętności.\nPotem powyższy efekt aktywuje się, gdy na koniec tury [Breath] ma licznik co najmniej 30\n\nJeśli w fazie przygotowań do potężnej umiejętności nie otrzyma obrażeń HP, niszczycielska siła tej umiejętności mocno rośnie (obrażenia Tarczy się nie liczą)
958. [[a1c9p3] Pasywka wroga [137806] — nazwa] 부적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137806].name
   limit: do 40 znaków
   EN: Maladaptation
   PL: Nieprzystosowanie
959. [[a1c9p3] Pasywka wroga [137806] — opis] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137806].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [ObservedPerson]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical damage does not increase or decrease
   PL: Przy osłabieniu przez wybór pasywka ‘Adaptacja’ działa w zmienionej postaci:\n\nZa każdym razem, gdy zadaje obrażenia efektem własnej umiejętności ataku, zyskuje: [Breath] (moc 1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, kosztem 3 punktów efektu [ObservedPerson] celu zyskuje dodatkowo: [Breath] (moc 1)\n\nZa każdym razem, gdy otrzymuje obrażenia od efektu umiejętności ataku Grzesznika, zyskuje: [Breath] (licznik +1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, kosztem 3 punktów efektu [ObservedPerson] celu zyskuje dodatkowo: [Breath] (licznik +1)\n\nObrażenia krytyczne nie rosną ani nie maleją
960. [[a1c9p3] Pasywka wroga [137807] — nazwa] 엉성한 방어기제
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137807].name
   limit: do 40 znaków
   EN: Inadequate Defense Mechanism
   PL: Nieudolny Mechanizm Obronny
961. [[a1c9p3] Pasywka wroga [137807] — opis] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137807].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: Przy osłabieniu przez wybór pasywka ‘Mechanizm Obronny’ działa w zmienionej postaci:\n\nNa początku tury zyskuje Tarczę równą 15% utraconego HP (nie więcej niż 5% maks. HP)\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 2)%\n- Tarcza otrzymuje dodatkowe 150% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 2, proporcjonalnie do liczby zniszczeń (maks. 10)
962. [[a1c9p3] Pasywka wroga [137808] — nazwa] 자기 의심
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137808].name
   limit: do 40 znaków
   EN: Self-doubt
   PL: Zwątpienie w Siebie
963. [[a1c9p3] Pasywka wroga [137808] — opis] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 3 얻고</u></b></mark></color> 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137808].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 3 [Vulnerable]</u></b></mark></color> and lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Przy osłabieniu przez wybór pasywka ‘Efekt Potwierdzenia’ działa w zmienionej postaci:\n\nNa początku tury <color=#ff6000><mark=#ff000040><b><u>zyskuje: [Vulnerable] 3</u></b></mark></color>, a Poczytalność spada o 15\nNa koniec tury odbiera po 5 pkt Poczytalności celom o wyższej Poczytalności niż własna (maks. 3, od najwyższej Poczytalności, bez kumulacji na tym samym celu)\n(nie aktywuje się, gdy Hohenheim jest w panice)
964. [[a1c9p3] Pasywka wroga [137809] — nazwa] 적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137809].name
   (powtórzenie elementu 950 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [[a1c9p3] Pasywka wroga [137809] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137809].desc
   (powtórzenie elementu 951 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
966. [[a1c9p3] Pasywka wroga [137810] — nazwa] 방어기제
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137810].name
   (powtórzenie elementu 952 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [[a1c9p3] Pasywka wroga [137810] — opis] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137810].desc
   (powtórzenie elementu 953 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [[a1c9p3] Pasywka wroga [137811] — nazwa] 부적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137811].name
   (powtórzenie elementu 958 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [[a1c9p3] Pasywka wroga [137811] — opis] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137811].desc
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
