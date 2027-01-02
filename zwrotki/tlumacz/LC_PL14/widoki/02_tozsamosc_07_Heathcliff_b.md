# Grzesznik #07: Heathcliff — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Heathcliff** (히스클리프) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] W Corp. L4 Cleanup Agent - CCA — Heathcliff — W사 4등급 정리 요원 - CCA
- ID Tożsamości: `10713` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 99 · szybkość: 3–5 / 3–5 / 4–6 / 4–6
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Charge, Rupture

1. [Karta Tożsamości — tytuł] W사 4등급\n정리 요원 - CCA
   źródło: Personalities.json :: dataList[id=10713].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: W Corp. L4\nCleanup Agent -\nCCA
   PL: Agent porządkowy\n4. poziomu W Corp. - CCA
2. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities.json :: dataList[id=10713].name
   limit: do 40 znaków
   EN: Heathcliff
   PL: Heathcliff
3. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities.json :: dataList[id=10713].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 히스클리프의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10713].desc
   limit: do 120 znaków
   EN: Heathcliff’s 13th Identity
   PL: Trzynasta Tożsamość Heathcliffa
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 혼잡승객 정리
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=1].name ; dataList[id=1071301].levelList[level=2].name ; dataList[id=1071301].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Congestion Cleanup
   PL: Rozładowanie Tłoku
6. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +3 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +3)
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
8. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Charge] 횟수가 6 이상이면, 합 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] At 6+ [Charge] Count, Clash Power +1</style>
   PL: <style="highlight">[WhenUse] Jeśli [Charge] ma licznik co najmniej 6: siła starcia +1</style>
9. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +3 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +3)<style="highlight"></style>
10. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Charge] 횟수 6당, 합 위력 +1 (최대 2)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] At 3+ [Charge], Coin Power +1\n[WhenUse] Clash Power +1 for every 6 [Charge] Count on self (max 2)</style>
   PL: <style="highlight">[WhenUse] Jeśli [Charge] wynosi co najmniej 3: moc monety +1\n[WhenUse] Za każde 6 licznika efektu [Charge]: siła starcia +1 (maks. 2)</style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">4</style>)
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Burst] (licznik +1)</style>
14. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-07.json :: dataList[id=1071301].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">2</style>
15. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 부스트 엘보 커터
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=1].name ; dataList[id=1071302].levelList[level=2].name ; dataList[id=1071302].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 5 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Boost: Elbow Blade
   PL: Boost Elbow Cutter
16. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartBattle] [ChargeForceField]을 (2 + 자신의 [Charge] 위력)만큼 얻음 (최대 6, 턴당 1회)\n[WhenUse] 자신의 [Charge] 횟수를 6 소모하여, 코인 위력 +1
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [ChargeForceField], [Charge], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain [ChargeForceField] equal to (2 + [Charge] Potency on self) (max 6, 1 per turn)\n[WhenUse] Consume 6 [Charge] Count to gain +1 Coin Power
   PL: [StartBattle] Zyskuje efekt [ChargeForceField] o wartości (2 + moc efektu [Charge] na sobie) (maks. 6, 1 raz na turę)\n[WhenUse] Zużywa: [Charge] (licznik 6): moc monety +1
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 4 증가
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +4 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +4)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [StartBattle] [ChargeForceField]을 (2 + 자신의 [Charge] 위력)만큼 얻음 (최대 6, 턴당 1회)\n[WhenUse] 자신의 [Charge] 횟수를 6 소모하여, 코인 위력 +1<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [ChargeForceField], [Charge], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain [ChargeForceField] equal to (2 + [Charge] Potency on self) (max 6, 1 per turn)\n[WhenUse] Consume 6 [Charge] Count to gain +1 Coin Power<style="highlight"></style>
   PL: [StartBattle] Zyskuje efekt [ChargeForceField] o wartości (2 + moc efektu [Charge] na sobie) (maks. 6, 1 raz na turę)\n[WhenUse] Zużywa: [Charge] (licznik 6): moc monety +1<style="highlight"></style>
20. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">5</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">5</style>)
21. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=2].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [StartBattle] [ChargeForceField]을 (2 + 자신의 [Charge] 위력)만큼 얻음 (최대 6, 턴당 1회)\n[WhenUse] 자신의 [Charge] 횟수를 6 소모하여, 코인 위력 +1\n<style="highlight">[WhenUse] [Charge]이 3 이상이면 코인 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=4].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [ChargeForceField], [Charge], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain [ChargeForceField] equal to (2 + [Charge] Potency on self) (max 6, 1 per turn)\n[WhenUse] Consume 6 [Charge] Count to gain +1 Coin Power\n<style="highlight">[WhenUse] At 3+ [Charge], Coin Power +1</style>
   PL: [StartBattle] Zyskuje efekt [ChargeForceField] o wartości (2 + moc efektu [Charge] na sobie) (maks. 6, 1 raz na turę)\n[WhenUse] Zużywa: [Charge] (licznik 6): moc monety +1\n<style="highlight">[WhenUse] Jeśli [Charge] wynosi co najmniej 3: moc monety +1</style>
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">6</style> 증가
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">6</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">6</style>)
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)<style="highlight"></style>
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">3</style> 부여
   źródło: Skills_personality-07.json :: dataList[id=1071302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">3</style>
27. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 공간 절단 - CCA 오버드라이브
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].name ; dataList[id=1071303].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 3 · monety: 4 (+2)
   limit: do 40 znaków
   EN: Rip Space - CCA Overdrive
   PL: Rozdarcie Przestrzeni - CCA Overdrive
28. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [StartBattle] 자신의 [Charge] 위력이 3 이상이거나, 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n- 이 효과가 발동된 상태에서 합 패배 시, 최종 위력 +3\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +4
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Charge], [SuperCoin], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] If this unit has 3+ [Charge] Potency or less than 50% HP, convert all Coins in this Skill into [SuperCoin]\n- If this unit loses a Clash while this effect is active, Final Power +3\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain +4 Coin Power
   PL: [StartBattle] Jeśli moc efektu [Charge] na sobie wynosi co najmniej 3 lub obecne HP jest poniżej 50% maks. HP, wszystkie monety tej umiejętności zmieniają się: [SuperCoin]\n- Po przegranym starciu przy tym efekcie: moc końcowa +3\n[WhenUse] Jeśli [Charge] ma licznik co najmniej 10, zużywa: [Charge] (licznik 10): moc monety +4
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Charge]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackHead] Gain +2 [Charge] Count
   PL: [OnSucceedAttackHead] Zyskuje: [Charge] (licznik +2)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnStartCoin] [Charge] 횟수를 최대 10까지 소모하여, (이 코인에서 소모한 [Charge] 횟수)만큼 이 코인의 위력이 증가
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Consume up to 10 [Charge] Count to gain Coin Power for this Coin equal to ([Charge] Count consumed for this Coin)
   PL: [OnStartCoin] Zużywa do 10 licznika efektu [Charge]: moc tej monety rośnie o (zużyty na tej monecie licznik efektu [Charge])
31. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
32. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 ([Charge] 위력 x 5)%만큼 참격 피해 (최대 25%)
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Deal Slash damage equal to ([Charge] Potency x 5)% of this Coin's final damage (max 25%)
   PL: [OnSucceedAttack] Obrażenia od Cięcia równe (moc efektu [Charge] x 5)% końcowych obrażeń tej monety (maks. 25%)
33. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [StartBattle] 자신의 [Charge] 위력이 3 이상이거나, 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n- 이 효과가 발동된 상태에서 합 패배 시, 최종 위력 +3\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +4\n<style="highlight">[WhenUse] 자신의 [Charge] 위력만큼 합 위력이 증가 (최대 5)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Charge], [SuperCoin], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] If this unit has 3+ [Charge] Potency or less than 50% HP, convert all Coins in this Skill into [SuperCoin]\n- If this unit loses a Clash while this effect is active, Final Power +3\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain +4 Coin Power\n<style="highlight">[WhenUse] Gain Clash Power equal to [Charge] Potency on self (max 5)</style>
   PL: [StartBattle] Jeśli moc efektu [Charge] na sobie wynosi co najmniej 3 lub obecne HP jest poniżej 50% maks. HP, wszystkie monety tej umiejętności zmieniają się: [SuperCoin]\n- Po przegranym starciu przy tym efekcie: moc końcowa +3\n[WhenUse] Jeśli [Charge] ma licznik co najmniej 10, zużywa: [Charge] (licznik 10): moc monety +4\n<style="highlight">[WhenUse] Siła starcia rośnie o moc efektu [Charge] na sobie (maks. 5)</style>
34. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttackHead] 자신의 [Charge] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Charge]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttackHead] Gain +1 [Charge] Count</style>
   PL: <style="highlight">[OnSucceedAttackHead] Zyskuje: [Charge] (licznik +1)</style>
35. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttackHead] 자신의 [Charge] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 자신의 [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Charge]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackHead] Gain +2 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttackHead] Zyskuje: [Charge] (licznik +2)<style="highlight"></style>
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnStartCoin] [Charge] 횟수를 최대 10까지 소모하여, (이 코인에서 소모한 [Charge] 횟수)만큼 이 코인의 위력이 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Consume up to 10 [Charge] Count to gain Coin Power for this Coin equal to ([Charge] Count consumed for this Coin)<style="highlight"></style>
   PL: [OnStartCoin] Zużywa do 10 licznika efektu [Charge]: moc tej monety rośnie o (zużyty na tej monecie licznik efektu [Charge])<style="highlight"></style>
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
39. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 ([Charge] 위력 x <style="highlight">10</style>)%만큼 참격 피해 (최대 <style="highlight">50%</style>)
   źródło: Skills_personality-07.json :: dataList[id=1071303].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Deal Slash damage equal to ([Charge] Potency x <style="highlight">10</style>)% of this Coin's final damage (max <style="highlight">50%</style>)
   PL: [OnSucceedAttack] Obrażenia od Cięcia równe (moc efektu [Charge] x <style="highlight">10</style>)% końcowych obrażeń tej monety (maks. <style="highlight">50%</style>)
40. [Obrona (ulepszenia 1,4) — nazwa] CCA 과충전
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=1].name ; dataList[id=1071304].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: CCA Overcharge
   PL: Przeciążenie CCA
41. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 자신의 [Charge] 횟수가 15 미만이면, 아래 효과 발동\n- 다음 턴에 [WOverCharge] 얻음 (턴당 1회)\n- 턴 종료 시 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [Charge], [WOverCharge]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [WOverCharge] = 과충전 / Overcharge
   EN: [CanDuelGuard]\n[StartBattle] At less than 15 [Charge] Count, gain the following effects:\n- Gain [WOverCharge] next turn (max 1 per turn)\n- Turn End: Remove this unit's first Stagger Threshold (once per Encounter)
   PL: [CanDuelGuard]\n[StartBattle] Jeśli [Charge] ma licznik poniżej 15, działa:\n- Zyskuje na następną turę: [WOverCharge] (1 raz na turę)\n- Na koniec tury usuwa 1 swój najwyższy próg przełamania (1 raz na walkę)
42. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
43. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] 자신의 [Charge] 횟수가 15 미만이면, 아래 효과 발동\n- 다음 턴에 [WOverCharge] 얻음 (턴당 1회)\n- 턴 종료 시 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투 당 1회)\n<style="highlight">- 턴 종료 시 '공간 절단 - CCA 오버드라이브' 1개를 다음 턴에 사용할 스킬 목록에 추가함 (턴당 1회)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [Charge], [WOverCharge]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [WOverCharge] = 과충전 / Overcharge
   EN: [CanDuelGuard]\n[StartBattle] At less than 15 [Charge] Count, gain the following effects:\n- Gain [WOverCharge] next turn (max 1 per turn)\n- Turn End: Remove this unit's first Stagger Threshold (once per Encounter)\n<style="highlight">- Turn End: Add 1 Rip Space - CCA Overdrive to the list of Skills for the next upcoming turn (once per turn)</style>
   PL: [CanDuelGuard]\n[StartBattle] Jeśli [Charge] ma licznik poniżej 15, działa:\n- Zyskuje na następną turę: [WOverCharge] (1 raz na turę)\n- Na koniec tury usuwa 1 swój najwyższy próg przełamania (1 raz na walkę)\n<style="highlight">- Na koniec tury dodaje 1 ‘Rozdarcie Przestrzeni - CCA Overdrive’ do listy umiejętności na następną turę (1 raz na turę)</style>
44. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
45. [Pasywka bojowa (od ulepszenia 1) — nazwa] 방어지향 충전
   źródło: Passives.json :: dataList[id=1071301].name
   limit: do 40 znaków
   EN: Defence-Oriented Charge
   PL: Ładowanie Nastawione na Obronę
46. [Pasywka bojowa (od ulepszenia 1) — opis] - 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다 [Charge] 1 얻음\n- 턴 시작시, 자신의 [Charge] 위력만큼 [DefenseUp] 얻음 (최대 6)
   źródło: Passives.json :: dataList[id=1071301].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [DefenseUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: - Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter\n- Turn Start: Gain [DefenseUp] equal to [Charge] Potency on self (max 6)
   PL: - Za każde łącznie 10 licznika efektu [Charge] zużyte w walce zyskuje: [Charge] 1\n- Na początku tury zyskuje efekt [DefenseUp] o wartości równej mocy efektu [Charge] na sobie (maks. 6)
47. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Envy) — nazwa] 컨제스쳔 클리닝 아머
   źródło: Passives.json :: dataList[id=1071311].name
   limit: do 40 znaków
   EN: Congestion Cleaning Armour
   PL: Congestion Cleaning Armor
48. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Envy) — opis] - 전투 시작시 자신의 체력이 50% 미만이면, ([Charge] 위력 x 5)만큼 보호막 얻음 (최대 25)\n- 피격 직전, (자신의 [Charge] 위력)만큼 보호막 얻음 (최대 5, 턴 당 최대 3회)\n- 자신의 스킬로 [Charge] 횟수 최대치를 초과하여 [Charge] 횟수를 얻으면, 최대치를 초과한 [Charge] 횟수 1 당 해당 스킬 피해량 +3% (최대 15%)
   źródło: Passives.json :: dataList[id=1071311].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: - Combat Start: If this unit has less than 50% HP, gain Shield equal to ([Charge] Potency x 5) (max 25)\n- Immediately before getting hit, gain Shield equal to ([Charge] Potency on self) (max 5, 3 times per turn)\n- If this unit gains [Charge] Count past the Max [Charge] Count Cap by using a Skill, the Skill deals +3% damage for every [Charge] Count that exceeds the Max [Charge] Count Cap (max 15%)
   PL: - Jeśli na początku walki HP jest poniżej 50%, zyskuje Tarczę równą (moc efektu [Charge] x 5) (maks. 25)\n- Tuż przed przyjęciem ciosu zyskuje Tarczę równą (moc efektu [Charge] na sobie) (maks. 5, maks. 3 razy na turę)\n- Gdy własna umiejętność daje efekt [Charge] z licznikiem ponad maksymalny licznik efektu [Charge]: obrażenia tej umiejętności +3% za każdy 1 nadmiarowego licznika efektu [Charge] (maks. 15%)
49. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Envy) — nazwa] ‘언젠가 결항 열차용 정리 장비도 노려볼수있겠지’
   źródło: Passives.json :: dataList[id=1071321].name
   limit: do 70 znaków
   EN: One day I'll wear me Armour for Cancelled Trains
   PL: ‘Kiedyś pewnie i sprzęt na odwołane pociągi zdobędę’
50. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Envy) — opis] - 전투 시작시 편성 순서가 가장 빠른 아군이 자신의 스킬로 [Charge] 횟수 최대치를 초과하여 [Charge] 횟수를 얻으면, 초과한 [Charge] 횟수 1 당 다음 턴에 [ChargeForceField] 1 얻음 (최대 3. E.G.O 스킬 포함)
   źródło: Passives.json :: dataList[id=1071321].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: [Charge], [ChargeForceField]
   znaczenie tagów: [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: - Combat Start: If the unit with the earliest Deployment Order gains [Charge] Count past the Max [Charge] Count Cap by using a Skill, the unit gains 1 [ChargeForceField] next turn for every [Charge] Count that exceeds the Max [Charge] Count Cap (max 3, including E.G.O Skills)
   PL: - Gdy sojusznik o najwcześniejszej pozycji w składzie (ustalanej na początku walki) własną umiejętnością zyskuje licznik efektu [Charge] ponad maksymalny licznik efektu [Charge], za każdy 1 nadmiarowego licznika efektu [Charge] zyskuje na następną turę: [ChargeForceField] 1 (maks. 3, wliczając E.G.O)
51. [Kwestia głosowa [get_10713_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=get_10713_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
52. [Kwestia głosowa [get_10713_1] (Identity Acquisition)] 새로 들어온 놈들도 전부 뒤졌고… 그래, 상황판 보니까 감 오네. 나와. 그 '혼잡'칸, 4등급이 들어간다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=get_10713_1].dlg
   limit: do 210 znaków
   EN: And the new lads're all dead... Yeah, had a feelin' soon as I clocked the monitorin' pad. Out of that Congested compartment, you lot—here comes L4 Cleanup Agent.
   PL: Świeżaki też wszystkie pozdychały… No, jak spojrzałem na tablicę sytuacyjną, to coś czułem. Z drogi. Wagon z ‘Tłokiem’, wchodzi 4. poziom.
53. [Kwestia głosowa [lobby_morning_10713_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_morning_10713_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
54. [Kwestia głosowa [lobby_morning_10713_1] (Morning Greeting)] 23구가 좀 시퍼렇긴 해도 원래 살던 곳처럼 칙칙하진 않아서 괜찮더라고.\n거기서 볼 수 있는 선명한 색이라곤, 내가 입어선 안 되었던 비싼 옷들의 색과… 정원에 피어 있던 꽃들의 색이 전부였거든.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_morning_10713_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: District 23's all bluewashed, sure, but it's still got more colour in it than where I used to live. The only colours I ever saw back then were the pricey clobber I wasn't even allowed to wear... and the flowers out in the garden.
   PL: Dystrykt 23 jest może trochę siny, ale nie taki bury jak tam, gdzie kiedyś mieszkałem, więc da się wytrzymać.\nJedyne wyraźne kolory, jakie tam widywałem, to kolory drogich ciuchów, których nie wolno mi było nosić… i kwiatów w ogrodzie.
55. [Kwestia głosowa [lobby_noon_10713_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_noon_10713_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
56. [Kwestia głosowa [lobby_noon_10713_1] (Afternoon Greeting)] 맛의 골목에 가려고 23구까지 오는 놈들이 가끔 있긴 한데, 괜히 본사랑 가깝다고 어슬렁거리진 마.\n나도 뒷골목 출신이지만, 거긴… 쯧, 생각만 해도 속이 매스껍네. 아무튼 정신 똑바로 박혀있으면 쳐다도 보지 마.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_noon_10713_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sometimes, you get these twisted sods comin' all the way to District 23 just to sniff about the Streets of Flavour, but don't be hangin' round there just 'cause it's near HQ. I'm from the Backstreets myself, but just thinkin' about that place... Tch, turns my bloody stomach. Keep your head on straight and don't even glance that way.
   PL: Czasem ktoś przyjeżdża aż do Dystryktu 23, żeby iść do Zaułków Smaku, ale nie kręć się tam tylko dlatego, że blisko do centrali.\nSam jestem z Zaułków, ale tam… tsk, aż mnie mdli na samą myśl. W każdym razie, jak masz równo pod sufitem, to nawet tam nie patrz.
57. [Kwestia głosowa [lobby_night_10713_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_night_10713_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
58. [Kwestia głosowa [lobby_night_10713_1] (Evening Greeting)] 열차 정리 업무가 줄면 뭐 하냐? 남은 일이 한가득인데.\n이거 봐. 아직 일 끝나지도 않았는데 막차 끊겼잖아.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=lobby_night_10713_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: So what if there's less cleanup to do? Still heaps left to sort out. See? I'm not even done yet and I've already missed the last train home.
   PL: I co z tego, że sprzątania w pociągach jest mniej? Roboty zostało od groma.\nPatrz. Jeszcze nie skończyłem, a ostatni pociąg mi uciekł.
59. [Kwestia głosowa [smalltalk_10713_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
60. [Kwestia głosowa [smalltalk_10713_1] (Chatter #1)] 일반석 할인 바우처를 뿌릴 게 아니라, 일등석을 할인해 줘야지.\n까놓고 말해서 일등석이 돈값 못하는 걸 누가 몰라? 일등석에 타야 할 놈들도 그걸 아니까, 자꾸 신분을 속이고 일반석에 타는 거 아니냐고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: They should be slashin' the price on First Class, not just chuckin' out Economy Class Discount Vouchers. There's not a soul up 'ere that thinks First Class is worth the brass. That's why all them sods who belong in First Class are fakin' who they are just to squeeze into Economy.
   PL: Zamiast rozdawać bony zniżkowe na drugą klasę, powinni obniżyć ceny pierwszej.\nPowiedzmy sobie szczerze, kto nie wie, że pierwsza klasa nie jest warta swojej ceny? Ci, co powinni nią jeździć, też to wiedzą, i dlatego ciągle udają kogoś innego i pchają się do drugiej.
61. [Kwestia głosowa [smalltalk_10713_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
62. [Kwestia głosowa [smalltalk_10713_2] (Chatter #2)] 둥지에 집을 구하고, 돈도 벌 만큼 벌었다고 생각하는데… 그러면 뭐 해. 일이 끝날 때마다 매번 이렇게… 더럽고… 품위 없이…\n하긴 머리만 쓰는 번듯한 직장이었으면 내가 이 자리까지 왔겠냐.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_2].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Got myself a place in the Nest and thought I'd finally made a bit of brass... And for what? Every time I finish a job, I'm covered in all this... filth... degrading. Still, if I'd ended up in some cushy job where all you use is your head, I'd never have made it this far, yeah?
   PL: Mam chatę w Gnieździe i niby zarobiłem tyle, ile trzeba… Tylko co z tego. Po każdej robocie jestem taki… brudny… bez krzty godności…\nZresztą, gdybym miał porządną robotę, gdzie się tylko myśli, to czy doszedłbym aż tutaj?
63. [Kwestia głosowa [smalltalk_10713_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
64. [Kwestia głosowa [smalltalk_10713_3] (Chatter #3)] 윽! 잠시만, 좀 천천히 떼어내도… 으악! 아이씨! 아프다니까!\n후… 끝났냐? 장비 한번 벗을 때마다 사람 잡는 것도 아니고…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_3].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oww! Can't you take it off a bit gentler? Argh—bloody hell! I said it hurts! Whew... Are you done? Every time this armour comes off, it just about bloody kills me.
   PL: Ał! Chwila, wolniej to zdejmuj… Aaa! Psiakrew! Mówię, że boli!\nFuu… Koniec? Za każdym razem, jak zdejmuję ten sprzęt, to człowieka prawie zabija…
65. [Kwestia głosowa [smalltalk_10713_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
66. [Kwestia głosowa [smalltalk_10713_4] (Post-Uptie Chat 1)] 왜 팔꿈치에서 광선이 나오냐고? 그거 아마 처음에는 출력을 올리는 부스트 장치… 였을걸.\n무슨 양방향으로 전류가 어쩌고, 소형화가 어쩌고… 하는 이유로 앞쪽으로는 못 나온다더라고. 그래도 뭐… 불편해서 그렇지 그럭저럭 쓸만해. 흠… 멋있지 않냐?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_4].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You want to know why I've got to fire lasers from the elbow? Heard it was some sort of power output booster at first... Somethin' about bidirectional currents and miniaturisation, all that techy stuff. So yeah, can't just shoot 'em out the front. Bit of a faff, but usable. But, eh... gotta say—looks pretty cool too, dunnit?
   PL: Czemu z łokcia leci promień? To chyba na początku było urządzenie do podbijania mocy… tak mi się zdaje.\nCoś tam z prądem w obie strony, coś z miniaturyzacją… i dlatego nie może strzelać do przodu. Ale cóż… niewygodne, ale da się używać. Hm… odjazdowo wygląda, nie?
67. [Kwestia głosowa [smalltalk_10713_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
68. [Kwestia głosowa [smalltalk_10713_5] (Post-Uptie Chat 2)] 매뉴얼에 있잖아. 자살자 유형 같은 평범한 상황은 '원활'. 3등급 미만 정리 요원의 출입을 막는 '지연'. 희귀한 유형이거나, W사의 보급형 장비로는 상대할 수 없는 경우에는 '혼잡'. 1급 해결사 혹은 그에 준하는 위협이 있는 경우에는 '결항'이다. 그다음 페이지는 외울 필요 없어. '탈선'은 우리 정리 요원들이 해결할 수 없는 개 같은 상황이니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=smalltalk_10713_5].dlg
   limit: do 580 znaków
   EN: It's all there in the manual. Normal stuff like folks offin' themselves gets filed under "Unobstructed." Anything agents below Level 3 can't handle's marked "Delayed." "Congested" means it's beyond what W Corp. standard-issue gears can handle, or rare enemy types have emerged. If the threat's Grade 1 Fixer-level, it's classified as "Cancelled." Don't bother memorisin' the next page—"Derailed" means it's the kind of soddin' mess us Cleanup Agents can't fix.
   PL: Przecież stoi w regulaminie. Zwykła sytuacja, na przykład typ samobójczy: ‘Płynny ruch’. Agenci poniżej 3. poziomu nie mają wstępu: ‘Opóźnienie’. Rzadki typ albo coś, na co nie wystarczy standardowy sprzęt W Corp.: ‘Tłok’. Zagrożenie na miarę Fiksera 1. stopnia albo podobne: ‘Odwołanie’. Następnej strony nie musisz wkuwać. ‘Wykolejenie’ to taki psi bajzel, z którym my, agenci porządkowi, sobie nie poradzimy.
69. [Kwestia głosowa [neglect_10713_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=neglect_10713_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
70. [Kwestia głosowa [neglect_10713_1] (Idle)] 날씨가 맑았다…  일이 늦게 끝났다… 집에 돌아가면 워프 열차는 타지 말라고 편… 우와악! 너, 언제부터 보고 있었냐!?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=neglect_10713_1].dlg
   limit: do 200 znaków
   EN: The weather was clear... Work ended late... Don't ever take the WARP Train—once I'm home, I should write a lett... Oi! How long've you been standin' there?
   PL: Pogoda była ładna… Robota skończyła się późno… Trzeba napisać do domu, żeby nie jeździli pociągami Warp, w liś… Uaaa! Ty! Od kiedy się gapisz?!
71. [Kwestia głosowa [gacksung_10713_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=gacksung_10713_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
72. [Kwestia głosowa [gacksung_10713_1] (Uptying)] 다른 칸까지 물러나 있어. 이새끼… 부정 승차자다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=gacksung_10713_1].dlg
   limit: do 120 znaków
   EN: Back off to the other compartment... This bastard's a stowaway.
   PL: Przejdźcie do innego wagonu. Ten gnój… to gapowicz.
73. [Kwestia głosowa [formation_10713_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=formation_10713_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
74. [Kwestia głosowa [formation_10713_1] (Deployment)] 컨제스천 클리닝 아머. 장비 장착까지 앞으로 1분…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=formation_10713_1].dlg
   limit: do 120 znaków
   EN: Congestion Cleaning Armour. Estimated time until deployment: 1 minute...
   PL: Congestion Cleaning Armor. Do założenia sprzętu jeszcze minuta…
75. [Kwestia głosowa [battleentry_10713_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battleentry_10713_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
76. [Kwestia głosowa [battleentry_10713_1] (Stage Entry)] 열차 상태 확인.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battleentry_10713_1].dlg
   limit: do 120 znaków
   EN: Assessing train status.
   PL: Sprawdzam stan pociągu.
77. [Kwestia głosowa [battle_select_10713_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_select_10713_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
78. [Kwestia głosowa [battle_select_10713_1] (Viewed in Battle)] 정리 정돈은 신입들 맡겨. 나는… 혼잡 칸으로 간다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_select_10713_1].dlg
   limit: do 120 znaków
   EN: Leave the cleanup to the newbies. I'm off to the Congested compartment.
   PL: Sprzątanie zostaw świeżakom. Ja idę… do wagonu z tłokiem.
79. [Kwestia głosowa [battle_endcommand_10713_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_endcommand_10713_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
80. [Kwestia głosowa [battle_endcommand_10713_1] (Commencing Attack)] 아머 시동 체크.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_endcommand_10713_1].dlg
   limit: do 120 znaków
   EN: Confirming armour activation.
   PL: Kontrola rozruchu pancerza.
81. [Kwestia głosowa [battle_enemy_break_10713_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_enemy_break_10713_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
82. [Kwestia głosowa [battle_enemy_break_10713_1] (Enemy Stagger)] 얌전히 앉아있어라…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_enemy_break_10713_1].dlg
   limit: do 120 znaków
   EN: Now sit there nice and quiet...
   PL: Siedź grzecznie…
83. [Kwestia głosowa [battle_break_10713_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_break_10713_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
84. [Kwestia głosowa [battle_break_10713_1] (Staggered)] 큭…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_break_10713_1].dlg
   limit: do 120 znaków
   EN: Gah...
   PL: Kh…
85. [Kwestia głosowa [battle_kill_10713_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_kill_10713_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
86. [Kwestia głosowa [battle_kill_10713_1] (Enemy Killed)] …운행 끝났으니까!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_kill_10713_1].dlg
   limit: do 120 znaków
   EN: ... Train's done operatin', that's what!
   PL: …Bo kurs się skończył!
87. [Kwestia głosowa [battle_dead_10713_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_dead_10713_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
88. [Kwestia głosowa [battle_dead_10713_1] (Death)] …여기서 종착인가.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_dead_10713_1].dlg
   limit: do 120 znaków
   EN: ... So this is the last stop.
   PL: …To tu stacja końcowa?
89. [Kwestia głosowa [choice_success_p_10713_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=choice_success_p_10713_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
90. [Kwestia głosowa [choice_success_p_10713_2] (Check Passed)] 됐지? 이런 건 신입 때 질리도록 해봤거든.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=choice_success_p_10713_2].dlg
   limit: do 120 znaków
   EN: There we are. Had my fill of this shite ages ago when I first joined.
   PL: No i już. Jako świeżak robiłem to do znudzenia.
91. [Kwestia głosowa [choice_fail_n_10713_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=choice_fail_n_10713_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
92. [Kwestia głosowa [choice_fail_n_10713_1] (Check Failed)] 야. 나는 매뉴얼대로 했다?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=choice_fail_n_10713_1].dlg
   limit: do 120 znaków
   EN: Oi, I did it just like the manual said, all right?
   PL: Ej. Ja zrobiłem wszystko zgodnie z regulaminem, jasne?
93. [Kwestia głosowa [battle_clear_10713_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_clear_10713_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
94. [Kwestia głosowa [battle_clear_10713_1] (Victory Cry)] 후우… 쇼트 났나. 과충전을 많이 했더니… 이거 안 움직이네. 야, 정리하는 김에 나도 좀 밖에 끌고 가줘라.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_clear_10713_1].dlg
   limit: do 200 znaków
   EN: Whew... Short-circuited, huh. Too many overcharges would do that, I s'pose... This thing's not movin'. Oi, drag me out of here if you're done cleanin' up.
   PL: Fuu… Zwarcie? Za dużo przeładowań… i nie chce się ruszyć. Ej, jak już sprzątasz, to mnie też wywlecz na zewnątrz.
95. [Kwestia głosowa [battle_clear_ex_10713_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_clear_ex_10713_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
96. [Kwestia głosowa [battle_clear_ex_10713_1] (Extra Conditions Fulfilled)] …정리 끝. 파편이 꽤 멀리까지 튀어서 정리하기 힘들겠지만… 너희가 이해해라.\n힘 조절이 될 만한 놈이었으면, 내가 오지도 않았을 테니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_clear_ex_10713_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Cleanup's done. Some of the bits splattered pretty far, so it's goin' to be a pain to tidy up... but just deal with it. I don't get called in for bastards I can go easy on.
   PL: …Sprzątanie skończone. Kawałki rozprysły się dość daleko, więc będzie ciężko posprzątać… ale zrozumcie.\nGdyby się dało przy nim hamować siłę, w ogóle by mnie tu nie wzywali.
97. [Kwestia głosowa [battle_defeat_10713_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_defeat_10713_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
98. [Kwestia głosowa [battle_defeat_10713_1] (Defeat Wail)] 젠장, 이건 정리 요원들로 해결될 일이 아니잖아…\n큭, R사든 협회든 당장 연락하라 그래! 이러다간 여기 있는 사람 전부…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_WCorp_10713.json :: dataList[id=battle_defeat_10713_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Darn it, this isn't the sort of issue that Cleanup Agents can deal with... Ngh! R Corp. or Fixer Association—just reach out to whoever you can! At this rate, everyone here's goin' to be...
   PL: Cholera, z tym agenci porządkowi sobie nie poradzą…\nKh, każcie natychmiast dzwonić do R Corp. albo do Stowarzyszenia! Inaczej wszyscy tutaj…

## [000] Heishou Pack - You Branch Adept — Heathcliff — 흑수 - 유 필두
- ID Tożsamości: `10714` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 92 · szybkość: 3–6 / 3–7 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Rupture, Burn

99. [Karta Tożsamości — tytuł] 흑수 - 유 필두
   źródło: Personalities.json :: dataList[id=10714].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heishou Pack -\nYou Branch Adept
   PL: Wataha Heishou -\nPrzodownik Gałęzi You
100. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities.json :: dataList[id=10714].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities.json :: dataList[id=10714].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Karta Tożsamości — opis] 히스클리프의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10714].desc
   limit: do 120 znaków
   EN: Heathcliff’s 14th Identity
   PL: Czternasta Tożsamość Heathcliffa
103. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 쪼아먹는다
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=1].name ; dataList[id=1071401].levelList[level=2].name ; dataList[id=1071401].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 2 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Peck 'em
   PL: Wydziobię
104. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartDuel], [Combustion]
   znaczenie tagów: [StartDuel] = [합 시작 시] / [Clash Start]; [Combustion] = 화상 / Burn
   EN: [StartDuel] Apply 1 [Combustion] and +1 [Combustion] Count to target and self
   PL: [StartDuel] Nakłada na cel i siebie: [Combustion] 1, [Combustion] (licznik +1)
105. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1071401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1071401].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071401].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
107. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1</style>\n[StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Burst], [StartDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [StartDuel] = [합 시작 시] / [Clash Start]
   EN: <style="highlight">[WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1</style>\n[StartDuel] Apply 1 [Combustion] and +1 [Combustion] Count to target and self
   PL: <style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1</style>\n[StartDuel] Nakłada na cel i siebie: [Combustion] 1, [Combustion] (licznik +1)
108. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [Combustion] 10당, 합 위력 +1 (최대 2)</style>\n[StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Burst], [StartDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1\n<style="highlight">[WhenUse] Clash Power +1 for every 10 [Combustion] on self (max 2)</style>\n[StartDuel] Apply 1 [Combustion] and +1 [Combustion] Count to target and self
   PL: [WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1\n<style="highlight">[WhenUse] Za każde 10 pkt efektu [Combustion] na sobie: siła starcia +1 (maks. 2)</style>\n[StartDuel] Nakłada na cel i siebie: [Combustion] 1, [Combustion] (licznik +1)
109. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071401].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttackHead] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttackHead] Nakłada: [Burst] (licznik +1)</style>
110. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 발톱으로 찢어주지
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].name ; dataList[id=1071402].levelList[level=2].name ; dataList[id=1071402].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Mutilating Talons
   PL: Rozszarpię Szponami
111. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1071402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1071402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1071402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 얻음, 자신의 [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1071402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Gain 3 [Combustion] and +1 [Combustion] Count
   PL: [OnSucceedAttack] Zyskuje: [Combustion] 3, [Combustion] (licznik +1)
115. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1071402].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [ChickenStance]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]
   EN: [OnSucceedAttackHead] If this unit has [ChickenStance], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttackHead] Jeśli ma efekt [ChickenStance] lub obecne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)
116. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1</style>\n[StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=2].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [Combustion] 10당, 합 위력 +1 (최대 2)</style>\n[StartDuel] 대상과 자신에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=4].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Combustion] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttackHead] Inflict +1 [Combustion] Count</style>
   PL: <style="highlight">[OnSucceedAttackHead] Nakłada: [Combustion] (licznik +1)</style>
119. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Combustion] x2)% 만큼 분노 피해 (최대 20%)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Deal (([Combustion] on self x 2)% of this Coin's final damage) Wrath damage (max 20%)</style>
   PL: <style="highlight">[OnSucceedAttack] Obrażenia od Gniewu równe (efekt [Combustion] na sobie x 2)% końcowych obrażeń tej monety (maks. 20%)</style>
121. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttackHead] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071402].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 혈염난무[血炎亂舞]
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].name ; dataList[id=1071403].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Bloodflame Massacre [血炎亂舞]
   PL: Rzeź Krwawego Płomienia
123. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WideAreaRampage]\n[StartBattle] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면 모든 코인이 [SuperCoin]으로 변경됨\n[BeforeUse] [ChickenFightlust]이 20이면, '혈천하계무난도'로 발동됨\n[WhenUse] [ChickenStance] 3 얻음\n[EndSkill] 자신의 [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [StartBattle], [ChickenStance], [SuperCoin], [BeforeUse], [ChickenFightlust], [WhenUse], [EndSkill], [Combustion]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [StartBattle] = [전투 시작시] / [Combat Start]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BeforeUse] = [사용전] / [Before Use]; [ChickenFightlust] = 혈투본능 / Battleblood Instinct; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [WideAreaRampage]\n[StartBattle] If this unit has [ChickenStance], or if this unit has less than 50% HP, convert all Coins to [SuperCoin]s\n[BeforeUse] At 20 [ChickenFightlust], activate 'Rooster's Rampaging Blades Under the Ensanguined Heaven' instead\n[WhenUse] Gain 3 [ChickenStance]\n[EndSkill] Gain +2 [Combustion] Count
   PL: [WideAreaRampage]\n[StartBattle] Jeśli ma efekt [ChickenStance] lub obecne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [SuperCoin]\n[BeforeUse] Jeśli [ChickenFightlust] wynosi 20, aktywuje się jako ‘Szaleńcze Ostrza Koguta pod Skrwawionym Niebem’\n[WhenUse] Zyskuje: [ChickenStance] 3\n[EndSkill] Zyskuje: [Combustion] (licznik +2)
124. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1071403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Apply 2 [Combustion] to target and self
   PL: [OnSucceedAttack] Nakłada na cel i siebie: [Combustion] 2
125. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 자신의 현재 체력이 50% 이상이면, 자신의 [Combustion] 위력만큼 [Combustion] 피해를 받음
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1071403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttackHead] At 50%+ HP, take [Combustion] damage by [Combustion] Potency on self
   PL: [OnSucceedAttackHead] Jeśli obecne HP wynosi co najmniej 50%, otrzymuje obrażenia od efektu [Combustion] równe mocy efektu [Combustion] na sobie
126. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1071403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttackHead] 자신의 현재 체력이 50% 이상이면, 자신의 [Combustion] 위력만큼 [Combustion] 피해를 받음
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1071403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1071403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttackHead] 자신의 현재 체력이 50% 이상이면, 자신의 [Combustion] 위력만큼 [Combustion] 피해를 받음
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1071403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1071403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
131. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">자신의 [Combustion] 1당, 피해량 +1.5% (최대 30%)</style>\n[StartBattle] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면 모든 코인이 [SuperCoin]으로 변경됨\n[BeforeUse] [ChickenFightlust]이 20이면, '혈천하계무난도'로 발동됨\n[WhenUse] [ChickenStance] 3 얻음\n<style="highlight">[WhenUse] 메인 타겟의 [Combustion]과 [Burst]의 합 6당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 잃은 체력 20%당 합 위력 +1 (최대 3)</style>\n[EndSkill] 자신의 [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [Combustion], [StartBattle], [ChickenStance], [SuperCoin], [BeforeUse], [ChickenFightlust], [WhenUse], [Burst], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [StartBattle] = [전투 시작시] / [Combat Start]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BeforeUse] = [사용전] / [Before Use]; [ChickenFightlust] = 혈투본능 / Battleblood Instinct; [WhenUse] = [사용시] / [On Use] …
   EN: [WideAreaRampage]\n<style="highlight">Deal +1.5% damage for every [Combustion] on self (max 30%)</style>\n[StartBattle] If this unit has [ChickenStance], or if this unit has less than 50% HP, convert all Coins to [SuperCoin]s\n[BeforeUse] At 20 [ChickenFightlust], activate 'Rooster's Rampaging Blades Under the Ensanguined Heaven' instead\n[WhenUse] Gain 3 [ChickenStance]\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Burst]) on the main target (max 2)\n[WhenUse] Clash Power +1 for every 20% missing HP on self (max 3)</style>\n[EndSkill] Gain +2 [Combustion] Count
   PL: [WideAreaRampage]\n<style="highlight">Obrażenia +1,5% za każdy punkt efektu [Combustion] na sobie (maks. 30%)</style>\n[StartBattle] Jeśli ma efekt [ChickenStance] lub obecne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [SuperCoin]\n[BeforeUse] Jeśli [ChickenFightlust] wynosi 20, aktywuje się jako ‘Szaleńcze Ostrza Koguta pod Skrwawionym Niebem’\n[WhenUse] Zyskuje: [ChickenStance] 3\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Burst] głównego celu: moc monety +1 (maks. 2)\n[WhenUse] Za każde 20% utraconego HP: siła starcia +1 (maks. 3)</style>\n[EndSkill] Zyskuje: [Combustion] (licznik +2)
132. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Combustion] + 메인 타겟의 [Combustion])%만큼 모든 공격 대상에게 탐식 피해 (최대 20%)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Deal (([Combustion] on self + [Combustion] on the main target)% of this Coin's final damage) Gluttony damage against all targets (max 20%)</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje wszystkim celom ataku obrażenia od Obżarstwa równe (efekt [Combustion] na sobie + efekt [Combustion] głównego celu)% końcowych obrażeń tej monety (maks. 20%)</style>
133. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 혈천하계무난도[血天下鷄舞亂刀]
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].name ; dataList[id=1071405].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 90 znaków
   EN: Rooster's Rampaging Blades Under the Ensanguined Heaven [血天下鷄舞亂刀]
   PL: Szaleńcze Ostrza Koguta pod Skrwawionym Niebem
134. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WideAreaRampage]\n[WhenUse] [ChickenStance] 3 얻음\n[WinDuel] [Combustion] 10 얻음\n[EndSkill] [ChickenFightlust] 모두 소모\n[EndSkill] 자신의 [Combustion]이 20 초과했으면, 초과한 [Combustion]에서 최대 25 소모하여 최대 체력의 (소모한 [Combustion] x 2)%만큼 체력 회복
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [WhenUse], [ChickenStance], [WinDuel], [Combustion], [EndSkill], [ChickenFightlust]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn; [EndSkill] = [공격 종료시] / [Attack End]; [ChickenFightlust] = 혈투본능 / Battleblood Instinct
   EN: [WideAreaRampage]\n[WhenUse] Gain 3 [ChickenStance]\n[WinDuel] Gain 10 [Combustion]\n[EndSkill] Consume all [ChickenFightlust]\n[EndSkill] At more than 20 [Combustion], consume up to 25 excess [Combustion] and heal ([Combustion] consumed x 2)% HP
   PL: [WideAreaRampage]\n[WhenUse] Zyskuje: [ChickenStance] 3\n[WinDuel] Zyskuje: [Combustion] 10\n[EndSkill] Zużywa całość: [ChickenFightlust]\n[EndSkill] Jeśli [Combustion] na sobie przekracza 20, zużywa do 25 pkt nadwyżki efektu [Combustion] i odzyskuje HP równe (zużyta wartość efektu [Combustion] x 2)% maks. HP
135. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1071405].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1071405].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
137. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1071405].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1071405].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
139. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1071405].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1071405].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1071405].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1071405].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
143. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 자신에게 [Combustion]이 20 이상 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1071405].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] If this unit has 20+ [Combustion], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli [Combustion] na sobie wynosi co najmniej 20 lub obecne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)
144. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">자신의 [Combustion] 1당, 피해량 +3% (최대 60%)\n대상과 자신의 잃은 체력 합 2%당 피해량 +1% (최대 50%)</style>\n[WhenUse] [ChickenStance] 3 얻음\n<style="highlight">[WhenUse] 메인 타겟의 [Combustion]과 [Burst]의 합 6당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 잃은 체력 20%당 합 위력 +1 (최대 3)</style>\n[WinDuel] [Combustion] 10 얻음\n[EndSkill] [ChickenFightlust] 모두 소모\n[EndSkill] 자신의 [Combustion]이 20 초과했으면, 초과한 [Combustion]에서 최대 25 소모하여 최대 체력의 (소모한 [Combustion] x 2)%만큼 체력 회복
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=4].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [Combustion], [WhenUse], [ChickenStance], [Burst], [WinDuel], [EndSkill], [ChickenFightlust]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [Combustion] = 화상 / Burn; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]; [EndSkill] = [공격 종료시] / [Attack End]; [ChickenFightlust] = 혈투본능 / Battleblood Instinct
   EN: [WideAreaRampage]\n<style="highlight">Deal +3% damage for every [Combustion] on self (max 60%)\nDeal +1% damage for every 2% (missing HP percentage on target + missing HP percentage on self) (max 50%)</style>\n[WhenUse] Gain 3 [ChickenStance]\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Burst]) on the main target (max 2)\n[WhenUse] Clash Power +1 for every 20% missing HP on self (max 3)</style>\n[WinDuel] Gain 10 [Combustion]\n[EndSkill] Consume all [ChickenFightlust]\n[EndSkill] At more than 20 [Combustion], consume up to 25 excess [Combustion] and heal ([Combustion] consumed x 2)% HP
   PL: [WideAreaRampage]\n<style="highlight">Obrażenia +3% za każdy punkt efektu [Combustion] na sobie (maks. 60%)\nObrażenia +1% za każde 2% łącznie utraconego HP celu i własnego (maks. 50%)</style>\n[WhenUse] Zyskuje: [ChickenStance] 3\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Burst] głównego celu: moc monety +1 (maks. 2)\n[WhenUse] Za każde 20% utraconego HP: siła starcia +1 (maks. 3)</style>\n[WinDuel] Zyskuje: [Combustion] 10\n[EndSkill] Zużywa całość: [ChickenFightlust]\n[EndSkill] Jeśli [Combustion] na sobie przekracza 20, zużywa do 25 pkt nadwyżki efektu [Combustion] i odzyskuje HP równe (zużyta wartość efektu [Combustion] x 2)% maks. HP
145. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 4 — opis] <style="highlight">[OnSucceedAttack] 이 코인의 최종 피해량 20%만큼 모든 공격 대상에게 분노 피해를 줌\n- 마지막에 사용하는 코인이면, 해당 피해량만큼 체력 회복</style>
   źródło: Skills_personality-07.json :: dataList[id=1071405].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Deal (20% of this Coin's final damage) Wrath damage against all targets\n- If this is the final Coin, heal HP by the amount of damage the above effect dealt</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje wszystkim celom ataku obrażenia od Gniewu równe 20% końcowych obrażeń tej monety\n- Jeśli to ostatnia użyta moneta, odzyskuje HP równe tym obrażeniom</style>
146. [Obrona (ulepszenia 1,4) — nazwa] 먹잇감이군
   źródło: Skills_personality-07.json :: dataList[id=1071404].levelList[level=1].name ; dataList[id=1071404].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: More Grub for Us
   PL: Więcej żarcia
147. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [ChickenStance] 3 얻음\n[WhenUse] 자신에게 [ChickenStance]이 있으면, 코인 위력 +1\n[StartDuel] 자신의 [Combustion] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071404].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [ChickenStance], [StartDuel], [Combustion]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [StartDuel] = [합 시작 시] / [Clash Start]; [Combustion] = 화상 / Burn
   EN: [DuelCounter]\n[WhenUse] Gain 3 [ChickenStance] next turn\n[WhenUse] If this unit has [ChickenStance], Coin Power +1\n[StartDuel] Gain +3 [Combustion] Count (once per turn)
   PL: [DuelCounter]\n[WhenUse] Zyskuje na następną turę: [ChickenStance] 3\n[WhenUse] Jeśli ma efekt [ChickenStance]: moc monety +1\n[StartDuel] Zyskuje: [Combustion] (licznik +3) (1 raz na turę)
148. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071404].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1071404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
149. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071404].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1071404].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [ChickenStance] 3 얻음\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 10 이상이면, 기본 위력 +1</style>\n[WhenUse] 자신에게 [ChickenStance]이 있으면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 3%당, 이 스킬 피해량 +1% (최대 30%)</style>\n[StartDuel] 자신의 [Combustion] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071404].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [WhenUse], [ChickenStance], [Combustion], [Burst], [StartDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [StartDuel] = [합 시작 시] / [Clash Start]
   EN: [DuelCounter]\n[WhenUse] Gain 3 [ChickenStance] next turn\n<style="highlight">[WhenUse] If target has 10+ ([Combustion] + [Burst]), Base Power +1</style>\n[WhenUse] If this unit has [ChickenStance], Coin Power +1\n<style="highlight">[WhenUse] This Skill deals +1% damage for every 3% HP this unit cumulatively lost in this Encounter (max 30%)</style>\n[StartDuel] Gain +3 [Combustion] Count (once per turn)
   PL: [DuelCounter]\n[WhenUse] Zyskuje na następną turę: [ChickenStance] 3\n<style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 10: moc bazowa +1</style>\n[WhenUse] Jeśli ma efekt [ChickenStance]: moc monety +1\n<style="highlight">[WhenUse] Za każde 3% łącznie utraconego w tej walce HP: obrażenia tej umiejętności +1% (maks. 30%)</style>\n[StartDuel] Zyskuje: [Combustion] (licznik +3) (1 raz na turę)
151. [Pasywka bojowa (od ulepszenia 1) — nazwa] 투계
   źródło: Passives.json :: dataList[id=1071402].name
   limit: do 40 znaków
   EN: Gamefowl
   PL: Kogut Bojowy
152. [Pasywka bojowa (od ulepszenia 1) — opis] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 자신의 기본 스킬로 공격 적중 시 해당 적에게 가한 탐식 피해의 5%만큼 분노 피해를 줌\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n\n대기 해제 또는 복귀로 등장한 턴에 [ChickenStance] 3, [Combustion] 횟수 3 얻음
   źródło: Passives.json :: dataList[id=1071402].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouCombo], [HeishouComboCountHonglu], [Combustion], [ChickenStance]
   znaczenie tagów: [HeishouCombo] = 존명 / Exalted Command; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [Combustion] = 화상 / Burn; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- On Hit using this unit's Base Skill: Deal 5% of Gluttony damage dealt as Wrath damage\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage.\n\nGain 3 [ChickenStance] and +3 [Combustion] Count in the same turn it Substitutes or Returns in.
   PL: Gdy [HeishouCombo] aktywuje się z Władcą Hongyuan Hong Lu, ten zyskuje poniższy efekt jako [HeishouComboCountHonglu]\n- Przy trafieniu podstawową umiejętnością zadaje temu wrogowi obrażenia od Gniewu równe 5% zadanych mu obrażeń od Obżarstwa\n\nObrażenia od efektu [Combustion] nie wywołują przełamania ani nie obniżają HP poniżej 1\n\nW turze wejścia z rezerwy lub powrotu na pole walki zyskuje: [ChickenStance] 3, [Combustion] (licznik +3)
