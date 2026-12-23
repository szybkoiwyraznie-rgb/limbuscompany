# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część w) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [walpu5] Pasywka wroga: Passives_Enemy-walpu5
- plik gry: `Passives_Enemy-walpu5.json`

1. [[walpu5] Pasywka wroga [9017801] — nazwa] 뭉게뭉게
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017801].name
   limit: do 40 znaków
   EN: Puffy Brume
   PL: Kłęby dymu
2. [[walpu5] Pasywka wroga [9017801] — opis] 자신에게 있는 [Smoke]의 효과로 받는 피해량이 증가하지 않고 대신 가하는 피해량이 증가함.
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017801].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Smoke]
   znaczenie tagów: [Smoke] = 연기 / Smoke
   EN: Instead of taking more damage due to [Smoke] on self, inflict more damage.
   PL: Efekt [Smoke] na sobie nie zwiększa otrzymywanych obrażeń, lecz zadawane.
3. [[walpu5] Pasywka wroga [9017802] — nazwa] 내연기관
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017802].name
   limit: do 40 znaków
   EN: Internal Combustion Engine
   PL: Silnik spalinowy
4. [[walpu5] Pasywka wroga [9017802] — opis] [Smoke]를 얻을 때, 추가로 1 얻음
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017802].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Smoke]
   znaczenie tagów: [Smoke] = 연기 / Smoke
   EN: When gaining [Smoke], gain 1 additional [Smoke]
   PL: Przy zyskiwaniu efektu [Smoke] zyskuje dodatkowo 1
5. [[walpu5] Pasywka wroga [9017803] — nazwa] 고기 톱니
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017803].name
   limit: do 40 znaków
   EN: Meat Gear
   PL: Mięsna zębatka
6. [[walpu5] Pasywka wroga [9017803] — opis] 전투 중 가장 먼저 적중하는 코인의 피해량 +10%
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017803].desc
   limit: do 120 znaków
   EN: The first Coin to connect in an Encounter deals +10% damage
   PL: Obrażenia pierwszej monety trafiającej w walce +10%
7. [[walpu5] Pasywka wroga [9017804] — nazwa] 생각 톱니
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017804].name
   limit: do 40 znaków
   EN: Thought Gear
   PL: Myślowa zębatka
8. [[walpu5] Pasywka wroga [9017804] — opis] 회피 스킬 사용시 기본 위력 +1
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017804].desc
   limit: do 120 znaków
   EN: On Evade Skill Use: Base Power +1
   PL: Przy użyciu umiejętności uniku: moc bazowa +1
9. [[walpu5] Pasywka wroga [9017805] — nazwa] 내연기관 이상
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017805].name
   limit: do 60 znaków
   EN: Internal Combustion Engine Malfunction
   PL: Awaria silnika spalinowego
10. [[walpu5] Pasywka wroga [9017805] — opis] 흐트러짐 상태가 되면, 자신의 [Smoke] 전부 소모
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017805].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Smoke]
   znaczenie tagów: [Smoke] = 연기 / Smoke
   EN: When Staggered, lose all [Smoke] on self
   PL: Po popadnięciu w przełamanie zużywa cały efekt [Smoke] na sobie
11. [[walpu5] Pasywka wroga [9018001] — nazwa] 고기 톱니: 강화
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018001].name
   limit: do 40 znaków
   EN: Meat Gear: Enhance
   PL: Mięsna zębatka: Wzmocnienie
12. [[walpu5] Pasywka wroga [9018001] — opis] 자신을 제외한 아군이 있다면, 턴 시작 시 모든 아군에게 [ParryingResultUp] 1, [AttackDmgUp] 2 부여 (대상당 최대 2번 적용)\n자신을 제외한 아군이 없다면, 턴 시작 시 [Smoke] 8 얻음
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018001].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [ParryingResultUp], [AttackDmgUp], [Smoke]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [Smoke] = 연기 / Smoke
   EN: If there are other surviving allies, apply 1 [ParryingResultUp] and 2 [AttackDmgUp] to all allies (2 times for each ally)\nIf ther eare no other surviving allies, gain 8 [Smoke] at Turn Start
   PL: Przy innych sojusznikach na początku tury nakłada na wszystkich sojuszników: [ParryingResultUp] 1, [AttackDmgUp] 2 (maks. 2 razy na cel)\nBez innych sojuszników na początku tury zyskuje: [Smoke] 8
13. [[walpu5] Pasywka wroga [9018002] — nazwa] 생각 톱니: 지연
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018002].name
   limit: do 40 znaków
   EN: Thought Gear: Delay
   PL: Myślowa zębatka: Opóźnienie
14. [[walpu5] Pasywka wroga [9018002] — opis] 이 캐릭터가 살아있으면 턴 종료 시 적이 생성되지 않는다.
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018002].desc
   limit: do 120 znaków
   EN: If this unit is alive, no enemies are generated at Turn End.
   PL: Dopóki ta postać żyje, na koniec tury nie pojawiają się nowi wrogowie.
15. [[walpu5] Pasywka wroga [9018003] — nazwa] 생각 톱니: 위해
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018003].name
   limit: do 40 znaków
   EN: Thought Gear: Risk
   PL: Myślowa zębatka: Ryzyko
16. [[walpu5] Pasywka wroga [9018003] — opis] 수비 스킬 사용시 수비 스킬의 기본 위력 +1
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018003].desc
   limit: do 120 znaków
   EN: On Defensive Skill Use: Defensive Skill Base Power +1
   PL: Przy użyciu umiejętności obronnej: moc bazowa tej umiejętności +1

## [walpu6] Wróg / część: Enemies-walpu6
- plik gry: `Enemies-walpu6.json`

17. [[walpu6] Wróg / część [1223] — nazwa] 절망의 기사
   źródło: Enemies-walpu6.json :: dataList[id=1223].name
   limit: do 40 znaków
   EN: The Knight of Despair
   PL: Rycerz Rozpaczy
18. [[walpu6] Wróg / część [1223] — opis] 적 잡몹
   źródło: Enemies-walpu6.json :: dataList[id=1223].desc
   limit: do 120 znaków
   EN: Enemy Unit
   PL: Wrodzy szeregowcy
19. [[walpu6] Wróg / część [122301] — nazwa] 몸통
   źródło: Enemies-walpu6.json :: dataList[id=122301].name
   limit: do 40 znaków
   EN: Body
   PL: Tułów
20. [[walpu6] Wróg / część [122301] — opis] 절기 부위
   źródło: Enemies-walpu6.json :: dataList[id=122301].desc
   limit: do 120 znaków
   EN: KoD Part
   PL: Część Rycerza Rozpaczy
21. [[walpu6] Wróg / część [1224] — nazwa] 잊혀진 기사의 검
   źródło: Enemies-walpu6.json :: dataList[id=1224].name
   limit: do 40 znaków
   EN: Sword of a Forgotten Knight
   PL: Miecz Zapomnianego Rycerza
22. [[walpu6] Wróg / część [1224] — opis] 적 잡몹
   źródło: Enemies-walpu6.json :: dataList[id=1224].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [[walpu6] Wróg / część [122401] — nazwa] 몸통
   źródło: Enemies-walpu6.json :: dataList[id=122401].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [[walpu6] Wróg / część [122401] — opis] 절기 칼 부위
   źródło: Enemies-walpu6.json :: dataList[id=122401].desc
   limit: do 120 znaków
   EN: KoD Sword Part
   PL: Część miecza Rycerza Rozpaczy
25. [[walpu6] Wróg / część [1225] — nazwa] 마음을 부수는 검
   źródło: Enemies-walpu6.json :: dataList[id=1225].name
   limit: do 40 znaków
   EN: Heart-breaking Sword
   PL: Miecz Kruszący Serca
26. [[walpu6] Wróg / część [1225] — opis] 적 잡몹
   źródło: Enemies-walpu6.json :: dataList[id=1225].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [[walpu6] Wróg / część [122501] — nazwa] 몸통
   źródło: Enemies-walpu6.json :: dataList[id=122501].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [[walpu6] Wróg / część [122501] — opis] 절기 칼 부위
   źródło: Enemies-walpu6.json :: dataList[id=122501].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [[walpu6] Wróg / część [1226] — nazwa] 마음을 찢는 검
   źródło: Enemies-walpu6.json :: dataList[id=1226].name
   limit: do 40 znaków
   EN: Heart-tearing Sword
   PL: Miecz Rozdzierający Serca
30. [[walpu6] Wróg / część [1226] — opis] 적 잡몹
   źródło: Enemies-walpu6.json :: dataList[id=1226].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [[walpu6] Wróg / część [122601] — nazwa] 몸통
   źródło: Enemies-walpu6.json :: dataList[id=122601].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [[walpu6] Wróg / część [122601] — opis] 절기 칼 부위
   źródło: Enemies-walpu6.json :: dataList[id=122601].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [[walpu6] Wróg / część [1227] — nazwa] 마음을 꿰뚫는 검
   źródło: Enemies-walpu6.json :: dataList[id=1227].name
   limit: do 40 znaków
   EN: Heart-piercing Sword
   PL: Miecz Przeszywający Serca
34. [[walpu6] Wróg / część [1227] — opis] 적 잡몹
   źródło: Enemies-walpu6.json :: dataList[id=1227].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [[walpu6] Wróg / część [122701] — nazwa] 몸통
   źródło: Enemies-walpu6.json :: dataList[id=122701].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [[walpu6] Wróg / część [122701] — opis] 절기 칼 부위
   źródło: Enemies-walpu6.json :: dataList[id=122701].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu6] Umiejętności wrogów / Anomalii — Skills_Abnormality-walpu6
- grupa rozdziału/trybu: `walpu6` · plik: `Skills_Abnormality-walpu6.json`

37. [Umiejętność wroga [122301] (ulepszenie 1) — nazwa] 쏟아지는 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122301].levelList[level=1].name
   limit: do 40 znaków
   EN: Cascading Despair
   PL: Nawałnica rozpaczy
38. [Umiejętność wroga [122301] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Sinking]이 4 이상 있으면, 코인 위력 +1\n[WinDuel] 남은 코인 갯수 만큼 [ColdBlackTear] 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122301].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [WinDuel], [ColdBlackTear]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [WhenUse] If target has 4+ [Sinking], Coin Power +1\n[WinDuel] Inflict [ColdBlackTear] equal to the # of remaining Coins
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 4: moc monety +1\n[WinDuel] Nakłada efekt [ColdBlackTear] o wartości równej liczbie pozostałych monet
39. [Umiejętność wroga [122301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
40. [Umiejętność wroga [122301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
41. [Umiejętność wroga [122301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność wroga [122302] (ulepszenie 1) — nazwa] 날카로운 눈물
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].name
   limit: do 40 znaków
   EN: Sharp Teardrops
   PL: Ostre łzy
43. [Umiejętność wroga [122302] (ulepszenie 1) — opis] [WhenUse] 대상에게 [Sinking]이 4 이상 있으면, 코인 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 기본 위력 +1\n[WinDuel] 남은 코인 갯수 만큼 [ColdBlackTear] 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [WinDuel], [ColdBlackTear]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [WinDuel] = [합 승리시] / [Clash Win]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [WhenUse] If target has 4+ [Sinking], Coin Power +1\n[WhenUse] If target has 20 or higher SP, Base Power +1\n[WinDuel] Inflict [ColdBlackTear] equal to the # of remaining Coins
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 4: moc monety +1\n[WhenUse] Jeśli Poczytalność celu wynosi co najmniej 20: moc bazowa +1\n[WinDuel] Nakłada efekt [ColdBlackTear] o wartości równej liczbie pozostałych monet
44. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
46. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
47. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność wroga [122302] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność wroga [122303] (ulepszenie 1) — nazwa] 흐르는 절망 어린 눈물
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].name
   limit: do 40 znaków
   EN: River of Despairing Tears
   PL: Rzeka łez rozpaczy
51. [Umiejętność wroga [122303] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4 당 기본 위력 +1 (최대 2)\n[WhenUse] 대상에게 [ColdBlackTear]이 1 이상 있다면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [ColdBlackTear], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +1 for every 4 [Sinking] on target (max 2)\n[WhenUse] If target has 1+ [ColdBlackTear], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Za każde 4 punkty efektu [Sinking] celu: moc bazowa +1 (maks. 2)\n[WhenUse] Jeśli cel ma efekt [ColdBlackTear] o wartości co najmniej 1: moc monety +1\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
52. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
53. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ColdBlackTear]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [ColdBlackTear] 1
54. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 4, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność wroga [122303] (ulepszenie 1) — moneta 5, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Umiejętność wroga [122304] (ulepszenie 1) — nazwa] 나누자 무뎌지는 슬픔
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122304].levelList[level=1].name
   limit: do 40 znaków
   EN: Shared Sorrow, Dulled
   PL: Dzielony smutek tępieje
63. [Umiejętność wroga [122304] (ulepszenie 1) — opis] [WhenUse] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ColdBlackTear]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [WhenUse] Inflict 1 [ColdBlackTear]
   PL: [WhenUse] Nakłada: [ColdBlackTear] 1
64. [Umiejętność wroga [122304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [ColdBlackTear]이 3 이상 있다면, [Vulnerable] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ColdBlackTear], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] If target has 3+ [ColdBlackTear], inflict 1 [Vulnerable]
   PL: [OnSucceedAttack] Jeśli cel ma efekt [ColdBlackTear] o wartości co najmniej 3, nakłada: [Vulnerable] 1
65. [Umiejętność wroga [122305] (ulepszenie 1) — nazwa] 거세게 쏟아지는 텅 빈 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122305].levelList[level=1].name
   limit: do 50 znaków
   EN: Violent Cascade of Hollow Despair
   PL: Gwałtowna nawałnica pustej rozpaczy
