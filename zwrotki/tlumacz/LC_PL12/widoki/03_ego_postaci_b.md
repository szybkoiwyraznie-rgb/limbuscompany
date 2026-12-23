# E.G.O Grzeszników — karty, Przebudzenie, Korozja, pasywki i kwestie (część b) — Limbus Company

Każde E.G.O zgrupowane razem: nazwa i opis ekwipunku, umiejętność Przebudzenia (Awakening), umiejętność Korozji (Corrosion), pasywka oraz kwestie głosowe.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## E.G.O [20404] Red Eyes (Open) (적안(開)) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20404`

1. [Karta E.G.O — nazwa] 적안(開)
   źródło: Egos.json :: dataList[id=20404].name
   limit: do 40 znaków
   EN: Red Eyes (Open)
   PL: Czerwone Oczy (Otwarte)
2. [Karta E.G.O — opis] 료슈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20404].desc
   limit: do 120 znaków
   EN: Ryōshū’s E.G.O Gear
   PL: E.G.O: Ryōshū
3. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 적안(開)
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=1].name ; dataList[id=2040411].levelList[level=3].name ; dataList[id=2040411].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 거미봉오리
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=1].abName ; dataList[id=2040411].levelList[level=3].abName ; dataList[id=2040411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Spider Bud
   PL: Pajęczy Pąk
5. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — opis] 메인 공격 대상의 속도가 자신보다 3 이상 느릴 때 코인 위력 +4
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=1].desc ; dataList[id=2040411].levelList[level=3].desc
   limit: do 120 znaków
   EN: If main target's Speed is slower than user's by 3 or more, Coin Power +4
   PL: Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc monety +4
6. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Binding]이 3 이상 있을 때 피해량 +20%
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has 3+ [Binding], deal +20% damage
   PL: [OnSucceedAttack] Gdy [Binding] celu wynosi co najmniej 3: obrażenia +20%
7. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 스킬로 대상을 흐트러짐 상태로 만들거나 처치하면, 체력이 가장 낮은 아군 1명과 자신의 체력을 최대 체력의 10%만큼 회복
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If this skill staggers or defeats a target, heal user and the ally with the least HP by 10% of Max HP
   PL: [OnSucceedAttack] Jeśli ta umiejętność przełamie lub zabije cel, ta jednostka i sojusznik z najniższym HP odzyskują HP równe 10% maks. HP
8. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 메인 공격 대상의 속도가 자신보다 3 이상 느릴 때 코인 위력 +7
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=4].desc
   limit: do 120 znaków
   EN: If main target's Speed is slower than user's by 3 or more, Coin Power +7
   PL: Gdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc monety +7
9. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Binding]이 3 이상 있을 때 피해량 +40%
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has 3+ [Binding], deal +40% damage
   PL: [OnSucceedAttack] Gdy [Binding] celu wynosi co najmniej 3: obrażenia +40%
10. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 적안(開)
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=1].name ; dataList[id=2040421].levelList[level=3].name ; dataList[id=2040421].levelList[level=4].name
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 거미봉오리
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=1].abName ; dataList[id=2040421].levelList[level=3].abName ; dataList[id=2040421].levelList[level=4].abName
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격\n메인 공격 대상의 속도가 자신보다 3 이상 느릴 때 최종 위력 +7
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=1].desc ; dataList[id=2040421].levelList[level=3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly\nIf main target's Speed is slower than user's by 3 or more, Final Power +7
   PL: [CantIdentify]\nAtakuje losowy cel\nGdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc końcowa +7
13. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Binding]이 3 이상 있을 때 피해량 +30%
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has 3+ [Binding], deal +30% damage
   PL: [OnSucceedAttack] Gdy [Binding] celu wynosi co najmniej 3: obrażenia +30%
14. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 스킬로 대상을 흐트러짐 상태로 만들거나 처치하면, 체력이 가장 낮은 아군 1명과 자신의 체력을 최대 체력의 10%만큼 회복
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n메인 공격 대상의 속도가 자신보다 3 이상 느릴 때 최종 위력 +10
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly\nIf main target's Speed is slower than user's by 3 or more, Final Power +10
   PL: [CantIdentify]\nAtakuje losowy cel\nGdy szybkość głównego celu ataku jest o co najmniej 3 niższa niż własna: moc końcowa +10
16. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Binding]이 3 이상 있을 때 피해량 +50%
   źródło: Skills_Ego.json :: dataList[id=2040421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] If target has 3+ [Binding], deal +50% damage
   PL: [OnSucceedAttack] Gdy [Binding] celu wynosi co najmniej 3: obrażenia +50%
17. [Pasywka E.G.O — nazwa] 포식
   źródło: Passive_Ego.json :: dataList[id=2040411].name
   limit: do 40 znaków
   EN: Predator
   PL: Pożeranie
18. [Pasywka E.G.O — opis] 이번 턴에 최대 체력의 10%를 초과하여 체력을 회복한 경우, 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Passive_Ego.json :: dataList[id=2040411].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: If this unit healed more than 10% of its Max HP this turn, gain 1 [Enhancement] next turn.
   PL: Jeśli w tej turze odzyskano HP ponad 10% maks. HP, zyskuje na następną turę: Wzrost Mocy Ataku 1
19. [Głos E.G.O [battle_awaken_20404_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20404_1].desc
   limit: do 120 znaków
   EN: E.G.O Activation
   PL: Aktywacja E.G.O
20. [Głos E.G.O [battle_awaken_20404_1] (E.G.O Activation)] 항상… 지켜보고 있었지.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20404_1].dlg
   limit: do 120 znaków
   EN: I've... always had my eye on you.
   PL: Zawsze… cię obserwowałam.
21. [Głos E.G.O [battle_erosion_20404_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20404_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O
22. [Głos E.G.O [battle_erosion_20404_1] (E.G.O Corrosion)] 너를 구하러 오겠다는 사람은 없더라고… 깔깔깔
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20404_1].dlg
   limit: do 120 znaków
   EN: Turns out no one's come to save you... Kehehe.
   PL: Jakoś nikt nie kwapi się, żeby cię ratować… Chi, chi, chi.

## E.G.O [20405] Soda (소다) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20405`

23. [Karta E.G.O — nazwa] 소다
   źródło: Egos.json :: dataList[id=20405].name
   limit: do 40 znaków
   EN: Soda
   PL: Soda
24. [Karta E.G.O — opis] 료슈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20405].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4,5) — nazwa] 소다
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=1].name ; dataList[id=2040511].levelList[level=3].name ; dataList[id=2040511].levelList[level=4].name ; dataList[id=2040511].levelList[level=5].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4,5) — źródło (Anomalia)] 웰치어스
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=1].abName ; dataList[id=2040511].levelList[level=3].abName ; dataList[id=2040511].levelList[level=4].abName ; dataList[id=2040511].levelList[level=5].abName
   limit: do 40 znaków
   EN: Wellcheers
   PL: Wellcheers
27. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 4
28. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EnemyKill] 현재 보유 중인 E.G.O 자원 중 무작위 속성 1개의 E.G.O 자원을 3개 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Gain 3 E.G.O resources of a random Affinity currently owned
   PL: [EnemyKill] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu
29. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 5
30. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [EnemyKill] 현재 보유 중인 E.G.O 자원 중 무작위 속성 1개의 E.G.O 자원을 3개 얻음. 모든 아군의 정신력 3 회복
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Gain 3 E.G.O resources of a random Affinity currently owned; All allies heal 3 SP
   PL: [EnemyKill] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu. Wszyscy sojusznicy odzyskują 3 pkt Poczytalności
31. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 6 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 6 Sinking
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 6
32. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — opis] <style="highlight">대상의 현재 체력이 최대 체력의 25% 미만이면, 피해량 +40%\n[BeforeAttack] 최대 공명수가 4 이상이면, 공격 가중치 +1\n\n[EndSkill] 다음 턴에 자신을 포함한 무작위 아군 2+ (최대 공명 수)명에게 [GainSinStockAdder] 1 부여 (최대 7명)\n[EndSkill] 공격 대상 중 흐트러짐이나 패닉 상태인 대상이 있으면, 가장 적게 보유한 E.G.O 자원 1개를 얻음. 자신의 정신력 3 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=5].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [EndSkill], [GainSinStockAdder]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp
   EN: <style="highlight">If target has less than 25% HP, deal +40% damage\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n\n[EndSkill] Apply 1 [GainSinStockAdder] next turn to (2 + highest Reson.) random allies, including this unit (max 7)\n[EndSkill] If there are Staggered or Panicked units among targets, gain 1 E.G.O resource for the least-owned Affinity; heal 3 SP</style>
   PL: <style="highlight">Jeśli obecne HP celu jest poniżej 25% maks. HP: obrażenia +40%\n[BeforeAttack] Przy najwyższym rezonansie co najmniej 4: waga ataku +1\n\n[EndSkill] Nakłada na następną turę na (2 + najwyższy rezonans) losowych sojuszników (w tym siebie): [GainSinStockAdder] 1 (maks. 7)\n[EndSkill] Jeśli wśród celów ataku jest ktoś w stanie przełamania lub paniki, zyskuje 1 zasób E.G.O, którego ma najmniej. Odzyskuje 3 pkt Poczytalności</style>
33. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 4 부여</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=5].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] Inflict 4 [Vibration]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Vibration] 4</style>
34. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 6 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=5].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 6 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 6<style="highlight"></style>
35. [E.G.O — Przebudzenie (Awakening) (ulepszenie 5) — moneta 1, efekt 3 — opis] [EnemyKill] 현재 보유 중인 E.G.O 자원 중 무작위 속성 1개의 E.G.O 자원을 3개 얻음. 모든 아군의 정신력 3 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=5].coinlist[#0].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Gain 3 E.G.O resources of a random Affinity currently owned; All allies heal 3 SP<style="highlight"></style>
   PL: [EnemyKill] Zyskuje 3 zasoby E.G.O 1 losowego posiadanego typu. Wszyscy sojusznicy odzyskują 3 pkt Poczytalności<style="highlight"></style>
36. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4,5) — nazwa] 소다
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=1].name ; dataList[id=2040521].levelList[level=3].name ; dataList[id=2040521].levelList[level=4].name ; dataList[id=2040521].levelList[level=5].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4,5) — źródło (Anomalia)] 웰치어스
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=1].abName ; dataList[id=2040521].levelList[level=3].abName ; dataList[id=2040521].levelList[level=4].abName ; dataList[id=2040521].levelList[level=5].abName
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=1].desc ; dataList[id=2040521].levelList[level=3].desc ; dataList[id=2040521].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets randomly
   PL: [CantIdentify]\nAtakuje losowy cel
39. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 4 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [EndSkill] 모든 아군에게 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O 자원 획득량 +</color></link></u>1 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2040521].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="GainSinStockAdder">, <color=#f8c200>, <u>, <link="GainSinStockAdder">, </color>, </link>, </u>, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] All allies gain +1 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O Resource Amp</color></link></u>.
   PL: [EndSkill] Nakłada na wszystkich sojuszników: <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">Przyrost Zasobów E.G.O +</color></link></u>1
41. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 6 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 모든 아군에게 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O 자원 획득량 +</color></link></u>1, 다음 턴에 신속 1 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <sprite name="GainSinStockAdder">, <color=#f8c200>, <u>, <link="GainSinStockAdder">, </color>, </link>, </u>, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] All allies gain +1 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O Resource Amp</color></link></u>., apply 1 Haste next turn
   PL: [EndSkill] Nakłada na wszystkich sojuszników: <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">Przyrost Zasobów E.G.O +</color></link></u>1, a na następną turę: Przyspieszenie 1
44. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — opis] [CantIdentify]\n무작위 대상 공격\n\n<style="highlight">대상의 현재 체력이 최대 체력의 25% 미만이면, 피해량 +40%\n[DefeatDuel] 기본 위력 -12\n[BeforeAttack] 최대 공명수가 4 이상이면, 공격 가중치 +1\n[EndSkill] 공격 대상 중 흐트러짐이나 패닉 상태인 대상이 있으면, 가장 적게 보유한 E.G.O 자원 1개를 얻음. 자신의 정신력 3 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DefeatDuel], [BeforeAttack], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DefeatDuel] = [합 패배] / [Clash Lose]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n\n<style="highlight">If target has less than 25% HP, deal +40% damage\n[DefeatDuel] Base Power -12\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[EndSkill] If there are Staggered or Panicked units among targets, gain 1 E.G.O resource for the least-owned Affinity; heal 3 SP</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n\n<style="highlight">Jeśli obecne HP celu jest poniżej 25% maks. HP: obrażenia +40%\n[DefeatDuel] Moc bazowa -12\n[BeforeAttack] Przy najwyższym rezonansie co najmniej 4: waga ataku +1\n[EndSkill] Jeśli wśród celów ataku jest ktoś w stanie przełamania lub paniki, zyskuje 1 zasób E.G.O, którego ma najmniej. Odzyskuje 3 pkt Poczytalności</style>
45. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 1 — opis] <style="highlight">[SuperCoin]</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">[SuperCoin]</style>
   PL: <style="highlight">[SuperCoin]</style>
46. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 4 부여</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Sinking] 6 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 4 — opis] [EndSkill] 모든 아군에게 [GainSinStockAdder] 1, 다음 턴에 [Agility] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [GainSinStockAdder], [Agility]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp; [Agility] = 신속 / Haste
   EN: [EndSkill] All allies gain 1 [GainSinStockAdder], apply 1 [Agility] next turn<style="highlight"></style>
   PL: [EndSkill] Nakłada na wszystkich sojuszników: [GainSinStockAdder] 1, a na następną turę: [Agility] 1<style="highlight"></style>
49. [E.G.O — Korozja (Corrosion) (ulepszenie 5) — moneta 1, efekt 5 — opis] <style="highlight">[EndSkillTail] 다음 턴에 모든 아군에게 [GainSinStockAdder] 1 부여 (턴 당 1회)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkillTail], [GainSinStockAdder]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]; [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp
   EN: <style="highlight">[EndSkillTail] All allies gain 1 [GainSinStockAdder] next turn (once per turn)</style>
   PL: <style="highlight">[EndSkillTail] Nakłada na następną turę na wszystkich sojuszników: [GainSinStockAdder] 1 (1 raz na turę)</style>
50. [Pasywka E.G.O — nazwa] 뚜껑 따인 음료수
   źródło: Passive_Ego.json :: dataList[id=2040511].name
   limit: do 40 znaków
   EN: Opened Can
   PL: Otwarta puszka
51. [Pasywka E.G.O — opis] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 수비 위력 감소 1 부여 (턴 당 최대 5회)
   źródło: Passive_Ego.json :: dataList[id=2040511].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking], [Disarming]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Disarming] = 수비 위력 감소 / Defense Power Down
   EN: On Hit, if target has 5+ [Sinking], inflict 1 [Disarming] (5 times per turn)
   PL: Trafienie wroga z [Sinking] co najmniej 5 nakłada: Spadek Mocy Obrony 1 (maks. 5 razy na turę)
52. [Pasywka E.G.O — nazwa] 뚜껑 따인 음료수
   źródło: Passive_Ego.json :: dataList[id=2040512].name
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Pasywka E.G.O — opis] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 [Disarming] 1 부여 (턴 당 최대 5회)\n\n<style="highlight">흐트러짐 또는 패닉 상태인 적에게 공격 적중 시 다음 턴에 [AttackUp] 1 얻음 (턴 당 3회. 집중 전투인 경우, 본체로 판정)</style>
   źródło: Passive_Ego.json :: dataList[id=2040512].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [Disarming], [AttackUp]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Disarming] = 수비 위력 감소 / Defense Power Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: On Hit, if target has 5+ [Sinking], inflict 1 [Disarming] (5 times per turn)\n\n<style="highlight">On Hit against an enemy in Staggered or Panic states, gain 1 [AttackUp] next turn (3 times per turn; in Focused Encounters, the Core)</style>
   PL: Trafienie wroga z [Sinking] co najmniej 5 nakłada: [Disarming] 1 (maks. 5 razy na turę)\n\n<style="highlight">Po trafieniu wroga w stanie przełamania lub Paniki zyskuje na następną turę: [AttackUp] 1 (3 razy na turę. W skupionej walce liczy się Korpus)</style>
54. [Głos E.G.O [battle_awaken_20405_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20405_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Głos E.G.O [battle_awaken_20405_1] (E.G.O Activation)] 자, 다들 아가리 벌려. 안심하고 쳐마셔보라고, 후후.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20405_1].dlg
   limit: do 120 znaków
   EN: Go on, open wide. Relax and cram this drink down your throats, heheh.
   PL: No, wszyscy rozdziawić gęby. Chlejcie śmiało, bez obaw. Hm, hm.
56. [Głos E.G.O [battle_awaken_20405_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20405_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Głos E.G.O [battle_awaken_20405_2] (E.G.O Activation)] 자, 다들 아가리 벌려.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20405_2].dlg
   limit: do 120 znaków
   EN: Right, then. Open wide, all of you.
   PL: No, wszyscy rozdziawić gęby.
58. [Głos E.G.O [battle_erosion_20405_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20405_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Głos E.G.O [battle_erosion_20405_1] (E.G.O Corrosion)] 점점 졸려질 거야… 그렇지?
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20405_1].dlg
   limit: do 120 znaków
   EN: Starting to feel drowsy... aren't you?
   PL: Robi ci się coraz bardziej sennie… co?

## E.G.O [20406] Blind Obsession (맹목) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20406`

60. [Karta E.G.O — nazwa] 맹목
   źródło: Egos.json :: dataList[id=20406].name
   limit: do 40 znaków
   EN: Blind Obsession
   PL: Ślepa Obsesja
61. [Karta E.G.O — opis] 료슈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20406].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 맹목
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].name ; dataList[id=2040611].levelList[level=3].name ; dataList[id=2040611].levelList[level=4].name
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].abName ; dataList[id=2040611].levelList[level=3].abName ; dataList[id=2040611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny
64. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 호흡 4 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] Gain 4 Poise
   PL: [BeforeAttack] Zyskuje: Oddech 4
65. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 충전 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040611].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +2 Charge Count
   PL: [OnSucceedAttack] Zyskuje: Ładunek (licznik +2)
66. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2040611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Gain +2 Charge Count
   PL: [CriticalOnSucceedAttack] Zyskuje: Ładunek (licznik +2)
67. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] [BeforeAttack] 호흡 4 얻음\n[EndSkill] 이 스킬이 적중한 대상 중 사망한 캐릭터 수만큼 호흡 2를 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=3].desc ; dataList[id=2040611].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain 4 Poise\n[EndSkill] Gain 2 Poise for every unit defeated by this Skill
   PL: [BeforeAttack] Zyskuje: Oddech 4\n[EndSkill] Oddech +2 za każdy trafiony cel, który zginął
68. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 맹목
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=1].name ; dataList[id=2040621].levelList[level=3].name ; dataList[id=2040621].levelList[level=4].name
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈먹는 탁류
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=1].abName ; dataList[id=2040621].levelList[level=3].abName ; dataList[id=2040621].levelList[level=4].abName
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 호흡 4 얻음. 자신의 충전 횟수를 2씩 소모하여, 호흡 1을 얻음 (최대 10)\n[EndSkill] 이 스킬이 적중한 대상 중 사망한 캐릭터 수만큼 자신의 충전 횟수 4 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=1].desc ; dataList[id=2040621].levelList[level=3].desc ; dataList[id=2040621].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain 4 Poise. Consume 2 Charge Count to gain 1 Poise (Max 10)\n[EndSkill] Gain +4 Charge Count for every unit defeated by this Skill
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zyskuje: Oddech 4. Zużywa Ładunek po 2 pkt licznika, by zyskać Oddech 1 (maks. 10)\n[EndSkill] Licznik Ładunku +4 za każdą postać zabitą wśród trafionych celów
71. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 호흡 횟수 1 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040621].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain +1 Poise Count
   PL: [OnSucceedAttack] Zyskuje: Oddech (licznik +1)
72. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 자신의 [Breath]이 10 이상이면, 크리티컬 피해량 +30%
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Breath]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise
   EN: [CriticalOnSucceedAttack] At 10+ [Breath], gain +30% Critical Damage
   PL: [CriticalOnSucceedAttack] Jeśli [Breath] na sobie wynosi co najmniej 10: obrażenia krytyczne +30%
73. [Pasywka E.G.O — nazwa] 꿈 먹기
   źródło: Passive_Ego.json :: dataList[id=2040611].name
   limit: do 40 znaków
   EN: Dream Devouring
   PL: Pożeranie snów
74. [Pasywka E.G.O — opis] 오만 속성 스킬로 크리티컬 적중 시 호흡 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2040611].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: On Crit with a Pride affinity Skill, gain 1 [Breath] Count (3 times per turn)
   PL: Po trafieniu krytycznym umiejętnością typu Pycha: licznik Oddechu +1 (maks. 3 razy na turę)
75. [Głos E.G.O [battle_awaken_20406_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20406_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Głos E.G.O [battle_awaken_20406_1] (E.G.O Activation)] 이 파도 속에서 움직일 수 있는 건, 오직 나다. …깨어져라.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20406_1].dlg
   limit: do 120 znaków
   EN: I am the only one who moves in these waves. ... Shatter.
   PL: W tych falach poruszać się mogę tylko ja. …Pęknij.
77. [Głos E.G.O [battle_erosion_20406_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20406_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Głos E.G.O [battle_erosion_20406_1] (E.G.O Corrosion)] 거기 그대로 있어… 이 번쩍이는 조명을 네게 꿰어줄테니!
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20406_1].dlg
   limit: do 120 znaków
   EN: Sit tight... I'll skewer you with the fluorescent light!
   PL: Nie ruszaj się… nadzieję cię na tę migoczącą lampę!

## E.G.O [20407] Contempt, Awe (경멸, 경외) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20407`

79. [Karta E.G.O — nazwa] 경멸, 경외
   źródło: Egos.json :: dataList[id=20407].name
   limit: do 40 znaków
   EN: Contempt, Awe
   PL: Pogarda, Bojaźń
80. [Karta E.G.O — opis] 료슈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20407].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 경멸, 경외
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=1].name ; dataList[id=2040711].levelList[level=3].name ; dataList[id=2040711].levelList[level=4].name
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 경멸의 나선
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=1].abName ; dataList[id=2040711].levelList[level=3].abName ; dataList[id=2040711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Spiral of Contempt
   PL: Spirala Pogardy
83. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 최대 공명 수만큼 공격 가중치 증가 (최대 2)\n[BeforeAttack] (최대 공명 수 + 1)만큼 [GazePersonality] 얻음 (최대 7)\n[EndSkill] 2턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [GazePersonality], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GazePersonality] = 경멸의 시선 / Gaze of Contempt; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson.) Atk Weight (max 2)\n[BeforeAttack] Gain (highest Reson. + 1) [GazePersonality] (max 7)\n[EndSkill] For 2 turns, lose 10 SP at Turn End
   PL: [BeforeAttack] Waga ataku rośnie o najwyższy rezonans (maks. 2)\n[BeforeAttack] Zyskuje efekt [GazePersonality] o wartości (najwyższy rezonans + 1) (maks. 7)\n[EndSkill] Przez 2 tury na koniec tury Poczytalność -10
84. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [EndSkill] [Laceration] 10을 공격 대상에게 균등하게 나눠서 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Laceration]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Laceration] = 출혈 / Bleed
   EN: [EndSkill] Evenly inflict 10 [Laceration] between all targets
   PL: [EndSkill] Nakłada po równo między cele ataku: [Laceration] 10
85. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 최대 공명 수만큼 공격 가중치 증가 (최대 <style="highlight">4</style>)\n[BeforeAttack] (최대 공명 수 + 1)만큼 [GazePersonality] 얻음 (최대 7)\n[EndSkill] 2턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [GazePersonality], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GazePersonality] = 경멸의 시선 / Gaze of Contempt; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson.) Atk Weight (max <style="highlight">4</style>)\n[BeforeAttack] Gain (highest Reson. + 1) [GazePersonality] (max 7)\n[EndSkill] For 2 turns, lose 10 SP at Turn End
   PL: [BeforeAttack] Waga ataku +(najwyższy rezonans) (maks. <style="highlight">4</style>)\n[BeforeAttack] Zyskuje: [GazePersonality] (najwyższy rezonans + 1) (maks. 7)\n[EndSkill] Przez 2 tury na koniec tury Poczytalność -10
86. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [EndSkill] [Laceration] <style="highlight">15</style>를 공격 대상에게 균등하게 나눠서 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [Laceration]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Laceration] = 출혈 / Bleed
   EN: [EndSkill] Evenly inflict <style="highlight">15</style> [Laceration] between all targets
   PL: [EndSkill] Nakłada po równo między cele ataku: [Laceration] <style="highlight">15</style>
87. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 최대 공명 수만큼 공격 가중치 증가 (최대 <style="highlight">6</style>)\n[BeforeAttack] <style="highlight">이번 턴과 다음 턴에</style> (최대 공명 수 + 1)만큼 [GazePersonality] 얻음 (최대 7)\n<style="highlight">[EndSkill] 이 스킬을 포함하여 색욕 공명을 했다면, 자신이 보유한 기본 공격 스킬과 동일한 속성의 E.G.O 자원 +1</style>\n[EndSkill] 2턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [GazePersonality], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GazePersonality] = 경멸의 시선 / Gaze of Contempt; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain (highest Reson.) Atk Weight (max <style="highlight">6</style>)\n[BeforeAttack] Gain (highest Reson. + 1) [GazePersonality] <style="highlight">this turn and next turn</style> (max 7)\n<style="highlight">[EndSkill] If this Skill was part of a Lust Reson., gain 1 E.G.O resource in Affinities corresponding to each of this unit's Attack Skills</style>\n[EndSkill] For 2 turns, lose 10 SP at Turn End
   PL: [BeforeAttack] Waga ataku +(najwyższy rezonans) (maks. <style="highlight">6</style>)\n[BeforeAttack] <style="highlight">W tej i następnej turze</style> zyskuje: [GazePersonality] (najwyższy rezonans + 1) (maks. 7)\n<style="highlight">[EndSkill] Po rezonansie Żądzy z tą umiejętnością: +1 zasób E.G.O typu własnych bazowych umiejętności ataku</style>\n[EndSkill] Przez 2 tury na koniec tury Poczytalność -10
88. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [EndSkill] [Laceration] 15를 공격 대상에게 균등하게 나눠서 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndSkill], [Laceration]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Laceration] = 출혈 / Bleed
   EN: [EndSkill] Evenly inflict 15 [Laceration] between all targets<style="highlight"></style>
   PL: [EndSkill] Nakłada po równo między cele ataku: [Laceration] 15<style="highlight"></style>
89. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 경멸, 경외
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].name ; dataList[id=2040721].levelList[level=3].name ; dataList[id=2040721].levelList[level=4].name
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 경멸의 나선
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].abName ; dataList[id=2040721].levelList[level=3].abName ; dataList[id=2040721].levelList[level=4].abName
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] [GazePersonality] 7 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].desc ; dataList[id=2040721].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [GazePersonality]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GazePersonality] = 경멸의 시선 / Gaze of Contempt
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain 7 [GazePersonality]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zyskuje: [GazePersonality] 7
92. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, 피해량 +(대상의 [Laceration] 위력과 [Laceration] 횟수의 합)% (최대 20%)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], deal +([Laceration] on target + [Laceration] Count on target)% damage (max 20%)
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: obrażenia +(moc efektu [Laceration] + licznik efektu [Laceration] celu)% (maks. 20%)
93. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] (1 + 최대 공명 수 x 1.5) 부여 (최대 10, 소수점 버림)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict (1 + (highest Reson. x 1.5)) [Laceration] (max 10, rounded down)
   PL: [OnSucceedAttack] Nakłada: [Laceration] (1 + najwyższy rezonans x 1,5) (maks. 10, z zaokrągleniem w dół)
94. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
95. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, 피해량 +(대상의 [Laceration] 위력과 [Laceration] 횟수의 합)% (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], deal +([Laceration] on target + [Laceration] Count on target)% damage (max <style="highlight">40%</style>)
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: obrażenia +(moc efektu [Laceration] + licznik efektu [Laceration] celu)% (maks. <style="highlight">40%</style>)
96. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">(3 + 최대 공명 수 x 2)</style> 부여 (최대 <style="highlight">15</style>, 소수점 버림)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">(3 + (highest Reson. x 2))</style> [Laceration] (max <style="highlight">15</style>, rounded down)
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">(3 + rezonans x 2)</style> (maks. <style="highlight">15</style>, w dół)
97. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">3</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +<style="highlight">3</style>)
98. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] [GazePersonality] 7 얻음\n<style="highlight">[EndSkill] 이 스킬을 포함하여 색욕 공명을 했다면, 자신이 보유한 기본 공격 스킬과 동일한 속성의 E.G.O 자원 +1</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [GazePersonality], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [GazePersonality] = 경멸의 시선 / Gaze of Contempt; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain 7 [GazePersonality]\n<style="highlight">[EndSkill] If this Skill was a part of a Lust Reson., gain 1 E.G.O resource in Affinities corresponding to each of this unit's Attack Skills</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zyskuje: [GazePersonality] 7\n<style="highlight">[EndSkill] Jeśli z tą umiejętnością nastąpił rezonans Żądzy: +1 zasób E.G.O typu takiego jak posiadane bazowe umiejętności ataku</style>
99. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상에게 [Laceration]이 있으면, 피해량 +(대상의 [Laceration] 위력과 [Laceration] 횟수의 합)% (최대 <style="highlight">60%</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has [Laceration], deal +([Laceration] on target + [Laceration] Count on target)% damage (max <style="highlight">60%</style>)
   PL: [OnSucceedAttack] Jeśli cel ma efekt [Laceration]: obrażenia +(moc efektu [Laceration] + licznik efektu [Laceration] celu)% (maks. <style="highlight">60%</style>)
100. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">(10 + 최대 공명 수 x 2.5)</style> 부여 (최대 <style="highlight">25</style>, 소수점 버림)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">(10 + (highest Reson. x 2.5))</style> [Laceration] (max <style="highlight">25</style>, rounded down)
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">(10 + rezonans x 2,5)</style> (maks. <style="highlight">25</style>, w dół)
101. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040721].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">5</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +<style="highlight">5</style>)
102. [Pasywka E.G.O — nazwa] 시선의 흔적
   źródło: Passive_Ego.json :: dataList[id=2040711].name
   limit: do 40 znaków
   EN: Mark of the Gaze
   PL: Ślad spojrzenia
103. [Pasywka E.G.O — opis] 자신이 적에게 기본 공격 스킬을 사용할 때마다 자신이 사용한 스킬 속성 이외의 제일 적게 보유한 무작위 속성 E.G.O 자원 1개를 추가로 얻음 (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2040711].desc
   limit: do 280 znaków
   EN: Whenever this unit uses a base Attack Skill against an enemy, gain 1 additional E.G.O resource for a random, least-owned Affinity that doesn't correspond to the Affinity of the Attack Skill used (2 times per turn)
   PL: Po każdym użyciu bazowej umiejętności ataku przeciw wrogowi zyskuje dodatkowo 1 zasób E.G.O losowego, najsłabiej zgromadzonego typu innego niż typ użytej umiejętności (maks. 2 razy na turę)
104. [Głos E.G.O [battle_awaken_20407_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20407_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Głos E.G.O [battle_awaken_20407_1] (E.G.O Activation)] 흩뿌려져라. 추악함에 모든 시선이 이끌릴지어다.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20407_1].dlg
   limit: do 120 znaków
   EN: Scatter. Every gaze shall be drawn to this squalidity.
   PL: Rozprysnąć się. Niechaj ohyda przyciągnie każde spojrzenie.
106. [Głos E.G.O [battle_erosion_20407_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20407_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Głos E.G.O [battle_erosion_20407_1] (E.G.O Corrosion)] 경멸하라…! 꿰뚫을 정도의 뜨거운 혐오감을 쏟아낼지니!
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20407_1].dlg
   limit: do 120 znaków
   EN: Contempt...! Pulse, burst with this burning, piercing scorn!
   PL: Gardźcie…! Wylejcie gorącą odrazę, co przeszywa na wylot!

## E.G.O [20408] Thoracalgia (흉통) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20408`

108. [Karta E.G.O — nazwa] 흉통
   źródło: Egos.json :: dataList[id=20408].name
   limit: do 40 znaków
   EN: Thoracalgia
   PL: Ból w Piersi
109. [Karta E.G.O — opis] 료슈의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20408].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 흉통
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=1].name ; dataList[id=2040811].levelList[level=3].name ; dataList[id=2040811].levelList[level=4].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 지난 날의 침낭
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=1].abName ; dataList[id=2040811].levelList[level=3].abName ; dataList[id=2040811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sleeping Bag of a Bygone Day
   PL: Śpiwór Minionych Dni
112. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 최대 공명 수만큼 [Breath] 얻음 (최대 4)\n- [Breath]이 15 이상이면, 대신 최종 위력 + (최대 공명 수) (최대 4)\n[BeforeAttack] (최대 공명 수/2)만큼 [Breath] 횟수 증가 (최대 2)\n- [Breath] 횟수가 5 이상이면, 대신 코인 위력 + (최대 공명 수/2) (최대 2)\n[TargetKill] 다음 턴에 [HoldingBreath] 1 얻음 (턴 당 최대 2)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Breath], [TargetKill], [HoldingBreath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [TargetKill] = [대상 처치 시] / [On Target Kill]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max 4)\n- At 15+ [Breath], gain Final Power +(highest Reson.) instead (max 4)\n[BeforeAttack] Gain (highest Reson. / 2) [Breath] Count (max 2)\n- At 5+ [Breath] Count, gain Coin Power +(highest Reson. / 2) instead (max 2)\n[TargetKill] Gain 1 [HoldingBreath] next turn (2 times per turn)
   PL: [BeforeAttack] Zyskuje: [Breath] (najwyższy rezonans) (maks. 4)\n- Przy [Breath] 15+ zamiast tego moc końcowa +(rezonans) (maks. 4)\n[BeforeAttack] [Breath]: licznik +(rezonans / 2) (maks. 2)\n- Gdy [Breath] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. 2)\n[TargetKill] Zyskuje na następną turę: [HoldingBreath] 1 (maks. 2 na turę)
113. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [HoldingBreath] 2 얻음 (턴 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain 2 [HoldingBreath] (once per turn)
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] 2 (1 raz na turę)
114. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 최대 공명 수만큼 [Breath] 얻음 (최대 <style="highlight">6</style>)\n- [Breath]이 15 이상이면, 대신 최종 위력 + (최대 공명 수) (최대 <style="highlight">6</style>)\n[BeforeAttack] (최대 공명 수/2)만큼 [Breath] 횟수 증가 (최대 2)\n- [Breath] 횟수가 5 이상이면, 대신 코인 위력 + (최대 공명 수/2) (최대 2)\n[TargetKill] 다음 턴에 [HoldingBreath] <style="highlight">2</style> 얻음 (턴 당 최대 <style="highlight">4</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=3].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [TargetKill], [HoldingBreath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [TargetKill] = [대상 처치 시] / [On Target Kill]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max <style="highlight">6</style>)\n- At 15+ [Breath], gain Final Power +(highest Reson.) instead (max <style="highlight">6</style>)\n[BeforeAttack] Gain (highest Reson. / 2) [Breath] Count (max 2)\n- At 5+ [Breath] Count, gain Coin Power +(highest Reson. / 2) instead (max 2)\n[TargetKill] Gain <style="highlight">2</style> [HoldingBreath] next turn (<style="highlight">4</style> times per turn)
   PL: [BeforeAttack] Zyskuje: [Breath] (najwyższy rezonans) (maks. <style="highlight">6</style>)\n- Przy [Breath] 15+ zamiast tego moc końcowa +(rezonans) (maks. <style="highlight">6</style>)\n[BeforeAttack] [Breath]: licznik +(rezonans / 2) (maks. 2)\n- Gdy [Breath] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. 2)\n[TargetKill] Zyskuje na następną turę: [HoldingBreath] <style="highlight">2</style> (maks. <style="highlight">4</style> na turę)
115. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] <style="highlight">크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합)% (최대 20%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: <style="highlight">Deal +([Breath] Potency + Count)% damage on Critical Hit (max 20%)</style>
   PL: <style="highlight">Obrażenia krytyczne +(moc efektu [Breath] + licznik efektu [Breath])% (maks. 20%)</style>
116. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [HoldingBreath] 2 얻음 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain 2 [HoldingBreath] (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] 2 (1 raz na turę)<style="highlight"></style>
117. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 최대 공명 수만큼 [Breath] 얻음 (최대 6)\n- [Breath]이 15 이상이면, 대신 최종 위력 + (최대 공명 수) (최대 6)\n[BeforeAttack] (최대 공명 수/2)만큼 [Breath] 횟수 증가 (최대 <style="highlight">3</style>)\n- [Breath] 횟수가 5 이상이면, 대신 코인 위력 + (최대 공명 수/2) (최대 <style="highlight">3</style>)\n[TargetKill] 다음 턴에 [HoldingBreath] 2 얻음 (턴 당 최대 <style="highlight">6</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [TargetKill], [HoldingBreath]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [TargetKill] = [대상 처치 시] / [On Target Kill]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max 6)\n- At 15+ [Breath], gain Final Power +(highest Reson.) instead (max 6)\n[BeforeAttack] Gain (highest Reson. / 2) [Breath] Count (max <style="highlight">3</style>)\n- At 5+ [Breath] Count, gain Coin Power +(highest Reson. / 2) instead (max <style="highlight">3</style>)\n[TargetKill] Gain 2 [HoldingBreath] next turn (<style="highlight">6</style> times per turn)
   PL: [BeforeAttack] Zyskuje: [Breath] (najwyższy rezonans) (maks. 6)\n- Przy [Breath] 15+ zamiast tego moc końcowa +(rezonans) (maks. 6)\n[BeforeAttack] [Breath]: licznik +(rezonans / 2) (maks. <style="highlight">3</style>)\n- Gdy [Breath] ma licznik 5+ zamiast tego moc monety +(rezonans / 2) (maks. <style="highlight">3</style>)\n[TargetKill] Zyskuje na następną turę: [HoldingBreath] 2 (maks. <style="highlight">6</style> na turę)
118. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합)% (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Deal +([Breath] Potency + Count)% damage on Critical Hit (max <style="highlight">40%</style>)
   PL: Obrażenia krytyczne +(moc efektu [Breath] + licznik efektu [Breath])% (maks. <style="highlight">40%</style>)
119. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [HoldingBreath] <style="highlight">4</style> 얻음 (턴 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040811].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain <style="highlight">4</style> [HoldingBreath] (once per turn)
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] <style="highlight">4</style> (1 raz na turę)
120. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 흉통
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=1].name ; dataList[id=2040821].levelList[level=3].name ; dataList[id=2040821].levelList[level=4].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 지난 날의 침낭
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=1].abName ; dataList[id=2040821].levelList[level=3].abName ; dataList[id=2040821].levelList[level=4].abName
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 2 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] 2 얻고, [Breath] 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=1].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Breath], [EndSkill], [HoldingBreath]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n\n[EndSkill] If target is defeated, gain 2 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain 2 [Breath] and +2 [Breath] Count
   PL: [CantIdentify]\nAtakuje najpierw cel z najniższym HP (najpierw sojuszników)\nJeśli wśród celów ataku jest sojusznik: obrażenia +30%\n\n[BeforeAttack] Jeśli [Breath] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Breath] 5, [Breath] (licznik +5)\n- Ten efekt nie może przełamać ani zabić\n\n[EndSkill] Jeśli cel zginął, zyskuje na następną turę: [HoldingBreath] 2 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:\n- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Breath] 2, [Breath] (licznik +2)
123. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [HoldingBreath] 4 얻음 (턴 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain 4 [HoldingBreath] (once per turn)
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] 4 (1 raz na turę)
124. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n<style="highlight">- 공격 대상에 포함된 아군 1명당 [Breath] 1 얻음 (최대 2)</style>\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 2 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] <style="highlight">4</style> 얻고, [Breath] 횟수 2 증가\n<style="highlight">- 이 스킬로 소모한 정신력의 절반만큼 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=3].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Breath], [EndSkill], [HoldingBreath]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n<style="highlight">- Gain 1 [Breath] for every ally targeted by this Skill (max 2)</style>\n\n[EndSkill] If target is defeated, gain 2 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain <style="highlight">4</style> [Breath] and +2 [Breath] Count\n<style="highlight">- Recover half of SP used by this Skill</style>
   PL: [CantIdentify]\nAtakuje najpierw cel z najniższym HP (najpierw sojuszników)\nJeśli wśród celów ataku jest sojusznik: obrażenia +30%\n\n[BeforeAttack] Jeśli [Breath] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Breath] 5, [Breath] (licznik +5)\n- Ten efekt nie może przełamać ani zabić\n<style="highlight">- Za każdego sojusznika wśród celów ataku zyskuje: [Breath] 1 (maks. 2)</style>\n\n[EndSkill] Jeśli cel zginął, zyskuje na następną turę: [HoldingBreath] 2 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:\n- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Breath] <style="highlight">4</style>, [Breath] (licznik +2)\n<style="highlight">- Odzyskuje połowę Poczytalności zużytej na tę umiejętność</style>
125. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] <style="highlight">크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합)% (최대 20%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [HoldingBreath] 4 얻음 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain 4 [HoldingBreath] (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] 4 (1 raz na turę)<style="highlight"></style>
127. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n- 공격 대상에 포함된 아군 1명당 [Breath] <style="highlight">2</style> 얻음 (최대 <style="highlight">4</style>)\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 3 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] 4 얻고, [Breath] 횟수 <style="highlight">4</style> 증가\n<style="highlight">- 이 스킬로 소모한 정신력을 회복하고, 소모한 E.G.O 자원을 속성 별로 1개씩 얻음</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=4].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Breath], [EndSkill], [HoldingBreath]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n- Gain <style="highlight">2</style> [Breath] for every ally targeted by this Skill (max <style="highlight">4</style>)\n\n[EndSkill] If target is defeated, gain 3 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain 4 [Breath] and +<style="highlight">4</style> [Breath] Count\n<style="highlight">- Recover SP used by this Skill and regain 1 of each E.G.O resources consumed</style>
   PL: [CantIdentify]\nAtakuje najpierw cel z najniższym HP (najpierw sojuszników)\nJeśli wśród celów ataku jest sojusznik: obrażenia +30%\n\n[BeforeAttack] Jeśli [Breath] wynosi mniej niż 15, traci HP równe 10% maks. HP i zyskuje: [Breath] 5, [Breath] (licznik +5)\n- Ten efekt nie może przełamać ani zabić\n- Za każdego sojusznika wśród celów ataku zyskuje: [Breath] <style="highlight">2</style> (maks. <style="highlight">4</style>)\n\n[EndSkill] Jeśli cel zginął, zyskuje na następną turę: [HoldingBreath] 3 (1 raz na turę). Jeśli celem był sojusznik, dodatkowo:\n- Sojusznik, który po tym zabiciu wychodzi z rezerwy lub dołącza do walki, zyskuje: [Breath] 4, [Breath] (licznik +<style="highlight">4</style>)\n<style="highlight">- Odzyskuje Poczytalność zużytą na tę umiejętność i zyskuje po 1 zasobie E.G.O każdego zużytego typu</style>
128. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합)% (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [HoldingBreath] <style="highlight">7</style> 얻음 (턴 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [HoldingBreath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HoldingBreath] = 깊은 들숨 / Deep Inhale
   EN: [OnSucceedAttack] Gain <style="highlight">7</style> [HoldingBreath] (once per turn)
   PL: [OnSucceedAttack] Zyskuje: [HoldingBreath] <style="highlight">7</style> (1 raz na turę)
130. [Pasywka E.G.O — nazwa] 숨
   źródło: Passive_Ego.json :: dataList[id=2040811].name
   limit: do 40 znaków
   EN: Breath
   PL: Oddech
131. [Pasywka E.G.O — opis] 이 E.G.O 스킬을 사용한 다음 턴 시작 시, [NebulizerInhale] 1 얻음 (턴 당 1회)\n- 이 스킬로 적을 처치하였다면 처치한 대상 수만큼 [NebulizerInhale] 추가로 얻음\n- 이 스킬로 아군을 처치하였다면 (처치한 대상 수 X 2)만큼 [NebulizerInhale] 추가로 얻음\n- 이 수치는 이번 전투 동안 누적됨
   źródło: Passive_Ego.json :: dataList[id=2040811].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [NebulizerInhale]
   znaczenie tagów: [NebulizerInhale] = 네뷸라이저 β / Nebulizer β
   EN: Next Turn Start after using this E.G.O Skill: gain 1 [NebulizerInhale] (once per turn)\n- If this Skill defeated enemies, gain additional [NebulizerInhale] equal to the number of targets defeated\n- If this Skill defeated allies, gain (targets defeated x 2) additional [NebulizerInhale]\n- This value Stacks over this Encounter's duration
   PL: Na początku tury po użyciu tej umiejętności E.G.O zyskuje: [NebulizerInhale] 1 (1 raz na turę)\n- Za zabicia wrogów tą umiejętnością zyskuje dodatkowo: [NebulizerInhale] (liczba zabitych celów)\n- Za zabicia sojuszników tą umiejętnością zyskuje dodatkowo: [NebulizerInhale] (liczba zabitych celów x 2)\n- Ta wartość kumuluje się przez całą walkę
132. [Głos E.G.O [battle_awaken_20408_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20408_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Głos E.G.O [battle_awaken_20408_1] (E.G.O Activation)] 원망도 뉘우침도 소용이 없었으니, 그저 무언가를 잡으려 애썼을 뿐.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20408_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Resentment, penance... all of it, to no avail.\nI was only reaching out to grasp onto something, anything.
   PL: Na nic żal i skrucha.\nChciałam tylko czegoś się uchwycić.
134. [Głos E.G.O [battle_erosion_20408_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20408_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Głos E.G.O [battle_erosion_20408_1] (E.G.O Corrosion)] 들이쉬고… 내쉬어도… 이 고통은 사라지지 않나…
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20408_1].dlg
   limit: do 120 znaków
   EN: I breathe in... and out... but it won't stop hurting...
   PL: Wdech… wydech… a ten ból nie mija…

## E.G.O [20409] Great Trichiliocosm [三千大世界] (삼천대세계 [三千大世界]) — Ryōshū
- postać: Ryōshū (료슈) · ID E.G.O: `20409`

136. [Karta E.G.O — nazwa] 삼천대세계 [三千大世界]
   źródło: Egos.json :: dataList[id=20409].name
   limit: do 40 znaków
   EN: Great Trichiliocosm [三千大世界]
   PL: Wielki Trzytysięczny Świat
137. [Karta E.G.O — opis] 료슈 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20409].desc
   limit: do 120 znaków
   EN: Ryōshū’s E.G.O Gear
   PL: E.G.O: Ryōshū
138. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 삼천대세계[三千大世界]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].name ; dataList[id=2040911].levelList[level=3].name ; dataList[id=2040911].levelList[level=4].name
   limit: do 40 znaków
   EN: Great Trichiliocosm [三千大世界]
   PL: Wielki Trzytysięczny Świat
139. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 나생접[羅生蝶]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].abName ; dataList[id=2040911].levelList[level=3].abName ; dataList[id=2040911].levelList[level=4].abName
   limit: do 50 znaków
   EN: Butterfly of Entangled Lives [羅生蝶]
   PL: Motyl Splątanych Żywotów
140. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] (최대 공명 수)만큼 [Breath] 얻음 (최대 7)\n\n[EndSkill] [RyoshuEGOPF] 1 얻음\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Breath], [EndSkill], [RyoshuEGOPF]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max 7)\n\n[EndSkill] Gain 1 [RyoshuEGOPF]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: [BeforeAttack] Zyskuje: [Breath] (najwyższy rezonans) (maks. 7)\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
141. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
142. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
143. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
145. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +30% Damage on Critical Hit
   PL: Obrażenia krytyczne +30%
147. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 +1% (최대 100%)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Consume all [RyoshuEGOPF] on self and deal +1% damage for every 5 [RyoshuEGOPF] consumed (max 100%)
   PL: [OnStartCoin] Zużywa cały efekt [RyoshuEGOPF] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)
148. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 3 — podsumowanie] [OnStartCoin] [RyoshuEGOPF]에 비례하여 피해량이 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=1].coinlist[#2].coindescs[#2].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Deal more damage based on [RyoshuEGOPF]
   PL: [OnStartCoin] Obrażenia rosną proporcjonalnie do efektu [RyoshuEGOPF]
149. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] (최대 공명 수)만큼 [Breath] 얻음 (최대 7)\n<style="highlight">[BeforeAttack] 자신의 [Breath] 횟수 2 증가</style>\n\n[EndSkill] [RyoshuEGOPF] 1 얻음\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [EndSkill], [RyoshuEGOPF]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max 7)\n<style="highlight">[BeforeAttack] Gain +2 [Breath] Count</style>\n\n[EndSkill] Gain 1 [RyoshuEGOPF]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: [BeforeAttack] Zyskuje: [Breath] (maks. rezonans) (maks. 7)\n<style="highlight">[BeforeAttack] [Breath]: licznik +2</style>\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
150. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
151. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040911].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2<style="highlight"></style>
152. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Binding] 1 부여</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Binding] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [Binding] 1</style>
153. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2040911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2040911].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2<style="highlight"></style>
155. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[CriticalOnSucceedAttack] 마지막 코인 위력 +3 (스킬 당 1회)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Coin Power +3 for the final Coin (once per Skill)</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Moc ostatniej monety +3 (1 raz na umiejętność)</style>
156. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +30%<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: +30% Damage on Critical Hit<style="highlight"></style>
   PL: Obrażenia krytyczne +30%<style="highlight"></style>
158. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 3 — opis] <style="highlight">[OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 위력) 10당 피해량 +1% (최대 30%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnStartCoin] Deal +1% damage for every 10 ([Combustion] Potency + [Laceration] Potency) on all targets (max 30%)</style>
   PL: <style="highlight">[OnStartCoin] Obrażenia +1% za każde 10 pkt (moc [Combustion] + [Laceration] wszystkich celów) (maks. 30%)</style>
159. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 4 — opis] <style="highlight">[OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 횟수) 10당 코인 위력 +1 (최대 3)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnStartCoin] Coin Power +1 for every 10 ([Combustion] Count + [Laceration] Count) on all targets (max 3)</style>
   PL: <style="highlight">[OnStartCoin] Moc monety +1 za każde 10 pkt (licznik [Combustion] + [Laceration] wszystkich celów) (maks. 3)</style>
160. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 5 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 +1% (최대 100%)\n- 공격 대상이 1명이면, 이 효과가 1.5배로 적용됨 (집중 전투인 경우, 본체를 기준으로 판정)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Consume all [RyoshuEGOPF] on self and deal +1% damage for every 5 [RyoshuEGOPF] consumed (max 100%)\n- When attacking just a single target, the damage modifying effect above is applied at 1.5x its value (in Focused Encounters, a Core and its connected Parts count as a single target)
   PL: [OnStartCoin] Zużywa cały efekt [RyoshuEGOPF] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)\n- Jeśli cel ataku jest tylko 1, efekt działa 1,5 raza mocniej (w skupionej walce liczy się Korpus)
161. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 5 — podsumowanie] <style="highlight">[OnStartCoin] [RyoshuEGOPF]에 비례하여 피해량이 증가</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=3].coinlist[#2].coindescs[#4].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: <style="highlight">[OnStartCoin] Deal more damage based on [RyoshuEGOPF]</style>
   PL: <style="highlight">[OnStartCoin] Obrażenia rosną proporcjonalnie do efektu [RyoshuEGOPF]</style>
162. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] (최대 공명 수)만큼 [Breath] 얻음 (최대 7)\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n\n[EndSkill] [RyoshuEGOPF] 1 얻음\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Breath], [EndSkill], [RyoshuEGOPF]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [BeforeAttack] Gain (highest Reson.) [Breath] (max 7)\n[BeforeAttack] Gain <style="highlight">+3</style> [Breath] Count\n\n[EndSkill] Gain 1 [RyoshuEGOPF]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: [BeforeAttack] Zyskuje: [Breath] (maks. rezonans) (maks. 7)\n[BeforeAttack] [Breath]: licznik +<style="highlight">3</style>\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] 1\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
163. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1<style="highlight"></style>
164. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] 마지막 코인 위력 <style="highlight">+5</style> (스킬 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Coin Power <style="highlight">+5</style> for the final Coin (once per Skill)
   PL: [CriticalOnSucceedAttack] Moc ostatniej monety <style="highlight">+5</style> (1 raz na umiejętność)
165. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 위력) 10당 피해량 +1% <style="highlight">(최대 50%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnStartCoin] Deal +1% damage for every 10 ([Combustion] Potency + [Laceration] Potency) on all targets <style="highlight">(max 50%)</style>
   PL: [OnStartCoin] Obrażenia +1% za każde 10 pkt (moc [Combustion] + [Laceration] wszystkich celów) <style="highlight">(maks. 50%)</style>
166. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 횟수) 10당 코인 위력 +1 <style="highlight">(최대 5)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnStartCoin] Coin Power +1 for every 10 ([Combustion] Count + [Laceration] Count) on all targets <style="highlight">(max 5)</style>
   PL: [OnStartCoin] Moc monety +1 za każde 10 pkt (licznik [Combustion] + [Laceration] wszystkich celów) <style="highlight">(maks. 5)</style>
167. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 5 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 +1% <style="highlight">(최대 198%)</style>\n- 공격 대상이 1명이면, 이 효과가 <style="highlight">2배</style>로 적용됨 (집중 전투인 경우, 본체를 기준으로 판정)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Consume all [RyoshuEGOPF] on self and deal +1% damage for every 5 [RyoshuEGOPF] consumed <style="highlight">(max 198%)</style>\n- When attacking just a single target, the damage modifying effect above is applied at <style="highlight">2x</style> its value (in Focused Encounters, a Core and its connected Parts count as a single target)
   PL: [OnStartCoin] Zużywa cały efekt [RyoshuEGOPF] na sobie; obrażenia +1% za każde 5 zużytych punktów <style="highlight">(maks. 198%)</style>\n- Jeśli cel ataku jest tylko 1, efekt działa <style="highlight">2 razy</style> mocniej (w skupionej walce liczy się Korpus)
168. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 5 — podsumowanie] [OnStartCoin] [RyoshuEGOPF]에 비례하여 피해량이 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040911].levelList[level=4].coinlist[#2].coindescs[#4].summary
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 삼천대세계[三千大世界]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].name ; dataList[id=2040921].levelList[level=3].name ; dataList[id=2040921].levelList[level=4].name
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 나생접[羅生蝶]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].abName ; dataList[id=2040921].levelList[level=3].abName ; dataList[id=2040921].levelList[level=4].abName
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 20을 초과하는 [Breath]을 최대 20까지 소모하여, 소모한 [Breath] 1당 최대 체력의 1% 회복 (최소 1), 이 스킬 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [RyoshuEGOPF]이 999면, 기본 위력 +1\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n\n[EndSkill] [RyoshuEGOPF] 10 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Breath], [RyoshuEGOPF], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Consume a maximum of 20 surplus [Breath] past 20 [Breath] on self, and for every [Breath] consumed, heal 1% of max HP (min 1 HP) and deal +1% damage with this Skill\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] At 999 [RyoshuEGOPF], Base Power +1\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n\n[EndSkill] Gain 10 [RyoshuEGOPF]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zużywa do 20 pkt [Breath] ponad 20; za każdy zużyty punkt [Breath] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%\n[BeforeAttack] [Breath]: licznik +3\n[BeforeAttack] Jeśli [RyoshuEGOPF] wynosi 999: moc bazowa +1\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] 10
172. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
174. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 +1% (최대 100%)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — podsumowanie] [OnStartCoin] [RyoshuEGOPF]에 비례하여 피해량이 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=1].coinlist[#2].coindescs[#2].summary
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 20을 초과하는 [Breath]을 최대 20까지 소모하여, 소모한 [Breath] 1당 최대 체력의 1% 회복 (최소 1), 이 스킬 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [RyoshuEGOPF]이 999면, 기본 위력 <style="highlight">+2</style>\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n\n[EndSkill] [RyoshuEGOPF] <style="highlight">20</style> 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Breath], [RyoshuEGOPF], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Consume a maximum of 20 surplus [Breath] past 20 [Breath] on self, and for every [Breath] consumed, heal 1% of max HP (min 1 HP) and deal +1% damage with this Skill\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] At 999 [RyoshuEGOPF], Base Power <style="highlight">+2</style>\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n\n[EndSkill] Gain <style="highlight">20</style> [RyoshuEGOPF]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zużywa do 20 pkt [Breath] ponad 20; za każdy zużyty punkt [Breath] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%\n[BeforeAttack] [Breath]: licznik +3\n[BeforeAttack] Jeśli [RyoshuEGOPF] wynosi 999: moc bazowa <style="highlight">+2</style>\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] <style="highlight">20</style>
181. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 151 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Binding] 1 부여</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2040921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2040921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[CriticalOnSucceedAttack] 마지막 코인 피해량 +30% (스킬 당 1회)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal +30% damage with the final Coin (once per Skill)</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Obrażenia ostatniej monety +30% (1 raz na umiejętność)</style>
187. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +30%<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 157 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 3 — opis] <style="highlight">[OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 위력) 10당 피해량 +1% (최대 30%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 158 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 4 — opis] <style="highlight">[OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 횟수) 10당 최종 위력 +1 (최대 3)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnStartCoin] Final Power +1 for every 10 ([Combustion] Count + [Laceration] Count) on all targets (max 3)</style>
   PL: <style="highlight">[OnStartCoin] Moc końcowa +1 za każde 10 pkt (licznik [Combustion] + [Laceration] wszystkich celów) (maks. 3)</style>
191. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 5 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 +1% (최대 100%)\n<style="highlight">- 공격 대상이 1명이면, 이 효과가 1.5배로 적용됨 (집중 전투인 경우, 본체를 기준으로 판정)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Consume all [RyoshuEGOPF] on self and deal +1% damage for every 5 [RyoshuEGOPF] consumed (max 100%)\n<style="highlight">- When attacking just a single target, the damage modifying effect above is applied at 1.5x its value (in Focused Encounters, a Core and its connected Parts count as a single target)</style>
   PL: [OnStartCoin] Zużywa cały efekt [RyoshuEGOPF] na sobie; obrażenia +1% za każde 5 zużytych punktów (maks. 100%)\n<style="highlight">- Jeśli cel ataku jest tylko 1, efekt działa 1,5 raza mocniej (w skupionej walce liczy się Korpus)</style>
192. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 5 — podsumowanie] [OnStartCoin] [RyoshuEGOPF]에 비례하여 피해량이 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=3].coinlist[#2].coindescs[#4].summary ; dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#4].summary
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 20을 초과하는 [Breath]을 최대 20까지 소모하여, 소모한 [Breath] 1당 최대 체력의 1% 회복 (최소 1), 이 스킬 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 <style="highlight">5</style> 증가\n[BeforeAttack] 자신의 [RyoshuEGOPF]이 999면, 기본 위력 <style="highlight">+3</style>\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n\n[EndSkill] [RyoshuEGOPF] <style="highlight">33</style> 얻음
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Breath], [RyoshuEGOPF], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Consume a maximum of 20 surplus [Breath] past 20 [Breath] on self, and for every [Breath] consumed, heal 1% of max HP (min 1 HP) and deal +1% damage with this Skill\n[BeforeAttack] Gain <style="highlight">+5</style> [Breath] Count\n[BeforeAttack] At 999 [RyoshuEGOPF], Base Power <style="highlight">+3</style>\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n\n[EndSkill] Gain <style="highlight">33</style> [RyoshuEGOPF]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Zużywa do 20 pkt [Breath] ponad 20; za każdy zużyty punkt [Breath] odzyskuje 1% maks. HP (min. 1), obrażenia tej umiejętności +1%\n[BeforeAttack] [Breath]: licznik +<style="highlight">5</style>\n[BeforeAttack] Jeśli [RyoshuEGOPF] wynosi 999: moc bazowa <style="highlight">+3</style>\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. -9)\n\n[EndSkill] Zyskuje: [RyoshuEGOPF] <style="highlight">33</style>
194. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] 마지막 코인 피해량 <style="highlight">+50%</style> (스킬 당 1회)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Deal <style="highlight">+50%</style> damage with the final Coin (once per Skill)
   PL: [CriticalOnSucceedAttack] Obrażenia ostatniej monety <style="highlight">+50%</style> (1 raz na umiejętność)
196. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 위력) 10당 피해량 +1% <style="highlight">(최대 50%)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 165 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnStartCoin] (모든 대상의 [Combustion] + [Laceration] 횟수) 10당 최종 위력 +1 <style="highlight">(최대 5)</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Combustion], [Laceration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnStartCoin] Final Power +1 for every 10 ([Combustion] Count + [Laceration] Count) on all targets <style="highlight">(max 5)</style>
   PL: [OnStartCoin] Moc końcowa +1 za każde 10 pkt (licznik [Combustion] + [Laceration] wszystkich celów) <style="highlight">(maks. 5)</style>
198. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 5 — opis] [OnStartCoin] 자신의 [RyoshuEGOPF]을 모두 소모하고, 소모한 수치 5당 피해량 <style="highlight">+1.25% (최대 248%)</style>\n- 공격 대상이 1명이면, 이 효과가 <style="highlight">2배</style>로 적용됨 (집중 전투인 경우, 본체를 기준으로 판정)
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040921].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin], [RyoshuEGOPF]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [OnStartCoin] Consume all [RyoshuEGOPF] on self and deal <style="highlight">+1.25%</style> damage for every 5 [RyoshuEGOPF] consumed <style="highlight">(max 248%)</style>\n- When attacking just a single target, the damage modifying effect above is applied at <style="highlight">2x</style> its value (in Focused Encounters, a Core and its connected Parts count as a single target)
   PL: [OnStartCoin] Zużywa cały efekt [RyoshuEGOPF] na sobie; obrażenia za każde 5 zużytych punktów <style="highlight">+1,25% (maks. 248%)</style>\n- Jeśli cel ataku jest tylko 1, efekt działa <style="highlight">2 razy</style> mocniej (w skupionej walce liczy się Korpus)
199. [Pasywka E.G.O — nazwa] 삼도[三途]
   źródło: Passive_Ego.json :: dataList[id=2040911].name
   limit: do 40 znaków
   EN: Sanzu [三途]
   PL: Trzy Ścieżki
200. [Pasywka E.G.O — opis] 공격 스킬 종료 시 적이 흐트러짐 상태가 되었거나 사망했으면, 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2040911].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [CriticalDamageUp]
   znaczenie tagów: [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: After using an Attack Skill, if the enemy is Staggered or defeated, gain 1 [CriticalDamageUp] next turn (3 times per turn)
   PL: Po ataku, jeśli wróg wpadł w stan przełamania lub zginął, zyskuje na następną turę: [CriticalDamageUp] 1 (maks. 3 razy na turę)
201. [Głos E.G.O [battle_awaken_20409_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Głos E.G.O [battle_awaken_20409_1] (E.G.O Activation)] 세 번 베어낸다. 과거를 천 번 단조하여 베어내고, 미래에서 천 번 거슬러 찢어 내고, 찰나의 일순. 다시 천 번을 끊어. 삼천대세계(三千大世界).
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_1].dlg
   limit: do 260 znaków
   EN: The three severings: Reforge the past a thousandfold to cut it apart, retrace the future a thousandfold to rip it apart, rive the kṣaṇa of circumvolution another thousandfold. Sanzendaisekai (三千大世界).
   PL: Trzy cięcia. Przekuć przeszłość tysiąc razy i ją przeciąć, tysiąc razy rozedrzeć przyszłość pod prąd, w ułamku mgnienia. Znów tysiąc razy rozciąć. Wielki Trzytysięczny Świat.
203. [Głos E.G.O [battle_awaken_20409_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Głos E.G.O [battle_awaken_20409_2] (E.G.O Activation)] 세 번 베어낸다.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_2].dlg
   limit: do 120 znaków
   EN: The three severings:
   PL: Trzy cięcia.
205. [Głos E.G.O [battle_awaken_20409_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Głos E.G.O [battle_awaken_20409_3] (E.G.O Activation)] 과거를 천 번 단조하여 베어내고,
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_3].dlg
   limit: do 120 znaków
   EN: Reforge the past a thousandfold to cut it apart,
   PL: Przekuć przeszłość tysiąc razy i ją przeciąć,
207. [Głos E.G.O [battle_awaken_20409_4] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_4].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Głos E.G.O [battle_awaken_20409_4] (E.G.O Activation)] 미래에서 천 번 거슬러 찢어 내고,
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_4].dlg
   limit: do 120 znaków
   EN: retrace the future a thousandfold to rip it apart,
   PL: tysiąc razy rozedrzeć przyszłość pod prąd,
209. [Głos E.G.O [battle_awaken_20409_5] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_5].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Głos E.G.O [battle_awaken_20409_5] (E.G.O Activation)] 찰나의 일순. 다시 천 번을 끊어. 삼천대세계(三千大世界).
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_awaken_20409_5].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: rive the kṣaṇa of circumvolution another thousandfold.\nSanzendaisekai (三千大世界).
   PL: w ułamku mgnienia. Znów tysiąc razy rozciąć.\nWielki Trzytysięczny Świat.
211. [Głos E.G.O [battle_erosion_20409_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Głos E.G.O [battle_erosion_20409_1] (E.G.O Corrosion)] 성수의 미래를 파하고,
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_1].dlg
   limit: do 120 znaków
   EN: Destroy the starborn future.
   PL: Zniszczyć przyszłą Kalpę Gwiazd,
213. [Głos E.G.O [battle_erosion_20409_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Głos E.G.O [battle_erosion_20409_2] (E.G.O Corrosion)] 장엄한 과거에 머물렀으니.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_2].dlg
   limit: do 120 znaków
   EN: Dwell in the glorious past.
   PL: trwać w przeszłej Kalpie Chwały.
215. [Głos E.G.O [battle_erosion_20409_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_3].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Głos E.G.O [battle_erosion_20409_3] (E.G.O Corrosion)] 현겁의 일섬, 산산히 조각내어.
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_3].dlg
   limit: do 120 znaków
   EN: Dissever all with Bhadrakalpa's singular strike.
   PL: Jednym błyskiem Szczęsnej Kalpy rozbić w drobny mak.
217. [Głos E.G.O [battle_erosion_20409_4] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_4].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Głos E.G.O [battle_erosion_20409_4] (E.G.O Corrosion)] 삼천대세계(三千大世界).
   źródło: EGOVoiceDig/Voice_EGO_Ryoshu_4.json :: dataList[id=battle_erosion_20409_4].dlg
   limit: do 120 znaków
   EN: Sanzendaisekai (三千大世界).
   PL: Wielki Trzytysięczny Świat.

## E.G.O [20501] Chains of Others (타인의 사슬) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20501`

219. [Karta E.G.O — nazwa] 타인의 사슬
   źródło: Egos-a1c9p3.json :: dataList[id=205011].name
   limit: do 40 znaków
   EN: Chains of Others
   PL: Cudze Łańcuchy
220. [Karta E.G.O — opis] 뫼르소 연출 전용 EGO 장비
   źródło: Egos-a1c9p3.json :: dataList[id=205011].desc
   limit: do 120 znaków
   EN: Meursault's Battle Cinematic Exclusive E.G.O
   PL: E.G.O do scen walki: Meursault
221. [Karta E.G.O — nazwa] 타인의 사슬
   źródło: Egos.json :: dataList[id=20501].name
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Karta E.G.O — opis] 뫼르소의 기본 EGO 장비
   źródło: Egos.json :: dataList[id=20501].desc
   limit: do 120 znaków
   EN: Meursault’s Base E.G.O
   PL: Bazowe E.G.O: Meursault
223. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 타인의 사슬
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].name ; dataList[id=2050111].levelList[level=3].name ; dataList[id=2050111].levelList[level=4].name
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 뫼르소
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].abName ; dataList[id=2050111].levelList[level=3].abName ; dataList[id=2050111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Meursault
   PL: Meursault
225. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę Spętanie 3
226. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Gain 3 [Binding] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Spętanie 3
227. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 2 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 2
228. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Gain 2 [Reduction] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Spadek Mocy Ataku 2
229. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 5 부여
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 5
230. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 5 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Gain 5 [Binding] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Spętanie 5
231. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 4 부여
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2050111].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 4 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 4
232. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 4 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Gain 4 [Reduction] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Spadek Mocy Ataku 4
233. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttackHead] 다음 턴에 보호 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=3].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Gain 2 Protection next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: Ochrona 2
234. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Gain 3 [Reduction] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Spadek Mocy Ataku 3
235. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 다음 턴에 보호 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2050111].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Gain 2 Protection next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Ochrona 2
236. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — nazwa] 타인의 사슬
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].name
   (powtórzenie elementu 219 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — źródło (Anomalia)] 뫼르소
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].abName
   (powtórzenie elementu 224 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 5 부여
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 5 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 5
239. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 얻음
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Gain 3 [Binding] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Binding] 3
240. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 4 부여
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 4 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Reduction] 4
241. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [Reduction] 3 얻음
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Gain 3 [Reduction] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Reduction] 3
242. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 다음 턴에 [Protection] 2 얻음
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2050112].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Protection]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Protection] = 보호 / Protection
   EN: [OnSucceedAttack] Gain 2 [Protection] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Protection] 2
243. [Pasywka E.G.O — nazwa] 판단 거부
   źródło: Passive_Ego.json :: dataList[id=2050111].name
   limit: do 40 znaków
   EN: Refusal to Judge
   PL: Odmowa osądu
244. [Pasywka E.G.O — opis] 전투 시작 시 자신이 3개 이상의 스킬의 타겟이 되었다면, 보호 3을 얻음
   źródło: Passive_Ego.json :: dataList[id=2050111].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Combat Start: Gain 3 [Protection] if this unit is targeted by 3 or more Skills
   PL: Jeśli na początku walki jednostkę obrały za cel co najmniej 3 umiejętności, zyskuje Ochronę 3
245. [Głos E.G.O [battle_awaken_20501_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20501_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Głos E.G.O [battle_awaken_20501_1] (E.G.O Activation)] 수많은 것들이 옥죄어 온다…
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20501_1].dlg
   limit: do 120 znaków
   EN: The multitude tightens its hold…
   PL: Tak wiele rzeczy zaciska się wokół mnie…
247. [Głos E.G.O [battle_awaken_20501_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20501_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Głos E.G.O [battle_awaken_20501_2] (E.G.O Activation)] 수많은 시선들이 끊임없이 옥죄어 올지라도… 나는 기꺼이…!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20501_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though the gaze of the multitude may always tighten its hold...\nI will gladly—!
   PL: Choćby niezliczone spojrzenia bez końca mnie osaczały…\nja chętnie…!

## E.G.O [20502] Screwloose Wallop (나사빠진 일격) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20502`

249. [Karta E.G.O — nazwa] 나사빠진 일격
   źródło: Egos.json :: dataList[id=20502].name
   limit: do 40 znaków
   EN: Screwloose Wallop
   PL: Cios bez Piątej Klepki
250. [Karta E.G.O — opis] 뫼르소 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20502].desc
   limit: do 120 znaków
   EN: Meursault’s E.G.O Gear
   PL: E.G.O: Meursault
251. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 나사빠진 일격
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=1].name ; dataList[id=2050211].levelList[level=3].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 너 맞아볼래? 매우?
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=1].abName ; dataList[id=2050211].levelList[level=3].abName
   limit: do 50 znaków
   EN: You Want To Get Beat? Hurtily?
   PL: Chcesz oberwać? Boleśnie?
253. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 보호 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Gain 3 Protection
   PL: [EndSkill] Zyskuje: Ochrona 3
254. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 마비 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050211].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Paralysis]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttackHead] Inflict 3 [Paralysis]
   PL: [OnSucceedAttackHead] Nakłada: Paraliż 3
255. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 보호 3 얻음\n[EndSkill] 다음 턴에 시술 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2050211].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Gain 3 Protection\n[EndSkill] Gain 1 Surgery next turn
   PL: [EndSkill] Zyskuje: Ochrona 3\n[EndSkill] Zyskuje na następną turę: Zabieg 1
256. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 나사빠진 일격
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=1].name ; dataList[id=2050221].levelList[level=3].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 너 맞아볼래? 매우?
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=1].abName ; dataList[id=2050221].levelList[level=3].abName
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [EndSkill] 다음 턴에 시술 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=1].desc ; dataList[id=2050221].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Gain 2 Surgery next turn
   PL: [EndSkill] Zyskuje na następną turę: Zabieg 2
259. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 마비 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] 피해량의 30%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: Raise Stagger Threshold by 30% of damage dealt
   PL: Zadaje obrażenia przełamania równe 30% zadanych obrażeń
261. [Pasywka E.G.O — nazwa] 마지막 개조
   źródło: Passive_Ego.json :: dataList[id=2050211].name
   limit: do 40 znaków
   EN: Final Augment
   PL: Ostatnia modyfikacja
262. [Pasywka E.G.O — opis] 체력이 25%미만일 때 <나사빠진 일격> E.G.O 스킬 사용시 매 턴마다 공격 위력 증가, 수비 위력 증가, 신속 3을 얻고, 3턴 뒤 사망함.
   źródło: Passive_Ego.json :: dataList[id=2050211].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Endurance], [Agility]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Endurance] = 수비 위력 증가 / Defense Power Up; [Agility] = 신속 / Haste
   EN: If the E.G.O Skill <Screwloose Wallop> is used when this unit is at less than 25% HP, this unit gains 3 [Enhancement], [Endurance], and [Agility] every turn, but dies in 3 turns
   PL: Po użyciu umiejętności E.G.O <Cios bez Piątej Klepki> przy HP poniżej 25% co turę zyskuje Wzrost Mocy Ataku, Wzrost Mocy Obrony i Przyspieszenie 3, a po 3 turach umiera.
263. [Głos E.G.O [battle_awaken_20502_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20502_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Głos E.G.O [battle_awaken_20502_1] (E.G.O Activation)] 순서에 따라 대상을 제거합니다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20502_1].dlg
   limit: do 120 znaków
   EN: Eliminating target under procedure.
   PL: Eliminuję cel zgodnie z procedurą.
265. [Głos E.G.O [battle_erosion_20502_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20502_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Głos E.G.O [battle_erosion_20502_1] (E.G.O Corrosion)] 장애물을 찍어 누른다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20502_1].dlg
   limit: do 120 znaków
   EN: Obstacles will be quelled.
   PL: Przeszkodę zmiażdżyć.

## E.G.O [20503] Pursuance (집행) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20503`

267. [Karta E.G.O — nazwa] 집행
   źródło: Egos.json :: dataList[id=20503].name
   limit: do 40 znaków
   EN: Pursuance
   PL: Egzekucja
268. [Karta E.G.O — opis] 뫼르소 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20503].desc
   (powtórzenie elementu 250 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 집행
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=1].name ; dataList[id=2050311].levelList[level=3].name
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 하늘 집행관의 보좌
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=1].abName ; dataList[id=2050311].levelList[level=3].abName
   limit: do 40 znaków
   EN: Heavenly Executor’s Scribe
   PL: Pomocnik Niebiańskiego Egzekutora
271. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 자신을 제외하고 현재 체력이 가장 낮은 아군 2명 최대 체력의 15%만큼 체력 회복
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 other allies with the least HP for 15% of Max HP
   PL: [EndSkill] 2 sojuszników z najniższym obecnym HP (bez tej jednostki) odzyskuje HP równe 15% maks. HP
272. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttackHead] Trigger [VibrationExplosion]
   PL: [OnSucceedAttackHead] Wywołuje: Wybuch Drżenia
273. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [EndSkill] 자신을 제외하고 현재 체력이 가장 낮은 아군 2명 최대 체력의 30%만큼 체력을 회복, 다음 턴에 보호 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 2 other allies with the least HP for 30% of Max HP; Apply 2 Protection next turn
   PL: [EndSkill] 2 sojuszników z najniższym HP (bez tej jednostki) odzyskuje 30% maks. HP; nakłada na następną turę: Ochrona 2
274. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2050311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wywołuje: Wybuch Drżenia
275. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 집행
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=1].name ; dataList[id=2050321].levelList[level=3].name
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 하늘 집행관의 보좌
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=1].abName ; dataList[id=2050321].levelList[level=3].abName
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력이 가장 낮은 아군 2명에게 다음 턴에 취약 1 부여, 다음 턴에 피해량 증가 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Vulnerable], [AttackDmgUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantIdentify] Targets randomly\n[EndSkill] Apply 1 [Vulnerable] and 2 [AttackDmgUp] next turn to 2 other allies with the least HP
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] Na 2 sojuszników z najniższym obecnym HP (bez tej jednostki) nakłada na następną turę: Podatność 1, Wzrost Obrażeń 2
278. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 272 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력이 가장 낮은 아군 2명에게 다음 턴에 취약 2 부여, 다음 턴에 피해량 증가 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=3].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Vulnerable], [AttackDmgUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Vulnerable] = 취약 / Fragile; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [CantIdentify] Targets randomly\n[EndSkill] Apply 2 [Vulnerable] and 3 [AttackDmgUp] next turn to 2 other allies with the least HP
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] Na 2 sojuszników z najniższym obecnym HP (bez tej jednostki) nakłada na następną turę: Podatność 2, Wzrost Obrażeń 3
280. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2050321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Pasywka E.G.O — nazwa] 하늘의 계시
   źródło: Passive_Ego.json :: dataList[id=2050311].name
   limit: do 40 znaków
   EN: Revelation from Above
   PL: Objawienie z niebios
282. [Pasywka E.G.O — opis] 조작 패널에서 가장 왼쪽의 스킬로 합 승리 시 다음 턴에 무작위 아군에게 공격 위력 증가 또는 수비 위력 증가 1 부여
   źródło: Passive_Ego.json :: dataList[id=2050311].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Endurance]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Endurance] = 수비 위력 증가 / Defense Power Up
   EN: After winning a Clash with the leftmost Skill on the Dashboard, apply 1 [Enhancement] or [Endurance] to a random ally next turn
   PL: Po wygranym starciu umiejętnością skrajnie z lewej na panelu sterowania nakłada na następną turę na losowego sojusznika: Wzrost Mocy Ataku lub Wzrost Mocy Obrony 1
283. [Głos E.G.O [battle_awaken_20503_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20503_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Głos E.G.O [battle_awaken_20503_1] (E.G.O Activation)] 내가 너를 위해 기도할 것이니, 너는 반드시 부서진다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20503_1].dlg
   limit: do 120 znaków
   EN: I will pray for you, so that you shall surely break.
   PL: Będę się za ciebie modlił, a ty z pewnością pękniesz.
285. [Głos E.G.O [battle_erosion_20503_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20503_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Głos E.G.O [battle_erosion_20503_1] (E.G.O Corrosion)] 너만큼은… 나를 용서하지 말라.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20503_1].dlg
   limit: do 120 znaków
   EN: Before anyone else, you… shan’t pardon me.
   PL: Chociaż ty… mi nie przebaczaj.

## E.G.O [20504] Capote (카포테) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20504`

287. [Karta E.G.O — nazwa] 카포테
   źródło: Egos.json :: dataList[id=20504].name
   limit: do 40 znaków
   EN: Capote
   PL: Capote
288. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20504].desc
   limit: do 120 znaków
   EN: Meursault’s E.G.O Gear
   PL: E.G.O: Meursault
289. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 카포테
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].name ; dataList[id=2050411].levelList[level=3].name ; dataList[id=2050411].levelList[level=4].name
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 놋쇠 황소
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].abName ; dataList[id=2050411].levelList[level=3].abName ; dataList[id=2050411].levelList[level=4].abName
   limit: do 40 znaków
   EN: Brazen Bull
   PL: Spiżowy Byk
291. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 다음 턴에 신속 1, 분노 위력 증가 1, 타격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Agility]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste
   EN: [EndSkill] Gain 1 [Agility], 1 Wrath Power Up, and 1 Blunt Power Up next turn
   PL: [EndSkill] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1
292. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL: [OnSucceedAttack] Nakłada: Oparzenie 4
293. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 화상 수치만큼 진동 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict [Vibration] by [Combustion] on target
   PL: [OnSucceedAttack] Nakłada Drżenie o wartości równej Oparzeniu celu
294. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 3 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 1 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; if the [VibrationExplosion] Staggered the target, inflict +1 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -3. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych wrogów +1
295. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] [EndSkill] 다음 턴에 신속 2, 분노 위력 증가 1, 타격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].desc ; dataList[id=2050411].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Agility]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste
   EN: [EndSkill] Gain 2 [Agility], 1 Wrath Power Up, and 1 Blunt Power Up next turn
   PL: [EndSkill] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1
296. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 7 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 7 [Combustion]
   PL: [OnSucceedAttack] Nakłada: Oparzenie 7
297. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 무작위 적 5명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] on 5 random enemies
   PL: [OnSucceedAttack] Nakłada na 5 losowych wrogów: Oparzenie 2
298. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -2. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych wrogów +2
299. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 10 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] Nakłada: Oparzenie 10
300. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 무작위 적 5명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] on 5 random enemies
   PL: [OnSucceedAttack] Nakłada na 5 losowych wrogów: Oparzenie 3
301. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +3 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -2. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych wrogów +3
302. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 카포테
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].name ; dataList[id=2050421].levelList[level=3].name ; dataList[id=2050421].levelList[level=4].name
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 놋쇠 황소
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].abName ; dataList[id=2050421].levelList[level=3].abName ; dataList[id=2050421].levelList[level=4].abName
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 신속 1, 분노 위력 증가 1, 타격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Gain 1 [Agility], 1 Wrath Power Up, and 1 Blunt Power Up next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] Zyskuje na następną turę: Przyspieszenie 1, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1
305. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 6 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] Nakłada: Oparzenie 6
306. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 화상 수치만큼 진동 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 3 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -3. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych postaci +2
308. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 신속 2, 분노 위력 증가 1, 타격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].desc ; dataList[id=2050421].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [EndSkill], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Gain 2 [Agility], 1 Wrath Power Up, and 1 Blunt Power Up next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] Zyskuje na następną turę: Przyspieszenie 2, Wzrost Mocy Gniewu 1, Wzrost Mocy Uderzenia 1
309. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 10 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 무작위 캐릭터 5명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion] on 5 random units
   PL: [OnSucceedAttack] Nakłada na 5 losowych postaci: Oparzenie 2
311. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +3 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -2. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych postaci +3
312. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 화상 12 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 12 [Combustion]
   PL: [OnSucceedAttack] Nakłada: Oparzenie 12
313. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 무작위 캐릭터 5명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion] on 5 random units
   PL: [OnSucceedAttack] Nakłada na 5 losowych postaci: Oparzenie 3
314. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 4 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +4 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [VibrationExplosion]: licznik Drżenia -2. Jeśli [VibrationExplosion] przełamie cel: licznik Oparzenia 5 losowych postaci +4
315. [Pasywka E.G.O — nazwa] 삭히지 못한 흥분
   źródło: Passive_Ego.json :: dataList[id=2050411].name
   limit: do 40 znaków
   EN: Untempered Agitation
   PL: Nieokiełznane wzburzenie
316. [Pasywka E.G.O — opis] 전투 시작 시 자신이 2개 이상의 스킬의 타겟이 되었다면, 스킬 기본 위력이 1 증가하고, 피격 시 공격자에게 화상 1 부여 (턴 당 최대 5회)
   źródło: Passive_Ego.json :: dataList[id=2050411].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Combat Start: If this unit is targeted by 2 or more Skills, this unit’s Skills gain +1 Base Power; when hit, inflict 1 [Combustion] on the attacker (5 times per turn)
   PL: Jeśli na początku walki jednostkę obrały za cel co najmniej 2 umiejętności: moc bazowa umiejętności +1, a po przyjęciu ciosu nakłada na atakującego: Oparzenie 1 (maks. 5 razy na turę)
317. [Głos E.G.O [battle_awaken_20504_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20504_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Głos E.G.O [battle_awaken_20504_1] (E.G.O Activation)] …정지. 벗어날 수 없다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20504_1].dlg
   limit: do 120 znaków
   EN: …Halt. You may not escape.
   PL: …Stój. Nie uciekniesz.
319. [Głos E.G.O [battle_erosion_20504_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20504_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Głos E.G.O [battle_erosion_20504_1] (E.G.O Corrosion)] 직접 들이 받아 주지.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20504_1].dlg
   limit: do 120 znaków
   EN: I will gore you myself.
   PL: Sam wezmę cię na rogi.

## E.G.O [20505] Regret (후회) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20505`

321. [Karta E.G.O — nazwa] 후회
   źródło: Egos.json :: dataList[id=20505].name
   limit: do 40 znaków
   EN: Regret
   PL: Żal
322. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20505].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 후회
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].name ; dataList[id=2050511].levelList[level=3].name ; dataList[id=2050511].levelList[level=4].name
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 버려진 살인마
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].abName ; dataList[id=2050511].levelList[level=3].abName ; dataList[id=2050511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Forsaken Murderer
   PL: Porzucony Morderca
325. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — opis] [BeforeAttack] 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].desc ; dataList[id=2050511].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] Remove 1 random removable negative effect applied to self
   PL: [BeforeAttack] Usuwa z siebie 1 losowy usuwalny negatywny efekt
326. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 2 증가, (분노 완전 공명 수)/3만큼 추가 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count; Inflict (Wrath A-Reson. /3) additional [Vibration] Count
   PL: [OnSucceedAttack] Licznik Drżenia +2, dodatkowo +(pełny rezonans Gniewu)/3
327. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (6 + 2x(분노 완전 공명 수))%만큼 분노 피해를 줌
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (6 + 2x(Wrath A-Reson.))% of the final Stagger Threshold raised
   PL: [OnSucceedAttack] Wybuch Drżenia\nJeśli przy nim cel nie ma progów przełamania,\nzadaje obrażenia od Gniewu równe (6 + 2x(pełny rezonans Gniewu))% końcowych obrażeń przełamania
329. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 2개 제거
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] Remove 2 random removable negative effects applied to self
   PL: [BeforeAttack] Usuwa z siebie 2 losowe usuwalne negatywne efekty
330. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 횟수 3 증가, (분노 완전 공명 수)/3만큼 추가 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count; Inflict (Wrath A-Reson. /3) additional [Vibration] Count
   PL: [OnSucceedAttack] Licznik Drżenia +3, dodatkowo +(pełny rezonans Gniewu)/3
331. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (12 + 3x(분노 완전 공명 수))%만큼 분노 피해를 줌.
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (12 + 3x(Wrath A-Reson.))% of the final Stagger Threshold raised.
   PL: [OnSucceedAttack] Wybuch Drżenia\nJeśli przy nim cel nie ma progów przełamania,\nzadaje obrażenia od Gniewu równe (12 + 3x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.
332. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 후회
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].name ; dataList[id=2050521].levelList[level=3].name ; dataList[id=2050521].levelList[level=4].name
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 버려진 살인마
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].abName ; dataList[id=2050521].levelList[level=3].abName ; dataList[id=2050521].levelList[level=4].abName
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신에게 부정적인 효과가 부여되어 있으면 공격 가중치 +1
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].desc ; dataList[id=2050521].levelList[level=3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] If this unit has a negative status effect, Atk Weight +1
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Jeśli ma na sobie negatywny efekt: waga ataku +1
335. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 30%만큼 흐트러짐 손상 증가.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion].\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 30% of [Vibration] on target.\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Wybuch Drżenia.\nPrzy nim obrażenia przełamania rosną o 30% wartości Drżenia.\nLicznik Drżenia -1
336. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [EndSkill] 다음 턴에 속박 3, 타격 위력 증가 1을 얻음.
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Binding], [HitResultUp]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Binding] = 속박 / Bind; [HitResultUp] = 타격 위력 증가 / Blunt Power Up
   EN: [EndSkill] Gain 3 [Binding] and 1 [HitResultUp] next turn.
   PL: [EndSkill] Zyskuje na następną turę: Spętanie 3, Wzrost Mocy Uderzenia 1.
337. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 40%만큼 흐트러짐 손상 증가.\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (6 + 2x(분노 완전 공명 수))%만큼 분노 피해를 줌.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 40% of [Vibration] on target.\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (6 + 2x(Wrath A-Reson.))% of the final Stagger Threshold raised\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Wybuch Drżenia.\nPrzy nim obrażenia przełamania rosną o 40% wartości Drżenia.\nJeśli przy nim cel nie ma progów przełamania,\nzadaje obrażenia od Gniewu równe (6 + 2x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.\nLicznik Drżenia -1
338. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신에게 부정적인 효과가 부여되어 있으면 공격 가중치 +2
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] If this unit has a negative status effect, Atk Weight +2
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Jeśli ma na sobie negatywny efekt: waga ataku +2
339. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 50%만큼 흐트러짐 손상 증가.\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (12 + 3x(분노 완전 공명 수))%만큼 분노 피해를 줌.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50% of [Vibration] on target.\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (12 + 3x(Wrath A-Reson.))% of the final Stagger Threshold raised\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Wybuch Drżenia.\nPrzy nim obrażenia przełamania rosną o 50% wartości Drżenia.\nJeśli przy nim cel nie ma progów przełamania,\nzadaje obrażenia od Gniewu równe (12 + 3x(pełny rezonans Gniewu))% końcowych obrażeń przełamania.\nLicznik Drżenia -1
340. [Pasywka E.G.O — nazwa] 구속당한 분노
   źródło: Passive_Ego.json :: dataList[id=2050511].name
   limit: do 40 znaków
   EN: Bound Wrath
   PL: Spętany gniew
341. [Pasywka E.G.O — opis] 자신의 조작 패널에서 가장 왼쪽에 위치한 스킬의 기본 위력 1 감소. 코인 위력 2 증가\n턴 시작 시 속도가 4 이하면, 타격 위력 증가 1을 얻음.
   źródło: Passive_Ego.json :: dataList[id=2050511].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [HitResultUp]
   znaczenie tagów: [HitResultUp] = 타격 위력 증가 / Blunt Power Up
   EN: Base Power -1 and Coin Power +2 to the leftmost Skill on this unit's Dashboard\nTurn Start: At 4- Speed, Gain 1 [HitResultUp]
   PL: Umiejętność skrajnie z lewej na panelu: moc bazowa -1, moc monety +2\nNa początku tury przy szybkości 4 lub mniej zyskuje: Wzrost Mocy Uderzenia 1.
342. [Głos E.G.O [battle_awaken_20505_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20505_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Głos E.G.O [battle_awaken_20505_1] (E.G.O Activation)] 이 구속구가 나의 폭력을 저지하기엔, 턱없이 모자르지.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20505_1].dlg
   limit: do 120 znaków
   EN: This straight-jacket... isn't nearly enough to hold my violence back.
   PL: Ten kaftan jest stanowczo za słaby, by powstrzymać moją przemoc.
344. [Głos E.G.O [battle_erosion_20505_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20505_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Głos E.G.O [battle_erosion_20505_1] (E.G.O Corrosion)] 머리가… 금속으로… 뇌가 매끈… 해져서… 끝나, 시작해. 끝나, 시작해!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20505_1].dlg
   limit: do 120 znaków
   EN: Head... turning into... metal... brain... flattened... Ends, Begins. ENDS, BEGINS!
   PL: Głowa… w metal… mózg… wygładza się… Koniec, początek. Koniec, początek!

## E.G.O [20506] Electric Screaming (전기울음) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20506`

346. [Karta E.G.O — nazwa] 전기울음
   źródło: Egos.json :: dataList[id=20506].name
   limit: do 40 znaków
   EN: Electric Screaming
   PL: Elektryczny Wrzask
347. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20506].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 전기울음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].name ; dataList[id=2050611].levelList[level=3].name ; dataList[id=2050611].levelList[level=4].name
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈꾸는 전기양
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].abName ; dataList[id=2050611].levelList[level=3].abName ; dataList[id=2050611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Dreaming Electric Sheep
   PL: Śniąca Elektryczna Owca
350. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 자신의 [Charge] 횟수 8 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 3)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [BeforeAttack] Gain +8 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max 3)
   PL: [BeforeAttack] Licznik [Charge] na sobie +8\n[EndSkill] 1 sojusznik z najniższym licznikiem [Charge] (bez tej jednostki): licznik [Charge] +8\n- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 3)
351. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050611].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
352. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 [Charge] 횟수 8 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 4)\n- 최대 질투 공명 수가 4 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=3].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [EndSkill], [VioletDamageUp]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: [BeforeAttack] Gain +8 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max 4)\n- At 4+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies
   PL: [BeforeAttack] Licznik [Charge] na sobie +8\n[EndSkill] 1 sojusznik z najniższym licznikiem [Charge] (bez tej jednostki): licznik [Charge] +8\n- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 4)\n- Przy najwyższym rezonansie Zazdrości 4+ ta jednostka i te cele otrzymują: [VioletDamageUp] 1
353. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신의 [Charge] 횟수 12 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">5</style>)\n- 최대 질투 공명 수가 4 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여\n<style="highlight">- 최대 질투 공명 수가 6 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=4].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Charge], [EndSkill], [VioletDamageUp]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]; [VioletDamageUp] = 질투 피해량 증가 / Envy DMG Up
   EN: [BeforeAttack] Gain +12 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max <style="highlight">5</style>)\n- At 4+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies\n<style="highlight">- At 6+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies</style>
   PL: [BeforeAttack] Licznik [Charge] na sobie +12\n[EndSkill] 1 sojusznik z najniższym licznikiem [Charge] (bez tej jednostki): licznik [Charge] +8\n- Liczba celów rośnie o (najwyższy rezonans Zazdrości - 2) (maks. <style="highlight">5</style>)\n- Przy najwyższym rezonansie Zazdrości 4+ ta jednostka i te cele otrzymują: [VioletDamageUp] 1\n<style="highlight">- Przy najwyższym rezonansie Zazdrości 6+ ta jednostka i te cele otrzymują: [VioletDamageUp] 1</style>
354. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 전기울음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].name ; dataList[id=2050621].levelList[level=3].name ; dataList[id=2050621].levelList[level=4].name
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 꿈꾸는 전기양
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].abName ; dataList[id=2050621].levelList[level=3].abName ; dataList[id=2050621].levelList[level=4].abName
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +2% (최대 40%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max 2)\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +2% damage for every [Charge] Count consumed (max 40%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans Zazdrości - 2) (maks. 2)\n[BeforeAttack] Jeśli licznik [Charge] na sobie wynosi co najmniej 10, zużywa do 20 pkt licznika [Charge]; za każdy zużyty punkt [Charge] obrażenia +2% (maks. 40%)
357. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Paralysis] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050621].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 1 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: [Paralysis] 1
358. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050621].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 351 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 <style="highlight">3</style>)\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">2.5</style>% (최대 <style="highlight">50</style>%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=3].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max <style="highlight">3</style>)\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +<style="highlight">2.5</style>% damage for every [Charge] Count consumed (max <style="highlight">50</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku + (najwyższy rezonans Zazdrości - 2) (maks. <style="highlight">3</style>)\n[BeforeAttack] Przy liczniku [Charge] 10+ zużywa do 20 [Charge] (licznik); za każdy zużyty pkt [Charge] obrażenia +<style="highlight">2,5</style>% (maks. <style="highlight">50</style>%)
360. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)\n<style="highlight">[BeforeAttack] 자신의 충전 횟수가 10 이상이면, 적중시 효과로 부여하는 효과가 2회 부여됨</style>\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">60</style>%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max 3)\n<style="highlight">[BeforeAttack] At 10+ [Charge] Count, apply the effects applied from 'On Hit' twice</style>\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +<style="highlight">3</style>% damage for every [Charge] Count consumed (max <style="highlight">60</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Waga ataku + (najwyższy rezonans Zazdrości - 2) (maks. 3)\n<style="highlight">[BeforeAttack] Przy liczniku Ładunku 10+ efekty z trafień nakładają się 2 razy</style>\n[BeforeAttack] Przy liczniku [Charge] 10+ zużywa do 20 [Charge] (licznik); za każdy zużyty punkt [Charge] obrażenia +<style="highlight">3</style>% (maks. <style="highlight">60</style>%)
361. [Pasywka E.G.O — nazwa] 과부하 케이블
   źródło: Passive_Ego.json :: dataList[id=2050611].name
   limit: do 40 znaków
   EN: Overloading Cables
   PL: Przeciążone kable
362. [Pasywka E.G.O — opis] 전투 시작 시 공명이 4 이상 발동하였다면, [AttackUp] 2, [DefenseUp] 2 얻음.\n해당 공명이 질투 공명이었다면, 자신의 조작 패널 양 옆 아군에게도 부여
   źródło: Passive_Ego.json :: dataList[id=2050611].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Combat Start: At 4+ Reson., gain 2 [AttackUp] and 2 [DefenseUp].\nIf the Reson. was an Envy Reson., apply the above effects to the 2 units adjacent to this unit on the Dashboard as well
   PL: Jeśli na początku walki aktywował się rezonans 4 lub wyższy, zyskuje: [AttackUp] 2, [DefenseUp] 2.\nJeśli był to rezonans Zazdrości, efekt otrzymują też sojusznicy sąsiadujący na panelu sterowania
363. [Głos E.G.O [battle_awaken_20506_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20506_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Głos E.G.O [battle_awaken_20506_1] (E.G.O Activation)] 이제 가진 것은 이 전기밖에 없는데… 큭, 이것까지…!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20506_1].dlg
   limit: do 120 znaków
   EN: This electricity is all I have left... I can't...!
   PL: Została mi już tylko ta elektryczność… Kh, nawet ona…!
365. [Głos E.G.O [battle_erosion_20506_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20506_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## E.G.O [20507] Yearning-Mircalla (갈망-미르칼라) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20507`

366. [Karta E.G.O — nazwa] 갈망-미르칼라
   źródło: Egos.json :: dataList[id=20507].name
   limit: do 40 znaków
   EN: Yearning-Mircalla
   PL: Pragnienie-Mircalla
367. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20507].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 갈망 - 미르칼라
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].name ; dataList[id=2050711].levelList[level=3].name ; dataList[id=2050711].levelList[level=4].name
   limit: do 40 znaków
   EN: Yearning - Mircalla
   PL: Pragnienie - Mircalla
369. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 사백송이의 장미
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].abName ; dataList[id=2050711].levelList[level=3].abName ; dataList[id=2050711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Four-hundred Roses
   PL: Czterysta Róż
370. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: [EndSkill] Przez 3 tury na koniec tury Poczytalność -10
371. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2050711].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2050711].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 2 — opis] [WinDuelAttack] [RoseWedge] 횟수 2 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [RoseWedge]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: [WinDuelAttack] Inflict +2 [RoseWedge] Count
   PL: [WinDuelAttack] Nakłada: [RoseWedge] (licznik +2)
375. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 1 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [RoseWedge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: [OnSucceedAttack] Inflict +1 [RoseWedge] Count
   PL: [OnSucceedAttack] Nakłada: [RoseWedge] (licznik +1)
376. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2050711].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2050711].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate [Laceration] on target once (target loses 1 [Laceration] Count)
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu (1 raz) ([Laceration] celu: licznik -1)
378. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">대상의 [Laceration]이 6 이상이면, 코인 위력 +1</style>\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Laceration], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">If target has 6+ [Laceration], Coin Power +1</style>\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: <style="highlight">[Laceration] celu 6+: moc monety +1</style>\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
379. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050711].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 최대 공명이 4 이상이면, 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] At 4+ highest Reson., activate [Laceration] on target once (target loses 1 [Laceration] Count)</style>
   PL: <style="highlight">[OnSucceedAttack] Przy maks. rezonansie 4+ wywołuje [Laceration] celu (1 raz) ([Laceration] celu: licznik -1)</style>
381. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2050711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 최대 공명이 4 이상이면, 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 380 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [WinDuelAttack] [RoseWedge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2050711].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WinDuelAttack], [RoseWedge]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: [WinDuelAttack] Inflict +2 [RoseWedge] Count<style="highlight"></style>
   PL: [WinDuelAttack] Nakłada: [RoseWedge] (licznik +2)<style="highlight"></style>
384. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [RoseWedge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: [OnSucceedAttack] Inflict +1 [RoseWedge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [RoseWedge] (licznik +1)<style="highlight"></style>
385. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] <style="highlight">1 + (최대 공명 수 / 2)회 발동. (최대 3회. 발동된 횟수만큼 [Laceration] 횟수 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate the target's [Laceration] <style="highlight">(1 + (highest Reson./2)) times. (3 times max; target loses [Laceration] Count equal to the number of times it was activated)
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu <style="highlight">1 + (najwyższy rezonans / 2) razy (maks. 3 razy; [Laceration] celu: licznik -1 za każde wywołanie)</style>
386. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상의 [Laceration] <style="highlight">6 당 코인 위력 +1 (최대 2)</style>\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Laceration], [EndSkill]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">Coin Power +1 for every 6 [Laceration] on target (max 2)</style>\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: Moc monety +1 za każde <style="highlight">6 [Laceration] celu (maks. 2)</style>\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10
387. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 최대 공명이 4 이상이면, 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] At 4+ highest Reson., activate [Laceration] on target once (target loses 1 [Laceration] Count)<style="highlight"></style>
   PL: [OnSucceedAttack] Przy maks. rezonansie 4+ wywołuje [Laceration] celu (1 raz) ([Laceration] celu: licznik -1)<style="highlight"></style>
388. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 최대 공명이 4 이상이면, 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [RoseWedge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [RoseWedge] Count
   PL: [OnSucceedAttack] Nakłada: [RoseWedge] (licznik +<style="highlight">2</style>)
390. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] 1 + (최대 공명 수 / 2)회 발동. (최대 3회. 발동된 횟수만큼 [Laceration] 횟수 감소)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate the target's [Laceration] (1 + (highest Reson./2)) times. (3 times max; target loses [Laceration] Count equal to the number of times it was activated)<style="highlight"></style>
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy; [Laceration] celu: licznik -1 za każde wywołanie)<style="highlight"></style>
391. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">[EnemyKill] 적의 남은 체력을 초과하여 피해를 준 경우, 초과한 피해량을 고정 피해로 적 전체에 나눠서 가함. (최소 1)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050711].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: <style="highlight">[EnemyKill] When dealing excess damage past the enemy's remaining HP, deal the excess damage as fixed damage between all enemies. (min 1)</style>
   PL: <style="highlight">[EnemyKill] Obrażenia przekraczające pozostałe HP wroga rozkładają się na wszystkich wrogów jako stałe obrażenia (min. 1)</style>
392. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 갈망 - 미르칼라
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].name ; dataList[id=2050721].levelList[level=3].name ; dataList[id=2050721].levelList[level=4].name
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 사백송이의 장미
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].abName ; dataList[id=2050721].levelList[level=3].abName ; dataList[id=2050721].levelList[level=4].abName
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 자신의 최대 체력의 10% 만큼 소모하여, 모든 적과 아군이 (자신이 소모한 체력 / 2)만큼 피해를 받음\n- 자신의 현재 체력이 최대 체력의 50% 미만이면, 대신 모든 아군에게 [Laceration]을 5 부여하고 1회 발동시킴 ([Laceration] 횟수 1 감소). 아군이 입은 [Laceration] 피해만큼 자신의 체력을 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [Laceration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Consume up to 10% of this unit's max HP and deal (HP consumed / 2) damage to all enemies and allies\n- At less than 50% of this unit's max HP, inflict and activate 5 [Laceration] on all allies once instead (lose 1 [Laceration] Count). Heal HP equal to the amount of [Laceration] damage dealt to allies
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)\n- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Laceration] 5 i wywołuje ten efekt 1 raz ([Laceration] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Laceration] otrzymanym przez sojuszników
395. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] 2 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration] on self and the target
   PL: [OnSucceedAttack] Nakłada na siebie i cel: [Laceration] 2
396. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] 2 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 395 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2050721].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2050721].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] [WinDuelAttack] [RoseWedge] 횟수 2 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 374 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 1 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 4 — opis] - 대상에게 [RoseWedge]가 없었으면, [RoseWedge] 위력이 추가로 4 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RoseWedge]
   znaczenie tagów: [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: - If target did not have [RoseWedge], inflict 4 additional [RoseWedge] Potency
   PL: - Jeśli cel nie miał efektu [RoseWedge]: [RoseWedge] (moc dodatkowo +4)
401. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2050721].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2050721].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 377 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신과 대상의 [Laceration] 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 최대 체력의 10% 만큼 소모하여, 모든 적과 아군이 (자신이 소모한 체력 / 2) 만큼 피해를 받음\n- 자신의 현재 체력이 최대 체력의 50% 미만이면, 대신 모든 아군에게 [Laceration]을 5 부여하고 1회 발동시킴 ([Laceration] 횟수 1 감소). 아군이 입은 [Laceration] 피해만큼 자신의 체력을 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Laceration], [WhenUse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">At 6+ ([Laceration] on self + [Laceration] on target), Coin Power +1</style>\n[WhenUse] Consume up to 10% of this unit's max HP and deal (HP consumed / 2) damage to all enemies and allies\n- At less than 50% of this unit's max HP, inflict and activate 5 [Laceration] on all allies once instead (lose 1 [Laceration] Count). Heal HP equal to the amount of [Laceration] damage dealt to allies
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Jeśli suma efektów [Laceration] na sobie i celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)\n- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Laceration] 5 i wywołuje ten efekt 1 raz ([Laceration] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Laceration] otrzymanym przez sojuszników
404. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Laceration] on self and the target
   PL: [OnSucceedAttack] Nakłada na siebie i cel: [Laceration] <style="highlight">3</style>
405. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 404 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [WinDuelAttack] [RoseWedge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2050721].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] - 대상에게 [RoseWedge]가 없었으면, [RoseWedge] 위력이 추가로 4 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2050721].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [RoseWedge]
   znaczenie tagów: [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: - If target did not have [RoseWedge], inflict 4 additional [RoseWedge] Potency<style="highlight"></style>
   PL: - Jeśli cel nie miał efektu [RoseWedge]: [RoseWedge] (moc dodatkowo +4)<style="highlight"></style>
409. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] <style="highlight">1 + (최대 공명 수 /2)회 발동. (최대 3회, 발동된 횟수만큼 [Laceration] 횟수 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate the target's [Laceration] <style="highlight">(1 + (highest Reson./2)) times. (3 times max; target loses [Laceration] Count equal to the number of times it was activated)</style>
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu <style="highlight">1 + (najwyższy rezonans / 2) razy (maks. 3 razy, [Laceration] celu: licznik -1 za każde wywołanie)</style>
410. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n자신과 대상의 [Laceration] 합 6 당 코인 위력 +1 <style="highlight">(최대 3)</style>\n[WhenUse] 자신의 최대 체력의 10% 만큼 소모하여, 모든 적과 아군이 (자신이 소모한 체력 / 2) 만큼 피해를 받음\n- 자신의 현재 체력이 최대 체력의 50% 미만이면, 대신 모든 아군에게 [Laceration]을 5 부여하고 1회 발동시킴 ([Laceration] 횟수 1 감소). 아군이 입은 [Laceration] 피해만큼 자신의 체력을 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Laceration], [WhenUse]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]
   EN: [CantIdentify]\nTargets randomly\nCoin Power +1 for every 6 ([Laceration] on self + [Laceration] on target) <style="highlight">(max 3)</style>\n[WhenUse] Consume up to 10% of this unit's max HP and deal (HP consumed / 2) damage to all enemies and allies\n- At less than 50% of this unit's max HP, inflict and activate 5 [Laceration] on all allies instead (lose 1 [Laceration] Count). Heal HP equal to the amount of [Laceration] damage dealt to allies
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc monety +1 za każde 6 pkt sumy efektów [Laceration] na sobie i celu <style="highlight">(maks. 3)</style>\n[WhenUse] Zużywa 10% maks. HP; wszyscy wrogowie i sojusznicy otrzymują obrażenia równe (zużyte HP / 2)\n- Jeśli obecne HP na sobie wynosi mniej niż 50% maks. HP, zamiast tego nakłada na wszystkich sojuszników: [Laceration] 5 i wywołuje ten efekt 1 raz ([Laceration] celu: licznik -1). Odzyskuje HP równe obrażeniom od efektu [Laceration] otrzymanym przez sojuszników
411. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration] on self and the target<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na siebie i cel: [Laceration] 3<style="highlight"></style>
412. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신과 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Activate [Laceration] on self and the target once (both lose 1 [Laceration] Count)</style>
   PL: <style="highlight">[OnSucceedAttack] Wywołuje efekt [Laceration] na sobie i celu (1 raz) ([Laceration]: licznik -1)</style>
413. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신과 대상에게 [Laceration] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신과 대상의 [Laceration] 1회 발동 ([Laceration] 횟수 1 감소)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [RoseWedge] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 4, efekt 2 — opis] [WinDuelAttack] 대상의 [Laceration] 1 + (최대 공명 수 /2)회 발동. (최대 3회, 발동된 횟수만큼 [Laceration] 횟수 감소)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WinDuelAttack], [Laceration]
   znaczenie tagów: [WinDuelAttack] = [합 승리 후 적중시] / [Hit after Clash Win]; [Laceration] = 출혈 / Bleed
   EN: [WinDuelAttack] Activate the target's [Laceration] (1 + (highest Reson./2)) times. (3 times max; target loses [Laceration] Count equal to the number of times it was activated)<style="highlight"></style>
   PL: [WinDuelAttack] Wywołuje efekt [Laceration] celu 1 + (najwyższy rezonans / 2) razy (maks. 3 razy, [Laceration] celu: licznik -1 za każde wywołanie)<style="highlight"></style>
417. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">[EnemyKill] 적의 남은 체력을 초과하여 피해를 준 경우, 초과한 피해량을 고정 피해로 적 전체에 나눠서 가함. (최소 1)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050721].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Pasywka E.G.O — nazwa] 잔혹한 만찬
   źródło: Passive_Ego.json :: dataList[id=2050711].name
   limit: do 40 znaków
   EN: Bloodthirsty Banquet
   PL: Okrutna uczta
419. [Pasywka E.G.O — opis] 자신이 [Laceration] 피해를 가하거나 받을 때, [Laceration] 피해만큼 자신의 체력을 회복 (턴 당 최대 10)\n- [Laceration]을 부여하는 스킬, 코인 효과 발동 시, 대상에게 [RoseWedge]가 있으면 대상에게 [Laceration] 1 부여. (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2050711].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [RoseWedge]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [RoseWedge] = 장미 쐐기 / Rose Wedge
   EN: When this unit deals or takes [Laceration] damage, heal HP equal to the [Laceration] damage (max 10 per turn)\n- When activating a Skill/Coin effect that inflicts [Laceration], if the target has [RoseWedge], inflict 1 [Laceration] against the target. (2 times per turn)
   PL: Po zadaniu lub otrzymaniu obrażeń od efektu [Laceration] odzyskuje HP równe obrażeniom od efektu [Laceration] (maks. 10 na turę)\n- Gdy aktywuje się umiejętność lub efekt monety nakładający [Laceration], a cel ma efekt [RoseWedge], nakłada na cel: [Laceration] 1. (2 razy na turę)
420. [Głos E.G.O [battle_awaken_20507_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20507_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Głos E.G.O [battle_awaken_20507_1] (E.G.O Activation)] 피로부터 피어올라라. 아름다운 꽃이여. 나는 기꺼이 그대를 취하리라!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20507_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Blossom from the blood, O beautiful flower.\nI shall gladly claim you as mine!
   PL: Wykwitnij z krwi, piękny kwiecie.\nChętnie cię posiądę!
422. [Głos E.G.O [battle_erosion_20507_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20507_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Głos E.G.O [battle_erosion_20507_1] (E.G.O Corrosion)] 턱없이 부족해! 이걸로는 타는 목마름을… 둑을… 터트려! 뿌리를 꽂아넣어!!!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20507_1].dlg
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: More, more! This can't quench this scorching thirst...\nBurst the dams...! Penetrate them with the roots!!!
   PL: Za mało! To nie ugasi palącego pragnienia… Tamy… przerwać!\nWbić korzenie!!!

## E.G.O [20508] Crushbound Past (분쇄될 과거) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20508`

424. [Karta E.G.O — nazwa] 분쇄될 과거
   źródło: Egos.json :: dataList[id=20508].name
   limit: do 40 znaków
   EN: Crushbound Past
   PL: Przeszłość na Przemiał
425. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20508].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 분쇄될 과거
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].name ; dataList[id=2050811].levelList[level=3].name ; dataList[id=2050811].levelList[level=4].name
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 증기 운반 기계
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].abName ; dataList[id=2050811].levelList[level=3].abName ; dataList[id=2050811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Steam Transport Machine
   PL: Parowa Maszyna Transportowa
428. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소\n[EndSkill] 홀수 턴에 (나태 공명 수)가 홀수거나, 짝수 턴에 (나태 공명 수)가 짝수면 정신력 10 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] For 3 turns, lose 10 SP at Turn End\n[EndSkill] When activating odd-numbered (Sloth Reson.) in odd-numbered turns, or when activating even-numbered (Sloth Reson.) in even-numbered turns, heal 10 SP
   PL: [EndSkill] Przez 3 tury na koniec tury Poczytalność -10\n[EndSkill] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności
429. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
430. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] (나태 공명 수 / 2) 만큼 [Vibration] 횟수 증가 (최대 3)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +(Sloth Reson. / 2) [Vibration] Count (max 3)
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +(rezonans Lenistwa / 2)) (maks. 3)
431. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 메인 타겟이면, 대상의 현재 [Vibration]으로 [FusionVibration]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration], [FusionVibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [OnSucceedAttack] If it's the main target, trigger [FusionVibration] into the target's current [Vibration] type
   PL: [OnSucceedAttack] Wobec głównego celu wywołuje: [FusionVibration] (z jego obecnym efektem [Vibration])
432. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
433. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnStartCoin] 메인 타겟의 [Vibration] 1당, 이 코인의 피해량 +1% (최대 50%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Vibration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Vibration] = 진동 / Tremor
   EN: [OnStartCoin] This Coin deals +1% damage for every [Vibration] on the main target (max 50%)
   PL: [OnStartCoin] Obrażenia tej monety +1% za każdy punkt efektu [Vibration] głównego celu (maks. 50%)
434. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnStartCoin] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수) 1당, 이 코인의 피해량 +1% (최대 100%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Vibration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Vibration] = 진동 / Tremor
   EN: [OnStartCoin] This Coin deals +1% damage for every ([Vibration] + [Vibration] Count) on the main target (max 100%)
   PL: [OnStartCoin] Obrażenia tej monety +1% za każdy punkt (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu (maks. 100%)
435. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
436. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 100% 이상이면, [VibrationExplosion] 2회. [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this Coin's effects raised the damage dealt by +100% or more, trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
437. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[BeforeAttack] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수)가 30 이상이면, 가중치 +1</style>\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소\n[EndSkill] 홀수 턴에 (나태 공명 수)가 홀수거나, 짝수 턴에 (나태 공명 수)가 짝수면 정신력 10 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [EndSkill]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: <style="highlight">[BeforeAttack] If the main target has 30+ ([Vibration] + [Vibration] Count), gain +1 Atk Weight</style>\n[EndSkill] For 3 turns, lose 10 SP at Turn End\n[EndSkill] When activating odd-numbered (Sloth Reson.) in odd-numbered turns, or when activating even-numbered (Sloth Reson.) in even-numbered turns, heal 10 SP
   PL: <style="highlight">[BeforeAttack] Jeśli (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu wynosi co najmniej 30: waga ataku +1</style>\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10\n[EndSkill] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności
438. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)<style="highlight"></style>
439. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] (나태 공명 수 / 2) 만큼 [Vibration] 횟수 증가 (최대 3)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +(Sloth Reson. / 2) [Vibration] Count (max 3)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +(rezonans Lenistwa / 2)) (maks. 3)<style="highlight"></style>
440. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 메인 타겟이면, 대상의 현재 [Vibration]으로 [FusionVibration]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2050811].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration], [FusionVibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: [OnSucceedAttack] If it's the main target, trigger [FusionVibration] into the target's current [Vibration] type<style="highlight"></style>
   PL: [OnSucceedAttack] Wobec głównego celu wywołuje: [FusionVibration] (z jego obecnym efektem [Vibration])<style="highlight"></style>
441. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 4 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2050811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4<style="highlight"></style>
442. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnStartCoin] 메인 타겟의 [Vibration] 1당, 이 코인의 피해량 +1% (최대 50%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2050811].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Vibration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Vibration] = 진동 / Tremor
   EN: [OnStartCoin] This Coin deals +1% damage for every [Vibration] on the main target (max 50%)<style="highlight"></style>
   PL: [OnStartCoin] Obrażenia tej monety +1% za każdy pkt [Vibration] głównego celu (maks. 50%)<style="highlight"></style>
443. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnStartCoin] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수) 1당, 이 코인의 피해량 +1% (최대 100%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2050811].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Vibration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Vibration] = 진동 / Tremor
   EN: [OnStartCoin] This Coin deals +1% damage for every ([Vibration] + [Vibration] Count) on the main target (max 100%)<style="highlight"></style>
   PL: [OnStartCoin] Obrażenia tej monety +1% za każdy pkt (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu (maks. 100%)<style="highlight"></style>
444. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=2050811].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
445. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 100% 이상이면, [VibrationExplosion] 2회. [Vibration] 횟수 2 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If this Coin's effects raised the damage dealt by +100% or more, trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 100%, wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2<style="highlight"></style>
446. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수)가 30 이상이면, 가중치 +1\n<style="highlight">- 100 이상이면, 대신 가중치 +3</style>\n<style="highlight">[BeforeAttack] 최대 공명 수 2 당, 공격하는 모든 대상에게 진동 1 부여 (최대 3)</style>\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소\n<style="highlight">[EndSkill] 자신의 최대 체력의 ([AccumulatedPastSinner] x 2)% 만큼 체력 회복</style>\n[EndSkill] 홀수 턴에 (나태 공명 수)가 홀수거나, 짝수 턴에 (나태 공명 수)가 짝수면 정신력 10 회복
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeAttack], [Vibration], [EndSkill], [AccumulatedPastSinner]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [AccumulatedPastSinner] = 축적된 과거 / Accumulated Past
   EN: [BeforeAttack] If the main target has 30+ ([Vibration] + [Vibration] Count), gain +1 Atk Weight\n<style="highlight">- At 100+, gain +3 Atk Weight instead</style>\n<style="highlight">[BeforeAttack] For every 2 highest Reson., inflict 1 [Vibration] against all targets this unit attacks (max 3)</style>\n[EndSkill] For 3 turns, lose 10 SP at Turn End\n<style="highlight">[EndSkill] Heal ([AccumulatedPastSinner] x 2)% HP</style>\n[EndSkill] When activating odd-numbered (Sloth Reson.) in odd-numbered turns, or when activating even-numbered (Sloth Reson.) in even-numbered turns, heal 10 SP
   PL: [BeforeAttack] Jeśli (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu wynosi co najmniej 30: waga ataku +1\n<style="highlight">- Przy co najmniej 100: zamiast tego waga ataku +3</style>\n<style="highlight">[BeforeAttack] Za każde 2 pkt najwyższego rezonansu nakłada na wszystkie atakowane cele Drżenie 1 (maks. 3)</style>\n[EndSkill] Przez 3 tury na koniec tury Poczytalność -10\n<style="highlight">[EndSkill] Odzyskuje HP równe ([AccumulatedPastSinner] x 2)% maks. HP</style>\n[EndSkill] Jeśli w nieparzystej turze (rezonans Lenistwa) jest nieparzysty lub w parzystej parzysty, odzyskuje 10 pkt Poczytalności
447. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 50% 이상이면, [VibrationExplosion] 1회.</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: <style="highlight">[OnSucceedAttack] If this Coin's effects raised the damage dealt by +50% or more, trigger [VibrationExplosion] once.</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli efekty tej monety zwiększyły obrażenia o co najmniej 50%, wywołuje: [VibrationExplosion] (1 raz).</style>
448. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 100% 이상이면, [VibrationExplosion] 2회. [Vibration] 횟수 2 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050811].levelList[level=4].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 분쇄될 과거
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].name ; dataList[id=2050821].levelList[level=3].name ; dataList[id=2050821].levelList[level=4].name
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 증기 운반 기계
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].abName ; dataList[id=2050821].levelList[level=3].abName ; dataList[id=2050821].levelList[level=4].abName
   (powtórzenie elementu 427 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
451. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n최대 공명 수 당, 피해량 +10% (최대 100%)\n- 최대 공명이 나태 공명이었으면, 대신 피해량 +20% (최대 100%)\n[BeforeAttack] 홀수 턴에 (나태 공명 수)가 짝수거나, 짝수 턴에 (나태 공명 수)가 홀수면 피해량 +12%
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets randomly\nDeal +10% damage for every highest Reson. (max 100%)\n- If the highest Reson. was a Sloth Reson., deal +20% damage for every highest Reson. instead (max 100%)\n[BeforeAttack] When activating even-numbered (Sloth Reson.) in odd-numbered turns, or when activating odd-numbered (Sloth Reson.) in even-numbered turns, deal +12% damage
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)\n- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)\n[BeforeAttack] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%
452. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnStartCoin] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수) 1당, 이 코인의 피해량 +1% (최대 100%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
453. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5, [Vibration] 횟수 2 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5, [Vibration] (licznik +2)
454. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] (나태 공명 수) 만큼 [Vibration] 횟수 증가 (최대 6)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +(Sloth Reson.) [Vibration] Count (max 6)
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +(rezonans Lenistwa)) (maks. 6)
455. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 메인 타겟이면, 대상의 현재 [Vibration]으로 [FusionVibration]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 431 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
457. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 100% 이상이면, [VibrationExplosion] 2회. [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=1].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 436 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n최대 공명 수 당, 피해량 +10% (최대 100%)\n- 최대 공명이 나태 공명이었으면, 대신 피해량 +20% (최대 100%)\n<style="highlight">[BeforeAttack] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수)가 30 이상이면, 가중치 +2</style>\n[BeforeAttack] 홀수 턴에 (나태 공명 수)가 짝수거나, 짝수 턴에 (나태 공명 수)가 홀수면 피해량 +12%
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor
   EN: [CantIdentify]\nTargets randomly\nDeal +10% damage for every highest Reson. (max 100%)\n- If the highest Reson. was a Sloth Reson., deal +20% damage for every highest Reson. instead (max 100%)\n<style="highlight">[BeforeAttack] If the main target has 30+ ([Vibration] + [Vibration] Count), gain +2 Atk Weight</style>\n[BeforeAttack] When activating even-numbered (Sloth Reson.) in odd-numbered turns, or when activating odd-numbered (Sloth Reson.) in even-numbered turns, deal +12% damage
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)\n- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)\n<style="highlight">[BeforeAttack] Jeśli (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu wynosi co najmniej 30: waga ataku +2</style>\n[BeforeAttack] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%
459. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnStartCoin] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수) 1당, 이 코인의 피해량 +1% (최대 100%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 443 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5, [Vibration] 횟수 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration] and +2 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5, [Vibration] (licznik +2)<style="highlight"></style>
461. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] (나태 공명 수) 만큼 [Vibration] 횟수 증가 (최대 6)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +(Sloth Reson.) [Vibration] Count (max 6)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +(rezonans Lenistwa)) (maks. 6)<style="highlight"></style>
462. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 메인 타겟이면, 대상의 현재 [Vibration]으로 [FusionVibration]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. [Vibration] 횟수 2 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2<style="highlight"></style>
464. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 6 — opis] [OnSucceedAttack] 이 코인의 효과로 인한 피해량 증가량이 100% 이상이면, [VibrationExplosion] 2회. [Vibration] 횟수 2 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=3].coinlist[#0].coindescs[#5].desc ; dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n최대 공명 수 당, 피해량 +10% (최대 100%)\n- 최대 공명이 나태 공명이었으면, 대신 피해량 +20% (최대 100%)\n[BeforeAttack] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수)가 30 이상이면, 가중치 +2\n[BeforeAttack] 홀수 턴에 (나태 공명 수)가 짝수거나, 짝수 턴에 (나태 공명 수)가 홀수면 피해량 +12%\n<style="highlight">[EndSkill] 자신의 최대 체력의 ([AccumulatedPastSinner] x 3)% 만큼 체력 회복</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Vibration], [EndSkill], [AccumulatedPastSinner]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [AccumulatedPastSinner] = 축적된 과거 / Accumulated Past
   EN: [CantIdentify]\nTargets randomly\nDeal +10% damage for every highest Reson. (max 100%)\n- If the highest Reson. was a Sloth Reson., deal +20% damage for every highest Reson. instead (max 100%)\n[BeforeAttack] If the main target has 30+ ([Vibration] + [Vibration] Count), gain +2 Atk Weight\n[BeforeAttack] When activating even-numbered (Sloth Reson.) in odd-numbered turns, or when activating odd-numbered (Sloth Reson.) in even-numbered turns, deal +12% damage\n<style="highlight">[EndSkill] Heal ([AccumulatedPastSinner] x 3)% HP</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia +10% za każdy punkt najwyższego rezonansu (maks. 100%)\n- Jeśli to rezonans Lenistwa: zamiast tego obrażenia +20% (maks. 100%)\n[BeforeAttack] Jeśli (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu wynosi co najmniej 30: waga ataku +2\n[BeforeAttack] Jeśli w nieparzystej turze (rezonans Lenistwa) jest parzysty lub w parzystej nieparzysty: obrażenia +12%\n<style="highlight">[EndSkill] Odzyskuje HP równe ([AccumulatedPastSinner] x 3)% maks. HP</style>
466. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnStartCoin] 메인 타겟의 ([Vibration] 위력 + [Vibration] 횟수) 1당, 이 코인의 피해량 <style="highlight">+2%</style> (최대 100%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Vibration]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Vibration] = 진동 / Tremor
   EN: [OnStartCoin] This Coin deals <style="highlight">+2%</style> damage for every ([Vibration] on the main target + [Vibration] Count on the main target) (max 100%)
   PL: [OnStartCoin] Obrażenia tej monety <style="highlight">+2%</style> za każdy punkt (moc efektu [Vibration] + licznik efektu [Vibration]) głównego celu (maks. 100%)
467. [Pasywka E.G.O — nazwa] 메트로놈
   źródło: Passive_Ego.json :: dataList[id=2050811].name
   limit: do 40 znaków
   EN: Metronome
   PL: Metronom
468. [Pasywka E.G.O — opis] 턴 시작시, 홀수 턴이면 [AttackDmgUp] 1, 짝수 턴이면 [Protection] 1 얻음\n- 메트로놈 E.G.O 기프트와 중첩하여 발동되지 않음. (해당 기프트가 강화 상태인 경우, 이 효과의 값을 차감한 뒤 얻음)\n- 다른 아군에게 부여하는 효과는 영향을 주지 않음\n\nEGO스킬 사용 시, 다음 턴에 [AccumulatedPastSinner] 1 얻음 (전투 당 1회)\n- 이후 턴 종료시마다, [AccumulatedPastSinner] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=2050811].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [AttackDmgUp], [Protection], [AccumulatedPastSinner]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [AccumulatedPastSinner] = 축적된 과거 / Accumulated Past
   EN: Turn Start: in odd-numbered turns, gain 1 [AttackDmgUp]; in even-numbered turns, gain 1 [Protection]\n- Does not stack with the Metronome E.G.O Gift. (If the said E.G.O Gift is at an enhanced state, its effect subtracts the values gained from this effect)\n- Does not affect the instances of its effect applied to other allies\n\nWhen using E.G.O Skill, gain 1 [AccumulatedPastSinner] next turn (once per Encounter)\n- Gain 1 [AccumulatedPastSinner] at every subsequent Turn End
   PL: Na początku tury zyskuje: w nieparzystej turze [AttackDmgUp] 1, w parzystej [Protection] 1\n- Nie kumuluje się z E.G.O Giftem Metronom. (Jeśli ten Dar jest ulepszony, najpierw odejmuje się wartość tego efektu)\n- Nie wpływa na efekty nadawane innym sojusznikom\n\nPo użyciu umiejętności E.G.O zyskuje na następną turę: [AccumulatedPastSinner] 1 (1 raz na walkę)\n- Potem na koniec każdej tury zyskuje: [AccumulatedPastSinner] 1
469. [Głos E.G.O [battle_awaken_20508_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20508_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Głos E.G.O [battle_awaken_20508_1] (E.G.O Activation)] 증기 압축 피스톤 압력 제한 해제, 관측 완료된 시간 벡터 계산 완료…\n축적된 과거 변형, 모먼트값 유지… 발사.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20508_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Steam compression piston pressure cap removed.\nObserved temporal vector calculation complete...\nTransform Accumulated Past; maintain moment value... Launch.
   PL: Zniesiono limit ciśnienia tłoka sprężania pary, obliczanie zaobserwowanego wektora czasu zakończone…\nPrzekształcenie zgromadzonej przeszłości, wartość momentu utrzymana… Strzał.
471. [Głos E.G.O [battle_erosion_20508_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20508_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Głos E.G.O [battle_erosion_20508_1] (E.G.O Corrosion)] 압축, 압축. 증기 역류 무시… 무시 불가. 과거 침식, 기억 침식.\n사용자에게 시간 역류, 크윽… 이해… 불가…
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20508_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Compress. Compress. Ignore steam reflux... cannot ignore.\nPast corroded. Memory corroded.\nUser affected by temporal reflux, nngh... \nComprehension... failure...
   PL: Sprężanie, sprężanie. Zignorować wsteczny przepływ pary… niemożliwe. Korozja przeszłości, korozja pamięci.\nWsteczny przepływ czasu u użytkownika, kgh… Zrozumienie… niemożliwe…

## E.G.O [20509] Shadow-vested Bladesinger [着影揮刀] (착영휘도[着影揮刀]) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20509`

473. [Karta E.G.O — nazwa] 착영휘도[着影揮刀]
   źródło: Egos.json :: dataList[id=20509].name
   limit: do 50 znaków
   EN: Shadow-vested Bladesinger [着影揮刀]
   PL: Ostrze Spowite Cieniem
474. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20509].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 착영휘도[着影揮刀]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].name ; dataList[id=2050911].levelList[level=3].name ; dataList[id=2050911].levelList[level=4].name
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 그슨대
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].abName ; dataList[id=2050911].levelList[level=3].abName ; dataList[id=2050911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Geseundae
   PL: Geseundae
477. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 4, 최대 12%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +60%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +120%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [AlcoholKimPersonal], [BeforeAttack], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max 4, max 12% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +60% damage against the main target\n- Blade Lineage Mentor Meursault deals +120% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: Przy pierwszym użyciu w walce zużycie Poczytalności -15\n- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio 4 i 12%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +60%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +120%\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)\n[BeforeAttack] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Breath] +4\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
478. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050911].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050911].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
479. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2050911].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2050911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">6</style>, 최대 <style="highlight">24</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">160</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=3].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [AlcoholKimPersonal], [BeforeAttack], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">6</style>, max <style="highlight">24</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">80</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">160</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: Przy pierwszym użyciu w walce zużycie Poczytalności -15\n- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio <style="highlight">6</style> i <style="highlight">24</style>%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +<style="highlight">80</style>%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +<style="highlight">160</style>%\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)\n[BeforeAttack] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Breath] +4\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
481. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">8</style>, 최대 <style="highlight">30</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">200</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=4].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [AlcoholKimPersonal], [BeforeAttack], [EndSkill]
   znaczenie tagów: [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">8</style>, max <style="highlight">30</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">100</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">200</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: Przy pierwszym użyciu w walce zużycie Poczytalności -15\n- U Przywódcy Rodu Ostrza Meursaulta potrzebne zasoby E.G.O: Gniew -1, Pycha -1, Zazdrość -1\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +1, obrażenia +6% (maks. odpowiednio <style="highlight">8</style> i <style="highlight">30</style>%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +<style="highlight">100</style>%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +<style="highlight">200</style>%\n[BeforeAttack] Waga ataku rośnie o (najwyższy rezonans / 2) (maks. 2, z zaokrągleniem w dół)\n[BeforeAttack] (3 + najwyższy rezonans) sojuszników pierwszych w kolejności składu: licznik [Breath] +4\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
482. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 착영휘도[着影揮刀]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].name ; dataList[id=2050921].levelList[level=3].name ; dataList[id=2050921].levelList[level=4].name
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
483. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 그슨대
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].abName ; dataList[id=2050921].levelList[level=3].abName ; dataList[id=2050921].levelList[level=4].abName
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 8, 최대 12%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +60%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +120%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Breath], [AlcoholKimPersonal], [BeforeAttack], [SlashDamageUp], [SlashTakeDamageUp], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max 8, max 12% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +60% damage against the main target\n- Blade Lineage Mentor Meursault deals +120% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio 8 i 12%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +60%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +120%\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[BeforeAttack] Wszyscy wrogowie i sojusznicy zyskują: [Breath] (licznik +4), [SlashDamageUp] 1, [SlashTakeDamageUp] 1\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
485. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 마지막 코인의 최종 위력 +2 (코인당 1회)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2050921].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2050921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] The final Coin gains Final Power +2 (once per Coin)
   PL: [CriticalOnSucceedAttack] Moc końcowa ostatniej monety +2 (1 raz na monetę)
487. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2050921].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2050921].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
488. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2050921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2050921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 마지막 코인의 최종 위력 +2 (코인당 1회)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2050921].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2050921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=2050921].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2050921].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2050921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2050921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 마지막 코인의 최종 위력 +2 (코인당 1회)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2050921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2050921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=2050921].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2050921].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2050921].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2050921].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=2050921].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=2050921].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 <style="highlight">12</style>, 최대 <style="highlight">24</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">160</style>%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=3].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [AlcoholKimPersonal], [BeforeAttack], [SlashDamageUp], [SlashTakeDamageUp], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">12</style>, max <style="highlight">24</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">80</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">160</style>% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio <style="highlight">12</style> i <style="highlight">24</style>%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +<style="highlight">80</style>%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +<style="highlight">160</style>%\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[BeforeAttack] Wszyscy wrogowie i sojusznicy zyskują: [Breath] (licznik +4), [SlashDamageUp] 1, [SlashTakeDamageUp] 1\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
497. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [Breath] 4당, 합 위력 +2, 피해량 +6% (각각 최대 <style="highlight">16</style>, 최대 <style="highlight">30</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">200</style>%로 적용\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[BeforeAttack] 모든 적과 아군이 [Breath] 횟수 4, [SlashDamageUp] 1, [SlashTakeDamageUp] 1 얻음\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050921].levelList[level=4].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [AlcoholKimPersonal], [BeforeAttack], [SlashDamageUp], [SlashTakeDamageUp], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n\nClash Power +2 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">16</style>, max <style="highlight">30</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">100</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">200</style>% damage against the main target\n\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -8)\n[BeforeAttack] All enemies and allies gain +4 [Breath] Count, 1 [SlashDamageUp] and 1 [SlashTakeDamageUp]\n\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\nZa każde 4 pkt efektu [Breath] na sobie: siła starcia +2, obrażenia +6% (maks. odpowiednio <style="highlight">16</style> i <style="highlight">30</style>%)\nJeśli w tej walce zyskano [AlcoholKimPersonal]: obrażenia zadawane głównemu celowi +<style="highlight">100</style>%\n- U Przywódcy Rodu Ostrza Meursaulta zamiast tego obrażenia +<style="highlight">200</style>%\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[BeforeAttack] Wszyscy wrogowie i sojusznicy zyskują: [Breath] (licznik +4), [SlashDamageUp] 1, [SlashTakeDamageUp] 1\n[EndSkill] 4 sojusznicze Tożsamości Rodu Ostrza z najniższą Poczytalnością (bez tej jednostki) odzyskują po 10 pkt Poczytalności\n[EndSkill] Zyskuje na następną turę: [AlcoholKimPersonal] 4
498. [Pasywka E.G.O — nazwa] 칼끝에 맺힌 술방울
   źródło: Passive_Ego.json :: dataList[id=2050911].name
   limit: do 50 znaków
   EN: Beads of Liquor at Bladepoint
   PL: Krople trunku na sztychu
499. [Pasywka E.G.O — opis] [AlwaysUseEGOPassive2050911]\n\n기본 스킬의 공격 적중 시 대상에게 [Laceration] 2 부여 (스킬당 1회)\n\n이 인격은 [Laceration], [Breath]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Laceration]과 [Breath]을 부여하는 스킬로 취급됨\n\n[WhenUseEGOPassive]\n\n아군 사망 시 다음 턴에 [AlcoholKimPersonal] 1 얻음\n- 사망한 아군이 검계 소속이면, 대신 [AlcoholKimPersonal] 2 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 있으면, [GhostKimPersonal] 상태가 됨\n- 검계 우두머리 뫼르소면, 추가로 [RootSoupKimPersonal] 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 없으면, 자신의 [GhostKimPersonal], [GrudgePersonal], [RootSoupKimPersonal] 소멸함\n\n[AlcoholKimPersonal]가 있을 때 체력이 0이 되는 피해를 받으면, 자신의 체력을 최대 체력의 ([AlcoholKimPersonal] 수치 x 25)%만큼 회복하고 [AlcoholKimPersonal] 소멸함 (전투당 1회, 인격 패시브 우선 발동)\n- 흐트러짐 상태면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2050911].desc
   limit: do 1400 znaków
   tokeny: zachowaj dokładnie: \n, [AlwaysUseEGOPassive2050911], [Laceration], [Breath], [WhenUseEGOPassive], [AlcoholKimPersonal], [GhostKimPersonal], [RootSoupKimPersonal], [GrudgePersonal]
   znaczenie tagów: [AlwaysUseEGOPassive2050911] = [검계 우두머리 뫼르소 전용 상시 효과] / [Always Active - Blade Lineage Mentor Meursault Exclusive Effect]; [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [WhenUseEGOPassive] = [사용 효과] / [Effect on Use]; [AlcoholKimPersonal] = 추모주 / Drink to the Fallen; [GhostKimPersonal] = 원한 / Resentment; [RootSoupKimPersonal] = 한 서린 검집 / Resentful Scabbard; [GrudgePersonal] = 맺혀가는 응어리 / Growing Resentment
   EN: [AlwaysUseEGOPassive2050911]\n\nOn Hit with a Base Skill, inflict 2 [Laceration] on target (once per Skill)\n\nThis Identity counts as an "Identity that applies [Laceration] and [Breath]"\n- This Identity's Base Skills count as "Skills that apply [Laceration] and [Breath]"\n\n[WhenUseEGOPassive]\n\nWhen an ally is defeated, gain 1 [AlcoholKimPersonal] next turn\n- If the defeated ally is in Blade Lineage, gain 2 [AlcoholKimPersonal] instead\n\nTurn Start: If this unit has [AlcoholKimPersonal], enter [GhostKimPersonal] state\n- Blade Lineage Mentor Meursault gains [RootSoupKimPersonal] as well when the above effect activates\n\nTurn Start: If this unit does not have [AlcoholKimPersonal], the following effects expire - [GhostKimPersonal], [GrudgePersonal], and [RootSoupKimPersonal]\n\nWhen this unit has [AlcoholKimPersonal]: When this unit takes damage that brings its HP down to 0, heal ([AlcoholKimPersonal] Stack x 25)% HP; then, [AlcoholKimPersonal] expires (once per Encounter; this effect activates after Identity Passives with similar effects)\n- When Staggered, recover from Stagger (excluding forced Staggers)
   PL: [AlwaysUseEGOPassive2050911]\n\nPrzy trafieniu bazową umiejętnością nakłada na cel: [Laceration] 2 (1 raz na umiejętność)\n\nTa Tożsamość liczy się jako nakładająca [Laceration], [Breath]\n- Przez to bazowe umiejętności liczą się jako nakładające [Laceration] i [Breath]\n\n[WhenUseEGOPassive]\n\nGdy zginie sojusznik, zyskuje na następną turę: [AlcoholKimPersonal] 1\n- Jeśli należał do Rodu Ostrza, zamiast tego zyskuje: [AlcoholKimPersonal] 2\n\nJeśli na początku tury ma efekt [AlcoholKimPersonal], zyskuje stan: [GhostKimPersonal]\n- Przywódca Rodu Ostrza Meursault zyskuje dodatkowo: [RootSoupKimPersonal]\n\nJeśli na początku tury nie ma efektu [AlcoholKimPersonal], znikają: [GhostKimPersonal], [GrudgePersonal], [RootSoupKimPersonal]\n\nPo otrzymaniu obrażeń zbijających HP do 0, gdy ma efekt [AlcoholKimPersonal], odzyskuje HP równe (wartość [AlcoholKimPersonal] x 25)% maks. HP, a [AlcoholKimPersonal] znika (1 raz na walkę; pasywka Tożsamości ma pierwszeństwo)\n- W stanie przełamania wychodzi z niego (nie dotyczy wymuszonego przełamania)
500. [Pasywka E.G.O — podsumowanie] [AlcoholKimPersonal] 얻음
   źródło: Passive_Ego.json :: dataList[id=2050911].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlcoholKimPersonal]
   znaczenie tagów: [AlcoholKimPersonal] = 추모주 / Drink to the Fallen
   EN: Gain [AlcoholKimPersonal]
   PL: Zyskuje: [AlcoholKimPersonal]
501. [Głos E.G.O [battle_awaken_20509_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Głos E.G.O [battle_awaken_20509_1] (E.G.O Activation)] 망월참항! 숨을 거두리라!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_1].dlg
   limit: do 120 znaków
   EN: Awash in the yearning moonlight, I hew your throat and claim the breath that remains!
   PL: Pod tęsknym księżycem, cięcie w kark! Odbiorę ci ostatni dech!
503. [Głos E.G.O [battle_awaken_20509_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Głos E.G.O [battle_awaken_20509_2] (E.G.O Activation)] 망월참항!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_2].dlg
   limit: do 120 znaków
   EN: Awash in the yearning moonlight, I hew your throat!
   PL: Pod tęsknym księżycem, cięcie w kark!
505. [Głos E.G.O [battle_awaken_20509_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Głos E.G.O [battle_awaken_20509_3] (E.G.O Activation)] 숨을 거두리라!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20509_3].dlg
   limit: do 120 znaków
   EN: I claim the breath that remains!
   PL: Odbiorę ci ostatni dech!
507. [Głos E.G.O [battle_erosion_20509_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20509_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Głos E.G.O [battle_erosion_20509_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20509_2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Głos E.G.O [battle_erosion_20509_2] (E.G.O Corrosion)] 참살!
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20509_2].dlg
   limit: do 120 znaków
   EN: Death!
   PL: Ścięcie!

## E.G.O [20510] Hollow (구멍) — Meursault
- postać: Meursault (뫼르소) · ID E.G.O: `20510`

510. [Karta E.G.O — nazwa] 구멍
   źródło: Egos.json :: dataList[id=20510].name
   limit: do 40 znaków
   EN: Hollow
   PL: Dziura
511. [Karta E.G.O — opis] 뫼르소의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20510].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 구멍
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].name ; dataList[id=2051011].levelList[level=3].name ; dataList[id=2051011].levelList[level=4].name
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 구멍난 사람
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].abName ; dataList[id=2051011].levelList[level=3].abName ; dataList[id=2051011].levelList[level=4].abName
   limit: do 40 znaków
   EN: Hollowed Man
   PL: Przedziurawiony Człowiek
514. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 스킬 시전 중 공격 대상 사망 시, 체력이 가장 낮은 공격 대상을 우선 지정 (집중 전투의 경우, 부위로 판정)\n\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 5)\n자신의 [BulletHole] 1당 합 위력 +2\n\n[BeforeAttack] 자신의 [Breath] 횟수 3, [Charge] 횟수 5 증가\n[BeforeAttack] 정신력을 (5-보유한 [BulletHole]) x 3 만큼 소모하여, [BulletHole]을 최대치로 얻음\n\n[EndSkill] [BlackWingHole] 2 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Charge], [BulletHole], [BeforeAttack], [EndSkill], [BlackWingHole]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BulletHole] = 잿빛 탄환 / Ashen Bullet; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [BlackWingHole] = 검은 날개 / Black Wings
   EN: If the target is defeated before this Skill is finished, prioritize a target that has the lowest HP (for Focused Encounters, the Part)\n\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max 5)\nClash Power +2 for every [BulletHole] on self\n\n[BeforeAttack] Gain +3 [Breath] Count and +5 [Charge] Count\n[BeforeAttack] Consume 3(5 - [BulletHole] on self) SP to gain up to max [BulletHole]\n\n[EndSkill] Gain 2 [BlackWingHole]
   PL: Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)\n\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. 5)\nSiła starcia +2 za każdy punkt efektu [BulletHole] na sobie\n\n[BeforeAttack] Licznik [Breath] +3, licznik [Charge] +5\n[BeforeAttack] Zużywa (5 - posiadany [BulletHole]) x 3 pkt Poczytalności i zyskuje [BulletHole] do maksimum\n\n[EndSkill] Zyskuje: [BlackWingHole] 2
515. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] 이 코인은 메인 타겟에게만 적중함
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits only the main target
   PL: Ta moneta trafia tylko główny cel
517. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 3 — opis] [BulletHole] 1 소모
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletHole]
   znaczenie tagów: [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: Spend 1 [BulletHole]
   PL: Zużywa: [BulletHole] 1
518. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 4 — opis] 크리티컬 피해량 +10%
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   EN: Deal +10% damage on Critical Hit
   PL: Obrażenia krytyczne +10%
519. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 5 — opis] 처음 사용한 코인이면,\n- 피해량 +(자신의 [Charge] 횟수 x 5)% (최대 100%)\n- 크리티컬 피해량 +(자신의 [Breath] 위력 x 횟수)% (최대 100%)\n- 해당 코인에 한해 대상의 관통 속성 내성을 취약으로 변경함
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Breath]
   znaczenie tagów: [Charge] = 충전 / Charge; [Breath] = 호흡 / Poise
   EN: If this is the first Coin:\n- Deal +([Charge] Count x 5)% damage (max 100%)\n- Deal +([Breath] Potency x Count)% damage on Critical Hit (max 100%)\n- For this Coin, change target's Pierce Resist. to Fatal
   PL: Jeśli to pierwsza użyta moneta:\n- Obrażenia +(licznik [Charge] na sobie x 5)% (maks. 100%)\n- Obrażenia krytyczne +(moc x licznik [Breath] na sobie)% (maks. 100%)\n- Ta moneta: odporność celu na Przebicie = Podatność
520. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
521. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 7 — opis] [EndCoin] [BulletHole]이 1 이상이면 이 코인 재사용 (스킬당 4회)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: [EndCoin] At 1+ [BulletHole], Reuse this Coin (4 times per Skill)
   PL: [EndCoin] Jeśli [BulletHole] wynosi co najmniej 1: ponów monetę (4 razy na umiejętność)
522. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
523. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] 크리티컬 피해량 +30%
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +30% damage on Critical Hit
   PL: Obrażenia krytyczne +30%
524. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
525. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 스킬 시전 중 공격 대상 사망 시, 체력이 가장 낮은 공격 대상을 우선 지정 (집중 전투의 경우, 부위로 판정)\n\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 <style="highlight">7</style>)\n자신의 [BulletHole] 1당 합 위력 +2\n\n[BeforeAttack] 자신의 [Breath] 횟수 3, [Charge] 횟수 5 증가\n[BeforeAttack] 정신력을 (5-보유한 [BulletHole]) x 3 만큼 소모하여, [BulletHole]을 최대치로 얻음\n\n[EndSkill] [BlackWingHole] 2 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Charge], [BulletHole], [BeforeAttack], [EndSkill], [BlackWingHole]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BulletHole] = 잿빛 탄환 / Ashen Bullet; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [BlackWingHole] = 검은 날개 / Black Wings
   EN: If the target is defeated before this Skill is finished, prioritize a target that has the lowest HP (for Focused Encounters, the Part)\n\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max <style="highlight">7</style>)\nClash Power +2 for every [BulletHole] on self\n\n[BeforeAttack] Gain +3 [Breath] Count and +5 [Charge] Count\n[BeforeAttack] Consume 3(5 - [BulletHole] on self) SP to gain up to max [BulletHole]\n\n[EndSkill] Gain 2 [BlackWingHole]
   PL: Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)\n\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. <style="highlight">7</style>)\nSiła starcia +2 za każdy punkt efektu [BulletHole] na sobie\n\n[BeforeAttack] Licznik [Breath] +3, licznik [Charge] +5\n[BeforeAttack] Zużywa (5 - posiadany [BulletHole]) x 3 pkt Poczytalności i zyskuje [BulletHole] do maksimum\n\n[EndSkill] Zyskuje: [BlackWingHole] 2
526. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] 이 코인은 메인 타겟에게만 적중함<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: This Coin hits only the main target<style="highlight"></style>
   PL: Ta moneta trafia tylko główny cel<style="highlight"></style>
528. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [BulletHole] 1 소모<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BulletHole]
   znaczenie tagów: [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: Spend 1 [BulletHole]<style="highlight"></style>
   PL: Zużywa: [BulletHole] 1<style="highlight"></style>
529. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 4 — opis] 크리티컬 피해량 <style="highlight">+15%</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal <style="highlight">+15%</style> damage on Critical Hit
   PL: Obrażenia krytyczne <style="highlight">+15%</style>
530. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 5 — opis] 처음 사용한 코인이면,\n- 피해량 +(자신의 [Charge] 횟수 x 5)% (최대 100%)\n- 크리티컬 피해량 +(자신의 [Breath] 위력 x 횟수)% (최대 100%)\n- 해당 코인에 한해 대상의 관통 속성 내성을 취약으로 변경함<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [Breath]
   znaczenie tagów: [Charge] = 충전 / Charge; [Breath] = 호흡 / Poise
   EN: If this is the first Coin:\n- Deal +([Charge] Count x 5)% damage (max 100%)\n- Deal +([Breath] Potency x Count)% damage on Critical Hit (max 100%)\n- For this Coin, change target's Pierce Resist. to Fatal<style="highlight"></style>
   PL: Jeśli to pierwsza użyta moneta:\n- Obrażenia +(licznik [Charge] na sobie x 5)% (maks. 100%)\n- Obrażenia krytyczne +(moc x licznik [Breath] na sobie)% (maks. 100%)\n- Ta moneta: odporność celu na Przebicie = Podatność<style="highlight"></style>
531. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 6 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1<style="highlight"></style>
532. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 7 — opis] <style="highlight">[CriticalOnSucceedAttack] 마지막 코인 위력 +1</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Final Coin Power +1</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Moc ostatniej monety +1</style>
533. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 8 — opis] [EndCoin] [BulletHole]이 1 이상이면 이 코인 재사용 (스킬당 4회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#7].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: [EndCoin] At 1+ [BulletHole], Reuse this Coin (4 times per Skill)<style="highlight"></style>
   PL: [EndCoin] Jeśli [BulletHole] wynosi co najmniej 1: ponów monetę (4 razy na umiejętność)<style="highlight"></style>
534. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2051011].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] 크리티컬 피해량 <style="highlight">+50%</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal <style="highlight">+50%</style> damage on Critical Hit
   PL: Obrażenia krytyczne <style="highlight">+50%</style>
536. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[OnStartCoin] 공격 대상이 1명이면, 피해량 +50% (집중 전투의 경우, 본체로 판정)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: <style="highlight">[OnStartCoin] When attacking just 1 target, deal +50% damage (in Focused Encounters, a Core)</style>
   PL: <style="highlight">[OnStartCoin] Jeśli cel ataku jest tylko 1: obrażenia +50% (w skupionej walce: Korpus)</style>
537. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)<style="highlight"></style>
538. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 스킬 시전 중 공격 대상 사망 시, 체력이 가장 낮은 공격 대상을 우선 지정 (집중 전투의 경우, 부위로 판정)\n\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 <style="highlight">10</style>)\n자신의 [BulletHole] 1당 합 위력 +2\n\n[BeforeAttack] 자신의 [Breath] 횟수 3, [Charge] 횟수 5 증가\n[BeforeAttack] 정신력을 (5-보유한 [BulletHole]) x 3 만큼 소모하여, [BulletHole]을 최대치로 얻음\n\n[EndSkill] [BlackWingHole] 2 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [Charge], [BulletHole], [BeforeAttack], [EndSkill], [BlackWingHole]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BulletHole] = 잿빛 탄환 / Ashen Bullet; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [BlackWingHole] = 검은 날개 / Black Wings
   EN: If the target is defeated before this Skill is finished, prioritize a target that has the lowest HP (for Focused Encounters, the Part)\n\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max <style="highlight">10</style>)\nClash Power +2 for every [BulletHole] on self\n\n[BeforeAttack] Gain +3 [Breath] Count and +5 [Charge] Count\n[BeforeAttack] Consume 3(5 - [BulletHole] on self) SP to gain up to max [BulletHole]\n\n[EndSkill] Gain 2 [BlackWingHole]
   PL: Jeśli cel ataku zginie w trakcie umiejętności, na nowy cel wybiera się ten z najniższym HP (w skupionej walce liczy się część)\n\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. <style="highlight">10</style>)\nSiła starcia +2 za każdy punkt efektu [BulletHole] na sobie\n\n[BeforeAttack] Licznik [Breath] +3, licznik [Charge] +5\n[BeforeAttack] Zużywa (5 - posiadany [BulletHole]) x 3 pkt Poczytalności i zyskuje [BulletHole] do maksimum\n\n[EndSkill] Zyskuje: [BlackWingHole] 2
539. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 4 — opis] 크리티컬 피해량 <style="highlight">+20%</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal <style="highlight">+20%</style> damage on Critical Hit
   PL: Obrażenia krytyczne <style="highlight">+20%</style>
540. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 6 — opis] <style="highlight">[OnSucceedAttack] [PenetrateTakeDamageUp] 1 부여 (스킬당 1회)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp] (once per Skill)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [PenetrateTakeDamageUp] 1 (1 raz na umiejętność)</style>
541. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 7 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#6].desc
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 8 — opis] [CriticalOnSucceedAttack] 마지막 코인 위력 +1<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#7].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Final Coin Power +1<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Moc ostatniej monety +1<style="highlight"></style>
543. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 9 — opis] [EndCoin] [BulletHole]이 1 이상이면 이 코인 재사용 (스킬당 4회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#8].desc
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] 크리티컬 피해량 +50%<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +50% damage on Critical Hit<style="highlight"></style>
   PL: Obrażenia krytyczne +50%<style="highlight"></style>
545. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnStartCoin] 공격 대상이 1명이면, 피해량 <style="highlight">+100%</style> (집중 전투의 경우, 본체로 판정)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin] When attacking just 1 target, deal +<style="highlight">100</style>% damage (in Focused Encounters, a Core)
   PL: [OnStartCoin] Jeśli cel ataku jest tylko 1: obrażenia <style="highlight">+100%</style> (w skupionej walce liczy się Korpus)
546. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 4 — opis] <style="highlight">[OnStartCoin] 자신의 [Charge] 횟수 4당 코인 위력 +1 (최대 5)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnStartCoin] Coin Power +1 for every 4 [Charge] Count (max 5)</style>
   PL: <style="highlight">[OnStartCoin] Moc monety +1 za każde 4 licznika efektu [Charge] na sobie (maks. 5)</style>
547. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 5 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=4].coinlist[#1].coindescs[#4].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 구멍
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].name ; dataList[id=2051021].levelList[level=3].name ; dataList[id=2051021].levelList[level=4].name
   (powtórzenie elementu 510 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 구멍난 사람
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].abName ; dataList[id=2051021].levelList[level=3].abName ; dataList[id=2051021].levelList[level=4].abName
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 5)\n[BeforeAttack] 자신에게 [BulletHole]이 없으면, [BulletHole] 1 얻음\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -4)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Breath], [Charge], [BeforeAttack], [BulletHole]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: [CantIdentify]\nTargets randomly\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max 5)\n[BeforeAttack] If this unit does not have [BulletHole], gain 1 [BulletHole]\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -4)
   PL: [CantIdentify]\nAtakuje losowy cel\nNie aktywuje umiejętności obronnych (także tych zdolnych do starcia)\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. 5)\n[BeforeAttack] Jeśli nie ma na sobie efektu [BulletHole], zyskuje: [BulletHole] 1\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)
551. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnStartCoin] [BlackWingHole] 5 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [BlackWingHole]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BlackWingHole] = 검은 날개 / Black Wings
   EN: [OnStartCoin] Gain 5 [BlackWingHole]
   PL: [OnStartCoin] Zyskuje: [BlackWingHole] 5
553. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnStartCoin] 자신의 [Charge] 횟수 5 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Gain +5 [Charge] Count
   PL: [OnStartCoin] Zyskuje: [Charge] (licznik +5)
554. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnStartCoin] [Breath] 5 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: [OnStartCoin] Gain 5 [Breath]
   PL: [OnStartCoin] Zyskuje: [Breath] 5
555. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] 이 코인의 뒷면 확률은 정신력과 관계 없이 (자신이 보유한 [BulletHole] x 20)% 확률로 적용됨
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletHole]
   znaczenie tagów: [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: This Coin has ([BulletHole] on self x 20)% chance to flip Tails regardless of this unit's SP
   PL: Szansa na reszkę tej monety wynosi, niezależnie od Poczytalności, (posiadany [BulletHole] x 20)%
557. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 3 — opis] [CoinHead]\n- 이 코인은 적중하지 않음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CoinHead]
   znaczenie tagów: [CoinHead] = [앞면] / [Heads]
   EN: [CoinHead]\n- This Coin does not hit
   PL: [CoinHead]\n- Ta moneta nie trafia
558. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 4 — opis] - [EndCoin] [Breath] 5 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [Breath]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Breath] = 호흡 / Poise
   EN: - [EndCoin] Gain 5 [Breath]
   PL: - [EndCoin] Zyskuje: [Breath] 5
559. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 5 — opis] - [EndCoin] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [Breath]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Breath] = 호흡 / Poise
   EN: - [EndCoin] Gain +3 [Breath] Count
   PL: - [EndCoin] Zyskuje: [Breath] (licznik +3)
560. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 6 — opis] - [EndCoin] [BulletHole] 2 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: - [EndCoin] Gain 2 [BulletHole]
   PL: - [EndCoin] Zyskuje: [BulletHole] 2
561. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 7 — opis] - [EndCoin] 이 스킬에서 소모한 E.G.O 자원을 절반 돌려받음 (소수점 버림)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: - [EndCoin] Refund half of the E.G.O resources consumed by this Skill (rounded down)
   PL: - [EndCoin] Odzyskuje połowę zasobów E.G.O zużytych na tę umiejętność (z zaokrągleniem w dół)
562. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 8 — opis] [CoinTail]\n- 피해량 +(자신의 충전 횟수 x 3)% (최대 60%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#7].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CoinTail], [Charge]
   znaczenie tagów: [CoinTail] = [뒷면] / [Tails]; [Charge] = 충전 / Charge
   EN: [CoinTail]\n- Deal +([Charge] Count x 3)% damage (max 60%)
   PL: [CoinTail]\n- Obrażenia +(licznik Ładunku na sobie x 3)% (maks. 60%)
563. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 9 — opis] - 크리티컬 피해량 +70%
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#8].desc
   limit: do 120 znaków
   EN: - Deal +70% damage on Critical Hit
   PL: - Obrażenia krytyczne +70%
564. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 10 — opis] - [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#9].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: - [OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage
   PL: - [OnSucceedAttack] Obrażenia od Przebicia równe 10% końcowych obrażeń tej monety
565. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 11 — opis] - [EndCoin] 자신의 [BulletHole] 전부 소모
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#10].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: - [EndCoin] Consume all [BulletHole] on self
   PL: - [EndCoin] Zużywa: [BulletHole] (całość)
566. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 12 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#11].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5
567. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 13 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#12].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 <style="highlight">7</style>)\n\n<style="highlight">[BeforeAttack] 공격 대상이 1명이면, 피해량 +100% (집중 전투의 경우, 본체로 판정)</style>\n[BeforeAttack] 자신에게 [BulletHole]이 없으면, [BulletHole] 1 얻음\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -4)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Charge], [BeforeAttack], [BulletHole]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: [CantIdentify]\nTargets randomly\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max <style="highlight">7</style>)\n\n<style="highlight">[BeforeAttack] When attacking just 1 target, deal +100% damage (in Focused Encounters, a Core)</style>\n[BeforeAttack] If this unit does not have [BulletHole], gain 1 [BulletHole]\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -4)
   PL: [CantIdentify]\nAtakuje losowy cel\nNie aktywuje umiejętności obronnych (także tych zdolnych do starcia)\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. <style="highlight">7</style>)\n\n<style="highlight">[BeforeAttack] Jeśli cel ataku jest tylko 1: obrażenia +100% (w skupionej walce liczy się Korpus)</style>\n[BeforeAttack] Jeśli nie ma na sobie efektu [BulletHole], zyskuje: [BulletHole] 1\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)
569. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2051021].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnStartCoin] [BlackWingHole] 5 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2051021].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [BlackWingHole]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BlackWingHole] = 검은 날개 / Black Wings
   EN: [OnStartCoin] Gain 5 [BlackWingHole]<style="highlight"></style>
   PL: [OnStartCoin] Zyskuje: [BlackWingHole] 5<style="highlight"></style>
571. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnStartCoin] 자신의 [Charge] 횟수 5 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2051021].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Gain +5 [Charge] Count<style="highlight"></style>
   PL: [OnStartCoin] Zyskuje: [Charge] (licznik +5)<style="highlight"></style>
572. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnStartCoin] [Breath] 5 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2051021].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: [OnStartCoin] Gain 5 [Breath]<style="highlight"></style>
   PL: [OnStartCoin] Zyskuje: [Breath] 5<style="highlight"></style>
573. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] 이 코인의 뒷면 확률은 정신력과 관계 없이 (자신이 보유한 [BulletHole] x 20)% 확률로 적용됨<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BulletHole]
   znaczenie tagów: [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: This Coin has ([BulletHole] on self x 20)% chance to flip Tails regardless of this unit's SP<style="highlight"></style>
   PL: Szansa na reszkę tej monety wynosi, niezależnie od Poczytalności, (posiadany [BulletHole] x 20)%<style="highlight"></style>
575. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [CoinHead]\n- 이 코인은 적중하지 않음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CoinHead]
   znaczenie tagów: [CoinHead] = [앞면] / [Heads]
   EN: [CoinHead]\n- This Coin does not hit<style="highlight"></style>
   PL: [CoinHead]\n- Ta moneta nie trafia<style="highlight"></style>
576. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 4 — opis] - [EndCoin] [Breath] 5 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#3].desc ; dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [Breath]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Breath] = 호흡 / Poise
   EN: - [EndCoin] Gain 5 [Breath]<style="highlight"></style>
   PL: - [EndCoin] Zyskuje: [Breath] 5<style="highlight"></style>
577. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 5 — opis] - [EndCoin] 자신의 [Breath] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#4].desc ; dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [Breath]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [Breath] = 호흡 / Poise
   EN: - [EndCoin] Gain +3 [Breath] Count<style="highlight"></style>
   PL: - [EndCoin] Zyskuje: [Breath] (licznik +3)<style="highlight"></style>
578. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 6 — opis] - [EndCoin] [BulletHole] 2 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: - [EndCoin] Gain 2 [BulletHole]<style="highlight"></style>
   PL: - [EndCoin] Zyskuje: [BulletHole] 2<style="highlight"></style>
579. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 7 — opis] - [EndCoin] 이 스킬에서 소모한 E.G.O 자원을 절반 돌려받음 (소수점 버림)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#6].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: - [EndCoin] Refund half of the E.G.O resources consumed by this Skill (rounded down)<style="highlight"></style>
   PL: - [EndCoin] Odzyskuje połowę zasobów E.G.O zużytych na tę umiejętność (z zaokrągleniem w dół)<style="highlight"></style>
580. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 8 — opis] [CoinTail]\n- 피해량 +(자신의 충전 횟수 x <style="highlight">4)% (최대 80%)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#7].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CoinTail], [Charge]
   znaczenie tagów: [CoinTail] = [뒷면] / [Tails]; [Charge] = 충전 / Charge
   EN: [CoinTail]\n- Deal +([Charge] Count x <style="highlight">4)% damage (max 80%)</style>
   PL: [CoinTail]\n- Obrażenia +(licznik Ładunku na sobie x <style="highlight">4)% (maks. 80%)</style>
581. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 9 — opis] - 크리티컬 피해량 <style="highlight">+100%</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#8].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: - Deal <style="highlight">+100%</style> damage on Critical Hit
   PL: - Obrażenia krytyczne <style="highlight">+100%</style>
582. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 10 — opis] - [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">15%</style>만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#9].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: - [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">15</style>% of this Coin's final damage
   PL: - [OnSucceedAttack] Obrażenia od Przebicia równe <style="highlight">15%</style> końcowych obrażeń tej monety
583. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 11 — opis] - [EndCoin] 자신의 [BulletHole] 전부 소모<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#10].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin], [BulletHole]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BulletHole] = 잿빛 탄환 / Ashen Bullet
   EN: - [EndCoin] Consume all [BulletHole] on self<style="highlight"></style>
   PL: - [EndCoin] Zużywa: [BulletHole] (całość)<style="highlight"></style>
584. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 12 — opis] [OnSucceedAttack] [Sinking] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#11].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 5<style="highlight"></style>
585. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 13 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#12].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n(자신의 [Breath] 위력 + [Charge] 횟수) 4당 합 위력 +1 (최대 <style="highlight">10</style>)\n\n[BeforeAttack] 공격 대상이 1명이면, 피해량 <style="highlight">+200% (집중 전투의 경우, 본체로 판정)\n[BeforeAttack] 최종 위력 +(자신의 [BulletHole] 수치)</style>\n[BeforeAttack] 자신에게 [BulletHole]이 없으면, [BulletHole] 1 얻음\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -4)\n<style="highlight">[EnemyKill] 정신력 5 회복</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Breath], [Charge], [BeforeAttack], [BulletHole], [EnemyKill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [BulletHole] = 잿빛 탄환 / Ashen Bullet; [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [CantIdentify]\nTargets randomly\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\nClash Power +1 for every 4 ([Breath] Potency + [Charge] Count) on self (max <style="highlight">10</style>)\n\n[BeforeAttack] When attacking just 1 target, deal +<style="highlight">200</style>% damage (in Focused Encounters, a Core)\n<style="highlight">[BeforeAttack] Gain Final Power +([BulletHole] on self)</style>\n[BeforeAttack] If this unit does not have [BulletHole], gain 1 [BulletHole]\n[BeforeAttack] Base Power -2 for every Cracked Coin (max -4)\n<style="highlight">[EnemyKill] Heal 5 SP</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nNie aktywuje umiejętności obronnych (także tych zdolnych do starcia)\nSiła starcia +1 za każde 4 pkt (moc [Breath] + licznik [Charge] na sobie) (maks. <style="highlight">10</style>)\n\n[BeforeAttack] Jeśli cel ataku jest tylko 1: obrażenia <style="highlight">+200% (w skupionej walce liczy się Korpus)\n[BeforeAttack] Moc końcowa +(wartość [BulletHole] na sobie)</style>\n[BeforeAttack] Jeśli nie ma na sobie efektu [BulletHole], zyskuje: [BulletHole] 1\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -4)\n<style="highlight">[EnemyKill] Odzyskuje 5 pkt Poczytalności</style>
587. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 5 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Binding] 1 부여</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 152 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 6 — opis] <style="highlight">- [EndCoin] 자신에게 부여된 해제 가능한 부정적인 효과 무작위 1개 제거</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: <style="highlight">- [EndCoin] Remove 1 random removable negative effect applied to self</style>
   PL: <style="highlight">- [EndCoin] Usuwa 1 losowy, możliwy do usunięcia negatywny efekt nałożony na siebie</style>
589. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 7 — opis] - [EndCoin] [BulletHole] 2 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#6].desc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 8 — opis] - [EndCoin] 이 스킬에서 소모한 E.G.O 자원을 절반 돌려받음 (소수점 버림)<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#7].desc
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 9 — opis] [CoinTail]\n- 피해량 +(자신의 충전 횟수 x <style="highlight">5)% (최대 100%)</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#8].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CoinTail], [Charge]
   znaczenie tagów: [CoinTail] = [뒷면] / [Tails]; [Charge] = 충전 / Charge
   EN: [CoinTail]\n- Deal +([Charge] Count x <style="highlight">5)% damage (max 100%)</style>
   PL: [CoinTail]\n- Obrażenia +(licznik Ładunku na sobie x <style="highlight">5)% (maks. 100%)</style>
592. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 10 — opis] - 크리티컬 피해량 <style="highlight">+130%</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#9].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: - Deal +<style="highlight">130</style>% damage on Critical Hit
   PL: - Obrażenia krytyczne <style="highlight">+130%</style>
593. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 11 — opis] - [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#10].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: - [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">20</style>% of this Coin's final damage
   PL: - [OnSucceedAttack] Obrażenia od Przebicia równe <style="highlight">20%</style> końcowych obrażeń tej monety
594. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 12 — opis] <style="highlight">- [EnemyKill] 자신의 최대 체력의 5%만큼 체력 회복</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#11].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: <style="highlight">- [EnemyKill] Heal 5% HP</style>
   PL: <style="highlight">- [EnemyKill] Odzyskuje HP równe 5% własnych maks. HP</style>
595. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 13 — opis] - [EndCoin] 자신의 [BulletHole] 전부 소모<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#12].desc
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 14 — opis] [OnSucceedAttack] [Sinking] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#13].desc
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 15 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#14].desc
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Pasywka E.G.O — nazwa] 레모라지 앵테른(l'hémorragie interne)
   źródło: Passive_Ego.json :: dataList[id=2051011].name
   limit: do 50 znaków
   EN: L'Hémorragie interne
   PL: L'Hémorragie interne
599. [Pasywka E.G.O — opis] [AlwaysUseEGOPassive]\n자신의 [BulletHole]이 5면, ‘구멍’ E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n턴 시작 시 [BulletHole] 1 얻음\n\n[WhenUseEGOPassive]\n턴 시작 시, [BlackWingHole] 1 얻음\n\n자신이 [Bullet]을 누적 3개 소모하거나 잃을 때마다 정신력을 5 회복하고, 다음 턴에 [ResultEnhancement] 1 얻음 (특수 [Bullet] 포함. 턴당 [Bullet] 최대 9개까지 판정)
   źródło: Passive_Ego.json :: dataList[id=2051011].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [AlwaysUseEGOPassive], [BulletHole], [WhenUseEGOPassive], [BlackWingHole], [Bullet], [ResultEnhancement]
   znaczenie tagów: [AlwaysUseEGOPassive] = [상시 효과] / [Always Active]; [BulletHole] = 잿빛 탄환 / Ashen Bullet; [WhenUseEGOPassive] = [사용 효과] / [Effect on Use]; [BlackWingHole] = 검은 날개 / Black Wings; [Bullet] = 탄환 / Ammo; [ResultEnhancement] = 위력 증가 / Power Up
   EN: [AlwaysUseEGOPassive]\nIf this unit has 5 [BulletHole], does not consume E.G.O Resource when using "Hollow" E.G.O's Skills (both Awakening and Corrosion)\n\nTurn Start: Gain 1 [BulletHole]\n\n[WhenUseEGOPassive]\nTurn Start: Gain 1 [BlackWingHole]\n\nHeal 5 SP every time this unit consumes or loses 3 cumulative [Bullet], and gain 1 [ResultEnhancement] next turn (including Unique [Bullet]; counts up to 9 [Bullet] per turn)
   PL: [AlwaysUseEGOPassive]\nJeśli [BulletHole] na sobie wynosi 5, umiejętności E.G.O ‘Dziura’ (przebudzenie, korozja) nie zużywają zasobów E.G.O\n\nNa początku tury zyskuje: [BulletHole] 1\n\n[WhenUseEGOPassive]\nNa początku tury zyskuje: [BlackWingHole] 1\n\nZa każde łącznie 3 zużyte lub utracone [Bullet] odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [ResultEnhancement] 1 (w tym specjalny [Bullet]; liczy się maks. 9 [Bullet] na turę)
600. [Pasywka E.G.O — tekst klimatyczny] 타자의 시선이 나에게 박혀 구멍을 내고 온갖 것을 쏟아내게 한다. 쏟아져 나온 것은 탄환이 되어 다시 네게 쏘아져 구멍을 뚫는다.
   źródło: Passive_Ego.json :: dataList[id=2051011].flavor
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The gaze of another nails into me, driving a hollow from which multitudes spill forth.\nThe discharge is then forged into a bullet that punches a hollow into you.
   PL: Cudze spojrzenie wbija się we mnie, wybija dziurę i wylewa przez nią wszystko. To, co się wylało, staje się kulą, która leci z powrotem w ciebie i przebija cię na wylot.
601. [Głos E.G.O [battle_awaken_20510_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Głos E.G.O [battle_awaken_20510_1] (E.G.O Activation)] 한발의 총성. 명멸하는 시야 속 어두운 밤을 향하여… 탄환은, 타자의 시선과 마주칠 지어다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A single gunshot. \nFired into the dark night's reflection on the glimmering sight,\nthe bullet... will meet the gaze of another.
   PL: Jeden wystrzał. Ku ciemnej nocy w migoczącym polu widzenia…\nkula napotka spojrzenie Innego.
603. [Głos E.G.O [battle_awaken_20510_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Głos E.G.O [battle_awaken_20510_2] (E.G.O Activation)] 한발의 총성. 명멸하는 시야 속 어두운 밤을 향하여… 탄환은,
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_2].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A single gunshot. \nFired into the dark night's reflection on the glimmering sight,\nthe bullet...
   PL: Jeden wystrzał. Ku ciemnej nocy w migoczącym polu widzenia…\nkula,
605. [Głos E.G.O [battle_awaken_20510_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Głos E.G.O [battle_awaken_20510_3] (E.G.O Activation)] 타자의 시선과 마주칠 지어다.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_awaken_20510_3].dlg
   limit: do 120 znaków
   EN: ... will meet the gaze of another.
   PL: napotka spojrzenie Innego.
607. [Głos E.G.O [battle_erosion_20510_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
608. [Głos E.G.O [battle_erosion_20510_1] (E.G.O Corrosion)] 앙 주(En joue), 총구는 사람의 머리로.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_1].dlg
   limit: do 120 znaków
   EN: En joue, train the muzzle upon the human head.
   PL: En joue, lufa w stronę ludzkiej głowy.
609. [Głos E.G.O [battle_erosion_20510_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Głos E.G.O [battle_erosion_20510_2] (E.G.O Corrosion)] 탄환은 흑점에 겨눠,
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_2].dlg
   limit: do 120 znaków
   EN: Sight the bullet on the sunspot...
   PL: Kulę wymierzyć w plamę na słońcu,
611. [Głos E.G.O [battle_erosion_20510_3] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_3].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Głos E.G.O [battle_erosion_20510_3] (E.G.O Corrosion)] 눈부심 속에 꿰뚫어라.
   źródło: EGOVoiceDig/Voice_EGO_Meursault_5.json :: dataList[id=battle_erosion_20510_3].dlg
   limit: do 120 znaków
   EN: .... and take a clean shot through the blinding glare.
   PL: przeszyć w oślepiającym blasku.

## E.G.O [20601] Land of Illusion (허환경) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20601`

613. [Karta E.G.O — nazwa] 허환경
   źródło: Egos-a1c9p3.json :: dataList[id=206011].name
   limit: do 40 znaków
   EN: Land of Illusion
   PL: Kraina Złudzeń
614. [Karta E.G.O — opis] 홍루 연출 전용 EGO 장비
   źródło: Egos-a1c9p3.json :: dataList[id=206011].desc
   limit: do 120 znaków
   EN: Hong Lu's Battle Cinematic Exclusive E.G.O
   PL: E.G.O do scen walki: Hong Lu
615. [Karta E.G.O — nazwa] 허환경
   źródło: Egos.json :: dataList[id=20601].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [Karta E.G.O — opis] 홍루 기본 EGO 장비
   źródło: Egos.json :: dataList[id=20601].desc
   limit: do 120 znaków
   EN: Hong Lu’s Base E.G.O
   PL: Bazowe E.G.O: Hong Lu
617. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 허환경
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=1].name ; dataList[id=2060111].levelList[level=3].name ; dataList[id=2060111].levelList[level=4].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 홍루
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=1].abName ; dataList[id=2060111].levelList[level=3].abName ; dataList[id=2060111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Hong Lu
   PL: Hong Lu
619. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 침잠 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Sinking]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttackHead] Inflict 2 [Sinking]
   PL: [OnSucceedAttackHead] Nakłada: Zatonięcie 2
620. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] [EndSkill] 정신력 15 회복
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=3].desc ; dataList[id=2060111].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 15 SP
   PL: [EndSkill] Odzyskuje 15 pkt Poczytalności
621. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 침잠 5 부여
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 5 [Sinking]
   PL: [OnSucceedAttack] Nakłada: Zatonięcie 5
622. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 다음 턴에 모든 아군의 정신력 감소 효율 -2, E.G.O 사용시 정신력 감소량 -2
   źródło: Skills_Ego.json :: dataList[id=2060111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Next turn: -2 SP Loss Efficiency to all allies; -2 to amount of SP lost from E.G.O use
   PL: [EndSkill] W następnej turze skuteczność obniżania Poczytalności wszystkich sojuszników -2, a utrata Poczytalności przy użyciu E.G.O -2
623. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — nazwa] 허환경
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2060112].levelList[level=4].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — źródło (Anomalia)] 홍루
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2060112].levelList[level=4].abName
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [EndSkill] 본인과 아군의 정신력 15 회복\n[EndSkill] 본인과 아군의 화상 제거
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2060112].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 15 SP for this unit and all allies\n[EndSkill] Remove Burn from this unit and all allies
   PL: [EndSkill] Ta jednostka i sojusznicy odzyskują 15 pkt Poczytalności\n[EndSkill] Usuwa Oparzenie z siebie i sojuszników
626. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 5 부여
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2060112].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 566 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [Pasywka E.G.O — nazwa] 파문
   źródło: Passive_Ego.json :: dataList[id=2060111].name
   limit: do 40 znaków
   EN: Ripple
   PL: Zmarszczki na wodzie
628. [Pasywka E.G.O — opis] 전투 시작 시 정신력이 가장 낮은 아군의 정신력을 조작 패널에서 가장 높은 자신의 완전 공명 수만큼 회복 \n패닉 상태의 아군 제외
   źródło: Passive_Ego.json :: dataList[id=2060111].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Combat Start: Heal (this unit's highest A-Reson.) SP for the ally that has the least SP, excluding allies in Panic
   PL: Na początku walki sojusznik z najniższą Poczytalnością odzyskuje tyle pkt Poczytalności, ile wynosi najwyższy własny pełny rezonans na panelu sterowania\nNie dotyczy sojuszników w Panice
629. [Głos E.G.O [battle_awaken_20601_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20601_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
630. [Głos E.G.O [battle_awaken_20601_1] (E.G.O Activation)] 환상의 세계로 들어가 보죠.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20601_1].dlg
   limit: do 120 znaków
   EN: Let’s visit the world of wonders.
   PL: Zajrzyjmy do świata złudzeń.
631. [Głos E.G.O [battle_awaken_20601_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20601_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
632. [Głos E.G.O [battle_awaken_20601_2] (E.G.O Activation)] 모든 무상무정 씻어내봐야 부질없다해도. 기꺼이, 저 풍진 세상으로.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20601_2].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The cleansing of all impermanence and detachment may be meaningless.\nStill, I cast myself into that troubled world all the same.
   PL: Choćby i daremne było zmywać wszelką nietrwałość i obojętność…\nchętnie rzucę się w ten burzliwy świat.

## E.G.O [20602] Roseate Desire (분홍욕망) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20602`

633. [Karta E.G.O — nazwa] 분홍욕망
   źródło: Egos.json :: dataList[id=20602].name
   limit: do 40 znaków
   EN: Roseate Desire
   PL: Różowe Pożądanie
634. [Karta E.G.O — opis] 홍루 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20602].desc
   limit: do 120 znaków
   EN: Hong Lu’s E.G.O Gear
   PL: E.G.O: Hong Lu
635. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 분홍욕망
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].name ; dataList[id=2060211].levelList[level=3].name ; dataList[id=2060211].levelList[level=4].name
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].abName ; dataList[id=2060211].levelList[level=3].abName ; dataList[id=2060211].levelList[level=4].abName
   limit: do 40 znaków
   EN: Pink Shoes
   PL: Różowe Trzewiki
637. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 수비 위력 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Defense Power Down
   PL: [OnSucceedAttack] Nakłada: Spadek Mocy Obrony 2
638. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Obrony 2
639. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 4 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Obrony 4
640. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 5 부여
   źródło: Skills_Ego.json :: dataList[id=2060211].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 5 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: Spadek Poziomu Obrony 5
641. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 분홍욕망
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].name ; dataList[id=2060221].levelList[level=3].name ; dataList[id=2060221].levelList[level=4].name
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 분홍신
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].abName ; dataList[id=2060221].levelList[level=3].abName ; dataList[id=2060221].levelList[level=4].abName
   (powtórzenie elementu 636 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n속도가 가장 빠른 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].desc ; dataList[id=2060221].levelList[level=3].desc ; dataList[id=2060221].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the fastest Speed
   PL: [CantIdentify]\nAtakuje cel o najwyższej szybkości
644. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 수비 위력 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060221].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttackTail] 다음 턴에 속박 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Binding]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttackTail] Inflict 4 [Binding] next turn
   PL: [OnSucceedAttackTail] Nakłada na następną turę: Spętanie 4
647. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2060221].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 4 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 4
649. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 방어 레벨 감소 5 부여
   źródło: Skills_Ego.json :: dataList[id=2060221].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 640 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Pasywka E.G.O — nazwa] 구속하는 리본
   źródło: Passive_Ego.json :: dataList[id=2060211].name
   limit: do 40 znaków
   EN: Binding Ribbons
   PL: Krępujące wstążki
651. [Pasywka E.G.O — opis] 조작 패널에서 가장 왼쪽의 스킬로 공격하는 대상에게 공격 종료 시 \n다음 턴에 (색욕 완전 공명 수/4)만큼 색욕 취약 부여
   źródło: Passive_Ego.json :: dataList[id=2060211].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [ScarletTakeDamageUp]
   znaczenie tagów: [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: Inflict (Lust A-Reson. / 4) [ScarletTakeDamageUp] next turn on the target of the leftmost Skill on the Dashboard at the Skill's Attack End
   PL: Po ataku pierwszą od lewej umiejętnością na panelu sterowania nakłada na jej cel\nna następną turę: Podatność na Żądzę (wartość: pełny rezonans Żądzy / 4)
652. [Głos E.G.O [battle_awaken_20602_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20602_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Głos E.G.O [battle_awaken_20602_1] (E.G.O Activation)] 이 정도까지만 옥죄어줄게요.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20602_1].dlg
   limit: do 120 znaków
   EN: I’ll tie you up just enough.
   PL: Ścisnę cię tylko tyle, ile trzeba.
654. [Głos E.G.O [battle_erosion_20602_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20602_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Głos E.G.O [battle_erosion_20602_1] (E.G.O Corrosion)] 함께 또각… 또각…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20602_1].dlg
   limit: do 120 znaków
   EN: Ankle-to-ankle, clip… clop…
   PL: Razem, stuk… stuk…

## E.G.O [20603] Dimension Shredder (차원찢개) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20603`

656. [Karta E.G.O — nazwa] 차원찢개
   źródło: Egos.json :: dataList[id=20603].name
   limit: do 40 znaków
   EN: Dimension Shredder
   PL: Rozdzieracz Wymiarów
657. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20603].desc
   limit: do 120 znaków
   EN: Hong Lu’s E.G.O Gear
   PL: E.G.O: Hong Lu
658. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] 차원찢개
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=1].name ; dataList[id=2060311].levelList[level=3].name
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 길 잃은 승객
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=1].abName ; dataList[id=2060311].levelList[level=3].abName
   limit: do 40 znaków
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer
660. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 가장 뒤에 있는 대상 공격 (일반 전투 한정)\n\n[BeforeAttack] 충전 횟수 3 증가. 다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: Targets the rearmost unit (In regular encounters)\n\n[BeforeAttack] Gain +3 [Charge] Count; Gain 2 [Agility] next turn
   PL: Atakuje cel stojący najdalej z tyłu (tylko w zwykłych walkach)\n\n[BeforeAttack] Licznik Ładunku +3. W następnej turze zyskuje Przyspieszenie 2
661. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 1, 차원 균열 2 부여
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] and 2 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: Podatność 1, Pęknięcie Wymiaru 2
662. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 가장 뒤에 있는 대상 공격 (일반 전투 한정)\n\n[BeforeAttack] 충전 횟수 5 증가. 다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=3].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: Targets the rearmost unit (In regular encounters)\n\n[BeforeAttack] Gain +5 [Charge] Count; Gain 2 [Agility] next turn
   PL: Atakuje cel stojący najdalej z tyłu (tylko w zwykłych walkach)\n\n[BeforeAttack] Licznik Ładunku +5. W następnej turze zyskuje Przyspieszenie 2
663. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 1, 차원 균열 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] and 4 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: Podatność 1, Pęknięcie Wymiaru 4
664. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — nazwa] 차원찢개
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=1].name ; dataList[id=2060321].levelList[level=3].name
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — źródło (Anomalia)] 길 잃은 승객
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=1].abName ; dataList[id=2060321].levelList[level=3].abName
   (powtórzenie elementu 659 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n현재 체력이 가장 많은 대상 공격\n\n[BeforeAttack] 다음 턴에 신속 2를 얻음.\n충전 횟수 10을 소모하여 적중시 부여하는 취약, 차원 균열 +1
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Agility], [Charge], [Vulnerable], [DimensionRift]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste; [Charge] = 충전 / Charge; [Vulnerable] = 취약 / Fragile; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [CantIdentify]\nTargets the unit with the most HP\n\n[BeforeAttack] Gain 2 [Agility] next turn\nSpend 10 [Charge] Count to inflict +1 more [Vulnerable] and [DimensionRift] On Hit with this Skill
   PL: [CantIdentify]\nAtakuje cel z największym obecnym HP\n\n[BeforeAttack] W następnej turze zyskuje Przyspieszenie 2.\nZużywa: Ładunek (licznik 10), by nakładane przy trafieniu Podatność i Pęknięcie Wymiaru wzrosły o +1
667. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 1, 차원 균열 3 부여
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] and 3 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: Podatność 1, Pęknięcie Wymiaru 3
668. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n현재 체력이 가장 많은 대상 공격\n\n[BeforeAttack] 다음 턴에 신속 <style="highlight">3</style>을 얻음.\n충전 횟수 10을 소모하여 적중시 부여하는 취약, 차원 균열  <style="highlight">+2</style>
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=3].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [Agility], [Charge], [Vulnerable], [DimensionRift]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste; [Charge] = 충전 / Charge; [Vulnerable] = 취약 / Fragile; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [CantIdentify]\nTargets the unit with the most HP\n\n[BeforeAttack] Gain <style="highlight">3</style> [Agility] next turn\nSpend 10 [Charge] Count to inflict <style="highlight">+2</style> more [Vulnerable] and [DimensionRift] On Hit with this Skill
   PL: [CantIdentify]\nAtakuje cel z największym obecnym HP\n\n[BeforeAttack] W następnej turze zyskuje Przyspieszenie <style="highlight">3</style>.\nZużywa: Ładunek (licznik 10), by nakładane przy trafieniu Podatność i Pęknięcie Wymiaru wzrosły o <style="highlight">+2</style>
669. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 취약 1, 차원 균열 4 부여
   źródło: Skills_Ego.json :: dataList[id=2060321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [Pasywka E.G.O — nazwa] 뒤얽힌 현상 복구
   źródło: Passive_Ego.json :: dataList[id=2060311].name
   limit: do 50 znaków
   EN: Entangled Phenomena Restoration
   PL: Przywrócenie splątanych zjawisk
671. [Pasywka E.G.O — opis] 부정적인 효과를 가진 적에게 공격 적중 시 자신의 충전 횟수 1 증가 (턴 당 최대 4회)\n체력이 0이 될 때 충전 횟수를 전부 소모하고, 소모한 값에 비례하여 체력 회복 (전투당 1회 발동. 회복량 최대값: 전체 체력의 25%)
   źródło: Passive_Ego.json :: dataList[id=2060311].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: On Hit against an enemy that has negative status effects, gain +1 [Charge] Count (4 times per turn).\nWhen HP falls to 0, consume all [Charge] Count and heal HP based on Stacks consumed (once per Encounter; max 25% HP)
   PL: Po trafieniu wroga z negatywnym efektem licznik Ładunku +1 (maks. 4 razy na turę)\nGdy HP spada do 0, zużywa cały licznik Ładunku i odzyskuje HP proporcjonalnie do zużytej wartości (1 raz na walkę; maks. 25% całkowitego HP)
672. [Głos E.G.O [battle_awaken_20603_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20603_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Głos E.G.O [battle_awaken_20603_1] (E.G.O Activation)] 다음 세상으로 넘어가려면… 엇차! 여기구나!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20603_1].dlg
   limit: do 120 znaków
   EN: To bound over to the next world… Huzzah! Off we go!
   PL: Żeby przejść do następnego świata… hop! O, tutaj!
674. [Głos E.G.O [battle_erosion_20603_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20603_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Głos E.G.O [battle_erosion_20603_1] (E.G.O Corrosion)] 굳이… 제가 그 곳에 있을 필요는 없지요… 헤헷.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20603_1].dlg
   limit: do 120 znaków
   EN: Nothing says… that I must be located there… Heheh.
   PL: Przecież wcale… nie muszę tam być… Hi, hi.

## E.G.O [20604] Soda (소다) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20604`

676. [Karta E.G.O — nazwa] 소다
   źródło: Egos.json :: dataList[id=20604].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
677. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20604].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 소다
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=1].name ; dataList[id=2060411].levelList[level=3].name ; dataList[id=2060411].levelList[level=4].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 웰치어스
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=1].abName ; dataList[id=2060411].levelList[level=3].abName ; dataList[id=2060411].levelList[level=4].abName
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [EndSkillHead] 현재 체력 비율이 가장 낮은 아군 2명의 체력 10 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]
   EN: [EndSkillHead] Heal 2 allies with the lowest HP percentages for 10 HP
   PL: [EndSkillHead] 2 sojuszników z najniższym procentem HP odzyskuje po 10 pkt HP
681. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndSkillTail] 정신력이 가장 낮은 아군 2명의 정신력 10 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]
   EN: [EndSkillTail] Heal 10 SP for 2 allies with the least SP
   PL: [EndSkillTail] 2 sojuszników z najniższą Poczytalnością odzyskuje po 10 pkt Poczytalności
682. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [EndSkillHead] 현재 체력 비율이 가장 낮은 아군 2명의 체력 12 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]
   EN: [EndSkillHead] Heal 2 allies with the lowest HP percentages for 12 HP
   PL: [EndSkillHead] 2 sojuszników z najniższym procentem HP odzyskuje po 12 pkt HP
683. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EndSkillTail] 정신력이 가장 낮은 아군 2명의 정신력 12 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]
   EN: [EndSkillTail] Heal 12 SP for 2 allies with the least SP
   PL: [EndSkillTail] 2 sojuszników z najniższą Poczytalnością odzyskuje po 12 pkt Poczytalności
684. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 3 — opis] [CriticalEndSkill] 현재 체력 비율이 가장 낮은 아군 1명의 체력 6 회복, 정신력이 가장 낮은 아군 1명의 정신력 6 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [CriticalEndSkill]
   znaczenie tagów: [CriticalEndSkill] = [크리티컬 공격 종료 시] / [Crit Attack End]
   EN: [CriticalEndSkill] Heal the ally with the lowest HP percentage for 6 HP; Heal the ally with the least SP for 6 SP
   PL: [CriticalEndSkill] 1 sojusznik z najniższym procentem HP odzyskuje 6 pkt HP, 1 sojusznik z najniższą Poczytalnością odzyskuje 6 pkt Poczytalności
685. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndSkillHead] 현재 체력 비율이 가장 낮은 아군 2명의 체력 15 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillHead]
   znaczenie tagów: [EndSkillHead] = [앞면 공격 종료 시] / [Heads Attack End]
   EN: [EndSkillHead] Heal 2 allies with the lowest HP percentages for 15 HP
   PL: [EndSkillHead] 2 sojuszników z najniższym procentem HP odzyskuje po 15 pkt HP
686. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkillTail] 정신력이 가장 낮은 아군 2명의 정신력 15 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]
   EN: [EndSkillTail] Heal 15 SP for 2 allies with the least SP
   PL: [EndSkillTail] 2 sojuszników z najniższą Poczytalnością odzyskuje po 15 pkt Poczytalności
687. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [CriticalEndSkill] 현재 체력 비율이 가장 낮은 아군 1명의 체력 8 회복, 정신력이 가장 낮은 아군 1명의 정신력 8 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [CriticalEndSkill]
   znaczenie tagów: [CriticalEndSkill] = [크리티컬 공격 종료 시] / [Crit Attack End]
   EN: [CriticalEndSkill] Heal the ally with the lowest HP percentage for 8 HP; Heal the ally with the least SP for 8 SP
   PL: [CriticalEndSkill] 1 sojusznik z najniższym procentem HP odzyskuje 8 pkt HP, 1 sojusznik z najniższą Poczytalnością odzyskuje 8 pkt Poczytalności
688. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 소다
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=1].name ; dataList[id=2060421].levelList[level=3].name ; dataList[id=2060421].levelList[level=4].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 웰치어스
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=1].abName ; dataList[id=2060421].levelList[level=3].abName ; dataList[id=2060421].levelList[level=4].abName
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — opis] [CantIdentify]\n체력이 가장 낮은 대상 공격
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=1].desc ; dataList[id=2060421].levelList[level=3].desc ; dataList[id=2060421].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify] Targets the unit with the least HP
   PL: [CantIdentify]\nAtakuje cel z najniższym HP
691. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 속박 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 1 Bind next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Spętanie 1
692. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 3
693. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 4
694. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 속박 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 1 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 1
695. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] Nakłada: Drżenie 5
696. [Pasywka E.G.O — nazwa] 먼 바다의 갈매기 울음 소리
   źródło: Passive_Ego.json :: dataList[id=2060411].name
   limit: do 60 znaków
   EN: Seagull Squawking Of The Distant Seas
   PL: Krzyk mew z dalekich mórz
697. [Pasywka E.G.O — opis] 적 사망 시 정신력이 가장 낮은 아군 1명의 정신력 1 회복\n적이 사망할 때마다 회복량 2 증가 (최대 9)\n웨이브 시작시 증가된 값 초기화
   źródło: Passive_Ego.json :: dataList[id=2060411].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When an enemy is defeated, the ally that has the least SP heals 1 SP\nWhenever an enemy is defeated, the amount of SP healed increases by 2 (max 9)\nThe amount above is reset at the start of a new wave
   PL: Po śmierci wroga 1 sojusznik z najniższą Poczytalnością odzyskuje 1 pkt Poczytalności\nZ każdą śmiercią wroga odzyskiwana wartość rośnie o 2 (maks. 9)\nNa początku fali przyrost jest zerowany
698. [Głos E.G.O [battle_awaken_20604_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20604_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
699. [Głos E.G.O [battle_awaken_20604_1] (E.G.O Activation)] 자아~ 변신 완료! 훗, 만선 이예요!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20604_1].dlg
   limit: do 120 znaków
   EN: Tadaa~ Transformation complete! Hah, we've a boatload!
   PL: No i proszę~ Przemiana zakończona! Hm, pełna ładownia!
700. [Głos E.G.O [battle_erosion_20604_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20604_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Głos E.G.O [battle_erosion_20604_1] (E.G.O Corrosion)] 갈매기… 갈매기 울음 소리가 자꾸 들리잖아…!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20604_1].dlg
   limit: do 120 znaków
   EN: The seagulls... They keep crying and screaming away...!
   PL: Mewy… ciągle słyszę krzyk mew…!

## E.G.O [20605] Effervescent Corrosion (들끓는 부식) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20605`

702. [Karta E.G.O — nazwa] 들끓는 부식
   źródło: Egos.json :: dataList[id=20605].name
   limit: do 40 znaków
   EN: Effervescent Corrosion
   PL: Wrząca Korozja
703. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20605].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 들끓는 부식
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].name ; dataList[id=2060511].levelList[level=3].name ; dataList[id=2060511].levelList[level=4].name
   (powtórzenie elementu 702 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
705. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 걷는 진주
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].abName ; dataList[id=2060511].levelList[level=3].abName ; dataList[id=2060511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Ambling Pearl
   PL: Wędrowna Perła
706. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (탐식 공명 수/2)만큼 파열 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Rupture by (Gluttony Reson. /2)
   PL: [OnSucceedAttack] Nakłada Rozerwanie o wartości (rezonans Obżarstwa / 2)
707. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2
708. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 체력이 최대 체력의 50% 미만이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 50%- HP, Atk Weight +1
   PL: [BeforeAttack] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1
709. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 탐식 취약 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Inflict 2 Gluttony Fragility next turn
   PL: [OnSucceedAttackHead] Nakłada na następną turę: Podatność na Obżarstwo 2
710. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2060511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Bind next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada na następną turę: Spętanie 2<style="highlight"></style>
711. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신의 체력이 최대 체력의 50% 미만이면, 공격 가중치 +1\n최대 체력의 25% 미만이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 50%- HP, Atk Weight +1;\nAt 25%- HP, gain an additional Atk Weight +1
   PL: [BeforeAttack] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1\nPoniżej 25% maks. HP: waga ataku dodatkowo +1
712. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 탐식 취약 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict 2 Gluttony Fragility next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Podatność na Obżarstwo 2
713. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 들끓는 부식
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].name ; dataList[id=2060521].levelList[level=3].name ; dataList[id=2060521].levelList[level=4].name
   (powtórzenie elementu 702 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 걷는 진주
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].abName ; dataList[id=2060521].levelList[level=3].abName ; dataList[id=2060521].levelList[level=4].abName
   (powtórzenie elementu 705 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]
   EN: [CantIdentify]\nTargets the unit with the least HP
   PL: [CantIdentify]\nAtakuje cel z najniższym HP Korpusu
716. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (탐식 공명 수/3)만큼 파열 횟수 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Inflict Rupture Count by (Gluttony Reson. /3)
   PL: [OnSucceedAttack] Licznik Rozerwania rośnie o (rezonans Obżarstwa / 3)
717. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 20%만큼 자신의 체력 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 20% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 20% zadanych obrażeń
718. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 속박 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2060521].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2060521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 707 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격\n[BeforeAttack] 자신의 체력이 최대 체력의 50% 미만이면, 공격 가중치 +1
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTarget the unit with the least HP\n[BeforeAttack] At 50%- HP, Atk Weight +1
   PL: [CantIdentify]\nAtakuje cel z najniższym HP Korpusu\n[BeforeAttack] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1
720. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 30%만큼 자신의 체력 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 30% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 30% zadanych obrażeń
721. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n본체 체력이 가장 낮은 대상 공격\n[BeforeAttack] 자신의 체력이 최대 체력의 50% 미만이면, 공격 가중치 +1\n최대 체력의 25% 미만이면, 추가로 공격 가중치 +1
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTarget the unit with the least HP\n[BeforeAttack] At 50%- HP, Atk Weight +1\nAt 25%- HP, additional Atk Weight +1
   PL: [CantIdentify]\nAtakuje cel z najniższym HP Korpusu\n[BeforeAttack] Jeśli własne HP jest poniżej 50% maks. HP: waga ataku +1\nPoniżej 25% maks. HP: waga ataku dodatkowo +1
722. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 50%만큼 자신의 체력 회복
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 50% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje HP równe 50% zadanych obrażeń
723. [Pasywka E.G.O — nazwa] 녹색 진액
   źródło: Passive_Ego.json :: dataList[id=2060511].name
   limit: do 40 znaków
   EN: Green Slime
   PL: Zielony śluz
724. [Pasywka E.G.O — opis] 피격 시 현재 체력이 최대 체력의 50% 미만이면, 공격자에게 파열 1 부여. (턴 당 가장 많은 탐식 완전 공명 수만큼 발동)
   źródło: Passive_Ego.json :: dataList[id=2060511].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If struck at less than 50% HP, inflict 1 [Burst] on the attacker. (Activates (Highest Gluttony A-Reson) times per turn)
   PL: Po przyjęciu ciosu, jeśli HP jest poniżej 50% maks. HP, nakłada na atakującego: Rozerwanie 1. (Liczba aktywacji na turę: najwyższy pełny rezonans Obżarstwa)
725. [Głos E.G.O [battle_awaken_20605_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20605_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Głos E.G.O [battle_awaken_20605_1] (E.G.O Activation)] 많이 따가울걸요~ 일단 베이면, 상처에서 안 떨어질테니까.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20605_1].dlg
   limit: do 120 znaków
   EN: It'll sting~ It won't come off once you're cut.
   PL: Będzie mocno szczypać~ Jak raz zatnie, to z rany już nie zejdzie.
727. [Głos E.G.O [battle_erosion_20605_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20605_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Głos E.G.O [battle_erosion_20605_1] (E.G.O Corrosion)] 더러운 것을 머금어… 쓸모 있게 만드는 거지.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20605_1].dlg
   limit: do 120 znaków
   EN: Filth nests inside me... so that they may be reborn as something useful.
   PL: Wchłonąć brud… i zrobić z niego użytek.

## E.G.O [20606] Cavernous Wailing (낮은울음) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20606`

729. [Karta E.G.O — nazwa] 낮은울음
   źródło: Egos.json :: dataList[id=20606].name
   limit: do 40 znaków
   EN: Cavernous Wailing
   PL: Głuche Zawodzenie
730. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20606].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 낮은울음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].name ; dataList[id=2060611].levelList[level=3].name ; dataList[id=2060611].levelList[level=4].name
   (powtórzenie elementu 729 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 울음 두꺼비
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].abName ; dataList[id=2060611].levelList[level=3].abName ; dataList[id=2060611].levelList[level=4].abName
   limit: do 40 znaków
   EN: Blubbering Toad
   PL: Zapłakana Ropucha
733. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상에게 [Vibration]이 있으면, 피해량 +(대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 20%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If target has [Vibration], deal +(([Vibration] on target + [Vibration] Count on target)/2)% damage (max 20%)
   PL: Jeśli cel ma efekt [Vibration]: obrażenia +((moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. 20%)
734. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
735. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 435 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 대상에게 [Vibration]이 있으면, 피해량 +(대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 <style="highlight">25%</style>)\n<style="highlight">- 최대 공명 수가 4 이상이면, 대신 피해량 +(5 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 35%)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=3].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If target has [Vibration], deal +(([Vibration] on target + [Vibration] Count on target)/2)% damage (max <style="highlight">25%</style>)\n<style="highlight">- At 4+ highest Reson., deal +(5 + ([Vibration] on target + [Vibration] Count on target)/2)% damage instead (max 35%)</style>
   PL: Jeśli cel ma efekt [Vibration]: obrażenia +((moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. <style="highlight">25%</style>)\n<style="highlight">- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(5 + (moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. 35%)</style>
737. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3, <style="highlight">[Vibration] 횟수 2</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and <style="highlight">+2 [Vibration] Count</style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, <style="highlight">[Vibration] (licznik +2)</style>
738. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [VibrationEcho] 으로 [Switch_Vibration]</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationEcho], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationEcho] = 진동 - 반향 / Tremor - Reverb; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: <style="highlight">[OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationEcho]</style>
   PL: <style="highlight">[OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationEcho])</style>
739. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2060611].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상에게 [Vibration]이 있으면, 피해량 +(<style="highlight">5</style> + 대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 <style="highlight">30%</style>)\n- 최대 공명 수가 4 이상이면, 대신 피해량 +(<style="highlight">7.5</style> + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합/<style="highlight">1.5</style>)% (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If target has [Vibration], deal +(<style="highlight">5 +</style> ([Vibration] on target + [Vibration] Count on target)/2)% damage (max <style="highlight">30%</style>)\n- At 4+ highest Reson., deal +(<style="highlight">7.5 +</style> ([Vibration] on target + [Vibration] Count on target)/<style="highlight">1.5</style>)% damage instead (max <style="highlight">40%</style>)
   PL: Jeśli cel ma efekt [Vibration]: obrażenia +(<style="highlight">5</style> + (moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. <style="highlight">30%</style>)\n- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(<style="highlight">7,5</style> + (moc [Vibration] + licznik [Vibration] celu) / <style="highlight">1,5</style>)% (maks. <style="highlight">40%</style>)
741. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3, [Vibration] 횟수 <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and <style="highlight">+3</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +<style="highlight">3</style>)
742. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationEcho] 으로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationEcho], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationEcho] = 진동 - 반향 / Tremor - Reverb; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationEcho]<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationEcho])<style="highlight"></style>
743. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 낮은울음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=1].name ; dataList[id=2060621].levelList[level=3].name ; dataList[id=2060621].levelList[level=4].name
   (powtórzenie elementu 729 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 울음 두꺼비
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=1].abName ; dataList[id=2060621].levelList[level=3].abName ; dataList[id=2060621].levelList[level=4].abName
   (powtórzenie elementu 732 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n대상에게 [Vibration]이 있으면, 피해량 +(대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 25%)\n- 최대 공명 수가 4 이상이면, 피해량 최대 수치가 35%로 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Vibration] = 진동 / Tremor
   EN: [CantIdentify]\nTargets randomly\nIf target has [Vibration], deal +(([Vibration] on target + [Vibration] Count on target)/2)% damage (max 25%)\n- At 4+ highest Reson., raise the above cap to (max 35%)
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli cel ma efekt [Vibration]: obrażenia +((moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. 25%)\n- Przy najwyższym rezonansie 4+ limit obrażeń rośnie do 35%
746. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3, [Vibration] 횟수 3 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3 (licznik +3)
747. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 435 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n대상에게 [Vibration]이 있으면, 피해량 +(대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 <style="highlight">30%</style>)\n- 최대 공명 수가 4 이상이면, <style="highlight">대신 피해량 +(5 + 대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 40%)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=3].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Vibration] = 진동 / Tremor
   EN: [CantIdentify]\nTargets randomly\nIf target has [Vibration], deal +(([Vibration] on target + [Vibration] Count on target)/2)% damage (max <style="highlight">30%</style>)\n- At 4+ highest Reson., <style="highlight">deal +(5 + ([Vibration] on target + [Vibration] Count on target)/2)% damage instead (max 40%)</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli cel ma efekt [Vibration]: obrażenia +((moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. <style="highlight">30%</style>)\n- Przy najwyższym rezonansie 4+ <style="highlight">zamiast tego obrażenia +(5 + (moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. 40%)</style>
749. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3, [Vibration] 횟수 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3 (licznik +3)<style="highlight"></style>
750. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [VibrationEcho] 으로 [Switch_Vibration]</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 738 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.<style="highlight"></style>
752. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 4 — opis] <style="highlight">[OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL: <style="highlight">[OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1</style>
753. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상에게 [Vibration]이 있으면, 피해량 +(<style="highlight">5</style> + 대상의 [Vibration] 위력과 [Vibration] 횟수의 합/2)% (최대 <style="highlight">40%</style>)\n- 최대 공명 수가 4 이상이면, 대신 피해량 +(<style="highlight">7.5</style> + 대상의 [Vibration] 위력과 [Vibration] 횟수의 합/<style="highlight">1.5</style>)% (최대 <style="highlight">50%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Vibration]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Vibration] = 진동 / Tremor
   EN: [CantIdentify]\nTargets randomly\nIf target has [Vibration], deal +(<style="highlight">5</style> + ([Vibration] on target + [Vibration] Count on target)/2)% damage (max <style="highlight">40%</style>)\n- At 4+ highest Reson., deal +(<style="highlight">7.5</style> + ([Vibration] on target + [Vibration] Count on target)/<style="highlight">1.5</style>)% damage instead (max <style="highlight">50%</style>)
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli cel ma efekt [Vibration]: obrażenia +(<style="highlight">5</style> + (moc [Vibration] + licznik [Vibration] celu) / 2)% (maks. <style="highlight">40%</style>)\n- Przy najwyższym rezonansie 4+ zamiast tego obrażenia +(<style="highlight">7,5</style> + (moc [Vibration] + licznik [Vibration] celu) / <style="highlight">1,5</style>)% (maks. <style="highlight">50%</style>)
754. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">6</style>, [Vibration] 횟수 <style="highlight">6</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">6</style> [Vibration] and <style="highlight">+6</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">6</style>, [Vibration] (licznik +<style="highlight">6</style>)
755. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationEcho] 으로 [Switch_Vibration]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 742 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060621].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Pasywka E.G.O — nazwa] 우울감
   źródło: Passive_Ego.json :: dataList[id=2060611].name
   limit: do 40 znaków
   EN: Gloominess
   PL: Przygnębienie
759. [Pasywka E.G.O — opis] 자신이 적에게 스킬을 사용하여 [VibrationExplosion] 부여 시, 다음 턴에 [AttackDown] 1, [DefenseDown] 2 부여. (턴 당 최대 3회, E.G.O 스킬 포함)
   źródło: Passive_Ego.json :: dataList[id=2060611].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [AttackDown], [DefenseDown]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When this unit uses a Skill to trigger [VibrationExplosion] on an enemy, inflict 1 [AttackDown] and 2 [DefenseDown] on the enemy next turn. (3 times per turn, including E.G.O Skills)
   PL: Gdy umiejętnością wywołuje na wrogu [VibrationExplosion], nakłada na następną turę: [AttackDown] 1, [DefenseDown] 2. (maks. 3 razy na turę, w tym umiejętnościami E.G.O)
760. [Pasywka E.G.O — podsumowanie] [VibrationExplosion] 부여 시, 다음 턴에 [AttackDown] 1, [DefenseDown] 2 부여
   źródło: Passive_Ego.json :: dataList[id=2060611].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [VibrationExplosion], [AttackDown], [DefenseDown]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When triggering [VibrationExplosion], inflict 1 [AttackDown] and 2 [DefenseDown] next turn
   PL: Po wywołaniu [VibrationExplosion] nakłada na następną turę: [AttackDown] 1, [DefenseDown] 2
761. [Głos E.G.O [battle_awaken_20606_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20606_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Głos E.G.O [battle_awaken_20606_1] (E.G.O Activation)] 슬픔에 흔들린 마음은 이렇게… 터져버리죠.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20606_1].dlg
   limit: do 120 znaków
   EN: A heart shaken by sorrow bursts... like this.
   PL: Serce wstrząśnięte smutkiem pęka… o, tak.
763. [Głos E.G.O [battle_erosion_20606_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20606_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Głos E.G.O [battle_erosion_20606_1] (E.G.O Corrosion)] 함께 울어요… 몸이 터질 때까지.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20606_1].dlg
   limit: do 120 znaków
   EN: Cry with me... Let's cry until our bodies burst.
   PL: Płaczmy razem… aż ciała nam pękną.

## E.G.O [20607] Lasso (올가미) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20607`

765. [Karta E.G.O — nazwa] 올가미
   źródło: Egos.json :: dataList[id=20607].name
   limit: do 40 znaków
   EN: Lasso
   PL: Pętla
766. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20607].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 올가미
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].name ; dataList[id=2060711].levelList[level=3].name ; dataList[id=2060711].levelList[level=4].name
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 장미 사냥꾼
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].abName ; dataList[id=2060711].levelList[level=3].abName ; dataList[id=2060711].levelList[level=4].abName
   limit: do 40 znaków
   EN: Rose Hunter
   PL: Łowczyni Róż
769. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 대상의 [Burst] 7 당 코인 위력 +1 (최대 2)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Coin Power +1 for every 7 [Burst] on target (max 2)
   PL: Moc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)
770. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Snare] 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Snare]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Snare] = 올가미 / Lasso
   EN: [OnSucceedAttack] Inflict 2 [Snare]
   PL: [OnSucceedAttack] Nakłada: [Snare] 2
771. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 탐식 공명 수 2 당, [Burst] 횟수 1 증가 (최대 3)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count for every 2 Gluttony Reson. (max 3)
   PL: [OnSucceedAttack] [Burst]: licznik +1 za każde 2 punkty rezonansu Obżarstwa (maks. 3)
772. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
774. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">대상과 자신의 속도의 합이 6 이상이면, 코인 위력 +1</style>\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)\n<style="highlight">[BeforeAttack] 다음 턴에 [Agility] 2 얻음</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=3].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [BeforeAttack], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste
   EN: <style="highlight">If the sum of this unit and the target's Speed is 6 or greater, Coin Power +1</style>\nCoin Power +1 for every 7 [Burst] on target (max 2)\n<style="highlight">[BeforeAttack] Gain 2 [Agility] next turn
   PL: <style="highlight">Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1</style>\nMoc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)\n<style="highlight">[BeforeAttack] Zyskuje na następną turę: [Agility] 2</style>
775. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Snare] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2060711].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Snare]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Snare] = 올가미 / Lasso
   EN: [OnSucceedAttack] Inflict 2 [Snare]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Snare] 2<style="highlight"></style>
776. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 탐식 공명 수 2 당, [Burst] 횟수 1 증가 (최대 3)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count for every 2 Gluttony Reson. (max 3)<style="highlight"></style>
   PL: [OnSucceedAttack] [Burst]: licznik +1 za każde 2 punkty rezonansu Obżarstwa (maks. 3)<style="highlight"></style>
777. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 4, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 속도/2만큼 [Laceration]을 무작위로 공격 대상에게 나누어 부여 (최대 3)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Randomly inflict [Laceration] equal to (this unit's Speed/2) between the targets (max 3)</style>
   PL: <style="highlight">[OnSucceedAttack] Rozdziela losowo między cele ataku: [Laceration] (wartość: własna szybkość / 2) (maks. 3)</style>
778. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 속도/2만큼 [Burst]을 무작위로 공격 대상에게 나누어 부여 (최대 3)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Randomly inflict [Burst] equal to (this unit's Speed/2) between the targets (max 3)</style>
   PL: <style="highlight">[OnSucceedAttack] Rozdziela losowo między cele ataku: [Burst] (wartość: własna szybkość / 2) (maks. 3)</style>
779. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 대상과 자신의 속도의 합이 6 이상이면, 코인 위력 +1\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)\n[BeforeAttack] 다음 턴에 [Agility] 2 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [BeforeAttack], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste
   EN: If the sum of this unit and the target's Speed is 6 or greater, Coin Power +1\nCoin Power +1 for every 7 [Burst] on target (max 2)\n[BeforeAttack] Gain 2 [Agility] next turn<style="highlight"></style>
   PL: Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1\nMoc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)\n[BeforeAttack] Zyskuje na następną turę: [Agility] 2<style="highlight"></style>
780. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [TakeHpHealReduce] 2 부여</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [TakeHpHealReduce]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TakeHpHealReduce] = 체력 회복 감소 / HP Healing Down
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [TakeHpHealReduce] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [TakeHpHealReduce] 2</style>
781. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 탐식 공명 수 2 당, [Burst] 횟수 1 증가 (최대 3)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 776 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
782. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 속도만큼 [Laceration]을 무작위로 공격 대상에게 나누어 부여 (최대 7)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Randomly inflict [Laceration] equal to this unit's Speed between the targets (max 7)</style>
   PL: <style="highlight">[OnSucceedAttack] Rozdziela losowo między cele ataku: [Laceration] (wartość: własna szybkość) (maks. 7)</style>
783. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 속도만큼 [Burst]을 무작위로 공격 대상에게 나누어 부여 (최대 7)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060711].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Randomly inflict [Burst] equal to this unit's Speed between the targets (max 7)</style>
   PL: <style="highlight">[OnSucceedAttack] Rozdziela losowo między cele ataku: [Burst] (wartość: własna szybkość) (maks. 7)</style>
784. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 올가미
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].name ; dataList[id=2060721].levelList[level=3].name ; dataList[id=2060721].levelList[level=4].name
   (powtórzenie elementu 765 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 장미 사냥꾼
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].abName ; dataList[id=2060721].levelList[level=3].abName ; dataList[id=2060721].levelList[level=4].abName
   (powtórzenie elementu 768 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Burst]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Burst] = 파열 / Rupture
   EN: [CantIdentify]\nTargets randomly\nCoin Power +1 for every 7 [Burst] on target (max 2)
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)
787. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Snare] 3 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Snare]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Snare] = 올가미 / Lasso
   EN: [OnSucceedAttack] Inflict 3 [Snare]
   PL: [OnSucceedAttack] Nakłada: [Snare] 3
788. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
790. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1 당 피해량 +1% (최대 20%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal +1% damage for every [Laceration] on target (Max 20%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Laceration] celu (maks. 20%)
791. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst] 1 당 피해량 +1% (최대 20%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +1% damage for every [Burst] on target (Max 20%)
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Burst] celu (maks. 20%)
792. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">대상과 자신의 속도의 합이 6 이상이면, 코인 위력 +1</style>\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)\n<style="highlight">[BeforeAttack] 다음 턴에 [Agility] 2 얻음</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Burst], [BeforeAttack], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">If the sum of this unit and the target's Speed is 6 or greater, Coin Power +1</style>\nCoin Power +1 for every 7 [Burst] on target (max 2)\n<style="highlight">[BeforeAttack] Gain 2 [Agility] next turn</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Jeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1</style>\nMoc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)\n<style="highlight">[BeforeAttack] Zyskuje na następną turę: [Agility] 2</style>
793. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Snare] 3 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060721].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Snare]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Snare] = 올가미 / Lasso
   EN: [OnSucceedAttack] Inflict 3 [Snare]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Snare] 3<style="highlight"></style>
794. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)<style="highlight"></style>
795. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)<style="highlight"></style>
796. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1 당 피해량 +1% <style="highlight">(최대 30%)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal +1% damage for every [Laceration] on target <style="highlight">(max 30%)</style>
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Laceration] celu <style="highlight">(maks. 30%)</style>
797. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst] 1 당 피해량 +1% <style="highlight">(최대 30%)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +1% damage for every [Burst] on target <style="highlight">(max 30%)</style>
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Burst] celu <style="highlight">(maks. 30%)</style>
798. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n대상과 자신의 속도의 합이 6 이상이면, 코인 위력 +1\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)\n[BeforeAttack] 다음 턴에 [Agility] 2 얻음\n<style="highlight">[BeforeAttack] 탐식 또는 색욕 공명이 4 이상이면 공격 가중치 +1</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [Burst], [BeforeAttack], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\nIf the sum of this unit and the target's Speed is 6 or greater, Coin Power +1\nCoin Power +1 for every 7 [Burst] on target (max 2)\n[BeforeAttack] Gain 2 [Agility] next turn\n<style="highlight">[BeforeAttack] At 4+ Gluttony or Lust Reson., gain +1 Atk Weight</style>
   PL: [CantIdentify]\nAtakuje losowy cel\nJeśli suma szybkości własnej i celu wynosi co najmniej 6: moc monety +1\nMoc monety +1 za każde 7 punktów efektu [Burst] celu (maks. 2)\n[BeforeAttack] Zyskuje na następną turę: [Agility] 2\n<style="highlight">[BeforeAttack] Przy rezonansie Obżarstwa lub Żądzy 4+: waga ataku +1</style>
799. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [TakeHpHealReduce] 3 부여</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [TakeHpHealReduce]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TakeHpHealReduce] = 체력 회복 감소 / HP Healing Down
   EN: <style="highlight">[OnSucceedAttack] Inflict 3 [TakeHpHealReduce] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [TakeHpHealReduce] 3</style>
800. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 794 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 795 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1 당 피해량 +1% (최대 30%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Deal +1% damage for every [Laceration] on target (max 30%)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Laceration] celu (maks. 30%)<style="highlight"></style>
803. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [Burst] 1 당 피해량 +1% (최대 30%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060721].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Deal +1% damage for every [Burst] on target (max 30%)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia +1% za każdy punkt efektu [Burst] celu (maks. 30%)<style="highlight"></style>
804. [Pasywka E.G.O — nazwa] 사냥의 시간
   źródło: Passive_Ego.json :: dataList[id=2060711].name
   limit: do 40 znaków
   EN: Time to Hunt
   PL: Czas łowów
805. [Pasywka E.G.O — opis] [Burst], [Laceration] 피해로 적 또는 아군이 사망하면, 무작위 적 1명에게 [Snare] 2를 부여하고, 다음 턴에 [Agility] 1 얻음 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2060711].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Burst], [Laceration], [Snare], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Laceration] = 출혈 / Bleed; [Snare] = 올가미 / Lasso; [Agility] = 신속 / Haste
   EN: If an enemy or an ally is killed due to [Burst] or [Laceration] damage, inflict 2 [Snare] against a random enemy, and gain 1 [Agility] next turn (once per turn)
   PL: Gdy wróg lub sojusznik zginie od obrażeń efektu [Burst] lub [Laceration], nakłada na 1 losowego wroga: [Snare] 2 i zyskuje na następną turę: [Agility] 1 (1 raz na turę)
806. [Głos E.G.O [battle_awaken_20607_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20607_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Głos E.G.O [battle_awaken_20607_1] (E.G.O Activation)] 흐름을 따라 달려가면~ 역시 여기 숨어있었네요?
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20607_1].dlg
   limit: do 120 znaków
   EN: Run along the flow and voilà~ There you are!
   PL: Wystarczy pobiec z prądem~ No proszę, tu się schowałeś?
808. [Głos E.G.O [battle_erosion_20607_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20607_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Głos E.G.O [battle_erosion_20607_1] (E.G.O Corrosion)] 하핫! 잡았다~! 주제도 모르고 도망치면… 이렇게 되는 거죠.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20607_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hahah! Gotcha~! This is what happens when\nyou don't know your place and run away, fugitive.
   PL: Ha, ha! Mam cię~! Tak to się kończy,\ngdy ktoś nie zna swojego miejsca i ucieka.

## E.G.O [20608] Tears of the Tarnished Blood [汚血泣淚] (오혈읍루 [汚血泣淚]) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20608`

810. [Karta E.G.O — nazwa] 오혈읍루 [汚血泣淚]
   źródło: Egos.json :: dataList[id=20608].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi
811. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20608].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 시[始]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].name ; dataList[id=2060811].levelList[level=3].name ; dataList[id=2060811].levelList[level=4].name
   limit: do 60 znaków
   EN: Tears of the Tarnished Blood - Inception [始]
   PL: Łzy Skażonej Krwi - Początek
813. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].abName ; dataList[id=2060811].levelList[level=3].abName ; dataList[id=2060811].levelList[level=4].abName
   limit: do 40 znaków
   EN: Yinglong
   PL: Yinglong
814. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [CantDuel]\n대상 수비 스킬 무시\n이 스킬은 적에게 적중하지 않음\n[EndSkill] [DragonLance] 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [EndSkill], [DragonLance]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]
   EN: [CantDuel]\nIgnores the target's Defense Skill\nThis Skill does not hit an enemy\n[EndSkill] Gain [DragonLance]
   PL: [CantDuel]\nIgnoruje umiejętność obronną celu\nTa umiejętność nie trafia wroga\n[EndSkill] Zyskuje: [DragonLance]
815. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] 이 스킬의 최종 위력만큼 자신이 고정 피해를 받음\n- 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This unit takes fixed damage by this Skill's Final Power\n- This damage does not Stagger or reduce this unit's HP below 1
   PL: Otrzymuje stałe obrażenia równe mocy końcowej tej umiejętności\n- Te obrażenia nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1
816. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — opis] [CantDuel]\n대상 수비 스킬 무시\n이 스킬은 적에게 적중하지 않음\n[EndSkill] [DragonLance] 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=3].desc ; dataList[id=2060811].levelList[level=4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [EndSkill], [DragonLance]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [EndSkill] = [공격 종료시] / [Attack End]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]
   EN: [CantDuel]\nIgnores the target's Defense Skill\nThis Skill does not hit an enemy\n[EndSkill] Gain [DragonLance]<style="highlight"></style>
   PL: [CantDuel]\nIgnoruje umiejętność obronną celu\nTa umiejętność nie trafia wroga\n[EndSkill] Zyskuje: [DragonLance]<style="highlight"></style>
817. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] 이 스킬의 최종 위력만큼 자신이 고정 피해를 받음\n- 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n
   EN: This unit takes fixed damage by this Skill's Final Power\n- This damage does not Stagger or reduce this unit's HP below 1<style="highlight"></style>
   PL: Otrzymuje stałe obrażenia równe mocy końcowej tej umiejętności\n- Te obrażenia nie wprowadzają w stan przełamania i nie obniżają HP poniżej 1<style="highlight"></style>
818. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 종[終]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].name ; dataList[id=2060812].levelList[level=3].name ; dataList[id=2060812].levelList[level=4].name
   limit: do 60 znaków
   EN: Tears of the Tarnished Blood - The End [終]
   PL: Łzy Skażonej Krwi - Koniec
819. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].abName ; dataList[id=2060812].levelList[level=3].abName ; dataList[id=2060812].levelList[level=4].abName
   (powtórzenie elementu 813 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 이 스킬은 E.G.O 자원을 소모하지 않음\n[CantDuel]\n자신의 [DragonLance] 수치당 피해량 +2% (최대 6%)\n자신의 [CondensedBlood] 수치당 피해량 +4% (최대 20%)\n[WhenUse] 메인 타겟의 [Burst]이 5 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [CondensedBlood]이 3 이상이면, 공격 가중치 +1, 기본 위력 +1\n[EndSkill] 자신의 [DragonLance], [CondensedBlood] 제거. 이후 사망
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [DragonLance], [CondensedBlood], [WhenUse], [Burst], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]; [CondensedBlood] = 오혈 / Tarnished Blood; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]
   EN: This Skill does not consume E.G.O Resources\n[CantDuel]\nDeal +2% damage for every [DragonLance] on self (max 6%)\nDeal +4% damage for every [CondensedBlood] on self (max 20%)\n[WhenUse] If main target has 5+ [Burst], Coin Power +1\n[WhenUse] At 3+ [CondensedBlood], Atk Weight +1 and Base Power +1\n[EndSkill] Remove [DragonLance] and [CondensedBlood] from self, then dies
   PL: Ta umiejętność nie zużywa zasobów E.G.O\n[CantDuel]\nObrażenia +2% za każdy punkt efektu [DragonLance] na sobie (maks. 6%)\nObrażenia +4% za każdy punkt efektu [CondensedBlood] na sobie (maks. 20%)\n[WhenUse] Jeśli [Burst] głównego celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Jeśli [CondensedBlood] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1\n[EndSkill] Znikają z siebie: [DragonLance], [CondensedBlood]. Potem ginie
821. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
822. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
823. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 822 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 822 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] 이 스킬은 E.G.O 자원을 소모하지 않음\n[CantDuel]\n자신의 [DragonLance] 수치당 피해량 <style="highlight">+3% (최대 9%)</style>\n자신의 [CondensedBlood] 수치당 피해량 <style="highlight">+6% (최대 30%)</style>\n<style="highlight">[WhenUse] 메인 타겟의 [Burst] 5당, 코인 위력 +1(최대 2)</style>\n[WhenUse] 자신의 [CondensedBlood]이 3 이상이면, 공격 가중치 +1, 기본 위력 +1\n<style="highlight">- 4 이상이면, 위 효과를 대신하여 공격 가중치 +2 , 기본 위력 +2</style>\n[EndSkill] 자신의 [DragonLance], [CondensedBlood] 제거. 이후 사망
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=3].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [DragonLance], [CondensedBlood], [WhenUse], [Burst], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]; [CondensedBlood] = 오혈 / Tarnished Blood; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]
   EN: This Skill does not consume E.G.O Resources\n[CantDuel]\nDeal <style="highlight">+3%</style> damage for every [DragonLance] on self (max <style="highlight">9%</style>)\nDeal <style="highlight">+6%</style> damage for every [CondensedBlood] on self (max <style="highlight">30%</style>)\n<style="highlight">[WhenUse] Coin Power +1 for every 5 [Burst] on main target (max 2)</style>\n[WhenUse] At 3+ [CondensedBlood], Atk Weight +1 and Base Power +1\n<style="highlight">- At 4+ [CondensedBlood], Atk Weight +2 and Base Power +2 instead</style>\n[EndSkill] Remove [DragonLance] and [CondensedBlood] from self, then dies
   PL: Ta umiejętność nie zużywa zasobów E.G.O\n[CantDuel]\nObrażenia <style="highlight">+3% (maks. 9%)</style> za każdy punkt efektu [DragonLance] na sobie\nObrażenia <style="highlight">+6% (maks. 30%)</style> za każdy punkt efektu [CondensedBlood] na sobie\n<style="highlight">[WhenUse] Moc monety +1 za każde 5 punktów efektu [Burst] głównego celu (maks. 2)</style>\n[WhenUse] Jeśli [CondensedBlood] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1\n<style="highlight">- Przy 4 lub więcej zamiast powyższego waga ataku +2, moc bazowa +2</style>\n[EndSkill] Znikają z siebie: [DragonLance], [CondensedBlood]. Potem ginie
826. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060812].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)<style="highlight"></style>
827. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2060812].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
828. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2060812].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 827 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2060812].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 827 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
830. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] 이 스킬은 E.G.O 자원을 소모하지 않음\n[CantDuel]\n자신의 [DragonLance] 수치당 피해량 +3% (최대 9%)\n자신의 [CondensedBlood] 수치당 피해량 +6% (최대 30%)\n[WhenUse] 메인 타겟의 [Burst] 5당, 코인 위력 +1(최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [CondensedBlood]이 3 이상이면, 공격 가중치 +1, 기본 위력 +1\n- 4 이상이면, 위 효과를 대신하여 공격 가중치 +2 , 기본 위력 +2\n<style="highlight">- 5 이상이면, 위 효과를 대신하여 공격 가중치 +3, 기본 위력 +3</style>\n[EndSkill] 자신의 [DragonLance], [CondensedBlood] 제거. 이후 사망
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=4].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [DragonLance], [CondensedBlood], [WhenUse], [Burst], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]; [CondensedBlood] = 오혈 / Tarnished Blood; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]
   EN: This Skill does not consume E.G.O Resources\n[CantDuel]\nDeal +3% damage for every [DragonLance] on self (max 9%)\nDeal +6% damage for every [CondensedBlood] on self (max 30%)\n[WhenUse] Coin Power +1 for every 5 [Burst] on main target (max <style="highlight">3</style>)\n[WhenUse] At 3+ [CondensedBlood], Atk Weight +1 and Base Power +1\n- At 4+ [CondensedBlood], Atk Weight +2 and Base Power +2 instead\n<style="highlight">- At 5+ [CondensedBlood], Atk Weight +3 and Base Power +3 instead</style>\n[EndSkill] Remove [DragonLance] and [CondensedBlood] from self, then dies
   PL: Ta umiejętność nie zużywa zasobów E.G.O\n[CantDuel]\nObrażenia +3% za każdy punkt efektu [DragonLance] na sobie (maks. 9%)\nObrażenia +6% za każdy punkt efektu [CondensedBlood] na sobie (maks. 30%)\n[WhenUse] Moc monety +1 za każde 5 punktów efektu [Burst] głównego celu (maks. <style="highlight">3</style>)\n[WhenUse] Jeśli [CondensedBlood] na sobie wynosi co najmniej 3: waga ataku +1, moc bazowa +1\n- Przy 4 lub więcej zamiast powyższego waga ataku +2, moc bazowa +2\n<style="highlight">- Przy 5 lub więcej zamiast powyższego waga ataku +3, moc bazowa +3</style>\n[EndSkill] Znikają z siebie: [DragonLance], [CondensedBlood]. Potem ginie
831. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 오혈읍루 - 시[始]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].name ; dataList[id=2060821].levelList[level=3].name ; dataList[id=2060821].levelList[level=4].name
   (powtórzenie elementu 812 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
832. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 응룡
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].abName ; dataList[id=2060821].levelList[level=3].abName ; dataList[id=2060821].levelList[level=4].abName
   (powtórzenie elementu 813 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[EndSkill] [DragonLance] 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [EndSkill], [DragonLance]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ highest Reson., Atk Weight +1\n[BeforeAttack] -2 Base Power for every Cracked Coin (max -8)\n[EndSkill] Gain [DragonLance]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie 4+: waga ataku +1\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[EndSkill] Zyskuje: [DragonLance]
834. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060821].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060821].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2060821].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2060821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 795 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2060821].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2060821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2060821].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2060821].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=2060821].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=2060821].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[EndSkill] [DragonLance] 얻음<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=3].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [EndSkill], [DragonLance]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ highest Reson., Atk Weight +1\n[BeforeAttack] -2 Base Power for every Cracked Coin (max -8)\n[EndSkill] Gain [DragonLance]<style="highlight"></style>
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie 4+: waga ataku +1\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[EndSkill] Zyskuje: [DragonLance]<style="highlight"></style>
840. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2060821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
841. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2060821].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=2060821].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1\n<style="highlight">- 최대 공명 수가 6 이상이면, 위 효과를 대신하여 공격 가중치 +2</style>\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -2 (최대 -8)\n[EndSkill] [DragonLance] 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060821].levelList[level=4].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [BeforeAttack], [EndSkill], [DragonLance]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]; [DragonLance] = 매화첨[埋花櫼] / Flower-burying Wedge [埋花櫼]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 4+ highest Reson., Atk Weight +1\n<style="highlight">- At 6+ highest Reson., Atk Weight +2 instead</style>\n[BeforeAttack] -2 Base Power for every Cracked Coin (max -8)\n[EndSkill] Gain [DragonLance]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Przy najwyższym rezonansie 4+: waga ataku +1\n<style="highlight">- Przy najwyższym rezonansie 6+ zamiast powyższego waga ataku +2</style>\n[BeforeAttack] Moc bazowa -2 za każdą zniszczoną monetę (maks. -8)\n[EndSkill] Zyskuje: [DragonLance]
844. [Pasywka E.G.O — nazwa] 읍루
   źródło: Passive_Ego.json :: dataList[id=2060811].name
   limit: do 40 znaków
   EN: Crying Tears
   PL: Płacz łzami
845. [Pasywka E.G.O — opis] 자신의 공격, 반격 스킬 종료 시 대상이 사망했으면\n- 다음 턴에 [Agility] 2 얻음 (턴 당 1회)\n- 다음 턴에 자신을 포함한 모든 아군에게 해당 스킬의 물리, 죄악 속성의 피해량 증가를 1 부여 (턴 당 1회)\n- 다음 턴에 모든 적에게 [Reduction] 1 부여 (턴 당 1회)\n\n자신 사망시\n- 다음 턴에 모든 아군에게 [ShamrockDamageUp], [PenetrateDamageUp] 1 부여 (턴 당 1회)\n- 다음 턴에 모든 적에게 [Reduction] 1 부여 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2060811].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [Reduction], [ShamrockDamageUp], [PenetrateDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [Reduction] = 공격 위력 감소 / Attack Power Down; [ShamrockDamageUp] = 탐식 피해량 증가 / Gluttony DMG Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: If the target is defeated after this unit's Attack or Counter Skills:\n- Gain 2 [Agility] next turn (once per turn)\n- To all allies, including this unit: next turn, apply 1 DMG Up to the Damage Type & Affinity of the Skill used to activate this effect (once per turn)\n- Inflict 1 [Reduction] to all enemies next turn (once per turn)\n\nWhen this unit dies:\n- Apply 1 [ShamrockDamageUp] and [PenetrateDamageUp] to all allies next turn (once per turn)\n- Inflict 1 [Reduction] to all enemies next turn (once per turn)
   PL: Jeśli po zakończeniu własnej umiejętności ataku lub Kontry cel zginął:\n- Zyskuje na następną turę: [Agility] 2 (1 raz na turę)\n- Nakłada na następną turę na wszystkich sojuszników (wliczając siebie): wzrost obrażeń typu fizycznego i grzechu tej umiejętności 1 (1 raz na turę)\n- Nakłada na następną turę na wszystkich wrogów: [Reduction] 1 (1 raz na turę)\n\nPo śmierci:\n- Nakłada na następną turę na wszystkich sojuszników: [ShamrockDamageUp], [PenetrateDamageUp] 1 (1 raz na turę)\n- Nakłada na następną turę na wszystkich wrogów: [Reduction] 1 (1 raz na turę)
846. [Głos E.G.O [battle_awaken_20608_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20608_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Głos E.G.O [battle_awaken_20608_1] (E.G.O Activation)] 이 몸을 온당히 벌하심에, 기꺼이 죄를 받아들이나이다.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20608_1].dlg
   limit: do 120 znaków
   EN: With solemn grace, I accept this deserved punishment.
   PL: Z pokorą przyjmuję winę i karę, jaką słusznie wymierzasz memu ciału.
848. [Głos E.G.O [battle_awaken_20608_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20608_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Głos E.G.O [battle_awaken_20608_2] (E.G.O Activation)] 상념으로 맑은 하늘 가리고. 이 한몸 바쳐 땅으로 모든 피 쏟아 내리리.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20608_2].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With contemplation, I shall darken the clear skies above;\nwith my sacrifice, I shall exsanguinate my carnal blood upon this earth.
   PL: Zadumą przesłonię czyste niebo;\nofiarując to jedno ciało, wyleję na ziemię całą krew.
850. [Głos E.G.O [battle_erosion_20608_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20608_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Głos E.G.O [battle_erosion_20608_1] (E.G.O Corrosion)] 더럽혀진 몸은 오를 하늘 조차 없다시니… 악하다는 모든 것들아! 나와 영원토록 머물자꾸나!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20608_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The heavens have spoken: this tarnished, filthy body has no skies to rise to… \nOh, all the fell things in this world, remain here with me for eternity!
   PL: Skoro splugawione ciało nie ma nawet nieba, do którego mogłoby wstąpić…\nWszystko, co zwą złem! Pozostańmy razem na wieki!

## E.G.O [20609] To Remain Oneself [宁作吾] (영작오 [宁作吾]) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20609`

852. [Karta E.G.O — nazwa] 영작오 [宁作吾]
   źródło: Egos.json :: dataList[id=20609].name
   limit: do 40 znaków
   EN: To Remain Oneself [宁作吾]
   PL: Wolę Być Sobą
853. [Karta E.G.O — opis] 홍루 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20609].desc
   (powtórzenie elementu 634 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 영작오 [宁作吾]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].name ; dataList[id=2060911].levelList[level=3].name ; dataList[id=2060911].levelList[level=4].name
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
855. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 링
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].abName ; dataList[id=2060911].levelList[level=3].abName ; dataList[id=2060911].levelList[level=4].abName
   limit: do 40 znaków
   EN: Ling
   PL: Ling
856. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음\n[BeforeAttack] [Breath] 위력과 [Breath] 횟수의 합이 5 이상이면, 최종 위력 +1\n[BeforeAttack] [Cianjing]이 있으면, 피해량 +15%\n[BeforeAttack] [SeniorCianjing]이 있으면, 피해량 +27%\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Gain 2 [Breath]\n[BeforeAttack] At 5+ ([Breath] Potency + [Breath] Count), Final Power +1\n[BeforeAttack] If this unit has [Cianjing], deal +15% damage\n[BeforeAttack] If this unit has [SeniorCianjing], deal +27% damage\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [WhenUse] Zyskuje: [Breath] 2\n[BeforeAttack] Jeśli suma mocy [Breath] i licznika [Breath] wynosi co najmniej 5: moc końcowa +1\n[BeforeAttack] Jeśli ma efekt [Cianjing]: obrażenia +15%\n[BeforeAttack] Jeśli ma efekt [SeniorCianjing]: obrażenia +27%\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
857. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력/2)% (최대 15%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +([Breath] Potency / 2)% damage on Critical Hit (max 15%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(moc [Breath] / 2)% (maks. 15%)
858. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 2 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합/2)% (최대 30%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(([Breath] Potency + [Breath] Count) / 2)% damage on Critical Hit (max 30%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +((moc [Breath] + licznik [Breath]) / 2)% (maks. 30%)
859. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=1].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [WhenUse] [Breath] <style="highlight">3</style> 얻음\n[BeforeAttack] [Breath] 위력과 [Breath] 횟수의 합 <style="highlight">5당, 최종 위력 +1 (최대 2)</style>\n[BeforeAttack] [Cianjing]이 있으면, <style="highlight">공격 가중치 +1</style>, 피해량 +15%\n[BeforeAttack] [SeniorCianjing]이 있으면, <style="highlight">공격 가중치 +2</style>, 피해량 +27%\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=3].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Gain <style="highlight">3</style> [Breath]\n[BeforeAttack] <style="highlight">Final Power +1 for every 5 ([Breath] Potency + [Breath] Count) (max 2)</style>\n[BeforeAttack] If this unit has [Cianjing], gain <style="highlight">+1 Atk Weight</style> and deal +15% damage\n[BeforeAttack] If this unit has [SeniorCianjing], gain <style="highlight">+2 Atk Weight</style> and deal +27% damage\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [WhenUse] Zyskuje: [Breath] <style="highlight">3</style>\n[BeforeAttack] Za każde <style="highlight">5 pkt sumy mocy [Breath] i licznika [Breath]: moc końcowa +1 (maks. 2)</style>\n[BeforeAttack] Jeśli ma efekt [Cianjing]: <style="highlight">waga ataku +1</style>, obrażenia +15%\n[BeforeAttack] Jeśli ma efekt [SeniorCianjing]: <style="highlight">waga ataku +2</style>, obrażenia +27%\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
861. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력/2)% (최대 <style="highlight">20%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +([Breath] Potency / 2)% damage on Critical Hit (max <style="highlight">20</style>%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(moc [Breath] / 2)% (maks. <style="highlight">20%</style>)
862. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 2 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합/2)% (최대 <style="highlight">40%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(([Breath] Potency + [Breath] Count) / 2)% damage on Critical Hit (max <style="highlight">40</style>%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +((moc [Breath] + licznik [Breath]) / 2)% (maks. <style="highlight">40%</style>)
863. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">2</style>
864. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [WhenUse] [Breath] <style="highlight">4</style> 얻음\n[BeforeAttack] [Breath] 위력과 [Breath] 횟수의 합 5당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n<style="highlight">[BeforeAttack] [Cianjing], [SeniorCianjing]이 없으면, 이 스킬에서 소모한 E.G.O 자원과 정신력을 절반만큼 돌려받음 (소수점 <noparse>버림</noparse>. 이 효과는 각성 스킬 사용 시 침식되는 경우에도 적용됨)</style>\n[BeforeAttack] [Cianjing]이 있으면, 공격 가중치 +1, 피해량 <style="highlight">+25%</style>\n[BeforeAttack] [SeniorCianjing]이 있으면, 공격 가중치 +2, 피해량 <style="highlight">+45%</style>\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=4].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [WhenUse] Gain <style="highlight">4</style> [Breath]\n[BeforeAttack] Final Power +1 for every 5 ([Breath] Potency + [Breath] Count) (max <style="highlight">3</style>)\n<style="highlight">[BeforeAttack] If this unit does not have [Cianjing] or [SeniorCianjing], recuperate half of E.G.O resources and SP consumed by this Skill (rounded down; this effect applies to Corrosion Skill as well if it activated due to the "To Corrode" probability when using the Awakening Skill)</style>\n[BeforeAttack] If this unit has [Cianjing], gain +1 Atk Weight and deal +<style="highlight">25</style>% damage\n[BeforeAttack] If this unit has [SeniorCianjing], gain +2 Atk Weight and deal +<style="highlight">45</style>% damage\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [WhenUse] Zyskuje: [Breath] <style="highlight">4</style>\n[BeforeAttack] Za każde 5 pkt sumy mocy [Breath] i licznika [Breath]: moc końcowa +1 (maks. <style="highlight">3</style>)\n<style="highlight">[BeforeAttack] Bez efektów [Cianjing], [SeniorCianjing] odzyskuje połowę zasobów E.G.O i Poczytalności zużytych na tę umiejętność (z zaokrągleniem <noparse>w dół</noparse>. Działa też, gdy przy użyciu umiejętności przebudzenia nastąpi korozja)</style>\n[BeforeAttack] Jeśli ma efekt [Cianjing]: waga ataku +1, obrażenia <style="highlight">+25%</style>\n[BeforeAttack] Jeśli ma efekt [SeniorCianjing]: waga ataku +2, obrażenia <style="highlight">+45%</style>\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
865. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +(<style="highlight">[Breath] 위력</style>)% (최대 20%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +(<style="highlight">[Breath] Potency</style>)% damage on Critical Hit (max 20%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(<style="highlight">moc [Breath]</style>)% (maks. 20%)
866. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +(<style="highlight">[Breath] 위력과 [Breath] 횟수의 합</style>)% (최대 40%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(<style="highlight">[Breath] Potency + [Breath] Count</style>)% damage on Critical Hit (max 40%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +(<style="highlight">moc [Breath] + licznik [Breath]</style>)% (maks. 40%)
867. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060911].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">3</style>
868. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 영작오 [宁作吾]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].name ; dataList[id=2060921].levelList[level=3].name ; dataList[id=2060921].levelList[level=4].name
   (powtórzenie elementu 852 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 링
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].abName ; dataList[id=2060921].levelList[level=3].abName ; dataList[id=2060921].levelList[level=4].abName
   (powtórzenie elementu 855 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 2 증가\n[BeforeAttack] [Cianjing] 또는 [SeniorCianjing]이 있으면, 코인 위력 +1\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[BeforeAttack] If this unit has [Cianjing] or [SeniorCianjing], Coin Power +1\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Zyskuje: [Breath] 2, [Breath] (licznik +2)\n[BeforeAttack] Jeśli ma efekt [Cianjing] lub [SeniorCianjing]: moc monety +1\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
871. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
872. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 입힌 피해량의 10%만큼 오만 피해를 줌 (최대 10)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 10% of the damage dealt (max 10)
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 10% zadanych obrażeń (maks. 10)
873. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 입힌 피해량의 15%만큼 오만 피해를 줌 (최대 15)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 15% of the damage dealt (max 15)
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 15% zadanych obrażeń (maks. 15)
875. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 2 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력/2)% (최대 20%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +([Breath] Potency / 2)% damage on Critical Hit (max 20%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(moc [Breath] / 2)% (maks. 20%)
877. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 3 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합/2)% (최대 40%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(([Breath] Potency + [Breath] Count) / 2)% damage on Critical Hit (max 40%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +((moc [Breath] + licznik [Breath]) / 2)% (maks. 40%)
878. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
879. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 입힌 피해량의 25%만큼 오만 피해를 줌 (최대 25)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 25% of the damage dealt (max 25)
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 25% zadanych obrażeń (maks. 25)
880. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] [Breath] <style="highlight">3</style> 얻음, [Breath] 횟수 <style="highlight">3</style> 증가\n[BeforeAttack] [Cianjing] 또는 [SeniorCianjing]이 있으면, <style="highlight">공격 가중치 +1, 기본 위력 +1</style>, 코인 위력 +1\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Gain <style="highlight">3</style> [Breath] and +<style="highlight">3</style> [Breath] Count\n[BeforeAttack] If this unit has [Cianjing] or [SeniorCianjing], <style="highlight">gain +1 Atk Weight, Base Power +1</style>, and Coin Power +1\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Zyskuje: [Breath] <style="highlight">3</style>, [Breath] (licznik +<style="highlight">3</style>)\n[BeforeAttack] Jeśli ma efekt [Cianjing] lub [SeniorCianjing]: <style="highlight">waga ataku +1, moc bazowa +1</style>, moc monety +1\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
881. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060921].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 입힌 피해량의 10%만큼 오만 피해를 줌 (최대 10)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2060921].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 10% of the damage dealt (max 10)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 10% zadanych obrażeń (maks. 10)<style="highlight"></style>
883. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2060921].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 입힌 피해량의 15%만큼 오만 피해를 줌 (최대 15)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2060921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 15% of the damage dealt (max 15)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 15% zadanych obrażeń (maks. 15)<style="highlight"></style>
885. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2060921].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
886. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 2 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력/2)% (최대 <style="highlight">30%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +([Breath] Potency / 2)% damage on Critical Hit (max <style="highlight">30</style>%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(moc [Breath] / 2)% (maks. <style="highlight">30%</style>)
887. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 3 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +([Breath] 위력과 [Breath] 횟수의 합/2)% (최대 <style="highlight">60%</style>)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(([Breath] Potency + [Breath] Count) / 2)% damage on Critical Hit (max <style="highlight">60</style>%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +((moc [Breath] + licznik [Breath]) / 2)% (maks. <style="highlight">60%</style>)
888. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 863 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 입힌 피해량의 25%만큼 오만 피해를 줌 (최대 25)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=3].coinlist[#2].coindescs[#4].desc ; dataList[id=2060921].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage by 25% of the damage dealt (max 25)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 25% zadanych obrażeń (maks. 25)<style="highlight"></style>
890. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse] [Breath] <style="highlight">4</style> 얻음, [Breath] 횟수 <style="highlight">4</style> 증가\n[BeforeAttack] [Cianjing] 또는 [SeniorCianjing]이 있으면, 공격 가중치 <style="highlight">+2</style>, 기본 위력 <style="highlight">+2</style>, 코인 위력 <style="highlight">+2</style>\n[EndSkill] [Cianjing] 5 얻음\n- [Cianjing] 또는 [SeniorCianjing]이 있으면, 전부 소모하고 [SeniorCianjing] 5 얻음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [WhenUse], [Breath], [BeforeAttack], [Cianjing], [SeniorCianjing], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Gain <style="highlight">4</style> [Breath] and +<style="highlight">4</style> [Breath] Count\n[BeforeAttack] If this unit has [Cianjing] or [SeniorCianjing], gain +<style="highlight">2</style> Atk Weight, Base Power +<style="highlight">2</style>, and Coin Power +<style="highlight">2</style>\n[EndSkill] Gain 5 [Cianjing]\n- If this unit has [Cianjing] or [SeniorCianjing], consume all of it and gain 5 [SeniorCianjing]
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Zyskuje: [Breath] <style="highlight">4</style>, [Breath] (licznik +<style="highlight">4</style>)\n[BeforeAttack] Jeśli ma efekt [Cianjing] lub [SeniorCianjing]: waga ataku <style="highlight">+2</style>, moc bazowa <style="highlight">+2</style>, moc monety <style="highlight">+2</style>\n[EndSkill] Zyskuje: [Cianjing] 5\n- Jeśli ma efekt [Cianjing] lub [SeniorCianjing], zużywa całość i zyskuje: [SeniorCianjing] 5
891. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 2 — opis] [Cianjing]이 있으면, 크리티컬 피해량 +(<style="highlight">[Breath] 위력</style>)% (최대 30%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Cianjing], [Breath]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [Cianjing], deal +(<style="highlight">[Breath] Potency</style>)% damage on Critical Hit (max 30%)
   PL: Jeśli ma efekt [Cianjing]: obrażenia krytyczne +(<style="highlight">moc [Breath]</style>)% (maks. 30%)
892. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 3 — opis] [SeniorCianjing]이 있으면, 크리티컬 피해량 +(<style="highlight">[Breath] 위력과 [Breath] 횟수의 합</style>)% (최대 60%)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SeniorCianjing], [Breath]
   znaczenie tagów: [SeniorCianjing] = 상급 시엔징 / Higher Thunderer; [Breath] = 호흡 / Poise
   EN: If this unit has [SeniorCianjing], deal +(<style="highlight">[Breath] Potency + [Breath] Count</style>)% damage on Critical Hit (max 60%)
   PL: Jeśli ma efekt [SeniorCianjing]: obrażenia krytyczne +(<style="highlight">moc [Breath] + licznik [Breath]</style>)% (maks. 60%)
893. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [Sinking] 2 부여, <style="highlight">[Sinking] 횟수 2 증가</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060921].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] <style="highlight">and +2 [Sinking] Count</style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2, <style="highlight">[Sinking] (licznik +2)</style>
894. [Pasywka E.G.O — nazwa] 시를 쓰고 술에 취하다
   źródło: Passive_Ego.json :: dataList[id=2060911].name
   limit: do 40 znaków
   EN: So is Writ, an Ode to Wine
   PL: Pisać wiersze i upijać się winem
895. [Pasywka E.G.O — opis] 턴 종료 시, 영작오 홍루 사용 시 소모되는 E.G.O 자원(나태, 우울, 오만) 중 가장 적게 보유한 E.G.O 자원 1개를 얻음\n\n이번 전투에서 [Cianjing], [SeniorCianjing]이 감소 또는 소모된 수치 1당 피해량 +1% (최대 15%)
   źródło: Passive_Ego.json :: dataList[id=2060911].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Cianjing], [SeniorCianjing]
   znaczenie tagów: [Cianjing] = 시엔징 / Thunderer; [SeniorCianjing] = 상급 시엔징 / Higher Thunderer
   EN: Turn End: among the E.G.O resources consumed to use To Remain Oneself Hong Lu(Sloth, Gloom, Pride), gain 1 E.G.O resource of the least-owned Affinity.\n\nDeal +1% damage for every [Cianjing] or [SeniorCianjing] Stack lost or consumed in this Encounter (max 15%)
   PL: Na koniec tury zyskuje 1 zasób E.G.O tego z typów zużywanych przez E.G.O Wolę Być Sobą Hong Lu (Lenistwo, Przygnębienie, Pycha), którego ma najmniej\n\nObrażenia +1% za każdy utracony lub zużyty w tej walce punkt efektów [Cianjing], [SeniorCianjing] (maks. 15%)
896. [Pasywka E.G.O — podsumowanie] 턴 종료 시 E.G.O 자원 얻음\n시엔징, 상급 시엔징 감소 또는 소모 수치만큼 피해량 증가
   źródło: Passive_Ego.json :: dataList[id=2060911].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: gain E.G.O resources\nDeal more damage based on how much Thunderer or Higher Thunderer was lost or consumed
   PL: Na koniec tury zyskuje zasoby E.G.O\nObrażenia rosną o tyle, o ile zmalała lub została zużyta wartość efektów Thunderer i Wyższy Thunderer
897. [Głos E.G.O [battle_awaken_20609_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20609_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Głos E.G.O [battle_awaken_20609_1] (E.G.O Activation)] 흐릿한 등화, 곱게 접은 종이에 번졌으니, 시구의 한 획, 용이 되어 빈 벼루에 남았구나.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20609_1].dlg
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Faint lamplight spreads over the neatly folded paper;\na poem's brushstroke becomes a loong atop a dry inkstone.
   PL: Mdłe światło lampy rozlało się po starannie złożonym papierze;\njedna kreska wiersza została smokiem na pustym kamieniu do tuszu.
899. [Głos E.G.O [battle_erosion_20609_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20609_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Głos E.G.O [battle_erosion_20609_1] (E.G.O Corrosion)] 숨결 하나에 푸르른 창공 허물어지니.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20609_1].dlg
   limit: do 120 znaków
   EN: A singular breath brings down the blue sky;
   PL: Jeden oddech burzy błękitny nieboskłon.
901. [Głos E.G.O [battle_erosion_20609_2] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20609_2].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
902. [Głos E.G.O [battle_erosion_20609_2] (E.G.O Corrosion)] 하나 된 잔향이 만종을 울릴지어다!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20609_2].dlg
   limit: do 120 znaków
   EN: The fused reverberation shall resonate the bells of gloaming!
   PL: Zlany w jedno pogłos niech uderzy w wieczorny dzwon!

## E.G.O [20610] Repudiation (거절선포) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20610`

903. [Karta E.G.O — nazwa] 거절선포
   źródło: Egos.json :: dataList[id=20610].name
   limit: do 40 znaków
   EN: Repudiation
   PL: Odrzucenie
904. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20610].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
905. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 거절선포
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=1].name ; dataList[id=2061011].levelList[level=3].name ; dataList[id=2061011].levelList[level=4].name
   (powtórzenie elementu 903 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 메트로폴라리스의 주민
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=1].abName ; dataList[id=2061011].levelList[level=3].abName ; dataList[id=2061011].levelList[level=4].abName
   limit: do 40 znaków
   EN: Resident of Metropolaris
   PL: Mieszkaniec Metropolaris
907. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 자신의 [Charge] 횟수 1 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 6까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 5 부여 (최대 5명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [ChargeForceField]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: [BeforeAttack] Gain +1 [Charge] Count\n[BeforeAttack] Consume up to 6 [Charge] Count on self; then, apply 5 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max 5 units; rounded down)
   PL: [BeforeAttack] Zyskuje: [Charge] (licznik +1)\n[BeforeAttack] Zużywa do 6 licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 5 (maks. 5 osób, w dół)
908. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2061011].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2061011].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)
909. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] <style="highlight">[WhenUse] 자신의 [Charge] 위력만큼 <noparse>합 위력 증가</noparse> (최대 2)</style>\n[BeforeAttack] 자신의 [Charge] 횟수 <style="highlight">3</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 <style="highlight">8</style>까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 5 부여 (최대 <style="highlight">6</style>명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=3].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, <noparse>, </noparse>, </style>, \n, [WhenUse], [Charge], [BeforeAttack], [ChargeForceField]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: <style="highlight">[WhenUse] Gain Clash Power equal to [Charge] Potency on self (max 2)</style>\n[BeforeAttack] Gain +<style="highlight">3</style> [Charge] Count\n[BeforeAttack] Consume up to <style="highlight">8</style> [Charge] Count on self; then, apply 5 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max <style="highlight">6</style> units; rounded down)
   PL: <style="highlight">[WhenUse] <noparse>Siła starcia rośnie</noparse> o moc efektu [Charge] na sobie (maks. 2)</style>\n[BeforeAttack] Zyskuje: [Charge] (licznik +<style="highlight">3</style>)\n[BeforeAttack] Zużywa do <style="highlight">8</style> licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 5 (maks. <style="highlight">6</style> osób, w dół)
910. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [PhotoElectricity] 1 부여</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PhotoElectricity]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [PhotoElectricity]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [PhotoElectricity] 1</style>
911. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [WhenUse] 자신의 [Charge] 위력만큼 <noparse>합 위력 증가</noparse> (최대 <style="highlight">3</style>)\n[BeforeAttack] 자신의 [Charge] 횟수 <style="highlight">5</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 <style="highlight">10</style>까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 5 부여 (최대 <style="highlight">7</style>명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [WhenUse], [Charge], [BeforeAttack], [ChargeForceField]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: [WhenUse] Gain Clash Power equal to [Charge] Potency on self (max <style="highlight">3</style>)\n[BeforeAttack] Gain +<style="highlight">5</style> [Charge] Count\n[BeforeAttack] Consume up to <style="highlight">10</style> [Charge] Count on self; then, apply 5 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max <style="highlight">7</style> units; rounded down)
   PL: [WhenUse] <noparse>Siła starcia rośnie</noparse> o moc efektu [Charge] na sobie (maks. <style="highlight">3</style>)\n[BeforeAttack] Zyskuje: [Charge] (licznik +<style="highlight">5</style>)\n[BeforeAttack] Zużywa do <style="highlight">10</style> licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 5 (maks. <style="highlight">7</style> osób, w dół)
912. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [PhotoElectricity] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061011].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PhotoElectricity]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [PhotoElectricity]
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] <style="highlight">2</style>
913. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 거절선포
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].name ; dataList[id=2061021].levelList[level=3].name ; dataList[id=2061021].levelList[level=4].name
   (powtórzenie elementu 903 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 메트로폴라리스의 주민
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].abName ; dataList[id=2061021].levelList[level=3].abName ; dataList[id=2061021].levelList[level=4].abName
   (powtórzenie elementu 906 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n보호막을 보유한 대상에게 가하는 피해량 +15%\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -6 (최대 -12)\n[BeforeAttack] 자신의 [Charge] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 6까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 7 부여 (최대 5명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge], [ChargeForceField]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: [CantIdentify]\nTargets randomly\nDeal +15% damage against targets that have Shield\n[BeforeAttack] Base Power -6 for every Cracked Coin (max -12)\n[BeforeAttack] Gain +3 [Charge] Count\n[BeforeAttack] Consume up to 6 [Charge] Count; then, apply 7 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max 5 units; rounded down)
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia zadawane celom z Tarczą +15%\n[BeforeAttack] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)\n[BeforeAttack] Zyskuje: [Charge] (licznik +3)\n[BeforeAttack] Zużywa do 6 licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 7 (maks. 5 osób, w dół)
916. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2061021].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2061021].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2061021].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2061021].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 908 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2061021].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2061021].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 2, efekt 2 — opis] [OnStartCoin] 자신의 [Charge] 횟수를 최대 10까지 소모하고, 소모한 수치만큼 이 코인의 <noparse>최종 위력 증가</noparse>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2061021].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2061021].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, [OnStartCoin], [Charge]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Charge] = 충전 / Charge
   EN: [OnStartCoin] Consume up to 10 [Charge] Count; then, this Coin gains Final Power equal to Count consumed
   PL: [OnStartCoin] Zużywa licznik [Charge] (maks. 10); <noparse>moc końcowa tej monety rośnie</noparse> o zużytą wartość
920. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n보호막을 보유한 대상에게 가하는 피해량 +<style="highlight">20</style>%\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -6 (최대 -12)\n<style="highlight">[BeforeAttack] 자신의 [Charge] 위력만큼 <noparse>최종 위력 증가</noparse> (최대 2)</style>\n[BeforeAttack] 자신의 [Charge] 횟수 <style="highlight">4</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 <style="highlight">8</style>까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 7 부여 (최대 <style="highlight">6</style>명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [CantIdentify], [BeforeAttack], [Charge], [ChargeForceField]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: [CantIdentify]\nTargets randomly\nDeal +<style="highlight">20</style>% damage against targets that have Shield\n[BeforeAttack] Base Power -6 for every Cracked Coin (max -12)\n<style="highlight">[BeforeAttack] Gain Final Power equal to [Charge] Potency on self (max 2)</style>\n[BeforeAttack] Gain +<style="highlight">4</style> [Charge] Count\n[BeforeAttack] Consume up to <style="highlight">8</style> [Charge] Count on self; then, apply 7 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max <style="highlight">6</style> units; rounded down)
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia zadawane celom z Tarczą +<style="highlight">20</style>%\n[BeforeAttack] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)\n<style="highlight">[BeforeAttack] <noparse>Moc końcowa rośnie</noparse> o moc efektu [Charge] na sobie (maks. 2)</style>\n[BeforeAttack] Zyskuje: [Charge] (licznik +<style="highlight">4</style>)\n[BeforeAttack] Zużywa do <style="highlight">8</style> licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 7 (maks. <style="highlight">6</style> osób, w dół)
921. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] [PhotoElectricity] 1 부여</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=3].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 910 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
922. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n보호막을 보유한 대상에게 가하는 피해량 +<style="highlight">25</style>%\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -6 (최대 -12)\n[BeforeAttack] 자신의 [Charge] 위력만큼 <noparse>최종 위력 증가</noparse> (최대 <style="highlight">3</style>)\n[BeforeAttack] 자신의 [Charge] 횟수 <style="highlight">5</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 최대 <style="highlight">10</style>까지 소모하고, 자신과 자신을 제외한 무작위 아군 (1 + 소모한 [Charge] 횟수/2)명에게 [ChargeForceField] 7 부여 (최대 <style="highlight">7</style>명, 소수점 버림)
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [CantIdentify], [BeforeAttack], [Charge], [ChargeForceField]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: [CantIdentify]\nTargets randomly\nDeal +<style="highlight">25</style>% damage against targets that have Shield\n[BeforeAttack] Base Power -6 for every Cracked Coin (max -12)\n[BeforeAttack] Gain Final Power equal to [Charge] Potency on self (max <style="highlight">3</style>)\n[BeforeAttack] Gain +<style="highlight">5</style> [Charge] Count\n[BeforeAttack] Consume up to <style="highlight">10</style> [Charge] Count on self; then, apply 7 [ChargeForceField] on self and on (1 + ([Charge] Count consumed / 2)) random other allies (max <style="highlight">7</style> units; rounded down)
   PL: [CantIdentify]\nAtakuje losowy cel\nObrażenia zadawane celom z Tarczą +<style="highlight">25</style>%\n[BeforeAttack] Moc bazowa -6 za każdą zniszczoną monetę (maks. -12)\n[BeforeAttack] <noparse>Moc końcowa rośnie</noparse> o moc efektu [Charge] na sobie (maks. <style="highlight">3</style>)\n[BeforeAttack] Zyskuje: [Charge] (licznik +<style="highlight">5</style>)\n[BeforeAttack] Zużywa do <style="highlight">10</style> licznika [Charge] i nakłada na siebie i (1 + zużyty licznik [Charge] / 2) losowych sojuszników: [ChargeForceField] 7 (maks. <style="highlight">7</style> osób, w dół)
923. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [PhotoElectricity] <style="highlight">2</style> 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061021].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 912 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Pasywka E.G.O — nazwa] 아무도 상처 받지 않는 도시
   źródło: Passive_Ego.json :: dataList[id=2061011].name
   limit: do 60 znaków
   EN: The City Where No One Can Hurt Another
   PL: Miasto, w którym nikt nikogo nie skrzywdzi
925. [Pasywka E.G.O — opis] [Charge] 횟수 최대치 +5\n\n[Charge] 횟수 또는 특수 [Charge]을 소모하는 스킬 3(E.G.O 스킬 제외)의 피해량 +10%\n\n턴 종료 시 이번 턴에 피격되지 않았으면, 정신력 4 회복\n- 자신이 빼기 코인 기본 공격 스킬을 2개 이상 보유했으면, 대신 정신력 4 감소 (이 효과로 정신력이 -40 미만이 되지 않음)
   źródło: Passive_Ego.json :: dataList[id=2061011].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Max [Charge] Count +5\n\nSkill 3 (except E.G.O Skills) that consume [Charge] Count or Unique [Charge] deals +10% damage\n\nTurn End: If this unit was not hit this turn, heal 4 SP\n- If this unit has 2+ Minus Coin Base Attack Skills, lose 4 SP instead (this effect cannot reduce this unit's SP below -40)
   PL: Maks. licznik [Charge] +5\n\nObrażenia umiejętności 3 (bez E.G.O) zużywających licznik [Charge] lub specjalny [Charge] +10%\n\nNa koniec tury, jeśli w tej turze nie było przyjętych ciosów, odzyskuje 4 pkt Poczytalności\n- Jeśli ma co najmniej 2 bazowe umiejętności ataku z monetami ujemnymi, zamiast tego traci 4 pkt Poczytalności (ten efekt nie obniża Poczytalności poniżej -40)
926. [Głos E.G.O [battle_awaken_20610_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Głos E.G.O [battle_awaken_20610_1] (E.G.O Activation)] 당신도 언젠가 그리워질 거예요. 우리의 세상이. 아─ 아아─!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someday, you'll find yourself longing for it too...\nthe world that was ours. Ah—Aah—!
   PL: I ty kiedyś zatęsknisz.\nZa naszym światem. Aaa… Aaach…!
928. [Głos E.G.O [battle_awaken_20610_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
929. [Głos E.G.O [battle_awaken_20610_2] (E.G.O Activation)] 당신도 언젠가 그리워질 거예요. 우리의 세상이.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Someday, you'll find yourself longing for it too...\nthe world that was ours.
   PL: I ty kiedyś zatęsknisz.\nZa naszym światem.
930. [Głos E.G.O [battle_awaken_20610_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Głos E.G.O [battle_awaken_20610_3] (E.G.O Activation)] 아─
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_3].dlg
   limit: do 120 znaków
   EN: Aa—
   PL: Aaa…
932. [Głos E.G.O [battle_awaken_20610_4] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_4].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Głos E.G.O [battle_awaken_20610_4] (E.G.O Activation)] 아아─!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_4].dlg
   limit: do 120 znaków
   EN: Aah—!
   PL: Aaach…!
934. [Głos E.G.O [battle_awaken_20610_3-01] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_3-01].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Głos E.G.O [battle_awaken_20610_3-01] (E.G.O Activation)] 아─
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_3-01].dlg
   (powtórzenie elementu 931 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Głos E.G.O [battle_awaken_20610_4-01] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_4-01].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
937. [Głos E.G.O [battle_awaken_20610_4-01] (E.G.O Activation)] 아아─!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20610_4-01].dlg
   (powtórzenie elementu 933 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Głos E.G.O [battle_erosion_20610_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20610_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
939. [Głos E.G.O [battle_erosion_20610_1] (E.G.O Corrosion)] 안 돼! 안 돼! 안 돼! 다가오지마, 내게 손을 내밀지 마!!
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20610_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No! No, no! Stay away from me!\nDon't reach your hand out to me!!
   PL: Nie! Nie! Nie! Nie zbliżaj się,\nnie wyciągaj do mnie ręki!!

## E.G.O [20611] The Sword Sharpened with Tears (눈물로 벼려낸 검) — Hong Lu
- postać: Hong Lu (홍루) · ID E.G.O: `20611`

940. [Karta E.G.O — nazwa] 눈물로 벼려낸 검
   źródło: Egos.json :: dataList[id=20611].name
   limit: do 50 znaków
   EN: The Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami
941. [Karta E.G.O — opis] 홍루의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20611].desc
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=1].name ; dataList[id=2061111].levelList[level=3].name ; dataList[id=2061111].levelList[level=4].name
   (powtórzenie elementu 940 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 절망의 기사
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=1].abName ; dataList[id=2061111].levelList[level=3].abName ; dataList[id=2061111].levelList[level=4].abName
   limit: do 40 znaków
   EN: The Knight of Despair
   PL: Rycerz Rozpaczy
944. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [CantChangeTarget]\n[SupportAlly]\n자신의 [DespairKnightEGOSword] 1당 피해량 +20%\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 20당 피해량 +1%\n[BeforeAttack] 대상이 적이면, 공격 가중치 +2\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 자신의 [DespairKnightEGOMind]가 999면, 전부 소모하여 다음 턴에 [CriticalDamageUp] 1 얻음\n\n[EndSkill] [DespairKnightEGOSword] 1 얻음\n[EndSkill] [DespairKnightEGOMind] 100 얻음\n\n[EndSkill] 대상이 아군이면,\n- [PersonalityBreath] 또는 [PersonalityCharge]이면, [AttackDmgUp] 2 부여\n- [Breath] 위력 5 부여\n- 대상의 [Breath] 횟수 3 증가\n- 대상의 [Charge] 횟수 6 증가\n- 자신의 최대 체력의 20%만큼 보호막을 부여\n- [DespairKnightEGOProtect] 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=1].desc
   limit: do 1030 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [SupportAlly], [DespairKnightEGOSword], [BeforeAttack], [DespairKnightEGOMind], [Breath], [Charge], [CriticalDamageUp], [EndSkill], [PersonalityBreath], [PersonalityCharge], [AttackDmgUp], [DespairKnightEGOProtect]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up …
   EN: [CantChangeTarget]\n[SupportAlly]\nDeal +20% damage for every [DespairKnightEGOSword] on self\n[BeforeAttack] Deal +1% damage for every 20 [DespairKnightEGOMind] on self\n[BeforeAttack] If target is an enemy, Atk Weight +2\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] At 999 [DespairKnightEGOMind], consume all [DespairKnightEGOMind] Stacks to gain 1 [CriticalDamageUp] next turn\n\n[EndSkill] Gain 1 [DespairKnightEGOSword]\n[EndSkill] Gain 100 [DespairKnightEGOMind]\n\n[EndSkill] If target is an ally:\n- If target is [PersonalityBreath] or [PersonalityCharge] Identity, apply 2 [AttackDmgUp]\n- Apply 5 [Breath] Potency\n- Apply +3 [Breath] Count on target\n- Apply +6 [Charge] Count on target\n- Apply Shield equal to 20% of this unit's max HP\n- Apply [DespairKnightEGOProtect]
   PL: [CantChangeTarget]\n[SupportAlly]\nObrażenia +20% za każdy punkt efektu [DespairKnightEGOSword] na sobie\n[BeforeAttack] Obrażenia +1% za każde 20 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Jeśli cel to wróg: waga ataku +2\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Jeśli [DespairKnightEGOMind] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [CriticalDamageUp] 1\n\n[EndSkill] Zyskuje: [DespairKnightEGOSword] 1\n[EndSkill] Zyskuje: [DespairKnightEGOMind] 100\n\n[EndSkill] Jeśli cel to sojusznik:\n- Jeśli to [PersonalityBreath] lub [PersonalityCharge], nakłada: [AttackDmgUp] 2\n- Nakłada: [Breath] (moc 5)\n- Nakłada na cel: [Breath] (licznik +3)\n- Nakłada na cel: [Charge] (licznik +6)\n- Nakłada Tarczę równą 20% własnych maks. HP\n- Nakłada: [DespairKnightEGOProtect]
945. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [CantChangeTarget]\n[SupportAlly]\n자신의 [DespairKnightEGOSword] 1당 피해량 +<style="highlight">30</style>%\n<style="highlight">이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30% (집중 전투면, 부위로 판정)</style>\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 20당 피해량 +1%\n[BeforeAttack] 대상이 적이면, 공격 가중치 +2\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 자신의 [DespairKnightEGOMind]가 999면, 전부 소모하여 다음 턴에 [CriticalDamageUp] 1 얻음\n\n[EndSkill] [DespairKnightEGOSword] 1 얻음\n[EndSkill] [DespairKnightEGOMind] 100 얻음\n\n[EndSkill] 대상이 아군이면,\n- [PersonalityBreath] 또는 [PersonalityCharge]이면, [AttackDmgUp] 2 부여\n- [Breath] 위력 5 부여\n- 대상의 [Breath] 횟수 3 증가\n- 대상의 [Charge] 횟수 6 증가\n- 자신의 최대 체력의 20%만큼 보호막을 부여\n- [DespairKnightEGOProtect] 부여\n<style="highlight">- 자신과 대상의 정신력 15 회복</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=3].desc
   limit: do 1210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [DespairKnightEGOSword], [BeforeAttack], [DespairKnightEGOMind], [Breath], [Charge], [CriticalDamageUp], [EndSkill], [PersonalityBreath], [PersonalityCharge], [AttackDmgUp], [DespairKnightEGOProtect]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up …
   EN: [CantChangeTarget]\n[SupportAlly]\nDeal +<style="highlight">30</style>% damage for every [DespairKnightEGOSword] on self\n<style="highlight">Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)</style>\n[BeforeAttack] Deal +1% damage for every 20 [DespairKnightEGOMind] on self\n[BeforeAttack] If target is an enemy, Atk Weight +2\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] At 999 [DespairKnightEGOMind], consume all [DespairKnightEGOMind] Stacks to gain 1 [CriticalDamageUp] next turn\n\n[EndSkill] Gain 1 [DespairKnightEGOSword]\n[EndSkill] Gain 100 [DespairKnightEGOMind]\n\n[EndSkill] If target is an ally:\n- If target is [PersonalityBreath] or [PersonalityCharge] Identity, apply 2 [AttackDmgUp]\n- Apply 5 [Breath] Potency\n- Apply +3 [Breath] Count on target\n- Apply +6 [Charge] Count on target\n- Apply Shield equal to 20% of this unit's max HP\n- Apply [DespairKnightEGOProtect]\n<style="highlight">- Heal 15 SP on target and self</style>
   PL: [CantChangeTarget]\n[SupportAlly]\nObrażenia +<style="highlight">30</style>% za każdy punkt efektu [DespairKnightEGOSword] na sobie\n<style="highlight">Obrażenia +30% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)</style>\n[BeforeAttack] Obrażenia +1% za każde 20 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Jeśli cel to wróg: waga ataku +2\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Jeśli [DespairKnightEGOMind] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [CriticalDamageUp] 1\n\n[EndSkill] Zyskuje: [DespairKnightEGOSword] 1\n[EndSkill] Zyskuje: [DespairKnightEGOMind] 100\n\n[EndSkill] Jeśli cel to sojusznik:\n- Jeśli to [PersonalityBreath] lub [PersonalityCharge], nakłada: [AttackDmgUp] 2\n- Nakłada: [Breath] (moc 5)\n- Nakłada na cel: [Breath] (licznik +3)\n- Nakłada na cel: [Charge] (licznik +6)\n- Nakłada Tarczę równą 20% własnych maks. HP\n- Nakłada: [DespairKnightEGOProtect]\n<style="highlight">- Ta jednostka i cel odzyskują 15 pkt Poczytalności</style>
948. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2061111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
949. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2061111].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [CantChangeTarget]\n[SupportAlly]\n자신의 [DespairKnightEGOSword] 1당 피해량 +<style="highlight">50</style>%\n이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">50</style>% (집중 전투면, 부위로 판정)\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 20당 피해량 +1%\n[BeforeAttack] 대상이 적이면, 공격 가중치 +2\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 자신의 [DespairKnightEGOMind]가 999면, 전부 소모하여 다음 턴에 [CriticalDamageUp] 1 얻음\n\n[EndSkill] [DespairKnightEGOSword] 1 얻음\n[EndSkill] [DespairKnightEGOMind] 100 얻음\n\n[EndSkill] 대상이 아군이면,\n- [PersonalityBreath] 또는 [PersonalityCharge]이면, [AttackDmgUp] 2 부여\n- [Breath] 위력 5 부여\n- 대상의 [Breath] 횟수 3 증가\n- 대상의 [Charge] 횟수 6 증가\n- 자신의 최대 체력의 20%만큼 보호막을 부여\n- [DespairKnightEGOProtect] 부여\n- 자신과 대상의 정신력 15 회복\n<style="highlight">- 대상이 보유한 해제 가능한 부정적인 효과 중 무작위 1개 제거</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=4].desc
   limit: do 1280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [DespairKnightEGOSword], [BeforeAttack], [DespairKnightEGOMind], [Breath], [Charge], [CriticalDamageUp], [EndSkill], [PersonalityBreath], [PersonalityCharge], [AttackDmgUp], [DespairKnightEGOProtect]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up …
   EN: [CantChangeTarget]\n[SupportAlly]\nDeal +<style="highlight">50</style>% damage for every [DespairKnightEGOSword] on self\nDeal +<style="highlight">50</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[BeforeAttack] Deal +1% damage for every 20 [DespairKnightEGOMind] on self\n[BeforeAttack] If target is an enemy, Atk Weight +2\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] At 999 [DespairKnightEGOMind], consume all [DespairKnightEGOMind] Stacks to gain 1 [CriticalDamageUp] next turn\n\n[EndSkill] Gain 1 [DespairKnightEGOSword]\n[EndSkill] Gain 100 [DespairKnightEGOMind]\n\n[EndSkill] If target is an ally:\n- If target is [PersonalityBreath] or [PersonalityCharge] Identity, apply 2 [AttackDmgUp]\n- Apply 5 [Breath] Potency\n- Apply +3 [Breath] Count on target\n- Apply +6 [Charge] Count on target\n- Apply Shield equal to 20% of this unit's max HP\n- Apply [DespairKnightEGOProtect]\n- Heal 15 SP on target and self\n<style="highlight">- Remove 1 random removable negative effect applied on target</style>
   PL: [CantChangeTarget]\n[SupportAlly]\nObrażenia +<style="highlight">50</style>% za każdy punkt efektu [DespairKnightEGOSword] na sobie\nObrażenia +<style="highlight">50</style>% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)\n[BeforeAttack] Obrażenia +1% za każde 20 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Jeśli cel to wróg: waga ataku +2\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Jeśli [DespairKnightEGOMind] na sobie wynosi 999, zużywa całość i zyskuje na następną turę: [CriticalDamageUp] 1\n\n[EndSkill] Zyskuje: [DespairKnightEGOSword] 1\n[EndSkill] Zyskuje: [DespairKnightEGOMind] 100\n\n[EndSkill] Jeśli cel to sojusznik:\n- Jeśli to [PersonalityBreath] lub [PersonalityCharge], nakłada: [AttackDmgUp] 2\n- Nakłada: [Breath] (moc 5)\n- Nakłada na cel: [Breath] (licznik +3)\n- Nakłada na cel: [Charge] (licznik +6)\n- Nakłada Tarczę równą 20% własnych maks. HP\n- Nakłada: [DespairKnightEGOProtect]\n- Ta jednostka i cel odzyskują 15 pkt Poczytalności\n<style="highlight">- Usuwa z celu 1 losowy, możliwy do usunięcia negatywny efekt</style>
951. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">크리티컬 피해량 +30%</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061111].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">Deal +30% Damage on Critical Hit</style>
   PL: <style="highlight">Obrażenia krytyczne +30%</style>
952. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 눈물로 벼려낸 검
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].name ; dataList[id=2061121].levelList[level=3].name ; dataList[id=2061121].levelList[level=4].name
   (powtórzenie elementu 940 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
953. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 절망의 기사
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].abName ; dataList[id=2061121].levelList[level=3].abName ; dataList[id=2061121].levelList[level=4].abName
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [DespairKnightEGOSword] 1당 최종 위력 +2\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 10당 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 9)\n\n[EndSkill] 자신의 ([DespairKnightEGOSword] x 5)만큼 정신력을 회복하고, 효과 소멸\n[EndSkill] 자신의 [DespairKnightEGOMind] 소멸
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [DespairKnightEGOSword], [BeforeAttack], [DespairKnightEGOMind], [Breath], [Charge], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\nFinal Power +2 for every [DespairKnightEGOSword] on self\n[BeforeAttack] Deal +1% damage for every 10 [DespairKnightEGOMind] on self\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] Base Power -3 for every Cracked Coin (max 9)\n\n[EndSkill] Heal SP equal to ([DespairKnightEGOSword] on self x 5); then, [DespairKnightEGOSword] expires\n[EndSkill] [DespairKnightEGOMind] on self expires
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc końcowa +2 za każdy punkt efektu [DespairKnightEGOSword] na sobie\n[BeforeAttack] Obrażenia +1% za każde 10 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)\n\n[EndSkill] Odzyskuje Poczytalność równą ([DespairKnightEGOSword] na sobie x 5), a efekt znika\n[EndSkill] Znika z siebie: [DespairKnightEGOMind]
955. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 141 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n자신의 [DespairKnightEGOSword] 1당 최종 위력 +2\n<style="highlight">이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30% (집중 전투면, 부위로 판정)</style>\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 10당 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 9)\n\n[EndSkill] 자신의 ([DespairKnightEGOSword] x 5)만큼 정신력을 회복하고, 효과 소멸\n[EndSkill] 자신의 [DespairKnightEGOMind] 소멸
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DespairKnightEGOSword], [BeforeAttack], [DespairKnightEGOMind], [Breath], [Charge], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\nFinal Power +2 for every [DespairKnightEGOSword] on self\n<style="highlight">Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)</style>\n[BeforeAttack] Deal +1% damage for every 10 [DespairKnightEGOMind] on self\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] Base Power -3 for every Cracked Coin (max 9)\n\n[EndSkill] Heal SP equal to ([DespairKnightEGOSword] on self x 5); then, [DespairKnightEGOSword] expires\n[EndSkill] [DespairKnightEGOMind] on self expires
   PL: [CantIdentify]\nAtakuje losowy cel\nMoc końcowa +2 za każdy punkt efektu [DespairKnightEGOSword] na sobie\n<style="highlight">Obrażenia +30% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)</style>\n[BeforeAttack] Obrażenia +1% za każde 10 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)\n\n[EndSkill] Odzyskuje Poczytalność równą ([DespairKnightEGOSword] na sobie x 5), a efekt znika\n[EndSkill] Znika z siebie: [DespairKnightEGOMind]
959. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2061121].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
960. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [PenetrateResultUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateResultUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [PenetrateResultUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [PenetrateResultUp] 1 (1 raz na turę)</style>
961. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2061121].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [PenetrateDamageUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [PenetrateDamageUp] 1 (1 raz na turę)</style>
963. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2061121].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [IndigoDamageUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [IndigoDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IndigoDamageUp] = 오만 피해량 증가 / Pride DMG Up
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [IndigoDamageUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [IndigoDamageUp] 1 (1 raz na turę)</style>
965. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [DespairKnightEGOMind]가 999면, 최종 위력 +3</style>\n자신의 [DespairKnightEGOSword] 1당 최종 위력 +<style="highlight">3</style>\n이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">50</style>% (집중 전투면, 부위로 판정)\n<style="highlight">사망 상태인 아군 1명당 피해량 +10%</style>\n[BeforeAttack] 자신의 [DespairKnightEGOMind] 10당 피해량 +1%\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신의 [Charge] 횟수 6 증가\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 9)\n\n[EndSkill] 자신의 ([DespairKnightEGOSword] x 5)만큼 정신력을 회복하고, 효과 소멸\n[EndSkill] 자신의 [DespairKnightEGOMind] 소멸
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantIdentify], [DespairKnightEGOMind], [DespairKnightEGOSword], [BeforeAttack], [Breath], [Charge], [EndSkill]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">At 999 [DespairKnightEGOMind], Final Power +3</style>\nFinal Power +<style="highlight">3</style> for every [DespairKnightEGOSword] on self\nDeal +<style="highlight">50</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n<style="highlight">Deal +10% damage for every defeated ally</style>\n[BeforeAttack] Deal +1% damage for every 10 [DespairKnightEGOMind] on self\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] Gain +6 [Charge] Count\n[BeforeAttack] Base Power -3 for every Cracked Coin (max 9)\n\n[EndSkill] Heal SP equal to ([DespairKnightEGOSword] on self x 5); then, [DespairKnightEGOSword] expires\n[EndSkill] [DespairKnightEGOMind] on self expires
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Jeśli [DespairKnightEGOMind] na sobie wynosi 999: moc końcowa +3</style>\nMoc końcowa +<style="highlight">3</style> za każdy punkt efektu [DespairKnightEGOSword] na sobie\nObrażenia +<style="highlight">50</style>% za każdy punkt wagi ataku ponad liczbę celów (w skupionej walce liczą się części)\n<style="highlight">Obrażenia +10% za każdego martwego sojusznika</style>\n[BeforeAttack] Obrażenia +1% za każde 10 punktów efektu [DespairKnightEGOMind] na sobie\n[BeforeAttack] Zyskuje: [Breath] (licznik +3)\n[BeforeAttack] Zyskuje: [Charge] (licznik +6)\n[BeforeAttack] Moc bazowa -3 za każdą zniszczoną monetę (maks. 9)\n\n[EndSkill] Odzyskuje Poczytalność równą ([DespairKnightEGOSword] na sobie x 5), a efekt znika\n[EndSkill] Znika z siebie: [DespairKnightEGOMind]
966. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [PenetrateResultUp] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateResultUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up
   EN: [OnSucceedAttack] Gain 1 [PenetrateResultUp] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje na następną turę: [PenetrateResultUp] 1 (1 raz na turę)<style="highlight"></style>
967. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [OnSucceedAttack] Gain 1 [PenetrateDamageUp] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje na następną turę: [PenetrateDamageUp] 1 (1 raz na turę)<style="highlight"></style>
968. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">크리티컬 피해량 +30%</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 951 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [PenetrateTakeDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PenetrateTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [PenetrateTakeDamageUp] 1</style>
970. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [IndigoDamageUp] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2061121].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [IndigoDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [IndigoDamageUp] = 오만 피해량 증가 / Pride DMG Up
   EN: [OnSucceedAttack] Gain 1 [IndigoDamageUp] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje na następną turę: [IndigoDamageUp] 1 (1 raz na turę)<style="highlight"></style>
971. [Pasywka E.G.O — nazwa] 절망속에서
   źródło: Passive_Ego.json :: dataList[id=2061111].name
   limit: do 40 znaków
   EN: From the Depths of Despair
   PL: Z otchłani rozpaczy
972. [Pasywka E.G.O — opis] 자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n자신의 [DespairKnightEGOMind]가 999면, '눈물로 벼려낸 검' E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n자신을 포함한 아군이 받은 피해만큼 [DespairKnightEGOMind] 얻음 (보호막 피해 포함)\n아군 사망시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n[DespairKnightEGOProtect]를 보유한 아군 사망 시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n\n사망 상태인 아군 2명당 자신의 공격 레벨 +1, 방어 레벨 -1 (최대 5)
   źródło: Passive_Ego.json :: dataList[id=2061111].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: \n, [DespairKnightEGOMind], [DespairKnightEGOSword], [DespairKnightEGOProtect]
   znaczenie tagów: [DespairKnightEGOMind] = 닳아버린 긍지 / Weathered Pride; [DespairKnightEGOSword] = 눈물로 벼려낸 검 / Sword Sharpened with Tears; [DespairKnightEGOProtect] = 기사의 수호 / The Knight's Loyal Protection
   EN: This unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nAt 999 [DespairKnightEGOMind], does not consume E.G.O resource when using the "The Sword Sharpened with Tears" E.G.O Skill (both Awakening and Corrosion)\n\nGain [DespairKnightEGOMind] equal to damage taken by allies (including this unit; including Shield damage)\nOn Ally Death, gain 1 [DespairKnightEGOSword] (once per turn)\nWhen an ally that has [DespairKnightEGOProtect] is defeated, gain 1 [DespairKnightEGOSword] (once per turn)\n\nOffense Level +1 and Defense Level -1 for every 2 defeated allies (max 5)
   PL: Własne odporności fizyczne powyżej 1,5 są ustalane na 1,5 (nie dotyczy stanu przełamania)\nW stanie przełamania (także wymuszonego) otrzymywane obrażenia -30%\n\nJeśli [DespairKnightEGOMind] na sobie wynosi 999, umiejętności E.G.O ‘Miecz Hartowany Łzami’ (przebudzenie, korozja) nie zużywają zasobów E.G.O\n\nZyskuje [DespairKnightEGOMind] o wartości obrażeń otrzymanych przez sojuszników, wliczając siebie (także obrażeń Tarczy)\nGdy zginie sojusznik, zyskuje: [DespairKnightEGOSword] 1 (1 raz na turę)\nGdy zginie sojusznik z efektem [DespairKnightEGOProtect], zyskuje: [DespairKnightEGOSword] 1 (1 raz na turę)\n\nZa każdych 2 martwych sojuszników: poziom ataku +1, poziom obrony -1 (maks. 5)
973. [Pasywka E.G.O — podsumowanie] 내성 강화, 받는 피해량이 감소.
   źródło: Passive_Ego.json :: dataList[id=2061111].summary
   limit: do 120 znaków
   EN: Strengthen Resist., take less damage
   PL: Wyższe odporności, mniejsze otrzymywane obrażenia.
974. [Głos E.G.O [battle_awaken_20611_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Głos E.G.O [battle_awaken_20611_1] (E.G.O Activation)] 지키지 못한 맹세로 벼려낸 이 검은… 그 무엇보다 비통하겠죠… 슬픔을 나눌 누구도 남지 않았으니…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This sword, sharpened with unkept vows...\n... must know a grief deeper than any other...\n... with no one left to share the sorrow.
   PL: Ten miecz, hartowany niedotrzymanymi przysięgami…\nzna chyba żal głębszy niż wszystko inne… bo nie został nikt, z kim dzieliłby smutek…
976. [Głos E.G.O [battle_awaken_20611_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Głos E.G.O [battle_awaken_20611_2] (E.G.O Activation)] 지키지 못한 맹세로 벼려낸 이 검은…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_2].dlg
   limit: do 120 znaków
   EN: This sword, sharpened with unkept vows...
   PL: Ten miecz, hartowany niedotrzymanymi przysięgami…
978. [Głos E.G.O [battle_awaken_20611_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Głos E.G.O [battle_awaken_20611_3] (E.G.O Activation)] 그 무엇보다 비통하겠죠…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_3].dlg
   limit: do 120 znaków
   EN: Must know a grief deeper than any other...
   PL: zna chyba żal głębszy niż wszystko inne…
980. [Głos E.G.O [battle_awaken_20611_4] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_4].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Głos E.G.O [battle_awaken_20611_4] (E.G.O Activation)] 슬픔을 나눌 누구도 남지 않았으니…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_4].dlg
   limit: do 120 znaków
   EN: With no one left to share the sorrow.
   PL: bo nie został nikt, z kim dzieliłby smutek…
982. [Głos E.G.O [battle_awaken_20611_5] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_5].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Głos E.G.O [battle_awaken_20611_5] (E.G.O Activation)] 당신의 슬픔을 나눠받아…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_5].dlg
   limit: do 120 znaków
   EN: I'll share the burden of your sorrow...
   PL: Wezmę na siebie część twojego smutku…
984. [Głos E.G.O [battle_awaken_20611_6] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_6].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Głos E.G.O [battle_awaken_20611_6] (E.G.O Activation)] 닳고 닳은 맹세로 묶어…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_6].dlg
   limit: do 120 znaków
   EN: And bind it with these weathered vows...
   PL: zwiążę go wytartymi przysięgami…
986. [Głos E.G.O [battle_awaken_20611_7] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_7].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Głos E.G.O [battle_awaken_20611_7] (E.G.O Activation)] 가슴 가장 깊은 곳에 가라앉길…
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_awaken_20611_7].dlg
   limit: do 120 znaków
   EN: May it sink to the profundities of the heart...
   PL: niech zatonie w najgłębszym zakątku serca…
988. [Głos E.G.O [battle_erosion_20611_1] — sytuacja] E.G.O 침식
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20611_1].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Głos E.G.O [battle_erosion_20611_1] (E.G.O Corrosion)] 지켜지지 않은 맹세도… 닳아버린 긍지도… 멍울져, 사라져라.
   źródło: EGOVoiceDig/Voice_EGO_HongLu_6.json :: dataList[id=battle_erosion_20611_1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The vows that could not be upheld... and the weathered pride...\nLet them all curdle and fade away.
   PL: Niedotrzymane przysięgi… i wytarta duma…\nniech zakrzepną i znikną.

## E.G.O [20701] Bodysack (시체자루) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20701`

990. [Karta E.G.O — nazwa] 시체자루
   źródło: Egos.json :: dataList[id=20701].name
   limit: do 40 znaków
   EN: Bodysack
   PL: Worek na Zwłoki
991. [Karta E.G.O — opis] 히스클리프 기본 EGO 장비
   źródło: Egos.json :: dataList[id=20701].desc
   limit: do 120 znaków
   EN: Heathcliff’s Base E.G.O
   PL: Bazowe E.G.O: Heathcliff
992. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 시체자루
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=1].name ; dataList[id=2070111].levelList[level=3].name ; dataList[id=2070111].levelList[level=4].name
   (powtórzenie elementu 990 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 히스클리프
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=1].abName ; dataList[id=2070111].levelList[level=3].abName ; dataList[id=2070111].levelList[level=4].abName
   limit: do 40 znaków
   EN: Heathcliff
   PL: Heathcliff
994. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Enhancement]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttackHead] Gain 1 [Enhancement] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: Wzrost Mocy Ataku 1
995. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackHead] 다음 턴에 신속 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Agility]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttackHead] Gain 2 [Agility] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: Przyspieszenie 2
996. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Enhancement]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [OnSucceedAttack] Gain 1 [Enhancement] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Mocy Ataku 1
997. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 신속 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2070111].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 3 [Agility] next turn
   PL: [OnSucceedAttack] Zyskuje na następną turę: Przyspieszenie 3
998. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EnemyKill] 다음 턴에 공격 위력 증가 2 얻음
   źródło: Skills_Ego.json :: dataList[id=2070111].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] Gain 2 [Enhancement] next turn
   PL: [EnemyKill] Zyskuje na następną turę: Wzrost Mocy Ataku 2
999. [Pasywka E.G.O — nazwa] 오기
   źródło: Passive_Ego.json :: dataList[id=2070111].name
   limit: do 40 znaków
   EN: Vying Spirit
   PL: Przekora
1000. [Pasywka E.G.O — opis] 다른 아군이 적을 처치하면 다음 턴 시작 시 공격 위력 증가 1, 신속 1을 얻음 (최대 3)
   źródło: Passive_Ego.json :: dataList[id=2070111].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Agility]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Agility] = 신속 / Haste
   EN: When another ally defeats an enemy, gain 1 [Enhancement] and 1 [Agility] at the next Turn Start (max 3)
   PL: Gdy inny sojusznik zabije wroga, na początku następnej tury zyskuje: Wzrost Mocy Ataku 1, Przyspieszenie 1 (maks. 3)
1001. [Głos E.G.O [battle_awaken_20701_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Głos E.G.O [battle_awaken_20701_1] (E.G.O Activation)] 너도… 이 안에 담아주지!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_1].dlg
   limit: do 120 znaków
   EN: You’ll… get shoved in this bag too!
   PL: Ty też… wylądujesz w tym worku!
1003. [Głos E.G.O [battle_overdrive_20701_1-1] — sytuacja] E.G.O 폭주 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-1].desc
   limit: do 120 znaków
   EN: Frenzied E.G.O Activation
   PL: Aktywacja E.G.O w szale
1004. [Głos E.G.O [battle_overdrive_20701_1-1] (Frenzied E.G.O Activation)] 너를… 나를 짓밟아 기어코 캐시와 떼어놓은 그 모든 것들을…
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-1].dlg
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You... and everything that crushed me under their feet,\nbuilt this wall between me and Cathy...
   PL: Ciebie… i wszystko, co mnie deptało\ni w końcu oderwało mnie od Cathy…
1005. [Głos E.G.O [battle_overdrive_20701_1-2] — sytuacja] E.G.O 폭주 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-2].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Głos E.G.O [battle_overdrive_20701_1-2] (Frenzied E.G.O Activation)] 이 자루 안에 담아서… 어디든, 지옥 끝까지 끌고 다니며…
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-2].dlg
   limit: do 120 znaków
   EN: I'll shove all of it in this bag... drag it to the end of inferno...
   PL: wpakuję do tego worka… i będę wlókł wszędzie, aż na koniec piekła…
1007. [Głos E.G.O [battle_overdrive_20701_1-3] — sytuacja] E.G.O 폭주 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-3].desc
   (powtórzenie elementu 1003 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Głos E.G.O [battle_overdrive_20701_1-3] (Frenzied E.G.O Activation)] 있는 힘껏 내려칠 거다.
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_overdrive_20701_1-3].dlg
   limit: do 120 znaków
   EN: ... and pummel it as hard as my strength would allow...!
   PL: i będę walił z całej siły.
1009. [Głos E.G.O [battle_awaken_20701_2] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_2].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [Głos E.G.O [battle_awaken_20701_2] (E.G.O Activation)] 캐서린을… 만나야 해. 그걸 막는 것들은 전부…
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_2].dlg
   limit: do 120 znaków
   EN: I... have to meet Catherine. And everything that stands in my way will...
   PL: Muszę… spotkać Catherine. A wszystko, co mi stanie na drodze…
1011. [Głos E.G.O [battle_awaken_20701_3] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Głos E.G.O [battle_awaken_20701_3] (E.G.O Activation)] 모두가 너를 잊어도… 반드시 되찾을 거다.
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20701_3].dlg
   limit: do 120 znaków
   EN: Even if you are forgotten to the world... I'll get you back.
   PL: Choćby wszyscy o tobie zapomnieli… odzyskam cię.

## E.G.O [20702] Telepole (전봇대) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20702`

1013. [Karta E.G.O — nazwa] 전봇대
   źródło: Egos.json :: dataList[id=20702].name
   limit: do 40 znaków
   EN: Telepole
   PL: Słup Telegraficzny
1014. [Karta E.G.O — opis] 히스클리프 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20702].desc
   limit: do 120 znaków
   EN: Heathcliff’s E.G.O Gear
   PL: E.G.O: Heathcliff
1015. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 전봇대
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=1].name ; dataList[id=2070211].levelList[level=3].name ; dataList[id=2070211].levelList[level=4].name
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 골목파수견
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=1].abName ; dataList[id=2070211].levelList[level=3].abName ; dataList[id=2070211].levelList[level=4].abName
   limit: do 40 znaków
   EN: Alleyway Watchdog
   PL: Zaułkowy Pies Stróżujący
1017. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] 충전 횟수 5를 소모하여 스킬 위력 +3
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Spend 5 [Charge] Count to gain +3 Skill Power
   PL: Zużywa: Ładunek (licznik 5), by zyskać moc umiejętności +3
1018. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 충전 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Charge]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackTail] Gain +3 [Charge] Count
   PL: [OnSucceedAttackTail] Zyskuje: Ładunek (licznik +3)
1019. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [WhenUse] 질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 5를 소모하여 스킬 위력 +3
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain [Charge] Count by Envy Reson.\nSpend 5 [Charge] Count to gain +3 Skill Power
   PL: [WhenUse] Licznik Ładunku rośnie o rezonans Zazdrości\nZużywa: Ładunek (licznik 5), by zyskać moc umiejętności +3
1020. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttackTail] 자신의 충전 횟수 5 증가
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Charge]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackTail] Gain +5 [Charge] Count
   PL: [OnSucceedAttackTail] Zyskuje: Ładunek (licznik +5)
1021. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [WhenUse] 질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 5를 소모할때마다 스킬 위력 +3 (최대 12)
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain [Charge] Count by Envy Reson.\nSpend 5 [Charge] Count to gain +3 Skill Power (Max 12)
   PL: [WhenUse] Licznik Ładunku rośnie o rezonans Zazdrości\nZa każde zużyte 5 licznika Ładunku: moc umiejętności +3 (maks. 12)
1022. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 전봇대
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=1].name ; dataList[id=2070221].levelList[level=3].name ; dataList[id=2070221].levelList[level=4].name
   (powtórzenie elementu 1013 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 골목파수견
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=1].abName ; dataList[id=2070221].levelList[level=3].abName ; dataList[id=2070221].levelList[level=4].abName
   (powtórzenie elementu 1016 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n충전 횟수 전부 소모하여 스킬 위력 +6
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [Charge] = 충전 / Charge
   EN: [CantIdentify] Targets randomly\nSpend all [Charge] Count to gain +6 Skill Power
   PL: [CantIdentify]\nAtakuje losowy cel\nZużywa cały licznik Ładunku, by zyskać moc umiejętności +6
1025. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 취약 3 얻음
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070221].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackHead], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackHead] Gain 3 [Vulnerable] next turn
   PL: [OnSucceedAttackHead] Zyskuje na następną turę: Podatność 3
1026. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse]질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 전부 소모하여 스킬 위력 +10
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=3].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [CantIdentify] Targets randomly\n[WhenUse] Gain [Charge] Count by Envy Reson.\nSpend all [Charge] Count to gain +10 Skill Power
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse]Licznik Ładunku rośnie o rezonans Zazdrości\nZużywa cały licznik Ładunku, by zyskać moc umiejętności +10
1027. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[WhenUse]질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 전부 소모하여 스킬 위력 +15
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [WhenUse], [Charge]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [CantIdentify] Targets randomly\n[WhenUse] Gain [Charge] Count by Envy Reson.\nSpend all [Charge] Count to gain +15 Skill Power
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse]Licznik Ładunku rośnie o rezonans Zazdrości\nZużywa cały licznik Ładunku, by zyskać moc umiejętności +15
1028. [Pasywka E.G.O — nazwa] 포효
   źródło: Passive_Ego.json :: dataList[id=2070211].name
   limit: do 40 znaków
   EN: Roar
   PL: Ryk
1029. [Pasywka E.G.O — opis] 적 처치 시 해당 턴의 (질투 완전 공명 수/2)만큼 충전 횟수 증가
   źródło: Passive_Ego.json :: dataList[id=2070211].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: On Enemy Kill, gain +(the turn's Envy A-Reson. / 2) [Charge] Count
   PL: Po zabiciu wroga licznik Ładunku +(pełny rezonans Zazdrości w tej turze / 2)
1030. [Głos E.G.O [battle_awaken_20702_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20702_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1031. [Głos E.G.O [battle_awaken_20702_1] (E.G.O Activation)] 좋아, 내장까지 지져주마!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20702_1].dlg
   limit: do 120 znaków
   EN: Alright, I’ll sear you down to your guts!
   PL: Dobra, usmażę cię aż do bebechów!
1032. [Głos E.G.O [battle_erosion_20702_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20702_1].desc
   limit: do 120 znaków
   EN: E.G.O Corrosion
   PL: Korozja E.G.O

## E.G.O [20703] AEDD (AEDD) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20703`

1033. [Karta E.G.O — nazwa] AEDD
   źródło: Egos.json :: dataList[id=20703].name
   limit: do 40 znaków
   EN: AEDD
   PL: AEDD
1034. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20703].desc
   limit: do 120 znaków
   EN: Heathcliff’s E.G.O Gear
   PL: E.G.O: Heathcliff
1035. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — nazwa] AEDD
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=1].name ; dataList[id=2070311].levelList[level=3].name
   (powtórzenie elementu 1033 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — źródło (Anomalia)] 충격 지네
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=1].abName ; dataList[id=2070311].levelList[level=3].abName
   limit: do 40 znaków
   EN: Shock Centipede
   PL: Skolopendra Porażająca
1037. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — opis] [BeforeAttack] 자신의 잃은 체력의 10%당 충전 횟수 1 증가 (최대 5)\n다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: [BeforeAttack] Gain +1 [Charge] Count for every 10% of missing HP (Max 5)\nGain 2 [Agility] next turn
   PL: [BeforeAttack] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 5)\nW następnej turze zyskuje Przyspieszenie 2
1038. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 마비 3 부여
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis]
   PL: [OnSucceedAttack] Nakłada: Paraliż 3
1039. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 잃은 체력의 10%당 충전 횟수 1 증가 (최대 7)\n다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: [BeforeAttack] Gain +1 [Charge] Count for every 10% of missing HP (Max 7)\nGain 2 [Agility] next turn
   PL: [BeforeAttack] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 7)\nW następnej turze zyskuje Przyspieszenie 2
1040. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 마비 3, 우울 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Paralysis]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Paralysis] = 마비 / Paralyze
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] and 1 Gloom Fragility
   PL: [OnSucceedAttack] Nakłada: Paraliż 3, Podatność na Przygnębienie 1
1041. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] AEDD
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].name ; dataList[id=2070321].levelList[level=3].name ; dataList[id=2070321].levelList[level=4].name
   (powtórzenie elementu 1033 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 충격 지네
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].abName ; dataList[id=2070321].levelList[level=3].abName ; dataList[id=2070321].levelList[level=4].abName
   (powtórzenie elementu 1036 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 잃은 체력의 10%당 충전 횟수 1 증가 (최대 5)\n다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain +1 [Charge] Count for every 10% of missing HP (Max 5)\nGain 2 [Agility] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 5)\nW następnej turze zyskuje Przyspieszenie 2
1044. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 충전 횟수를 전부 소모하여 피해량의 (소모한 충전 횟수 x 1.5)% 만큼 우울 속성 추가 피해를 줌 (최대 30%)
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Spend all [Charge] Count to deal bonus Gloom damage by ([Charge] Count * 1.5)% of damage dealt (Max 30%)
   PL: [OnSucceedAttack] Zużywa cały licznik Ładunku i zadaje dodatkowe obrażenia od Przygnębienia równe (zużyty licznik Ładunku x 1,5)% zadanych obrażeń (maks. 30%)
1045. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] 공격 종료 시 체력을 최대 체력의 10%만큼 소모하여 자신의 충전 횟수 7 증가
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Charge]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackTail] After the attack, lose 10% of Max HP to gain +7 [Charge] Count
   PL: [OnSucceedAttackTail] Po ataku traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +7)
1046. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 잃은 체력의 10%당 충전 횟수 1 증가 (최대 7)\n다음 턴에 신속 2를 얻음
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=3].desc ; dataList[id=2070321].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack], [Charge], [Agility]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain +1 [Charge] Count for every 10% of missing HP (Max 7)\nGain 2 [Agility] next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Licznik Ładunku +1 za każde 10% utraconego HP (maks. 7)\nW następnej turze zyskuje Przyspieszenie 2
1047. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 충전 횟수를 전부 소모하여 피해량의 (소모한 충전 횟수 x 2.5)% 만큼 우울 속성 추가 피해를 줌 (최대 50%)
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Spend all [Charge] Count to deal bonus Gloom damage by ([Charge] Count * 2.5)% of damage dealt (Max 50%)
   PL: [OnSucceedAttack] Zużywa cały licznik Ładunku i zadaje dodatkowe obrażenia od Przygnębienia równe (zużyty licznik Ładunku x 2,5)% zadanych obrażeń (maks. 50%)
1048. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttackTail] 공격 종료 시 체력을 최대 체력의 10%만큼 소모하여 자신의 충전 횟수 10 증가
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Charge]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttackTail] After the attack, lose 10% of Max HP to gain +10 [Charge] Count
   PL: [OnSucceedAttackTail] Po ataku traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +10)
1049. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 충전 횟수 전부 소모
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill], [Charge]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [Charge] = 충전 / Charge
   EN: [EndSkill] Spend all [Charge] Count
   PL: [EndSkill] Zużywa cały licznik Ładunku
1050. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 3 — opis] [EndSkillTail] 체력을 최대 체력의 10%만큼 소모하여 자신의 충전 횟수 10 증가
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkillTail], [Charge]
   znaczenie tagów: [EndSkillTail] = [뒷면 공격 종료 시] / [Tails Attack End]; [Charge] = 충전 / Charge
   EN: [EndSkillTail] Lose HP by 10% of Max HP to gain +10 [Charge] Count
   PL: [EndSkillTail] Traci HP równe 10% maks. HP i zyskuje: Ładunek (licznik +10)
1051. [Pasywka E.G.O — nazwa] 신경질적인 방전
   źródło: Passive_Ego.json :: dataList[id=2070311].name
   limit: do 40 znaków
   EN: Temperamental Discharge
   PL: Nerwowe wyładowanie
1052. [Pasywka E.G.O — opis] 피격 시 충전 횟수를 1 소모하여 최대 체력의 2.5%만큼 체력 회복\n피격 시 체력이 40%미만인 경우 충전 횟수가 1 증가한 뒤, 체력 회복 효과가 발동됨 (충전 횟수는 턴 당 최대 10까지 증가 가능)
   źródło: Passive_Ego.json :: dataList[id=2070311].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: When hit, consume 1 [Charge] Count to heal 2.5% HP\nAt less than 40% HP, gain +1 [Charge] Count before activating the healing effect (can gain up to 10 [Charge] Count per turn)
   PL: Po przyjęciu ciosu zużywa 1 licznika Ładunku i odzyskuje HP równe 2,5% maks. HP\nJeśli po przyjęciu ciosu HP jest poniżej 40%, najpierw licznik Ładunku rośnie o 1, a potem działa leczenie (w ten sposób licznik może wzrosnąć maks. o 10 na turę)
1053. [Głos E.G.O [battle_awaken_20703_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20703_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Głos E.G.O [battle_awaken_20703_1] (E.G.O Activation)] 크하하핫! 심장 째로… 튀겨주마!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20703_1].dlg
   limit: do 120 znaków
   EN: Kahahaha! I'll fry you... all the way to the heart!
   PL: Kha, ha, ha! Usmażę cię… razem z sercem!
1055. [Głos E.G.O [battle_erosion_20703_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20703_1].desc
   (powtórzenie elementu 1032 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Głos E.G.O [battle_erosion_20703_1] (E.G.O Corrosion)] 이번엔 내가 괴롭혀주마… 전기가 필요한 건, 이 몸이냐?!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20703_1].dlg
   limit: do 120 znaków
   EN: It's my turn to torment you now... Need some shock in your system?!
   PL: Teraz ja cię pomęczę… Komu tu trzeba prądu, co?!

## E.G.O [20704] Ya Śūnyatā Tad Rūpam (공즉시색) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20704`

1057. [Karta E.G.O — nazwa] 공즉시색
   źródło: Egos.json :: dataList[id=20704].name
   limit: do 40 znaków
   EN: Ya Śūnyatā Tad Rūpam
   PL: Pustka jest formą
1058. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20704].desc
   (powtórzenie elementu 1034 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 공즉시색
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=1].name ; dataList[id=2070411].levelList[level=3].name ; dataList[id=2070411].levelList[level=4].name
   (powtórzenie elementu 1057 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 나는 비워내느니
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=1].abName ; dataList[id=2070411].levelList[level=3].abName ; dataList[id=2070411].levelList[level=4].abName
   limit: do 40 znaków
   EN: My Form Empties
   PL: Moja Postać Się Opróżnia
1061. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Reduction]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [OnSucceedAttack] Inflict 1 [Reduction] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: Spadek Mocy Ataku 1
1062. [E.G.O — Przebudzenie (Awakening) (ulepszenie 1) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 정신력이 가장 낮은 아군 4명의 정신력 12 회복
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 12 SP for 4 other allies with the least SP
   PL: [EndSkill] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 12 pkt Poczytalności
1063. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — opis] [BeforeAttack] 자신의 정신력이 15 이상이면 공격 가중치 +1
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 15+ SP, gain +1 Atk Weight
   PL: [BeforeAttack] Jeśli Poczytalność wynosi co najmniej 15: waga ataku +1
1064. [E.G.O — Przebudzenie (Awakening) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 공격 위력 감소 2 부여
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 정신력이 가장 낮은 아군 4명의 정신력 17 회복
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 17 SP for 4 other allies with the least SP
   PL: [EndSkill] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 17 pkt Poczytalności
1066. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — opis] [BeforeAttack] 자신의 정신력이 15 이상이면 공격 가중치 +2
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BeforeAttack]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [BeforeAttack] At 15+ SP, gain +2 Atk Weight
   PL: [BeforeAttack] Jeśli Poczytalność wynosi co najmniej 15: waga ataku +2
1067. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EndSkill] 자신을 제외하고 정신력이 가장 낮은 아군 4명의 정신력 25 회복
   źródło: Skills_Ego.json :: dataList[id=2070411].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndSkill]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]
   EN: [EndSkill] Heal 25 SP for 4 other allies with the least SP
   PL: [EndSkill] 4 innych sojuszników z najniższą Poczytalnością odzyskuje po 25 pkt Poczytalności
1068. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 공즉시색
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].name ; dataList[id=2070421].levelList[level=3].name ; dataList[id=2070421].levelList[level=4].name
   (powtórzenie elementu 1057 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1069. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 나는 비워내느니
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].abName ; dataList[id=2070421].levelList[level=3].abName ; dataList[id=2070421].levelList[level=4].abName
   (powtórzenie elementu 1060 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1070. [E.G.O — Korozja (Corrosion) (ulepszenie 1) — opis] [CantIdentify]\n무작위 대상 공격
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1071. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신을 제외한 아군 1명에게 방어 레벨 감소 3 부여
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070421].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 3 [DefenseDown] to 1 random other ally
   PL: [OnSucceedAttack] Nakłada na 1 innego sojusznika: Spadek Poziomu Obrony 3
1072. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 방어 레벨 증가 2 얻음.
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2070421].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2070421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] next turn.
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Poziomu Obrony 2.
1073. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 피해량 증가 1 얻음.
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2070421].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2070421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [OnSucceedAttack] Gain 1 [AttackDmgUp] next turn.
   PL: [OnSucceedAttack] Zyskuje na następną turę: Wzrost Obrażeń 1.
1074. [E.G.O — Korozja (Corrosion) (ulepszenie 3) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 정신력이 -15 이하면, 공격 가중치 +1
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At -15 or lower SP, gain +1 Atk Weight
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Jeśli Poczytalność wynosi -15 lub mniej: waga ataku +1
1075. [E.G.O — Korozja (Corrosion) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttackTail] 자신의 정신력 4 회복
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2070421].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]
   EN: [OnSucceedAttackTail] Heal 4 SP on self
   PL: [OnSucceedAttackTail] Odzyskuje 4 pkt Poczytalności
1076. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 정신력이 -15 이하면, 공격 가중치 +2
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At -15 or lower SP, gain +2 Atk Weight
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] Jeśli Poczytalność wynosi -15 lub mniej: waga ataku +2
1077. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttackTail] 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2070421].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttackTail], [Vulnerable]
   znaczenie tagów: [OnSucceedAttackTail] = [뒷면 적중시] / [Tails Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttackTail] Inflict 1 [Vulnerable]
   PL: [OnSucceedAttackTail] Nakłada: Podatność 1
1078. [Pasywka E.G.O — nazwa] 참선
   źródło: Passive_Ego.json :: dataList[id=2070411].name
   limit: do 40 znaków
   EN: Dhyāna
   PL: Medytacja zen
1079. [Pasywka E.G.O — opis] 흐트러짐 상태에서 회복될 때, 최대 체력이 인격의 기본 최대 체력의 15%만큼 증가.\n이후 체력을 현재 최대 체력의 15%만큼 회복. 현재 체력이 현재 최대 체력의 30% 미만인 경우, 대신 25%만큼 회복.\n(스테이지당 최대 3회 발동. 스테이지 종료 시 최대 체력 증가가 해제되며, 해제 시점의 체력 비율에 맞게 현재 체력이 조정됨.)
   źródło: Passive_Ego.json :: dataList[id=2070411].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise Max HP equal to 15% of this Identity's base Max HP when recovering from Stagger.\nThen, heal 15% of current Max HP. If this unit has less than 30% of its current Max HP, heal 25% of current Max HP instead (3 times per Encounter. At Encounter End, revert to base Max HP. Current HP value will be adjusted to reflect the HP percentage at the time of Encounter End)
   PL: Po wyjściu ze stanu przełamania maks. HP rośnie o 15% bazowych maks. HP Tożsamości.\nNastępnie odzyskuje HP równe 15% obecnych maks. HP. Jeśli obecne HP jest poniżej 30% obecnych maks. HP, odzyskuje zamiast tego 25%.\n(Maks. 3 razy na etap. Po zakończeniu etapu wzrost maks. HP znika, a obecne HP dopasowuje się do procentu HP z tej chwili.)
1080. [Głos E.G.O [battle_awaken_20704_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20704_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1081. [Głos E.G.O [battle_awaken_20704_1] (E.G.O Activation)] 하나, 둘. 지면이 울릴 때마다 네 업을 떠올려라.
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20704_1].dlg
   limit: do 120 znaków
   EN: One. Two. The weight of your Karma returns with each rumbling of the earth.
   PL: Raz, dwa. Z każdym drżeniem ziemi wspominaj swoją karmę.
1082. [Głos E.G.O [battle_erosion_20704_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20704_1].desc
   (powtórzenie elementu 1032 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Głos E.G.O [battle_erosion_20704_1] (E.G.O Corrosion)] 순환의 고리가 일순한다. 너는 즉시 사라지리라. 그것이 세상이니라. 그것이 곧… 나, 이리라.
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20704_1].dlg
   limit: do 140 znaków
   EN: The wheel of samsara turns once. And you are forthwith no more. For that is existence. For that is I.
   PL: Koło przemian obraca się raz. Przepadniesz w mgnieniu oka. Taki jest świat. A świat… to właśnie ja.

## E.G.O [20705] Holiday (홀리데이) — Heathcliff
- postać: Heathcliff (히스클리프) · ID E.G.O: `20705`

1084. [Karta E.G.O — nazwa] 홀리데이
   źródło: Egos.json :: dataList[id=20705].name
   limit: do 40 znaków
   EN: Holiday
   PL: Holiday
1085. [Karta E.G.O — opis] 히스클리프의 전용 EGO 장비
   źródło: Egos.json :: dataList[id=20705].desc
   (powtórzenie elementu 1034 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1086. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — nazwa] 홀리데이
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=1].name ; dataList[id=2070511].levelList[level=3].name ; dataList[id=2070511].levelList[level=4].name
   (powtórzenie elementu 1084 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1087. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3,4) — źródło (Anomalia)] 산돌프
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=1].abName ; dataList[id=2070511].levelList[level=3].abName ; dataList[id=2070511].levelList[level=4].abName
   limit: do 40 znaków
   EN: Sandolph
   PL: Sandolph
1088. [E.G.O — Przebudzenie (Awakening) (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttackHead] 다음 턴에 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력을 2 + (최대 탐식 완전 공명의 수)회 부여 (최대 5)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: [OnSucceedAttackHead] Randomly select one of the following effects: Burn, Bleed, Tremor, Rupture, or Sinking. Then, inflict 1 Potency of the selected effect next turn.\nRepeat the above process (2 + (Highest Glut. A-Reson.)) times. (5 times max)
   PL: [OnSucceedAttackHead] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 5)
1089. [E.G.O — Przebudzenie (Awakening) (ulepszenie 3) — moneta 1, efekt 2 — opis] [EnemyKill] 무작위 아군 2명에게 다음 턴에 호흡 횟수 1, 충전 횟수 1, 신속 1, 공격 레벨 증가 1, 방어 레벨 증가 1 중 무작위 1개 효과를 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Randomly select one of the following effects: 1 Poise Count, 1 Charge Count, 1 Haste, 1 Offense Level Up, or 1 Defense Level Up. Then, apply the selected effect to 2 random allies next turn
   PL: [EnemyKill] Nakłada na następną turę na 2 losowych sojuszników 1 losowy efekt: licznik Oddechu 1, licznik Ładunku 1, Przyspieszenie 1, Wzrost Poziomu Ataku 1 lub Wzrost Poziomu Obrony 1
1090. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력을 2 + (최대 탐식 완전 공명의 수)회 부여 (최대 7)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Randomly select one of the following effects: Burn, Bleed, Tremor, Rupture, or Sinking. Then, inflict 1 Potency of the selected effect next turn.\nRepeat the above process (2 + (Highest Glut. A-Reson.)) times. (7 times max)
   PL: [OnSucceedAttack] Na następną turę nakłada moc losowego efektu (Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie); powtarza to (2 + najwyższy pełny rezonans Obżarstwa) razy (maks. 7)
1091. [E.G.O — Przebudzenie (Awakening) (ulepszenie 4) — moneta 1, efekt 2 — opis] [EnemyKill] 무작위 아군 2명에게 다음 턴에 호흡 횟수 2, 충전 횟수 2, 신속 2, 공격 레벨 증가 2, 방어 레벨 증가 2 중 무작위 1개 효과를 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [EnemyKill]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]
   EN: [EnemyKill] Randomly select one of the following effects: 2 Poise Count, 2 Charge Count, 2 Haste, 2 Offense Level Up, or 2 Defense Level Up. Then, apply the selected effect to 2 random allies next turn
   PL: [EnemyKill] Nakłada na następną turę na 2 losowych sojuszników 1 losowy efekt: licznik Oddechu 2, licznik Ładunku 2, Przyspieszenie 2, Wzrost Poziomu Ataku 2 lub Wzrost Poziomu Obrony 2
1092. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — nazwa] 홀리데이
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070521].levelList[level=1].name ; dataList[id=2070521].levelList[level=3].name ; dataList[id=2070521].levelList[level=4].name
   (powtórzenie elementu 1084 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — źródło (Anomalia)] 산돌프
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070521].levelList[level=1].abName ; dataList[id=2070521].levelList[level=3].abName ; dataList[id=2070521].levelList[level=4].abName
   (powtórzenie elementu 1087 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1094. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3) — opis] [CantIdentify]\n정신력이 가장 높은 대상 공격\n[BeforeAttack] 대상에게 정신력 10 피해
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070521].levelList[level=1].desc ; dataList[id=2070521].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets the unit with the Most SP\n[BeforeAttack] Target loses 10 SP
   PL: [CantIdentify]\nAtakuje cel z najwyższą Poczytalnością\n[BeforeAttack] Zadaje celowi 10 pkt obrażeń Poczytalności
1095. [E.G.O — Korozja (Corrosion) (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력을 2 + (최대 탐식 완전 공명의 수)회 부여 (최대 7)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 1090 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1096. [E.G.O — Korozja (Corrosion) (ulepszenie 4) — opis] [CantIdentify]\n정신력이 가장 높은 대상 공격\n메인 공격 대상의 정신력이 15 이상이면 가중치 +1\n[BeforeAttack] 대상에게 정신력 10 피해
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070521].levelList[level=4].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [BeforeAttack]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [CantIdentify]\nTargets the unit with the Most SP\nIf the main target's SP is higher than 15, Atk Weight +1\n[BeforeAttack] Target loses 10 SP
   PL: [CantIdentify]\nAtakuje cel z najwyższą Poczytalnością\nJeśli Poczytalność głównego celu wynosi co najmniej 15: waga ataku +1\n[BeforeAttack] Zadaje celowi 10 pkt obrażeń Poczytalności
1097. [Pasywka E.G.O — nazwa] 무한한 증오
   źródło: Passive_Ego.json :: dataList[id=2070511].name
   limit: do 40 znaków
   EN: Infinite Hatred
   PL: Nieskończona nienawiść
1098. [Pasywka E.G.O — opis] 자신에게 상태 이상 또는 부정적인 효과가 있을 때, 메인 공격 대상 또는 자신을 공격하는 대상에게 긍정적인 효과가 있으면, 스킬, 코인 효과로 자신과 적에게 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 +1, 스킬, 코인 효과로 자신이 얻는 호흡, 충전 횟수 +1
   źródło: Passive_Ego.json :: dataList[id=2070511].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [Breath], [Charge]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise; [Charge] = 충전 / Charge
   EN: When this unit has a status effect or a negative effect, and if the main target or the attacker has a positive effect:\n- Inflict +1 more [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] Potency to self and enemies with Skill effects or Coin effects\n- Gain +1 more [Breath] and [Charge] Count with Skill effects or Coin effects
   PL: Jeśli ma na sobie negatywny status lub efekt, a główny cel ataku lub atakujący ma pozytywny efekt: moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia nakładana umiejętnościami i monetami na siebie i wrogów +1, a zyskiwany umiejętnościami i monetami licznik Oddechu i Ładunku +1
1099. [Głos E.G.O [battle_awaken_20705_1] — sytuacja] E.G.O 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20705_1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1100. [Głos E.G.O [battle_awaken_20705_1] (E.G.O Activation)] 하, 좋은 선물이 되겠군!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_awaken_20705_1].dlg
   limit: do 120 znaków
   EN: Hah, you'll make a fine gift!
   PL: Ha, będzie z ciebie niezły prezent!
1101. [Głos E.G.O [battle_erosion_20705_1] — sytuacja] E.G.O 침식 발동
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20705_1].desc
   (powtórzenie elementu 1032 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1102. [Głos E.G.O [battle_erosion_20705_1] (E.G.O Corrosion)] 행복한 아이는! 선물을 받을! 자격이! 있으니까!
   źródło: EGOVoiceDig/Voice_EGO_Heathcliff_7.json :: dataList[id=battle_erosion_20705_1].dlg
   limit: do 120 znaków
   EN: JOLLY! KIDS! DESERVE! PRESENTS!
   PL: Szczęśliwe! Dzieci! Zasługują! Na prezenty!