153. [Pasywka bojowa (od ulepszenia 1) — nazwa] 염조불사전[炎鳥不死戰]
   źródło: Passives.json :: dataList[id=1071403].name
   limit: do 60 znaków
   EN: Flame Rooster's Death Defiance [炎鳥不死戰]
   PL: Nieśmiertelny Bój Płomiennego Koguta
154. [Pasywka bojowa (od ulepszenia 1) — opis] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 해당 턴 동안 체력이 1로 유지됨\n이후 다음 턴 시작 시 자신의 최대 체력의 (20 + 자신의 [Combustion])%만큼 체력 회복 후 자신의 [Combustion] 소멸 (최대 49%, 전투 당 1회)
   źródło: Passives.json :: dataList[id=1071403].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: In this Encounter, when this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn.\nThen, at the next Turn Start, heal (20 + [Combustion] on self)% HP, and remove all [Combustion] on self (max 49%; once per Encounter)
   PL: Gdy w tej walce obrażenia miałyby sprowadzić HP do 0, nie przyjmuje ich, a HP utrzymuje się na 1 do końca tej tury\nPotem na początku następnej tury odzyskuje HP równe (20 + efekt [Combustion] na sobie)% maks. HP, a [Combustion] na sobie znika (maks. 49%, 1 raz na walkę)
155. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 불사 발동
   źródło: Passives.json :: dataList[id=1071403].summary
   limit: do 120 znaków
   EN: Defy death
   PL: Aktywuje nieśmiertelność
156. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — nazwa] 맞부딪치는 혈투
   źródło: Passives.json :: dataList[id=1071401].name
   limit: do 40 znaków
   EN: Bloody Storm of Blades
   PL: Krwawa Burza Ostrzy
157. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — opis] 전투 시작시 자신의 잃은 체력 20%당 공격 레벨 증가, 방어 레벨 증가 1 얻음 (최대 3)\n\n아래의 조건 만족 시 [ChickenFightlust] 얻음 (턴당 최대 10)\n- 합 시작 시 3 얻음\n- 기본 공격 스킬 적중시 또는 자신이 [Combustion] 피해를 받을 때 1 얻음\n자신의 현재 체력이 50% 미만이면, 추가 1 얻음\n- 적 처치 시 5 얻음
   źródło: Passives.json :: dataList[id=1071401].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [ChickenFightlust], [Combustion]
   znaczenie tagów: [ChickenFightlust] = 혈투본능 / Battleblood Instinct; [Combustion] = 화상 / Burn
   EN: Combat Start: gain 1 Offense Level Up and 1 Defense Level Up for every 20% missing HP on self (max 3)\n\nGain [ChickenFightlust] when meeting one of the following conditions: (10 per turn)\n- Gain 3 at Clash Start\n- Gain 1 when this unit hits with a Base Attack Skill or when this unit takes [Combustion] damage\nAt less than 50% HP, gain 1 more [ChickenFightlust]\n- Gain 5 On Kill
   PL: Na początku walki za każde 20% utraconego HP zyskuje Wzrost Poziomu Ataku i Wzrost Poziomu Obrony 1 (maks. 3)\n\nPo spełnieniu poniższych warunków zyskuje: [ChickenFightlust] (maks. 10 na turę)\n- Na początku starcia: 3\n- Przy trafieniu podstawową umiejętnością ataku lub przy obrażeniach od efektu [Combustion]: 1\nJeśli obecne HP jest poniżej 50%, dodatkowo 1\n- Po zabiciu wroga: 5
158. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — podsumowanie] [ChickenFightlust] 얻음.
   źródło: Passives.json :: dataList[id=1071401].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChickenFightlust]
   znaczenie tagów: [ChickenFightlust] = 혈투본능 / Battleblood Instinct
   EN: Gain [ChickenFightlust]
   PL: Zyskuje: [ChickenFightlust].
159. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Glut.) — nazwa] 배수의 진
   źródło: Passives.json :: dataList[id=1071421].name
   limit: do 40 znaków
   EN: Backed Against a River
   PL: Plecami do Rzeki
160. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Glut.) — opis] 턴 종료 시 체력 비율이 가장 낮은 아군 1명의 현재 체력이 최대 체력의 50% 미만이라면, 다음 턴에 [ParryingResultUp] 1 얻음
   źródło: Passives.json :: dataList[id=1071421].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn End: if an ally with the lowest current HP percentage has less than 50% HP, that unit gains 1 [ParryingResultUp] next turn
   PL: Jeśli na koniec tury 1 sojusznik z najniższym procentem HP ma poniżej 50% maks. HP, zyskuje na następną turę: [ParryingResultUp] 1
161. [Kwestia głosowa [get_10714_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=get_10714_1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Kwestia głosowa [get_10714_1] (Identity Acquisition)] 크으으…! 마침내 허락이 떨어졌다! 투계, 전부 발톱을 꺼내! 오늘 밤은 질리도록 싸워재낀다! 모래판에 모이가 남지 않을 때까지…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=get_10714_1].dlg
   limit: do 210 znaków
   EN: Yesss...! Finally! Listen up, gamefowls! Get your talons out! We'll be fightin' the night away tonight, 'till there's no more feed left on the sand circle...!
   PL: Kchhh…! Wreszcie pozwolenie! Koguty, pazury na wierzch! Dzisiaj bijemy się do upadłego! Aż na piachu areny nie zostanie ani ziarnko…!
163. [Kwestia głosowa [lobby_morning_10714_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_morning_10714_1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Kwestia głosowa [lobby_morning_10714_1] (Morning Greeting)] 평생 우리 모가지를 비틀어 봐라. 그런다고 해가 안 뜰 것 같냐? 아무리 발버둥 쳐도 너희는 죽는 거야. 아침이 오는 것처럼 당연한 일이라고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_morning_10714_1].dlg
   limit: do 290 znaków
   EN: Go ahead, kill us, break our necks one after another... But believe me, no matter how much you struggle, you'll be dead as shite when we're through with you. I promise you, that's as sure as the break of dawn every morning.
   PL: Skręcajcie nam karki choćby całe życie. Myślicie, że przez to słońce nie wzejdzie? Choćbyście się nie wiem jak szarpali, zginiecie. To tak pewne jak to, że przyjdzie ranek.
165. [Kwestia głosowa [lobby_noon_10714_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_noon_10714_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
166. [Kwestia głosowa [lobby_noon_10714_1] (Afternoon Greeting)] 다음은… 너랑, 너. 매번 하던 것 처럼 점심밥은 대련해서 이긴 놈만 먹는다. 알았냐?\n…아. 저번처럼 마지막까지 남은 놈은 나랑 붙는다. 나도 재미 봐야지. 밥은 져도 줄테니까 억울해 할 거 없다고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_noon_10714_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Right-o. Next up is between... you, and you there. Only the winner of the spar gets to lunch; same rule as always.\n... Ah, and like last time, the last one standin' gets to go a round with me. C'mon, I've got to indulge a little too, don't I? Don't fret, you'll get your feed even if you lose against me.
   PL: Następni… ty i ty. Jak zawsze: obiad je tylko ten, kto wygra sparing. Jasne?\n…A. Jak ostatnio, kto zostanie na końcu, bije się ze mną. Ja też chcę się zabawić. Obiad dostaniesz, nawet jak przegrasz, więc nie ma co się żalić.
167. [Kwestia głosowa [lobby_night_10714_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_night_10714_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Kwestia głosowa [lobby_night_10714_1] (Evening Greeting)] …으음. 어, 왔냐. 어두워지면 자꾸 졸려진단 말이지. 어디서 거하게 홰라도 치면 머리에 피가 확 쏠려서 잠도 깨는데.\n필두 씩이나 되어서 모양 빠지게 이러고 대기나 하고 있어야 하냐… 살짝… 열 받네…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=lobby_night_10714_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Mmh. Oi, alright? Can't help but crave a kip when it gets dark like this. Need to get some blood pumpin' in my brain, thrash my wings with abandon...\nIt ain't right to leave an Adept like myself sittin' on his arse, waiting around all day... This shite really narks me, mate...
   PL: …Mmm. O, jesteś. Jak się ściemnia, ciągle mi się chce spać. Gdyby tak gdzieś porządnie załopotać skrzydłami, krew uderzyłaby do łba i od razu bym się rozbudził.\nŻeby przodownik musiał tak żałośnie tu sterczeć i czekać… Trochę… mnie to wkurza…
169. [Kwestia głosowa [smalltalk_10714_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Kwestia głosowa [smalltalk_10714_1] (Chatter #1)] 가끔… 옛날 생각을 해. 내가 어쩌다가 흑수가 되겠다고 생각했던가. 그 중에서는 왜 유환을 골랐던가… 그런거.\n분명 출세하고 싶었던 것 같은데… 뭐, 닭대가리들 위에 섰으니 출세라면 출센가.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I reminisce about some things from time to time. What drove me to become a Heishou? And why the You branch, of all things...? You know, questions like those.\nSomethin' must've driven me to pursue merit, to become a man of quality... Well, I 'spose lordin' over the chickens is a kind of success too, when you really get down to it.
   PL: Czasem… myślę o dawnych czasach. Jak to się stało, że postanowiłem zostać Heishou. Czemu z nich wszystkich wybrałem pigułkę You… takie tam.\nPewnie chciałem się wybić… No, skoro stanąłem nad kurzymi móżdżkami, to chyba się wybiłem.
171. [Kwestia głosowa [smalltalk_10714_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_2].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Kwestia głosowa [smalltalk_10714_2] (Chatter #2)] 우리는 단순해. 닭장 문 열어주고 모래판 딱 깔아주면 누구 하나 뒤질 때까지 처 싸우는 거. 필두라는 것도 별거 없지. 내가 그냥 거기서 제일 잘 싸웠어. 안 뒤졌고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_2].dlg
   limit: do 350 znaków
   EN: We ain't complicated. Let us out of our cages, make a nice sand circle for us to go absolutely bonkers over... and we'll fight until someone drops. There ain't anything special about bein' an Adept, either—I just happened to be the best gamefowl out of 'em all. And survived.
   PL: My jesteśmy prości. Otworzyć drzwi kurnika, wysypać piach na arenę i bić się, aż ktoś zdechnie. Przodownik to też nic wielkiego. Po prostu biłem się tam najlepiej. I nie zdechłem.
173. [Kwestia głosowa [smalltalk_10714_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_3].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [Kwestia głosowa [smalltalk_10714_3] (Chatter #3)] 유환은 사람을 싸우고 싶어서 미치게 만드는게 부작용이라, 가끔 통제가 안되어서 명령도 없이 울어 재끼는 놈들이 나오곤 하거든. 근데 그 할범들은 환을 더 고치려고 하지도 않아.\n무슨 말인지 알겠어? 애초에 물량빨로 싸우는 놈들이니, 갖다 쓰고 잃은 만큼 채우면 그만이라는 거야. 어차피 금방 망가질 거, 고치는 노력이 필요하냐 이거지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_3].dlg
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You Bolus has this side effect of turnin' people into battle-crazed lunatics. It affects some of us more than it does others, making 'em berserk out without an explicit order to do so. But those bloody geezers don't even try to upgrade the Bolus.\nSee what I'm on about? To them, we're fodder; they're just happy throwin' us to the grinder and refilling our numbers when the deed's done. "Might as well keep this shite broken if it'll break soon after fixin' it anyway" kinda attitude, know what I mean?
   PL: Skutek uboczny pigułki You jest taki, że człowiek wariuje z chęci bitki, więc czasem trafia się taki, co wymknie się spod kontroli i pieje bez rozkazu. A te stare dziady nawet nie próbują poprawić pigułki.\nŁapiesz, o co chodzi? Od początku walczymy ilością, więc wystarczy zużyć i uzupełnić tyle, ile się straciło. Skoro i tak zaraz się popsujemy, po co się wysilać, żeby nas naprawiać.
175. [Kwestia głosowa [smalltalk_10714_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_4].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Kwestia głosowa [smalltalk_10714_4] (Post-Uptie Chat 1)] 아… 제법 잘 참고 있다고 생각했는데, 너희 토끼 새끼들… 우리 모래판에 멋대로 뛰어들어 온 건…\n토끼 꼬치로 만들어도 불만이 없다 이거지?!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_4].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah... and here I thought I'd manage to keep it cool all day today. Bloody rabbits—I'll take your intrusion into the sand circle as the invitation to make coney skewers out of all of you!
   PL: Ach… a myślałem, że całkiem nieźle się trzymam. Wy, zajęcze gnoje… że tak sobie wskakujecie na naszą arenę…\nTo znaczy, że nie macie nic przeciwko, żeby zrobić z was zajęcze szaszłyki?!
177. [Kwestia głosowa [smalltalk_10714_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_5].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Kwestia głosowa [smalltalk_10714_5] (Post-Uptie Chat 2)] 두놈, 여섯 놈…! 뭐야… 벌써 끝났어? 한번 홰를 치는 김에 좀 정신 없이 쪼아 먹으려고 했더니…!\n크으윽… 야, 너희 눈에 띄지 마. 저기 가서 쳐 싸워. 지금 상태면 홧김에 너희까지 쪼아먹겠으니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=smalltalk_10714_5].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 2 down... 6 down...! Huh... is that it? Bollocks, and here I thought I'd get to really thrash my wings and peck some vermin today.\nNngh... oi, you lot. Get out of my sight and take your fight elsewhere. Piss me off and I'll peck you, too.
   PL: Dwóch, sześciu…! Co jest… już koniec? A chciałem, jak już łopoczę skrzydłami, na całego się nadziobać…!\nKkhhh… ej, nie pokazujcie mi się na oczy. Idźcie się tłuc tam. W tym stanie ze złości wydziobię i was.
179. [Kwestia głosowa [neglect_10714_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=neglect_10714_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Kwestia głosowa [neglect_10714_1] (Idle)] 흐아암… 야, 가능하면 일 없을 때는 머리 비워라. 괜히 머리를 굴리니까 자꾸 쌈질하고 싶어지는 거야… 알겠냐?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=neglect_10714_1].dlg
   limit: do 180 znaków
   EN: *yawn* ... Oi, keep your heads nice and empty when we've got nothin' going on. It's that thinkin' that makes us want to brawl... yeah?
   PL: Uaaach… ej, jak nie ma roboty, to najlepiej mieć pusto w głowie. Jak się niepotrzebnie myśli, to człowieka ciągnie do bitki… Kapujesz?
181. [Kwestia głosowa [gacksung_10714_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=gacksung_10714_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Kwestia głosowa [gacksung_10714_1] (Uptying)] 동이 터도 우리가 닥치고 있다는 거에 감사해라… 계명은 오직, 재갈을 쥔 주군의 '울어라'하는 말 한 마디에 허락되니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=gacksung_10714_1].dlg
   limit: do 160 znaków
   EN: Learn to appreciate our silence in the morning, yeah? Roosters crow only when the lord holding our leash commands us to.
   PL: Ciesz się, że o świcie milczymy… Piać wolno nam tylko na jedno słowo pana z cuglami w ręku: ‘Piej’.
183. [Kwestia głosowa [formation_10714_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=formation_10714_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Kwestia głosowa [formation_10714_1] (Deployment)] 뭐야… 주군이, 부르셔?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=formation_10714_1].dlg
   limit: do 120 znaków
   EN: Whassit...? Oh, a calling from our lord?
   PL: Co jest… nasz pan wzywa?
185. [Kwestia głosowa [battleentry_10714_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battleentry_10714_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Kwestia głosowa [battleentry_10714_1] (Stage Entry)] 하… 배 좀 채울까!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battleentry_10714_1].dlg
   limit: do 120 znaków
   EN: Hah... Let's fill up!
   PL: Ha… to co, napełnimy brzuchy!
187. [Kwestia głosowa [battle_select_10714_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_select_10714_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Kwestia głosowa [battle_select_10714_1] (Viewed in Battle)] 옆에 서지 마. 죽여버린다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_select_10714_1].dlg
   limit: do 120 znaków
   EN: Sod off or die.
   PL: Nie stawaj obok. Zabiję.
189. [Kwestia głosowa [battle_endcommand_10714_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_endcommand_10714_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Kwestia głosowa [battle_endcommand_10714_1] (Commencing Attack)] 발톱 세워!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_endcommand_10714_1].dlg
   limit: do 120 znaków
   EN: Talons out!
   PL: Pazury w górę!
191. [Kwestia głosowa [battle_enemy_break_10714_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_enemy_break_10714_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Kwestia głosowa [battle_enemy_break_10714_1] (Enemy Stagger)] 뭐야, 쓰러져?! 맛대가리도 없는 새끼…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_enemy_break_10714_1].dlg
   limit: do 120 znaków
   EN: Wha, you're down already? That's a bit bland, innit?
   PL: Co, już leżysz?! Bez smaku, gnoju…
193. [Kwestia głosowa [battle_break_10714_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_break_10714_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Kwestia głosowa [battle_break_10714_1] (Staggered)] 키힉, 좋아. 재밌잖아!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_break_10714_1].dlg
   limit: do 120 znaków
   EN: Keheh, yes! I like that!
   PL: Khihi, dobra. Jest zabawa!
195. [Kwestia głosowa [battle_kill_10714_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_kill_10714_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Kwestia głosowa [battle_kill_10714_1] (Enemy Killed)] 한놈 쪼아 먹었다! 다음, 다음!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_kill_10714_1].dlg
   limit: do 120 znaków
   EN: Pecked 'em to death! Next! NEXT!
   PL: Jednego wydziobałem! Następny, następny!
197. [Kwestia głosowa [battle_dead_10714_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_dead_10714_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Kwestia głosowa [battle_dead_10714_1] (Death)] 하아… 오늘은 정신을… 너무 놨나. 뭐… 결국 이렇게 폐사할… 운명이었지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_dead_10714_1].dlg
   limit: do 140 znaków
   EN: Hah... I totally lost control, didn't I...? Well... I was always going to end up a carcass... anyway.
   PL: Haa… dziś chyba… za bardzo mi odbiło. No cóż… i tak było mi pisane… paść jak drób.
199. [Kwestia głosowa [choice_success_p_10714_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=choice_success_p_10714_2].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Kwestia głosowa [choice_success_p_10714_2] (Check Passed)] 간신히… 싸우고 싶은 거 참고 했다. 알아둬. 어?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=choice_success_p_10714_2].dlg
   limit: do 120 znaków
   EN: Listen... I did this for you instead of indulgin' my fighting urges. Remember, that, yeah?
   PL: Ledwo… powstrzymałem się od bitki. Zapamiętaj to. Co?
201. [Kwestia głosowa [choice_fail_n_10714_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=choice_fail_n_10714_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Kwestia głosowa [choice_fail_n_10714_1] (Check Failed)] 갖다 치워! 간만의 전장인데…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=choice_fail_n_10714_1].dlg
   limit: do 120 znaków
   EN: Get this shite out of my face! I ain't wastin' time on a battlefield...
   PL: Zabierz to! Pierwsze pole bitwy od dawna…
203. [Kwestia głosowa [battle_clear_10714_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_clear_10714_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Kwestia głosowa [battle_clear_10714_1] (Victory Cry)] 이게, 끝이야?! 남은 놈들은 어딨어. 어딨냐고?! 더 잡아 죽여야 성에 차… 쓰으읍… 자… 참자. 참아야… 후우… 다음 쌈박질이 있을 테니까…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_clear_10714_1].dlg
   limit: do 220 znaków
   EN: Is that it?! Where are the rest? Where?! I ain't stopping 'till— *inhales* ... Fine... Keep it down. I've got to keep this down... or I won't get to fight another day.
   PL: To już koniec?! Gdzie reszta? Gdzie, pytam?! Muszę zabić więcej, żeby mi ulżyło… Sssp… Dobra… wytrzymam. Muszę wytrzymać… Fuu… będzie przecież następna bitka…
205. [Kwestia głosowa [battle_clear_ex_10714_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_clear_ex_10714_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Kwestia głosowa [battle_clear_ex_10714_1] (Extra Conditions Fulfilled)] 아… 쯧, 그러게 왜 앞에 튀어나와. 더 죽일게 안 남아서 홧김에 죽여버렸잖아.\n핫, 뭐냐. 너희들도 좀 부족했나 보지…? 좋아, 다 덤벼!!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_clear_ex_10714_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah, tsk... why'd you have to loiter about in my vicinity? That's how you get yourself killed, faffin' around a You Heishou with nothing left to kill.\nHah, what's that? You lot haven't had your fill just yet, either...? Fine! Come and get me!
   PL: Ach… tsk, a po co wyłaziłeś przede mnie? Nie zostało nic do zabicia, to cię ze złości zatłukłem.\nHa, co jest? Wam też było mało…? Dobra, dawajcie wszyscy!!
207. [Kwestia głosowa [battle_defeat_10714_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_defeat_10714_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Kwestia głosowa [battle_defeat_10714_1] (Defeat Wail)] 주군!!! 여기서 쳐튀라는게 말이 맞습니까?! 이제, 이제 저 한심한 닭대가리들 모가지가 다 떨어져서 내가 좀 재미보려고 하는데, 어?!\n아오오오, 씨. 이걸 안 들을 수도 없고…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Heishou_10714.json :: dataList[id=battle_defeat_10714_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My lord! A retreat order, now? I-I was just about to jump into the fray now that the rest of those useless chicks were dead! Are you bloody serious?!\nUgh... fuck this. It ain't like I can disobey an order...
   PL: Mój panie!!! To ma być rozkaz, żebyśmy stąd zwiewali?! Teraz, kiedy tym żałosnym kurzym móżdżkom poodpadały łby i wreszcie miałem się zabawić, co?!\nAaach, psia… A nie posłuchać się nie da…

## [000] The Middle Big Brother — Heathcliff — 중지 작은 형님
- ID Tożsamości: `10715` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 90 · szybkość: 3–5 / 3–5 / 4–6 / 4–6
- odporności: Slash ×2 (Fatal), Penetrate ×1 (Normal), Hit ×0,5 (Endured) · słowa kluczowe: Bleed, Burn

209. [Karta Tożsamości — tytuł] 중지\n작은 형님
   źródło: Personalities.json :: dataList[id=10715].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Middle\nBig Brother
   PL: Starszy Brat\nŚrodkowego Palca
210. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities.json :: dataList[id=10715].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities.json :: dataList[id=10715].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Karta Tożsamości — opis] 히스클리프의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10715].desc
   limit: do 120 znaków
   EN: Heathcliff’s 15th Identity
   PL: Piętnasta Tożsamość Heathcliffa
213. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 발길질
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].name ; dataList[id=1071501].levelList[level=2].name ; dataList[id=1071501].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Hit · moc bazowa: 2 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Kicking
   PL: Kopniaki
214. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 다음 턴에 이 슬롯 [Aggro] 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Aggro]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: [WhenUse] Gain +3 [Aggro] to this Slot next turn
   PL: [WhenUse] W następnej turze [Aggro] tego slotu +3
215. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
216. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합이 6 이상이면 코인 위력 +1</style>\n[WhenUse] 다음 턴에 이 슬롯 [Aggro] 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: <style="highlight">If target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>\n[WhenUse] Gain +3 [Aggro] to this Slot next turn
   PL: <style="highlight">Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] W następnej turze [Aggro] tego slotu +3
220. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 흐트러짐 5 회복</style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Lower user's Stagger Threshold by 5</style>
   PL: <style="highlight">[OnSucceedAttack] Obniża własny próg przełamania o 5</style>
221. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2<style="highlight"></style>
222. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1071501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1<style="highlight"></style>
223. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071501].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1071501].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2<style="highlight"></style>
225. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면 코인 위력 +1\n<style="highlight">[WhenUse] 대상이 [RetaliationBook]이면, 최종 위력 +1</style>\n[WhenUse] 다음 턴에 이 슬롯 [Aggro] 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [WhenUse], [RetaliationBook], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [Aggro] = 도발치 / Aggro
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n<style="highlight">[WhenUse] If target has [RetaliationBook], Final Power +1</style>\n[WhenUse] Gain +3 [Aggro] to this Slot next turn
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n<style="highlight">[WhenUse] Jeśli cel ma efekt [RetaliationBook]: moc końcowa +1</style>\n[WhenUse] W następnej turze [Aggro] tego slotu +3
226. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 흐트러짐 5 회복<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5<style="highlight"></style>
   PL: [OnSucceedAttack] Obniża własny próg przełamania o 5<style="highlight"></style>
227. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">- [RetaliationBook]이면 정신력 3 회복</style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [RetaliationBook]
   znaczenie tagów: [RetaliationBook] = 앙갚음 대상 / Vengeance Mark
   EN: <style="highlight">- If target has [RetaliationBook], heal 3 SP</style>
   PL: <style="highlight">- Jeśli cel ma efekt [RetaliationBook], odzyskuje 3 pkt Poczytalności</style>
228. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 뒤통수 조심!
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].name ; dataList[id=1071502].levelList[level=2].name ; dataList[id=1071502].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Watch Your Back!
   PL: Uważaj na plecy!
229. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartBattle] 조작 패널의 양 옆의 아군에게 [AttackUp] 2 부여\n[StartBattle] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 다음 턴에 이 슬롯 [Aggro] 5 증가
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [WhenUse], [Aggro]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: [StartBattle] Apply 2 [AttackUp] on allies adjacent to this unit on the Dashboard\n[StartBattle] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)\n[WhenUse] Gain +5 [Aggro] to this Slot next turn
   PL: [StartBattle] Nakłada na sąsiednich sojuszników w panelu sterowania: [AttackUp] 2\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] W następnej turze [Aggro] tego slotu +5
230. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
231. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
232. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2
234. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
235. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 [Combustion]과 [Laceration]의 합이 6 이상이면 코인 위력 +1</style>\n[StartBattle] 조작 패널의 양 옆의 아군에게 [AttackUp] 2 부여\n[StartBattle] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n[WhenUse] 다음 턴에 이 슬롯 [Aggro] 5 증가
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [AttackUp], [WhenUse], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [Aggro] = 도발치 / Aggro
   EN: <style="highlight">If target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>\n[StartBattle] Apply 2 [AttackUp] on allies adjacent to this unit on the Dashboard\n[StartBattle] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)\n[WhenUse] Gain +5 [Aggro] to this Slot next turn
   PL: <style="highlight">Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[StartBattle] Nakłada na sąsiednich sojuszników w panelu sterowania: [AttackUp] 2\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n[WhenUse] W następnej turze [Aggro] tego slotu +5
236. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1071502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)<style="highlight"></style>
237. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1071502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)<style="highlight"></style>
238. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
239. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 2 [Paralysis]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 2<style="highlight"></style>
240. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1071502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3<style="highlight"></style>
241. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면 코인 위력 +1\n[StartBattle] 조작 패널의 양 옆의 아군에게 [AttackUp] 2 부여\n[StartBattle] (가장 높은 공명 수 / 2)만큼 이 스킬의 공격 레벨이 증가 (최대 3, 소수점 버림)\n<style="highlight">[WhenUse] 대상이 [RetaliationBook]이면, 최종 위력 +2</style>\n[WhenUse] 다음 턴에 이 슬롯 [Aggro] 5 증가
   źródło: Skills_personality-07.json :: dataList[id=1071502].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [AttackUp], [WhenUse], [RetaliationBook], [Aggro]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [Aggro] = 도발치 / Aggro
   EN: If target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n[StartBattle] Apply 2 [AttackUp] on allies adjacent to this unit on the Dashboard\n[StartBattle] This Skill gains (highest Reson. / 2) Offense Level (max 3, rounded down)\n<style="highlight">[WhenUse] If target has [RetaliationBook], Final Power +2</style>\n[WhenUse] Gain +5 [Aggro] to this Slot next turn
   PL: Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1\n[StartBattle] Nakłada na sąsiednich sojuszników w panelu sterowania: [AttackUp] 2\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans / 2) (maks. 3, z zaokrągleniem w dół)\n<style="highlight">[WhenUse] Jeśli cel ma efekt [RetaliationBook]: moc końcowa +2</style>\n[WhenUse] W następnej turze [Aggro] tego slotu +5
242. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 내 헤어쿠포오오오온!!!!
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=3].name ; dataList[id=1071503].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 10 · monety: 1 (+12)
   limit: do 50 znaków
   EN: MY HAIR COUPOOOOOOOOOOONS!!!!
   PL: MOJE KUPONY DO FRYZJEEEEEEERA!!!!
243. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n[StartBattle] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 질투 완전 공명 6 이상이면, 가중치 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30% (집중 전투의 경우, 부위로 판정)
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [StartBattle], [WhenUse]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]
   EN: Final Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 3)\n[StartBattle] This Skill gains (highest Reson.) Offense Level (max 6)\n[WhenUse] At 6+ Envy A-Reson., gain +1 Atk Weight\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)
   PL: Za każde 4 pkt sumy efektów [Combustion] i [Laceration] głównego celu: moc końcowa +1 (maks. 3)\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans) (maks. 6)\n[WhenUse] Przy pełnym rezonansie Zazdrości 6+: waga ataku +1\n[WhenUse] Obrażenia +30% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)
244. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5
246. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
247. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 3)\n질투 공명 2당 최종 위력 +1 (최대 3)\n[StartBattle] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n<style="highlight">[WhenUse] 메인 타겟이 [RetaliationBook]이면, 최종 위력 +2</style>\n[WhenUse] 질투 완전 공명 6 이상이면, 가중치 +1\n<style="highlight">[WhenUse] 자신의 [VengeanceBookHeathcliff]가 20 이상이면, 가중치 +1</style>\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">60</style>% (집중 전투의 경우, 부위로 판정)\n<style="highlight">[EnemyKill] 이 스킬로 처치한 적 1명당 원한 문신 2 얻음 (턴당 최대 6)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [RetaliationBook], [VengeanceBookHeathcliff], [EnemyKill]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [VengeanceBookHeathcliff] = 앙갚음 장부 [히스클리프] / Book of Vengeance [Heathcliff]; [EnemyKill] = [적 처치 시] / [On Kill]
   EN: Final Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 3)\nFinal Power +1 for every 2 Envy Reson. (max 3)\n[StartBattle] This Skill gains (highest Reson.) Offense Level (max 6)\n<style="highlight">[WhenUse] If the main target has [RetaliationBook], Final Power +2</style>\n[WhenUse] At 6+ Envy A-Reson., gain +1 Atk Weight\n<style="highlight">[WhenUse] At 20+ [VengeanceBookHeathcliff], gain +1 Atk Weight</style>\n[WhenUse] Deal +<style="highlight">60</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n<style="highlight">[EnemyKill] For every enemy killed using this Skill, gain 2 Vengeance Tattoo (max 6 per turn)</style>
   PL: Za każde 4 pkt sumy efektów [Combustion] i [Laceration] głównego celu: moc końcowa +1 (maks. 3)\nZa każde 2 rezonansu Zazdrości: moc końcowa +1 (maks. 3)\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans) (maks. 6)\n<style="highlight">[WhenUse] Jeśli główny cel ma efekt [RetaliationBook]: moc końcowa +2</style>\n[WhenUse] Przy pełnym rezonansie Zazdrości 6+: waga ataku +1\n<style="highlight">[WhenUse] Jeśli [VengeanceBookHeathcliff] na sobie wynosi co najmniej 20: waga ataku +1</style>\n[WhenUse] Obrażenia +<style="highlight">60</style>% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n<style="highlight">[EnemyKill] Za każdego wroga zabitego tą umiejętnością zyskuje Tatuaż Zemsty 2 (maks. 6 na turę)</style>
248. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
249. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 5 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 5 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 5<style="highlight"></style>
250. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 5 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5<style="highlight"></style>
251. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 4 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (질투 공명 수 x 5)%만큼 타격 피해 (최대 30%)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071503].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Deal (Envy Reson. x 5)% of this Coin's final damage as Blunt bonus damage (max 30%)</style>
   PL: <style="highlight">[OnSucceedAttack] Obrażenia od Uderzenia równe (rezonans Zazdrości x 5)% końcowych obrażeń tej monety (maks. 30%)</style>
252. [Umiejętność 4 (×0) (ulepszenie 4) — nazwa] 전원, 처형이다!!
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 16 · monety: 1 (+10)
   limit: do 50 znaków
   EN: COMPLETE AND TOTAL EXTERMINATION!!
   PL: WSZYSTKICH NA EGZEKUCJĘ!!
253. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬은 외부 효과로 재사용할 수 없음\n자신의 잃은 체력 1%당 피해량 1% 증가 (최대 30%)\n메인 타겟의 [Combustion]과 [Laceration]의 합 4당 최종 위력 +1 (최대 5)\n[StartBattle] (가장 높은 공명 수)만큼 이 스킬의 공격 레벨이 증가 (최대 6)\n[WhenUse] 메인 타겟이 [RetaliationBook]이면, 최종 위력 +3\n[WhenUse] 자신의 [VengeanceBookHeathcliff]가 20 이상이면, 가중치 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +60% (집중 전투의 경우, 부위로 판정)\n[EnemyKill] 이 스킬로 처치한 적 수만큼 가장 적게 보유한 무작위 속성 E.G.O 자원 얻음 (최대 4)\n[EndSkill] 자신의 [MiddleFingerTattooID] 15 소모
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [StartBattle], [WhenUse], [RetaliationBook], [VengeanceBookHeathcliff], [EnemyKill], [EndSkill], [MiddleFingerTattooID]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [RetaliationBook] = 앙갚음 대상 / Vengeance Mark; [VengeanceBookHeathcliff] = 앙갚음 장부 [히스클리프] / Book of Vengeance [Heathcliff]; [EnemyKill] = [적 처치 시] / [On Kill]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: External effects cannot trigger this Skill to be Reused\nDeal +1% damage for every 1% missing HP on self (max 30%)\nFinal Power +1 for every 4 ([Combustion] + [Laceration]) on the main target (max 5)\n[StartBattle] This Skill gains (highest Reson.) Offense Level (max 6)\n[WhenUse] If the main target has [RetaliationBook], Final Power +3\n[WhenUse] At 20+ [VengeanceBookHeathcliff], gain +1 Atk Weight\n[WhenUse] Deal +60% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[EnemyKill] For every enemy killed using this Skill, gain an E.G.O resource of a random least-owned Affinity (max 4)\n[EndSkill] Consume 15 [MiddleFingerTattooID] on self
   PL: Tej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\nObrażenia +1% za każdy 1% utraconego HP (maks. 30%)\nZa każde 4 pkt sumy efektów [Combustion] i [Laceration] głównego celu: moc końcowa +1 (maks. 5)\n[StartBattle] Poziom ataku tej umiejętności rośnie o (najwyższy rezonans) (maks. 6)\n[WhenUse] Jeśli główny cel ma efekt [RetaliationBook]: moc końcowa +3\n[WhenUse] Jeśli [VengeanceBookHeathcliff] na sobie wynosi co najmniej 20: waga ataku +1\n[WhenUse] Obrażenia +60% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[EnemyKill] Zyskuje zasoby E.G.O losowego najsłabiej zgromadzonego typu w liczbie wrogów zabitych tą umiejętnością (maks. 4)\n[EndSkill] Zużywa: [MiddleFingerTattooID] 15
254. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] 대상이 흐트러짐 상태면, 피해량 +20%
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: If target is Staggered, deal +20% damage
   PL: Jeśli cel jest w stanie przełamania: obrażenia +20%
256. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 5 부여
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
259. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
260. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 7 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (질투 공명 수 x 7)%만큼 타격 피해 (최대 42%)
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#6].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (Envy Reson. x 7)% of this Coin's final damage as Blunt bonus damage (max 42%)
   PL: [OnSucceedAttack] Obrażenia od Uderzenia równe (rezonans Zazdrości x 7)% końcowych obrażeń tej monety (maks. 42%)
261. [Obrona (ulepszenia 1,4) — nazwa] 되갚기
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=1].name ; dataList[id=1071504].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Payback
   PL: Odpłata
262. [Obrona (ulepszenie 1) — opis] [StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: [StartBattle] Zyskuje Tarczę równą 25% utraconego HP (1 raz na turę)
263. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 215 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Obrona (ulepszenie 4) — opis] <style="highlight">[StartBattle] 질투 완전 공명 수의 합이 6 이상이면, 반격 시 ‘내 헤어쿠포오오오온!!!!’ 스킬을 사용함. (조작 패널의 왼쪽 슬롯 스킬부터 발동, 턴당 최대 2회 발동)\n[StartBattle] 자신을 포함한 정신력이 가장 낮은 중지 소속 아군 3명의 정신력 (질투 공명 수 + 3)만큼 회복 (턴당 1회, 최대 10. 정신력이 -40 이하인 아군 제외)</style>\n[StartBattle] 잃은 체력의 25%만큼 보호막을 얻음 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=4].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: <style="highlight">[StartBattle] At 6+ sum of Envy A-Reson., use "MY HAIR COUPOOOOOOOOOOONS!!!!" Skill as Counter (Activates from the leftmost Skill Slot. Activates 2 times per turn)\n[StartBattle] Heal (Envy Reson. + 3) SP for 3 of The Middle-faction allies that have the lowest SP (including this unit; once per turn, max 10 SP; excluding allies at -40 or lower SP)</style>\n[StartBattle] Gain 25% of missing HP as Shield (once per turn)
   PL: <style="highlight">[StartBattle] Jeśli suma pełnych rezonansów Zazdrości wynosi co najmniej 6, przy kontrze używa umiejętności ‘MOJE KUPONY DO FRYZJEEEEEEERA!!!!’. (Zaczyna od umiejętności z lewego slotu w panelu sterowania, maks. 2 razy na turę)\n[StartBattle] 3 sojuszników Środkowego Palca (wliczając tę jednostkę) z najniższą Poczytalnością odzyskuje (rezonans Zazdrości + 3) pkt Poczytalności (1 raz na turę, maks. 10. Bez sojuszników z Poczytalnością -40 lub niższą)</style>\n[StartBattle] Zyskuje Tarczę równą 25% utraconego HP (1 raz na turę)
266. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 222 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071504].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 221 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Pasywka bojowa (od ulepszenia 1) — nazwa] 앙갚음 장부
   źródło: Passives.json :: dataList[id=1071502].name
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
269. [Pasywka bojowa (od ulepszenia 1) — opis] 자신 또는 중지 소속의 아군 인격이 적에게 피격 시, 대상에게 [VendettaMark]을 1 부여하고 [VengeanceBookHeathcliff] 1 얻음 (스킬당 1회)\n아군 인격 사망시, [VengeanceBookHeathcliff] 3 얻음
   źródło: Passives.json :: dataList[id=1071502].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [VendettaMark], [VengeanceBookHeathcliff]
   znaczenie tagów: [VendettaMark] = 복수 대상 / Vendetta Mark; [VengeanceBookHeathcliff] = 앙갚음 장부 [히스클리프] / Book of Vengeance [Heathcliff]
   EN: When this unit or any of The Middle-faction allies are hit by an enemy, inflict 1 [VendettaMark] on the said enemy and gain 1 [VengeanceBookHeathcliff] (once per Skill)\nAlly Death: Gain 3 [VengeanceBookHeathcliff]
   PL: Po przyjęciu ciosu od wroga przez tę jednostkę lub sojuszniczą Tożsamość Środkowego Palca nakłada na cel: [VendettaMark] 1 i zyskuje: [VengeanceBookHeathcliff] 1 (1 raz na umiejętność)\nPo śmierci sojuszniczej Tożsamości zyskuje: [VengeanceBookHeathcliff] 3
270. [Pasywka bojowa (od ulepszenia 1) — nazwa] 원한 문신 공명
   źródło: Passives.json :: dataList[id=1071503].name
   limit: do 40 znaków
   EN: Vengeance Tattoo Resonance
   PL: Rezonans Tatuaży Zemsty
271. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 시작시 수비 스킬을 장착한 중지 소속 아군 인격이 이번 턴 동안 일방공격으로 받는 피해량 -20%\n\n전투 시작시 질투 공명 4 이상이면, 조작 패널에서 자신의 양 옆의 중지 소속 아군 인격이 사용할 수 있는 반격 스킬이 있는 동안 피해로 인해 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)\n- 질투 공명 6 이상이면, 모든 중지 소속 아군 인격에게 적용됨
   źródło: Passives.json :: dataList[id=1071503].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Combat Start: The Middle-faction allies that have equipped Defense Skills take -20% damage from Unopposed Attacks for this turn\n\nCombat Start: At 4+ Envy Reson., The Middle-faction allies adjacent to this unit on the Dashboard cannot be Staggered by damage as long as they have usable Counter Skills equipped in their Slots (excluding Forced Staggers)\n- At 6+ Envy Reson., this effect applies to all of The Middle-faction allies
   PL: Na początku walki obrażenia od ataków jednostronnych otrzymywane w tej turze przez sojusznicze Tożsamości Środkowego Palca z założoną umiejętnością obronną -20%\n\nJeśli na początku walki rezonans Zazdrości wynosi co najmniej 4, sąsiednie (w panelu sterowania) sojusznicze Tożsamości Środkowego Palca nie wpadają w przełamanie od obrażeń, dopóki mają kontrę do użycia (poza wymuszonym przełamaniem)\n- Przy rezonansie Zazdrości 6+ dotyczy to wszystkich sojuszniczych Tożsamości Środkowego Palca
272. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Envy) — nazwa] 작은 형님
   źródło: Passives.json :: dataList[id=1071501].name
   limit: do 40 znaków
   EN: The Big Brother
   PL: Starszy Brat
273. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Envy) — opis] 전투 시작시, 질투 공명당 [MiddleFingerTattooID] 1 얻음 (최대 7)\n\n적이 자신을 포함한 중지 소속 아군 인격을 공격했으면, 해당 스킬 공격 종료 시 공격자를 ‘발길질’로 일방 공격함 (턴당 1회)
   źródło: Passives.json :: dataList[id=1071501].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [MiddleFingerTattooID]
   znaczenie tagów: [MiddleFingerTattooID] = 원한 문신 / Vengeance Tattoo
   EN: Combat Start: Gain 1 [MiddleFingerTattooID] for every Envy Reson. (max 7)\n\nIf an enemy attacked any of The Middle-faction allies including this unit, use "Kicking" on the said enemy as an Unopposed Attack at Attack End of the said enemy's Skill (once per turn)
   PL: Na początku walki za każdy punkt rezonansu Zazdrości zyskuje: [MiddleFingerTattooID] 1 (maks. 7)\n\nGdy wróg zaatakuje sojuszniczą Tożsamość Środkowego Palca (wliczając tę), po ataku tą umiejętnością atakuje go jednostronnie umiejętnością ‘Kopniaki’ (1 raz na turę)
274. [Pasywka bojowa (od ulepszenia 4) — nazwa] 앙갚음 장부
   źródło: Passives.json :: dataList[id=1071512].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Pasywka bojowa (od ulepszenia 4) — opis] 자신 또는 중지 소속의 아군 인격이 적에게 피격 시, 대상에게 [VendettaMark]을 1 부여하고 [VengeanceBookHeathcliff] 1 얻음 (스킬당 1회)\n아군 인격 사망시, [VengeanceBookHeathcliff] 3 얻음\n\n<style="highlight">턴 시작시 자신의 [MiddleFingerTattooID]이 15 이상이면 아래 효과 적용\n- 기본 스킬 하나를 ‘전원, 처형이다!!’로 변경 (가장 왼쪽 슬롯의 아래 스킬 우선 적용)\n· 변경된 스킬이 다른 스킬로 변경되어 사용할 수 없게 되면, 위 효과를 다시 발동함\n- 이번 턴이 종료될 때까지 전투 BGM을 변경 (일부 전투 제외)\n\n대기 해제 또는 복귀로 등장한 턴의 전투 시작시, ‘내 헤어쿠포오오오온!!!!'을 무작위 대상에게 사용함\n- 해당 공격 종료 시 모든 아군 중지 인격에게 [AttackUp] 1, [DefenseUp] 1 부여</style>
   źródło: Passives.json :: dataList[id=1071512].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [VendettaMark], [VengeanceBookHeathcliff], [MiddleFingerTattooID], [AttackUp], [DefenseUp]
   znaczenie tagów: [VendettaMark] = 복수 대상 / Vendetta Mark; [VengeanceBookHeathcliff] = 앙갚음 장부 [히스클리프] / Book of Vengeance [Heathcliff]; [MiddleFingerTattooID] = 원한 문신 / Vengeance Tattoo; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: When this unit or any of The Middle-faction allies are hit by an enemy, inflict 1 [VendettaMark] on the said enemy and gain 1 [VengeanceBookHeathcliff] (once per Skill)\nAlly Death: Gain 3 [VengeanceBookHeathcliff]\n\n<style="highlight">Turn Start: At 15+ [MiddleFingerTattooID], apply the following effects:\n- Replace a Base Skill with "COMPLETE AND TOTAL EXTERMINATION!!" (prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n· If the replaced Skill becomes inaccessible due to being replaced by a different Skill, activate the above effect again\n- Change battle music until Turn End (excluding certain Encounters)\n\nCombat Start in the Turn this unit Substituted in or Returned to the field: Use "MY HAIR COUPOOOOOOOOOOONS!!!!" on a random target\n- Attack End of the said Skill: Apply 1 [AttackUp] and 1 [DefenseUp] on all The Middle-faction allies</style>
   PL: Po przyjęciu ciosu od wroga przez tę jednostkę lub sojuszniczą Tożsamość Środkowego Palca nakłada na cel: [VendettaMark] 1 i zyskuje: [VengeanceBookHeathcliff] 1 (1 raz na umiejętność)\nPo śmierci sojuszniczej Tożsamości zyskuje: [VengeanceBookHeathcliff] 3\n\n<style="highlight">Jeśli na początku tury [MiddleFingerTattooID] na sobie wynosi co najmniej 15, działa:\n- 1 umiejętność podstawowa zmienia się w ‘WSZYSTKICH NA EGZEKUCJĘ!!’ (najpierw dolna umiejętność w lewym slocie)\n· Gdy zmieniona umiejętność zmieni się w inną i nie można jej użyć, powyższy efekt aktywuje się ponownie\n- Do końca tej tury zmienia się muzyka walki (poza niektórymi walkami)\n\nNa początku walki w turze wejścia z rezerwy lub powrotu używa ‘MOJE KUPONY DO FRYZJEEEEEEERA!!!!’ na losowy cel\n- Po tym ataku nakłada na wszystkie sojusznicze Tożsamości Środkowego Palca: [AttackUp] 1, [DefenseUp] 1</style>
276. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Envy) — nazwa] 의리 사슬
   źródło: Passives.json :: dataList[id=1071521].name
   limit: do 40 znaków
   EN: Chains of Loyalty
   PL: Łańcuchy Lojalności
277. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Envy) — opis] 전투 중 중지 소속 아군 인격이 사망하면 해당 턴과 다음 턴에 모든 중지 소속 아군 인격이 [Enhancement] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1071521].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: If any of The Middle-faction allies are killed during combat this turn, all The Middle-faction allies gain 1 [Enhancement] this turn and next turn (once per turn)
   PL: Gdy w walce zginie sojusznicza Tożsamość Środkowego Palca, w tej i następnej turze wszystkie sojusznicze Tożsamości Środkowego Palca zyskują: [Enhancement] 1 (1 raz na turę)