66. [Umiejętność wroga [122305] (ulepszenie 1) — opis] [ColdBlackTear]이 가장 많은 대상을 우선 공격함\n[WhenUse] 메인 대상에게 [ColdBlackTear]이 5 이상 있다면, 코인 위력 +5
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122305].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [ColdBlackTear], [WhenUse]
   znaczenie tagów: [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears; [WhenUse] = [사용시] / [On Use]
   EN: Prioritizes targets with the most [ColdBlackTear]\n[WhenUse] If the main target has 5+ [ColdBlackTear], Coin Power +5
   PL: Atakuje najpierw cel z najwyższą wartością efektu [ColdBlackTear]\n[WhenUse] Jeśli [ColdBlackTear] głównego celu to co najmniej 5: moc monety +5
67. [Umiejętność wroga [122305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Umiejętność wroga [122305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 최대 체력의 ([ColdBlackTear] 수치 x 6)%만큼 고정 피해를 주고, 대상의 모든 [ColdBlackTear] 제거
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [UnBrokenCoinOnSucceedAttack] Deal fixed damage equal to ([ColdBlackTear] Stack on target x 6)% of target's max HP, then remove all [ColdBlackTear] on target
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje stałe obrażenia równe (wartość [ColdBlackTear] x 6)% maks. HP celu i usuwa cały efekt [ColdBlackTear] celu
69. [Umiejętność wroga [122306] (ulepszenie 1) — nazwa] 아르카나 티어 앤 피어스
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].name
   limit: do 40 znaków
   EN: Arcana: Tear and Pierce
   PL: Arcana: Tear and Pierce
70. [Umiejętność wroga [122306] (ulepszenie 1) — opis] 아르카나[TabExplain] 슬레이브를 사용하는 적이 있고, 자신에게 [CollapsedPride]가 없으면 사용함
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [CollapsedPride]
   znaczenie tagów: [CollapsedPride] = 무너져 내린 긍지 / Crumbled Pride
   EN: Uses this Skill when an enemy uses Arcana[TabExplain] Slave, and when this unit does not have [CollapsedPride]\nCounterattacks only Arcana Slave
   PL: Używa tej umiejętności, gdy jest wróg używający Arcana[TabExplain] Slave, a ta jednostka nie ma efektu [CollapsedPride]
71. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [ColdBlackTear] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [OnSucceedAttack] Inflict 2 [ColdBlackTear]
   PL: [OnSucceedAttack] Nakłada: [ColdBlackTear] 2
73. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [OnSucceedAttack] Inflict 1 [ColdBlackTear]
   PL: [OnSucceedAttack] Nakłada: [ColdBlackTear] 1
75. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ColdBlackTear] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność wroga [122306] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 대상의 최대 체력의 ([ColdBlackTear] 수치 x 6)%만큼 고정 피해를 주고, 대상의 모든 [ColdBlackTear] 제거 (내성 무시)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122306].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [OnSucceedAttack] Deal fixed damage equal to ([ColdBlackTear] Stack on target x 6)% of target's max HP, then remove all [ColdBlackTear] on target (ignores Resistances)
   PL: [OnSucceedAttack] Zadaje stałe obrażenia równe (wartość [ColdBlackTear] x 6)% maks. HP celu i usuwa cały efekt [ColdBlackTear] celu (ignoruje odporności)
81. [Umiejętność wroga [122401] (ulepszenie 1) — nazwa] 빛바랜 믿음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122401].levelList[level=1].name
   limit: do 40 znaków
   EN: Faded Faith
   PL: Wyblakła wiara
82. [Umiejętność wroga [122401] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122401].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Clash Power +1 for every 4 [Sinking] on target (max 2)\n[WhenUse] If target has 10 or higher SP, Base Power +1\n[WhenUse] If target has 20 or higher SP, Coin Power +1
   PL: [WhenUse] Za każde 4 punkty efektu [Sinking] celu: siła starcia +1 (maks. 2)\n[WhenUse] Jeśli Poczytalność celu wynosi co najmniej 10: moc bazowa +1\n[WhenUse] Jeśli Poczytalność celu wynosi co najmniej 20: moc monety +1
83. [Umiejętność wroga [122401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Umiejętność wroga [122401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Umiejętność wroga [122402] (ulepszenie 1) — nazwa] 닳아버린 긍지
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122402].levelList[level=1].name
   limit: do 40 znaków
   EN: Weathered Pride
   PL: Wytarta Duma
86. [Umiejętność wroga [122402] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122402].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność wroga [122402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
88. [Umiejętność wroga [122402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Umiejętność wroga [122402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Umiejętność wroga [122403] (ulepszenie 1) — nazwa] 끝없는 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].name
   limit: do 40 znaków
   EN: Endless Despair
   PL: Niekończąca się rozpacz
91. [Umiejętność wroga [122403] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [122403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Umiejętność wroga [122403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność wroga [122403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [122403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność wroga [122404] (ulepszenie 1) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122404].levelList[level=1].name
   limit: do 40 znaków
   EN: Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami
97. [Umiejętność wroga [122404] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +5 (최대 10)\n[WhenUse] 대상에게 [ColdBlackTear]이 있다면, 최종 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122404].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [ColdBlackTear]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [WhenUse] Coin Power +5 for every 6 [Sinking] on target (max 10)\n[WhenUse] If target has [ColdBlackTear], Final Power +1
   PL: [WhenUse] Za każde 6 punktów efektu [Sinking] celu: moc monety +5 (maks. 10)\n[WhenUse] Jeśli cel ma efekt [ColdBlackTear]: moc końcowa +1
98. [Umiejętność wroga [122404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]이 6 이상이라면, 다음 턴에 [DefenseDown] (대상의 [Sinking]수치 / 10)만큼 부여 (소수점 버림)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] If target has 6+ [Sinking], inflict ([Sinking] on target / 10) [DefenseDown] next turn (rounded down)
   PL: [OnSucceedAttack] Jeśli [Sinking] celu wynosi co najmniej 6, nakłada na następną turę: [DefenseDown] o wartości równej (wartość [Sinking] celu / 10), z zaokrągleniem w dół
99. [Umiejętność wroga [122405] (ulepszenie 1) — nazwa] 비통이 맺힌 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122405].levelList[level=1].name
   limit: do 40 znaków
   EN: Sword Laced with Grief
   PL: Miecz spowity żalem
100. [Umiejętność wroga [122405] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +3 (최대 6)\n[WhenUse] 대상의 [ColdBlackTear] 1당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122405].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Sinking], [ColdBlackTear]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [WhenUse] Coin Power +3 for every 6 [Sinking] on target (max 6)\n[WhenUse] Base Power +1 for every [ColdBlackTear] Count on target (max 3)
   PL: [WhenUse] Za każde 6 punktów efektu [Sinking] celu: moc monety +3 (maks. 6)\n[WhenUse] Za każdy 1 punkt efektu [ColdBlackTear] celu: moc bazowa +1 (maks. 3)
101. [Umiejętność wroga [122405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Umiejętność wroga [122405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 (스킬 위력)%만큼 추가 우울 피해를 줌 (최대 30)\n- 대상에게 [ColdBlackTear]이 2 이상 있을 경우 한번 더 추가 우울 피해를 줌
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [UnBrokenCoinOnSucceedAttack], [ColdBlackTear]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears
   EN: [UnBrokenCoinOnSucceedAttack] Deal bonus Gloom damage equal to (Skill Power)% of target's max HP (max 30)\n- If target has 2+ [ColdBlackTear], deal bonus Gloom damage again
   PL: [UnBrokenCoinOnSucceedAttack] Zadaje dodatkowe obrażenia od Przygnębienia równe (moc umiejętności)% maks. HP (maks. 30)\n- Jeśli cel ma efekt [ColdBlackTear] o wartości co najmniej 2, zadaje je jeszcze raz
103. [Umiejętność wroga [122501] (ulepszenie 1) — nazwa] 빛바랜 믿음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122501].levelList[level=1].name
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Umiejętność wroga [122501] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122501].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Umiejętność wroga [122501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność wroga [122501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Umiejętność wroga [122502] (ulepszenie 1) — nazwa] 닳아버린 긍지
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122502].levelList[level=1].name
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Umiejętność wroga [122502] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122502].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Umiejętność wroga [122502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Umiejętność wroga [122502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Umiejętność wroga [122502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Umiejętność wroga [122503] (ulepszenie 1) — nazwa] 끝없는 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].name
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Umiejętność wroga [122503] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność wroga [122503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Umiejętność wroga [122503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Umiejętność wroga [122503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność wroga [122503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność wroga [122504] (ulepszenie 1) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122504].levelList[level=1].name
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność wroga [122504] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +5 (최대 10)\n[WhenUse] 대상에게 [ColdBlackTear]이 있다면, 최종 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122504].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność wroga [122504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]이 6 이상이라면, 다음 턴에 [DefenseDown] (대상의 [Sinking]수치 / 10)만큼 부여 (소수점 버림)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [Umiejętność wroga [122505] (ulepszenie 1) — nazwa] 비통이 맺힌 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122505].levelList[level=1].name
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność wroga [122505] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +3 (최대 6)\n[WhenUse] 대상의 [ColdBlackTear] 1당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122505].levelList[level=1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Umiejętność wroga [122505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność wroga [122505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 (스킬 위력)%만큼 추가 우울 피해를 줌 (최대 30)\n- 대상에게 [ColdBlackTear]이 2 이상 있을 경우 한번 더 추가 우울 피해를 줌
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność wroga [122601] (ulepszenie 1) — nazwa] 빛바랜 믿음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122601].levelList[level=1].name
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Umiejętność wroga [122601] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122601].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność wroga [122601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność wroga [122601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [122602] (ulepszenie 1) — nazwa] 닳아버린 긍지
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122602].levelList[level=1].name
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność wroga [122602] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122602].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Umiejętność wroga [122602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność wroga [122602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [122602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Umiejętność wroga [122603] (ulepszenie 1) — nazwa] 끝없는 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].name
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [122603] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność wroga [122603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [122603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [122603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność wroga [122603] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122603].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność wroga [122604] (ulepszenie 1) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122604].levelList[level=1].name
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Umiejętność wroga [122604] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +5 (최대 10)\n[WhenUse] 대상에게 [ColdBlackTear]이 있다면, 최종 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122604].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność wroga [122604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]이 6 이상이라면, 다음 턴에 [DefenseDown] (대상의 [Sinking]수치 / 10)만큼 부여 (소수점 버림)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność wroga [122605] (ulepszenie 1) — nazwa] 비통이 맺힌 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122605].levelList[level=1].name
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność wroga [122605] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +3 (최대 6)\n[WhenUse] 대상의 [ColdBlackTear] 1당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122605].levelList[level=1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność wroga [122605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [Umiejętność wroga [122605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 (스킬 위력)%만큼 추가 우울 피해를 줌 (최대 30)\n- 대상에게 [ColdBlackTear]이 2 이상 있을 경우 한번 더 추가 우울 피해를 줌
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Umiejętność wroga [122701] (ulepszenie 1) — nazwa] 빛바랜 믿음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122701].levelList[level=1].name
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność wroga [122701] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122701].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Umiejętność wroga [122701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Umiejętność wroga [122701] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Umiejętność wroga [122702] (ulepszenie 1) — nazwa] 닳아버린 긍지
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122702].levelList[level=1].name
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [122702] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122702].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność wroga [122702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność wroga [122702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność wroga [122702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność wroga [122703] (ulepszenie 1) — nazwa] 끝없는 절망
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].name
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność wroga [122703] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 4당 합 위력 +1 (최대 2)\n[WhenUse] 대상의 정신력이 10 이상이라면, 기본 위력 +1\n[WhenUse] 대상의 정신력이 20 이상이라면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność wroga [122703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność wroga [122703] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność wroga [122703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [122703] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność wroga [122704] (ulepszenie 1) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122704].levelList[level=1].name
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność wroga [122704] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +5 (최대 10)\n[WhenUse] 대상에게 [ColdBlackTear]이 있다면, 최종 위력 +1
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122704].levelList[level=1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [122704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking]이 6 이상이라면, 다음 턴에 [DefenseDown] (대상의 [Sinking]수치 / 10)만큼 부여 (소수점 버림)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność wroga [122705] (ulepszenie 1) — nazwa] 비통이 맺힌 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122705].levelList[level=1].name
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Umiejętność wroga [122705] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking] 6당 코인 위력 +3 (최대 6)\n[WhenUse] 대상의 [ColdBlackTear] 1당, 기본 위력 +1 (최대 3)
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122705].levelList[level=1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność wroga [122705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność wroga [122705] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 최대 체력의 (스킬 위력)%만큼 추가 우울 피해를 줌 (최대 30)\n- 대상에게 [ColdBlackTear]이 2 이상 있을 경우 한번 더 추가 우울 피해를 줌
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu6] Pasywka wroga: Passives_Abnormality-walpu6
- plik gry: `Passives_Abnormality-walpu6.json`

169. [[walpu6] Pasywka wroga [122301] — nazwa] 절망의 기사
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122301].name
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [[walpu6] Pasywka wroga [122301] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Sinking] 효과를 발동하지 않음 (횟수 차감하지 않음)
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122301].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [SuperCoin]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Takes -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\nIf this unit hits with a Cracked [SuperCoin], it does not activate the target's [Sinking] effect (does not consume Count either)
   PL: Obrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50% (z zaokrągleniem w dół)\nGdy trafia własna zniszczona [SuperCoin], nie wywołuje efektu [Sinking] celu (nie zużywa licznika)
171. [[walpu6] Pasywka wroga [122302] — nazwa] 흐르는 무력한 눈물
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122302].name
   limit: do 40 znaków
   EN: River of Helpless Tears
   PL: Rzeka bezradnych łez
172. [[walpu6] Pasywka wroga [122302] — opis] 턴 시작 시 필드에 있는 검 중 [HelplessTear]을 지니고 있는 검이 하나도 없다면, 임의의 검 1개에게 [HelplessTear] 부여 (턴 당 1회, [HelplessTear]이 있는 검이 있는 경우 발동하지 않음)
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122302].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [HelplessTear]
   znaczenie tagów: [HelplessTear] = 무력한 눈물 / Helpless Tears
   EN: Turn Start: if none of the swords on the field have [HelplessTear], apply [HelplessTear] to 1 random sword (once per turn; does not activate if a sword has [HelplessTear])
   PL: Jeśli na początku tury żaden miecz na polu nie ma efektu [HelplessTear], nakłada na 1 losowy miecz: [HelplessTear] (1 raz na turę; nie działa, gdy któryś miecz już go ma)
173. [[walpu6] Pasywka wroga [122303] — nazwa] 볼품없는 긍지
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122303].name
   limit: do 40 znaków
   EN: Hollow Pride
   PL: Marna duma
