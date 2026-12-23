# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników (część p) — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality.json`

1. [Umiejętność wroga [800001] (ulepszenie 1) — nazwa] 방어
   źródło: Skills_Abnormality.json :: dataList[id=800001].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Obrona
2. [Umiejętność wroga [800002] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality.json :: dataList[id=800002].levelList[level=1].name
   limit: do 40 znaków
   EN: Evade
   PL: Unik
3. [Umiejętność wroga [800003] (ulepszenie 1) — nazwa] 반격
   źródło: Skills_Abnormality.json :: dataList[id=800003].levelList[level=1].name
   limit: do 40 znaków
   EN: Counter
   PL: Kontra
4. [Umiejętność wroga [800004] (ulepszenie 1) — nazwa] 회피
   źródło: Skills_Abnormality.json :: dataList[id=800004].levelList[level=1].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Umiejętność wroga [8001001] (ulepszenie 1) — nazwa] 불신
   źródło: Skills_Abnormality.json :: dataList[id=8001001].levelList[level=1].name
   limit: do 40 znaków
   EN: Distrust
   PL: Nieufność
6. [Umiejętność wroga [8001002] (ulepszenie 1) — nazwa] 빛바랜 줄기
   źródło: Skills_Abnormality.json :: dataList[id=8001002].levelList[level=1].name
   limit: do 40 znaków
   EN: Pale Stem
   PL: Wyblakła łodyga
7. [Umiejętność wroga [8001003] (ulepszenie 1) — nazwa] 빛바랜 줄기
   źródło: Skills_Abnormality.json :: dataList[id=8001003].levelList[level=1].name
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Umiejętność wroga [8001004] (ulepszenie 1) — nazwa] 뿌리 가시
   źródło: Skills_Abnormality.json :: dataList[id=8001004].levelList[level=1].name
   limit: do 40 znaków
   EN: Root Spike
   PL: Korzeniowy kolec