278. [Kwestia głosowa [get_10715_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=get_10715_1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Kwestia głosowa [get_10715_1] (Identity Acquisition)] 엇차! 하아아… 찌뿌둥하구만. 뭐야, 아파? 그러니까 원한 살 짓 하지 말라니까… 엉?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=get_10715_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hup! *sigh* Every bleedin' joint's stiff somethin' awful today...\nWha? Your back givin' out, footstool? Ain't that rich? Well, then why'd you go narkin' us if you knew what was comin', eh?
   PL: Hop! Haaa… Ale mnie łamie.\nCo jest, boli? Mówiłem, nie rób nic, za co zarobisz urazę… Hę?
280. [Kwestia głosowa [lobby_morning_10715_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_morning_10715_1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Kwestia głosowa [lobby_morning_10715_1] (Morning Greeting)] 난 아침부터 바쁘니까, 너희끼리 가서 적당히 아침 때우고 움직여라. 자! 카드 가져가고. 그 머리 샛노란 신입 애랑 덩치 큰 놈도 잘 챙기고…\n아, 싱클레어. 네가 우리 애들 좀 봐줘라. 그래도 동부에서 쫌 살았잖냐. 응?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_morning_10715_1].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Got business breathing down my neck this mornin', lads, so don't wait up and sort yourselves somethin' decent for breakfast 'fore you get movin', yeah? Here, my card's yours—dish out a warm welcome for our fresh little siblings—the blonde lass and that big slab o' muscle.\nOi, Sinclair, I'm leavin' the reins to you. You've knocked about the East a fair bit, ain't that right? I'm countin' on ya to look after 'em.
   PL: Od rana mam robotę, więc idźcie sami, zjedzcie coś na śniadanie i ruszajcie. Masz! Weź kartę. I zajmijcie się porządnie tą nową z żółtymi kłakami i tym wielkim osiłkiem…\nAch, Sinclair. Przypilnuj mi chłopaków, co? W końcu trochę pomieszkałeś na wschodzie. No?
282. [Kwestia głosowa [lobby_noon_10715_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_noon_10715_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Kwestia głosowa [lobby_noon_10715_1] (Afternoon Greeting)] 해가 중천인데… 아직도 가게 문을 안 열면 쓰나. 한참 기다렸네… 하… 이 달 보호비, 밀렸잖냐. 돈 한두 푼으로 괜히 책에 이름적히게 하지 말자고. 응?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_noon_10715_1].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ain't much of an early riser, eh? What kinda businessman opens their store at noon? I've been waitin' for your tardy arse all morning...\nHah... You wanna know why I'm here? You're behind on this month's protection fee, mate. C'mon, don't get yourself written up in the Book for a few coins, yeah?
   PL: Słońce wysoko… a ty jeszcze nie otworzyłeś sklepu? Kawał czasu czekałem…\nHa… Zalegasz z ochroną za ten miesiąc. Nie dajmy się wpisać do księgi za parę groszy, co?
284. [Kwestia głosowa [lobby_night_10715_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_night_10715_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Kwestia głosowa [lobby_night_10715_1] (Evening Greeting)] 흠… 그래? 오리 구이라고? 알겠어. 끝나면 바로 갈테니까 먹을 거 많이 시켜둬. 알지? 내가 먹는거. 푹신한 놈!\n흠… 그럼, 여기는 또 어디 헤어샵을 가야 이 감각적인 머리스타일을 유지해주려나.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=lobby_night_10715_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hm... a roast duck spot, eh? Sounds good. Make sure to order a hefty truckload, I'll be right there 'soon as I'm done here. Y'know the texture I fancy, yeah? The luscious, melt-in-the-mouth ones.\nHmm... Right, then. Which hair salon 'round these parts got hands steady enough to recreate the subtleties of my hairdo?
   PL: Hm… Tak? Kaczka z rożna? Dobra. Jak skończę, zaraz przyjdę, więc zamówcie dużo żarcia. Wiecie, co jem, nie? Takie, co ma puch!\nHm… No to do którego fryzjera tu trzeba iść, żeby utrzymał tę zmysłową fryzurę?
286. [Kwestia głosowa [smalltalk_10715_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Kwestia głosowa [smalltalk_10715_1] (Chatter #1)] 알겠어? '모엘르'다. 바로 옆에 있는 모델르는 미술학원이니까, 괜히 들어가서 난장피우지 말고. 돈은 내가 대줄테니까… 알겠지? 머리 하고 나면 내 이름 대고 도장 찍어. 남부 오면 니네 다 거기로만 가는거다?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_1].dlg
   limit: do 480 znaków
   EN: Got that, lads? It's "Moelleux," not "Modèles"—though they're right next to each other. Now don't go crashin' into Modèles and cause a scene askin' for haircuts in an art academy, yeah? I'll pay for the whole lot, so just walk into Moelleux, ask to get your hair done, and get a loyalty coupon stamped for me. You lot better become regulars there once we're back South, yeah?
   PL: Kapujesz? ‘Moelleux’. Zaraz obok jest ‘Modèles’, ale to akademia sztuki, więc nie właźcie tam rozrabiać. Ja stawiam… jasne? Jak was ostrzygą, podajcie moje imię i niech wbiją pieczątkę. Jak przyjedziecie na południe, chodzicie już tylko tam, jasne?
288. [Kwestia głosowa [smalltalk_10715_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_2].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Kwestia głosowa [smalltalk_10715_2] (Chatter #2)] 어, 큰 형님께는 감사하다고 또 전해드려. 저번에 남부 오셨을 때 철판 구이집 좋아하셨는데, 한 번 놀러오시면 거기 전세 내서 즐기시게 준비해 둔다고도 말씀드리고.\n가족끼리 도우는거, 그거 당연하다곤 하지만 쉬운 거 아니잖냐. 보답해 드려야지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_2].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh yeah, give your Great Bro my thanks again. Be sure to tell the guv he can expect a private dinin' experience at that flattop grill he liked, 'cuz I'll be renting the place out whole if he visits us in the south again.\nThey say a little help between family ain't a thing, but that help don't come cheap, does it? 'Course I'll pay 'im back in kind.
   PL: Ej, podziękuj jeszcze raz ode mnie Wielkiemu Bratu. Jak ostatnio był na południu, spodobała mu się knajpa z grillem, więc powiedz, że jak wpadnie, wynajmę mu ją całą, żeby się bawił.\nMówią, że rodzina sobie pomaga i to normalne, ale łatwe to to nie jest, nie? Trzeba się odwdzięczyć.
290. [Kwestia głosowa [smalltalk_10715_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_3].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Kwestia głosowa [smalltalk_10715_3] (Chatter #3)] 아 다르고 어 다른 거야. 봐봐. 푹신, 폭신… 주는 감각이 전혀 다르잖아. 폭신은 무거운 헤어젤을 발라서는 구현이 안되는 거라고.\n퍼석과 파삭도 달라. 파삭하게 한 녀석은 그래도 팔 한 짝으로 봐줄 순 있다만… 퍼석은… 하. 내가 그것 때문에 장부 조항 이렇게 해석해도 되냐고 형님들께 여쭈기까지 했잖냐. '처형대상'으로 둬도 되냐고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_3].dlg
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: See the difference? "Luscious" and "luxuriant" hair might sound like they're both describin' the same thing, but that ain't true. Get it through your head: a thick slather o' gel ain't gonna cut it if you're chasin' that "Luxuriant hair."\nAnd don't get me started on "bristly" and "bushy". I'll grant a bit of mercy for "bushy"—maybe I'll lop off an arm and call it even—but if some fool turns my hair bristly, I... *sigh* I even went to the elder Brothers, askin' if I could stretch the book to include "execution."
   PL: Jedna literka, a robi różnicę. Patrz. Puch, puszek… zupełnie inne wrażenie, nie? Puszku nie zrobisz, jak się wysmarujesz ciężkim żelem.\nSiano i sianko też co innego. Za sianko mogę jeszcze darować za jedną rękę… ale siano… ha. Przez nie pytałem nawet starszych braci, czy mogę tak zinterpretować przepis z księgi. Czy mogę to dać pod ‘egzekucję’.
292. [Kwestia głosowa [smalltalk_10715_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_4].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Kwestia głosowa [smalltalk_10715_4] (Post-Uptie Chat 1)] …여기 숨어있었네? 내 헤어 쿠폰 도둑… 네 놈들 때문에 이 몸이 몸소 동부까지 행차했다. 상당히 싸가지가 없다고 봐야겠지… 날이면 날마다 생명력을 잃어가는 내 머릿결. 손가락 사이로 쓸리는 건조한 마찰감… 장부에 여러 줄 적혀도 불만 없겠지… 엉?!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_4].dlg
   limit: do 550 znaków
   EN: ... Ah, found you. Thought you were off the hook, did you, coupon thief? You've got some nerve, making me trek all the way to the eastern part of the City just to deal with you... That's bloody disrespectful, innit? Every time I run my fingers through my hair, I feel it slidin' into the world of the bristly, strand by strand, day by day... Don't reckon you'll mind if I add a dozen more lines next to your name in the Book, will ya?!
   PL: …Tu się schowałeś? Złodzieju mojego kuponu fryzjerskiego… Przez was ja osobiście musiałem się fatygować aż na wschód. Trzeba uznać, że kultury to ty za grosz nie masz… Moje włosy, które dzień w dzień tracą życie. To suche tarcie, kiedy przesuwam je między palcami… Chyba nie masz nic przeciwko, żeby w księdze przybyło parę linijek… Hę?!
294. [Kwestia głosowa [smalltalk_10715_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_5].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Kwestia głosowa [smalltalk_10715_5] (Post-Uptie Chat 2)] 8조 20항… 거기서 A행… 여섯 번째. 도둑놈, 그리고 그 놈과의 친분이 있는 자. 전원 즉결 처형. 거기에 도주… 심지어 낚시꾼 노친네까지 엮어서 내 팔까지 해먹었지?\n야, 나는 좀 궁금하다니까? 대체 너희에게 달린 원한을 전부 해결하려면… 몇 번을 죽이고 살려야 하는 거냐?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=smalltalk_10715_5].dlg
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Title 8, Section 20... Row A... Line 6. The thief and all of their affiliates—complete and total extermination, effective immediately. Compounded with leggin' it from the punishment, <i>and</i> ropin' in that crusty old fisherman... Cost me an arm, y'know.\nOi, tell me somethin'. How many times d'you reckon I'll have to kill you to cross out every single Vengeance listed under your names, assumin' you can come back?
   PL: Tytuł 8, ustęp 20… z niego wiersz A… szósty. Złodziej oraz osoby z nim zaprzyjaźnione. Egzekucja na miejscu, wszyscy. Do tego ucieczka… a jeszcze wciągnęliście w to starego wędkarza i załatwiliście mi rękę, co?\nEj, wiesz, ciekawi mnie. Ile razy trzeba was zabić i wskrzesić, żeby wyrównać wszystkie urazy, które na was ciążą?
296. [Kwestia głosowa [neglect_10715_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=neglect_10715_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Kwestia głosowa [neglect_10715_1] (Idle)] …야. 발받침. 자꾸 밑에서 부들부들 떨지마라. 머리를 빗는 신성한 시간에 한 올이라도 잘못 삐져나오면, 니 머리통부터 터트릴테니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=neglect_10715_1].dlg
   limit: do 260 znaków
   EN: ... Oi, footstool, quit the shakin', will ya? This right here's a holy and sacred ritual of me fixin' up my hair proper. One strand outta place, and I'm gonna crack your skull open like an egg, got it?
   PL: …Ej. Podnóżek. Nie trzęś się tak tam na dole. Jak w świętej chwili czesania wysunie mi się choć jeden włos, rozwalę ci łeb.
298. [Kwestia głosowa [gacksung_10715_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=gacksung_10715_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Kwestia głosowa [gacksung_10715_1] (Uptying)] 기억은 중요하지. 그러니까, 죽으면서 새겨라. 나는 중지의 작은 형님, 히스클리프… 지금부터 네놈들을 전부 처형할 사람의 이름이다!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=gacksung_10715_1].dlg
   limit: do 290 znaków
   EN: Memories are important, so remember this before you cough up the last breath you ain't keeping. Name's Heathcliff, a Big Brother of the Middle... the name of the one what's gonna exterminate the whole bloody lot o' you bastards!
   PL: Pamięć jest ważna. Więc zapamiętaj, zdychając. Jestem Starszy Brat Środkowego Palca, Heathcliff… Tak się nazywa ten, kto zaraz wykona na was wszystkich egzekucję!
300. [Kwestia głosowa [formation_10715_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=formation_10715_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Kwestia głosowa [formation_10715_1] (Deployment)] 어. …찾았냐?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=formation_10715_1].dlg
   limit: do 120 znaków
   EN: Yeah? ... Found 'em, eh?
   PL: No. …Znalazłeś?
302. [Kwestia głosowa [battleentry_10715_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battleentry_10715_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Kwestia głosowa [battleentry_10715_1] (Stage Entry)] 당장 집행해주지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battleentry_10715_1].dlg
   limit: do 120 znaków
   EN: Right then. Carryin' out the Vengeance, sharpish.
   PL: Wykonam od ręki.
304. [Kwestia głosowa [battle_select_10715_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_select_10715_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Kwestia głosowa [battle_select_10715_1] (Viewed in Battle)] 흠… 어때, 훨씬 푹신해 보이지?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_select_10715_1].dlg
   limit: do 120 znaków
   EN: Hmm... What d'you reckon? Looks more luscious now, don't it?
   PL: Hm… I jak, wygląda o wiele bardziej puchato, nie?
306. [Kwestia głosowa [battle_endcommand_10715_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_endcommand_10715_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Kwestia głosowa [battle_endcommand_10715_1] (Commencing Attack)] 그래, 내가 왔다!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_endcommand_10715_1].dlg
   limit: do 120 znaków
   EN: Get ready, here comes Big Bro!
   PL: No i proszę, przyszedłem!
308. [Kwestia głosowa [battle_enemy_break_10715_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_enemy_break_10715_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Kwestia głosowa [battle_enemy_break_10715_1] (Enemy Stagger)] 의식 불명! 좋아, 한 줄 지워주지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_enemy_break_10715_1].dlg
   limit: do 120 znaków
   EN: Out cold, are we? All right—one line crossed off the Book.
   PL: Stracił przytomność! Dobra, skreślę jedną linijkę.
310. [Kwestia głosowa [battle_break_10715_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_break_10715_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Kwestia głosowa [battle_break_10715_1] (Staggered)] 큭… 퉷!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_break_10715_1].dlg
   limit: do 120 znaków
   EN: Tch... *spit*
   PL: Kh… Tfu!
312. [Kwestia głosowa [battle_kill_10715_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_kill_10715_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Kwestia głosowa [battle_kill_10715_1] (Enemy Killed)] 젠장, 일어나! 아직 열 한 번은 죽어야 한다고!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_kill_10715_1].dlg
   limit: do 120 znaków
   EN: Oi, get up! You've still got 11 deaths left in you!
   PL: Cholera, wstawaj! Jeszcze jedenaście razy masz zdechnąć!
314. [Kwestia głosowa [battle_dead_10715_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_dead_10715_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Kwestia głosowa [battle_dead_10715_1] (Death)] 카학… 지금, 죽어도… 큰 형님의 복수가 너희를…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_dead_10715_1].dlg
   limit: do 120 znaków
   EN: Gah... even if I drop... Great Brother's Vengeance'll find you...!
   PL: Kha… Nawet jak teraz zdechnę… zemsta Wielkiego Brata was…!
316. [Kwestia głosowa [choice_success_p_10715_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=choice_success_p_10715_2].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Kwestia głosowa [choice_success_p_10715_2] (Check Passed)] 호, 뭐야? 잘 됐군. 칭찬용 고양이 스티커 하나를 붙여주지.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=choice_success_p_10715_2].dlg
   limit: do 120 znaków
   EN: Oh? Well, look at that. Not bad. Here, you earned a "good-job" kitty sticker for your Book.
   PL: O, co jest? Wyszło. Naklejam ci kotka w nagrodę.
318. [Kwestia głosowa [choice_fail_n_10715_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=choice_fail_n_10715_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Kwestia głosowa [choice_fail_n_10715_1] (Check Failed)] …장난하냐? 네놈들이 제대로 작동하는 걸 갖고 왔어야지!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=choice_fail_n_10715_1].dlg
   limit: do 130 znaków
   EN: ... You takin' the piss outta me? You should've brought somethin' that actually bloody works!
   PL: …Jaja sobie robisz? Mieliście przynieść coś, co działa!
320. [Kwestia głosowa [battle_clear_10715_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_clear_10715_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Kwestia głosowa [battle_clear_10715_1] (Victory Cry)] 이 정도로는 분이 안 풀리는데… 오호? 네놈들, 아직 복수해야 할게 한 참 남았군. 좋아, 또 쥐새끼같이 모여서 잘 추스르고 있어봐. 또 가서 전부 쓸어줄테니.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_clear_10715_1].dlg
   limit: do 330 znaków
   EN: That ain't near enough to make it even... Oh? Look at that—still a whole list left to scratch out. Brilliant. Run along then, ya wankers. Scurry off and lick your wounds, 'cuz by the time I return, there'll be enough pain to go around for the whole gang.
   PL: Tyle nie wystarczy, żeby mi przeszło… Oho? Zostało wam jeszcze sporo do pomszczenia. Dobra, zbierzcie się znowu jak szczury i lizcie rany. Przyjdę i znowu wszystkich wymiotę.
322. [Kwestia głosowa [battle_clear_ex_10715_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_clear_ex_10715_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Kwestia głosowa [battle_clear_ex_10715_1] (Extra Conditions Fulfilled)] 마침내…! 돌아왔구나! 나의 스페셜 헤어 쿠폰! 혼자서 그 절묘함을 구현해보려 해도 도무지 완벽해지질 않았지… 이제야 발 뻗고 잘 수 있겠어.\n얘들아! 철수다! 오늘은 이 형님이… 쏜다!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_clear_ex_10715_1].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Finally...! Finally back in my hands where you belong, my lovely little special hair coupons! After tryin' and failin' to recreate that style on my own for so long... it's so bloody lovely to see you! Reckon now I can stretch out and get some decent shut-eye in the world of the luscious.\nPack it up, lads! We're callin' it! Drinks are on your Big Bro tonight—keep 'em coming!
   PL: Wreszcie…! Wrócił! Mój specjalny kupon fryzjerski! Ile się nie starałem sam osiągnąć tej finezji, nigdy nie wychodziło idealnie… Nareszcie mogę spać spokojnie.\nChłopaki! Zwijamy się! Dzisiaj Starszy Brat… stawia!
324. [Kwestia głosowa [battle_defeat_10715_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_defeat_10715_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Kwestia głosowa [battle_defeat_10715_1] (Defeat Wail)] …노래 꺼라. 후… 하. 그래. 털 건 털고. 원한은 한참 남아있으니까. 잘 됐지. 이 참에 저 놈들을 두 번이고 세 번이고 잡아 족칠 수 있으니까. 다음에 한 번 더 해보자고. 엉?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Middle_10715.json :: dataList[id=battle_defeat_10715_1].dlg
   limit: do 370 znaków
   EN: ... Cut the music. *fume* Hah... Breathe, me... Fine, they got us this time. But this ain't the end of it—still got pages full o' Vengeances to settle with that lot. 'Least we'll get to go after those tossers again and again 'till we're satisfied. Let's make it a proper game next time, yeah?
   PL: …Wyłączcie muzykę. Fuu… Ha. No dobra. Otrzepać się. Urazy zostało jeszcze mnóstwo. I dobrze. Przy okazji można ich będzie dorwać i stłuc dwa, trzy razy. Następnym razem spróbujemy jeszcze raz. Hę?

## [000] The House of Spiders: The Thumb Apprentice — Heathcliff — 거미집 엄지 제자
- ID Tożsamości: `10716` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 83 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Tremor, Burn

326. [Karta Tożsamości — tytuł] 거미집\n엄지 제자
   źródło: Personalities.json :: dataList[id=10716].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Thumb Apprentice
   PL: Dom Pająków:\nUczeń Kciuka
327. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities.json :: dataList[id=10716].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities.json :: dataList[id=10716].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Karta Tożsamości — opis] 히스클리프의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10716].desc
   limit: do 120 znaków
   EN: Heathcliff’s 16th Identity
   PL: Szesnasta Tożsamość Heathcliffa
330. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 팔레르모 스파다
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=1].name ; dataList[id=1071601].levelList[level=2].name ; dataList[id=1071601].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: La Spada di Palermo
   PL: La Spada di Palermo
331. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
333. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[WhenUse] If target has 6+ ([Combustion] + [Vibration]), Coin Power +1</style>
   PL: <style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Vibration] celu wynosi co najmniej 6: moc monety +1</style>
334. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 222 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1<style="highlight"></style>
336. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>
   PL: [WhenUse] Od sumy efektów [Combustion] i [Vibration] celu: <style="highlight">za każde 6 pkt moc monety +1 (maks. 2)</style>
337. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_personality-07.json :: dataList[id=1071601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">2</style>
338. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 콜피 소타니
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=1].name ; dataList[id=1071602].levelList[level=2].name ; dataList[id=1071602].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Colpi Sottani
   PL: Colpi Sottani
339. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
341. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=2].desc
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +<style="highlight">2</style>)
343. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +<style="highlight">2</style>)
344. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [EvolvingManual]이 있거나 대상에게 [DuelEdgeAlly]가 있으면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소</style>
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EvolvingManual], [DuelEdgeAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] If this unit has [EvolvingManual], or if target has [DuelEdgeAlly], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [EvolvingManual] lub cel ma efekt [DuelEdgeAlly], wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1</style>
345. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)\n[WinDuel] 대상에게 [DuelEdgeAlly]가 있으면, 진동 횟수 1 증가</style>
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [WinDuel], [DuelEdgeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates
   EN: [WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)\n[WinDuel] If target has [DuelEdgeAlly], inflict +1 [Vibration] Count</style>
   PL: [WhenUse] Od sumy efektów [Combustion] i [Vibration] celu: <style="highlight">za każde 6 pkt moc monety +1 (maks. 2)\n[WinDuel] Jeśli cel ma efekt [DuelEdgeAlly]: licznik Drżenia +1</style>
346. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] <style="highlight">[Combustion] 2 부여</style>, [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2 [Combustion] and</style> +2 [Combustion] Count
   PL: [OnSucceedAttack] <style="highlight">Nakłada: [Combustion] 2</style>, [Combustion] (licznik +2)
347. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] <style="highlight">[Vibration] 2 부여</style>, [Vibration] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2 [Vibration] and</style> +2 [Vibration] Count
   PL: [OnSucceedAttack] <style="highlight">Nakłada: [Vibration] 2</style>, [Vibration] (licznik +2)
348. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [EvolvingManual]이 있거나 대상에게 [DuelEdgeAlly]가 있으면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EvolvingManual], [DuelEdgeAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this unit has [EvolvingManual], or if target has [DuelEdgeAlly], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli ma efekt [EvolvingManual] lub cel ma efekt [DuelEdgeAlly], wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
349. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 카치아토레
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].name ; dataList[id=1071603].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Il Cacciatore
   PL: Il Cacciatore
350. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [BeforeUse] 대상의 [DuelEdgeAlly]가 5면, ‘세치오나투라 디 체르보’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [DuelEdgeAlly] 수치에 따라 다음 효과 전부 얻음\n- 1 : [Vibration] 위력 부여값 +1\n- 2 : [Vibration] 횟수 부여값 +1\n- 3 : [Combustion] 위력 부여값 +1\n- 4 : [Combustion] 횟수 부여값 +1\n[WhenUse] [EvolvingManual]이 있거나 대상의 [DuelEdgeAlly]가 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [DuelEdgeAlly], [WhenUse], [Combustion], [Vibration], [EvolvingManual], [SuperCoin]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [BeforeUse] If target has 5 [DuelEdgeAlly], activate "Sezionatura di Cervo" instead (once per turn)\n[WhenUse] If target has 6+ ([Combustion] + [Vibration]), Coin Power +1\n[WhenUse] Gain the following effects based on [DuelEdgeAlly] Stack on target:\n- 1+ [DuelEdgeAlly]: Inflict +1 more [Vibration] Potency\n- 2+ [DuelEdgeAlly]: Inflict +1 more [Vibration] Count\n- 3+ [DuelEdgeAlly]: Inflict +1 more [Combustion] Potency\n- 4+ [DuelEdgeAlly]: Inflict +1 more [Combustion] Count\n[WhenUse] If this unit has [EvolvingManual], or if target has 3+ [DuelEdgeAlly], convert all Coins on this Skill to [SuperCoin]s
   PL: [BeforeUse] Jeśli [DuelEdgeAlly] celu wynosi 5, aktywuje się jako ‘Sezionatura di Cervo’ (1 raz na turę)\n[WhenUse] Jeśli suma efektów [Combustion] i [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zależnie od wartości efektu [DuelEdgeAlly] celu zyskuje wszystkie poniższe efekty\n- 1: nakładana moc efektu [Vibration] +1\n- 2: nakładany licznik efektu [Vibration] +1\n- 3: nakładana moc efektu [Combustion] +1\n- 4: nakładany licznik efektu [Combustion] +1\n[WhenUse] Jeśli ma efekt [EvolvingManual] lub [DuelEdgeAlly] celu wynosi co najmniej 3, wszystkie monety zmieniają się: [SuperCoin]
351. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2, [Combustion] (licznik +2)
352. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
353. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [EvolvingManual] 1당, 피해량 +10% (최대 30%)
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EvolvingManual]
   znaczenie tagów: [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: Deal +10% damage for every [EvolvingManual] on self (max 30%)
   PL: Obrażenia +10% za każdy punkt efektu [EvolvingManual] (maks. 30%)
354. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
355. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
356. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [EvolvingManual]이 있거나 대상의 [DuelEdgeAlly]가 3 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EvolvingManual], [DuelEdgeAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this unit has [EvolvingManual], or if target has 3+ [DuelEdgeAlly], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli ma efekt [EvolvingManual] lub [DuelEdgeAlly] celu wynosi co najmniej 3, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
357. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [BeforeUse] 대상의 [DuelEdgeAlly]가 5면, ‘세치오나투라 디 체르보’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 대상의 [DuelEdgeAlly] 수치에 따라 다음 효과 전부 얻음\n<style="highlight">- 수치 1당 피해량 +6% (최대 30%)</style>\n- 1 : [Vibration] 위력 부여값 +1\n- 2 : [Vibration] 횟수 부여값 +1\n- 3 : [Combustion] 위력 부여값 +1\n- 4 : [Combustion] 횟수 부여값 +1\n[WhenUse] [EvolvingManual]이 있거나 대상의 [DuelEdgeAlly]가 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [DuelEdgeAlly], [WhenUse], [Combustion], [Vibration], [EvolvingManual], [SuperCoin]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [BeforeUse] If target has 5 [DuelEdgeAlly], activate "Sezionatura di Cervo" instead (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] Gain the following effects based on [DuelEdgeAlly] Stack on target:\n- <style="highlight">Deal +6% damage for every Stack (max 30%)</style>\n- 1+ [DuelEdgeAlly]: Inflict +1 more [Vibration] Potency\n- 2+ [DuelEdgeAlly]: Inflict +1 more [Vibration] Count\n- 3+ [DuelEdgeAlly]: Inflict +1 more [Combustion] Potency\n- 4+ [DuelEdgeAlly]: Inflict +1 more [Combustion] Count\n[WhenUse] If this unit has [EvolvingManual], or if target has 3+ [DuelEdgeAlly], convert all Coins on this Skill to [SuperCoin]s
   PL: [BeforeUse] Jeśli [DuelEdgeAlly] celu wynosi 5, aktywuje się jako ‘Sezionatura di Cervo’ (1 raz na turę)\n[WhenUse] Od sumy efektów [Combustion] i [Vibration] celu: <style="highlight">za każde 6 pkt moc monety +1 (maks. 2)</style>\n[WhenUse] Zależnie od wartości efektu [DuelEdgeAlly] celu zyskuje wszystkie poniższe efekty\n<style="highlight">- Obrażenia +6% za każdy punkt wartości (maks. 30%)</style>\n- 1: nakładana moc efektu [Vibration] +1\n- 2: nakładany licznik efektu [Vibration] +1\n- 3: nakładana moc efektu [Combustion] +1\n- 4: nakładany licznik efektu [Combustion] +1\n[WhenUse] Jeśli ma efekt [EvolvingManual] lub [DuelEdgeAlly] celu wynosi co najmniej 3, wszystkie monety zmieniają się: [SuperCoin]
358. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">3</style> 부여, [Combustion] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Combustion] and +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">3</style>, [Combustion] (licznik +2)
359. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여, [Vibration] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">3</style>, [Vibration] (licznik +2)
360. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [EvolvingManual] 1당, 피해량 <style="highlight">+25%</style> (최대 <style="highlight">75%</style>)
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EvolvingManual]
   znaczenie tagów: [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: Deal <style="highlight">+25%</style> damage for every [EvolvingManual] on self (max <style="highlight">75%</style>)
   PL: Obrażenia <style="highlight">+25%</style> za każdy punkt efektu [EvolvingManual] (maks. <style="highlight">75%</style>)
361. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])<style="highlight"></style>
362. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
363. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [EvolvingManual]이 있거나 대상의 [DuelEdgeAlly]가 3 이상이면, [VibrationExplosion] <style="highlight">2회</style>. 대상의 [Vibration] 횟수 <style="highlight">2</style> 감소
   źródło: Skills_personality-07.json :: dataList[id=1071603].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EvolvingManual], [DuelEdgeAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this unit has [EvolvingManual], or if target has 3+ [DuelEdgeAlly], trigger [VibrationExplosion] <style="highlight">2 times</style>; then, reduce target's [Vibration] Count by <style="highlight">2</style>
   PL: [OnSucceedAttack] Jeśli ma efekt [EvolvingManual] lub [DuelEdgeAlly] celu wynosi co najmniej 3, wywołuje: [VibrationExplosion] <style="highlight">(2 razy)</style>. [Vibration] celu: licznik -<style="highlight">2</style>
364. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 세치오나투라 디 체르보
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].name ; dataList[id=1071606].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Sezionatura di Cervo
   PL: Sezionatura di Cervo
365. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WhenUse]\n- ([EvolvingManual] - 1)만큼 공격 가중치 증가 (최대 2)\n- 메인 타겟의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n- 공격 대상이 1이면, 피해량 +15% (집중 전투인 경우, 부위로 판정)\n- 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +15% (집중 전투인 경우, 부위로 판정)\n[EndSkill]\n- 메인 타겟이 보유한 [DuelEdgeAlly] 전부 소모\n- [EvolvingManual] 1 얻음. 메인 타겟 사망 시, 대신 2 얻음
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [EvolvingManual], [Combustion], [Vibration], [EndSkill], [DuelEdgeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates
   EN: [WhenUse]\n- Gain +([EvolvingManual] - 1) Atk Weight (max 2)\n- Coin Power +1 for every 6 ([Combustion] + [Vibration]) on the main target (max 2)\n- When attacking just 1 target, deal +15% damage (for Focused Encounters, 1 Part)\n- Deal +15% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n\n[EndSkill]\n- Consume all [DuelEdgeAlly] on the main target\n- Gain 1 [EvolvingManual]. If the main target is defeated, gain 2 [EvolvingManual] instead
   PL: [WhenUse]\n- Waga ataku rośnie o ([EvolvingManual] - 1) (maks. 2)\n- Za każde 6 pkt sumy efektów [Combustion] i [Vibration] głównego celu: moc monety +1 (maks. 2)\n- Przy 1 celu ataku: obrażenia +15% (w skupionej walce liczone według części)\n- Obrażenia +15% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[EndSkill]\n- Zużywa całość efektu [DuelEdgeAlly] głównego celu\n- Zyskuje: [EvolvingManual] 1. Po śmierci głównego celu zamiast tego 2
366. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여, [Combustion] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3, [Combustion] (licznik +3)
368. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +3)
370. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnStartCoin] [EvolvingManual] 1당, 이 코인의 위력 +1 (최대 3)
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [EvolvingManual]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: [OnStartCoin] This Coin gains Coin Power +1 for every [EvolvingManual] (max 3)
   PL: [OnStartCoin] Moc tej monety +1 za każdy punkt efektu [EvolvingManual] (maks. 3)
373. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 354 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=3].coinlist[#3].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
375. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WhenUse]\n- ([EvolvingManual] - 1)만큼 공격 가중치 증가 (최대 2)\n- 메인 타겟의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 <style="highlight">3</style>)\n- 공격 대상이 1이면, 피해량 <style="highlight">+25%</style> (집중 전투인 경우, 부위로 판정)\n- 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 <style="highlight">+25%</style> (집중 전투인 경우, 부위로 판정)\n[EndSkill]\n- 메인 타겟이 보유한 [DuelEdgeAlly] 전부 소모\n- [EvolvingManual] 1 얻음. 메인 타겟 사망 시, 대신 2 얻음
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [EvolvingManual], [Combustion], [Vibration], [EndSkill], [DuelEdgeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates
   EN: [WhenUse]\n- Gain +([EvolvingManual] - 1) Atk Weight (max 2)\n- Coin Power +1 for every 6 ([Combustion] + [Vibration]) on the main target (max <style="highlight">3</style>)\n- When attacking just 1 target, deal +<style="highlight">25</style>% damage (for Focused Encounters, 1 Part)\n- Deal +<style="highlight">25</style>% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n\n[EndSkill]\n- Consume all [DuelEdgeAlly] on the main target\n- Gain 1 [EvolvingManual]. If the main target is defeated, gain 2 [EvolvingManual] instead
   PL: [WhenUse]\n- Waga ataku rośnie o ([EvolvingManual] - 1) (maks. 2)\n- Za każde 6 pkt sumy efektów [Combustion] i [Vibration] głównego celu: moc monety +1 (maks. <style="highlight">3</style>)\n- Przy 1 celu ataku: obrażenia <style="highlight">+25%</style> (w skupionej walce liczone według części)\n- Obrażenia <style="highlight">+25%</style> za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[EndSkill]\n- Zużywa całość efektu [DuelEdgeAlly] głównego celu\n- Zyskuje: [EvolvingManual] 1. Po śmierci głównego celu zamiast tego 2
376. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">4</style> 부여, [Combustion] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Combustion] and +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">4</style>, [Combustion] (licznik +3)
378. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여, [Vibration] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">4</style>, [Vibration] (licznik +3)
380. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnStartCoin] [EvolvingManual] 1당, 이 코인의 위력 +1 (최대 3)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [EvolvingManual]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: [OnStartCoin] This Coin gains Coin Power +1 for every [EvolvingManual] (max 3)<style="highlight"></style>
   PL: [OnStartCoin] Moc tej monety +1 za każdy punkt efektu [EvolvingManual] (maks. 3)<style="highlight"></style>
383. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion] <style="highlight">3회</style>. 대상의 [Vibration] 횟수 <style="highlight">3</style> 감소
   źródło: Skills_personality-07.json :: dataList[id=1071606].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] <style="highlight">3 times</style>; then, reduce target's [Vibration] Count by <style="highlight">3</style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] <style="highlight">(3 razy)</style>. [Vibration] celu: licznik -<style="highlight">3</style>
385. [Obrona (ulepszenia 1,4) — nazwa] 검끝 재기
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=1].name ; dataList[id=1071604].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Measuring Blade Reach
   PL: Mierzenie zasięgu ostrza
386. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n대상의 [DuelEdgeAlly] 1당 피해량 +10% (최대 50%)
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [DuelEdgeAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates
   EN: [DuelCounter]\nDeal +10% damage for every [DuelEdgeAlly] on target (max 50%)
   PL: [DuelCounter]\nObrażenia +10% za każdy punkt efektu [DuelEdgeAlly] celu (maks. 50%)
387. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여 (턴당 2회)
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1 (2 razy na turę)
388. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)
389. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n대상의 [DuelEdgeAlly] 1당 피해량 <style="highlight">+20%</style> (최대 <style="highlight">100%</style>)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [DuelEdgeAlly], [WhenUse], [Combustion], [Vibration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [DuelCounter]\nDeal +<style="highlight">20</style>% damage for every [DuelEdgeAlly] on target (max <style="highlight">100</style>%)\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>
   PL: [DuelCounter]\nObrażenia <style="highlight">+20%</style> za każdy punkt efektu [DuelEdgeAlly] celu (maks. <style="highlight">100%</style>)\n<style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. 2)</style>
390. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion] (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1 (2 razy na turę)<style="highlight"></style>
391. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)<style="highlight"></style>
392. [Obrona (ulepszenia 1,4) — nazwa] 지키겠습니다.
   źródło: Skills_personality-07.json :: dataList[id=1071605].levelList[level=1].name ; dataList[id=1071605].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: I Will Protect.
   PL: Obronię.
393. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬
   źródło: Skills_personality-07.json :: dataList[id=1071605].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportProtect]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense
   EN: [CanDuelGuard]\n[SupportProtect] exclusive Skill
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [SupportProtect]
394. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-07.json :: dataList[id=1071605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
395. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n<style="highlight">[WhenUse]\n- [Protection] 2 얻음 (턴당 1회)\n- [SupportProtect]로 보호한 대상의 정신력 5 회복</style>
   źródło: Skills_personality-07.json :: dataList[id=1071605].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [SupportProtect], [WhenUse], [Protection]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection
   EN: [CanDuelGuard]\n[SupportProtect] exclusive Skill\n<style="highlight">[WhenUse]\n- Gain 2 [Protection] (once per turn)\n- Heal 5 SP for the unit protected by the [SupportProtect]</style>
   PL: [CanDuelGuard]\nUmiejętność tylko dla efektu [SupportProtect]\n<style="highlight">[WhenUse]\n- Zyskuje: [Protection] 2 (1 raz na turę)\n- Cel chroniony przez efekt [SupportProtect] odzyskuje 5 pkt Poczytalności</style>
396. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Pasywka bojowa (od ulepszenia 1) — nazwa] 듀엘로 디스페라토
   źródło: Passives.json :: dataList[id=1071602].name
   limit: do 40 znaków
   EN: Duello Disperato
   PL: Duello Disperato
398. [Pasywka bojowa (od ulepszenia 1) — opis] 적에게 기본 스킬 종료 시,\n- 대상이 (다른 부위를 포함하여) [DuelEdgeAlly]를 보유한 상태로 사망했으면, [EvolvingManual] 1 얻음\n- 메인 타겟이 사망하지 않았으면, 메인 타겟에 [DuelEdgeAlly] 1 부여. 해당 대상과 합을 했으면, 대신 2 부여\n\n[DuelEdgeAlly]를 보유한 대상과 합 시작 시,\n대상의 [DuelEdgeAlly] 수치만큼 정신력 회복 (턴당 최대 5)
   źródło: Passives.json :: dataList[id=1071602].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [DuelEdgeAlly], [EvolvingManual]
   znaczenie tagów: [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: At Base Skill End against an enemy:\n- If the target is defeated while having [DuelEdgeAlly] (on any of its Parts), gain 1 [EvolvingManual]\n- If the main target isn't defeated, inflict 1 [DuelEdgeAlly] on the main target; if there was a Clash against the said main target using the said Base Skill, inflict 2 [DuelEdgeAlly] on the main target instead\n\nAt Clash Start against a target that has [DuelEdgeAlly], heal SP equal to [DuelEdgeAlly] Stack on target (max 5 per turn)
   PL: Po zakończeniu umiejętności podstawowej przeciw wrogowi:\n- Jeśli cel ginie, mając efekt [DuelEdgeAlly] (także na innej części), zyskuje: [EvolvingManual] 1\n- Jeśli główny cel żyje, nakłada na niego: [DuelEdgeAlly] 1. Po starciu z tym celem zamiast tego 2\n\nNa początku starcia z celem z efektem [DuelEdgeAlly]\nodzyskuje Poczytalność równą wartości efektu [DuelEdgeAlly] celu (maks. 5 na turę)
399. [Pasywka bojowa (od ulepszenia 1) — nazwa] 필사의 분전
   źródło: Passives.json :: dataList[id=1071603].name
   limit: do 40 znaków
   EN: Desperate Struggle
   PL: Rozpaczliwa Walka
400. [Pasywka bojowa (od ulepszenia 1) — opis] 거미집 엄지 아비 로쟈가 전장에 있을 경우, 다음 효과 발동\n(자신이 패닉 또는 흐트러진 턴 제외)\n- 거미집 엄지 아비 로쟈가 [FutureEyeOnRodion]이 있을 때 적에게 기본 스킬 적중 시,\n해당 공격 종료 시점에 대상에게 ‘팔레르모 스파다’로 일방 공격 (턴당 1회)\n- 전투 시작 시 거미집 엄지 아비 로쟈가 [FutureEyeOffRodion]이 있는 상태에서 적으로부터 일방 공격으로 지정된 스킬이 있으면,\n거미집 엄지 제자 히스클리프가 [SupportProtect] 1 얻음\n(이 [SupportProtect]는 거미집 엄지 아비 로쟈를 대상으로만 발동)
   źródło: Passives.json :: dataList[id=1071603].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOnRodion], [FutureEyeOffRodion], [SupportProtect]
   znaczenie tagów: [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [SupportProtect] = 원호 방어 / Assist Defense
   EN: If The House of Spiders: The Thumb Nursefather Rodion is on the field, activate the following:\n(Does not activate in turns where this unit is Panicked or Staggered)\n- When The Thumb Nursefather Rodion (that has [FutureEyeOnRodion]) hits an enemy with a Base Skill, at its Attack End, follow up with "La Spada di Palermo" as an Unopposed Attack against the target (once per turn)\n- Combat Start: When The Thumb Nursefather Rodion (that has [FutureEyeOffRodion]) is targeted by an enemy's Unopposed Skill, The Thumb Apprentice Heathcliff gains 1 [SupportProtect]\n(This [SupportProtect] activates only for The House of Spiders: The Thumb Nursefather Rodion)
   PL: Jeśli Tożsamość Rodion (Ojciec Kciuka) jest na polu walki, działa:\n(poza turami, w których ta jednostka jest w panice lub przełamaniu)\n- Gdy Rodion (Ojciec Kciuka), mając efekt [FutureEyeOnRodion], trafi wroga umiejętnością podstawową,\npo tym ataku atakuje cel jednostronnie: ‘La Spada di Palermo’ (1 raz na turę)\n- Jeśli na początku walki Rodion (Ojciec Kciuka) ma efekt [FutureEyeOffRodion], a wróg wymierzył w nią umiejętność jako atak jednostronny,\nHeathcliff (Uczeń Kciuka) zyskuje: [SupportProtect] 1\n(ten efekt [SupportProtect] działa tylko na Tożsamość Rodion, Ojca Kciuka)
401. [Pasywka bojowa (od ulepszenia 1) — nazwa] 재회[再会] - 엄지
   źródło: Passives.json :: dataList[id=1071604].name
   limit: do 40 znaków
   EN: Saikai [再会] - The Thumb
   PL: Ponowne Spotkanie - Kciuk
402. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 시작 시 사망한 상태거나 전투 중 사망 시,\n거미집의 검 료슈 인격이 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 기본 스킬로 합 승리 시 [Vibration] 2를 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (턴당 2회)
   źródło: Passives.json :: dataList[id=1071604].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [SojiRyoshuEchoPast], [Vibration], [VibrationExplosion]
   znaczenie tagów: [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- On Clash Win using a Base Skill, inflict 2 [Vibration] and trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (2 times per turn)
   PL: Jeśli na początku etapu jednostka nie żyje lub gdy ginie w walce,\nTożsamość Ryōshū (Ostrze Domu Pająków) zyskuje poniższe efekty\n- Zyskuje: [SojiRyoshuEchoPast] 1\n- Po wygranym starciu umiejętnością podstawową nakłada: [Vibration] 2 i wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (2 razy na turę)
403. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Lust, posiadane 2× Sloth) — nazwa] 팔레르모 검술
   źródło: Passives.json :: dataList[id=1071601].name
   limit: do 40 znaków
   EN: Palermitan Style
   PL: Styl Palermitański
404. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Lust, posiadane 2× Sloth) — opis] 자신의 [EvolvingManual]과 메인 타겟 적의 [DuelEdgeAlly] 수치 합에 따라 다음 효과 전부 얻음\n- 수치 1당, 기본 스킬로 가하는 피해량 +3% (최대 15%)\n- 1 : 합 위력 +1\n- 2 : 기본 스킬의 기본 위력 +1\n- 3 : 기본 스킬 공격 적중 시, 다음 턴에 [SeveredTendonAlly] 1 부여\n- 4 : 기본 스킬의 최종 위력 +1\n- 5 : 기본 스킬의 피해량 +15%\n\n자신의 [EvolvingManual]과 자신을 공격하는 적의 [DuelEdgeAlly] 수치 합 1당, 받는 피해량 -3% (최대 -15%)
   źródło: Passives.json :: dataList[id=1071601].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [EvolvingManual], [DuelEdgeAlly], [SeveredTendonAlly]
   znaczenie tagów: [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook; [DuelEdgeAlly] = 결투 고조 / The Duel Escalates; [SeveredTendonAlly] = 힘줄 절단 / Severed Tendon
   EN: Gain the following effects based on ([EvolvingManual] on self + [DuelEdgeAlly] on the main target)\n- Base Skills deal +3% damage for every combined Stack (max 15%)\n- 1+ Stack: Clash Power +1\n- 2+ Stack: Base Skills gain Base Power +1\n- 3+ Stack: On Hit using a Base Skill, inflict 1 [SeveredTendonAlly] next turn\n- 4+ Stack: Base Skills gain Final Power +1\n- 5+ Stack: Base Skills deal +15% damage\n\nTake -3% damage for every ([EvolvingManual] on self + [DuelEdgeAlly] on the enemy attacking this unit) (max -15%)
   PL: Zależnie od sumy wartości efektu [EvolvingManual] na sobie i efektu [DuelEdgeAlly] głównego wrogiego celu zyskuje wszystkie poniższe efekty\n- Za każdy punkt sumy obrażenia umiejętności podstawowych +3% (maks. 15%)\n- 1: siła starcia +1\n- 2: moc bazowa umiejętności podstawowych +1\n- 3: przy trafieniu umiejętnością podstawową nakłada na następną turę: [SeveredTendonAlly] 1\n- 4: moc końcowa umiejętności podstawowych +1\n- 5: obrażenia umiejętności podstawowych +15%\n\nOtrzymywane obrażenia -3% za każdy punkt sumy efektu [EvolvingManual] na sobie i efektu [DuelEdgeAlly] atakującego wroga (maks. -15%)
405. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — nazwa] 일대일 결투라면…
   źródło: Passives.json :: dataList[id=1071621].name
   limit: do 40 znaków
   EN: In One-on-one Duels...
   PL: W pojedynku jeden na jednego…
406. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — opis] 속도가 가장 빠른 아군 1명이 기본 공격 스킬로 합 승리 시,\n대상 적의 [Combustion] 횟수 1 증가 (턴당 1회)\n- 엄지 소속 인격에게 우선 적용\n- 엄지 소속 인격이면 효과가 강화되어, 대신 대상의 [Combustion] 횟수와 [Vibration] 횟수 1 증가\n- 전투 시작 시 적이 1명만 있으면(환상체일 경우, 본체 기준), 이 패시브 효과로 부여하는 [Combustion] 횟수와 [Vibration] 횟수 +1
   źródło: Passives.json :: dataList[id=1071621].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: 1 ally with the fastest Speed: On Clash Win using Base Attack Skills, inflict +1 [Combustion] Count on target (once per turn)\n- Prioritizes "The Thumb" Identities\n- If the ally is "The Thumb" Identity, inflict +1 [Combustion] Count and [Vibration] Count instead\n- Combat Start: If there is only 1 enemy on the field, (for Abnormalities, a Core), this effect inflicts +1 more [Combustion] Count and [Vibration] Count
   PL: Gdy 1 najszybszy sojusznik wygra starcie podstawową umiejętnością ataku,\n[Combustion] wrogiego celu: licznik +1 (1 raz na turę)\n- Najpierw dotyczy Tożsamości Kciuka\n- Dla Tożsamości Kciuka efekt jest silniejszy: [Combustion] i [Vibration] celu: licznik +1\n- Jeśli na początku walki jest tylko 1 wróg (u Anomalii liczy się Korpus), licznik efektów [Combustion] i [Vibration] nakładany tą pasywką +1