174. [[walpu6] Pasywka wroga [122303] — opis] 첫번째 흐트러짐 이후 턴 종료 시 [ColdBlackTear]을 5 이상 가지고 있는 수감자가 있다면 다음 턴에 광역기를 사용함\n첫번째 흐트러짐 이후 턴 종료 시 모든 수감자에게 [ColdBlackTear]이 있다면, 다음 턴에 [SignOfDespair]를 획득함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122303].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [ColdBlackTear], [SignOfDespair]
   znaczenie tagów: [ColdBlackTear] = 차갑고 검은 눈물 / Cold, Black Tears; [SignOfDespair] = 절망의 가호 / Blessing of Despair
   EN: Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [ColdBlackTear], uses an AoE Skill next turn\nTurn End after getting Staggered for the first time: if all Sinners have [ColdBlackTear], gain [SignOfDespair] next turn
   PL: Po pierwszym przełamaniu: jeśli na koniec tury któryś Grzesznik ma efekt [ColdBlackTear] o wartości co najmniej 5, w następnej turze używa ataku obszarowego\nPo pierwszym przełamaniu: jeśli na koniec tury wszyscy Grzesznicy mają efekt [ColdBlackTear], w następnej turze zyskuje: [SignOfDespair]
175. [[walpu6] Pasywka wroga [122304] — nazwa] 나눠가지는 슬픔
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122304].name
   limit: do 40 znaków
   EN: Shared Sorrow
   PL: Dzielony smutek
176. [[walpu6] Pasywka wroga [122304] — opis] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 잊혀진 기사의 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122304].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon a Forgotten Knight's Sword next turn
   PL: Po pierwszym przełamaniu w następnej turze usuwa przełamanie i co turę zyskuje: [Protection] 10 oraz 500 pkt Tarczy\nW następnej turze przyzywa Miecz Zapomnianego Rycerza
177. [[walpu6] Pasywka wroga [122305] — nazwa] 닳디 닳은 기사
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122305].name
   limit: do 40 znaków
   EN: Weathered Knight
   PL: Wysłużony rycerz
178. [[walpu6] Pasywka wroga [122305] — opis] 검이 자신에게 꽂힐 때 마다 매 턴마다 얻는 [Protection]를 3, 보호막을 100 감소하고, [CollapsedPride]를 1 얻음\n자신의 [CollapsedPride]가 3일 경우 [Protection]와 보호막을 더 이상 얻지 않고 다음 턴에 흐트러짐 상태가 되고 [WornOutKnight]를 얻음
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122305].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [Protection], [CollapsedPride], [WornOutKnight]
   znaczenie tagów: [Protection] = 보호 / Protection; [CollapsedPride] = 무너져 내린 긍지 / Crumbled Pride; [WornOutKnight] = 닳디 닳은 기사 / Weathered Knight
   EN: Every time a sword pierces this unit, gain 1 [CollapsedPride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100\nAt 3 [CollapsedPride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [WornOutKnight]
   PL: Za każdym razem, gdy miecz wbija się w tę jednostkę, zyskiwany co turę efekt [Protection] maleje o 3, a Tarcza o 100; zyskuje: [CollapsedPride] 1\nGdy [CollapsedPride] na sobie wynosi 3, nie przyrastają już efekt [Protection] ani Tarcza, a w następnej turze popada w przełamanie i zyskuje: [WornOutKnight]
179. [[walpu6] Pasywka wroga [122306] — nazwa] 하나 남은 정의
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122306].name
   limit: do 40 znaków
   EN: One Last Justice
   PL: Ostatnia sprawiedliwość
180. [[walpu6] Pasywka wroga [122306] — opis] 자신에게 [WornOutKnight]가 있는 상태로 아르카나[TabExplain] 슬레이브 적중시, 체력이 5% 미만으로 떨어지지 않고, 턴 종료 시 자결함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122306].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [WornOutKnight], [TabExplain]
   znaczenie tagów: [WornOutKnight] = 닳디 닳은 기사 / Weathered Knight
   EN: When this unit is hit by ARCANA[TabExplain] SLAVE while it has [WornOutKnight]: does not lose HP below 5%, and kills itself at Turn End
   PL: Po trafieniu przez Arcana[TabExplain] Slave, gdy ma efekt [WornOutKnight], HP nie spada poniżej 5%, a na koniec tury odbiera sobie życie
181. [[walpu6] Pasywka wroga [122307] — nazwa] 나눠가지는 슬픔
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122307].name
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [[walpu6] Pasywka wroga [122307] — opis] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 마음을 부수는 검, 마음을 찢는 검, 마음을 꿰뚫는 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122307].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword next turn
   PL: Po pierwszym przełamaniu w następnej turze usuwa przełamanie i co turę zyskuje: [Protection] 10 oraz 500 pkt Tarczy\nW następnej turze przyzywa Miecz Kruszący Serca, Miecz Rozdzierający Serca i Miecz Przeszywający Serca
183. [[walpu6] Pasywka wroga [122308] — nazwa] 하나 남은 정의
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122308].name
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [[walpu6] Pasywka wroga [122308] — opis] 자신에게 [WornOutKnight]가 있고 체력이 600 미만인 상태로 아르카나[TabExplain] 슬레이브 적중시, 체력이 5% 미만으로 떨어지지 않고, 턴 종료 시 자결함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122308].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [WornOutKnight], [TabExplain]
   znaczenie tagów: [WornOutKnight] = 닳디 닳은 기사 / Weathered Knight
   EN: When this unit is hit by ARCANA[TabExplain] SLAVE while it has [WornOutKnight] and is at less than 600 HP: does not lose HP below 5%, and kills itself at Turn End
   PL: Po trafieniu przez Arcana[TabExplain] Slave, gdy ma efekt [WornOutKnight] i poniżej 600 HP, HP nie spada poniżej 5%, a na koniec tury odbiera sobie życie
185. [[walpu6] Pasywka wroga [122401] — nazwa] 절망을 찌르는 검
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122401].name
   limit: do 40 znaków
   EN: Despair-piercing Sword
   PL: Miecz przebijający rozpacz
186. [[walpu6] Pasywka wroga [122401] — opis] [HelplessTear]이 있는 검이 체력이 0이 되면, 절망의 기사에게 꽂힘
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122401].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [HelplessTear], [TabExplain]
   znaczenie tagów: [HelplessTear] = 무력한 눈물 / Helpless Tears
   EN: If a sword with [HelplessTear] reaches 0 HP, it stabs the Knight of Despair[TabExplain]
   PL: Gdy HP miecza z efektem [HelplessTear] spadnie do 0, wbija się on w Rycerza Rozpaczy
187. [[walpu6] Pasywka wroga [122402] — nazwa] 잊혀진 기사의 검
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122402].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [[walpu6] Pasywka wroga [122402] — opis] 자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Sinking] 효과를 발동하지 않음
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122402].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [SuperCoin], [Sinking]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Sinking] = 침잠 / Sinking
   EN: If this unit hits with a Cracked [SuperCoin], it does not activate the target's [Sinking] effect
   PL: Gdy trafia własna zniszczona [SuperCoin], nie wywołuje efektu [Sinking] celu
189. [[walpu6] Pasywka wroga [122403] — nazwa] 칼 끝이 향하는 건 보호해 주지 못한 모든 이들
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122403].name
   limit: do 80 znaków
   EN: The Sword Points Toward Those Who Could Not be Protected
   PL: Ostrze wskazuje wszystkich, których nie zdołałam ochronić
190. [[walpu6] Pasywka wroga [122403] — opis] [ChasingArcana]를 지닌 적이 있다면, 그 대상을 우선 타겟 지정함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122403].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChasingArcana]
   znaczenie tagów: [ChasingArcana] = 영창 - 아르카나 슬레이브 / Chanting - Arcana Slave
   EN: If there is an enemy with [ChasingArcana], prioritizes that unit
   PL: Jeśli któryś wróg ma efekt [ChasingArcana], obiera go za cel w pierwszej kolejności
191. [[walpu6] Pasywka wroga [122404] — nazwa] 휴식
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122404].name
   limit: do 40 znaków
   EN: Respite
   PL: Odpoczynek
192. [[walpu6] Pasywka wroga [122404] — opis] [HelplessTear]이 없는 상태에서 체력이 1 미만으로 감소하지 않음.\n턴 종료 시 [HelplessTear]이 없는 상태에서 체력이 1일 경우, 체력을 최대로 회복함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122404].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [HelplessTear]
   znaczenie tagów: [HelplessTear] = 무력한 눈물 / Helpless Tears
   EN: This unit's HP does not drop below 1 when it does not have [HelplessTear]\nTurn End: if this unit's HP drops to 1 when it does not have [HelplessTear], heals back to full HP
   PL: Bez efektu [HelplessTear] HP nie spada poniżej 1.\nJeśli na koniec tury bez efektu [HelplessTear] HP wynosi 1, odzyskuje pełne HP
193. [[walpu6] Pasywka wroga [122405] — nazwa] 절망을 찌르는 검
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122405].name
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [[walpu6] Pasywka wroga [122405] — opis] [HelplessTear]이 있는 검이 체력이 0이 되면, 절망의 기사에게 꽂히고, 다음 턴에 임의의 검 1개에게 자신의 물리 내성 중 취약인 내성을 똑같이 취약으로 바꿈
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122405].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [HelplessTear], [TabExplain]
   znaczenie tagów: [HelplessTear] = 무력한 눈물 / Helpless Tears
   EN: If a sword with [HelplessTear] reaches 0 HP, it stabs the Knight of Despair[TabExplain]; then, transfers its Fatal Resistance value to 1 other random Sword next turn
   PL: Gdy HP miecza z efektem [HelplessTear] spadnie do 0, wbija się on w Rycerza Rozpaczy, a w następnej turze 1 losowy miecz zyskuje te same Podatności fizyczne, które ma ten miecz

## [walpu8] Wróg / część: Enemies-walpu8
- plik gry: `Enemies-walpu8.json`

195. [[walpu8] Wróg / część [1366] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1366].name
   limit: do 40 znaków
   EN: BongBong [Orange]
   PL: Bąbąbek [pomarańczowy]
196. [[walpu8] Wróg / część [1366] — opis] 여명 시련 - 무리 이동 준비 1
   źródło: Enemies-walpu8.json :: dataList[id=1366].desc
   limit: do 120 znaków
   EN: Dawn Ordeal - Swarm Movement Prep 1
   PL: Próba Świtu - Przygotowanie do Wędrówki Stada 1
197. [[walpu8] Wróg / część [136601] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136601].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [[walpu8] Wróg / część [136601] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136601].desc
   limit: do 120 znaków
   EN: BongBong [Orange] Body
   PL: Bąbąbek [pomarańczowy] - tułów
199. [[walpu8] Wróg / część [1367] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1367].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [[walpu8] Wróg / część [1367] — opis] 여명 시련 - 무리 이동 준비 2
   źródło: Enemies-walpu8.json :: dataList[id=1367].desc
   limit: do 120 znaków
   EN: Dawn Ordeal - Swarm Movement Prep 2
   PL: Próba Świtu - Przygotowanie do Wędrówki Stada 2
201. [[walpu8] Wróg / część [136701] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136701].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [[walpu8] Wróg / część [136701] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136701].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [[walpu8] Wróg / część [1368] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1368].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [[walpu8] Wróg / część [1368] — opis] 여명 시련 - 무리 이동 준비 3
   źródło: Enemies-walpu8.json :: dataList[id=1368].desc
   limit: do 120 znaków
   EN: Dawn Ordeal - Swarm Movement Prep 3
   PL: Próba Świtu - Przygotowanie do Wędrówki Stada 3
205. [[walpu8] Wróg / część [136801] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136801].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [[walpu8] Wróg / część [136801] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136801].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [[walpu8] Wróg / część [1369] — nazwa] 큥큥이[오렌지맛 착즙기]
   źródło: Enemies-walpu8.json :: dataList[id=1369].name
   limit: do 50 znaków
   EN: BunBun [Juicy Squeezer - Orange]
   PL: Bąbąbek [wyciskarka - pomarańcza]
208. [[walpu8] Wróg / część [1369] — opis] 어스름 시련
   źródło: Enemies-walpu8.json :: dataList[id=1369].desc
   limit: do 120 znaków
   EN: Ordeal of Dusk
   PL: Próba Zmierzchu
209. [[walpu8] Wróg / część [136901] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136901].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [[walpu8] Wróg / część [136901] — opis] 큥큥이[오렌지맛 착즙기] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=136901].desc
   limit: do 120 znaków
   EN: BunBun [Juicy Squeezer - Orange] Body
   PL: Bąbąbek [wyciskarka - pomarańcza] - tułów
211. [[walpu8] Wróg / część [1370] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1370].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [[walpu8] Wróg / część [1370] — opis] 여명 시련 - 무리 이동 준비 1
   źródło: Enemies-walpu8.json :: dataList[id=1370].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [[walpu8] Wróg / część [137001] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137001].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [[walpu8] Wróg / część [137001] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137001].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [[walpu8] Wróg / część [1371] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1371].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [[walpu8] Wróg / część [1371] — opis] 여명 시련 - 무리 이동 준비 2
   źródło: Enemies-walpu8.json :: dataList[id=1371].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [[walpu8] Wróg / część [137101] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137101].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [[walpu8] Wróg / część [137101] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137101].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [[walpu8] Wróg / część [1372] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1372].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [[walpu8] Wróg / część [1372] — opis] 여명 시련 - 무리 이동 준비 3
   źródło: Enemies-walpu8.json :: dataList[id=1372].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [[walpu8] Wróg / część [137201] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137201].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [[walpu8] Wróg / część [137201] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137201].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [[walpu8] Wróg / część [1373] — nazwa] 큥큥이[오렌지맛 착즙기]
   źródło: Enemies-walpu8.json :: dataList[id=1373].name
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [[walpu8] Wróg / część [1373] — opis] 어스름 시련
   źródło: Enemies-walpu8.json :: dataList[id=1373].desc
   (powtórzenie elementu 208 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [[walpu8] Wróg / część [137301] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137301].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [[walpu8] Wróg / część [137301] — opis] 큥큥이[오렌지맛 착즙기] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137301].desc
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [[walpu8] Wróg / część [1374] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1374].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [[walpu8] Wróg / część [1374] — opis] 여명 시련 - 무리 이동 준비 1
   źródło: Enemies-walpu8.json :: dataList[id=1374].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [[walpu8] Wróg / część [137401] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137401].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [[walpu8] Wróg / część [137401] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137401].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [[walpu8] Wróg / część [1375] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1375].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [[walpu8] Wróg / część [1375] — opis] 여명 시련 - 무리 이동 준비 2
   źródło: Enemies-walpu8.json :: dataList[id=1375].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [[walpu8] Wróg / część [137501] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137501].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [[walpu8] Wróg / część [137501] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137501].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [[walpu8] Wróg / część [1376] — nazwa] 뀽뀽이[오렌지맛]
   źródło: Enemies-walpu8.json :: dataList[id=1376].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [[walpu8] Wróg / część [1376] — opis] 여명 시련 - 무리 이동 준비 3
   źródło: Enemies-walpu8.json :: dataList[id=1376].desc
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [[walpu8] Wróg / część [137601] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137601].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [[walpu8] Wróg / część [137601] — opis] 뀽뀽이[오렌지맛] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137601].desc
   (powtórzenie elementu 198 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [[walpu8] Wróg / część [1377] — nazwa] 큥큥이[오렌지맛 착즙기]
   źródło: Enemies-walpu8.json :: dataList[id=1377].name
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [[walpu8] Wróg / część [1377] — opis] 어스름 시련
   źródło: Enemies-walpu8.json :: dataList[id=1377].desc
   (powtórzenie elementu 208 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [[walpu8] Wróg / część [137701] — nazwa] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137701].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [[walpu8] Wróg / część [137701] — opis] 큥큥이[오렌지맛 착즙기] 몸통
   źródło: Enemies-walpu8.json :: dataList[id=137701].desc
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu8] Umiejętności wrogów / Anomalii — Skills_Abnormality-walpu8
- grupa rozdziału/trybu: `walpu8` · plik: `Skills_Abnormality-walpu8.json`