9. [Umiejętność wroga [8001004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=8001004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +3 Bleed Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: licznik Krwawienia +3
10. [Umiejętność wroga [8001005] (ulepszenie 1) — nazwa] 모두의 아픔
   źródło: Skills_Abnormality.json :: dataList[id=8001005].levelList[level=1].name
   limit: do 40 znaków
   EN: Shared Pain
   PL: Ból wszystkich
11. [Umiejętność wroga [8001005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=8001005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Fragile next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność 1
12. [Umiejętność wroga [8001006] (ulepszenie 1) — nazwa] 허무의 열매
   źródło: Skills_Abnormality.json :: dataList[id=8001006].levelList[level=1].name
   limit: do 40 znaków
   EN: Vain Fruit
   PL: Owoc marności
13. [Umiejętność wroga [800501] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality.json :: dataList[id=800501].levelList[level=1].name
   limit: do 40 znaków
   EN: Nibble
   PL: Rozszarpanie zębami
14. [Umiejętność wroga [800502] (ulepszenie 1) — nazwa] 탐욕스러운 식사
   źródło: Skills_Abnormality.json :: dataList[id=800502].levelList[level=1].name
   limit: do 40 znaków
   EN: Greedy Gluttons
   PL: Zachłanny posiłek
15. [Umiejętność wroga [800502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=800502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Heal 1 HP
   PL: [OnSucceedAttackHead] Odzyskuje 1 pkt HP
16. [Umiejętność wroga [800502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=800502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność wroga [800502] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=800502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność wroga [800601] (ulepszenie 1) — nazwa] 구르기
   źródło: Skills_Abnormality.json :: dataList[id=800601].levelList[level=1].name
   limit: do 40 znaków
   EN: Roll
   PL: Toczenie się
19. [Umiejętność wroga [800602] (ulepszenie 1) — nazwa] 나태한 손아귀
   źródło: Skills_Abnormality.json :: dataList[id=800602].levelList[level=1].name
   limit: do 40 znaków
   EN: Slothful Grip
   PL: Gnuśny uścisk
20. [Umiejętność wroga [800602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=800602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 3
21. [Umiejętność wroga [800701] (ulepszenie 1) — nazwa] 지지기
   źródło: Skills_Abnormality.json :: dataList[id=800701].levelList[level=1].name
   limit: do 40 znaków
   EN: Sear
   PL: Przypalanie
22. [Umiejętność wroga [800702] (ulepszenie 1) — nazwa] 폭발하는 분노
   źródło: Skills_Abnormality.json :: dataList[id=800702].levelList[level=1].name
   limit: do 40 znaków
   EN: Explosive Wrath
   PL: Wybuchowy gniew
23. [Umiejętność wroga [800702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=800702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Burn next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Oparzenie 2
24. [Umiejętność wroga [800201] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Abnormality.json :: dataList[id=800201].levelList[level=1].name
   limit: do 40 znaków
   EN: Slam
   PL: Grzmotnięcie
25. [Umiejętność wroga [800202] (ulepszenie 1) — nazwa] 내려치기
   źródło: Skills_Abnormality.json :: dataList[id=800202].levelList[level=1].name
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność wroga [800203] (ulepszenie 1) — nazwa] 땅울림
   źródło: Skills_Abnormality.json :: dataList[id=800203].levelList[level=1].name
   limit: do 40 znaków
   EN: Quake
   PL: Drżenie ziemi
27. [Umiejętność wroga [800203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=800203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 1
28. [Umiejętność wroga [800204] (ulepszenie 1) — nazwa] 산제물 의식
   źródło: Skills_Abnormality.json :: dataList[id=800204].levelList[level=1].name
   limit: do 40 znaków
   EN: Live Offering
   PL: Żywa ofiara
29. [Umiejętność wroga [800204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=800204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: licznik Krwawienia +3
30. [Umiejętność wroga [800205] (ulepszenie 1) — nazwa] 타오르는 우주
   źródło: Skills_Abnormality.json :: dataList[id=800205].levelList[level=1].name
   limit: do 40 znaków
   EN: Universe Aflame
   PL: Płonący wszechświat
31. [Umiejętność wroga [800206] (ulepszenie 1) — nazwa] 굳건한 제단
   źródło: Skills_Abnormality.json :: dataList[id=800206].levelList[level=1].name
   limit: do 40 znaków
   EN: Stalwart Altar
   PL: Niewzruszony ołtarz
32. [Umiejętność wroga [800207] (ulepszenie 1) — nazwa] 타오르는 우주
   źródło: Skills_Abnormality.json :: dataList[id=800207].levelList[level=1].name
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność wroga [800207] (ulepszenie 1) — opis] [CantDuel] 아군을 타겟으로 지정
   źródło: Skills_Abnormality.json :: dataList[id=800207].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel] Targets allies
   PL: [CantDuel] Bierze na cel sojuszników
34. [Umiejętność wroga [800301] (ulepszenie 1) — nazwa] 찌르기
   źródło: Skills_Abnormality.json :: dataList[id=800301].levelList[level=1].name
   limit: do 40 znaków
   EN: Lunge
   PL: Pchnięcie
35. [Umiejętność wroga [800301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +1 Bleed Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: licznik Krwawienia +1
36. [Umiejętność wroga [800302] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality.json :: dataList[id=800302].levelList[level=1].name
   limit: do 40 znaków
   EN: Claw
   PL: Drapnięcie
37. [Umiejętność wroga [800302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność wroga [800402] (ulepszenie 1) — nazwa] 고통스러운 찌르기
   źródło: Skills_Abnormality.json :: dataList[id=800402].levelList[level=1].name
   limit: do 40 znaków
   EN: Severe Lunge
   PL: Bolesny wypad
39. [Umiejętność wroga [800402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność wroga [800402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 화상 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +1 Burn Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: licznik Oparzenia +1
41. [Umiejętność wroga [800403] (ulepszenie 1) — nazwa] 고통스러운 할퀴기
   źródło: Skills_Abnormality.json :: dataList[id=800403].levelList[level=1].name
   limit: do 40 znaków
   EN: Raw Claw
   PL: Bolesne drapnięcie
42. [Umiejętność wroga [800403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Umiejętność wroga [800403] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 화상 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność wroga [800401] (ulepszenie 1) — nazwa] 불 뿜기
   źródło: Skills_Abnormality.json :: dataList[id=800401].levelList[level=1].name
   limit: do 40 znaków
   EN: Belch Fire
   PL: Zionięcie ogniem
45. [Umiejętność wroga [800401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 화상 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=800401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Burn next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Oparzenie 1
46. [Umiejętność wroga [800801] (ulepszenie 1) — nazwa] 발아
   źródło: Skills_Abnormality.json :: dataList[id=800801].levelList[level=1].name
   limit: do 40 znaków
   EN: Sprout
   PL: Kiełkowanie
47. [Umiejętność wroga [800802] (ulepszenie 1) — nazwa] 황금 과실
   źródło: Skills_Abnormality.json :: dataList[id=800802].levelList[level=1].name
   limit: do 40 znaków
   EN: Golden Fruit
   PL: Złoty owoc
48. [Umiejętność wroga [800802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [DefeatDuel] 자신에게 피해 20
   źródło: Skills_Abnormality.json :: dataList[id=800802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Take 20 damage
   PL: [DefeatDuel] Otrzymuje 20 pkt obrażeń
49. [Umiejętność wroga [800802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [DefeatDuel] 황금빛 1 잃음
   źródło: Skills_Abnormality.json :: dataList[id=800802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 1 Golden Sheen
   PL: [DefeatDuel] Traci: Złoty Blask 1
50. [Umiejętność wroga [800803] (ulepszenie 1) — nazwa] 단단한 황금
   źródło: Skills_Abnormality.json :: dataList[id=800803].levelList[level=1].name
   limit: do 40 znaków
   EN: Solid Gold
   PL: Twarde złoto
51. [Umiejętność wroga [800901] (ulepszenie 1) — nazwa] 영양분 흡수
   źródło: Skills_Abnormality.json :: dataList[id=800901].levelList[level=1].name
   limit: do 40 znaków
   EN: Absorb Nutrients
   PL: Wchłanianie składników
52. [Umiejętność wroga [800901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 3 회복
   źródło: Skills_Abnormality.json :: dataList[id=800901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Main body heals 3 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 3 pkt HP
53. [Umiejętność wroga [800902] (ulepszenie 1) — nazwa] 허물어지는 과육
   źródło: Skills_Abnormality.json :: dataList[id=800902].levelList[level=1].name
   limit: do 40 znaków
   EN: Deteriorating Flesh
   PL: Rozpadający się miąższ
54. [Umiejętność wroga [800902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=800902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Umiejętność wroga [800902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=800902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 2
56. [Umiejętność wroga [800903] (ulepszenie 1) — nazwa] 포획
   źródło: Skills_Abnormality.json :: dataList[id=800903].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangle
   PL: Pochwycenie
57. [Umiejętność wroga [800903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 10 회복
   źródło: Skills_Abnormality.json :: dataList[id=800903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Main body heals 10 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 10 pkt HP
58. [Umiejętność wroga [800903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=800903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 5
59. [Umiejętność wroga [801001] (ulepszenie 1) — nazwa] 일을 하자...
   źródło: Skills_Abnormality.json :: dataList[id=801001].levelList[level=1].name
   limit: do 40 znaków
   EN: Let’s Get to Work…
   PL: Do roboty…
60. [Umiejętność wroga [801002] (ulepszenie 1) — nazwa] 열심히!
   źródło: Skills_Abnormality.json :: dataList[id=801002].levelList[level=1].name
   limit: do 40 znaków
   EN: Work Hard!
   PL: Pilnie!
61. [Umiejętność wroga [801002] (ulepszenie 1) — opis] [WhenUse] 자신에게 피해 10.\n 스킬 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=801002].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 10 HP; Skill Power +1
   PL: [WhenUse] Zadaje sobie 10 pkt obrażeń.\n Moc umiejętności +1
62. [Umiejętność wroga [801003] (ulepszenie 1) — nazwa] 바빠...
   źródło: Skills_Abnormality.json :: dataList[id=801003].levelList[level=1].name
   limit: do 40 znaków
   EN: So Busy…
   PL: Zajęty…
63. [Umiejętność wroga [801101] (ulepszenie 1) — nazwa] 해치우자...
   źródło: Skills_Abnormality.json :: dataList[id=801101].levelList[level=1].name
   limit: do 40 znaków
   EN: Best Get It Over With…
   PL: Miejmy to z głowy…
64. [Umiejętność wroga [801102] (ulepszenie 1) — nazwa] 부지런히!
   źródło: Skills_Abnormality.json :: dataList[id=801102].levelList[level=1].name
   limit: do 40 znaków
   EN: Stay Diligent!
   PL: Pracowicie!
65. [Umiejętność wroga [801102] (ulepszenie 1) — opis] [WhenUse] 자신에게 피해 10.\n 스킬 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=801102].levelList[level=1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność wroga [801103] (ulepszenie 1) — nazwa] 바빠...
   źródło: Skills_Abnormality.json :: dataList[id=801103].levelList[level=1].name
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Umiejętność wroga [801201] (ulepszenie 1) — nazwa] 일할 시간이다!
   źródło: Skills_Abnormality.json :: dataList[id=801201].levelList[level=1].name
   limit: do 40 znaków
   EN: Worktime!
   PL: Czas do pracy!
68. [Umiejętność wroga [801202] (ulepszenie 1) — nazwa] 일하자!
   źródło: Skills_Abnormality.json :: dataList[id=801202].levelList[level=1].name
   limit: do 40 znaków
   EN: Get to Work!
   PL: Do pracy!
69. [Umiejętność wroga [801202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 신속 2 얻음
   źródło: Skills_Abnormality.json :: dataList[id=801202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Haste next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Przyspieszenie 2
70. [Umiejętność wroga [801203] (ulepszenie 1) — nazwa] 신난다!!
   źródło: Skills_Abnormality.json :: dataList[id=801203].levelList[level=1].name
   limit: do 40 znaków
   EN: So Excited!!
   PL: Ale frajda!!
71. [Umiejętność wroga [801203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Take 3 damage
   PL: [OnSucceedAttack] Zadaje sobie 3 pkt obrażeń
72. [Umiejętność wroga [801203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność wroga [801204] (ulepszenie 1) — nazwa] 응☆징
   źródło: Skills_Abnormality.json :: dataList[id=801204].levelList[level=1].name
   limit: do 40 znaków
   EN: PUNISH☆MENT
   PL: Ka☆ra
74. [Umiejętność wroga [801204] (ulepszenie 1) — opis] [WhenUse] 자신에게 피해 10.\n 스킬 위력 +2
   źródło: Skills_Abnormality.json :: dataList[id=801204].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 10 HP; Skill Power +2
   PL: [WhenUse] Zadaje sobie 10 pkt obrażeń.\n Moc umiejętności +2
75. [Umiejętność wroga [801205] (ulepszenie 1) — nazwa] 비.상.이.다!!!
   źródło: Skills_Abnormality.json :: dataList[id=801205].levelList[level=1].name
   limit: do 40 znaków
   EN: E-MER-GEN-CY!!!
   PL: A-LARM!!!
76. [Umiejętność wroga [801205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność wroga [801205] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801205].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność wroga [801205] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801205].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność wroga [801206] (ulepszenie 1) — nazwa] 방해하지마?!
   źródło: Skills_Abnormality.json :: dataList[id=801206].levelList[level=1].name
   limit: do 40 znaków
   EN: Don’t Stop Me?!
   PL: Nie przeszkadzaj?!
80. [Umiejętność wroga [801301] (ulepszenie 1) — nazwa] 억압된 몸짓
   źródło: Skills_Abnormality.json :: dataList[id=801301].levelList[level=1].name
   limit: do 40 znaków
   EN: Repressed Gesture
   PL: Stłamszony gest
81. [Umiejętność wroga [801302] (ulepszenie 1) — nazwa] 조여드는 욕망
   źródło: Skills_Abnormality.json :: dataList[id=801302].levelList[level=1].name
   limit: do 40 znaków
   EN: Constricting Desires
   PL: Zaciskające się Pragnienia
82. [Umiejętność wroga [801303] (ulepszenie 1) — nazwa] 분홍빛 춤
   źródło: Skills_Abnormality.json :: dataList[id=801303].levelList[level=1].name
   limit: do 40 znaków
   EN: Rosy Dance
   PL: Różany taniec
83. [Umiejętność wroga [801303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 욕망 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=801303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Urge next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Pożądanie 1
84. [Umiejętność wroga [801303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 욕망 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=801303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Umiejętność wroga [801401] (ulepszenie 1) — nazwa] 억압된 몸짓
   źródło: Skills_Abnormality.json :: dataList[id=801401].levelList[level=1].name
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Umiejętność wroga [801402] (ulepszenie 1) — nazwa] 조여드는 욕망
   źródło: Skills_Abnormality.json :: dataList[id=801402].levelList[level=1].name
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność wroga [801403] (ulepszenie 1) — nazwa] 분홍빛 춤
   źródło: Skills_Abnormality.json :: dataList[id=801403].levelList[level=1].name
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
88. [Umiejętność wroga [801403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 욕망 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=801403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Urge next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Pożądanie 2
89. [Umiejętność wroga [801501] (ulepszenie 1) — nazwa] 돈 벌 시간이다!
   źródło: Skills_Abnormality.json :: dataList[id=801501].levelList[level=1].name
   limit: do 40 znaków
   EN: Breadwinning!
   PL: Czas zarabiać!
90. [Umiejętność wroga [801502] (ulepszenie 1) — nazwa] 돈 벌자!
   źródło: Skills_Abnormality.json :: dataList[id=801502].levelList[level=1].name
   limit: do 40 znaków
   EN: Make Some Riches!
   PL: Zarabiajmy!
91. [Umiejętność wroga [801502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 신속 2 얻음
   źródło: Skills_Abnormality.json :: dataList[id=801502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność wroga [801503] (ulepszenie 1) — nazwa] 재미난다!!
   źródło: Skills_Abnormality.json :: dataList[id=801503].levelList[level=1].name
   limit: do 40 znaków
   EN: Thoroughly Amusing!!
   PL: Ale zabawa!!
93. [Umiejętność wroga [801503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Take 3 damage
   PL: [OnSucceedAttackHead] Zadaje sobie 3 pkt obrażeń
94. [Umiejętność wroga [801503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 자신에게 피해 3
   źródło: Skills_Abnormality.json :: dataList[id=801503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność wroga [801504] (ulepszenie 1) — nazwa] 반짝☆반짝 돌아!?
   źródło: Skills_Abnormality.json :: dataList[id=801504].levelList[level=1].name
   limit: do 40 znaków
   EN: Twinkle☆Sprinkle Spinny!?
   PL: Błysk☆błysk, kręć się?!
96. [Umiejętność wroga [801504] (ulepszenie 1) — opis] [WhenUse] 자신에게 피해 10.\n 스킬 위력 +2
   źródło: Skills_Abnormality.json :: dataList[id=801504].levelList[level=1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność wroga [801504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 욕망 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=801504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Urge next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Pożądanie 3
98. [Umiejętność wroga [801601] (ulepszenie 1) — nazwa] 쏘아대기
   źródło: Skills_Abnormality.json :: dataList[id=801601].levelList[level=1].name
   limit: do 40 znaków
   EN: Fire Off
   PL: Wystrzał
99. [Umiejętność wroga [801602] (ulepszenie 1) — nazwa] 터져나오는 우울
   źródło: Skills_Abnormality.json :: dataList[id=801602].levelList[level=1].name
   limit: do 40 znaków
   EN: Bursting Gloom
   PL: Wybuch przygnębienia
100. [Umiejętność wroga [801602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=801602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Sinking next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Zatonięcie 3
101. [Umiejętność wroga [801701] (ulepszenie 1) — nazwa] 내려찍기
   źródło: Skills_Abnormality.json :: dataList[id=801701].levelList[level=1].name
   limit: do 40 znaków
   EN: Strike Down
   PL: Rąbnięcie z góry
102. [Umiejętność wroga [801702] (ulepszenie 1) — nazwa] 꿰뚫는 욕망
   źródło: Skills_Abnormality.json :: dataList[id=801702].levelList[level=1].name
   limit: do 40 znaków
   EN: Piercing Lust
   PL: Przeszywająca żądza
103. [Umiejętność wroga [801702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=801702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bleed next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Krwawienie 2
104. [Umiejętność wroga [801801] (ulepszenie 1) — nazwa] 갈아내기
   źródło: Skills_Abnormality.json :: dataList[id=801801].levelList[level=1].name
   limit: do 40 znaków
   EN: Grind
   PL: Mielenie
105. [Umiejętność wroga [801802] (ulepszenie 1) — nazwa] 교만한 분쇄
   źródło: Skills_Abnormality.json :: dataList[id=801802].levelList[level=1].name
   limit: do 40 znaków
   EN: Prideful Runover
   PL: Pyszne zmiażdżenie
106. [Umiejętność wroga [801802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=801802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Umiejętność wroga [801802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=801802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Umiejętność wroga [801901] (ulepszenie 1) — nazwa] 부리 찍기
   źródło: Skills_Abnormality.json :: dataList[id=801901].levelList[level=1].name
   limit: do 40 znaków
   EN: Beak Pick
   PL: Dziobnięcie
109. [Umiejętność wroga [801902] (ulepszenie 1) — nazwa] 후려베기
   źródło: Skills_Abnormality.json :: dataList[id=801902].levelList[level=1].name
   limit: do 40 znaków
   EN: Slicing Smack
   PL: Tnące smagnięcie
110. [Umiejętność wroga [801903] (ulepszenie 1) — nazwa] 발길질
   źródło: Skills_Abnormality.json :: dataList[id=801903].levelList[level=1].name
   limit: do 40 znaków
   EN: Foot Stomp
   PL: Kopniaki
111. [Umiejętność wroga [801903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=801903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Umiejętność wroga [802101] (ulepszenie 1) — nazwa] 부리 쪼기
   źródło: Skills_Abnormality.json :: dataList[id=802101].levelList[level=1].name
   limit: do 40 znaków
   EN: Beak Peck
   PL: Dziobanie
113. [Umiejętność wroga [802102] (ulepszenie 1) — nazwa] 얼음 뱉기
   źródło: Skills_Abnormality.json :: dataList[id=802102].levelList[level=1].name
   limit: do 40 znaków
   EN: Ice Chuck
   PL: Plucie lodem
114. [Umiejętność wroga [802103] (ulepszenie 1) — nazwa] 부리 부수기
   źródło: Skills_Abnormality.json :: dataList[id=802103].levelList[level=1].name
   limit: do 40 znaków
   EN: Beak Smash
   PL: Miażdżący dziób
115. [Umiejętność wroga [802103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Umiejętność wroga [802401] (ulepszenie 1) — nazwa] 기괴한 눈동자
   źródło: Skills_Abnormality.json :: dataList[id=802401].levelList[level=1].name
   limit: do 40 znaków
   EN: Eerie Eyes
   PL: Upiorne oczy
117. [Umiejętność wroga [802401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신피해 5
   źródło: Skills_Abnormality.json :: dataList[id=802401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
118. [Umiejętność wroga [802401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상에게 정신피해 5
   źródło: Skills_Abnormality.json :: dataList[id=802401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność wroga [802402] (ulepszenie 1) — nazwa] 어설픈 모방
   źródło: Skills_Abnormality.json :: dataList[id=802402].levelList[level=1].name
   limit: do 40 znaków
   EN: Imperfect Imitation
   PL: Nieudolne naśladownictwo
120. [Umiejętność wroga [802402] (ulepszenie 1) — opis] 피격 당한 공격을 모방하여 사용.\n[WhenUse] 대상에게 정신피해 10
   źródło: Skills_Abnormality.json :: dataList[id=802402].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: Copies a skill that hit this unit\n[WhenUse] Deal 10 SP damage
   PL: Naśladuje i używa ataku, którym jednostkę trafiono.\n[WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności
121. [Umiejętność wroga [802403] (ulepszenie 1) — nazwa] 껍데기 고치기
   źródło: Skills_Abnormality.json :: dataList[id=802403].levelList[level=1].name
   limit: do 40 znaków
   EN: Adjust Shell
   PL: Poprawienie skorupy
122. [Umiejętność wroga [802403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 10%만큼 체력 회복. 본능을 1 얻음
   źródło: Skills_Abnormality.json :: dataList[id=802403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10% of Max HP; Gain 1 Instincts
   PL: [OnSucceedAttack] Odzyskuje HP równe 10% maks. HP. Zyskuje: Instynkt 1
123. [Umiejętność wroga [802404] (ulepszenie 1) — nazwa] 뼈 폭발
   źródło: Skills_Abnormality.json :: dataList[id=802404].levelList[level=1].name
   limit: do 40 znaków
   EN: Bone Blast
   PL: Wybuch kości
124. [Umiejętność wroga [802404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 10%만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=802404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10% of Max HP
   PL: [OnSucceedAttack] Odzyskuje HP równe 10% maks. HP
125. [Umiejętność wroga [802404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=802404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 10
126. [Umiejętność wroga [802501] (ulepszenie 1) — nazwa] 거친 할퀴기
   źródło: Skills_Abnormality.json :: dataList[id=802501].levelList[level=1].name
   limit: do 40 znaków
   EN: Violent Scratch
   PL: Dzikie drapanie
127. [Umiejętność wroga [802501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bleed next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Krwawienie 1
128. [Umiejętność wroga [802501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność wroga [802501] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność wroga [802502] (ulepszenie 1) — nazwa] 광적인 돌진
   źródło: Skills_Abnormality.json :: dataList[id=802502].levelList[level=1].name
   limit: do 40 znaków
   EN: Rabid Ram
   PL: Szaleńczy taran
131. [Umiejętność wroga [802502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 4
132. [Umiejętność wroga [802502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność wroga [802503] (ulepszenie 1) — nazwa] 갈기갈기
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].name
   limit: do 40 znaków
   EN: Tear Apart
   PL: Na strzępy
134. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 1
136. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Umiejętność wroga [802503] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802503].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność wroga [802504] (ulepszenie 1) — nazwa] 광폭한 추격
   źródło: Skills_Abnormality.json :: dataList[id=802504].levelList[level=1].name
   limit: do 40 znaków
   EN: Furious Chase
   PL: Wściekły pościg
143. [Umiejętność wroga [802504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 횟수 6 증가
   źródło: Skills_Abnormality.json :: dataList[id=802504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +6 Bleed Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: licznik Krwawienia +6
144. [Umiejętność wroga [802504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 파열 횟수 6 증가
   źródło: Skills_Abnormality.json :: dataList[id=802504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +6 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: licznik Rozerwania +6
145. [Umiejętność wroga [802505] (ulepszenie 1) — nazwa] 날 선 경계
   źródło: Skills_Abnormality.json :: dataList[id=802505].levelList[level=1].name
   limit: do 40 znaków
   EN: Sharp Alertness
   PL: Wyostrzona czujność
146. [Umiejętność wroga [802701] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality.json :: dataList[id=802701].levelList[level=1].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Umiejętność wroga [802701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Umiejętność wroga [802702] (ulepszenie 1) — nazwa] 경계
   źródło: Skills_Abnormality.json :: dataList[id=802702].levelList[level=1].name
   limit: do 40 znaków
   EN: Lookout
   PL: Czaty
149. [Umiejętność wroga [802703] (ulepszenie 1) — nazwa] 눈 먼 돌진
   źródło: Skills_Abnormality.json :: dataList[id=802703].levelList[level=1].name
   limit: do 40 znaków
   EN: Blind Charge
   PL: Ślepa szarża
150. [Umiejętność wroga [802703] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=802703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2
151. [Umiejętność wroga [802703] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=802703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność wroga [802801] (ulepszenie 1) — nazwa] 휘감는 팔
   źródło: Skills_Abnormality.json :: dataList[id=802801].levelList[level=1].name
   limit: do 40 znaków
   EN: Coiling Arms
   PL: Oplatające ramiona
153. [Umiejętność wroga [802801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=802801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 3
154. [Umiejętność wroga [802802] (ulepszenie 1) — nazwa] 똬리 틀기
   źródło: Skills_Abnormality.json :: dataList[id=802802].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
155. [Umiejętność wroga [802802] (ulepszenie 1) — opis] [DefeatDuel] 본능을 1 잃음
   źródło: Skills_Abnormality.json :: dataList[id=802802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 1 Instincts
   PL: [DefeatDuel] Traci: Instynkt 1
156. [Umiejętność wroga [802802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 20 회복, 출혈 횟수 5 증가
   źródło: Skills_Abnormality.json :: dataList[id=802802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20 HP; Inflict +5 Bleed Count
   PL: [OnSucceedAttack] Odzyskuje 20 pkt HP, licznik Krwawienia +5
157. [Umiejętność wroga [802803] (ulepszenie 1) — nazwa] 양팔 휘두르기
   źródło: Skills_Abnormality.json :: dataList[id=802803].levelList[level=1].name
   limit: do 40 znaków
   EN: Swinging Arms
   PL: Zamach obu ramion
158. [Umiejętność wroga [802803] (ulepszenie 1) — opis] 파괴된 팔의 수만큼 스킬 위력 감소
   źródło: Skills_Abnormality.json :: dataList[id=802803].levelList[level=1].desc
   limit: do 120 znaków
   EN: Skill Power -1 for each broken arm
   PL: Moc umiejętności maleje o liczbę zniszczonych rąk
159. [Umiejętność wroga [802803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed and 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2, Paraliż 1
160. [Umiejętność wroga [802803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność wroga [802803] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 4, 마비 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=802803].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Bleed and 2 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 4, Paraliż 2
162. [Umiejętność wroga [802804] (ulepszenie 1) — nazwa] 양팔 후려치기
   źródło: Skills_Abnormality.json :: dataList[id=802804].levelList[level=1].name
   limit: do 40 znaków
   EN: Thrashing Arms
   PL: Smagnięcie obu ramion
163. [Umiejętność wroga [802804] (ulepszenie 1) — opis] [DefeatDuel] 본능을 1 잃음
   źródło: Skills_Abnormality.json :: dataList[id=802804].levelList[level=1].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność wroga [802804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 손상 10. 다음 턴에 속박 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=802804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10; Inflict 5 Bind next turn
   PL: [OnSucceedAttack] Zadaje 10 pkt obrażeń przełamania. Nakłada na następną turę: Spętanie 5.
165. [Umiejętność wroga [802805] (ulepszenie 1) — nazwa] 숨죽이기
   źródło: Skills_Abnormality.json :: dataList[id=802805].levelList[level=1].name
   limit: do 40 znaków
   EN: Held Breath
   PL: Wstrzymany oddech
166. [Umiejętność wroga [802805] (ulepszenie 1) — opis] [StartBattle] 본능을 1 얻음
   źródło: Skills_Abnormality.json :: dataList[id=802805].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 1 Instincts
   PL: [StartBattle] Zyskuje: Instynkt 1
167. [Umiejętność wroga [802807] (ulepszenie 1) — nazwa] 고통의 몸부림
   źródło: Skills_Abnormality.json :: dataList[id=802807].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Writhing
   PL: Wijąc się z bólu
168. [Umiejętność wroga [802807] (ulepszenie 1) — opis] [WhenUse] 체력 12 소모. 다음 턴에 출혈 5를 얻음
   źródło: Skills_Abnormality.json :: dataList[id=802807].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 12 HP; Gain 5 Bleed next turn
   PL: [WhenUse] Zużywa 12 pkt HP. Zyskuje na następną turę: Krwawienie 5
169. [Umiejętność wroga [802807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 독 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=802807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Poison next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Trucizna 3
170. [Umiejętność wroga [802807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 독 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=802807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność wroga [802807] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 독 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=802807].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność wroga [802808] (ulepszenie 1) — nazwa] 고통의 발악
   źródło: Skills_Abnormality.json :: dataList[id=802808].levelList[level=1].name
   limit: do 40 znaków
   EN: Pained Struggle
   PL: Rzucając się z bólu
173. [Umiejętność wroga [802808] (ulepszenie 1) — opis] [WhenUse] 체력 12 소모. 다음 턴에 자신의 출혈 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=802808].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 12 HP; Gain +3 Bleed Count next turn
   PL: [WhenUse] Zużywa 12 pkt HP. W następnej turze własny licznik Krwawienia +3
174. [Umiejętność wroga [802808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 6 부여
   źródło: Skills_Abnormality.json :: dataList[id=802808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 6
175. [Umiejętność wroga [802808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 6 부여
   źródło: Skills_Abnormality.json :: dataList[id=802808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność wroga [802902] (ulepszenie 1) — nazwa] 깊은 찌르기
   źródło: Skills_Abnormality.json :: dataList[id=802902].levelList[level=1].name
   limit: do 40 znaków
   EN: Deep Thrust
   PL: Głębokie pchnięcie
177. [Umiejętność wroga [802902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 6 부여
   źródło: Skills_Abnormality.json :: dataList[id=802902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 6
178. [Umiejętność wroga [802903] (ulepszenie 1) — nazwa] 쥐어짐
   źródło: Skills_Abnormality.json :: dataList[id=802903].levelList[level=1].name
   limit: do 40 znaków
   EN: The Gripping
   PL: Zaciśnięcie
179. [Umiejętność wroga [802903] (ulepszenie 1) — opis] [StartBattle] 다음 턴동안 대상을 주시함
   źródło: Skills_Abnormality.json :: dataList[id=802903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gazes into the target for the next turn
   PL: [StartBattle] Przez następną turę wpatruje się w cel
180. [Umiejętność wroga [802904] (ulepszenie 1) — nazwa] 광소
   źródło: Skills_Abnormality.json :: dataList[id=802904].levelList[level=1].name
   limit: do 40 znaków
   EN: Cackle
   PL: Szaleńczy śmiech
181. [Umiejętność wroga [802904] (ulepszenie 1) — opis] [WhenUse] 대상에게 정신피해 10
   źródło: Skills_Abnormality.json :: dataList[id=802904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Deal 10 SP damage
   PL: [WhenUse] Zadaje celowi 10 pkt obrażeń Poczytalności
182. [Umiejętność wroga [802904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Abnormality.json :: dataList[id=802904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 1 Attack Power Up next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 1
183. [Umiejętność wroga [802905] (ulepszenie 1) — nazwa] 죄악을 꿰뚫는 못
   źródło: Skills_Abnormality.json :: dataList[id=802905].levelList[level=1].name
   limit: do 40 znaków
   EN: Sin-skewering Nail
   PL: Gwóźdź przebijający grzech
184. [Umiejętność wroga [802905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Gwoździe N Corp. 1
185. [Umiejętność wroga [802905] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802905].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Umiejętność wroga [802905] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802905].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność wroga [802906] (ulepszenie 1) — nazwa] 정화
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].name
   limit: do 40 znaków
   EN: Purify
   PL: Oczyszczenie
188. [Umiejętność wroga [802906] (ulepszenie 1) — opis] [WhenUse] 대상 체력이 30%미만이면 스킬 위력 +2
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target’s HP is below 30%, Skill Power +2
   PL: [WhenUse] Jeśli HP celu jest poniżej 30%: moc umiejętności +2
189. [Umiejętność wroga [802906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 N Corp’s Nails
   PL: [OnSucceedAttack] Nakłada: Gwoździe N Corp. 1
190. [Umiejętność wroga [802906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Umiejętność wroga [802906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] N사의 못 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność wroga [802906] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상에게 N사의 못이 5이상 있으면, 흐트러짐 상태로 만들고 N사의 못을 없앰
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them and remove the Nails
   PL: [OnSucceedAttack] Jeśli cel ma Gwoździe N Corp. o wartości co najmniej 5, przełamuje go i usuwa Gwoździe
193. [Umiejętność wroga [802907] (ulepszenie 1) — nazwa] 처단할지어다!
   źródło: Skills_Abnormality.json :: dataList[id=802907].levelList[level=1].name
   limit: do 40 znaków
   EN: I Shall Claim Your Life!
   PL: Wymierzę ci sprawiedliwość!
194. [Umiejętność wroga [802907] (ulepszenie 1) — opis] [WhenUse] 대상 체력이 30%미만이면 스킬 위력 +2
   źródło: Skills_Abnormality.json :: dataList[id=802907].levelList[level=1].desc
   (powtórzenie elementu 188 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Umiejętność wroga [802907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 못이 5이상 있으면, 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality.json :: dataList[id=802907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ Nails, Stagger them
   PL: [OnSucceedAttack] Jeśli Gwoździe na celu wynoszą co najmniej 5, przełamuje go
196. [Umiejętność wroga [802907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 못 수치X3만큼 피해를 주고 못을 없앰
   źródło: Skills_Abnormality.json :: dataList[id=802907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal damage by 3x Nails on target, then remove the Nails
   PL: [OnSucceedAttack] Zadaje obrażenia równe wartości efektu Gwoździe x 3 i usuwa Gwoździe
197. [Umiejętność wroga [802908] (ulepszenie 1) — nazwa] 처단할지어다!
   źródło: Skills_Abnormality.json :: dataList[id=802908].levelList[level=1].name
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Umiejętność wroga [802908] (ulepszenie 1) — opis] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality.json :: dataList[id=802908].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] User becomes Staggered
   PL: [DefeatDuel] Wpada w stan przełamania
199. [Umiejętność wroga [802908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=802908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamuje cel i nakłada na następną turę: Podatność 10
200. [Umiejętność wroga [802910] (ulepszenie 1) — nazwa] 가소로워
   źródło: Skills_Abnormality.json :: dataList[id=802910].levelList[level=1].name
   limit: do 40 znaków
   EN: You Are Nothing
   PL: Żałosne
201. [Umiejętność wroga [802910] (ulepszenie 1) — opis] [OnSucceedEvade] 대상에게 정신피해 5
   źródło: Skills_Abnormality.json :: dataList[id=802910].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Deal 5 SP damage
   PL: [OnSucceedEvade] Zadaje celowi 5 pkt obrażeń Poczytalności
202. [Umiejętność wroga [803001] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality.json :: dataList[id=803001].levelList[level=1].name
   limit: do 40 znaków
   EN: Protoplast’s Wings
   PL: Skrzydła pierwszego człowieka
203. [Umiejętność wroga [803002] (ulepszenie 1) — nazwa] 첫 사람의 날개
   źródło: Skills_Abnormality.json :: dataList[id=803002].levelList[level=1].name
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [803003] (ulepszenie 1) — nazwa] 무구한 날개짓
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].name
   limit: do 40 znaków
   EN: Innocent Flutters
   PL: Niewinny trzepot
205. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 1
207. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Umiejętność wroga [803003] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803003].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Umiejętność wroga [803004] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality.json :: dataList[id=803004].levelList[level=1].name
   limit: do 40 znaków
   EN: Broken Wings
   PL: Złamane skrzydła
214. [Umiejętność wroga [803004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [803004] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803004].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Umiejętność wroga [803004] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność wroga [803004] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność wroga [803005] (ulepszenie 1) — nazwa] 부러진 날개
   źródło: Skills_Abnormality.json :: dataList[id=803005].levelList[level=1].name
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [803005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [803005] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803005].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [803005] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [803005] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803005].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [803006] (ulepszenie 1) — nazwa] 격노한 날개짓
   źródło: Skills_Abnormality.json :: dataList[id=803006].levelList[level=1].name
   limit: do 40 znaków
   EN: Enraged Flutters
   PL: Wściekły trzepot
224. [Umiejętność wroga [803007] (ulepszenie 1) — nazwa] 고결한 정화
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].name
   limit: do 40 znaków
   EN: Noble Purification
   PL: Szlachetne Oczyszczenie
225. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność wroga [803007] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803007].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność wroga [803008] (ulepszenie 1) — nazwa] 영예로운 쥐어짐
   źródło: Skills_Abnormality.json :: dataList[id=803008].levelList[level=1].name
   limit: do 40 znaków
   EN: Honorable Grip
   PL: Zaszczytny ucisk
232. [Umiejętność wroga [803008] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 30%미만이면 피해량 +100%
   źródło: Skills_Abnormality.json :: dataList[id=803008].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] If target’s HP is below 30%, +100% Damage
   PL: [WhenUse] Jeśli HP celu jest poniżej 30%: obrażenia +100%
233. [Umiejętność wroga [803008] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 대상의 체력이 30% 미만이면 즉시 처치하고, 체력을 30 회복\n다음 턴에 공격 위력 증가를 2 얻음
   źródło: Skills_Abnormality.json :: dataList[id=803008].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] If target’s HP is below 30%, kill them and heal 30 HP\nGain 2 Attack Power Up next turn
   PL: [OnSucceedAttackHead] Jeśli HP celu jest poniżej 30%, zabija go i odzyskuje 30 pkt HP\nZyskuje na następną turę: Wzrost Mocy Ataku 2
234. [Umiejętność wroga [803009] (ulepszenie 1) — nazwa] 참회하라!!
   źródło: Skills_Abnormality.json :: dataList[id=803009].levelList[level=1].name
   limit: do 40 znaków
   EN: Repent!!
   PL: Pokutuj!!
235. [Umiejętność wroga [803009] (ulepszenie 1) — opis] [WhenUse] 대상의 체력이 30%미만이면 피해량 +100%
   źródło: Skills_Abnormality.json :: dataList[id=803009].levelList[level=1].desc
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [803009] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803009].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Fragile next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność 5
237. [Umiejętność wroga [803009] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 출혈 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803009].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [803010] (ulepszenie 1) — nazwa] 온전한 살덩이
   źródło: Skills_Abnormality.json :: dataList[id=803010].levelList[level=1].name
   limit: do 40 znaków
   EN: Peerless Flesh
   PL: Nienaruszone ciało
239. [Umiejętność wroga [803101] (ulepszenie 1) — nazwa] 손뼉치기
   źródło: Skills_Abnormality.json :: dataList[id=803101].levelList[level=1].name
   limit: do 40 znaków
   EN: Clap
   PL: Klaśnięcie
240. [Umiejętność wroga [803101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 1
241. [Umiejętność wroga [803102] (ulepszenie 1) — nazwa] 강한 손뼉치기
   źródło: Skills_Abnormality.json :: dataList[id=803102].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful Clap
   PL: Potężne klaśnięcie
242. [Umiejętność wroga [803102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 공격 위력 감소 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spadek Mocy Ataku 3
243. [Umiejętność wroga [803103] (ulepszenie 1) — nazwa] 꼬리치기
   źródło: Skills_Abnormality.json :: dataList[id=803103].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Whip
   PL: Smagnięcie ogonem
244. [Umiejętność wroga [803103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność wroga [803103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Fragile next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność 3
246. [Umiejętność wroga [803104] (ulepszenie 1) — nazwa] 주머니 압박
   źródło: Skills_Abnormality.json :: dataList[id=803104].levelList[level=1].name
   limit: do 40 znaków
   EN: Pressing Sac
   PL: Ucisk worka
247. [Umiejętność wroga [803104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę Spętanie 3
248. [Umiejętność wroga [803105] (ulepszenie 1) — nazwa] 혈사포
   źródło: Skills_Abnormality.json :: dataList[id=803105].levelList[level=1].name
   limit: do 40 znaków
   EN: Blood Cannon
   PL: Krwawe działo
249. [Umiejętność wroga [803105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 5
250. [Umiejętność wroga [803105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 출혈 20 부여
   źródło: Skills_Abnormality.json :: dataList[id=803105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 20 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 20
251. [Umiejętność wroga [803106] (ulepszenie 1) — nazwa] 종혈
   źródło: Skills_Abnormality.json :: dataList[id=803106].levelList[level=1].name
   limit: do 40 znaków
   EN: Clotting
   PL: Krzepnięcie
252. [Umiejętność wroga [803106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 30 부여
   źródło: Skills_Abnormality.json :: dataList[id=803106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 30 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 30
253. [Umiejętność wroga [803201] (ulepszenie 1) — nazwa] 할퀴기
   źródło: Skills_Abnormality.json :: dataList[id=803201].levelList[level=1].name
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [803201] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 2 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bleed next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 2.
255. [Umiejętność wroga [803202] (ulepszenie 1) — nazwa] 등압
   źródło: Skills_Abnormality.json :: dataList[id=803202].levelList[level=1].name
   limit: do 40 znaków
   EN: Constant Voltage
   PL: Stałe napięcie
256. [Umiejętność wroga [803202] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 1.
257. [Umiejętność wroga [803203] (ulepszenie 1) — nazwa] 등압추격
   źródło: Skills_Abnormality.json :: dataList[id=803203].levelList[level=1].name
   limit: do 40 znaków
   EN: Electromotive Pursuit
   PL: Pościg pod napięciem
258. [Umiejętność wroga [803203] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność wroga [803203] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 4 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 4.
260. [Umiejętność wroga [803204] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality.json :: dataList[id=803204].levelList[level=1].name
   limit: do 40 znaków
   EN: Howl
   PL: Howling
261. [Umiejętność wroga [803204] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803204].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2.
262. [Umiejętność wroga [803204] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 수비 위력 감소 4 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803204].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 4 Defense Power Down
   PL: [OnSucceedAttackHead] Nakłada: Spadek Mocy Obrony 4.
263. [Umiejętność wroga [803205] (ulepszenie 1) — nazwa] 전격 하울링
   źródło: Skills_Abnormality.json :: dataList[id=803205].levelList[level=1].name
   limit: do 40 znaków
   EN: Electrified Howl
   PL: Elektryczny Howling
264. [Umiejętność wroga [803205] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 3 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 3.
265. [Umiejętność wroga [803206] (ulepszenie 1) — nazwa] 피뢰
   źródło: Skills_Abnormality.json :: dataList[id=803206].levelList[level=1].name
   limit: do 40 znaków
   EN: Lightning Rod
   PL: Piorunochron
266. [Umiejętność wroga [803206] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2.
267. [Umiejętność wroga [803206] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 파열 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 5.
268. [Umiejętność wroga [803207] (ulepszenie 1) — nazwa] 적뢰
   źródło: Skills_Abnormality.json :: dataList[id=803207].levelList[level=1].name
   limit: do 40 znaków
   EN: Red Bolts
   PL: Czerwone pioruny
269. [Umiejętność wroga [803207] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 10 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 10.
270. [Umiejętność wroga [803208] (ulepszenie 1) — nazwa] 하울링
   źródło: Skills_Abnormality.json :: dataList[id=803208].levelList[level=1].name
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność wroga [803208] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
272. [Umiejętność wroga [803208] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 수비 위력 감소 4 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803208].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność wroga [803301] (ulepszenie 1) — nazwa] 휘감는 팔
   źródło: Skills_Abnormality.json :: dataList[id=803301].levelList[level=1].name
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność wroga [803301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 206 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [803302] (ulepszenie 1) — nazwa] 휘두르기
   źródło: Skills_Abnormality.json :: dataList[id=803302].levelList[level=1].name
   limit: do 40 znaków
   EN: Swipe
   PL: Zamach
276. [Umiejętność wroga [803302] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=803302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Attack Power Up next turn
   PL: [WhenUse] Zyskuje na następną turę: Wzrost Mocy Ataku 1
277. [Umiejętność wroga [803302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 3, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed and 1 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Krwawienie 3, Paraliż 1
278. [Umiejętność wroga [803302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 출혈 3, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [803303] (ulepszenie 1) — nazwa] 후려치기
   źródło: Skills_Abnormality.json :: dataList[id=803303].levelList[level=1].name
   limit: do 40 znaków
   EN: Thwack
   PL: Grzmotnięcie
280. [Umiejętność wroga [803303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 3.
281. [Umiejętność wroga [803304] (ulepszenie 1) — nazwa] 가드
   źródło: Skills_Abnormality.json :: dataList[id=803304].levelList[level=1].name
   limit: do 40 znaków
   EN: Guard
   PL: Garda
282. [Umiejętność wroga [803305] (ulepszenie 1) — nazwa] 독액 뿜기
   źródło: Skills_Abnormality.json :: dataList[id=803305].levelList[level=1].name
   limit: do 40 znaków
   EN: Poison Spray
   PL: Plucie jadem
283. [Umiejętność wroga [803305] (ulepszenie 1) — opis] [WhenUse]체력 6 소모. 다음 턴에 출혈 5를 얻음
   źródło: Skills_Abnormality.json :: dataList[id=803305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 6 HP; Gain 5 Bleed next turn
   PL: [WhenUse]Zużywa 6 pkt HP. Zyskuje na następną turę: Krwawienie 5
284. [Umiejętność wroga [803305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 독 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność wroga [803305] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 독 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 169 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność wroga [803401] (ulepszenie 1) — nazwa] 꼬고고곡
   źródło: Skills_Abnormality.json :: dataList[id=803401].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkbawbawbawk
   PL: Kokokokok
287. [Umiejętność wroga [803401] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803401].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the least SP
   PL: Atakuje najpierw cel z najniższą Poczytalnością
288. [Umiejętność wroga [803401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 정신력 5 피해
   źródło: Skills_Abnormality.json :: dataList[id=803401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL: [OnSucceedAttack] Zadaje celowi 5 pkt obrażeń Poczytalności
289. [Umiejętność wroga [803402] (ulepszenie 1) — nazwa] 꼬고곡
   źródło: Skills_Abnormality.json :: dataList[id=803402].levelList[level=1].name
   limit: do 40 znaków
   EN: Babawbawk
   PL: Kokok
290. [Umiejętność wroga [803402] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803402].levelList[level=1].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [803402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality.json :: dataList[id=803402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 7 HP
   PL: [OnSucceedAttack] Odzyskuje 7 pkt HP
292. [Umiejętność wroga [803402] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Sinking
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie 3
293. [Umiejętność wroga [803403] (ulepszenie 1) — nazwa] 끄그극
   źródło: Skills_Abnormality.json :: dataList[id=803403].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh
   PL: Kghhk
294. [Umiejętność wroga [803403] (ulepszenie 1) — opis] 이번 턴동안 피해를 당하지 않았다면, 다음 턴에 모든 아군에게 공격 위력 증가 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803403].levelList[level=1].desc
   limit: do 120 znaków
   EN: If user doesn’t take damage this turn, apply 2 Attack Power Up to all allies next turn
   PL: Bez obrażeń otrzymanych w tej turze nakłada na następną turę na wszystkich sojuszników: Wzrost Mocy Ataku 2
295. [Umiejętność wroga [803501] (ulepszenie 1) — nazwa] 꼬오곡
   źródło: Skills_Abnormality.json :: dataList[id=803501].levelList[level=1].name
   limit: do 40 znaków
   EN: Baaawkbawk
   PL: Koookok
296. [Umiejętność wroga [803501] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803501].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the least HP
   PL: Atakuje najpierw cel z najniższym HP
297. [Umiejętność wroga [803501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=803501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Fragile
   PL: [OnSucceedAttack] Nakłada: Podatność 1
298. [Umiejętność wroga [803502] (ulepszenie 1) — nazwa] 꼬고꼭
   źródło: Skills_Abnormality.json :: dataList[id=803502].levelList[level=1].name
   limit: do 40 znaków
   EN: Bawkbabawk
   PL: Kokokok
299. [Umiejętność wroga [803502] (ulepszenie 1) — opis] 체력이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803502].levelList[level=1].desc
   (powtórzenie elementu 296 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność wroga [803502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality.json :: dataList[id=803502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność wroga [803502] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 출혈 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 5
302. [Umiejętność wroga [803503] (ulepszenie 1) — nazwa] 끄극
   źródło: Skills_Abnormality.json :: dataList[id=803503].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgh
   PL: Kghk
303. [Umiejętność wroga [803503] (ulepszenie 1) — opis] [OnSucceedEvade] 대상의 정신력 -15
   źródło: Skills_Abnormality.json :: dataList[id=803503].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Target loses 15 SP
   PL: [OnSucceedEvade] Poczytalność celu -15
304. [Umiejętność wroga [803601] (ulepszenie 1) — nazwa] 끄끄끅!
   źródło: Skills_Abnormality.json :: dataList[id=803601].levelList[level=1].name
   limit: do 40 znaków
   EN: Khghgh!
   PL: Kghhk!
305. [Umiejętność wroga [803601] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +3
   źródło: Skills_Abnormality.json :: dataList[id=803601].levelList[level=1].desc
   limit: do 120 znaków
   EN: If user took no damage last turn, Coin Power +3
   PL: Bez obrażeń otrzymanych w poprzedniej turze: moc monety +3
306. [Umiejętność wroga [803601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 신속 3 얻음
   źródło: Skills_Abnormality.json :: dataList[id=803601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 3 Haste next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Przyspieszenie 3
307. [Umiejętność wroga [803602] (ulepszenie 1) — nazwa] 끄끄옥!
   źródło: Skills_Abnormality.json :: dataList[id=803602].levelList[level=1].name
   limit: do 40 znaków
   EN: Kawkbaawk!
   PL: Kghok!
308. [Umiejętność wroga [803602] (ulepszenie 1) — opis] 이전 턴에 피해를 받지 않은 경우 코인 위력 +3
   źródło: Skills_Abnormality.json :: dataList[id=803602].levelList[level=1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [803602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality.json :: dataList[id=803602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Umiejętność wroga [803602] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 마비 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Paraliż 2
311. [Umiejętność wroga [803603] (ulepszenie 1) — nazwa] 끄극!
   źródło: Skills_Abnormality.json :: dataList[id=803603].levelList[level=1].name
   limit: do 40 znaków
   EN: Krgh!
   PL: Kghk!
312. [Umiejętność wroga [803701] (ulepszenie 1) — nazwa] 끄극
   źródło: Skills_Abnormality.json :: dataList[id=803701].levelList[level=1].name
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Umiejętność wroga [803701] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803701].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the most HP
   PL: Atakuje najpierw cel z najwyższym HP
314. [Umiejętność wroga [803701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 마비 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=803701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 2
315. [Umiejętność wroga [803702] (ulepszenie 1) — nazwa] 끄꾸우곡
   źródło: Skills_Abnormality.json :: dataList[id=803702].levelList[level=1].name
   limit: do 40 znaków
   EN: Khgaawahk
   PL: Kghuuok
316. [Umiejętność wroga [803702] (ulepszenie 1) — opis] 체력이 가장 높은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803702].levelList[level=1].desc
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność wroga [803702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 체력 7 회복
   źródło: Skills_Abnormality.json :: dataList[id=803702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Umiejętność wroga [803702] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 3
319. [Umiejętność wroga [803703] (ulepszenie 1) — nazwa] 끅!
   źródło: Skills_Abnormality.json :: dataList[id=803703].levelList[level=1].name
   limit: do 40 znaków
   EN: Khk!
   PL: Khk!
320. [Umiejętność wroga [803801] (ulepszenie 1) — nazwa] 끄!
   źródło: Skills_Abnormality.json :: dataList[id=803801].levelList[level=1].name
   limit: do 40 znaków
   EN: Kgh!
   PL: Kgh!
321. [Umiejętność wroga [803801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 출혈 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Bleed
   PL: [OnSucceedAttackHead] Nakłada: Krwawienie 3
322. [Umiejętność wroga [803801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 3
323. [Umiejętność wroga [803802] (ulepszenie 1) — nazwa] 끄극!
   źródło: Skills_Abnormality.json :: dataList[id=803802].levelList[level=1].name
   (powtórzenie elementu 311 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność wroga [803802] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=803802].levelList[level=1].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Umiejętność wroga [803802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 292 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Umiejętność wroga [803803] (ulepszenie 1) — nazwa] 끄극...
   źródło: Skills_Abnormality.json :: dataList[id=803803].levelList[level=1].name
   limit: do 40 znaków
   EN: Krgh…
   PL: Kghk…
327. [Umiejętność wroga [803901] (ulepszenie 1) — nazwa] 끄!
   źródło: Skills_Abnormality.json :: dataList[id=803901].levelList[level=1].name
   (powtórzenie elementu 320 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność wroga [803901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3
329. [Umiejętność wroga [803901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 3 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Drżenie 3
330. [Umiejętność wroga [803902] (ulepszenie 1) — nazwa] 끅
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].name
   limit: do 40 znaków
   EN: Khk
   PL: Khk
331. [Umiejętność wroga [803902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność wroga [803902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [803902] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 마비 1, 진동 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Paralyze and 5 Tremor
   PL: [OnSucceedAttackHead] Nakłada: Paraliż 1, Drżenie 5
334. [Umiejętność wroga [803902] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
335. [Umiejętność wroga [803903] (ulepszenie 1) — nazwa] 끄그극!
   źródło: Skills_Abnormality.json :: dataList[id=803903].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh!
   PL: Kghhk!
336. [Umiejętność wroga [803903] (ulepszenie 1) — opis] 정신력이 가장 낮은 대상 우선 공격\n적중 시 생닭 생산
   źródło: Skills_Abnormality.json :: dataList[id=803903].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: Targets the unit with the least SP\n[OnSucceedAttack] Spawn a Raw Chicken
   PL: Atakuje najpierw cel z najniższą Poczytalnością\nPrzy trafieniu tworzy surowego kurczaka
337. [Umiejętność wroga [803903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 5
338. [Umiejętność wroga [803904] (ulepszenie 1) — nazwa] 끄그그그극
   źródło: Skills_Abnormality.json :: dataList[id=803904].levelList[level=1].name
   limit: do 40 znaków
   EN: Khghghghgk
   PL: Kghhhhk
339. [Umiejętność wroga [803904] (ulepszenie 1) — opis] [WinDuel] 최종 위력 + 1
   źródło: Skills_Abnormality.json :: dataList[id=803904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Final Power +1
   PL: [WinDuel] Moc końcowa + 1
340. [Umiejętność wroga [803904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Umiejętność wroga [803904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality.json :: dataList[id=803904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [803905] (ulepszenie 1) — nazwa] 끄그극...
   źródło: Skills_Abnormality.json :: dataList[id=803905].levelList[level=1].name
   limit: do 40 znaków
   EN: Keghgh…
   PL: Kghhk…
343. [Umiejętność wroga [804101] (ulepszenie 1) — nazwa] 들이받기
   źródło: Skills_Abnormality.json :: dataList[id=804101].levelList[level=1].name
   limit: do 40 znaków
   EN: Ram
   PL: Taranowanie
344. [Umiejętność wroga [804101] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 3
345. [Umiejętność wroga [804101] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Umiejętność wroga [804102] (ulepszenie 1) — nazwa] 찍어누르기
   źródło: Skills_Abnormality.json :: dataList[id=804102].levelList[level=1].name
   limit: do 40 znaków
   EN: Pin Down
   PL: Przyszpilenie
347. [Umiejętność wroga [804102] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Burn Count
   PL: [OnSucceedAttack] Nakłada: Oparzenie (licznik +3)
348. [Umiejętność wroga [804103] (ulepszenie 1) — nazwa] 돌진
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].name
   limit: do 40 znaków
   EN: Charge In
   PL: Szarża
349. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] Nakłada: Oparzenie 2
350. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] Obrażenia przełamania równe 20% zadanych obrażeń
351. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Umiejętność wroga [804103] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Umiejętność wroga [804104] (ulepszenie 1) — nazwa] 넘쳐흐르는 슬픔
   źródło: Skills_Abnormality.json :: dataList[id=804104].levelList[level=1].name
   limit: do 40 znaków
   EN: Overflowing Sorrow
   PL: Przelewający się smutek
356. [Umiejętność wroga [804104] (ulepszenie 1) — opis] [DefeatDuel] 해소되지 않은 슬픔 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804104].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 1 Unresolved Sorrow
   PL: [DefeatDuel] Zyskuje: Niewygasły Smutek 1
357. [Umiejętność wroga [804104] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 15 감소
   źródło: Skills_Abnormality.json :: dataList[id=804104].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 15 SP
   PL: [OnSucceedAttack] Poczytalność celu -15
358. [Umiejętność wroga [804104] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 대상의 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804104].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Zadaje celowi obrażenia przełamania równe 50% zadanych obrażeń
359. [Umiejętność wroga [804105] (ulepszenie 1) — nazwa] 뜨거운 울음소리
   źródło: Skills_Abnormality.json :: dataList[id=804105].levelList[level=1].name
   limit: do 40 znaków
   EN: Heated Cries
   PL: Gorący płacz
360. [Umiejętność wroga [804105] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 신속, 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804105].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] Gain 1 Haste and 1 Attack Power Up next turn
   PL: [WinDuel] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Ataku 1
361. [Umiejętność wroga [804105] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Wavering Emotions
   PL: [OnSucceedAttack] Nakłada: Wzburzone Emocje 1
362. [Umiejętność wroga [804105] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
363. [Umiejętność wroga [804106] (ulepszenie 1) — nazwa] 뜨거운 비명소리
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].name
   limit: do 40 znaków
   EN: Heated Screams
   PL: Gorący krzyk
364. [Umiejętność wroga [804106] (ulepszenie 1) — opis] [WinDuel] 다음 턴에 신속, 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].desc
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Umiejętność wroga [804106] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Umiejętność wroga [804106] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 2
367. [Umiejętność wroga [804106] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 울렁이는 감정 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Umiejętność wroga [804106] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804106].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 366 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność wroga [804201] (ulepszenie 1) — nazwa] 섬광 섬광
   źródło: Skills_Abnormality.json :: dataList[id=804201].levelList[level=1].name
   limit: do 40 znaków
   EN: Flash; Flash;
   PL: Błysk; błysk;
370. [Umiejętność wroga [804202] (ulepszenie 1) — nazwa] 스캔합니다
   źródło: Skills_Abnormality.json :: dataList[id=804202].levelList[level=1].name
   limit: do 40 znaków
   EN: Scanning . . .
   PL: Skanowanie…
371. [Umiejętność wroga [804203] (ulepszenie 1) — nazwa] 근접 촬영 시작
   źródło: Skills_Abnormality.json :: dataList[id=804203].levelList[level=1].name
   limit: do 40 znaków
   EN: Proximity Shooting
   PL: Rozpoczęcie zdjęć z bliska
372. [Umiejętność wroga [804501] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality.json :: dataList[id=804501].levelList[level=1].name
   limit: do 40 znaków
   EN: Bite
   PL: Rozszarpanie zębami
373. [Umiejętność wroga [804501] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality.json :: dataList[id=804501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Gain 2 Self-charge\n[DefeatDuel] Lose 1 Self-charge
   PL: [WhenUse] Zyskuje: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 1
374. [Umiejętność wroga [804501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여, 출혈 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed and +2 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3 (licznik +2)
375. [Umiejętność wroga [804502] (ulepszenie 1) — nazwa] 꼬리찌르기
   źródło: Skills_Abnormality.json :: dataList[id=804502].levelList[level=1].name
   limit: do 40 znaków
   EN: Tail Poke
   PL: Dźgnięcie ogonem
376. [Umiejętność wroga [804502] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality.json :: dataList[id=804502].levelList[level=1].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność wroga [804502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여, 출혈 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [804502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność wroga [804503] (ulepszenie 1) — nazwa] 감아 조이기
   źródło: Skills_Abnormality.json :: dataList[id=804503].levelList[level=1].name
   limit: do 40 znaków
   EN: Wrapping Coil
   PL: Oplecenie i ściśnięcie
380. [Umiejętność wroga [804503] (ulepszenie 1) — opis] [WhenUse] 자가 충전 2 얻음\n[DefeatDuel] 자가 충전 1 소모
   źródło: Skills_Abnormality.json :: dataList[id=804503].levelList[level=1].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Umiejętność wroga [804503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile
   PL: [OnSucceedAttack] Nakłada: Podatność 2
382. [Umiejętność wroga [804503] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 2
383. [Umiejętność wroga [804504] (ulepszenie 1) — nazwa] 전류 주입
   źródło: Skills_Abnormality.json :: dataList[id=804504].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Load
   PL: Ładunek elektryczny
384. [Umiejętność wroga [804504] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +10%
   źródło: Skills_Abnormality.json :: dataList[id=804504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Self-charge\nDeal +10% damage to targets with Paralyze
   PL: [WhenUse] Zyskuje: Samoładowanie 1\nJeśli cel ma Paraliż: obrażenia +10%
385. [Umiejętność wroga [804504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność wroga [804505] (ulepszenie 1) — nazwa] 전기 방류
   źródło: Skills_Abnormality.json :: dataList[id=804505].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie prądu
387. [Umiejętność wroga [804505] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +10%
   źródło: Skills_Abnormality.json :: dataList[id=804505].levelList[level=1].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Umiejętność wroga [804505] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Umiejętność wroga [804506] (ulepszenie 1) — nazwa] 전기 방출
   źródło: Skills_Abnormality.json :: dataList[id=804506].levelList[level=1].name
   limit: do 40 znaków
   EN: Electric Discharge
   PL: Wyładowanie elektryczne
390. [Umiejętność wroga [804506] (ulepszenie 1) — opis] [WhenUse] 자가 충전 1 얻음\n대상에게 마비가 있다면 피해량 +20%
   źródło: Skills_Abnormality.json :: dataList[id=804506].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Self-charge\nDeal +20% damage to targets with Paralyze
   PL: [WhenUse] Zyskuje: Samoładowanie 1\nJeśli cel ma Paraliż: obrażenia +20%
391. [Umiejętność wroga [804506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Umiejętność wroga [804506] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804506].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Paralyze
   PL: [OnSucceedAttack] Nakłada: Paraliż 5
393. [Umiejętność wroga [804507] (ulepszenie 1) — nazwa] 초고압 전기 방출
   źródło: Skills_Abnormality.json :: dataList[id=804507].levelList[level=1].name
   limit: do 50 znaków
   EN: High-voltage Electric Discharge
   PL: Wysokonapięciowe wyładowanie
394. [Umiejętność wroga [804507] (ulepszenie 1) — opis] 가지고 있는 자가 충전 전부 소모
   źródło: Skills_Abnormality.json :: dataList[id=804507].levelList[level=1].desc
   limit: do 120 znaków
   EN: Spend all Self-charge
   PL: Zużywa całe posiadane Samoładowanie
395. [Umiejętność wroga [804507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Umiejętność wroga [804507] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상이 축전 상태일 때, 최종 피해량의 40%만큼 고정 피해
   źródło: Skills_Abnormality.json :: dataList[id=804507].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Capacitor, deal 40% of damage dealt as fixed damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt Kumulacja Prądu: stałe obrażenia równe 40% końcowych obrażeń
397. [Umiejętność wroga [804507] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 마비 3, 축전 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804507].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Paralyze and 1 Capacitor
   PL: [OnSucceedAttack] Nakłada: Paraliż 3, Kumulacja Prądu 1
398. [Umiejętność wroga [804508] (ulepszenie 1) — nazwa] 똬리틀기
   źródło: Skills_Abnormality.json :: dataList[id=804508].levelList[level=1].name
   limit: do 40 znaków
   EN: Coil Up
   PL: Zwinięcie się w kłębek
399. [Umiejętność wroga [804508] (ulepszenie 1) — opis] 이 스킬이 슬롯에 있을 때 머리 부위 현재 체력만큼 보호막 얻음.
   źródło: Skills_Abnormality.json :: dataList[id=804508].levelList[level=1].desc
   limit: do 120 znaków
   EN: If this skill is on a slot, gain shield by the head's current HP
   PL: Gdy ta umiejętność jest w slocie, zyskuje Tarczę równą obecnemu HP części Głowa.
400. [Umiejętność wroga [804509] (ulepszenie 1) — nazwa] 꿈틀거리는 머리
   źródło: Skills_Abnormality.json :: dataList[id=804509].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Head
   PL: Wijąca się głowa
401. [Umiejętność wroga [804509] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 2 소모\n[DefeatDuel] 자가 충전 2 소모
   źródło: Skills_Abnormality.json :: dataList[id=804509].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 2 Self-charge\n[DefeatDuel] Lose 2 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 2
402. [Umiejętność wroga [804509] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804509].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Umiejętność wroga [804510] (ulepszenie 1) — nazwa] 꿈틀거리는 꼬리
   źródło: Skills_Abnormality.json :: dataList[id=804510].levelList[level=1].name
   limit: do 40 znaków
   EN: Wriggling Tail
   PL: Wijący się ogon
404. [Umiejętność wroga [804510] (ulepszenie 1) — opis] 체력이 가장 낮은 적 우선 공격\n[WhenUse] 자가 충전 2 소모\n[DefeatDuel] 자가 충전 3 소모
   źródło: Skills_Abnormality.json :: dataList[id=804510].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Targets the enemy with the least HP\n[WhenUse] Spend 2 Self-charge\n[DefeatDuel] Lose 3 Self-charge
   PL: Atakuje najpierw wroga z najniższym HP\n[WhenUse] Zużywa: Samoładowanie 2\n[DefeatDuel] Zużywa: Samoładowanie 3
405. [Umiejętność wroga [804510] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804510].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Umiejętność wroga [804601] (ulepszenie 1) — nazwa] 침울한 신음
   źródło: Skills_Abnormality.json :: dataList[id=804601].levelList[level=1].name
   limit: do 40 znaków
   EN: Gloomy Moan
   PL: Ponury jęk
407. [Umiejętność wroga [804601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 3
408. [Umiejętność wroga [804602] (ulepszenie 1) — nazwa] 몰아치는 침잠
   źródło: Skills_Abnormality.json :: dataList[id=804602].levelList[level=1].name
   limit: do 40 znaków
   EN: Raging Withdrawal
   PL: Nawałnica przygnębienia
409. [Umiejętność wroga [804602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Sinking Count
   PL: [OnSucceedAttack] Nakłada: Zatonięcie (licznik +2)
410. [Umiejętność wroga [804602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 407 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Umiejętność wroga [804603] (ulepszenie 1) — nazwa] 슬픔의 반동
   źródło: Skills_Abnormality.json :: dataList[id=804603].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Recoil
   PL: Odrzut smutku
412. [Umiejętność wroga [804603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3)
413. [Umiejętność wroga [804603] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 2
414. [Umiejętność wroga [804604] (ulepszenie 1) — nazwa] 슬픔의 격류
   źródło: Skills_Abnormality.json :: dataList[id=804604].levelList[level=1].name
   limit: do 40 znaków
   EN: Sorrowful Torrent
   PL: Rwący nurt smutku
415. [Umiejętność wroga [804604] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +2)
416. [Umiejętność wroga [804604] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [Umiejętność wroga [804604] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada: Rozerwanie 2
418. [Umiejętność wroga [804605] (ulepszenie 1) — nazwa] 무언가를 찾는 울음소리
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].name
   limit: do 40 znaków
   EN: Cries Seeking Something
   PL: Płacz, który czegoś szuka
419. [Umiejętność wroga [804605] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 낡은 우산 소환
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Spawn an Old Umbrella next turn
   PL: [WhenUse] W następnej turze przywołuje: Stary Parasol
420. [Umiejętność wroga [804605] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 337 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność wroga [804605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 낡은 우산 수만큼 가하는 피해량 +15%
   źródło: Skills_Abnormality.json :: dataList[id=804605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Deal +15% damage for each Old Umbrella
   PL: [OnSucceedAttackHead] Zadawane obrażenia +15% za każdy Stary Parasol
422. [Umiejętność wroga [804606] (ulepszenie 1) — nazwa] 기다림
   źródło: Skills_Abnormality.json :: dataList[id=804606].levelList[level=1].name
   limit: do 40 znaków
   EN: Waiting
   PL: Czekanie
423. [Umiejętność wroga [804606] (ulepszenie 1) — opis] [StartBattle] 모든 적 정신력 -20
   źródło: Skills_Abnormality.json :: dataList[id=804606].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] All enemies lose 20 SP
   PL: [StartBattle] Poczytalność wszystkich wrogów -20
424. [Umiejętność wroga [804701] (ulepszenie 1) — nazwa] 얽혀가는 부적
   źródło: Skills_Abnormality.json :: dataList[id=804701].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Talisman
   PL: Oplatający talizman
425. [Umiejętność wroga [804701] (ulepszenie 1) — opis] [WhenUse] 대상에게 얽혀온 저주 부적 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804701].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 2 Entangled Curse Talisman
   PL: [WhenUse] Nakłada: Wplątany Talizman Klątwy 2
426. [Umiejętność wroga [804701] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Rozerwanie 2. Licznik +2
427. [Umiejętność wroga [804702] (ulepszenie 1) — nazwa] 쌓여가는 저주
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].name
   limit: do 40 znaków
   EN: Cumulating Curse
   PL: Narastająca klątwa
428. [Umiejętność wroga [804702] (ulepszenie 1) — opis] [WhenUse] 대상에게 얽혀온 저주 부적 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 1 Entangled Curse Talisman
   PL: [WhenUse] Nakłada: Wplątany Talizman Klątwy 1
429. [Umiejętność wroga [804702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 얽혀온 저주 부적 만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Entangled Curse Talisman by target's Entangled Curse Talisman
   PL: [OnSucceedAttack] Nakłada Wplątany Talizman Klątwy w liczbie, jaką cel już ma
430. [Umiejętność wroga [804702] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 5
431. [Umiejętność wroga [804702] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 파열 2 부여. 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Rozerwanie 2 oraz licznik Rozerwania +2
432. [Umiejętność wroga [804703] (ulepszenie 1) — nazwa] 누구도 울지 않도록
   źródło: Skills_Abnormality.json :: dataList[id=804703].levelList[level=1].name
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
433. [Umiejętność wroga [804703] (ulepszenie 1) — opis] [EndBattle] 다시 붙여진 저주 부적 전부 소멸
   źródło: Skills_Abnormality.json :: dataList[id=804703].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndBattle]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [EndBattle] Remove all Reattached Curse Talisman
   PL: [EndBattle] Usuwa cały efekt Ponownie Przyklejony Talizman Klątwy
434. [Umiejętność wroga [804703] (ulepszenie 1) — moneta 5, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 마비 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804703].levelList[level=1].coinlist[#4].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Paralyze next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Paraliż 5
435. [Umiejętność wroga [804703] (ulepszenie 1) — moneta 5, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 속박 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804703].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 5 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 5
436. [Umiejętność wroga [804704] (ulepszenie 1) — nazwa] 이전하는 부적
   źródło: Skills_Abnormality.json :: dataList[id=804704].levelList[level=1].name
   limit: do 40 znaków
   EN: Transferring Talisman
   PL: Przenoszący się talizman
437. [Umiejętność wroga [804704] (ulepszenie 1) — opis] [WhenUse] 대상의 얽혀온 저주 부적 을 전부 소멸. 소멸시킨만큼 다시 붙여진 저주 부적 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804704].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Remove all Entangled Curse Talisman from target; Gain the same amount of Reattached Curse Talisman
   PL: [WhenUse] Usuwa celowi cały Wplątany Talizman Klątwy. Zyskuje tyle samo: Ponownie Przyklejony Talizman Klątwy
438. [Umiejętność wroga [804705] (ulepszenie 1) — nazwa] 복제되는 저주
   źródło: Skills_Abnormality.json :: dataList[id=804705].levelList[level=1].name
   limit: do 40 znaków
   EN: Proliferating Curse
   PL: Mnożąca się klątwa
439. [Umiejętność wroga [804705] (ulepszenie 1) — opis] [WhenUse] 대상이 가지고 있는 얽혀온 저주 부적 만큼 얽혀온 저주 부적 부여
   źródło: Skills_Abnormality.json :: dataList[id=804705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict Entangled Curse Talisman by target's Entangled Curse Talisman
   PL: [WhenUse] Nakłada Wplątany Talizman Klątwy w liczbie, jaką cel już ma
440. [Umiejętność wroga [804801] (ulepszenie 1) — nazwa] 취하고 싶나?
   źródło: Skills_Abnormality.json :: dataList[id=804801].levelList[level=1].name
   limit: do 40 znaków
   EN: Wanna Get Drunk?
   PL: Chcesz się upić?
441. [Umiejętność wroga [804801] (ulepszenie 1) — opis] 합 진행 시 고양 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804801].levelList[level=1].desc
   limit: do 120 znaków
   EN: In a clash, give 1 Morale Boost
   PL: W starciu nakłada: Podniesienie Morale 1
442. [Umiejętność wroga [804801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie 5 (licznik +2)
443. [Umiejętność wroga [804802] (ulepszenie 1) — nazwa] 나눠 마시자!
   źródło: Skills_Abnormality.json :: dataList[id=804802].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Share the Drink!
   PL: Podzielmy się trunkiem!
444. [Umiejętność wroga [804802] (ulepszenie 1) — opis] 합 진행 시 고양 1 부여\n[WhenUse] 체력 5% 회복
   źródło: Skills_Abnormality.json :: dataList[id=804802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: In a clash, give 1 Morale Boost\n[WhenUse] Heal 5% HP
   PL: W starciu nakłada: Podniesienie Morale 1\n[WhenUse] Odzyskuje 5% HP
445. [Umiejętność wroga [804802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność wroga [804803] (ulepszenie 1) — nazwa] 남은건 이것 뿐이네!
   źródło: Skills_Abnormality.json :: dataList[id=804803].levelList[level=1].name
   limit: do 40 znaków
   EN: This is All I Got!
   PL: Tylko tyle mi zostało!
447. [Umiejętność wroga [804803] (ulepszenie 1) — opis] 합 진행 시 고양 2 부여\n진동을 가진 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=804803].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In a Clash, give 2 Morale Boost\nPrioritizes enemies with Tremor
   PL: W starciu nakłada: Podniesienie Morale 2\nAtakuje najpierw cel z efektem Drżenie
448. [Umiejętność wroga [804803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 폭발
   źródło: Skills_Abnormality.json :: dataList[id=804803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Trigger Tremor Burst by target's Tremor Count
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia tyle razy, ile wynosi licznik Drżenia celu
449. [Umiejętność wroga [804804] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality.json :: dataList[id=804804].levelList[level=1].name
   limit: do 40 znaków
   EN: I'll Have This!
   PL: To wypiję ja!
450. [Umiejętność wroga [804804] (ulepszenie 1) — opis] [CantDuel]\n대상 변경 불가.\n고양 을 가진 대상 우선 공격\n대상에게 취기 가 없다면, 합 위력 +5
   źródło: Skills_Abnormality.json :: dataList[id=804804].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nCannot be redirected\nPrioritizes enemies with Morale Boost\nIf target has no Tipsy, Clash Power +5
   PL: [CantDuel]\nNie można zmienić celu.\nAtakuje najpierw cel z efektem Podniesienie Morale\nJeśli cel nie ma Upojenia: siła starcia +5
451. [Umiejętność wroga [804804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 고양을 가지고 있다면, 고양 만큼 피해량 +10%
   źródło: Skills_Abnormality.json :: dataList[id=804804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Morale Boost, deal +10% damage for each Count
   PL: [OnSucceedAttack] Jeśli cel ma Podniesienie Morale: obrażenia +10% za każdy punkt tego efektu
452. [Umiejętność wroga [804804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 취기 를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality.json :: dataList[id=804804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Tipsy, deal 0 damage, and user loses 50 HP
   PL: [OnSucceedAttack] Jeśli cel ma Upojenie, zadawane obrażenia spadają do 0, a własne HP -50
453. [Umiejętność wroga [804804] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 고양 혹은 취기 전부 소모 시킴
   źródło: Skills_Abnormality.json :: dataList[id=804804].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove all Morale Boost or Tipsy
   PL: [OnSucceedAttack] Zużywa w całości Podniesienie Morale lub Upojenie
454. [Umiejętność wroga [804805] (ulepszenie 1) — nazwa] 이건 내가 먹어야지!
   źródło: Skills_Abnormality.json :: dataList[id=804805].levelList[level=1].name
   (powtórzenie elementu 449 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Umiejętność wroga [804805] (ulepszenie 1) — opis] 고양을 가진 대상 우선 공격\n대상에게 취기 가 없다면, 합 위력 +5
   źródło: Skills_Abnormality.json :: dataList[id=804805].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritizes enemies with Morale Boost\nIf target has no Tipsy, Clash Power +5
   PL: Atakuje najpierw cel z efektem Podniesienie Morale\nJeśli cel nie ma Upojenia: siła starcia +5
456. [Umiejętność wroga [804805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 고양 을 가지고 있다면, 고양 만큼 피해량 +100%
   źródło: Skills_Abnormality.json :: dataList[id=804805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Morale Boost, deal +100% damage for each Count
   PL: [OnSucceedAttack] Jeśli cel ma Podniesienie Morale: obrażenia +100% za każdy punkt tego efektu
457. [Umiejętność wroga [804805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 취기 를 가지고 있다면, 주는 피해가 0이 되고 자신의 체력 -50
   źródło: Skills_Abnormality.json :: dataList[id=804805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność wroga [804805] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 고양 혹은 취기 전부 소모 시킴
   źródło: Skills_Abnormality.json :: dataList[id=804805].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Umiejętność wroga [804806] (ulepszenie 1) — nazwa] 이번에는 안돼!
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].name
   limit: do 40 znaków
   EN: Not This Time!
   PL: Tym razem nie!
460. [Umiejętność wroga [804806] (ulepszenie 1) — opis] 요정주 우선 대상 공격
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].desc
   limit: do 120 znaków
   EN: Prioritizes Fairy Wine
   PL: Atakuje najpierw Wróżkowe Wino
461. [Umiejętność wroga [804806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 요정주를 공격했다면, 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 얻음.
   źródło: Skills_Abnormality.json :: dataList[id=804806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this attacks Fairy Wine, heal 10% HP next turn, and gain 2 Attack Power Up, 2 Haste, and 2 Protection
   PL: [OnSucceedAttack] Po ataku na Wróżkowe Wino w następnej turze odzyskuje 10% HP i zyskuje: Wzrost Mocy Ataku 2, Przyspieszenie 2, Ochrona 2.
462. [Umiejętność wroga [804807] (ulepszenie 1) — nazwa] 이 요정주가 좋나?
   źródło: Skills_Abnormality.json :: dataList[id=804807].levelList[level=1].name
   limit: do 40 znaków
   EN: You Like This Brew?
   PL: Smakuje ci ten wróżkowy trunek?
463. [Umiejętność wroga [804807] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 속박 1 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804807].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Gain 1 Bind next turn
   PL: [WhenUse] Zyskuje na następną turę: Spętanie 1
464. [Umiejętność wroga [805101] (ulepszenie 1) — nazwa] 요정주
   źródło: Skills_Abnormality.json :: dataList[id=805101].levelList[level=1].name
   limit: do 40 znaków
   EN: Fairy Wine
   PL: Wróżkowe Wino
465. [Umiejętność wroga [805101] (ulepszenie 1) — opis] [WhenUse] 상대의 고양을 수치만큼 취기로 변환
   źródło: Skills_Abnormality.json :: dataList[id=805101].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Convert opponent's Morale Boost into Tipsy
   PL: [WhenUse] Zamienia Podniesienie Morale przeciwnika w Upojenie o tej samej wartości
466. [Umiejętność wroga [805201] (ulepszenie 1) — nazwa] 흩뿌려지는 슬픔
   źródło: Skills_Abnormality.json :: dataList[id=805201].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Sorrow
   PL: Rozsiewany smutek
467. [Umiejętność wroga [805201] (ulepszenie 1) — opis] [EndSkill] 모든 적의 파열 횟수 2, 침잠 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=805201].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Inflict +2 Rupture Count and +2 Sinking Count to all enemies
   PL: [EndSkill] Liczniki wszystkich wrogów: Rozerwanie +2, Zatonięcie +2
468. [Umiejętność wroga [804301] (ulepszenie 1) — nazwa] 아릿한 기억
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].name
   limit: do 40 znaków
   EN: Stinging Memories
   PL: Piekące wspomnienia
469. [Umiejętność wroga [804301] (ulepszenie 1) — opis] [WinDuel] 정신력 8 회복\n[DefeatDuel] 정신력 5 감소
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [DefeatDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WinDuel] Heal 8 SP\n[DefeatDuel] Lose 5 SP
   PL: [WinDuel] Odzyskuje 8 pkt Poczytalności\n[DefeatDuel] Traci 5 pkt Poczytalności
470. [Umiejętność wroga [804301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 2, 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Sinking and 2 Rupture
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 2, Rozerwanie 2
471. [Umiejętność wroga [804301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 침잠 2, 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Umiejętność wroga [804301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 침잠 2, 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 470 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność wroga [804302] (ulepszenie 1) — nazwa] 가시 돋친 추억
   źródło: Skills_Abnormality.json :: dataList[id=804302].levelList[level=1].name
   limit: do 40 znaków
   EN: Thorny Memories
   PL: Ciernie wspomnień
474. [Umiejętność wroga [804302] (ulepszenie 1) — opis] [WinDuel] 정신력 8 회복\n[DefeatDuel] 정신력 5 감소
   źródło: Skills_Abnormality.json :: dataList[id=804302].levelList[level=1].desc
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Umiejętność wroga [804302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 409 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Umiejętność wroga [804302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Umiejętność wroga [804303] (ulepszenie 1) — nazwa] 자기 방어
   źródło: Skills_Abnormality.json :: dataList[id=804303].levelList[level=1].name
   limit: do 40 znaków
   EN: Self-defense
   PL: Samoobrona
478. [Umiejętność wroga [804303] (ulepszenie 1) — opis] [DefeatDuel] 자신의 정신력 8 감소, 침잠 3을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Lose 8 SP and gain 3 Sinking
   PL: [DefeatDuel] Traci 8 pkt Poczytalności, zyskuje: Zatonięcie 3
479. [Umiejętność wroga [804303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 2, 공격 위력 감소 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind and 2 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2, Spadek Mocy Ataku 2
480. [Umiejętność wroga [804304] (ulepszenie 1) — nazwa] 아려오는 마음
   źródło: Skills_Abnormality.json :: dataList[id=804304].levelList[level=1].name
   limit: do 40 znaków
   EN: Aching Heart
   PL: Bolące serce
481. [Umiejętność wroga [804304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność wroga [804304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가.
   źródło: Skills_Abnormality.json :: dataList[id=804304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Rupture Count.
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +3).
483. [Umiejętność wroga [804304] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 대상의 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 358 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Umiejętność wroga [804305] (ulepszenie 1) — nazwa] 전부 잠겨버려
   źródło: Skills_Abnormality.json :: dataList[id=804305].levelList[level=1].name
   limit: do 40 znaków
   EN: Sink It All
   PL: Niech wszystko zatonie
485. [Umiejętność wroga [804305] (ulepszenie 1) — opis] [WhenUse] 정신력 30 감소, 침잠 5를 얻음. 다음 턴에 침식되는 마음을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 30 SP and gain 5 Sinking; Gain Corroding Heart next turn
   PL: [WhenUse] Traci 30 pkt Poczytalności, zyskuje: Zatonięcie 5. Zyskuje na następną turę: Korodujące Serce
486. [Umiejętność wroga [804305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 15 감소.
   źródło: Skills_Abnormality.json :: dataList[id=804305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 15 SP.
   PL: [OnSucceedAttack] Poczytalność celu -15.
487. [Umiejętność wroga [804305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 침잠 8, 독 8 부여
   źródło: Skills_Abnormality.json :: dataList[id=804305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 8 Sinking and 8 Poison next turn
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 8, Trucizna 8
488. [Umiejętność wroga [804306] (ulepszenie 1) — nazwa] 저리 치워
   źródło: Skills_Abnormality.json :: dataList[id=804306].levelList[level=1].name
   limit: do 40 znaków
   EN: Get It Away
   PL: Zabierz to
489. [Umiejętność wroga [804306] (ulepszenie 1) — opis] [OnDefeatEvade] 정신력 8 감소
   źródło: Skills_Abnormality.json :: dataList[id=804306].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnDefeatEvade]
   znaczenie tagów: [OnDefeatEvade] = [회피 실패시] / [Failed Evade]
   EN: [OnDefeatEvade] Lose 8 SP
   PL: [OnDefeatEvade] Poczytalność -8
490. [Umiejętność wroga [804307] (ulepszenie 1) — nazwa] 건드리지마...!
   źródło: Skills_Abnormality.json :: dataList[id=804307].levelList[level=1].name
   limit: do 40 znaków
   EN: Don't Touch Me...!
   PL: Nie dotykaj…!
491. [Umiejętność wroga [804307] (ulepszenie 1) — opis] [StartBattle] 가시 를 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804307].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain Thorns
   PL: [StartBattle] Zyskuje: Ciernie
492. [Umiejętność wroga [804401] (ulepszenie 1) — nazwa] 흩날리는 향기
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].name
   limit: do 40 znaków
   EN: Scattering Fragrance
   PL: Rozwiany zapach
493. [Umiejętność wroga [804401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność wroga [804401] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Blooming
   PL: [OnSucceedAttack] Nakłada: Rozkwit 1
495. [Umiejętność wroga [804401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność wroga [804401] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Umiejętność wroga [804402] (ulepszenie 1) — nazwa] 아릿한 향기
   źródło: Skills_Abnormality.json :: dataList[id=804402].levelList[level=1].name
   limit: do 40 znaków
   EN: Pungent Fragrance
   PL: Cierpki zapach
498. [Umiejętność wroga [804402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 개화 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Blooming
   PL: [OnSucceedAttack] Nakłada: Rozkwit 2
499. [Umiejętność wroga [804402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 개화 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 498 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Umiejętność wroga [804403] (ulepszenie 1) — nazwa] 피어나는 봉우리
   źródło: Skills_Abnormality.json :: dataList[id=804403].levelList[level=1].name
   limit: do 40 znaków
   EN: Flowering Buds
   PL: Rozkwitające pąki
501. [Umiejętność wroga [804403] (ulepszenie 1) — opis] 다음 턴에 꽃 2개를 생성.\n꽃이 4개 생성되어있는 경우, 대신 가장 단계가 낮은 꽃 중 무작위 1개의 단계를 1 상승
   źródło: Skills_Abnormality.json :: dataList[id=804403].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Spawn 2 flowers next turn\nIf there are 4 flowers present, instead raise the level of a lowest-level flower by 1
   PL: W następnej turze tworzy 2 kwiaty.\nJeśli są już 4 kwiaty, zamiast tego podnosi o 1 stadium losowego kwiatu o najniższym stadium
502. [Umiejętność wroga [804403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Umiejętność wroga [804403] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 개화 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804403].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Blooming
   PL: [OnSucceedAttack] Nakłada: Rozkwit 3
504. [Umiejętność wroga [804404] (ulepszenie 1) — nazwa] 만발하는 꽃처럼...
   źródło: Skills_Abnormality.json :: dataList[id=804404].levelList[level=1].name
   limit: do 50 znaków
   EN: Like Flowers in Full Bloom...
   PL: Jak kwiaty w pełnym rozkwicie…
505. [Umiejętność wroga [804404] (ulepszenie 1) — opis] [WhenUse] 개화 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict 3 Blooming
   PL: [WhenUse] Nakłada: Rozkwit 3
506. [Umiejętność wroga [804404] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność wroga [804404] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność wroga [804405] (ulepszenie 1) — nazwa] 찬란한 봄바람
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].name
   limit: do 40 znaków
   EN: Magnificent Spring Breeze
   PL: Wspaniały wiosenny wiatr
509. [Umiejętność wroga [804405] (ulepszenie 1) — opis] 살아있는 곧 피어날 꽃 1개 당 최종 위력 +5\n\n[EndSkill] 모든 곧 피어날 꽃 제거
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: Gain +5 Final Power for each living Soon-to-bloom Flower\n\n[EndSkill] Remove all Soon-to-bloom Flowers
   PL: Moc końcowa +5 za każdy żywy Kwiat Bliski Rozkwitu\n\n[EndSkill] Usuwa wszystkie Kwiaty Bliskie Rozkwitu
510. [Umiejętność wroga [804405] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 정신력 -15
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target loses 15 SP
   PL: [OnSucceedAttack] Poczytalność celu -15
511. [Umiejętność wroga [804405] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 개화 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność wroga [804406] (ulepszenie 1) — nazwa] 흙을 덮어야 해
   źródło: Skills_Abnormality.json :: dataList[id=804406].levelList[level=1].name
   limit: do 40 znaków
   EN: Must Cover With Dirt
   PL: Trzeba przysypać ziemią
513. [Umiejętność wroga [804406] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 대결 부여
   źródło: Skills_Abnormality.json :: dataList[id=804406].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict Dueling next turn
   PL: [WhenUse] Nakłada na następną turę: Pojedynek
514. [Umiejętność wroga [804407] (ulepszenie 1) — nazwa] 흐드러지는 꽃
   źródło: Skills_Abnormality.json :: dataList[id=804407].levelList[level=1].name
   limit: do 40 znaków
   EN: Flowering Glory
   PL: Bujne kwiecie
515. [Umiejętność wroga [804407] (ulepszenie 1) — opis] [StartBattle] 보호 10을 얻음\n[DefeatDuel] 흩어지는 꽃잎 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804407].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 10 Protection\n[DefeatDuel] Gain 1 Scattering Petals
   PL: [StartBattle] Zyskuje: Ochrona 10\n[DefeatDuel] Zyskuje: Rozsypujące się Płatki 1
516. [Umiejętność wroga [804408] (ulepszenie 1) — nazwa] 허물어지는 꽃
   źródło: Skills_Abnormality.json :: dataList[id=804408].levelList[level=1].name
   limit: do 40 znaków
   EN: Withering Flower
   PL: Opadający kwiat
517. [Umiejętność wroga [804408] (ulepszenie 1) — opis] [StartBattle] 보호 10을 얻음\n[DefeatDuel] 흩어지는 꽃잎 3을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804408].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DefeatDuel]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [StartBattle] Gain 10 Protection\n[DefeatDuel] Gain 3 Scattering Petals
   PL: [StartBattle] Zyskuje: Ochrona 10\n[DefeatDuel] Zyskuje: Rozsypujące się Płatki 3
518. [Umiejętność wroga [804409] (ulepszenie 1) — nazwa] 절정의 향기
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].name
   limit: do 40 znaków
   EN: Culminating Fragrance
   PL: Zapach w apogeum
519. [Umiejętność wroga [804409] (ulepszenie 1) — opis] [CantDuel]\n대상이 만개 상태면 피해량 +100%
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nIf target is Fully Bloomed, deal +100% damage
   PL: [CantDuel]\nJeśli cel jest w stanie Pełnego Rozkwitu: obrażenia +100%
520. [Umiejętność wroga [804409] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 만개 상태면, 대상을 흐트러짐 상태로 만들고 만개 상태를 해제시킴.
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target is Fully Bloomed, stagger them and remove the effect
   PL: [OnSucceedAttack] Jeśli cel jest w stanie Pełnego Rozkwitu, przełamuje go i zdejmuje ten stan.
521. [Umiejętność wroga [804409] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 취약 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność wroga [804409] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 5
523. [Umiejętność wroga [804409] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +5)
524. [Umiejętność wroga [804410] (ulepszenie 1) — nazwa] 알싸한 잔향
   źródło: Skills_Abnormality.json :: dataList[id=804410].levelList[level=1].name
   limit: do 40 znaków
   EN: Piquant Scent
   PL: Cierpka woń
525. [Umiejętność wroga [804410] (ulepszenie 1) — opis] [OnSucceedEvade] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=804410].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedEvade]
   znaczenie tagów: [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [OnSucceedEvade] Inflict 1 Blooming
   PL: [OnSucceedEvade] Nakłada: Rozkwit 1
526. [Umiejętność wroga [804411] (ulepszenie 1) — nazwa] 찰나를 기다리며
   źródło: Skills_Abnormality.json :: dataList[id=804411].levelList[level=1].name
   limit: do 40 znaków
   EN: Awaiting the Moment
   PL: Czekając na tę chwilę
527. [Umiejętność wroga [804411] (ulepszenie 1) — opis] [StartBattle] 보호 5를 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804411].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 5 Protection
   PL: [StartBattle] Zyskuje: Ochrona 5
528. [Umiejętność wroga [805401] (ulepszenie 1) — nazwa] 꽃바람
   źródło: Skills_Abnormality.json :: dataList[id=805401].levelList[level=1].name
   limit: do 40 znaków
   EN: Floral Breeze
   PL: Kwietny wiatr
529. [Umiejętność wroga [805401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [Umiejętność wroga [805402] (ulepszenie 1) — nazwa] 향긋한 꽃바람
   źródło: Skills_Abnormality.json :: dataList[id=805402].levelList[level=1].name
   limit: do 40 znaków
   EN: Fragrant Breeze
   PL: Wonny kwietny wiatr
531. [Umiejętność wroga [805402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Umiejętność wroga [805402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Umiejętność wroga [805403] (ulepszenie 1) — nazwa] 알싸한 꽃바람
   źródło: Skills_Abnormality.json :: dataList[id=805403].levelList[level=1].name
   limit: do 40 znaków
   EN: Pungent Breeze
   PL: Cierpki kwietny wiatr
534. [Umiejętność wroga [805403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność wroga [805403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność wroga [805403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 개화 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 494 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
537. [Umiejętność wroga [805404] (ulepszenie 1) — nazwa] 머금은 향기
   źródło: Skills_Abnormality.json :: dataList[id=805404].levelList[level=1].name
   limit: do 40 znaków
   EN: Borne Scent
   PL: Zatrzymany zapach
538. [Umiejętność wroga [805404] (ulepszenie 1) — opis] [WhenUse] 체력 10 회복
   źródło: Skills_Abnormality.json :: dataList[id=805404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Heal 10 HP
   PL: [WhenUse] Odzyskuje 10 pkt HP
539. [Umiejętność wroga [805405] (ulepszenie 1) — nazwa] 활짝 피어난 꽃
   źródło: Skills_Abnormality.json :: dataList[id=805405].levelList[level=1].name
   limit: do 40 znaków
   EN: Fully Bloomed
   PL: Kwiat w pełnym rozkwicie
540. [Umiejętność wroga [805405] (ulepszenie 1) — opis] [DefeatDuel] 이 유닛이 처치됨
   źródło: Skills_Abnormality.json :: dataList[id=805405].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] This unit is defeated
   PL: [DefeatDuel] Ta jednostka ginie
541. [Umiejętność wroga [805501] (ulepszenie 1) — nazwa] 만개
   źródło: Skills_Abnormality.json :: dataList[id=805501].levelList[level=1].name
   limit: do 40 znaków
   EN: Full Bloom
   PL: Pełen rozkwit
542. [Umiejętność wroga [805501] (ulepszenie 1) — opis] 행동 불가\n턴 종료 시 정신력 -20.\n정신력이 -45가 된 경우 정신력을 최대로 회복하고, 다음 턴에 아찔한 정신 상태가 됨\n2턴 동안 해제되지 않으면, 턴 종료 시 상태 해제
   źródło: Skills_Abnormality.json :: dataList[id=805501].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cannot act\nAt the end of the turn, lose 20 SP\nIf SP reaches -45, fully heal SP, then gain Dazzled Mind next turn\nIf this effect isn't removed for 2 turns, remove it at the end of the turn
   PL: Unieruchomienie\nNa koniec tury Poczytalność -20.\nGdy Poczytalność spadnie do -45, odzyskuje ją w pełni i w następnej turze wpada w stan zawrotu umysłu\nJeśli nie zostanie zdjęty przez 2 tury, stan znika na koniec tury
543. [Umiejętność wroga [804901] (ulepszenie 1) — nazwa] 당신도 텅 비었군요
   źródło: Skills_Abnormality.json :: dataList[id=804901].levelList[level=1].name
   limit: do 40 znaków
   EN: You're Empty As Well
   PL: Ty też jesteś pusty
544. [Umiejętność wroga [804901] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 텅 빈 징표 부여
   źródło: Skills_Abnormality.json :: dataList[id=804901].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Inflict Empty Mark next turn
   PL: [WhenUse] Nakłada na następną turę: Pusty Znak
545. [Umiejętność wroga [804901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=804901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Rupture
   PL: [OnSucceedAttack] Nakłada: Rozerwanie 10
546. [Umiejętność wroga [804902] (ulepszenie 1) — nazwa] 가지치기
   źródło: Skills_Abnormality.json :: dataList[id=804902].levelList[level=1].name
   limit: do 40 znaków
   EN: Prune
   PL: Przycinanie
547. [Umiejętność wroga [804902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność wroga [804902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność wroga [804903] (ulepszenie 1) — nazwa] 가지치기
   źródło: Skills_Abnormality.json :: dataList[id=804903].levelList[level=1].name
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Umiejętność wroga [804903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Umiejętność wroga [804903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=804903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe zadanym obrażeniom
552. [Umiejętność wroga [804904] (ulepszenie 1) — nazwa] 솎아내기
   źródło: Skills_Abnormality.json :: dataList[id=804904].levelList[level=1].name
   limit: do 40 znaków
   EN: Thinning
   PL: Przerzedzanie
553. [Umiejętność wroga [804904] (ulepszenie 1) — opis] 대상에게 텅 빈 징표 가 있으면 피해량 50%\n[DefeatDuel] 다음 턴에 취약 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +50% damage to targets with Empty Mark\n[DefeatDuel] Gain 1 Fragile next turn
   PL: Jeśli cel ma efekt Pusty Znak: obrażenia +50%\n[DefeatDuel] Zyskuje na następną turę: Podatność 1
554. [Umiejętność wroga [804904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 피해량만큼 체력 회복\n대상에게 텅 빈 징표 가 있으면, 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal by damage dealt\nIf target has Empty Mark, gain 1 Attack Power Up next turn
   PL: [OnSucceedAttack] Odzyskuje HP równe zadanym obrażeniom\nJeśli cel ma Pusty Znak, zyskuje na następną turę: Wzrost Mocy Ataku 1
555. [Umiejętność wroga [804904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 피해량만큼 체력 회복\n대상에게 텅 빈 징표 가 있으면, 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 554 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność wroga [804905] (ulepszenie 1) — nazwa] 파괴
   źródło: Skills_Abnormality.json :: dataList[id=804905].levelList[level=1].name
   limit: do 40 znaków
   EN: Destruction
   PL: Zniszczenie
557. [Umiejętność wroga [804905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=804905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 10 Bleed
   PL: [OnSucceedAttack] Nakłada: Krwawienie 10
558. [Umiejętność wroga [804906] (ulepszenie 1) — nazwa] 아직 부족해...
   źródło: Skills_Abnormality.json :: dataList[id=804906].levelList[level=1].name
   limit: do 40 znaków
   EN: Still Not Enough...
   PL: Wciąż za mało…
559. [Umiejętność wroga [804906] (ulepszenie 1) — opis] 무작위 아군 공격
   źródło: Skills_Abnormality.json :: dataList[id=804906].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets a random friendly unit
   PL: Atakuje losowego sojusznika
560. [Umiejętność wroga [804906] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여. 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=804906].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Bleed; Heal by 25% of damage dealt
   PL: [OnSucceedAttack] Nakłada: Krwawienie 3. Odzyskuje HP równe 25% zadanych obrażeń
561. [Umiejętność wroga [804906] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여. 피해량의 25%만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=804906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 560 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Umiejętność wroga [804906] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 무작위 이로운 효과 1개를 흡수하여 다음 턴에 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804906].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Absorb 1 random positive status effect from target and gain it next turn
   PL: [OnSucceedAttack] Pochłania 1 losowy korzystny efekt celu i zyskuje go w następnej turze
563. [Umiejętność wroga [804907] (ulepszenie 1) — nazwa] 채워야 해...
   źródło: Skills_Abnormality.json :: dataList[id=804907].levelList[level=1].name
   limit: do 40 znaków
   EN: Must Fill...
   PL: Trzeba wypełnić…
564. [Umiejętność wroga [804907] (ulepszenie 1) — opis] 무작위 대상 공격
   źródło: Skills_Abnormality.json :: dataList[id=804907].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets a random unit
   PL: Atakuje losowy cel
565. [Umiejętność wroga [804907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 무작위 이로운 효과 1개를 흡수하여 다음 턴에 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 562 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Umiejętność wroga [804907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 5 증가
   źródło: Skills_Abnormality.json :: dataList[id=804907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Apply +5 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +5)
567. [Umiejętność wroga [804908] (ulepszenie 1) — nazwa] 텅 비어버렸어
   źródło: Skills_Abnormality.json :: dataList[id=804908].levelList[level=1].name
   limit: do 40 znaków
   EN: It's All Empty
   PL: Wszystko puste
568. [Umiejętność wroga [804908] (ulepszenie 1) — opis] [DefeatDuel] 파열 10을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804908].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefeatDuel]
   znaczenie tagów: [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DefeatDuel] Gain 10 Rupture
   PL: [DefeatDuel] Zyskuje: Rozerwanie 10
569. [Umiejętność wroga [804909] (ulepszenie 1) — nazwa] 이젠 늦어버렸어
   źródło: Skills_Abnormality.json :: dataList[id=804909].levelList[level=1].name
   limit: do 40 znaków
   EN: It's Too Late Now
   PL: Teraz już za późno
570. [Umiejętność wroga [804909] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Fragile
   PL: [OnSucceedAttack] Nakłada: Podatność 5
571. [Umiejętność wroga [804910] (ulepszenie 1) — nazwa] 전부 타버렸어
   źródło: Skills_Abnormality.json :: dataList[id=804910].levelList[level=1].name
   limit: do 40 znaków
   EN: It's All Burned Up
   PL: Wszystko spłonęło
572. [Umiejętność wroga [804910] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 2, 파열 5, 출혈 5 부여. 피해량의 10%만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=804910].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Fragile, 5 Rupture, and 5 Bleed; Heal by 10% of damage dealt
   PL: [OnSucceedAttack] Nakłada: Podatność 2, Rozerwanie 5, Krwawienie 5. Odzyskuje HP równe 10% zadanych obrażeń
573. [Umiejętność wroga [804911] (ulepszenie 1) — nazwa] 소용 없어요
   źródło: Skills_Abnormality.json :: dataList[id=804911].levelList[level=1].name
   limit: do 40 znaków
   EN: It's No Use
   PL: Na nic się to nie zda
574. [Umiejętność wroga [805001] (ulepszenie 1) — nazwa] 경작
   źródło: Skills_Abnormality.json :: dataList[id=805001].levelList[level=1].name
   limit: do 40 znaków
   EN: Cultivate
   PL: Uprawa
575. [Umiejętność wroga [805001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박1, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bind and 1 Paralyze next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 1, Paraliż 1
576. [Umiejętność wroga [805001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박1, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Umiejętność wroga [805002] (ulepszenie 1) — nazwa] 파종
   źródło: Skills_Abnormality.json :: dataList[id=805002].levelList[level=1].name
   limit: do 40 znaków
   EN: Dissemination
   PL: Siew
578. [Umiejętność wroga [805002] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805002].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Umiejętność wroga [805002] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805002].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Umiejętność wroga [805002] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 씨앗 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805002].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Seeds next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Nasiono 3
581. [Umiejętność wroga [805003] (ulepszenie 1) — nazwa] 촉진
   źródło: Skills_Abnormality.json :: dataList[id=805003].levelList[level=1].name
   limit: do 40 znaków
   EN: Facilitate
   PL: Przyspieszenie
582. [Umiejętność wroga [805003] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 씨앗 1 부여. 대상에게 씨앗이 있으면, 씨앗 1 추가 부여
   źródło: Skills_Abnormality.json :: dataList[id=805003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Seeds; if target already has Seeds, inflict 1 more
   PL: [OnSucceedAttack] Nakłada: Nasiono 1. Jeśli cel ma Nasiono, nakłada dodatkowo: Nasiono 1
583. [Umiejętność wroga [805003] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 씨앗 1 부여. 대상에게 씨앗이 있으면, 씨앗 1 추가 부여
   źródło: Skills_Abnormality.json :: dataList[id=805003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 582 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Umiejętność wroga [805003] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 씨앗 1 부여. 대상에게 씨앗이 있으면, 씨앗 1 추가 부여
   źródło: Skills_Abnormality.json :: dataList[id=805003].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 582 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Umiejętność wroga [805004] (ulepszenie 1) — nazwa] 과잉 생장
   źródło: Skills_Abnormality.json :: dataList[id=805004].levelList[level=1].name
   limit: do 40 znaków
   EN: Overgrowth
   PL: Nadmierny wzrost
586. [Umiejętność wroga [805004] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 씨앗 3, 과잉 회복 부여, 대상의 체력을 15 회복시킴
   źródło: Skills_Abnormality.json :: dataList[id=805004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Seeds and Overheal; Heal target's HP by 15
   PL: [OnSucceedAttack] Nakłada: Nasiono 3, Nadmierne Leczenie; cel odzyskuje 15 pkt HP
587. [Umiejętność wroga [805005] (ulepszenie 1) — nazwa] 수확의 시간
   źródło: Skills_Abnormality.json :: dataList[id=805005].levelList[level=1].name
   limit: do 40 znaków
   EN: Time of Harvest
   PL: Czas żniw
588. [Umiejętność wroga [805005] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 3, 출혈 10 부여\n대상이 양분 흡수 상태인 경우, 체력을 20 회복하고 다음 턴에 공격 위력 증가 2를 얻음
   źródło: Skills_Abnormality.json :: dataList[id=805005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Fragile and 10 Bleed\nIf target has Nutrient Drain, heal 20 HP, and gain 2 Attack Power Up next turn
   PL: [OnSucceedAttack] Nakłada: Podatność 3, Krwawienie 10\nCel Wchłaniający Składniki Odżywcze: odzyskuje 20 pkt HP, następna tura: Wzrost Mocy Ataku 2
589. [Umiejętność wroga [805006] (ulepszenie 1) — nazwa] 양분이 되어주세요
   źródło: Skills_Abnormality.json :: dataList[id=805006].levelList[level=1].name
   limit: do 40 znaków
   EN: Please Be My Nutrient
   PL: Proszę, zostań moją pożywką
590. [Umiejętność wroga [805006] (ulepszenie 1) — opis] [WhenUse] 모든 욕망의 나무의 체력 15 회복. 욕망의 나무가 없는 경우 1개 생성
   źródło: Skills_Abnormality.json :: dataList[id=805006].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] All Trees of Desires heal 15 HP; If there are no Trees of Desires, spawn one
   PL: [WhenUse] Wszystkie Drzewa Pragnień odzyskują 15 pkt HP. Gdy nie ma żadnego, tworzy 1
591. [Umiejętność wroga [805006] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 체력 10 회복, 씨앗 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 10 HP; Inflict 3 Seeds
   PL: [OnSucceedAttack] Odzyskuje 10 pkt HP, nakłada: Nasiono 3
592. [Umiejętność wroga [806001] (ulepszenie 1) — nazwa] 자라나는 성과
   źródło: Skills_Abnormality.json :: dataList[id=806001].levelList[level=1].name
   limit: do 40 znaków
   EN: Growing Results
   PL: Rosnące plony
593. [Umiejętność wroga [806001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 씨앗 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=806001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Seeds
   PL: [OnSucceedAttack] Nakłada: Nasiono 1
594. [Umiejętność wroga [806001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 씨앗 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=806001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 593 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Umiejętność wroga [806002] (ulepszenie 1) — nazwa] 기대
   źródło: Skills_Abnormality.json :: dataList[id=806002].levelList[level=1].name
   limit: do 40 znaków
   EN: Expectation
   PL: Oczekiwanie
596. [Umiejętność wroga [805801] (ulepszenie 1) — nazwa] 확산하는 뿌리
   źródło: Skills_Abnormality.json :: dataList[id=805801].levelList[level=1].name
   limit: do 40 znaków
   EN: Expanding Roots
   PL: Rozrastające się korzenie
597. [Umiejętność wroga [805801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=805801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Umiejętność wroga [805801] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=805801].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict +2 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada: Drżenie (licznik +2)
599. [Umiejętność wroga [805802] (ulepszenie 1) — nazwa] 파고드는 뿌리
   źródło: Skills_Abnormality.json :: dataList[id=805802].levelList[level=1].name
   limit: do 40 znaków
   EN: Burrowing Roots
   PL: Wwiercające się korzenie
600. [Umiejętność wroga [805802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=805802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Umiejętność wroga [805802] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=805802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Umiejętność wroga [805803] (ulepszenie 1) — nazwa] 동요하는 미끼
   źródło: Skills_Abnormality.json :: dataList[id=805803].levelList[level=1].name
   limit: do 40 znaków
   EN: Quivering Lure
   PL: Drgająca przynęta
603. [Umiejętność wroga [805803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=805803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Tremor Count
   PL: [OnSucceedAttack] Nakłada: Drżenie (licznik +3)
604. [Umiejętność wroga [805803] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Umiejętność wroga [805803] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 방어 레벨 2 감소
   źródło: Skills_Abnormality.json :: dataList[id=805803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reduce target's Defense Level by 2 next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: poziom obrony -2
606. [Umiejętność wroga [805804] (ulepszenie 1) — nazwa] 잠식하는 줄기
   źródło: Skills_Abnormality.json :: dataList[id=805804].levelList[level=1].name
   limit: do 40 znaków
   EN: Encroaching Stems
   PL: Wdzierające się łodygi
607. [Umiejętność wroga [805804] (ulepszenie 1) — opis] [WinDuel] 대상에게 파열이 있다면, 파열 횟수 +2
   źródło: Skills_Abnormality.json :: dataList[id=805804].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuel]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WinDuel] If target has Rupture, inflict +2 Rupture Count
   PL: [WinDuel] Jeśli cel ma efekt Rozerwanie: licznik Rozerwania +2
608. [Umiejętność wroga [805804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Umiejętność wroga [805805] (ulepszenie 1) — nazwa] 드러난 심연
   źródło: Skills_Abnormality.json :: dataList[id=805805].levelList[level=1].name
   limit: do 40 znaków
   EN: Uncovered Abyss
   PL: Odsłonięta otchłań
610. [Umiejętność wroga [805805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 가지고 있는 파열만큼 진동 부여
   źródło: Skills_Abnormality.json :: dataList[id=805805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Tremor by target's Rupture
   PL: [OnSucceedAttack] Nakłada Drżenie równe wartości Rozerwania celu
611. [Umiejętność wroga [805805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]
   źródło: Skills_Abnormality.json :: dataList[id=805805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]
612. [Umiejętność wroga [805806] (ulepszenie 1) — nazwa] 단단한 가지
   źródło: Skills_Abnormality.json :: dataList[id=805806].levelList[level=1].name
   limit: do 40 znaków
   EN: Hard Branches
   PL: Twarde gałęzie
613. [Umiejętność wroga [805806] (ulepszenie 1) — opis] [StartBattle] 보호 3 얻음
   źródło: Skills_Abnormality.json :: dataList[id=805806].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 3 Protection
   PL: [StartBattle] Zyskuje: Ochrona 3
614. [Umiejętność wroga [805901] (ulepszenie 1) — nazwa] 상처 훑기
   źródło: Skills_Abnormality.json :: dataList[id=805901].levelList[level=1].name
   limit: do 40 znaków
   EN: Skim Wounds
   PL: Przejechanie po ranach
615. [Umiejętność wroga [805901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 마비 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, inflict 1 Paralyze
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, nakłada: Paraliż 1
616. [Umiejętność wroga [805901] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=805901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +3 Bleed Count
   PL: [OnSucceedAttack] Nakłada: Krwawienie (licznik +3)
617. [Umiejętność wroga [805901] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2 이상이면 출혈 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=805901].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 2+ Bleed Count, inflict 5 Bleed
   PL: [OnSucceedAttack] Jeśli licznik Krwawienia celu wynosi co najmniej 2, nakłada: Krwawienie 5.
618. [Umiejętność wroga [805902] (ulepszenie 1) — nazwa] 옭아매인 상처
   źródło: Skills_Abnormality.json :: dataList[id=805902].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangled Injury
   PL: Oplecione rany
619. [Umiejętność wroga [805902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 다음 턴에 속박 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=805902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, inflict 1 Bind next turn
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, nakłada na następną turę: Spętanie 1
620. [Umiejętność wroga [805902] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805902].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Umiejętność wroga [805903] (ulepszenie 1) — nazwa] 묻어오는 살점
   źródło: Skills_Abnormality.json :: dataList[id=805903].levelList[level=1].name
   limit: do 40 znaków
   EN: Smeared Flesh
   PL: Przylepione strzępy ciała
622. [Umiejętność wroga [805903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=805903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 328 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [Umiejętność wroga [805903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 출혈을 가지고 있다면, 체력 20 회복
   źródło: Skills_Abnormality.json :: dataList[id=805903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has Bleed, heal 20 HP
   PL: [OnSucceedAttack] Jeśli cel ma Krwawienie, odzyskuje 20 pkt HP
624. [Umiejętność wroga [805903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 출혈 횟수가 2 이상이면 출혈 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=805903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Umiejętność wroga [805904] (ulepszenie 1) — nazwa] 드리우는 그늘
   źródło: Skills_Abnormality.json :: dataList[id=805904].levelList[level=1].name
   limit: do 40 znaków
   EN: Casting Shade
   PL: Rzucany cień
626. [Umiejętność wroga [805904] (ulepszenie 1) — opis] [WhenUse] 다음 턴에 거대 클로버 생성\n[DefeatDuel] 거대 클로버의 체력이 70%인 상태로 생성됨.
   źródło: Skills_Abnormality.json :: dataList[id=805904].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Spawn a Giant Clover next turn\n[DefeatDuel] The Giant Clover spawns with 70% HP
   PL: [WhenUse] W następnej turze powstaje Wielka Koniczyna\n[DefeatDuel] Wielka Koniczyna powstaje z 70% HP.
627. [Umiejętność wroga [805904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 출혈 횟수 전부 소모
   źródło: Skills_Abnormality.json :: dataList[id=805904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Remove all Bleed Count
   PL: [OnSucceedAttack] Zużywa cały licznik Krwawienia
628. [Umiejętność wroga [805905] (ulepszenie 1) — nazwa] 소화
   źródło: Skills_Abnormality.json :: dataList[id=805905].levelList[level=1].name
   limit: do 40 znaków
   EN: Churning
   PL: Trawienie
629. [Umiejętność wroga [805905] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration]당 자신의 전체 체력의 1%만큼 회복\n출혈 횟수 전부 소모
   źródło: Skills_Abnormality.json :: dataList[id=805905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Heal by 1% of Max HP per target's [Laceration]\nRemove all Bleed Count
   PL: [OnSucceedAttack] Leczy 1% maks. HP za każdy punkt efektu [Laceration] celu\nZużywa cały licznik Krwawienia
630. [Umiejętność wroga [806401] (ulepszenie 1) — nazwa] 물어뜯기
   źródło: Skills_Abnormality.json :: dataList[id=806401].levelList[level=1].name
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
631. [Umiejętność wroga [806402] (ulepszenie 1) — nazwa] 탐욕스러운 식사
   źródło: Skills_Abnormality.json :: dataList[id=806402].levelList[level=1].name
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
632. [Umiejętność wroga [806402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=806402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Umiejętność wroga [806402] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=806402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Umiejętność wroga [806402] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 체력 1 회복
   źródło: Skills_Abnormality.json :: dataList[id=806402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Umiejętność wroga [806501] (ulepszenie 1) — nazwa] 구르기
   źródło: Skills_Abnormality.json :: dataList[id=806501].levelList[level=1].name
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Umiejętność wroga [806502] (ulepszenie 1) — nazwa] 나태한 손아귀
   źródło: Skills_Abnormality.json :: dataList[id=806502].levelList[level=1].name
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Umiejętność wroga [806502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=806502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Umiejętność wroga [806601] (ulepszenie 1) — nazwa] 지지기
   źródło: Skills_Abnormality.json :: dataList[id=806601].levelList[level=1].name
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Umiejętność wroga [806602] (ulepszenie 1) — nazwa] 폭발하는 분노
   źródło: Skills_Abnormality.json :: dataList[id=806602].levelList[level=1].name
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
640. [Umiejętność wroga [806602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=806602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Umiejętność wroga [806701] (ulepszenie 1) — nazwa] 쏘아대기
   źródło: Skills_Abnormality.json :: dataList[id=806701].levelList[level=1].name
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Umiejętność wroga [806702] (ulepszenie 1) — nazwa] 터져나오는 우울
   źródło: Skills_Abnormality.json :: dataList[id=806702].levelList[level=1].name
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Umiejętność wroga [806702] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 침잠 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=806702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [Umiejętność wroga [806801] (ulepszenie 1) — nazwa] 내려찍기
   źródło: Skills_Abnormality.json :: dataList[id=806801].levelList[level=1].name
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Umiejętność wroga [806802] (ulepszenie 1) — nazwa] 꿰뚫는 욕망
   źródło: Skills_Abnormality.json :: dataList[id=806802].levelList[level=1].name
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Umiejętność wroga [806802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 출혈 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=806802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Umiejętność wroga [806901] (ulepszenie 1) — nazwa] 갈아내기
   źródło: Skills_Abnormality.json :: dataList[id=806901].levelList[level=1].name
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Umiejętność wroga [806902] (ulepszenie 1) — nazwa] 교만한 분쇄
   źródło: Skills_Abnormality.json :: dataList[id=806902].levelList[level=1].name
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Umiejętność wroga [806902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=806902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Umiejętność wroga [806902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=806902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Umiejętność wroga [826301] (ulepszenie 1) — nazwa] 여왕의 명령
   źródło: Skills_Abnormality.json :: dataList[id=826301].levelList[level=1].name
   limit: do 40 znaków
   EN: Queen's Decree
   PL: Rozkaz królowej
652. [Umiejętność wroga [826301] (ulepszenie 1) — opis] [StartBattle] [PreparedMeat]가 없는 무작위 아군 1명에게 [PreparedMeat] 부여
   źródło: Skills_Abnormality.json :: dataList[id=826301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [PreparedMeat]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PreparedMeat] = 준비된 고기 / Prepared Meat
   EN: [StartBattle] Inflict 1 [PreparedMeat] to a random ally without [PreparedMeat]
   PL: [StartBattle] Nakłada na 1 losowego sojusznika bez efektu [PreparedMeat]: [PreparedMeat]
653. [Umiejętność wroga [826302] (ulepszenie 1) — nazwa] 날갯짓
   źródło: Skills_Abnormality.json :: dataList[id=826302].levelList[level=1].name
   limit: do 40 znaków
   EN: Wingbeat
   PL: Trzepot Skrzydeł
654. [Umiejętność wroga [826302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=826302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
655. [Umiejętność wroga [826302] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=826302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Umiejętność wroga [826303] (ulepszenie 1) — nazwa] 포식
   źródło: Skills_Abnormality.json :: dataList[id=826303].levelList[level=1].name
   limit: do 40 znaków
   EN: Predation
   PL: Pożeranie
657. [Umiejętność wroga [826303] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=826303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If target has 5+ [Laceration], Coin Power +1
   PL: Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
658. [Umiejętność wroga [826303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 최대 체력의 3%만큼 본체의 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=826303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 3% of Max HP to the Core
   PL: [OnSucceedAttack] Korpus odzyskuje HP równe 3% maks. HP
659. [Umiejętność wroga [826304] (ulepszenie 1) — nazwa] 굶주린 날갯짓
   źródło: Skills_Abnormality.json :: dataList[id=826304].levelList[level=1].name
   limit: do 40 znaków
   EN: Starved Fluttering
   PL: Wygłodniały trzepot skrzydeł
660. [Umiejętność wroga [826304] (ulepszenie 1) — opis] [Hunger]이 3 이상이면 코인 위력 +1\n대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=826304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [Hunger], [Laceration]
   znaczenie tagów: [Hunger] = 굶주림 / Hunger; [Laceration] = 출혈 / Bleed
   EN: At 3+ [Hunger], Coin Power +1\nIf target has 5+ [Laceration], Coin Power +1
   PL: Jeśli [Hunger] wynosi co najmniej 3: moc monety +1\nJeśli [Laceration] celu wynosi co najmniej 5: moc monety +1
661. [Umiejętność wroga [826304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=826304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
662. [Umiejętność wroga [826304] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=826304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Umiejętność wroga [826304] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=826304].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Umiejętność wroga [826305] (ulepszenie 1) — nazwa] 광포한 굶주림
   źródło: Skills_Abnormality.json :: dataList[id=826305].levelList[level=1].name
   limit: do 40 znaków
   EN: Ravening Hunger
   PL: Dziki głód
665. [Umiejętność wroga [826305] (ulepszenie 1) — opis] [CantIdentify]\n[PreparedMeat]가 부여된 대상 우선 공격\n대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1\n대상에게 [PreparedMeat]가 있으면, 코인 위력 +10\n파괴된 팔 부위 1개당 코인 위력 -5\n[TargetKill] 이번 전투동안 모든 부위가 [Enhancement] 2 얻음 (중첩 가능)
   źródło: Skills_Abnormality.json :: dataList[id=826305].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [PreparedMeat], [Laceration], [TargetKill], [Enhancement]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [PreparedMeat] = 준비된 고기 / Prepared Meat; [Laceration] = 출혈 / Bleed; [TargetKill] = [대상 처치 시] / [On Target Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [CantIdentify]\nPrioritizes targets with [PreparedMeat]\nIf target has 5 +[Laceration], Coin Power +1\nIf target has [PreparedMeat], Coin Power +10\nCoin Power -5 for every broken Arm Part\n[TargetKill] All Parts gain 2 [Enhancement] for the Encounter (stackable)
   PL: [CantIdentify]\nAtakuje najpierw cel z efektem [PreparedMeat]\nJeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\nJeśli cel ma efekt [PreparedMeat]: moc monety +10\nZa każdą zniszczoną część typu ręka: moc monety -5\n[TargetKill] Na tę walkę wszystkie części zyskują: [Enhancement] 2 (kumuluje się)
666. [Umiejętność wroga [826305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 코인 1회 재사용 (스킬당 최대 3회)
   źródło: Skills_Abnormality.json :: dataList[id=826305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Reuse Coin once (3 times per Skill)
   PL: [OnSucceedAttackHead] Ponownie używa monety 1 raz (maks. 3 razy na umiejętność)
667. [Umiejętność wroga [826305] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 본체의 체력 10 회복
   źródło: Skills_Abnormality.json :: dataList[id=826305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core heals 10 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 10 pkt HP
668. [Umiejętność wroga [826306] (ulepszenie 1) — nazwa] 휴식
   źródło: Skills_Abnormality.json :: dataList[id=826306].levelList[level=1].name
   limit: do 40 znaków
   EN: Respite
   PL: Odpoczynek
669. [Umiejętność wroga [826307] (ulepszenie 1) — nazwa] 보살핌의 대가
   źródło: Skills_Abnormality.json :: dataList[id=826307].levelList[level=1].name
   limit: do 40 znaków
   EN: Time to Pay for My Care
   PL: Pora zapłacić za opiekę
670. [Umiejętność wroga [826307] (ulepszenie 1) — opis] [StartBattle] [PreparedMeat]가 없는 모든 아군에게 [PreparedMeat] 부여
   źródło: Skills_Abnormality.json :: dataList[id=826307].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [PreparedMeat]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [PreparedMeat] = 준비된 고기 / Prepared Meat
   EN: [StartBattle] Inflict 1 [PreparedMeat] to all allies without [PreparedMeat]
   PL: [StartBattle] Nakłada na wszystkich sojuszników bez efektu [PreparedMeat]: [PreparedMeat]
671. [Umiejętność wroga [826401] (ulepszenie 1) — nazwa] 와구와구
   źródło: Skills_Abnormality.json :: dataList[id=826401].levelList[level=1].name
   limit: do 40 znaków
   EN: Munch Munch
   PL: Mlask, mlask
672. [Umiejętność wroga [826401] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 3 회복
   źródło: Skills_Abnormality.json :: dataList[id=826401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Core heals 3 HP
   PL: [OnSucceedAttack] Korpus odzyskuje 3 pkt HP
673. [Umiejętność wroga [826401] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 3 회복
   źródło: Skills_Abnormality.json :: dataList[id=826401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 672 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Umiejętność wroga [826402] (ulepszenie 1) — nazwa] 식탐
   źródło: Skills_Abnormality.json :: dataList[id=826402].levelList[level=1].name
   limit: do 40 znaków
   EN: Gluttony
   PL: Łakomstwo
675. [Umiejętność wroga [826402] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=826402].levelList[level=1].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Umiejętność wroga [826402] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 본체의 체력 10 회복
   źródło: Skills_Abnormality.json :: dataList[id=826402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 667 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Umiejętność wroga [826402] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=826402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Umiejętność wroga [826403] (ulepszenie 1) — nazwa] 작은 날갯짓
   źródło: Skills_Abnormality.json :: dataList[id=826403].levelList[level=1].name
   limit: do 40 znaków
   EN: Tiny Wingbeat
   PL: Drobny trzepot skrzydeł
679. [Umiejętność wroga [826403] (ulepszenie 1) — opis] 대상에게 [Laceration]이 5 이상 있으면, 코인 위력 +1
   źródło: Skills_Abnormality.json :: dataList[id=826403].levelList[level=1].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Umiejętność wroga [826403] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=826403].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
681. [Umiejętność wroga [826403] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=826403].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 680 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Umiejętność wroga [826403] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=826403].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 680 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Umiejętność wroga [826404] (ulepszenie 1) — nazwa] 휴식
   źródło: Skills_Abnormality.json :: dataList[id=826404].levelList[level=1].name
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Umiejętność wroga [114301] (ulepszenie 1) — nazwa] 쫓고 물어뜯기
   źródło: Skills_Abnormality.json :: dataList[id=114301].levelList[level=1].name
   limit: do 40 znaków
   EN: Pursue and Bite
   PL: Pościg i kąsanie
685. [Umiejętność wroga [114301] (ulepszenie 1) — opis] 가장 속도가 낮은 대상 공격
   źródło: Skills_Abnormality.json :: dataList[id=114301].levelList[level=1].desc
   limit: do 120 znaków
   EN: Targets the unit with the slowest Speed
   PL: Atakuje cel z najniższą szybkością

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality91-4
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality91-4.json`

686. [Umiejętność wroga [806301] (ulepszenie 1) — nazwa] 마구 마구 찍기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].name
   limit: do 40 znaków
   EN: Brutal Pummelling
   PL: Bezładne walenie
687. [Umiejętność wroga [806301] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Umiejętność wroga [806301] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Umiejętność wroga [806301] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Umiejętność wroga [806302] (ulepszenie 1) — nazwa] 세게! 찍기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806302].levelList[level=1].name
   limit: do 40 znaków
   EN: Powerful! Pummel
   PL: Mocno! Walnąć
691. [Umiejętność wroga [806302] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 4 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict +4 Rupture Count
   PL: [OnSucceedAttack] Nakłada: Rozerwanie (licznik +4)
692. [Umiejętność wroga [806303] (ulepszenie 1) — nazwa] 게거품
   źródło: Skills_Abnormality91-4.json :: dataList[id=806303].levelList[level=1].name
   limit: do 40 znaków
   EN: Foaming
   PL: Piana z pyska
693. [Umiejętność wroga [806303] (ulepszenie 1) — opis] [CantIdentify]
   źródło: Skills_Abnormality91-4.json :: dataList[id=806303].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]
   PL: [CantIdentify]
694. [Umiejętność wroga [806303] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806303].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Umiejętność wroga [806303] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Umiejętność wroga [806304] (ulepszenie 1) — nazwa] 등딱지 어택!!!
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].name
   limit: do 40 znaków
   EN: Shell Attack!!!
   PL: Atak skorupą!!!
697. [Umiejętność wroga [806304] (ulepszenie 1) — opis] [CantIdentify]\n대상의 파열 횟수 5마다 피해량 +20%
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify] \nDeal +20% damage per 5 Rupture Count on target
   PL: [CantIdentify]\nObrażenia +20% za każde 5 licznika Rozerwania celu
698. [Umiejętność wroga [806304] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Umiejętność wroga [806304] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Umiejętność wroga [806305] (ulepszenie 1) — nazwa] 게판 벌이기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806305].levelList[level=1].name
   limit: do 40 znaków
   EN: Crab Rave
   PL: Krabowa zadyma
701. [Umiejętność wroga [806305] (ulepszenie 1) — opis] [CantIdentify]\n대상의 파열 횟수 5마다 피해량 +20%\n[EndSkill] 턴 종료 시 자신 제외 5마리 이하인 경우, 게 3마리를 불러옴 (최대 5마리)
   źródło: Skills_Abnormality91-4.json :: dataList[id=806305].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify] Damage +20% per 5 Rupture Count on Target\n[EndSkill] Summon 3 Crabs if there are less than 5 other Crabs on field at the end of the turn (Max 5)
   PL: [CantIdentify]\nObrażenia +20% za każde 5 licznika Rozerwania celu\n[EndSkill] Jeśli na koniec tury poza tą jednostką jest ich najwyżej 5, przywołuje 3 kraby (maks. 5)
702. [Umiejętność wroga [806305] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Umiejętność wroga [806306] (ulepszenie 1) — nazwa] 거품 두르기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806306].levelList[level=1].name
   limit: do 40 znaków
   EN: Foam Armor
   PL: Pancerz z piany
704. [Umiejętność wroga [806306] (ulepszenie 1) — opis] [StartBattle] 보호막 체력이 있는 상태에서 피격시 피해 7 반사.\n파열 1 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806306].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] When attacked while this unit has Shield HP, deal 7 damage back to the attacker, and inflict 1 Rupture
   PL: [StartBattle] Przy przyjęciu ciosu, gdy jednostka ma HP Tarczy, odbija 7 pkt obrażeń.\nNakłada: Rozerwanie 1
705. [Umiejętność wroga [806307] (ulepszenie 1) — nazwa] 거품 두르기
   źródło: Skills_Abnormality91-4.json :: dataList[id=806307].levelList[level=1].name
   (powtórzenie elementu 703 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [Umiejętność wroga [806307] (ulepszenie 1) — opis] [StartBattle] 보호막 체력이 있는 상태에서 피격시 피해 7 반사.\n파열 1 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806307].levelList[level=1].desc
   (powtórzenie elementu 704 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality91-5-hard
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality91-5-hard.json`

707. [Umiejętność wroga [107804] (ulepszenie 1) — nazwa] 포장하겠어요
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].name
   limit: do 40 znaków
   EN: Let's Get Packing
   PL: Zapakuję was
708. [Umiejętność wroga [107804] (ulepszenie 1) — opis] 자신에게 [AaCeSeBa]가 있다면, 코인 효과에 다음 턴에 [Paralysis] 1 부여 추가\n가장 느린 대상 우선 공격\n[EndBattle] 모든 [Charge] 횟수 소모
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [AaCeSeBa], [Paralysis], [EndBattle], [Charge]
   znaczenie tagów: [AaCeSeBa] = 호!호!호! / HO! HO! HO!; [Paralysis] = 마비 / Paralyze; [EndBattle] = [턴 종료 시] / [Turn End]; [Charge] = 충전 / Charge
   EN: If this unit has [AaCeSeBa], add 'Inflict 1 [Paralysis] next turn' to Coin effects\nTargets the unit with the slowest Speed\n[EndBattle] Spend all [Charge] Count
   PL: Jeśli ma efekt [AaCeSeBa], monety dodatkowo nakładają na następną turę: [Paralysis] 1\nAtakuje najpierw najwolniejszy cel\n[EndBattle] Zużywa cały licznik efektu [Charge]
709. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
710. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 3 얻음.
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath].
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3.
711. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 709 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath]만큼 추가 피해
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Deal bonus damage equal to [Breath] on self
   PL: [OnSucceedAttack] Dodatkowe obrażenia równe wartości efektu [Breath] na sobie
713. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Breath] 1 얻음, 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath] and +3 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1, [Breath] (licznik +3)
714. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 709 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack]  [Protection], [Enhancement], [Vulnerable], [Paralysis] 중 무작위 1개 효과를 3 부여
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection], [Enhancement], [Vulnerable], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection; [Enhancement] = 공격 위력 증가 / Attack Power Up; [Vulnerable] = 취약 / Fragile; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Randomly select 1 of 4 effects ([Protection], [Enhancement], [Vulnerable], [Paralysis]). Inflict or apply 3 of the selected effect.
   PL: [OnSucceedAttack]  Nakłada 3 pkt losowego efektu spośród: [Protection], [Enhancement], [Vulnerable], [Paralysis]
716. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수만큼 대상의 정신력을 감소
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Target loses SP equal to [Charge] Count on this unit
   PL: [OnSucceedAttack] Poczytalność celu spada o wartość licznika efektu [Charge] na sobie
717. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 3, efekt 4 — opis] [EnemyKill] 모든 적의 정신력 10 감소.
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] All enemies lose 10 Sp.
   PL: [EnemyKill] Poczytalność wszystkich wrogów -10.
718. [Umiejętność wroga [107804] (ulepszenie 1) — moneta 3, efekt 5 — opis] [EnemyKillFail] 다음 턴에 [Paralysis] 2 얻음.
   źródło: Skills_Abnormality91-5-hard.json :: dataList[id=107804].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKillFail], [Paralysis]
   znaczenie tagów: [EnemyKillFail] = [적 처치 실패 시] / [Failed Kill]; [Paralysis] = 마비 / Paralyze
   EN: [EnemyKillFail] Gain 2 [Paralysis] next turn.
   PL: [EnemyKillFail] Zyskuje na następną turę: [Paralysis] 2.