407. [Kwestia głosowa [get_10716_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=get_10716_1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Kwestia głosowa [get_10716_1] (Identity Acquisition)] …천하고 비루했던 나에게 잘 곳과 먹을 것을 줬어. 평생 꿈도 못 꿔봤을 굉장한 검술도… 가르쳐주셨지.\n알아. 안다고… 근데 난… 언제까지 이렇게 살아야 하는 거냐?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=get_10716_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... But she took me in and put a roof over my head. Fed me. Taught me this... bloody incredible swordfighting style—the sort a lowly vagrant like me would never have had the chance to learn.\nI know that. Shite, I know that, but... is this how the rest of my life's gonna go?
   PL: …Takiemu nędznemu i nikczemnemu jak ja dała, gdzie spać i co jeść. Nauczyła mnie nawet… niesamowitej szermierki, o jakiej w życiu bym nie marzył.\nWiem. Wiem przecież… ale ja… jak długo mam tak żyć?
409. [Kwestia głosowa [lobby_morning_10716_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_morning_10716_1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Kwestia głosowa [lobby_morning_10716_1] (Morning Greeting)] 아직 주무시네. 하긴 이 독한 술들을 몇 병이나 퍼마셨으니… 깰려면 네 시간은 더 걸리겠지. 빨리 치우고, 해장할 만한 베이컨 샌드위치라도 만들어서…\n하아… 관두자. 저번에 맛대가리 없다고 처맞았으면 됐지. 뭘 또 만들겠다고…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_morning_10716_1].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: She's takin' a proper kip in there, ain't she? Well... Don't see her gettin' up for another 4 hours—downin' bottles of firewater'll do that. Got to clean it all up sharpish and I might have some time to whip up a bacon sandwich for her hangover...\n*sigh* What the hell am I doing? She's already thrashed me for a "bad" sandwich last time... No need to fuck myself over for nothin'.
   PL: Jeszcze śpi. W sumie wychlała ile butelek tej mocnej wódy… Obudzi się pewnie za jakieś cztery godziny. Szybko posprzątam i zrobię coś na kaca, choćby kanapkę z bekonem…\nHaaa… Daj spokój. Dość, że ostatnio dostałem łomot, bo była niedobra jak cholera. Po co znowu coś robić…
411. [Kwestia głosowa [lobby_noon_10716_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_noon_10716_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Kwestia głosowa [lobby_noon_10716_1] (Afternoon Greeting)] 분명 이 시간에 가르쳐주신다고 하셨는데 복도에도 안 계신 걸 보면… 중앙쪽 분들이 과제를 내려주신 건가?\n…뭔 생각을 하냐. 그냥 시킨 대로 기다려야지…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_noon_10716_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Where'd she go? Pretty sure now's about time she said she'd begin my training session... Is she on an assignment from the esteemed central division?\n... Nah, I ain't supposed to think. Guess it's standby time 'til she returns, as I'm told...
   PL: Przecież mówiła, że o tej porze będzie mnie uczyć, a nie ma jej nawet w Korytarzu… Może ci z centrali zlecili jej jakieś zadanie?\n…Co ja myślę. Mam czekać, jak kazała, i tyle…
413. [Kwestia głosowa [lobby_night_10716_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_night_10716_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Kwestia głosowa [lobby_night_10716_1] (Evening Greeting)] 아이씨… 벌써 저녁이잖아… 늦게 들어왔다고 스승님한테 개같이 처맞겠네… 하…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=lobby_night_10716_1].dlg
   limit: do 150 znaków
   EN: Oh bollocks, the sun's setting already...? I 'spose Master'll beat me like a dog for coming home late... *sigh*
   PL: Kurde… już wieczór… Mistrzyni stłucze mnie jak psa, że późno wróciłem… Ha…
415. [Kwestia głosowa [smalltalk_10716_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Kwestia głosowa [smalltalk_10716_1] (Chatter #1)] 흉내일 뿐이라고 해도 상관없어. 애초에 강해지고 싶어서 팔레르모를 단련하고 있는 것도 아니니까.\n스승님이 짖으라면 짖고, 물라면 물 수 있는 사냥개. 그거면 된 거야. 시킨 대로 해낼 수 있으면 그만이라고.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It don't matter even if I'm just a pale imitation. Gettin' stronger ain't what I'm trainin' my Palermitan Style for, anyway.\nIf Master tells me to bark, I bark. She tells me to bite, I bite and don't let go 'til she says so... That's what I am. A hunting dog's all I need to be.
   PL: Nieważne, że to tylko naśladownictwo. I tak nie ćwiczę szkoły Palermo dlatego, że chcę być silny.\nPies myśliwski, który zaszczeka, jak mistrzyni każe szczekać, i ugryzie, jak każe gryźć. To wystarczy. Wystarczy, że zrobię, co każą.
417. [Kwestia głosowa [smalltalk_10716_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_2].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Kwestia głosowa [smalltalk_10716_2] (Chatter #2)] 매번 티켓은 훨씬 잘 했다고 갈구더니… 쯧. 뭐가 뭔지 모르겠네. 싱클레어 그 자식 가르쳐주는 거 보니까 아예 다른 검술이잖아?\n…뭐, 됐나. 어차피 집 나가신 요시히데, 그자의 검술만 배끼면 되니까. 시킨 대로만 하자. 시킨 대로만.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_2].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Master's always on me about "Ticket," about how she's always been a better student than I am... But the techniques that Ticket lady's teachin' Sinclair—that ain't Master's Palermitan Style at all. What the hell is goin' on?\n... Well, not for me to pick it apart, is it? I only need to copy that runaway Yoshihide's style. Right, just do as I'm told... <i>exactly</i> as I'm told.
   PL: Ciągle mi wypomina, że Los radziła sobie dużo lepiej… tsk. Nic z tego nie rozumiem. Patrząc, jak uczy tego gnojka Sinclaira, to przecież zupełnie inna szermierka?\n…E tam, nieważne. I tak mam tylko podrobić szermierkę tej, co uciekła z domu, Yoshihide. Robić, co każą. Tylko to, co każą.
419. [Kwestia głosowa [smalltalk_10716_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_3].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Kwestia głosowa [smalltalk_10716_3] (Chatter #3)] 요시히데, 그자와 협력하고 있는 회사랑 해결사 사무소 목록은 어떻게든 손에 넣었습니다… 그런데 치른 값에 비해 내용이 너무 자세합니다. 정보를 일부러 풀어둔 것처럼… <color=#923838>뭐, 어때. 허술하면 잘 된 거지. 또 감이니 뭐니, 염병 떨지 말고 훈련이나 열심히 해.</color> …알겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_3].dlg
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <color=#923838>, </color>, \n
   EN: I've acquired the name of the company Yoshihide's collaborating with and the list of Fixer Offices on their payroll. But if I may—something's off, Master. The intel's too detailed for the cost I've paid to acquire them. Could it be that they leaked this intel on purpose, intending us to learn of this—\n<color=#923838>Yeah? So what? They obviously weren't being careful, lucky us! Ya gotta quit whining about that "gut-feeling" and all that crap. Keep your damn head down, keep trainin' like I told ya.</color>\nUnderstood, Master.
   PL: Jakoś zdobyłem listę firm i biur Fikserów, które współpracują z Yoshihide… Ale jak na cenę, jaką zapłaciłem, informacje są zbyt szczegółowe. Jakby ktoś je celowo puścił…\n<color=#923838>No i co z tego? Jak się nie pilnują, tym lepiej. Nie odstawiaj znowu cyrków z przeczuciami, tylko trenuj porządnie.</color> …Rozumiem.
421. [Kwestia głosowa [smalltalk_10716_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_4].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Kwestia głosowa [smalltalk_10716_4] (Post-Uptie Chat 1)] 이스마엘 그 자식은 죽었고, 싱클레어는 배신했고… 제자 중에 남은 건 돈키호테 님… 이랑 파우스트 뿐. 도망치거나 죽이려면, 지금이 최적… 이겠지.\n…아냐. 일단 습격을 막아내고 난 뒤에, 지쳤을 때가 낫지 않나? 그래. 일단 지금은 스승님을 도와서…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_4].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Among the apprentices... Ishmael's bit the dust, Sinclair's turned his coat, and only... Miss Don Quixote and Faust remain. If I'm ever gettin' away from here, or killin' her.... now's the best time.\nNo, not yet. Might have a better shot at it after we fight off the assault. Yeah, she'll be proper done in by then. For now, focus on helping Master...
   PL: Ishmael, ta gnida, nie żyje, Sinclair zdradził… z uczniów zostały tylko pani Don Quixote… i Faust. Jeśli mam uciec albo zabić, to teraz jest najlepszy moment… chyba.\n…Nie. Czy nie lepiej, jak najpierw odeprzemy atak i będzie zmęczona? Tak. Na razie pomogę mistrzyni…
423. [Kwestia głosowa [smalltalk_10716_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_5].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Kwestia głosowa [smalltalk_10716_5] (Post-Uptie Chat 2)] 나를 향한 매질과 모든 조롱, 멸시는 견딜 수 있었어. 그까짓 거 참으면 그만이었으니까.\n그럼에도 스승님을 죽여야겠다고 생각한 이유는… 깨달아서 그래. 그 모든 폭력이 내게서 사라질 날이, 영원히 오지 않으리라는 걸.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=smalltalk_10716_5].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The thrashings, the humiliation, the scorn... I could endure 'em all. I just had to weather 'em like I always did an' let 'em pass over me.\nDespite all that, I decided to kill my master because... because I finally realized something. That her abuse was... here to stay.
   PL: Bicie, wszystkie drwiny, pogardę, wszystko to mogłem znieść. Wystarczyło zacisnąć zęby.\nA mimo to pomyślałem, że muszę zabić mistrzynię, bo… zrozumiałem. Że dzień, w którym cała ta przemoc mnie ominie, nigdy nie nadejdzie.
425. [Kwestia głosowa [neglect_10716_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=neglect_10716_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Kwestia głosowa [neglect_10716_1] (Idle)] …지금이라면, 죽일 수 있지 않을까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=neglect_10716_1].dlg
   limit: do 120 znaków
   EN: Maybe I can kill her now. Maybe this is my chance.
   PL: …Czy teraz nie dałbym rady jej zabić?
427. [Kwestia głosowa [gacksung_10716_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=gacksung_10716_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Kwestia głosowa [gacksung_10716_1] (Uptying)] 일대일 결투에선, 팔레르모를 익힌 제가 유리합니다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=gacksung_10716_1].dlg
   limit: do 120 znaków
   EN: In one-on-one duels, my Palermitan Style has the advantage.
   PL: W pojedynku jeden na jeden mam przewagę, bo znam szkołę Palermo.
429. [Kwestia głosowa [formation_10716_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=formation_10716_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Kwestia głosowa [formation_10716_1] (Deployment)] 전투의 예법대로, 한놈씩.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=formation_10716_1].dlg
   limit: do 120 znaków
   EN: As the propriety of honorable combat dictates... One daft prick at a time.
   PL: Zgodnie z etykietą walki, po jednym.
431. [Kwestia głosowa [battleentry_10716_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battleentry_10716_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Kwestia głosowa [battleentry_10716_1] (Stage Entry)] 이번 전투가 끝나면 반드시…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battleentry_10716_1].dlg
   limit: do 120 znaków
   EN: I swear, as soon as this battle's over, I'll...
   PL: Jak tylko skończy się ta walka, na pewno…
433. [Kwestia głosowa [battle_select_10716_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_select_10716_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Kwestia głosowa [battle_select_10716_1] (Viewed in Battle)] 강자를 상대할 땐, 힘으로 맞서지 말고, 칼끝을 걸어 흘려보낸다… 다수를 상대할 땐 자세를 낮추고…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_select_10716_1].dlg
   limit: do 170 znaków
   EN: <i>When faced with a superior opponent, lock and redirect the force of their attack... When outnumbered, lower the stance and...</i>
   PL: Przeciw silniejszemu nie stawiaj oporu siłą, zahacz sztychem i odprowadź cios… Przeciw wielu obniż postawę…
435. [Kwestia głosowa [battle_endcommand_10716_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_endcommand_10716_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Kwestia głosowa [battle_endcommand_10716_1] (Commencing Attack)] 이 궤적을 보고 떠올리시길.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_endcommand_10716_1].dlg
   limit: do 120 znaków
   EN: Observe the arcs of my blade and let them jog your memories.
   PL: Proszę spojrzeć na ten tor ostrza i sobie przypomnieć.
437. [Kwestia głosowa [battle_enemy_break_10716_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_enemy_break_10716_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Kwestia głosowa [battle_enemy_break_10716_1] (Enemy Stagger)] 역할대로.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_enemy_break_10716_1].dlg
   limit: do 120 znaków
   EN: Right, got to stick to my role.
   PL: Zgodnie z rolą.
439. [Kwestia głosowa [battle_break_10716_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_break_10716_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Kwestia głosowa [battle_break_10716_1] (Staggered)] 후우…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_break_10716_1].dlg
   limit: do 120 znaków
   EN: *exhale*
   PL: Fuu…
441. [Kwestia głosowa [battle_kill_10716_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_kill_10716_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Kwestia głosowa [battle_kill_10716_1] (Enemy Killed)] 재연할 뿐.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_kill_10716_1].dlg
   limit: do 120 znaków
   EN: And recreate what's come before.
   PL: Tylko odtwarzam.
443. [Kwestia głosowa [battle_dead_10716_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_dead_10716_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Kwestia głosowa [battle_dead_10716_1] (Death)] 아직… 완성되지 못한 탓에…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_dead_10716_1].dlg
   limit: do 120 znaków
   EN: All because... I wasn't... completed yet...
   PL: Bo jeszcze… nie jestem ukończony…
445. [Kwestia głosowa [choice_success_p_10716_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=choice_success_p_10716_2].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Kwestia głosowa [choice_success_p_10716_2] (Check Passed)] 명령하신 대로, 완수했습니다.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=choice_success_p_10716_2].dlg
   limit: do 120 znaków
   EN: It is done, as you have commanded me.
   PL: Wykonane, zgodnie z rozkazem.
447. [Kwestia głosowa [choice_fail_n_10716_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=choice_fail_n_10716_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Kwestia głosowa [choice_fail_n_10716_1] (Check Failed)] …죄송합니다, 스승님.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=choice_fail_n_10716_1].dlg
   limit: do 120 znaków
   EN: ... My sincerest apologies, Master.
   PL: …Przepraszam, mistrzyni.
449. [Kwestia głosowa [battle_clear_10716_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_clear_10716_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Kwestia głosowa [battle_clear_10716_1] (Victory Cry)] 후우… 내가 말했잖아. 다른 검술로는 결투에서 팔레르모의 가속을 따라올 수 없을 거라고.\n같은 자세를 천 번, 안 되면 만 번을 반복했어. 상대가 당신이라면, 적어도 지진 않아.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_clear_10716_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: *exhale* What'd I tell you? Other styles ain't keepin' up with how fast the Palermitan style accelerates in a duel.\nI've repeated each stance a thousand—and if that wasn't enough, ten thousand—times over. I won't lose... not to <i>you</i>.
   PL: Fuu… Mówiłem przecież. Żadna inna szermierka nie nadąży w pojedynku za przyspieszeniem szkoły Palermo.\nTę samą postawę powtarzałem tysiąc razy, a jak nie wychodziło, dziesięć tysięcy. Jeśli to ty, przynajmniej nie przegram.
451. [Kwestia głosowa [battle_clear_ex_10716_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_clear_ex_10716_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Kwestia głosowa [battle_clear_ex_10716_1] (Extra Conditions Fulfilled)] …이게 사람이 할 행동이었나? 아마 아니겠지. 키워준 은혜도 모르고, 등 뒤를 찌른 놈이 어떻게 사람이겠어.\n그래도… 절 원망하진 않으시겠죠. 당신은 죽어 마땅한 사람이었으니까.
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_clear_ex_10716_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Traitors like me don't deserve to be called human, do they? No, 'course not. What am I if not a thankless, ungrateful monster who stabbed his savior in the back?\nBut you wouldn't resent me for this, would you, Master? Because you were a horrible person who deserved to die.
   PL: …Czy tak postępuje człowiek? Pewnie nie. Jak ktoś, kto nie zna wdzięczności i wbił nóż w plecy temu, kto go wychował, może być człowiekiem?\nAle… nie będzie pani mieć do mnie żalu. Bo zasługiwała pani na śmierć.
453. [Kwestia głosowa [battle_defeat_10716_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_defeat_10716_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Kwestia głosowa [battle_defeat_10716_1] (Defeat Wail)] 이딴 식으로 뒈지기 전에 시도라도 해봤어야…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_KumoThumb_10716.json :: dataList[id=battle_defeat_10716_1].dlg
   limit: do 120 znaków
   EN: Should've at least taken a stab at it 'fore I bit the dust like this...
   PL: Zanim tak zdechłem, trzeba było chociaż spróbować…

## [000] Haute Couture:: Le Rouge King of Needleworks — Heathcliff — 오트쿠튀르:: 르루주 바느질의 왕
- ID Tożsamości: `10717` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 72 · szybkość: 2–6 / 3–6 / 3–7 / 3–7
- odporności: Slash ×2 (Fatal), Penetrate ×0,5 (Endured), Hit ×1 (Normal) · słowa kluczowe: Bleed, Charge

455. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르루주 바느질의 왕
   źródło: Personalities.json :: dataList[id=10717].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Rouge\nKing of\nNeedleworks
   PL: Haute Couture::\nKról Szycia Le Rouge
456. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities.json :: dataList[id=10717].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities.json :: dataList[id=10717].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Karta Tożsamości — opis] 히스클리프의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=10717].desc
   limit: do 120 znaków
   EN: Heathcliff's 17th Identity
   PL: Siedemnasta Tożsamość Heathcliffa
459. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 경사가 어떻고 위사가 저쨌니
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=1].name ; dataList[id=1071701].levelList[level=2].name ; dataList[id=1071701].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 2 · monety: 3 (+3)
   limit: do 50 znaków
   EN: Bla Bla Warp Bla, Yap Yap Weft Yap
   PL: Bla bla osnowa, ple ple wątek
460. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5
   PL: [WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 5, traci HP równe 2 x (5 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 5
461. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 4 증가
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +4 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +4)
462. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 230 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>\n[WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5
   PL: <style="highlight">Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 5, traci HP równe 2 x (5 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 5
464. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 4 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1071701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +4 [ChargeRougeAlly] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +4)<style="highlight"></style>
465. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NeedlekinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NeedlekinAlly] = 바늘이 / Needlekin
   EN: <style="highlight">[OnSucceedAttack] Deal Pierce damage equal to 1% of this Coin's final damage for every [NeedlekinAlly] Stack on self (min 1)</style>
   PL: <style="highlight">[OnSucceedAttack] Obrażenia od Przebicia równe 1% końcowych obrażeń tej monety za każdy pkt efektu [NeedlekinAlly] na sobie (min. 1)</style>
466. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치만큼 [NiddlePinAlly] 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071701].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NeedlekinAlly], [NiddlePinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NeedlekinAlly] = 바늘이 / Needlekin; [NiddlePinAlly] = 바늘못 / Naildle
   EN: [OnSucceedAttack] Inflict [NiddlePinAlly] on target equal to [NeedlekinAlly] Stack on self<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [NiddlePinAlly] (tyle, ile [NeedlekinAlly] na sobie)<style="highlight"></style>
469. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가\n<style="highlight">[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=4].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [Laceration]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)\n[WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5\n<style="highlight">[WhenUse] If target has 6+ [Laceration], Coin Power +1</style>
   PL: Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 5, traci HP równe 2 x (5 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 5\n<style="highlight">[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1</style>
471. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NeedlekinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NeedlekinAlly] = 바늘이 / Needlekin
   EN: [OnSucceedAttack] Deal Pierce damage equal to 1% of this Coin's final damage for every [NeedlekinAlly] Stack on self (min 1)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia od Przebicia równe 1% końcowych obrażeń tej monety za każdy pkt efektu [NeedlekinAlly] na sobie (min. 1)<style="highlight"></style>
472. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 땀수! 땀수! 땀수!
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].name ; dataList[id=1071702].levelList[level=2].name ; dataList[id=1071702].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 3 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Stitch! Per! Inch!
   PL: Ściegi! Na! Cal!
475. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 최대 체력의 2 x (10- 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 10으로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 7 소모하여 최종 위력 +2
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [WhenUse] At fewer than 10 [ChargeRougeAlly] Count, consume (2 x (10 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 10\n[WhenUse] Consume 7 [ChargeRougeAlly] Count on self to gain Final Power +2
   PL: [WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 10, traci HP równe 2 x (10 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 10\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 7), by zyskać: moc końcowa +2
476. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +2 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +2)
477. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
478. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 최대 체력의 2 x (10- 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 10으로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 7 소모하여 최종 위력 +2
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>\n[WhenUse] At fewer than 10 [ChargeRougeAlly] Count, consume (2 x (10 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 10\n[WhenUse] Consume 7 [ChargeRougeAlly] Count on self to gain Final Power +2
   PL: <style="highlight">Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 10, traci HP równe 2 x (10 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 10\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 7), by zyskać: moc końcowa +2
484. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1071702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +2 [ChargeRougeAlly] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +2)<style="highlight"></style>
485. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1071702].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1<style="highlight"></style>
486. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
487. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1071702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1071702].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1071702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1071702].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#3].coindescs[#0].desc ; dataList[id=1071702].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치만큼 [NiddlePinAlly] 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#3].coindescs[#1].desc ; dataList[id=1071702].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 4, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=2].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 10 미만이면, 최대 체력의 2 x (10- 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 10으로 증가\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 7 소모하여 최종 위력 +2\n<style="highlight">[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [Laceration]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)\n[WhenUse] At fewer than 10 [ChargeRougeAlly] Count, consume (2 x (10 - [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 10\n[WhenUse] Consume 7 [ChargeRougeAlly] Count on self to gain Final Power +2\n<style="highlight">[WhenUse] If target has 6+ [Laceration], Coin Power +1</style>
   PL: Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli [ChargeRougeAlly] ma licznik poniżej 10, traci HP równe 2 x (10 - obecny licznik efektu [ChargeRougeAlly])% maks. HP, a licznik efektu [ChargeRougeAlly] rośnie do 10\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 7), by zyskać: moc końcowa +2\n<style="highlight">[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1</style>
497. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071702].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 피크스티치 일부러 눈에 띄게 박았냐고?! 그렇게 쳐박아주마!
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].name ; dataList[id=1071703].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 90 znaków
   EN: Pick stitch too obvious, you say?! I'll pick-stitch your bum!
   PL: Ścieg ozdobny za bardzo widać?! To ci go wbiję w tyłek!
502. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [NiddlePinGather] 15당 공격 가중치 +1 (최대 2)\n[WhenUse] 이 스킬 가중치보다 낮은 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 최대 20까지 소모\n- 소모값 7당 코인 위력 +1 (최대 2)\n- 소모값 1당 이 스킬 피해량 +2%\n[EndSkill] ([NiddlePinGather]로 증가한 공격 가중치 x 15)만큼 자신의 [NiddlePinGather] 소모
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [NiddlePinGather], [ChargeRougeAlly], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [NiddlePinGather] = 작고 뾰족한 못 / Tiny and Sharp Nails; [ChargeRougeAlly] = 맥동 / Pulsation; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Gain Atk Weight +1 for every 15 [NiddlePinGather] on self (max 2)\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Consume up to 20 [ChargeRougeAlly] Count on self to apply the following effects:\n- Coin Power +1 for every 7 [ChargeRougeAlly] Count consumed (max 2)\n- Deal +2% damage using this Skill for every [ChargeRougeAlly] Count consumed\n[EndSkill] Consume [NiddlePinGather] on self equal to (Atk Weight gained from [NiddlePinGather] x 15)
   PL: [WhenUse] Za każde 15 punktów efektu [NiddlePinGather] na sobie: waga ataku +1 (maks. 2)\n[WhenUse] Za każdy cel poniżej wagi tej umiejętności: obrażenia +30% (w Starciu Skupionym liczone są części)\n[WhenUse] Zużywa maks. 20: [ChargeRougeAlly] (licznik)\n- Za każde 7 zużytych punktów: moc monety +1 (maks. 2)\n- Za każdy zużyty punkt: obrażenia tej umiejętności +2%\n[EndSkill] Zużywa: [NiddlePinGather] w ilości (przyrost wagi ataku z efektu [NiddlePinGather] x 15)
503. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가 (스킬당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +3 [ChargeRougeAlly] Count (once per Skill)
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +3) (1 raz na umiejętność)
504. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가 (스킬당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [NiddlePinAlly] 3 부여
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NiddlePinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle
   EN: [OnSucceedAttack] Inflict 3 [NiddlePinAlly]
   PL: [OnSucceedAttack] Nakłada: [NiddlePinAlly] 3
508. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 각 대상의 [NiddlePinAlly]이 5 이상이면, 대상의 [NiddlePinAlly]을 5 소모하여 다음 턴에 해당 대상에게 [NiddlePinnedAlly] 부여
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NiddlePinAlly], [NiddlePinnedAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle; [NiddlePinnedAlly] = 박제 상태 / Taxidermized
   EN: [OnSucceedAttack] If target has 5+ [NiddlePinAlly], consume 5 [NiddlePinAlly] on target to inflict [NiddlePinnedAlly] on the said target next turn (counted per target)
   PL: [OnSucceedAttack] Dla każdego celu: jeśli [NiddlePinAlly] wynosi co najmniej 5, zużywa na celu: [NiddlePinAlly] 5 i nakłada na ten cel na następną turę: [NiddlePinnedAlly]
509. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [NiddlePinGather] 15당 공격 가중치 +1 (최대 2)\n[WhenUse] 이 스킬 가중치보다 낮은 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 최대 20까지 소모\n- 소모값 7당 코인 위력 +1 (최대 2)\n- 소모값 1당 이 스킬 피해량 +2%\n[EndSkill] ([NiddlePinGather]로 증가한 공격 가중치 x 15)만큼 자신의 [NiddlePinGather] 소모
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeRougeAlly], [WhenUse], [NiddlePinGather], [EndSkill]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [NiddlePinGather] = 작고 뾰족한 못 / Tiny and Sharp Nails; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>\n[WhenUse] Gain Atk Weight +1 for every 15 [NiddlePinGather] on self (max 2)\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Consume up to 20 [ChargeRougeAlly] Count on self to apply the following effects:\n- Coin Power +1 for every 7 [ChargeRougeAlly] Count consumed (max 2)\n- Deal +2% damage using this Skill for every [ChargeRougeAlly] Count consumed\n[EndSkill] Consume [NiddlePinGather] on self equal to (Atk Weight gained from [NiddlePinGather] x 15)
   PL: <style="highlight">Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Za każde 15 punktów efektu [NiddlePinGather] na sobie: waga ataku +1 (maks. 2)\n[WhenUse] Za każdy cel poniżej wagi tej umiejętności: obrażenia +30% (w Starciu Skupionym liczone są części)\n[WhenUse] Zużywa maks. 20: [ChargeRougeAlly] (licznik)\n- Za każde 7 zużytych punktów: moc monety +1 (maks. 2)\n- Za każdy zużyty punkt: obrażenia tej umiejętności +2%\n[EndSkill] Zużywa: [NiddlePinGather] w ilości (przyrost wagi ataku z efektu [NiddlePinGather] x 15)
510. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +3 [ChargeRougeAlly] Count (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +3) (1 raz na umiejętność)<style="highlight"></style>
511. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [NiddlePinAlly] 3 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NiddlePinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle
   EN: [OnSucceedAttack] Inflict 3 [NiddlePinAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [NiddlePinAlly] 3<style="highlight"></style>
515. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [PenetrateTakeDamageUp] 1 부여</style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [PenetrateTakeDamageUp] 1</style>
516. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 각 대상의 [NiddlePinAlly]이 5 이상이면, 대상의 [NiddlePinAlly]을 5 소모하여 다음 턴에 해당 대상에게 [NiddlePinnedAlly] 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071703].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NiddlePinAlly], [NiddlePinnedAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle; [NiddlePinnedAlly] = 박제 상태 / Taxidermized
   EN: [OnSucceedAttack] If target has 5+ [NiddlePinAlly], consume 5 [NiddlePinAlly] on target to inflict [NiddlePinnedAlly] on the said target next turn (counted per target)<style="highlight"></style>
   PL: [OnSucceedAttack] Dla każdego celu: jeśli [NiddlePinAlly] wynosi co najmniej 5, zużywa na celu: [NiddlePinAlly] 5 i nakłada na ten cel na następną turę: [NiddlePinnedAlly]<style="highlight"></style>
517. [Umiejętność 4 (×0) (ulepszenie 2) — nazwa] 옆선 바깥에 박음선 두 줄 보이면 더블니들. 탈락!
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 12 · monety: 3 (+3)
   limit: do 90 znaków
   EN: Double stitching past the side seam? Double-needle! Rejected!
   PL: Dwa szwy za szwem bocznym? Podwójna igła. Odpada!
518. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [WideAreaRampage]\n이 스킬에서 적중시, 자신의 최대 체력의 8% 회복\n[WhenUse] 자신의 [NeedlekinAlly]를 모두 소모하여, 다음 턴에 자신과 자신을 제외한 무작위 아군 2명 에게 [PenetrateDamageUp] 1 부여\n- 르루주 소속에게 우선으로 적용됨 (편성 순)
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [WhenUse], [NeedlekinAlly], [PenetrateDamageUp]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [NeedlekinAlly] = 바늘이 / Needlekin; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [WideAreaRampage]\nOn Hit using this Skill, heal 8% HP\n[WhenUse] Consume all [NeedlekinAlly] on self to apply 1 [PenetrateDamageUp] to this unit and 2 other random allies next turn\n- Prioritizes "Le Rouge" Identities (in Deployment Order)
   PL: [WideAreaRampage]\nPrzy trafieniu tą umiejętnością odzyskuje 8% maks. HP\n[WhenUse] Zużywa wszystkie punkty efektu [NeedlekinAlly] na sobie i nakłada na następną turę na siebie i 2 innych losowych sojuszników: [PenetrateDamageUp] 1\n- Pierwszeństwo mają należący do Le Rouge (wg kolejności w składzie)
519. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +1 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +1)
520. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NiddlePinAlly] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NiddlePinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle
   EN: [OnSucceedAttack] Inflict 2 [NiddlePinAlly]
   PL: [OnSucceedAttack] Nakłada: [NiddlePinAlly] 2
521. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [NiddlePinAlly] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
523. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 1 증가
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [NiddlePinAlly] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071705].levelList[level=2].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Obrona (ulepszenia 1,4) — nazwa] 으드득…
   źródło: Skills_personality-07.json :: dataList[id=1071704].levelList[level=1].name ; dataList[id=1071704].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 7 · monety: 1 (+8)
   limit: do 40 znaków
   EN: Gnnnngh...
   PL: Grrrr…
526. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] 자신의 최대 체력의 20%를 소모하여, 다음 턴에 [Enhancement] 1 얻음 (턴당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071704].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [Enhancement]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [DuelCounter]\n[StartBattle] Consume 20% HP on self to gain 1 [Enhancement] next turn (once per turn)
   PL: [DuelCounter]\n[StartBattle] Traci HP równe 20% maks. HP i zyskuje na następną turę: [Enhancement] 1 (1 raz na turę)
527. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NiddlePinAlly] 2 부여
   źródło: Skills_personality-07.json :: dataList[id=1071704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle] 자신의 최대 체력의 20%를 소모하여, 다음 턴에 <style="highlight">[Enhancement] 2, [ChargeRougeAlly] 횟수 5</style> 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071704].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [Enhancement], [ChargeRougeAlly], [WhenUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [Enhancement] = 공격 위력 증가 / Attack Power Up; [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]
   EN: [DuelCounter]\n[StartBattle] Consume 20% HP on self to gain <style="highlight">2 [Enhancement] and +5 [ChargeRougeAlly] Count</style> next turn (once per turn)\n<style="highlight">[WhenUse] Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>
   PL: [DuelCounter]\n[StartBattle] Traci HP równe 20% maks. HP i zyskuje na następną turę: <style="highlight">[Enhancement] 2, [ChargeRougeAlly] (licznik 5)</style> (1 raz na turę)\n<style="highlight">[WhenUse] Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: moc końcowa +1 (maks. 2)</style>
529. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NiddlePinAlly] 2 부여<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [NiddlePinAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NiddlePinAlly] = 바늘못 / Naildle
   EN: [OnSucceedAttack] Inflict 2 [NiddlePinAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [NiddlePinAlly] 2<style="highlight"></style>
530. [Pasywka bojowa (od ulepszenia 1) — nazwa] 아직도 들리는 것 같은 클레임
   źródło: Passives.json :: dataList[id=1071702].name
   limit: do 60 znaków
   EN: Customer Complaints Haunting the Ears
   PL: Reklamacje, które wciąż dzwonią w uszach
531. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [ChargeRougeAlly] 횟수 10을 소모할 때마다 [ChargeRougeAlly] 위력 1 얻음\n\n턴 시작시 전장에 아군 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 있으면 [HowlingCocoonAlly] 1 증가\n\n턴 시작시 자신의 [HowlingCocoonAlly]이 최대치거나, 아군 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 [TransformSinclair]이 있으면,\n[HowlingCocoonAlly]을 [HowlingCocoonTwoAlly]으로 변경하고 아군 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 아래 효과 얻음\n- [RougeFamilySinclair] 1 얻음\n- '라 드망드(la demande)' 스킬 코인 적중 시 [ChargeRougeAlly] 횟수를 1 얻고, 자신의 최대 체력의 5%만큼 회복
   źródło: Passives.json :: dataList[id=1071702].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [HowlingCocoonAlly], [TransformSinclair], [HowlingCocoonTwoAlly], [RougeFamilySinclair]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [HowlingCocoonAlly] = 고치의 울음소리 - 미약 / Cry of the Cocoon - Frail; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [HowlingCocoonTwoAlly] = 고치의 울음소리 - 악성 / Cry of the Cocoon - Vicious; [RougeFamilySinclair] = 붉은 요람 / Crimson Cradle
   EN: Gain 1 [ChargeRougeAlly] Potency for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nTurn Start: If allied Haute Couture::The Crimson God of Le Rouge Sinclair is on the field, gain 1 [HowlingCocoonAlly]\n\nTurn Start: At max [HowlingCocoonAlly] Stack, or if allied Haute Couture::The Crimson God of Le Rouge Sinclair has [TransformSinclair], convert [HowlingCocoonAlly] into [HowlingCocoonTwoAlly]; then, allied Haute Couture::The Crimson God of Le Rouge Sinclair gains the following effects:\n- Gain 1 [RougeFamilySinclair]\n- On Hit using the "La Demande" Skill's Coins, gain +1 [ChargeRougeAlly] Count and heal 5% HP
   PL: Za każde łącznie 10 zużytych w walce punktów licznika efektu [ChargeRougeAlly] zyskuje: [ChargeRougeAlly] (moc 1)\n\nNa początku tury, jeśli na polu walki jest sojusznicza Tożsamość Sinclaira Haute Couture::Szkarłatny Bóg Le Rouge: [HowlingCocoonAlly] +1\n\nNa początku tury, jeśli [HowlingCocoonAlly] na sobie ma maksimum lub ta sojusznicza Tożsamość Sinclaira ma efekt [TransformSinclair],\n[HowlingCocoonAlly] zmienia się w [HowlingCocoonTwoAlly], a ta Tożsamość Sinclaira zyskuje poniższe efekty\n- Zyskuje: [RougeFamilySinclair] 1\n- Przy trafieniu monetą umiejętności ‘La Demande’ zyskuje: [ChargeRougeAlly] (licznik +1) i odzyskuje HP równe 5% maks. HP
532. [Pasywka bojowa (od ulepszenia 1) — nazwa] 핸드메이드 / 핸드 스티칭하라고!!!
   źródło: Passives.json :: dataList[id=1071703].name
   limit: do 90 znaków
   EN: Handmade? You want me to hand-stitch this?! HAND-STITCH???!!!
   PL: Ręcznie? Mam to szyć ręcznie?! RĘCZNIE???!!!
533. [Pasywka bojowa (od ulepszenia 1) — opis] 자신의 체력이 최대 체력의 3%만큼 감소할 때마다 [ChargeRougeAlly] 횟수 1 얻음 (턴당 최대 20)\n\n자신의 체력이 최대 체력의 1.5%만큼 감소할 때마다 [NiddlePinGather] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)
   źródło: Passives.json :: dataList[id=1071703].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [NiddlePinGather]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [NiddlePinGather] = 작고 뾰족한 못 / Tiny and Sharp Nails
   EN: Every time this unit loses 3% HP, gain +1 [ChargeRougeAlly] Count (max 20 per turn)\n\nEvery time this unit loses 1.5% HP, gain 1 [NiddlePinGather]\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (At 1 HP, Base Skill effects that consume HP will be activated for free)
   PL: Za każde utracone 3% maks. HP zyskuje: [ChargeRougeAlly] (licznik +1) (maks. 20 na turę)\n\nZa każde utracone 1,5% maks. HP zyskuje: [NiddlePinGather] 1\n\nUtrata HP z efektów własnych umiejętności podstawowych nie powoduje przełamania ani nie obniża HP poniżej 1 (przy 1 HP efekty uruchamiane zużyciem HP nadal działają)
534. [Pasywka bojowa (od ulepszenia 2) — nazwa] 핸드메이드 / 핸드 스티칭하라고!!!
   źródło: Passives.json :: dataList[id=1071713].name
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Pasywka bojowa (od ulepszenia 2) — opis] 자신의 체력이 최대 체력의 3%만큼 감소할 때마다 [ChargeRougeAlly] 횟수 1 얻음 (턴당 최대 20)\n\n자신의 체력이 최대 체력의 1.5%만큼 감소할 때마다 [NiddlePinGather] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n자신의 [NeedlekinAlly]가 3일 때 자신의 공격 스킬 종료시, 무작위 적에게 '옆선 바깥에 박음선 두 줄 보이면 더블니들. 탈락!' 스킬 사용
   źródło: Passives.json :: dataList[id=1071713].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [NiddlePinGather], [NeedlekinAlly]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [NiddlePinGather] = 작고 뾰족한 못 / Tiny and Sharp Nails; [NeedlekinAlly] = 바늘이 / Needlekin
   EN: Every time this unit loses 3% HP, gain +1 [ChargeRougeAlly] Count (max 20 per turn)\n\nEvery time this unit loses 1.5% HP, gain 1 [NiddlePinGather]\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (at 1 HP, Base Skill effects that consume HP will be activated for free)\n\nAt 3 [NeedlekinAlly], use the "Double stitching past the side seam? Double-needle! Rejected!" Skill on random enemies at Attack Skill End
   PL: Za każde utracone 3% maks. HP zyskuje: [ChargeRougeAlly] (licznik +1) (maks. 20 na turę)\n\nZa każde utracone 1,5% maks. HP zyskuje: [NiddlePinGather] 1\n\nUtrata HP z efektów własnych umiejętności podstawowych nie powoduje przełamania ani nie obniża HP poniżej 1 (przy 1 HP efekty uruchamiane zużyciem HP nadal działają)\n\nJeśli [NeedlekinAlly] na sobie wynosi 3, po zakończeniu własnej umiejętności ataku używa ‘Dwa szwy za szwem bocznym? Podwójna igła. Odpada!’ na losowym wrogu
536. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Lust) — nazwa] 스티치가 너무 균일하다고? 손 피크가 아니라고? 집합!!!
   źródło: Passives.json :: dataList[id=1071701].name
   limit: do 80 znaków
   EN: Too even, you say? Not pick-stitching, you say? Assemble!!!
   PL: Za równo, mówisz? Nie ręczny ścieg? Zbiórka!!!
537. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Lust) — opis] 턴 종료시, [NeedlekinAlly] 1 얻음
   źródło: Passives.json :: dataList[id=1071701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NeedlekinAlly]
   znaczenie tagów: [NeedlekinAlly] = 바늘이 / Needlekin
   EN: Turn End: Gain 1 [NeedlekinAlly]
   PL: Na koniec tury zyskuje: [NeedlekinAlly] 1
538. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Lust) — nazwa] 인치당 땀수 20 이상으로!!!
   źródło: Passives.json :: dataList[id=1071721].name
   limit: do 50 znaków
   EN: 20 stitches an inch, minimum!!!
   PL: Minimum 20 ściegów na cal!!!
539. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Lust) — opis] 속도가 가장 빠른 아군 1명의 기본 공격 스킬 적중시, [Laceration] 2 부여 (턴당 1회)\n- 해당 아군이 르루주 소속이면, [NiddlePinAlly] 1 추가 부여
   źródło: Passives.json :: dataList[id=1071721].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [NiddlePinAlly]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [NiddlePinAlly] = 바늘못 / Naildle
   EN: 1 ally with the fastest Speed: On Hit using Base Attack Skills, inflict 2 [Laceration] (once per turn)\n- If the said ally is a "Le Rouge" Identity, additionally inflict 1 [NiddlePinAlly]
   PL: Gdy 1 najszybszy sojusznik trafia umiejętnością ataku podstawowego, nakłada: [Laceration] 2 (1 raz na turę)\n- Jeśli ten sojusznik należy do Le Rouge, nakłada dodatkowo: [NiddlePinAlly] 1
540. [Kwestia głosowa [get_10717_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=get_10717_1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
541. [Kwestia głosowa [get_10717_1] (Identity Acquisition)] 아, 그러셔…? 기계로 처리한 봉제는 영혼이 없다…?\n오냐… 원하는 대로 해주마! 핸드메이드! 비스포크! 핸드쏜!!!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=get_10717_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ohh, is that right, mate...? No soul in machine stitching, eh...?\nRight, I'll give you your bloody handmade! HANDMADE! BESPOKE! HAND-SEWN!!
   PL: Ach tak…? Szycie maszynowe nie ma duszy…?\nNo to… masz, czego chciałeś! Handmade! Bespoke! Szyte ręcznie!!!
542. [Kwestia głosowa [lobby_morning_10717_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_morning_10717_1].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Kwestia głosowa [lobby_morning_10717_1] (Morning Greeting)] 이번 새 시즌은 원하는 대로, 닥치는 대로 기워낸다… 목소리가 말한 것처럼, 참아 줄 필요는 원래부터 없었던 거야…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_morning_10717_1].dlg
   limit: do 230 znaków
   EN: New season... I'm stitchin' up whatever I fancy, whatever I can get my hands on. Just like the Voice said... never had to put up with all that shite quietly in the first place...
   PL: W tym nowym sezonie zszywam, co chcę i co mi wpadnie w łapy… Jak mówił Głos, od początku nie musiałem niczego znosić…
544. [Kwestia głosowa [lobby_noon_10717_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_noon_10717_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Kwestia głosowa [lobby_noon_10717_1] (Afternoon Greeting)] …뭐 우는 소리. 들리지? 되게 처절하고… 뭔가, 달큰한 소리…!\n키힉, 배고파… 저걸… 씹어 먹을 거야!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_noon_10717_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Oi, hear that blubberin'? Sounds proper desperate, ain't it? And... a bit sweet, too...!\n*snicker* I'm starvin'... Gonna get my teeth into that... chew it right up!
   PL: …Coś płacze. Słyszysz? Tak rozpaczliwie… i jakoś tak, słodko…!\nHi, hi, głodny jestem… Przeżuję to… i zeżrę!
546. [Kwestia głosowa [lobby_night_10717_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_night_10717_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Kwestia głosowa [lobby_night_10717_1] (Evening Greeting)] 방직기… 키킥. 루프휠. 재봉틀… 큭, 크큭… 43200g… 아냐, 아니야… 다 치워! '수제'로 하라잖아, '수제'로… 끄흐흑… 대체 왜 찾는 건 기계면서 말은 수제라고 하는 거야… 어?!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=lobby_night_10717_1].dlg
   limit: do 350 znaków
   EN: Looms... heh. Loopwheels. Sewing machines... heh, heheh... 43200G... No, no, bugger that! Shift the lot! It's "handmade" they're after, innit? "HANDMADE"... Khh... Why do they keep bangin' on about "handmade" when what they're <i>actually</i> after are bleedin' machines... EH?!
   PL: Krosna… hi, hi. Dziewiarki. Maszyny do szycia… khe, khe, khe… 43200 g… Nie, nie… Wszystko precz! Mówili, że ma być ‘ręcznie’, ‘ręcznie’… Khhh… Czemu, do cholery, szukają maszynowego, a gadają, że ręczne… co?!
548. [Kwestia głosowa [smalltalk_10717_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Kwestia głosowa [smalltalk_10717_1] (Chatter #1)] 원래는 말이야… 자기가 잘 모르는 게 있으면 말을 아끼게 되거든? 근데… 꼭 있단 말이야. 자기가 알고 있는 게 손톱 만한데, 손바닥 전체를 알고 있다고 착각하는 것들이.\n…아… 꼭 그러면… 말이 많더라… 아니?! 말이 많은 것까진 괜찮지! 왜 죄다 틀린 말을 떳떳하게… 하는 거야…?!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_1].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Look... if you know sod all about somethin', you keep your gob shut, don't you? But there's always some smart-arsed git, innit? Knows a fingernail's worth, reckons he's got the whole bleedin' hand sussed.\n... And, oh, can't those buggers stop gabbin'... No! Gabbin' ain't even the problem! Why do they come out with nothin' but shite... and act like every bleedin' word's some big truth...?!
   PL: Normalnie to jest tak… jak ktoś się na czymś nie zna, to trzyma gębę na kłódkę, nie? Ale… zawsze się trafi taki. Co wie tyle co kot napłakał, a myśli, że zjadł wszystkie rozumy.\n…A… tacy to zawsze… dużo gadają… Nie?! Niech sobie gadają! Ale czemu z takim tupetem gadają same bzdury…?!
550. [Kwestia głosowa [smalltalk_10717_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_2].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Kwestia głosowa [smalltalk_10717_2] (Chatter #2)] 그 방식은 몇십 시즌 전에나 쓰던 건데… 아니, 예전엔 세탁하면 줄어드는 것 때문에 방축처리를 해달라고 하더니, 왜 요새는 방축처리를 안 한 걸 찾는 거야?
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_2].dlg
   limit: do 320 znaków
   EN: That's how they did it dozens of seasons back... Hang on. Them lot used to kick up a stink 'cause their clobber shrank in the wash. Had to be pre-shrunk, they said. Now they're after the stuff that ain't been treated? Can't they make up their mind?
   PL: Tak to się robiło parędziesiąt sezonów temu… Zaraz, kiedyś chcieli, żeby dekatyzować, bo się w praniu kurczy, to czemu teraz szukają niedekatyzowanego?
552. [Kwestia głosowa [smalltalk_10717_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_3].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Kwestia głosowa [smalltalk_10717_3] (Chatter #3)] 셀비지랑… 리지드는 다른 거라고…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_3].dlg
   limit: do 120 znaków
   EN: Selvedge... and rigid denim... ain't the same thing...
   PL: Brzeg fabryczny… i surowy denim… to nie to samo…
554. [Kwestia głosowa [smalltalk_10717_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_4].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Kwestia głosowa [smalltalk_10717_4] (Post-Uptie Chat 1)] 원하는 대로 손바느질해 줬잖아!!! 뭐?! 균일해서 기계 티가 난다고?! 이 개#%@!가! 이리 안 와?! 네놈 피부 위에서 직접 18땀을 재현해 주마! 이 바늘로!!!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_4].dlg
   limit: do 320 znaków
   EN: I sewed it by hand, just like you bloody asked!! What?! The stitches are too even, so a machine must've done it?! Get back here, you c$#%! I'll show you 18 premium stitches! Shit-ten and bugger-eight, straight into your skin! WITH THIS NEEDLE!!!
   PL: Przecież zszyłem ręcznie, jak chciałeś!!! Co?! Że za równe i widać maszynę?! Ty psi #%@!! Chodź no tu! Odtworzę ci osiemnaście ściegów na cal prosto na skórze! Tą igłą!!!
556. [Kwestia głosowa [smalltalk_10717_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_5].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
557. [Kwestia głosowa [smalltalk_10717_5] (Post-Uptie Chat 2)] 차심이 올라오는 가죽이 진짜지?! 당연히 크롬 태닝에 풀 아닐린이죠?! 풀그레인 아니면 취급 안 함?! 이제는 르루주라고 가죽으로까지 지&%?#을…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=smalltalk_10717_5].dlg
   limit: do 330 znaków
   EN: "Proper leather's got to show its teacore, hasn't it?!" "Chrome-tanned and full aniline, 'course it is?!" "Wouldn't touch it if it ain't full-grain?!" Oh, now that I've converted to Le Rouge, bloody leather's fair game to b**** and m*** over too, that it...?!
   PL: Prawdziwa skóra to ta, co pokazuje rdzeń?! Oczywiście garbowana chromem i w pełni anilinowa?! Bez pełnego lica nie biorę?! Teraz, jak jestem z Le Rouge, to i o skórę się &%?# czepiają…!
558. [Kwestia głosowa [neglect_10717_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=neglect_10717_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Kwestia głosowa [neglect_10717_1] (Idle)] 땀수… 땀수… 땀수, 땀수, 땀수, 땀수, 땀수, 땀수, 땀수!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=neglect_10717_1].dlg
   limit: do 200 znaków
   EN: Stitch per inch... stitch per inch... stitch per inch, stitch per inch, stitch per inch, stitch per inch, stitch per inch, stitch per inch, stitch per inch!
   PL: Ściegi na cal… ściegi na cal… ściegi na cal, ściegi na cal, ściegi na cal, ściegi na cal, ściegi na cal, ściegi na cal, ściegi na cal!
560. [Kwestia głosowa [gacksung_10717_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=gacksung_10717_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Kwestia głosowa [gacksung_10717_1] (Uptying)] 피크스티치 일부러 눈에 띄라고 박았냐고?! 그렇게 쳐박아 주마!!!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=gacksung_10717_1].dlg
   limit: do 120 znaków
   EN: Pick stitch too obvious, you say?! I'll pick-stitch your bum!!!
   PL: Że ścieg punktowy specjalnie rzuca się w oczy?! To ci go tak wbiję, że popamiętasz!!!
562. [Kwestia głosowa [formation_10717_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=formation_10717_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Kwestia głosowa [formation_10717_1] (Deployment)] 또?! 클레임?! 이리 가져와!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=formation_10717_1].dlg
   limit: do 120 znaków
   EN: What now?! Another mardy sod with a complaint?! Give it here!
   PL: Znowu?! Reklamacja?! Dawaj tu!
564. [Kwestia głosowa [battleentry_10717_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battleentry_10717_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Kwestia głosowa [battleentry_10717_1] (Stage Entry)] 블랙컨슈머는… 죽여!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battleentry_10717_1].dlg
   limit: do 120 znaków
   EN: Difficult customers in black... I KILL!
   PL: Roszczeniowi klienci… zabić!
566. [Kwestia głosowa [battle_select_10717_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_select_10717_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Kwestia głosowa [battle_select_10717_1] (Viewed in Battle)] 시끄러워 죽겠네… 또 무슨 헛소리를 하려고!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_select_10717_1].dlg
   limit: do 120 znaków
   EN: That racket's doin' my head in... What're you gonna start blatherin' about now?!
   PL: Hałas taki, że zdechnąć można… Jakie znowu bzdury chcesz gadać?!
568. [Kwestia głosowa [battle_endcommand_10717_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_endcommand_10717_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Kwestia głosowa [battle_endcommand_10717_1] (Commencing Attack)] 생동하는 울음소리…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_endcommand_10717_1].dlg
   limit: do 120 znaków
   EN: A spirited cry...!
   PL: Żywy płacz…!
570. [Kwestia głosowa [battle_enemy_break_10717_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_enemy_break_10717_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Kwestia głosowa [battle_enemy_break_10717_1] (Enemy Stagger)] 제대로 알지도 못하면서…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_enemy_break_10717_1].dlg
   limit: do 120 znaków
   EN: You ain't even got a clue about what you're yappin'...
   PL: Nawet nie wiesz, o czym gadasz…
572. [Kwestia głosowa [battle_break_10717_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_break_10717_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Kwestia głosowa [battle_break_10717_1] (Staggered)] 아… 진심이냐…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_break_10717_1].dlg
   limit: do 120 znaków
   EN: Ahh... You really mean it...?
   PL: Ach… serio…?
574. [Kwestia głosowa [battle_kill_10717_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_kill_10717_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Kwestia głosowa [battle_kill_10717_1] (Enemy Killed)] 내 작품에 말대꾸하지 마!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_kill_10717_1].dlg
   limit: do 120 znaków
   EN: Don't you give me lip about my work!
   PL: Nie pyskuj mojemu dziełu!
576. [Kwestia głosowa [battle_dead_10717_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_dead_10717_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Kwestia głosowa [battle_dead_10717_1] (Death)] 거, 거꾸로라고…! 이, 일부러 그러는… 거지…
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_dead_10717_1].dlg
   limit: do 120 znaków
   EN: It's... the wrong way round...?! Now you're just... tryin' to piss me off, aren't you...
   PL: O-odwrotnie…! T-ty specjalnie… co…?
578. [Kwestia głosowa [choice_success_p_10717_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=choice_success_p_10717_2].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Kwestia głosowa [choice_success_p_10717_2] (Check Passed)] 클레임이 없어? 구라 치지 마!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=choice_success_p_10717_2].dlg
   limit: do 120 znaków
   EN: Not a single complaint? Pull the other one! It's got bells on!
   PL: Żadnych reklamacji? Nie ściemniaj!
580. [Kwestia głosowa [choice_fail_n_10717_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=choice_fail_n_10717_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Kwestia głosowa [choice_fail_n_10717_1] (Check Failed)] 이, 이히힉! 그만 좀 처 우겨!!!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=choice_fail_n_10717_1].dlg
   limit: do 120 znaków
   EN: H-heheheh! Oh, give over! Stop talkin' out your arse!!!
   PL: H-hi, hi, hi! Przestań się wreszcie upierać!!!
582. [Kwestia głosowa [battle_clear_10717_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_clear_10717_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Kwestia głosowa [battle_clear_10717_1] (Victory Cry)] 더… 더…! 아직… 부족해…!!! 그 새끼들을… 다…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_clear_10717_1].dlg
   limit: do 120 znaków
   EN: More... more...! That ain't... near enough...!! Those bastards... the whole bleedin' lot...!
   PL: Więcej… więcej…! Jeszcze… za mało…!!! Tych gnojów… wszystkich…!
584. [Kwestia głosowa [battle_clear_ex_10717_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_clear_ex_10717_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Kwestia głosowa [battle_clear_ex_10717_1] (Extra Conditions Fulfilled)] 일정하게? 정교하게! 주둥이를 꿰맸지! 킥, 키킥…! 아직도 이게 머신 스티칭이냐?!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_clear_ex_10717_1].dlg
   limit: do 160 znaków
   EN: Even? Neat as a pin! Stitched your traps right shut! Heh, heheheh...! Still reckon that's a machine job, you cheeky sods?!
   PL: Równo? Precyzyjnie! Zaszyłem ci ryja! Hi, hi, hi…! Dalej powiesz, że to szycie maszynowe?!
586. [Kwestia głosowa [battle_defeat_10717_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_defeat_10717_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Kwestia głosowa [battle_defeat_10717_1] (Defeat Wail)] 한 입만… 한 입만 씹어 먹을 수 있다면…!!! 다시, 다시…!
   źródło: PersonalityVoiceDlg/Voice_Heathcliff_Contem_10717.json :: dataList[id=battle_defeat_10717_1].dlg
   limit: do 120 znaków
   EN: One bite... If I could just get my teeth in... one bleedin' bite...!!! Again... again...!
   PL: Jeden kęs… gdybym tylko mógł przeżuć jeden kęs…!!! Jeszcze raz, jeszcze…!

## [?] Cheery Chickies Sinnerling — Heathcliff — 병아리반 수감생
- ID Tożsamości: `400031` (plik: `Personalities-x1p1c1.json`)

588. [Karta Tożsamości — tytuł] 병아리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400031].title
   limit: do 40 znaków
   EN: Cheery Chickies Sinnerling
   PL: Grzeszniczek z grupy Kurczaczków
589. [Karta Tożsamości — nazwa] 히스클리프
   źródło: Personalities-x1p1c1.json :: dataList[id=400031].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Karta Tożsamości — nazwa z tytułem] 히스클리프
   źródło: Personalities-x1p1c1.json :: dataList[id=400031].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Karta Tożsamości — opis] 히스클리프의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400031].desc
   limit: do 120 znaków
   EN: Heathcliff's ??? Identity
   PL: Tożsamość nr ???: Heathcliff

## Kwestie testów Anomalii — Heathcliff: AbDlg_Heathcliff
- plik gry: `AbDlg_Heathcliff.json`

592. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 다 쳐부숴줄거야. 괜찮지?
   źródło: AbDlg_Heathcliff.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: I’ll smash ‘em good, aight?
   PL: Rozwalę wszystko w drobny mak. Może być?
593. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 가보지, 뭐.
   źródło: AbDlg_Heathcliff.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: Might as well, I suppose.
   PL: No to idę.
594. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 정 시킬 사람 없으면 시키던가.
   źródło: AbDlg_Heathcliff.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: If you really don’t have anything better to suggest.
   PL: Jak naprawdę nie masz kogo posłać, to dawaj.
595. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 다른 놈들 보내.
   źródło: AbDlg_Heathcliff.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: Get someone else.
   PL: Wyślij innych.
596. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] .... 너 지금 나랑 장난하냐? 이걸 보낸다고?
   źródło: AbDlg_Heathcliff.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: …Are you taking the piss? You want ME to do this?
   PL: …Jaja sobie robisz? Mnie na to wysyłasz?
597. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 너 왜 뿌듯해보이냐? 내가 해낸건데.
   źródło: AbDlg_Heathcliff.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: What’s that proud look? I’m the one who dealt with it.
   PL: Czemu masz taką dumną minę? To ja to zrobiłem.
598. [Test Anomalii — 시 히스클리프 (Shi Heathcliff) — kwestia] 아 열받네. 내가 딴놈 보내라 하지 않았었냐?
   źródło: AbDlg_Heathcliff.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: This is really narking me. Didn’t I tell you to get someone else?
   PL: Szlag mnie trafia. Nie mówiłem, żebyś posłał kogoś innego?
599. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 다 쳐부숴줄거야. 괜찮지?
   źródło: AbDlg_Heathcliff.json :: dataList[id=36].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   (powtórzenie elementu 592 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 가보지, 뭐.
   źródło: AbDlg_Heathcliff.json :: dataList[id=37].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   (powtórzenie elementu 593 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 정 시킬 사람 없으면 시키던가.
   źródło: AbDlg_Heathcliff.json :: dataList[id=38].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 다른 놈들 보내.
   źródło: AbDlg_Heathcliff.json :: dataList[id=39].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] .... 너 지금 나랑 장난하냐? 이걸 보낸다고?
   źródło: AbDlg_Heathcliff.json :: dataList[id=40].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   (powtórzenie elementu 596 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 너 왜 뿌듯해보이냐? 내가 해낸건데.
   źródło: AbDlg_Heathcliff.json :: dataList[id=41].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   (powtórzenie elementu 597 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Test Anomalii — 히스클리프 (Heathcliff) — kwestia] 아 열받네. 내가 딴놈 보내라 하지 않았었냐?
   źródło: AbDlg_Heathcliff.json :: dataList[id=42].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 598 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