243. [Umiejętność wroga [136601] (ulepszenie 1) — nazwa] 달려들기
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136601].levelList[level=1].name
   limit: do 40 znaków
   EN: Pounce
   PL: Doskok
244. [Umiejętność wroga [136601] (ulepszenie 1) — opis] 체력 비율이 가장 높은 대상 우선 공격\n[WhenUse] 대상에게 [Laceration]이 4이상 있으면, 기본 위력 +1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136601].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Prioritizes targets with the highest HP percentage\n[WhenUse] If target has 4+ [Laceration], Base Power +1
   PL: Atakuje najpierw cel o najwyższym procencie HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc bazowa +1
245. [Umiejętność wroga [136601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
246. [Umiejętność wroga [136602] (ulepszenie 1) — nazwa] 깨물어 먹기
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136602].levelList[level=1].name
   limit: do 40 znaków
   EN: Gnawing Gobble
   PL: Pochrupywanie
247. [Umiejętność wroga [136602] (ulepszenie 1) — opis] 체력 비율이 가장 높은 대상 우선 공격\n[WhenUse] 대상에게 [Laceration]이 4이상 있으면, 기본 위력 +1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136602].levelList[level=1].desc
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Umiejętność wroga [136602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있을 경우, 다음 턴에 [PenetrateResistDown] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration], [PenetrateResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed; [PenetrateResistDown] = 관통 내성 약화 / Pierce Resist Down
   EN: [OnSucceedAttack] If target has [Laceration], Inflict 2 [PenetrateResistDown] next turn
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration], nakłada na następną turę: [PenetrateResistDown] 2
249. [Umiejętność wroga [136602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
250. [Umiejętność wroga [136603] (ulepszenie 1) — nazwa] 오렌지맛 버블 보충
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136603].levelList[level=1].name
   limit: do 50 znaków
   EN: Orange-flavored Bubble Supplement
   PL: Uzupełnienie bąbelków o smaku pomarańczy
251. [Umiejętność wroga [136603] (ulepszenie 1) — opis] 체력 비율이 가장 높은 대상 우선 공격\n[WhenUse] 대상에게 [Laceration]이 4이상 있으면, 코인 위력 +1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136603].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Prioritizes targets with the highest HP percentage\n[WhenUse] If target has 4+ [Laceration], Coin Power +1
   PL: Atakuje najpierw cel o najwyższym procencie HP\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1
252. [Umiejętność wroga [136603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
253. [Umiejętność wroga [136603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [136603] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
255. [Umiejętność wroga [136604] (ulepszenie 1) — nazwa] 버블 풍미 더하기
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].name
   limit: do 40 znaków
   EN: Add a Note of Bubbly Flavor
   PL: Szczypta bąbelkowego smaku
256. [Umiejętność wroga [136604] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 2)
   PL: [WhenUse] Moc monety +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)
257. [Umiejętność wroga [136604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있을 경우, 다음 턴에 [PenetrateResistDown] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność wroga [136604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność wroga [136604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [136604] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [136604] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136604].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Umiejętność wroga [136605] (ulepszenie 1) — nazwa] 무리 이동
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136605].levelList[level=1].name
   limit: do 40 znaków
   EN: Herd Migration
   PL: Wędrówka stada
263. [Umiejętność wroga [136605] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [Binding] 2 부여\n[EndBattle] 자신의 [RunHallway]소멸 후 [NextHallway] 발동
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136605].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedEvade], [Binding], [EndBattle], [RunHallway], [NextHallway]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind; [EndBattle] = [턴 종료 시] / [Turn End]; [RunHallway] = 무리 이동 준비 / Preparing Herd Migration; [NextHallway] = 무리 이주 / Herd Relocation
   EN: [OnSucceedEvade] Inflict 2 [Binding] next turn\n[EndBattle] [RunHallway] expires; then, activate [NextHallway]
   PL: [OnSucceedEvade] Nakłada na następną turę: [Binding] 2\n[EndBattle] [RunHallway] na sobie znika, po czym aktywuje się: [NextHallway]
264. [Umiejętność wroga [136901] (ulepszenie 1) — nazwa] 씹어 먹기
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136901].levelList[level=1].name
   limit: do 40 znaków
   EN: Chomping Gobble
   PL: Przeżuwanie
265. [Umiejętność wroga [136901] (ulepszenie 1) — opis] 속도가 가장 낮은 대상 우선 공격\n[WhenUse] 대상에게 [Laceration]이 4이상 있으면, 기본 위력 +1\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136901].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Prioritizes targets with the slowest Speed\n[WhenUse] If target has 4+ [Laceration], Base Power +1\n[BeforeAttack] Base Power -1 for every Cracked Coin
   PL: Atakuje najpierw cel z najniższą szybkością\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc bazowa +1\n[BeforeAttack] Moc bazowa -1 za każdą zniszczoną monetę
266. [Umiejętność wroga [136901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność wroga [136901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여, [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] and +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3 (licznik +3)
268. [Umiejętność wroga [136902] (ulepszenie 1) — nazwa] 중형 오렌지 버블 채우기
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].name
   limit: do 50 znaków
   EN: Filling a Medium-sized Orange Bubble
   PL: Napełnianie średniego bąbla pomarańczowego
269. [Umiejętność wroga [136902] (ulepszenie 1) — opis] 속도가 가장 낮은 대상 우선 공격\n[WhenUse] 대상에게 [Laceration]이 4이상 있으면, 코인 위력 +1\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Prioritizes targets with the slowest Speed\n[WhenUse] If target has 4+ [Laceration], Coin Power +1\n[BeforeAttack] Base Power -1 for every Cracked Coin
   PL: Atakuje najpierw cel z najniższą szybkością\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n[BeforeAttack] Moc bazowa -1 za każdą zniszczoną monetę
270. [Umiejętność wroga [136902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [136902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność wroga [136902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność wroga [136902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [136902] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136902].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 2 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 2
275. [Umiejętność wroga [136903] (ulepszenie 1) — nazwa] 더 진하고 더 많이
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].name
   limit: do 40 znaków
   EN: More Potent, More Plentiful
   PL: Mocniej i więcej
276. [Umiejętność wroga [136903] (ulepszenie 1) — opis] 속도가 가장 낮은 대상 우선 공격\n[WhenUse] 대상의 [Laceration] 3당, 코인 위력 +1 (최대 2)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: Prioritizes targets with the slowest Speed\n[WhenUse] Coin Power +1 for every 3 [Laceration] on target (max 2)\n[BeforeAttack] Base Power -1 for every Cracked Coin
   PL: Atakuje najpierw cel z najniższą szybkością\n[WhenUse] Za każde 3 punkty efektu [Laceration] celu: moc monety +1 (maks. 2)\n[BeforeAttack] Moc bazowa -1 za każdą zniszczoną monetę
277. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 4 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +4 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +4)
279. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność wroga [136903] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [PenetrateResistDown] 2 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136903].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PenetrateResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateResistDown] = 관통 내성 약화 / Pierce Resist Down
   EN: [OnSucceedAttack] Inflict 2 [PenetrateResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [PenetrateResistDown] 2
284. [Umiejętność wroga [136904] (ulepszenie 1) — nazwa] 뀽뀽이 번식을 위한 사료 포식
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].name
   limit: do 60 znaków
   EN: Feed Consumption for BongBong Procreation
   PL: Pożeranie karmy dla rozmnażania Bąbąbków
285. [Umiejętność wroga [136904] (ulepszenie 1) — opis] 속도가 가장 낮은 대상 우선 공격\n[WhenUse] 대상의 [Laceration] 3당, 코인 위력 +1 (최대 2)\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -1
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [136904] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136904].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność wroga [136905] (ulepszenie 1) — nazwa] 무리 이동
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136905].levelList[level=1].name
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność wroga [136905] (ulepszenie 1) — opis] [CanDuelGuard]\n[EndBattle] 자신의 [RunHallway]소멸 후 ‘자신’과 ‘자신이 소환한 완전 식품’에게 [NextHallway] 발동
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136905].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [EndBattle], [RunHallway], [NextHallway]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [EndBattle] = [턴 종료 시] / [Turn End]; [RunHallway] = 무리 이동 준비 / Preparing Herd Migration; [NextHallway] = 무리 이주 / Herd Relocation
   EN: [CanDuelGuard]\n[EndBattle] [RunHallway] expires; then, activate [NextHallway] for 'self' and 'The Perfect Food summoned by self'
   PL: [CanDuelGuard]\n[EndBattle] [RunHallway] na sobie znika; tej jednostce i przyzwanemu przez nią pokarmowi doskonałemu aktywuje się: [NextHallway]
296. [Umiejętność wroga [136905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-walpu8.json :: dataList[id=136905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [walpu8] Pasywka wroga: Passives_Abnormality-walpu8
- plik gry: `Passives_Abnormality-walpu8.json`

297. [[walpu8] Pasywka wroga [136601] — nazwa] 방황하는 시련
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136601].name
   limit: do 40 znaków
   EN: Wandering Ordeal
   PL: Błądząca próba
298. [[walpu8] Pasywka wroga [136601] — opis] 등장 시 [RunHallway]를 1~3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투에 ‘큥큥이’가 있으면, 해당 패시브 발동하지 않음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136601].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [RunHallway]
   znaczenie tagów: [RunHallway] = 무리 이동 준비 / Preparing Herd Migration
   EN: Upon entry, gain 1~3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf 'BunBun' is on the battlefield, this passive does not activate
   PL: Po pojawieniu się zyskuje: [RunHallway] 1 ~ 3\nGdy na początku tury [RunHallway] wynosi 0, używa ‘Wędrówki stada’\n(w przełamaniu najpierw je usuwa)\n\nJeśli w walce jest ‘Bąbąbek [wyciskarka - pomarańcza]’, pasywka nie działa
299. [[walpu8] Pasywka wroga [136601] — tekst klimatyczny] ‘시련은 환상체와 사뭇 다르다. 시련은 이 회사 깊은 곳에서 흐르는 인류의 꿈에서 무작위적으로 끌어올려진 강렬한 트라우마들의 표상이다.’
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136601].flavor
   limit: do 260 znaków
   EN: 'Ordeals are quite distinct from Abnormalities—they are vivid representations of intense traumas, dredged up at random from humanity's dreams that course through the farthest depths of this company.'
   PL: ‘Próby to coś zupełnie innego niż Anomalie. Próba jest uosobieniem silnej traumy, wyłowionej na chybił trafił z ludzkich snów, które płyną w głębinach tej firmy.’
300. [[walpu8] Pasywka wroga [136602] — nazwa] 입맛 저격
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136602].name
   limit: do 40 znaków
   EN: Tailored for the Palate
   PL: Strzał w gust
301. [[walpu8] Pasywka wroga [136602] — opis] 대상의 약점,  취약 속성(내성 1 초과)으로 공격 적중 시, 다음 턴에 [Binding] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136602].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: On Attack Hit against a target with a damage type the target is "Weak" or "Fatal" (Resistance > 1) to, inflict 1 [Binding] next turn (once per Skill)
   PL: Po trafieniu atakiem w słaby punkt lub typ, na który cel ma Podatność (odporność powyżej 1), nakłada na następną turę: [Binding] 1 (1 raz na umiejętność)
302. [[walpu8] Pasywka wroga [136602] — tekst klimatyczny] ‘이렇게 맛있는 음료 이름이 왜 뀽뀽이일까요?’
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136602].flavor
   limit: do 120 znaków
   EN: "How could such a flavorful beverage end up being called BongBong?"
   PL: ‘Dlaczego taki pyszny napój nazywa się BongBong?’
303. [[walpu8] Pasywka wroga [136603] — nazwa] 맛의 비밀
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136603].name
   limit: do 40 znaków
   EN: The Secret of Taste
   PL: Sekret smaku
304. [[walpu8] Pasywka wroga [136603] — opis] 자신을 처치한 대상에게 [PumpkinJelly] 1 부여
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136603].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PumpkinJelly]
   znaczenie tagów: [PumpkinJelly] = 오렌지맛 뀽뀽이 / BongBong Orange
   EN: Inflict 1 [PumpkinJelly] on the target that killed this unit
   PL: Nakłada na tego, kto zabije tę jednostkę: [PumpkinJelly] 1
305. [[walpu8] Pasywka wroga [136901] — nazwa] 방황하는 시련
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136901].name
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [[walpu8] Pasywka wroga [136901] — opis] 스테이지 시작 시 [RunHallway] 3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투 중 ‘자신이 소환한 뀽뀽이’ 이외 남은 ‘뀽뀽이’가 없는 경우\n‘무리 이동’의 스킬 효과가 발동하지 않으며, 다음 턴 [RunHallway] 3 얻음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136901].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [RunHallway]
   znaczenie tagów: [RunHallway] = 무리 이동 준비 / Preparing Herd Migration
   EN: Encounter Start: Gain 3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf there are no BongBongs left on the battlefield except for "BongBongs spawned by this unit", the Skill effects of 'Herd Migration' do not trigger, and this unit gains 3 [RunHallway] next turn
   PL: Na początku etapu zyskuje: [RunHallway] 3\nGdy na początku tury [RunHallway] wynosi 0, używa ‘Wędrówki stada’\n(w przełamaniu najpierw je usuwa)\n\nGdy w walce nie ma innych ‘Bąbąbków’ niż ‘przyzwane przez tę jednostkę’,\nefekt ‘Wędrówki stada’ nie działa, a w następnej turze zyskuje: [RunHallway] 3
307. [[walpu8] Pasywka wroga [136901] — tekst klimatyczny] ‘저 희끄무레한 연기 속에서 시련이란 것들이 튀어나오는데… 저 연기는 대체 뭔가요, 팀장님!’
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136901].flavor
   limit: do 160 znaków
   EN: "These Ordeal things keep popping out from that murky-white smoke... just what is that smoke supposed to be, Captain?!"
   PL: ‘Z tej mętnobiałej mgły wyskakują jakieś całe Próby… Co to w ogóle za dym, szefie?!’
308. [[walpu8] Pasywka wroga [136902] — nazwa] 이어지는 시련
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136902].name
   limit: do 40 znaków
   EN: Lasting Ordeal
   PL: Nieustająca próba
309. [[walpu8] Pasywka wroga [136902] — opis] 퇴각 후 4턴이 지나면, ‘자신’과 ‘자신이 소환한 뀽뀽이’가 등장 가능한 수만큼 전투 복귀. 이후 [RunHallway] 3 얻음\n\n자신이 복귀하려할 때 전투 인원이 꽉 찼으면, 무작위 뀽뀽이 1개체를 퇴각 시키고 자신만 전투 복귀
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136902].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [RunHallway]
   znaczenie tagów: [RunHallway] = 무리 이동 준비 / Preparing Herd Migration
   EN: Once 4 turns pass after this unit Retreats, this unit and all available "BongBongs spawned by this unit" Return to the battlefield. Then, gain 3 [RunHallway]\n\nIf all available combat participant spots are filled, Retreat a random BongBong unit and Return to the battlefield.
   PL: 4 tury po odwrocie ta jednostka i ‘przyzwane przez nią Bąbąbki’ wracają do walki, ile się zmieści. Potem zyskuje: [RunHallway] 3\n\nGdy przy powrocie brak miejsca w walce, 1 losowy Bąbąbek się wycofuje i wraca tylko ta jednostka
310. [[walpu8] Pasywka wroga [136903] — nazwa] 취약한 오렌지 버블
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136903].name
   limit: do 40 znaków
   EN: Fragile Orange Bubble
   PL: Kruchy pomarańczowy bąbel
311. [[walpu8] Pasywka wroga [136903] — opis] 일방 공격으로 피격 시 받는 피해 +100%\n<color=#ff6000><mark color=#ff000040><b><u>탄환을 소모하는 스킬</color></mark></b></u>과 합 진행 시 합 위력 -3, 공격 스킬의 모든 코인이 일반 코인으로 변경됨.
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136903].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: When hit by Unopposed Attacks, take +100% damage\nWhen clashing against <color=#ff6000><mark color=#ff000040><b><u>Skills that spend Ammo</color></mark></b></u>, Clash Power -3 and convert all Coins on its Attack Skills to Regular Coins.
   PL: Po przyjęciu ataku jednostronnego otrzymywane obrażenia +100%\nW starciu z <color=#ff6000><mark color=#ff000040><b><u>umiejętnością zużywającą amunicję</color></mark></b></u> siła starcia -3, a wszystkie monety umiejętności ataku stają się zwykłymi monetami.
312. [[walpu8] Pasywka wroga [136903] — tekst klimatyczny] ‘아직 가공되지 않은 탄산을 품고 있는 버블은 맛있지만 강력한 산성을 띠니 다들 조심해. 작은 뀽뀽이들의 톡 쏘는 버블 탄산이면 몰라도, 저 정도로 큰 큥큥이들이 가지고 있는 원액을 뒤집어 썼다간 온몸이 녹아내릴 테니까.’
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136903].flavor
   limit: do 380 znaków
   EN: "I know those carbonated bubbles are tasty, but be careful around them, okay? They're unprocessed and highly acidic. Sure, a few spatters of little BongBongs' pop bubbles might not be so dangerous, but getting doused in the undiluted fluid of those massive BunBuns'll melt you guys into a puddle."
   PL: ‘Bąbelki z nieprzetworzonym gazem są pyszne, ale mocno kwaśne, więc wszyscy uważajcie. Pryskające bąbelki małych Bąbąbków to jeszcze pół biedy, ale jak was obleje koncentrat z takich wielgachnych, to całe ciało się wam rozpuści.’
313. [[walpu8] Pasywka wroga [136904] — nazwa] 식품 생산
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136904].name
   limit: do 40 znaków
   EN: Food Production
   PL: Produkcja żywności
314. [[walpu8] Pasywka wroga [136904] — opis] 적 처치 시 뀽뀽이 1개체 소환\n턴 종료 시 [RunHallway] 수치가 0이면, 다음 턴에 ‘뀽뀽이’를 가능한 만큼 소환
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136904].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [RunHallway]
   znaczenie tagów: [RunHallway] = 무리 이동 준비 / Preparing Herd Migration
   EN: On Kill, summon 1 BongBong\nTurn End: At 0 [RunHallway] Stack, summon as many BongBongs as possible next turn
   PL: Po zabiciu wroga przyzywa 1 Bąbąbka\nJeśli na koniec tury [RunHallway] wynosi 0, w następnej turze przyzywa tyle ‘Bąbąbków’, ile się da
315. [[walpu8] Pasywka wroga [136904] — tekst klimatyczny] ‘이런 탄산 제조법은 비밀이래요. 그들만의 레시피가 있다는 거죠.’
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136904].flavor
   limit: do 130 znaków
   EN: "Apparently, they've got this special, top-secret carbonation formula. Like an in-house recipe."
   PL: ‘Podobno ten sposób gazowania to tajemnica. Mają własną recepturę.’

## [x1p1c1] Wróg / część: Enemies-x1p1c1
- plik gry: `Enemies-x1p1c1.json`

316. [[x1p1c1] Wróg / część [1365] — nazwa] 뽕이황쩨
   źródło: Enemies-x1p1c1.json :: dataList[id=1365].name
   limit: do 40 znaków
   EN: Da Boingy Empworoar
   PL: Bąngi Impełatoł
317. [[x1p1c1] Wróg / część [1365] — opis] 거대 봉이
   źródło: Enemies-x1p1c1.json :: dataList[id=1365].desc
   limit: do 120 znaków
   EN: Huge Bongy
   PL: Wielki Bongi
318. [[x1p1c1] Wróg / część [136501] — nazwa] 몸통
   źródło: Enemies-x1p1c1.json :: dataList[id=136501].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [[x1p1c1] Wróg / część [136501] — opis] 부위
   źródło: Enemies-x1p1c1.json :: dataList[id=136501].desc
   limit: do 120 znaków
   EN: Part
   PL: Część
320. [[x1p1c1] Wróg / część [91039] — nazwa] 봉이 벌레
   źródło: Enemies-x1p1c1.json :: dataList[id=91039].name
   limit: do 40 znaków
   EN: Bongybug
   PL: Robal Bongi
321. [[x1p1c1] Wróg / część [91039] — opis] 1장 G사 직원(ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=91039].desc
   limit: do 120 znaków
   EN: Chapter 1 G Corp. Staff (ver. Bongy)
   PL: Pracownik G Corp. z Canto I (wer. Bongi)
322. [[x1p1c1] Wróg / część [91040] — nazwa] 봉이 경호단
   źródło: Enemies-x1p1c1.json :: dataList[id=91040].name
   limit: do 40 znaków
   EN: Bongyguard
   PL: Gwardia Bongi
323. [[x1p1c1] Wróg / część [91040] — opis] 2장 경비원 (ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=91040].desc
   limit: do 120 znaków
   EN: Chapter 2 Security Guard (ver. Bongy)
   PL: Strażnik z Canto II (wer. Bongi)
324. [[x1p1c1] Wróg / część [91041] — nazwa] 봉이 요원
   źródło: Enemies-x1p1c1.json :: dataList[id=91041].name
   limit: do 40 znaków
   EN: Bongy Security
   PL: Ochroniarz Bongi
325. [[x1p1c1] Wróg / część [91041] — opis] 3장 K사 직원(ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=91041].desc
   limit: do 120 znaków
   EN: Chapter 3 K Corp. Staff (ver. Bongy)
   PL: Pracownik K Corp. z Canto III (wer. Bongi)
326. [[x1p1c1] Wróg / część [1384] — nazwa] 봉이 벌레
   źródło: Enemies-x1p1c1.json :: dataList[id=1384].name
   (powtórzenie elementu 320 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [[x1p1c1] Wróg / część [1384] — opis] 1장 G사 직원(ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=1384].desc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [[x1p1c1] Wróg / część [138401] — nazwa] 몸통
   źródło: Enemies-x1p1c1.json :: dataList[id=138401].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [[x1p1c1] Wróg / część [138401] — opis] 부위
   źródło: Enemies-x1p1c1.json :: dataList[id=138401].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [[x1p1c1] Wróg / część [1385] — nazwa] 봉이 경호단
   źródło: Enemies-x1p1c1.json :: dataList[id=1385].name
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [[x1p1c1] Wróg / część [1385] — opis] 2장 경비원 (ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=1385].desc
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [[x1p1c1] Wróg / część [138501] — nazwa] 몸통
   źródło: Enemies-x1p1c1.json :: dataList[id=138501].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [[x1p1c1] Wróg / część [138501] — opis] 부위
   źródło: Enemies-x1p1c1.json :: dataList[id=138501].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [[x1p1c1] Wróg / część [1386] — nazwa] 봉이 요원
   źródło: Enemies-x1p1c1.json :: dataList[id=1386].name
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [[x1p1c1] Wróg / część [1386] — opis] 3장 K사 직원(ver.봉이)
   źródło: Enemies-x1p1c1.json :: dataList[id=1386].desc
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [[x1p1c1] Wróg / część [138601] — nazwa] 몸통
   źródło: Enemies-x1p1c1.json :: dataList[id=138601].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [[x1p1c1] Wróg / część [138601] — opis] 부위
   źródło: Enemies-x1p1c1.json :: dataList[id=138601].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [[x1p1c1] Wróg / część [1387] — nazwa] 거짓 봉이
   źródło: Enemies-x1p1c1.json :: dataList[id=1387].name
   limit: do 40 znaków
   EN: False Bongy
   PL: Fałszywy Bongi
339. [[x1p1c1] Wróg / część [1387] — opis] 거대 봉이
   źródło: Enemies-x1p1c1.json :: dataList[id=1387].desc
   (powtórzenie elementu 317 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [[x1p1c1] Wróg / część [138701] — nazwa] 몸통
   źródło: Enemies-x1p1c1.json :: dataList[id=138701].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [[x1p1c1] Wróg / część [138701] — opis] 부위
   źródło: Enemies-x1p1c1.json :: dataList[id=138701].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [x1p1c1] Umiejętności wrogów / Anomalii — Skills_Abnormality-x1p1c1
- grupa rozdziału/trybu: `x1p1c1` · plik: `Skills_Abnormality-x1p1c1.json`

342. [Umiejętność wroga [136501] (ulepszenie 1) — nazwa] 꼬!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136501].levelList[level=1].name
   limit: do 40 znaków
   EN: Cluck!
   PL: Ko!
343. [Umiejętność wroga [136501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Umiejętność wroga [136501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 5 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
345. [Umiejętność wroga [136501] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136501].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 5
346. [Umiejętność wroga [136502] (ulepszenie 1) — nazwa] 꾸꼬!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].name
   limit: do 40 znaków
   EN: Cluckcoo!
   PL: Kuko!
347. [Umiejętność wroga [136502] (ulepszenie 1) — opis] [WideAreaRampage]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WideAreaRampage]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley
   EN: [WideAreaRampage]
   PL: [WideAreaRampage]
348. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 3 SP damage
   PL: [OnSucceedAttack] Zadaje 3 pkt obrażeń Poczytalności
350. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 3
351. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Umiejętność wroga [136502] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136502].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Umiejętność wroga [136503] (ulepszenie 1) — nazwa] 뽀꼭!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkcoo!
   PL: Pokok!
358. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 정신력 5 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 5 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Umiejętność wroga [136503] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136503].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 345 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Umiejętność wroga [136504] (ulepszenie 1) — nazwa] 뿌꼭꼬!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136504].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkkawkcoo!
   PL: Pukokok!
365. [Umiejętność wroga [136504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [136504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]
367. [Umiejętność wroga [136504] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 3 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136504].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 3
368. [Umiejętność wroga [136505] (ulepszenie 1) — nazwa] 뽕꼬뽀꽁!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkkawkcluckcoo!
   PL: Pąkopokąk!
369. [Umiejętność wroga [136505] (ulepszenie 1) — opis] [DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] Obrażenia -50%, a obrażenia tej umiejętności nie przełamują celu
370. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 1 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Paralysis]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Paralysis] = 마비 / Paralyze
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Paralysis]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Paralysis] 1
372. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackHead] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal 3 SP damage
   PL: [OnSucceedAttackHead] Zadaje 3 pkt obrażeń Poczytalności
373. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 1 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttackHead] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Paralysis] 1 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 371 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [136505] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttackHead] 정신력 3 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność wroga [136506] (ulepszenie 1) — nazwa] 꾸꾹!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136506].levelList[level=1].name
   limit: do 40 znaków
   EN: Khhcluck!
   PL: Kukuk!
380. [Umiejętność wroga [136506] (ulepszenie 1) — opis] [CanDuelGuard]\n[WinDuel] 정신력 5 피해
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[WinDuel] Deal 5 SP damage
   PL: [CanDuelGuard]\n[WinDuel] Zadaje 5 pkt obrażeń Poczytalności
381. [Umiejętność wroga [136506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Umiejętność wroga [138701] (ulepszenie 1) — nazwa] 끄!
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138701].levelList[level=1].name
   limit: do 40 znaków
   EN: Kgh!
   PL: Kgh!
383. [Umiejętność wroga [138701] (ulepszenie 1) — opis] [WhenUse] 대상의 정신력 5 회복
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Target heals 5 SP
   PL: [WhenUse] Cel odzyskuje 5 pkt Poczytalności
384. [Umiejętność wroga [138701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 5 회복
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target heals 5 SP
   PL: [OnSucceedAttack] Cel odzyskuje 5 pkt Poczytalności
385. [Umiejętność wroga [138702] (ulepszenie 1) — nazwa] 끄극
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138702].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgh
   PL: Kghk
386. [Umiejętność wroga [138702] (ulepszenie 1) — opis] [WideAreaRampage]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138702].levelList[level=1].desc
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność wroga [138702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
388. [Umiejętność wroga [138702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [138702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Umiejętność wroga [138703] (ulepszenie 1) — nazwa] 끄긱
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138703].levelList[level=1].name
   limit: do 40 znaków
   EN: Screecoo!
   PL: Kghik
391. [Umiejętność wroga [138703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
392. [Umiejętność wroga [138703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Umiejętność wroga [138704] (ulepszenie 1) — nazwa] 끅
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138704].levelList[level=1].name
   limit: do 40 znaków
   EN: Khk
   PL: Khk
394. [Umiejętność wroga [138704] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Umiejętność wroga [138705] (ulepszenie 1) — nazwa] 닭들의 종말
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138705].levelList[level=1].name
   limit: do 40 znaków
   EN: Poultry Apocalypse
   PL: Koniec kurczaków
396. [Umiejętność wroga [138705] (ulepszenie 1) — opis] [CantDuel]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]
   PL: [CantDuel]
397. [Umiejętność wroga [138705] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Umiejętność wroga [138705] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Umiejętność wroga [138705] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność wroga [138706] (ulepszenie 1) — nazwa] 끄그극
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138706].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh
   PL: Kghhk
401. [Umiejętność wroga [138706] (ulepszenie 1) — opis] [CanDuelGuard]\n[WinDuel] 대상의 정신력 5 회복
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138706].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [WinDuel]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [CanDuelGuard]\n[WinDuel] Target heals 5 SP
   PL: [CanDuelGuard]\n[WinDuel] Cel odzyskuje 5 pkt Poczytalności
402. [Umiejętność wroga [138706] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=138706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [x1p1c1] Umiejętności wrogów / Anomalii — Skills_Enemy-x1p1c1
- grupa rozdziału/trybu: `x1p1c1` · plik: `Skills_Enemy-x1p1c1.json`

403. [Umiejętność wroga [9103901] (ulepszenie 1) — nazwa] 꾸옥
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9103901].levelList[level=1].name
   limit: do 40 znaków
   EN: Kwogh
   PL: Kłok
404. [Umiejętność wroga [9103902] (ulepszenie 1) — nazwa] 꾸오옥
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9103902].levelList[level=1].name
   limit: do 40 znaków
   EN: Kwaagh
   PL: Kłoook
405. [Umiejętność wroga [9104001] (ulepszenie 1) — nazwa] 꼬고곡!
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104001].levelList[level=1].name
   limit: do 40 znaków
   EN: Babawbawk!
   PL: Kokokok!
406. [Umiejętność wroga [9104001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 1
407. [Umiejętność wroga [9104002] (ulepszenie 1) — nazwa] 꼭꼭!
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104002].levelList[level=1].name
   limit: do 40 znaków
   EN: Cluckcluck!
   PL: Kokok!
408. [Umiejętność wroga [9104002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 더하기 코인 약화 4 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Plus Coin Drop next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Osłabienie Monet Dodatnich 4
409. [Umiejętność wroga [9104003] (ulepszenie 1) — nazwa] 꼬오옥!
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104003].levelList[level=1].name
   limit: do 40 znaków
   EN: Cluuuck!
   PL: Koook!
410. [Umiejętność wroga [9104003] (ulepszenie 1) — opis] [WinDuel] 스킬 위력 +1
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Skill Power +1
   PL: [WinDuel] Moc umiejętności +1
411. [Umiejętność wroga [9104101] (ulepszenie 1) — nazwa] 꼭
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104101].levelList[level=1].name
   limit: do 40 znaków
   EN: Coo
   PL: Kok
412. [Umiejętność wroga [9104101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Tremor next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Drżenie 1
413. [Umiejętność wroga [9104101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność wroga [9104101] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność wroga [9104102] (ulepszenie 1) — nazwa] 고고곡
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104102].levelList[level=1].name
   limit: do 40 znaków
   EN: Gwoghkwogh
   PL: Kokok
416. [Umiejętność wroga [9104102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 진동 횟수 1 증가
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +1 Tremor Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Drżenie (licznik +1)
417. [Umiejętność wroga [9104103] (ulepszenie 1) — nazwa] 고곡
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104103].levelList[level=1].name
   limit: do 40 znaków
   EN: Bwoghkh
   PL: Kok-kok
418. [Umiejętność wroga [9104103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 진동 3 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Tremor next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Drżenie 3
419. [Umiejętność wroga [9104103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
420. [Umiejętność wroga [9104104] (ulepszenie 1) — nazwa] 꼬곡
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104104].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgwok
   PL: Kokuk
421. [Umiejętność wroga [9104104] (ulepszenie 1) — opis] [WhenUse] 체력 10 회복
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 10 HP
   PL: [WhenUse] Odzyskuje 10 pkt HP

## [x1p1c1] Pasywka wroga: Passives_Abnormality-x1p1c1
- plik gry: `Passives_Abnormality-x1p1c1.json`

422. [[x1p1c1] Pasywka wroga [136501] — nazwa] 뽕.황의 위엄
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136501].name
   limit: do 40 znaków
   EN: Dignity of the B.E.
   PL: Majestat B.I.
423. [[x1p1c1] Pasywka wroga [136501] — opis] 턴 종료 시, 모든 적에게 5만큼 정신력 피해
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136501].desc
   limit: do 120 znaków
   EN: Turn End: Deal 5 SP damage to all enemies
   PL: Na koniec tury zadaje wszystkim wrogom 5 pkt obrażeń Poczytalności
424. [[x1p1c1] Pasywka wroga [136502] — nazwa] 삐져나온닭
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136502].name
   limit: do 40 znaków
   EN: Bulging Chicken
   PL: Wylewający się kurczak
425. [[x1p1c1] Pasywka wroga [136502] — opis] 피격 시 [LeakedOutSauce] 1 얻음
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136502].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LeakedOutSauce]
   znaczenie tagów: [LeakedOutSauce] = 새어나온 양념장 / Leaking Marinade
   EN: When Hit: Gain 1 [LeakedOutSauce]
   PL: Po przyjęciu ciosu zyskuje: [LeakedOutSauce] 1
426. [[x1p1c1] Pasywka wroga [136503] — nazwa] 탱고 닭양념장
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136503].name
   limit: do 40 znaków
   EN: Tango Marinade
   PL: Kurza marynata tango
427. [[x1p1c1] Pasywka wroga [136503] — opis] 대상보다 속도가 높다면, 합 위력 (속도 / 3)만큼 추가
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=136503].desc
   limit: do 120 znaków
   EN: If this unit's Speed is faster than the target's, Clash Power +(Speed / 3)
   PL: Przy szybkości wyższej niż cel: siła starcia + (szybkość / 3)
428. [[x1p1c1] Pasywka wroga [138701] — nazwa] 입에 직접 쑤셔 넣어 주겠어!
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138701].name
   limit: do 50 znaków
   EN: I'll Just Have to Force-feed You!
   PL: Wepchnę ci to prosto do gęby!
429. [[x1p1c1] Pasywka wroga [138701] — opis] 턴 종료 시, 다음 턴에 모든 적에게 [DeliciousSauce] 1 부여
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DeliciousSauce]
   znaczenie tagów: [DeliciousSauce] = 황금 비법 소스 / Golden Recipe Sauce
   EN: Turn End: Inflict 1 [DeliciousSauce] on all enemies next turn
   PL: Na koniec tury nakłada na następną turę na wszystkich wrogów: [DeliciousSauce] 1
430. [[x1p1c1] Pasywka wroga [138702] — nazwa] 다 함께 요리를 만들어요
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138702].name
   limit: do 40 znaków
   EN: Let's All Cook Together!
   PL: Gotujmy wszyscy razem!
431. [[x1p1c1] Pasywka wroga [138702] — opis] 턴 종료 시, 전투에 참여 중인 자신을 제외한 모든 적과 아군 정신력 10 회복.
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138702].desc
   limit: do 130 znaków
   EN: Turn End: Heal 10 SP for all allies and enemies participating in this battle (excluding this unit)
   PL: Na koniec tury wszyscy wrogowie i sojusznicy w walce poza tą jednostką odzyskują 10 pkt Poczytalności.
432. [[x1p1c1] Pasywka wroga [138703] — nazwa] 아이들을 위해서였어요
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138703].name
   limit: do 40 znaków
   EN: It was All... for the Kids.
   PL: To wszystko… dla dzieci
433. [[x1p1c1] Pasywka wroga [138703] — opis] 자신의 공격 적중시, 대상의 잃은 체력 1%당 가하는 피해량 -1%
   źródło: Passives_Abnormality-x1p1c1.json :: dataList[id=138703].desc
   limit: do 120 znaków
   EN: On Attack Hit: Deal -1% damage for every 1% missing HP on target
   PL: Po trafieniu własnym atakiem obrażenia -1% za każdy 1% utraconego HP celu

## [x1p1c1] Pasywka wroga: Passives_Enemy-x1p1c1
- plik gry: `Passives_Enemy-x1p1c1.json`

434. [[x1p1c1] Pasywka wroga [9103901] — nazwa] 삐져나온닭
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103901].name
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
435. [[x1p1c1] Pasywka wroga [9103901] — opis] 피격 시 [LeakedOutSauce] 1 얻음 (전투당 6회)
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103901].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [LeakedOutSauce]
   znaczenie tagów: [LeakedOutSauce] = 새어나온 양념장 / Leaking Marinade
   EN: When Hit: Gain 1 [LeakedOutSauce] (6 times per Encounter)
   PL: Po przyjęciu ciosu zyskuje: [LeakedOutSauce] 1 (6 razy na walkę)
436. [[x1p1c1] Pasywka wroga [9103902] — nazwa] 비어버린닭
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103902].name
   limit: do 40 znaków
   EN: Hollowed Chicken
   PL: Opróżniony kurczak
437. [[x1p1c1] Pasywka wroga [9103902] — opis] 양념장이 모두 빠져나갔다면, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103902].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Turn Start: Gain 2 [Vulnerable] if this unit has no Marinade
   PL: Gdy cała marynata wycieknie, na początku tury zyskuje: [Vulnerable] 2
438. [[x1p1c1] Pasywka wroga [9104101] — nazwa] HP 앰플
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9104101].name
   limit: do 40 znaków
   EN: HP Ampule
   PL: Ampułka HP
439. [[x1p1c1] Pasywka wroga [9104101] — opis] 턴 시작시 체력 15 회복\n체력이 50% 미만이면 체력 15 추가 회복
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9104101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Heal 15 HP\nAt less than 50% HP, heal 15 additional HP
   PL: Na początku tury odzyskuje 15 pkt HP\nPrzy HP poniżej 50% dodatkowo 15 pkt HP

## [ycgd] Wróg / część: Enemies-ycgd
- plik gry: `Enemies-ycgd.json`

440. [[ycgd] Wróg / część [90110] — nazwa] 결연한 흑운회 조직원
   źródło: Enemies-ycgd.json :: dataList[id=90110].name
   limit: do 40 znaków
   EN: Determined Kurokumo Henchman
   PL: Zdeterminowany członek Klanu Kurokumo
441. [[ycgd] Wróg / część [90110] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=90110].desc
   limit: do 120 znaków
   EN: Core
   PL: Korpus
442. [[ycgd] Wróg / część [90111] — nazwa] 긴장한 흑운회 조직원
   źródło: Enemies-ycgd.json :: dataList[id=90111].name
   limit: do 40 znaków
   EN: Tense Kurokumo Henchman
   PL: Spięty członek Klanu Kurokumo
443. [[ycgd] Wróg / część [90111] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=90111].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [[ycgd] Wróg / część [90112] — nazwa] 능숙한 흑운회 조직원
   źródło: Enemies-ycgd.json :: dataList[id=90112].name
   limit: do 40 znaków
   EN: Adept Kurokumo Henchwoman
   PL: Wprawna członkini Klanu Kurokumo
445. [[ycgd] Wróg / część [90112] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=90112].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [[ycgd] Wróg / część [90113] — nazwa] 나른한 흑운회 조직원
   źródło: Enemies-ycgd.json :: dataList[id=90113].name
   limit: do 40 znaków
   EN: Tired Kurokumo Henchwoman
   PL: Znużona członkini Klanu Kurokumo
447. [[ycgd] Wróg / część [90113] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=90113].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [[ycgd] Wróg / część [91013] — nazwa] 흑운회 부조장 쥰
   źródło: Enemies-ycgd.json :: dataList[id=91013].name
   limit: do 40 znaków
   EN: Kurokumo Clan Captain Jun
   PL: Wicedowódca Klanu Kurokumo Jun
449. [[ycgd] Wróg / część [91013] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=91013].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [[ycgd] Wróg / część [8151] — nazwa] 분노 죄종?
   źródło: Enemies-ycgd.json :: dataList[id=8151].name
   limit: do 40 znaków
   EN: Peccatulum Irae?
   PL: Peccatulum Irae?
451. [[ycgd] Wróg / część [8151] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=8151].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [[ycgd] Wróg / część [8152] — nazwa] 우울 죄종?
   źródło: Enemies-ycgd.json :: dataList[id=8152].name
   limit: do 40 znaków
   EN: Peccatulum Morositatis?
   PL: Peccatulum Morositatis?
453. [[ycgd] Wróg / część [8152] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=8152].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [[ycgd] Wróg / część [8153] — nazwa] 뒤틀려가는 김삿갓
   źródło: Enemies-ycgd.json :: dataList[id=8153].name
   limit: do 40 znaków
   EN: Distorting Bamboo-hatted Kim
   PL: Zniekształcający się Kim w Kapeluszu
455. [[ycgd] Wróg / część [8153] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=8153].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [[ycgd] Wróg / część [8154] — nazwa] 뒤틀린 김삿갓
   źródło: Enemies-ycgd.json :: dataList[id=8154].name
   limit: do 40 znaków
   EN: Distorted Bamboo-hatted Kim
   PL: Zniekształcony Kim w Kapeluszu
457. [[ycgd] Wróg / część [8154] — opis] 본체
   źródło: Enemies-ycgd.json :: dataList[id=8154].desc
   (powtórzenie elementu 441 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [ycgd] Umiejętności wrogów / Anomalii — Skills_Abnormality-ycgd
- grupa rozdziału/trybu: `ycgd` · plik: `Skills_Abnormality-ycgd.json`

458. [Umiejętność wroga [815101] (ulepszenie 1) — nazwa] 찔러넣기
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815101].levelList[level=1].name
   limit: do 40 znaków
   EN: Plunge In
   PL: Wbicie
459. [Umiejętność wroga [815101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5 (licznik +2)
460. [Umiejętność wroga [815102] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815102].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Whisk
   PL: Smagnięcie ogonem
461. [Umiejętność wroga [815102] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Combustion]이 있을 때, 기본 위력 +2
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815102].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Combustion]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn
   EN: [WinDuel] If target has [Combustion], Base Power +2
   PL: [WinDuel] Jeśli cel ma efekt [Combustion]: moc bazowa +2
462. [Umiejętność wroga [815102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여, [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność wroga [815103] (ulepszenie 1) — nazwa] 숨결 불어넣기
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].name
   limit: do 40 znaków
   EN: Blow in Breath
   PL: Tchnięcie oddechu
464. [Umiejętność wroga [815103] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion]이 5이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] If target has 5+ [Combustion], Coin Power +1
   PL: [WhenUse] Jeśli [Combustion] celu wynosi co najmniej 5: moc monety +1
465. [Umiejętność wroga [815103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
466. [Umiejętność wroga [815103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [CrimsonTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [CrimsonTakeDamageUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [CrimsonTakeDamageUp] = 분노 취약 / Wrath Fragility
   EN: [OnSucceedAttackHead] Inflict 1 [CrimsonTakeDamageUp] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [CrimsonTakeDamageUp] 1
467. [Umiejętność wroga [815103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 8 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 8 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 8
468. [Umiejętność wroga [815103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [CrimsonTakeDamageUp] 1 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Umiejętność wroga [815104] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815104].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
470. [Umiejętność wroga [815104] (ulepszenie 1) — opis] [WhenUse] 대상의 [Combustion]이 5이상이면, 코인 위력 +2
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Combustion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn
   EN: [WhenUse] If target has 5+ [Combustion], Coin Power +2
   PL: [WhenUse] Jeśli [Combustion] celu wynosi co najmniej 5: moc monety +2
471. [Umiejętność wroga [815104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp_Weak] 1 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp_Weak]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp_Weak] = 약점 공격 시 피해 증가 / Weak-resist DMG Boost
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp_Weak] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp_Weak] 1
472. [Umiejętność wroga [815201] (ulepszenie 1) — nazwa] 뛰어들기
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815201].levelList[level=1].name
   limit: do 40 znaków
   EN: Leap In
   PL: Wskok
473. [Umiejętność wroga [815201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2 (licznik +2)
474. [Umiejętność wroga [815201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [815202] (ulepszenie 1) — nazwa] 쏘아붙이기
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815202].levelList[level=1].name
   limit: do 40 znaków
   EN: Snap At
   PL: Ostra odpowiedź
476. [Umiejętność wroga [815202] (ulepszenie 1) — opis] [WinDuel] 대상에게 [Sinking]이 있을 때, 기본 위력 +2
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Sinking]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Sinking] = 침잠 / Sinking
   EN: [WinDuel] If target has [Sinking], Base Power +2
   PL: [WinDuel] Jeśli cel ma efekt [Sinking]: moc bazowa +2
477. [Umiejętność wroga [815202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여, [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking] and +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3 (licznik +3)
478. [Umiejętność wroga [815203] (ulepszenie 1) — nazwa] 물폭탄
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815203].levelList[level=1].name
   limit: do 40 znaków
   EN: Water Bomb
   PL: Bomba wodna
479. [Umiejętność wroga [815203] (ulepszenie 1) — opis] [WhenUse] 대상의 [Sinking]이 5이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target has 5+ [Sinking], Coin Power +1
   PL: [WhenUse] Jeśli [Sinking] celu wynosi co najmniej 5: moc monety +1
480. [Umiejętność wroga [815203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 8 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 8 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 8
481. [Umiejętność wroga [815203] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 [AzureTakeDamageUp] 2 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [AzureTakeDamageUp]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [AzureTakeDamageUp] = 우울 취약 / Gloom Fragility
   EN: [OnSucceedAttackHead] Inflict 2 [AzureTakeDamageUp] next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: [AzureTakeDamageUp] 2
482. [Umiejętność wroga [815204] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815204].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
483. [Umiejętność wroga [815204] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 [Sinking] 2 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Sinking]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedEvade] Inflict 2 [Sinking]
   PL: [OnSucceedEvade] Nakłada: [Sinking] 2
484. [Umiejętność wroga [815301] (ulepszenie 1) — nazwa] 발검
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815301].levelList[level=1].name
   limit: do 40 znaków
   EN: Draw of the Sword
   PL: Dobycie miecza
485. [Umiejętność wroga [815301] (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 2 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 2
486. [Umiejętność wroga [815301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność wroga [815301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność wroga [815302] (ulepszenie 1) — nazwa] 절동
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].name
   limit: do 40 znaków
   EN: Paralyzer
   PL: Porażenie
489. [Umiejętność wroga [815302] (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [AttackDmgUp] 1
492. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 1
494. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność wroga [815302] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [815303] (ulepszenie 1) — nazwa] 처단
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].name
   limit: do 40 znaków
   EN: Slay
   PL: Rozprawa
497. [Umiejętność wroga [815303] (ulepszenie 1) — opis] [WinDuel] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Breath]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise
   EN: [WinDuel] Gain +1 [Breath] Count
   PL: [WinDuel] Zyskuje: [Breath] (licznik +1)
498. [Umiejętność wroga [815303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음, [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath] and +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1 (licznik +1)
499. [Umiejętność wroga [815303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Umiejętność wroga [815303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedAttack] Gain 1 [SlashDamageUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [SlashDamageUp] 1
501. [Umiejętność wroga [815303] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815303].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashResistDown] 2
502. [Umiejętność wroga [815304] (ulepszenie 1) — nazwa] 살주
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].name
   limit: do 40 znaków
   EN: Overthrow
   PL: Obalenie
503. [Umiejętność wroga [815304] (ulepszenie 1) — opis] [WinDuel] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Breath]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise
   EN: [WinDuel] Gain +3 [Breath] Count
   PL: [WinDuel] Zyskuje: [Breath] (licznik +3)
504. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음, [Breath] 횟수 1 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath] and +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3 (licznik +1)
505. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
506. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 2 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedAttack] Gain 2 [SlashDamageUp] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [SlashDamageUp] 2
507. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown]
   PL: [OnSucceedAttack] Nakłada: [SlashResistDown] 2
508. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
509. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 2 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 2
510. [Umiejętność wroga [815304] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttackHead] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815304].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] (licznik +3)
511. [Umiejętność wroga [815305] (ulepszenie 1) — nazwa] 골단
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].name
   limit: do 40 znaków
   EN: To Claim Their Bones
   PL: Zmiażdżyć kości
512. [Umiejętność wroga [815305] (ulepszenie 1) — opis] [StartBattle] 보호막 50 얻음\n[WhenUse] 보호막이 전부 소모되지 않았다면, 합 위력 +5
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain 50 Shield\n[WhenUse] If the Shield isn't fully depleted, Clash Power +5
   PL: [StartBattle] Zyskuje 50 pkt Tarczy\n[WhenUse] Jeśli Tarcza nie została w całości zużyta: siła starcia +5
513. [Umiejętność wroga [815305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SlashResistDown] 3 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 3 [SlashResistDown]
   PL: [OnSucceedAttack] Nakłada: [SlashResistDown] 3
514. [Umiejętność wroga [815305] (ulepszenie 1) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: +100% Damage on Critical Hit
   PL: Obrażenia krytyczne +100%
515. [Umiejętność wroga [815305] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 10 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 10 [Laceration] and +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 10 (licznik +2)
516. [Umiejętność wroga [815305] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 보호막이 전부 소모되지 않았다면, 공격 가중치만큼 [Grudge] 수치를 나눠 고정 피해로 부여함.
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815305].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Grudge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: [OnSucceedAttack] If the Shield isn't fully depleted, divide [Grudge] value by Atk Weight and inflict it as fixed damage.
   PL: [OnSucceedAttack] Jeśli Tarcza nie została w całości zużyta, dzieli wartość efektu [Grudge] przez wagę ataku i nakłada ją jako stałe obrażenia.
517. [Umiejętność wroga [815306] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815306].levelList[level=1].name
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Umiejętność wroga [815306] (ulepszenie 1) — opis] [OnSucceedEvade] [Breath] 4 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [Breath]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise
   EN: [OnSucceedEvade] Gain 4 [Breath]
   PL: [OnSucceedEvade] Zyskuje: [Breath] 4
519. [Umiejętność wroga [815307] (ulepszenie 1) — nazwa] 육참
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815307].levelList[level=1].name
   limit: do 40 znaków
   EN: Yield My Flesh
   PL: Poświęcić ciało
520. [Umiejętność wroga [815307] (ulepszenie 1) — opis] 반격 스킬을 발동시킨 스킬로 받은 피해량만큼 다음 턴에 [Grudge]를 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815307].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Grudge]
   znaczenie tagów: [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: Gain X [Grudge] next turn (X = Damage dealt by the Skill that activated the Counter Skill)
   PL: Zyskuje na następną turę efekt [Grudge] równy obrażeniom od umiejętności, która uruchomiła Kontrę
521. [Umiejętność wroga [815405] (ulepszenie 1) — nazwa] 골단
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].name
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [815405] (ulepszenie 1) — opis] [StartBattle] 보호막 200 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 보호막이 전부 소모되지 않았다면, 합 위력 +10
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [WhenUse], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [StartBattle] Gain 200 Shield\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] If the Shield isn't fully depleted, Clash Power +10
   PL: [StartBattle] Zyskuje 200 pkt Tarczy\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Jeśli Tarcza nie została w całości zużyta: siła starcia +10
523. [Umiejętność wroga [815405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [SlashResistDown] 3 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Umiejętność wroga [815405] (ulepszenie 1) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +100%
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 514 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Umiejętność wroga [815405] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 5 부여
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 5 [Paralysis] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Paralysis] 5
526. [Umiejętność wroga [815405] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 10 부여, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Umiejętność wroga [815405] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 보호막이 전부 소모되지 않았다면, 공격 가중치만큼 [Grudge] 수치를 나눠 고정 피해로 부여함.
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 516 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Umiejętność wroga [815408] (ulepszenie 1) — nazwa] 칼춤
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815408].levelList[level=1].name
   limit: do 40 znaków
   EN: Blade Dance
   PL: Taniec ostrzy
529. [Umiejętność wroga [815408] (ulepszenie 1) — opis] [EnemyKill] 다음 턴에 [AttackUp] 3, [DefenseUp] 3 얻음
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815408].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [AttackUp], [DefenseUp]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [EnemyKill] Gain 3 [AttackUp] and 3 [DefenseUp] next turn
   PL: [EnemyKill] Zyskuje na następną turę: [AttackUp] 3, [DefenseUp] 3
530. [Umiejętność wroga [815409] (ulepszenie 1) — nazwa] 골단
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815409].levelList[level=1].name
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Umiejętność wroga [815409] (ulepszenie 1) — opis] [CantChangeTarget]\n체력이 가장 없는 대상 우선 공격\n[EnemyKill] [Grudge]가 2배가 됨.\n[EnemyKill] [Grudge]만큼 체력 회복
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815409].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [EnemyKill], [Grudge]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [EnemyKill] = [적 처치 시] / [On Kill]; [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: [CantChangeTarget]\nPrioritizes the unit with the least HP\n[EnemyKill] Double the [Grudge] value.\n[EnemyKill] Heal HP equal to [Grudge] value
   PL: [CantChangeTarget]\nAtakuje najpierw cel z najniższym HP\n[EnemyKill] [Grudge]: wartość x 2.\n[EnemyKill] Odzyskuje HP równe wartości efektu [Grudge]
532. [Umiejętność wroga [815409] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Grudge] 수치만큼 고정 피해.
   źródło: Skills_Abnormality-ycgd.json :: dataList[id=815409].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Grudge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: [OnSucceedAttack] Deal fixed damage equal to [Grudge] value.
   PL: [OnSucceedAttack] Stałe obrażenia równe wartości efektu [Grudge].

## [ycgd] Umiejętności wrogów / Anomalii — Skills_Enemy-ycgd
- grupa rozdziału/trybu: `ycgd` · plik: `Skills_Enemy-ycgd.json`

533. [Umiejętność wroga [9011001] (ulepszenie 1) — nazwa] 베어내기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011001].levelList[level=1].name
   limit: do 40 znaków
   EN: Hack
   PL: Rozcięcie
534. [Umiejętność wroga [9011001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność wroga [9011001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność wroga [9011002] (ulepszenie 1) — nazwa] 발경
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011002].levelList[level=1].name
   limit: do 40 znaków
   EN: Focus Strike
   PL: Fa Jin
537. [Umiejętność wroga [9011002] (ulepszenie 1) — opis] 대상에게 [Laceration]이 7 이상이면 코인 위력 +1\n[WinDuel] 다음 턴에 [SlashDamageUp] 1을 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel], [SlashDamageUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: If target has 7+ [Laceration], Coin Power +1\n[WinDuel] Gain 1 [SlashDamageUp] next turn
   PL: Jeśli [Laceration] celu wynosi co najmniej 7: moc monety +1\n[WinDuel] Zyskuje na następną turę: [SlashDamageUp] 1
538. [Umiejętność wroga [9011002] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +50%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has [Laceration], deal +50% damage
   PL: Jeśli cel ma efekt [Laceration]: obrażenia +50%
539. [Umiejętność wroga [9011002] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011002].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [Umiejętność wroga [9011003] (ulepszenie 1) — nazwa] 흩어지는 구름
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011003].levelList[level=1].name
   limit: do 40 znaków
   EN: Lenticular Scatter
   PL: Rozpierzchłe chmury
541. [Umiejętność wroga [9011003] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상이면 코인 위력 +1\n[WinDuel] 다음 턴에 [SlashResultUp] 1을 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011003].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel], [SlashResultUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: If target has 5+ [Laceration], Coin Power +1\n[WinDuel] Gain 1 [SlashResultUp] next turn
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WinDuel] Zyskuje na następną turę: [SlashResultUp] 1
542. [Umiejętność wroga [9011003] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +20%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has [Laceration], deal +20% damage
   PL: Jeśli cel ma efekt [Laceration]: obrażenia +20%
543. [Umiejętność wroga [9011003] (ulepszenie 1) — moneta 2, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +10%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has [Laceration], deal +10% damage
   PL: Jeśli cel ma efekt [Laceration]: obrażenia +10%
544. [Umiejętność wroga [9011003] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +40%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has [Laceration], deal +40% damage
   PL: Jeśli cel ma efekt [Laceration]: obrażenia +40%
545. [Umiejętność wroga [9011004] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011004].levelList[level=1].name
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Umiejętność wroga [9011004] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [SlashDamageUp] 1 얻음 (턴 당 1회)
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011004].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [SlashDamageUp]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedEvade] Gain 1 [SlashDamageUp] next turn (Once per turn)
   PL: [OnSucceedEvade] Zyskuje na następną turę: [SlashDamageUp] 1 (1 raz na turę)
547. [Umiejętność wroga [9011101] (ulepszenie 1) — nazwa] 베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011101].levelList[level=1].name
   limit: do 40 znaków
   EN: Swipe
   PL: Zamach
548. [Umiejętność wroga [9011101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność wroga [9011102] (ulepszenie 1) — nazwa] 가르기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011102].levelList[level=1].name
   limit: do 40 znaków
   EN: Slice
   PL: Rozpłatanie
550. [Umiejętność wroga [9011102] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +30%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has [Laceration], deal +30% damage
   PL: Jeśli cel ma efekt [Laceration]: obrażenia +30%
551. [Umiejętność wroga [9011102] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011102].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Umiejętność wroga [9011103] (ulepszenie 1) — nazwa] 날카로운 검격
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011103].levelList[level=1].name
   limit: do 40 znaków
   EN: Keen Slash
   PL: Ostre cięcie
553. [Umiejętność wroga [9011103] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [SlashDamageUp] 1을 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011103].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [SlashDamageUp]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [WinDuel] Gain 1 [SlashDamageUp] next turn
   PL: [WinDuel] Zyskuje na następną turę: [SlashDamageUp] 1
554. [Umiejętność wroga [9011103] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +10%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność wroga [9011103] (ulepszenie 1) — moneta 2, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +10%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [9011103] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상에게 [Laceration]이 있다면, 피해량 +20%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
557. [Umiejętność wroga [9011104] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011104].levelList[level=1].name
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Umiejętność wroga [9011104] (ulepszenie 1) — opis] [OnSucceedEvade] 다음 턴에 [SlashDamageUp] 1을 얻음 (턴 당 1회)
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade], [SlashDamageUp]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedEvade] Gain 1 [SlashDamageUp] next turn (Once per turn)
   PL: [OnSucceedEvade] Zyskuje na następną turę: [SlashDamageUp] 1 (1 raz na turę)
559. [Umiejętność wroga [9011201] (ulepszenie 1) — nazwa] 내려베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011201].levelList[level=1].name
   limit: do 40 znaków
   EN: Downward Slash
   PL: Cięcie w dół
560. [Umiejętność wroga [9011201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Umiejętność wroga [9011201] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [9011202] (ulepszenie 1) — nazwa] 돌아베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011202].levelList[level=1].name
   limit: do 40 znaków
   EN: Reverse Slash
   PL: Cięcie z obrotu
563. [Umiejętność wroga [9011202] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011202].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Paralysis]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Paralysis] = 마비 / Paralyze
   EN: [WinDuel] Inflict 1 [Paralysis] next turn
   PL: [WinDuel] Nakłada na następną turę: [Paralysis] 1
564. [Umiejętność wroga [9011202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Umiejętność wroga [9011203] (ulepszenie 1) — nazwa] 발경
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011203].levelList[level=1].name
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [9011203] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011203].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [Protection]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Protection] = 보호 / Protection
   EN: [WinDuel] Gain 1 [Protection] next turn
   PL: [WinDuel] Zyskuje na następną turę: [Protection] 1
567. [Umiejętność wroga [9011203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
568. [Umiejętność wroga [9011203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Umiejętność wroga [9011204] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011204].levelList[level=1].name
   limit: do 40 znaków
   EN: Defend
   PL: Obrona
570. [Umiejętność wroga [9011204] (ulepszenie 1) — opis] [StartBattle] [Protection] 1 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] Gain 1 [Protection]
   PL: [StartBattle] Zyskuje: [Protection] 1
571. [Umiejętność wroga [9011301] (ulepszenie 1) — nazwa] 후벼베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011301].levelList[level=1].name
   limit: do 40 znaków
   EN: Penetrating Slash
   PL: Wwiercające się cięcie
572. [Umiejętność wroga [9011301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Umiejętność wroga [9011301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Umiejętność wroga [9011301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Umiejętność wroga [9011302] (ulepszenie 1) — nazwa] 예리한 일격
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011302].levelList[level=1].name
   limit: do 40 znaków
   EN: Keen Strike
   PL: Precyzyjny cios
576. [Umiejętność wroga [9011302] (ulepszenie 1) — opis] 대상에게 [Laceration]이 7 이상이면 코인 위력 +1\n[WinDuel] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [WinDuel], [Protection]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]; [Protection] = 보호 / Protection
   EN: If target has 7+ [Laceration], Coin Power +1\n[WinDuel] Gain 1 [Protection] next turn
   PL: Jeśli [Laceration] celu wynosi co najmniej 7: moc monety +1\n[WinDuel] Zyskuje na następną turę: [Protection] 1
577. [Umiejętność wroga [9011302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Umiejętność wroga [9011302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Umiejętność wroga [9011303] (ulepszenie 1) — nazwa] 발경
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011303].levelList[level=1].name
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Umiejętność wroga [9011303] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상이면 코인 위력 +1\n[StartBattle] [Protection] 1 얻음\n[WinDuel] 다음 턴에 [Protection] 1 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011303].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [StartBattle], [Protection], [WinDuel]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If target has 5+ [Laceration], Coin Power +1\n[StartBattle] Gain 1 [Protection]\n[WinDuel] Gain 1 [Protection] next turn
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[StartBattle] Zyskuje: [Protection] 1\n[WinDuel] Zyskuje na następną turę: [Protection] 1
581. [Umiejętność wroga [9011303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Umiejętność wroga [9011303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Umiejętność wroga [9011304] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011304].levelList[level=1].name
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Umiejętność wroga [9011304] (ulepszenie 1) — opis] [StartBattle] [Protection] 2 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Protection]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection
   EN: [StartBattle] Gain 2 [Protection]
   PL: [StartBattle] Zyskuje: [Protection] 2
585. [Umiejętność wroga [9101301] (ulepszenie 1) — nazwa] 먹구름
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101301].levelList[level=1].name
   limit: do 40 znaków
   EN: Shadow Cloud
   PL: Czarna chmura
586. [Umiejętność wroga [9101301] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 피해량 +10%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] If target has [Laceration], deal +10% damage
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: obrażenia +10%
587. [Umiejętność wroga [9101301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration] and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4 (licznik +1)
588. [Umiejętność wroga [9101301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여, [Laceration] 횟수 1 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Umiejętność wroga [9101302] (ulepszenie 1) — nazwa] 뒷처리
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].name
   limit: do 40 znaków
   EN: Clean Up
   PL: Sprzątanie
590. [Umiejętność wroga [9101302] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면 코인 위력 +1
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Coin Power +1
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
591. [Umiejętność wroga [9101302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashTakeDamageUp] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [OnSucceedAttack] Inflict 1 [SlashTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashTakeDamageUp] 1
592. [Umiejętność wroga [9101302] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 1 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 1
593. [Umiejętność wroga [9101302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashTakeDamageUp] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 591 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Umiejętność wroga [9101302] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 592 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [9101303] (ulepszenie 1) — nazwa] 구름 베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101303].levelList[level=1].name
   limit: do 40 znaków
   EN: Lenticular Slash
   PL: Cięcie chmury
596. [Umiejętność wroga [9101303] (ulepszenie 1) — opis] 대상의 [Laceration]이 5 이상이면 코인 위력 +1
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101303].levelList[level=1].desc
   (powtórzenie elementu 590 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Umiejętność wroga [9101303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Paralysis] 1 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 493 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [9101303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 8 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 8 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 8
599. [Umiejętność wroga [9101303] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Umiejętność wroga [9101304] (ulepszenie 1) — nazwa] 날카로운 칼날
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101304].levelList[level=1].name
   limit: do 40 znaków
   EN: Sharp Edge
   PL: Wyostrzone ostrze
601. [Umiejętność wroga [9101304] (ulepszenie 1) — opis] [StartBattle] 자신을 포함한 모든 아군에게 [SlashDamageUp] 2 부여\n[StartBattle] [SlashResultUp] 2 얻음
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101304].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SlashDamageUp], [SlashResultUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: [StartBattle] Apply 2 [SlashDamageUp] to all allies, including this unit\n[StartBattle] Gain 2 [SlashResultUp]
   PL: [StartBattle] Nakłada na wszystkich sojuszników (w tym tę jednostkę): [SlashDamageUp] 2\n[StartBattle] Zyskuje: [SlashResultUp] 2
602. [Umiejętność wroga [9101304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Umiejętność wroga [9101305] (ulepszenie 1) — nazwa] 쾌청 베기
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].name
   limit: do 40 znaków
   EN: Sky-clearing Cut
   PL: Cięcie na pogodne niebo
604. [Umiejętność wroga [9101305] (ulepszenie 1) — opis] [StartBattle] 메인 타겟의 [Laceration]이 10이상이면, 공격 가중치 +1\n[StartBattle] 이번 턴에 사용하는 공격 스킬이 5개라면, 최종 위력 +5\n[WinDuel] 모든 아군 정신력 10 회복\n대상의 [Laceration]이 7 이상이면, 피해량 +30%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Laceration], [WinDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [StartBattle] If the main target has 10+ [Laceration], Atk Weight +1\n[StartBattle] If this unit will use 5+ Attack Skills this turn, Final Power +5\n[WinDuel] All allies heal 10 SP\nIf target has 7+ [Laceration], deal +30% damage
   PL: [StartBattle] Jeśli [Laceration] głównego celu wynosi co najmniej 10: waga ataku +1\n[StartBattle] Jeśli w tej turze używa 5 umiejętności ataku: moc końcowa +5\n[WinDuel] Wszyscy sojusznicy odzyskują 10 pkt Poczytalności\nJeśli [Laceration] celu wynosi co najmniej 7: obrażenia +30%
605. [Umiejętność wroga [9101305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 2 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 2 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 2
606. [Umiejętność wroga [9101305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] [Laceration] 3 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Laceration]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttackHead] Inflict 3 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada: [Laceration] 3
607. [Umiejętność wroga [9101305] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상의 [Laceration]이 7 이상이면, 피해량 +50%
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 7+ [Laceration], deal +50% damage
   PL: Jeśli [Laceration] celu wynosi co najmniej 7: obrażenia +50%
608. [Umiejętność wroga [9101305] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 10 부여
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101305].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +10 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +10)
609. [Umiejętność wroga [9101306] (ulepszenie 1) — nazwa] 뒷골목의 규칙
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101306].levelList[level=1].name
   limit: do 40 znaków
   EN: Rules of the Backstreets
   PL: Zasady Zaułków
610. [Umiejętność wroga [9101306] (ulepszenie 1) — opis] [WhenUse] 자신 제외 살아있는 아군 수만큼 1코인 추가 (최대 3)
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Add 1 more coin per every surviving other ally (Max 3)
   PL: [WhenUse] +1 moneta za każdego innego żywego sojusznika (maks. 3)
611. [Umiejętność wroga [9101306] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Umiejętność wroga [9101306] (ulepszenie 1) — moneta 1, efekt 2 — opis] [EnemyKill] 모든 아군 정신력 20 회복
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101306].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] All allies heal 20 SP
   PL: [EnemyKill] Wszyscy sojusznicy odzyskują 20 pkt Poczytalności

## [ycgd] Pasywka wroga: Passives_Abnormality-ycgd
- plik gry: `Passives_Abnormality-ycgd.json`

613. [[ycgd] Pasywka wroga [815101] — nazwa] 죄악 저항
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815101].name
   limit: do 40 znaków
   EN: Sin Resistance
   PL: Odporność na grzechy
614. [[ycgd] Pasywka wroga [815101] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Combustion] 피해 50% 감소.
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Combustion] damage.
   PL: Poza przełamaniem i zniszczeniem części obrażenia od efektu [Combustion] -50%.
615. [[ycgd] Pasywka wroga [815201] — nazwa] 죄악 저항
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815201].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [[ycgd] Pasywka wroga [815201] — opis] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 50% 감소.
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Sinking] damage.
   PL: Poza przełamaniem i zniszczeniem części obrażenia od efektu [Sinking] -50%.
617. [[ycgd] Pasywka wroga [815301] — nazwa] 한 서린 검집
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815301].name
   limit: do 40 znaków
   EN: Resentful Scabbard
   PL: Pochwa Pełna Żalu
618. [[ycgd] Pasywka wroga [815301] — opis] 골단이 공격 슬롯에 있을 때, 턴 시작 시 [Grudge]를 얻음. 턴 종료 시 [Grudge]를 제거
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815301].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Grudge]
   znaczenie tagów: [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: Gain [Grudge] at Turn Start if 'To Claim Your Bones' is in the Skill Slot. Remove [Grudge] at Turn End
   PL: Gdy ‘Zmiażdżyć kości’ jest w slocie ataku, na początku tury zyskuje efekt [Grudge]. Na koniec tury usuwa efekt [Grudge]
619. [[ycgd] Pasywka wroga [815402] — nazwa] 칼춤
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815402].name
   (powtórzenie elementu 528 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [[ycgd] Pasywka wroga [815402] — opis] 체력이 20% 남았을 때, 패턴이 변경됨.\n체력이 20% 이하가 될 때, 다음 턴부터 매 턴마다 [Grudge]를 20 얻음. [Grudge]가 제거되지 않음
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815402].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Grudge]
   znaczenie tagów: [Grudge] = 맺혀가는 응어리 / Growing Resentment
   EN: At 20% HP, gains a new pattern.\nAt 20%- HP, starting next turn, gain 20 [Grudge] every turn. [Grudge] no longer expires
   PL: Gdy zostaje 20% HP, zmienia się schemat działania.\nPrzy HP 20% lub mniej od następnej tury co turę zyskuje: [Grudge] 20. Efekt [Grudge] nie znika
621. [[ycgd] Pasywka wroga [815403] — nazwa] 맺혀가는 응어리
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815403].name
   limit: do 40 znaków
   EN: Growing Resentment
   PL: Narastająca uraza
622. [[ycgd] Pasywka wroga [815403] — opis] 침잠 피해를 받을 경우, 다음 턴에 방어 레벨 감소 1 얻음. (턴 당 5회)
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815403].desc
   limit: do 120 znaków
   EN: When taking Sinking damage, gain 1 Defense Level Down next turn. (5 times per turn)
   PL: Po obrażeniach od Zatonięcia w następnej turze zyskuje Spadek Poziomu Obrony 1. (5 razy na turę)
