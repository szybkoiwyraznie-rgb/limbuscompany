# Grzesznik #05: Meursault — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Meursault** (뫼르소) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [?] Heishou Pack - Si Branch Adept — Meursault — 흑수 - 사 필두
- ID Tożsamości: `10516` (plik: `Personalities.json`)

1. [Karta Tożsamości — tytuł] 흑수 - 사 필두
   źródło: Personalities.json :: dataList[id=10516].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heishou Pack -\nSi Branch Adept
   PL: Wataha Heishou -\nPrzodownik Gałęzi Si
2. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities.json :: dataList[id=10516].name
   limit: do 40 znaków
   EN: Meursault
   PL: Meursault
3. [Karta Tożsamości — nazwa z tytułem] 뫼르소
   źródło: Personalities.json :: dataList[id=10516].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 뫼르소의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10516].desc
   limit: do 120 znaków
   EN: Meursault’s 16th Identity
   PL: Szesnasta Tożsamość Meursaulta
5. [Umiejętność powiązana 1051601 (ulepszenia 1,2,4) — nazwa] 사모[巳募]
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].name ; dataList[id=1051601].levelList[level=2].name ; dataList[id=1051601].levelList[level=4].name
   limit: do 40 znaków
   EN: Serpent Summons [巳募]
   PL: Zew węży
6. [Umiejętność powiązana 1051601 (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [WinDuel], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)\n[WhenUse] 2 sojusznicze Tożsamości <Heishou - Si> (poza tą) najwcześniejsze w składzie: [Breath] (licznik +2) (2 razy na turę)\n[WinDuel] Nakłada: [Burst] (licznik +1)
7. [Umiejętność powiązana 1051601 (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
8. [Umiejętność powiązana 1051601 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
9. [Umiejętność powiązana 1051601 (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [BurstPoison]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [CriticalOnSucceedAttack] Reduce [BurstPoison] on target by 1
   PL: [CriticalOnSucceedAttack] [BurstPoison] celu: -1
10. [Umiejętność powiązana 1051601 (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[WhenUse] 2 sojusznicze Tożsamości <Heishou - Si> (poza tą) najwcześniejsze w składzie: [Breath] (licznik +2) (2 razy na turę)\n[WinDuel] Nakłada: [Burst] (licznik +1)
11. [Umiejętność powiązana 1051601 (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
12. [Umiejętność powiązana 1051601 (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
13. [Umiejętność powiązana 1051601 (ulepszenie 2) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [SnakePoison] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SnakePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakePoison] = 뱀 독 / Snake Venom
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [SnakePoison]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [SnakePoison] 1</style>
14. [Umiejętność powiązana 1051601 (ulepszenie 2) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [BurstPoison]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [CriticalOnSucceedAttack] Reduce [BurstPoison] on target by 1<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] [BurstPoison] celu: -1<style="highlight"></style>
15. [Umiejętność powiązana 1051601 (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [SnakeStance], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: <style="highlight">[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Jeśli ma efekt [SnakeStance]: moc końcowa +1\n[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[WhenUse] 2 sojusznicze Tożsamości <Heishou - Si> (poza tą) najwcześniejsze w składzie: [Breath] (licznik +2) (2 razy na turę)\n[WinDuel] Nakłada: [Burst] (licznik +1)
16. [Umiejętność powiązana 1051601 (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [SnakePoison] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SnakePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakePoison] = 뱀 독 / Snake Venom
   EN: [OnSucceedAttack] Inflict 1 [SnakePoison]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SnakePoison] 1<style="highlight"></style>
17. [Umiejętność powiązana 1051601 (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [ParryingResultDown] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ParryingResultDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ParryingResultDown] = 합 위력 감소 / Clash Power Down
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ParryingResultDown] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [ParryingResultDown] 1</style>
18. [Umiejętność powiązana 1051601 (ulepszenie 4) — moneta 2, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność powiązana 1051602 (ulepszenia 1,2,4) — nazwa] 뱀 송곳니
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].name ; dataList[id=1051602].levelList[level=2].name ; dataList[id=1051602].levelList[level=4].name
   limit: do 40 znaków
   EN: Snake Fang
   PL: Wężowy kieł
20. [Umiejętność powiązana 1051602 (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [WinDuel], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Gain +2 [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)\n[WinDuel] Nakłada: [Burst] (licznik +1)
21. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
23. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison]
   PL: [OnSucceedAttack] Nakłada: [BurstPoison]
25. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [SnakeStance] 1 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm
   EN: [OnSucceedAttack] Gain 1 [SnakeStance]
   PL: [OnSucceedAttack] Zyskuje: [SnakeStance] 1
26. [Umiejętność powiązana 1051602 (ulepszenie 1) — moneta 3, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność powiązana 1051602 (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)\n[WinDuel] Nakłada: [Burst] (licznik +1)
28. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
30. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność powiązana 1051602 (ulepszenie 2) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하여 코인 1회 재사용 (스킬당 1회)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: <style="highlight">[OnSucceedAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency on self to Reuse this Coin once (once per Skill)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli [Breath] na sobie ma moc co najmniej 30, zużywa: [Breath] (moc 10) i używa monety ponownie (1 raz na umiejętność)</style>
32. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [BurstPoison]<style="highlight"></style>
33. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [SnakeStance] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#3].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SnakeStance]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm
   EN: [OnSucceedAttack] Gain 1 [SnakeStance]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [SnakeStance] 1<style="highlight"></style>
34. [Umiejętność powiązana 1051602 (ulepszenia 2,4) — moneta 3, efekt 5 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#4].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność powiązana 1051602 (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [SnakeStance], [Breath], [Burst], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]
   EN: <style="highlight">[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] Gain +<style="highlight">3</style> [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Jeśli ma efekt [SnakeStance]: moc końcowa +1\n[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +<style="highlight">3</style>)\n[WinDuel] Nakłada: [Burst] (licznik +1)
36. [Umiejętność powiązana 1051602 (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] 다음 턴에 [DefenseDown] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [DefenseDown]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict 1 [DefenseDown] next turn</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Nakłada na następną turę: [DefenseDown] 1</style>
37. [Umiejętność powiązana 1051602 (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하여 코인 1회 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency on self to Reuse this Coin once (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli [Breath] na sobie ma moc co najmniej 30, zużywa: [Breath] (moc 10) i używa monety ponownie (1 raz na umiejętność)<style="highlight"></style>
38. [Umiejętność powiązana 1051602 (ulepszenie 4) — moneta 3, efekt 6 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Obrażenia od Przebicia równe 10% końcowych obrażeń tej monety</style>
39. [Umiejętność powiązana 1051603 (ulepszenia 3–4) — nazwa] 절사교살[絶巳絞殺]
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].name ; dataList[id=1051603].levelList[level=4].name
   limit: do 40 znaków
   EN: Garroting Serpentcoil [絶巳絞殺]
   PL: Duszący splot węża
40. [Umiejętność powiązana 1051603 (ulepszenie 3) — opis] [BeforeUse] [SnakeHeatMeursault]가 15 이상이면, '패사절명사난'으로 발동됨\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WhenUse] 대상에게 [BurstPoison]이 있으면, 최종 위력 +1\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [SnakeHeatMeursault], [WhenUse], [SnakeStance], [Breath], [Burst], [BurstPoison], [WinDuel]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [SnakeHeatMeursault] = 패사암야[伯巳暗夜] / Headserpent's Shadowskulk [伯巳暗夜]; [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [BeforeUse] At 15+ [SnakeHeatMeursault], activate "Headserpent's Mortal Flurry" instead\n[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WhenUse] If target has [BurstPoison], Final Power +1\n[WinDuel] Inflict +1 [Burst] Count
   PL: [BeforeUse] Jeśli [SnakeHeatMeursault] na sobie wynosi co najmniej 15, aktywuje się jako ‘Śmiertelna nawałnica Pierwszego Węża’\n[WhenUse] Jeśli ma efekt [SnakeStance]: moc końcowa +1\n[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [SnakeStance] 3\n[WhenUse] Jeśli cel ma efekt [BurstPoison]: moc końcowa +1\n[WinDuel] Nakłada: [Burst] (licznik +1)
41. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
42. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
43. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakePoison] = 뱀 독 / Snake Venom
   EN: [OnSucceedAttack] Inflict 2 [SnakePoison]
   PL: [OnSucceedAttack] Nakłada: [SnakePoison] 2
45. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Reduce [BurstPoison] on target by 1
   PL: [OnSucceedAttack] [BurstPoison] celu: -1
48. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność powiązana 1051603 (ulepszenie 3) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność powiązana 1051603 (ulepszenie 4) — opis] [BeforeUse] [SnakeHeatMeursault]가 15 이상이면, '패사절명사난'으로 발동됨\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +<style="highlight">2</style>\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 피해량 +(자신의 [Breath] 위력)% (최대 30%)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WhenUse] 대상에게 [BurstPoison]이 있으면, 최종 위력 +1\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [SnakeHeatMeursault], [WhenUse], [SnakeStance], [Breath], [Burst], [BurstPoison], [WinDuel]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [SnakeHeatMeursault] = 패사암야[伯巳暗夜] / Headserpent's Shadowskulk [伯巳暗夜]; [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [BeforeUse] At 15+ [SnakeHeatMeursault], activate "Headserpent's Mortal Flurry" instead\n[WhenUse] If this unit has [SnakeStance], Final Power +<style="highlight">2</style>\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency on self)% damage (max 30%)</style>\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WhenUse] If target has [BurstPoison], Final Power +1\n[WinDuel] Inflict +1 [Burst] Count
   PL: [BeforeUse] Jeśli [SnakeHeatMeursault] na sobie wynosi co najmniej 15, aktywuje się jako ‘Śmiertelna nawałnica Pierwszego Węża’\n[WhenUse] Jeśli ma efekt [SnakeStance]: moc końcowa +<style="highlight">2</style>\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 2)</style>\n<style="highlight">[WhenUse] Obrażenia +(moc [Breath] na sobie)% (maks. 30%)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [SnakeStance] 3\n[WhenUse] Jeśli cel ma efekt [BurstPoison]: moc końcowa +1\n[WinDuel] Nakłada: [Burst] (licznik +1)
51. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
52. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)<style="highlight"></style>
53. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [SnakePoison] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SnakePoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakePoison] = 뱀 독 / Snake Venom
   EN: [OnSucceedAttack] Inflict 2 [SnakePoison]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [SnakePoison] 2<style="highlight"></style>
55. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Reduce [BurstPoison] on target by 1<style="highlight"></style>
   PL: [OnSucceedAttack] [BurstPoison] celu: -1<style="highlight"></style>
59. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność powiązana 1051603 (ulepszenie 4) — moneta 4, efekt 5 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 20% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Obrażenia od Przebicia równe 20% końcowych obrażeń tej monety</style>
62. [Umiejętność powiązana 1051604 (ulepszenia 1,4) — nazwa] 반축[反蹴]
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].name ; dataList[id=1051604].levelList[level=4].name
   limit: do 40 znaków
   EN: Reversal Kick [反蹴]
   PL: Kopnięcie z obrotu
63. [Umiejętność powiązana 1051604 (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [SnakeStance] 3 얻음\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [SnakeStance], [Breath]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [SnakeStance] next turn\n[StartBattle] Gain +2 [Breath] Count (2 times per turn)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje na następną turę: [SnakeStance] 3\n[StartBattle] Zyskuje: [Breath] (licznik +2) (2 razy na turę)
64. [Umiejętność powiązana 1051604 (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
65. [Umiejętność powiązana 1051604 (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [SnakeStance] 3 얻음\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 2회)\n<style="highlight">[StartBattle] [Breath] 4 얻음 (턴당 2회)\n[WhenUse] 자신의 [Breath] 위력이 10 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=4].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [SnakeStance], [Breath], [WhenUse]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [WhenUse] = [사용시] / [On Use]
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [SnakeStance] next turn\n[StartBattle] Gain +2 [Breath] Count (2 times per turn)\n<style="highlight">[StartBattle] Gain 4 [Breath] (2 times per turn)\n[WhenUse] At 10+ [Breath] Potency, Coin Power +1</style>
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje na następną turę: [SnakeStance] 3\n[StartBattle] Zyskuje: [Breath] (licznik +2) (2 razy na turę)\n<style="highlight">[StartBattle] Zyskuje: [Breath] 4 (2 razy na turę)\n[WhenUse] Jeśli [Breath] na sobie ma moc co najmniej 10: moc monety +1</style>
66. [Umiejętność powiązana 1051604 (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
67. [Umiejętność powiązana 1051605 (ulepszenia 3–4) — nazwa] 패사절명사난[伯巳絶命巳亂]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].name ; dataList[id=1051605].levelList[level=4].name
   limit: do 50 znaków
   EN: Headserpent's Mortal Flurry [伯巳絶命巳亂]
   PL: Śmiertelna nawałnica Pierwszego Węża
68. [Umiejętność powiązana 1051605 (ulepszenie 3) — opis] [WideAreaRampage]\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 피해량 +15%\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[EndSkill] [SnakeHeatMeursault] 15 소모\n[EndSkill] 공격이 적중한 모든 대상에게 [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [WhenUse], [SnakeStance], [Breath], [Burst], [WinDuel], [EndSkill], [SnakeHeatMeursault], [SnakePoison]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]; [EndSkill] = [공격 종료시] / [Attack End]; [SnakeHeatMeursault] = 패사암야[伯巳暗夜] / Headserpent's Shadowskulk [伯巳暗夜] …
   EN: [WideAreaRampage]\n[WhenUse] If this unit has [SnakeStance], deal +15% damage\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[EndSkill] Consume 15 [SnakeHeatMeursault] on self\n[EndSkill] Inflict 2 [SnakePoison] on all targets this unit hit
   PL: [WideAreaRampage]\n[WhenUse] Jeśli ma efekt [SnakeStance]: obrażenia +15%\n[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [SnakeStance] 3\n[WinDuel] Wszystkie cele: [Burst] (licznik +1)\n[EndSkill] Zużywa: [SnakeHeatMeursault] 15\n[EndSkill] Nakłada na wszystkie trafione cele: [SnakePoison] 2
69. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
72. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 4
74. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 3, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 4, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Umiejętność powiązana 1051605 (ulepszenie 3) — moneta 5, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Umiejętność powiązana 1051605 (ulepszenie 4) — opis] [WideAreaRampage]\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 피해량 +<style="highlight">30%</style>\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 피해량 +(자신의 [Breath] 위력)% (최대 30%)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[EndSkill] [SnakeHeatMeursault] 15 소모\n[EndSkill] 공격이 적중한 모든 대상에게 [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [WhenUse], [SnakeStance], [Breath], [Burst], [WinDuel], [EndSkill], [SnakeHeatMeursault], [SnakePoison]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [WinDuel] = [합 승리시] / [Clash Win]; [EndSkill] = [공격 종료시] / [Attack End]; [SnakeHeatMeursault] = 패사암야[伯巳暗夜] / Headserpent's Shadowskulk [伯巳暗夜] …
   EN: [WideAreaRampage]\n[WhenUse] If this unit has [SnakeStance], deal +<style="highlight">30</style>% damage\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency on self)% damage (max 30%)</style>\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[EndSkill] Consume 15 [SnakeHeatMeursault] on self\n[EndSkill] Inflict 2 [SnakePoison] on all targets this unit hit
   PL: [WideAreaRampage]\n[WhenUse] Jeśli ma efekt [SnakeStance]: obrażenia +<style="highlight">30%</style>\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 2)</style>\n<style="highlight">[WhenUse] Obrażenia +(moc [Breath] na sobie)% (maks. 30%)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [SnakeStance] 3\n[WinDuel] Wszystkie cele: [Burst] (licznik +1)\n[EndSkill] Zużywa: [SnakeHeatMeursault] 15\n[EndSkill] Nakłada na wszystkie trafione cele: [SnakePoison] 2
85. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)<style="highlight"></style>
88. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 4 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 4 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 4<style="highlight"></style>
90. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [BurstPoison] 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 3, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 3, efekt 5 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#4].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 4, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 4, efekt 4 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 5, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 5, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 5, efekt 3 — opis] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#2].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Umiejętność powiązana 1051605 (ulepszenie 4) — moneta 5, efekt 4 — opis] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 30%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 30% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Obrażenia od Przebicia równe 30% końcowych obrażeń tej monety</style>
103. [Pasywka bojowa [1051601] — nazwa] 흑수화[사] / 사 필두
   źródło: Passives.json :: dataList[id=1051601].name
   limit: do 60 znaków
   EN: Heishou Mutation [Si] / Si Branch Adept
   PL: Mutacja Heishou [Si] / Przodownik Gałęzi Si
104. [Pasywka bojowa [1051601] — opis] 자신을 포함한 아군이 대상의 [BurstPoison]을 감소시킨 만큼 [SnakeHeatMeursault] 얻음\n전투 종료시 자신의 [Breath] 횟수만큼 [SnakeHeatMeursault] 얻음 (최대 3)\n\n자신의 [SnakeStance]당 피해량 +5% (최대 15%)\n대상에게 [BurstPoison]이 있으면, 피해량 +5%
   źródło: Passives.json :: dataList[id=1051601].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [BurstPoison], [SnakeHeatMeursault], [Breath], [SnakeStance]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】; [SnakeHeatMeursault] = 패사암야[伯巳暗夜] / Headserpent's Shadowskulk [伯巳暗夜]; [Breath] = 호흡 / Poise; [SnakeStance] = 사완 / Serpent Arm
   EN: When allies, including this unit, reduce [BurstPoison] on targets, gain [SnakeHeatMeursault] equal to the amount reduced\nCombat End: Gain [SnakeHeatMeursault] equal to [Breath] Count on self (max 3)\n\nDeal +5% damage for every [SnakeStance] on self (max 15%)\nIf target has [BurstPoison], deal +5% damage
   PL: Zyskuje [SnakeHeatMeursault] o wartości równej temu, o ile ta jednostka i sojusznicy zmniejszą [BurstPoison] celu\nNa koniec walki zyskuje [SnakeHeatMeursault] o wartości równej licznikowi [Breath] na sobie (maks. 3)\n\nObrażenia +5% za każdy punkt efektu [SnakeStance] na sobie (maks. 15%)\nJeśli cel ma efekt [BurstPoison]: obrażenia +5%
105. [Pasywka bojowa [1051602] — nazwa] 암림출아[暗林出牙]
   źródło: Passives.json :: dataList[id=1051602].name
   limit: do 70 znaków
   EN: Past the Penumbra, a Fang Slithers into View [暗林出牙]
   PL: Z mrocznego lasu wysuwa się kieł
106. [Pasywka bojowa [1051602] — opis] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 기본 스킬 최종 위력 +2\n- <H사> 소속 아군 인격에게 [HeishouCombo]을 명령했으면, 해당 인격에게 [AttackDmgUp] 2 부여\n- <H사> 소속 아군 인격이 대기 해제 또는 복귀했으면, 해당 인격에게 [AttackDmgUp] 2 부여\n\n대기 해제 또는 복귀로 등장한 턴에 [SnakeStance] 3, [Breath] 횟수 3 얻음
   źródło: Passives.json :: dataList[id=1051602].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouCombo], [HeishouComboCountHonglu], [AttackDmgUp], [SnakeStance], [Breath]
   znaczenie tagów: [HeishouCombo] = 존명 / Exalted Command; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [AttackDmgUp] = 피해량 증가 / Damage Up; [SnakeStance] = 사완 / Serpent Arm; [Breath] = 호흡 / Poise
   EN: When activating [HeishouCombo] with The Lord of Hongyuan Hong Lu, Hong Lu gains the following as the [HeishouComboCountHonglu] effect:\n- Base Skill Final Power +2\n- When bestowing [HeishouCombo] on allied <H Corp.> Identities, apply 2 [AttackDmgUp] on the said Identity\n- When an allied <H Corp.> Identity Substitutes in or Returns to the field, apply 2 [AttackDmgUp] on the said Identity\n\nOn the turn this unit Substituted in or Returned to the field, gain 3 [SnakeStance] and +3 [Breath] Count
   PL: Gdy z Hong Lu (Władca Hongyuan) aktywuje się [HeishouCombo], Hong Lu (Władca Hongyuan) dzięki efektowi [HeishouComboCountHonglu] zyskuje:\n- Moc końcowa umiejętności bazowych +2\n- Po wydaniu rozkazu [HeishouCombo] sojuszniczej Tożsamości <H Corp.> nakłada na nią: [AttackDmgUp] 2\n- Po wyjściu z rezerwy lub powrocie sojuszniczej Tożsamości <H Corp.> nakłada na nią: [AttackDmgUp] 2\n\nW turze wejścia z rezerwy lub powrotu zyskuje: [SnakeStance] 3, [Breath] (licznik +3)
107. [Pasywka wsparcia [1051621] — nazwa] 금적금왕[擒賊擒王]
   źródło: Passives.json :: dataList[id=1051621].name
   limit: do 60 znaków
   EN: To Fell Your Enemies, Slay Their King [擒賊擒王]
   PL: Chcąc rozbić bandę, pojmij herszta
108. [Pasywka wsparcia [1051621] — opis] 전투 시작시 편성 순서가 가장 빠른 아군 인격 1명의 [Breath] 횟수 2 증가
   źródło: Passives.json :: dataList[id=1051621].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Combat Start: The ally with the earliest Deployment order gains +2 [Breath] Count
   PL: Na początku walki 1 sojusznicza Tożsamość najwcześniejsza w składzie: [Breath] (licznik +2)
109. [Kwestia głosowa [get_10516_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=get_10516_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
110. [Kwestia głosowa [get_10516_1] (Identity Acquisition)] 간밤. 비늘이 벌어지고, 사독이 침상을 적셨다. …흑수 선인을 찾아뵐 때가 돌아온 것 같다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=get_10516_1].dlg
   limit: do 200 znaków
   EN: Overnight. My scales split open, and snake venom seeped through and soaked the bedding. ... It seems my next audience with the Heishou-Xianren is due.
   PL: Nocą. Łuski się rozchyliły, wężowy jad zmoczył posłanie. …Zdaje się, że znów pora stawić się u Niebiańskiego Starszego Heishou.
111. [Kwestia głosowa [lobby_morning_10516_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_morning_10516_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
112. [Kwestia głosowa [lobby_morning_10516_1] (Morning Greeting)] 평명. 날이 밝자, 간밤에 거둔 수급을 장대에 걸어 올리게 하였다. 홍원의 모든 이가 주군의 뜻을 헤아릴 수 있도록.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_morning_10516_1].dlg
   limit: do 290 znaków
   EN: Sunrise. When the morning light peeked over the horizon, the snakes were ordered to collect the heads severed overnight and hang them from the far ends of long poles. It was to proclaim my lord's will to the people of Hongyuan.
   PL: Świt. Gdy się rozwidniło, kazałem zawiesić na tyczkach głowy zebrane nocą. By wszyscy w Hongyuan mogli pojąć wolę naszego pana.
113. [Kwestia głosowa [lobby_noon_10516_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_noon_10516_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
114. [Kwestia głosowa [lobby_noon_10516_1] (Afternoon Greeting)] 정오. 표적은 스무날 하고도 아흐레 동안 단 하루도 거르지 않고 '동파식잔'의 홍소육으로 중식을 해결했다. 한때 나 또한 그 맛을 즐겼으나, 사환을 받은 뒤로는 그 향이 거북하여 입에 댄 적이 없다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_noon_10516_1].dlg
   limit: do 410 znaków
   EN: Midday. The target once again dined at "Dongpo Eatery," ordering hongshaorou for lunch as he had done so for 20 and 9 days since the turning of the months. Though I had once enjoyed the dish's flavor, regular infusion of the Si Bolus has made its aroma too overwhelming to savor. I have stopped partaking in it since.
   PL: Południe. Przez dwadzieścia dziewięć dni cel bez wyjątku jadał obiad w ‘Jadłodajni Dongpo’: hongshaorou. Niegdyś i ja lubiłem ten smak, lecz odkąd przyjąłem pigułkę Si, zapach mi nie służy i nie biorę go do ust.
115. [Kwestia głosowa [lobby_night_10516_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_night_10516_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
116. [Kwestia głosowa [lobby_night_10516_1] (Evening Greeting)] 야반. 삼십오일 만에 휘파람 소리가 들려왔다. 대관원의 그 누구도 야밤에 휘파람을 쉬이 불지 아니할 터. 군주의 패도에도… 마침내 뱀이 나설 자리가 생긴 듯하다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=lobby_night_10516_1].dlg
   limit: do 310 znaków
   EN: Nightnoon. We caught a whistling in the air for the first time in 35 days. Indeed, no soul in Daguanyuan dares whistle at such small hours of the night; at last, we snakes have found a ravine to slither on our lord's Path of the Hegemon.
   PL: Głęboka noc. Po trzydziestu pięciu dniach rozległ się gwizd. Nikt w Daguanyuan nie gwiżdże beztrosko o tej porze. Zdaje się, że na drodze hegemona, którą kroczy Władca… wreszcie znalazło się miejsce dla węży.
117. [Kwestia głosowa [smalltalk_10516_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
118. [Kwestia głosowa [smalltalk_10516_1] (Chatter #1)] 주군께서 뛰어난 뱀이란 무엇이냐 물으셨기에, 사모에 능한 것이 삼류, 사완에 능한 것이 이류, 암습에 능한 것이 일류라 답하였다. 그러자 주군께서 일류의 뱀은 무엇을 할 수 있느냐 되물으셨다. 이에 감히 아뢰길, 독을 써도 은이 변치 아니하고, 마지막 술 한잔을 넘기는 순간에도 제 목이 떨어진 줄 모르게 한다고 하였다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_1].dlg
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: My lord was curious to know what it is that makes an excellent snake. I replied thusly: "Third-rate snakes are adept with the shemao, second-rates with the serpent arm, and the first-rate with ambush from the dark. \nMy lord then asked what the abilities of a first-rate snake are. To that I dared reply thusly: the venom of a first-rate snake is so subtle that it could poison a plate without tarnishing the silver, and the keenness of its blade is such that a man may drink his last cup of wine and never perceive that his head has been hewn.
   PL: Nasz pan zapytał, czym jest wybitny wąż; odparłem, że biegły w wężowej włóczni jest trzeciorzędny, biegły w wężowym ramieniu drugorzędny, a biegły w skrytym ataku pierwszorzędny.\nWtedy nasz pan zapytał, co potrafi pierwszorzędny wąż. Ośmieliłem się odrzec, że użyje trucizny, a srebro nie pociemnieje, i że ofiara nawet przy ostatnim łyku wina nie spostrzeże, iż spadła jej głowa.
119. [Kwestia głosowa [smalltalk_10516_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
120. [Kwestia głosowa [smalltalk_10516_2] (Chatter #2)] 새끼 뱀들이 사완의 구조에 대해 물었다. 사완은 벌어진 비늘 사이 흐르는… 아무리 촌각을 다투는 일이라 한들, 필두의 거처에 기별도 없이 들어온 이상, 타당한 이유가 있어야 할 것이다. …사환을 환째 씹어 삼켰다, 라. …속히 그 뱀에게 안내하도록.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_2].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Snakelets came to me, inquiring about the workings of the serpent arm. I explained that the basic principle of a serpent arm's structure lies in the fluid that flows between our scales—\nYou had best come with a justifiable reason for barging into an Adept's chambers without so much as a knock, no matter how urgent it may be.\n... She chewed up a whole Si Bolus and swallowed it? Lead the way to that snake at once.
   PL: Młode węże zapytały o budowę wężowego ramienia. Wężowe ramię to płyn, który krąży między rozchylonymi łuskami… Choćby sprawa była najpilniejsza, skoro wszedłeś do kwatery Przodownika bez zapowiedzi, musisz mieć słuszny powód.\n…Przeżuła i połknęła pigułkę Si w całości, powiadasz. …Prowadź mnie natychmiast do tego węża.
121. [Kwestia głosowa [smalltalk_10516_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
122. [Kwestia głosowa [smalltalk_10516_3] (Chatter #3)] 묘의 필두가 사사물(巳四勿)이 무엇인가 물었다. 답할 이유가 없기에 답하지 아니하였으나, 주군께서 재차 물으셨다. 하여 감히 답하길, 사사물(巳四勿)이란 헛되이 묻고, 듣고, 말하고, 움직이는 것이라. 이는 옛 선인 때부터 내려온 뱀의 네 가지 금기다. 답이 끝나자 묘의 필두가 평하길, 이를 지키는 뱀을 본 적이 없다 하였다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_3].dlg
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Adept of Mao has asked me to speak the "four nots" of snakes. Though I withheld the answer for want of a cause to give it, I was compelled to provide one when my lord repeated the question. I replied thusly: The four nots of snakes are, as commanded by the ancestral Xianren, "ask not without cause, hear not without cause, speak not without cause, and act not without cause."\nUpon my concluding, the Adept of Mao noted: "I have not once known a snake who adheres to such principles."
   PL: Przodownik Gałęzi Mao zapytała, czym są cztery ‘nie’ węża. Nie miałem powodu odpowiadać, więc nie odpowiedziałem, lecz nasz pan zapytał ponownie. Ośmieliłem się więc odrzec, że cztery ‘nie’ węża to: na próżno nie pytać, nie słuchać, nie mówić i nie ruszać się. To cztery zakazy węży, przekazywane od dawnych Niebiańskich Starszych.\nGdy skończyłem, Przodownik Gałęzi Mao zauważyła, że nie widziała jeszcze węża, który by ich przestrzegał.
123. [Kwestia głosowa [smalltalk_10516_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
124. [Kwestia głosowa [smalltalk_10516_4] (Post-Uptie Chat 1)] 재갈을 거머쥔 자가 휘두르는 대로, 찌르는 대로 향할 뿐. 주인이 바뀌었다 한들, 달라질 것은 없습니다. 사모가 생각을 가지면, 날이 무뎌지므로.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_4].dlg
   limit: do 280 znaków
   EN: I swing as the leashholder swings, and stab where he aims. The fact that the hand that wields the leash has changed is immaterial to us; the shemao does not contemplate, for thought is the rust that dulls the blade.
   PL: Idę tylko tam, dokąd zamachnie się i pchnie ten, kto dzierży cugle. Choćby zmienił się pan, nic się nie zmieni. Gdy wężowa włócznia zaczyna myśleć, tępieje jej ostrze.
125. [Kwestia głosowa [smalltalk_10516_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
126. [Kwestia głosowa [smalltalk_10516_5] (Post-Uptie Chat 2)] 관내에 발을 들인 망령된 것을 타초경사(打草驚蛇)의 예로 삼으라 하셨으니, 뱀은 충실히 그 뜻을 전할 뿐.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=smalltalk_10516_5].dlg
   limit: do 200 znaków
   EN: The snakes carry out the will of our lord as spoken: trespassers are to be made examples of, as one strikes the bush to startle the lurking snake (打草驚蛇).
   PL: Nasz pan kazał uczynić z zuchwalców, którzy wtargnęli na nasz teren, przykład wedle zasady ‘uderz w trawę, a spłoszysz węża’, więc wąż wiernie przekazuje jego wolę.
127. [Kwestia głosowa [neglect_10516_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=neglect_10516_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
128. [Kwestia głosowa [neglect_10516_1] (Idle)] 막간. 주군께서 명을 내리지 아니하셨다. 사를 쉬게 하고 팔을 가다듬었다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=neglect_10516_1].dlg
   limit: do 180 znaków
   EN: Lull. No command was forthcoming from my lord. I allowed the Si a moment's respite and took the opportunity to inspect and dress my arm.
   PL: Przerwa. Nasz pan nie wydał rozkazu. Dałem wężom odpocząć i opatrzyłem ramię.
129. [Kwestia głosowa [gacksung_10516_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=gacksung_10516_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
130. [Kwestia głosowa [gacksung_10516_1] (Uptying)] 혀가 굳기 전에, 읊어야 할 것이다. 주군께서 네 절명시를 듣고자 하셨으니.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=gacksung_10516_1].dlg
   limit: do 120 znaków
   EN: Speak fast, before your tongue falls numb. My lord wishes to hear your death poem.
   PL: Recytuj, nim zdrętwieje ci język. Nasz pan życzy sobie usłyszeć twój wiersz pożegnalny.
131. [Kwestia głosowa [formation_10516_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=formation_10516_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
132. [Kwestia głosowa [formation_10516_1] (Deployment)] 사 필두, 파고들겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=formation_10516_1].dlg
   limit: do 120 znaków
   EN: Si Adept reporting. Commencing infiltration.
   PL: Przodownik Gałęzi Si, wnikam.
133. [Kwestia głosowa [battleentry_10516_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battleentry_10516_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
134. [Kwestia głosowa [battleentry_10516_1] (Stage Entry)] 암림출아(暗林出牙). 그늘 아래 숨어들어.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battleentry_10516_1].dlg
   limit: do 120 znaków
   EN: Past the penumbra, a fang slithers into view (暗林表牙). Become one with the shadow.
   PL: Z mrocznego lasu wysuwa się kieł. Wślizgnijcie się w cień.
135. [Kwestia głosowa [battle_select_10516_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_select_10516_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
136. [Kwestia głosowa [battle_select_10516_1] (Viewed in Battle)] 순간을 기다리며.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_select_10516_1].dlg
   limit: do 120 znaków
   EN: Coiled to strike.
   PL: Czekam na właściwą chwilę.
137. [Kwestia głosowa [battle_endcommand_10516_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_endcommand_10516_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
138. [Kwestia głosowa [battle_endcommand_10516_1] (Commencing Attack)] 금적금왕(擒賊擒王). 머리를 노려라.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_endcommand_10516_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To fell your enemies, slay their king (擒賊擒王).\nAim for the head.
   PL: Chcąc rozbić bandę, pojmij herszta.\nCelujcie w głowę.
139. [Kwestia głosowa [battle_enemy_break_10516_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_enemy_break_10516_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
140. [Kwestia głosowa [battle_enemy_break_10516_1] (Enemy Stagger)] 숨이 가빠 보이는군.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_enemy_break_10516_1].dlg
   limit: do 120 znaków
   EN: Your breathing appears labored.
   PL: Zdaje się, że brak ci tchu.
141. [Kwestia głosowa [battle_break_10516_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_break_10516_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
142. [Kwestia głosowa [battle_break_10516_1] (Staggered)] …꼬리를 밟혔군.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_break_10516_1].dlg
   limit: do 120 znaków
   EN: ... We've been tailed.
   PL: …Ktoś nadepnął nam na ogon.
143. [Kwestia głosowa [battle_kill_10516_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_kill_10516_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
144. [Kwestia głosowa [battle_kill_10516_1] (Enemy Killed)] 스며든 이상 당연지사다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_kill_10516_1].dlg
   limit: do 120 znaków
   EN: Once the venom had seeped in, the result was inevitable.
   PL: Skoro jad wsiąkł, rzecz oczywista.
145. [Kwestia głosowa [battle_dead_10516_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_dead_10516_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
146. [Kwestia głosowa [battle_dead_10516_1] (Death)] 너무 급히… 기어나온 것인가…
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_dead_10516_1].dlg
   limit: do 120 znaków
   EN: Perhaps impatience has... hurried my slithering...
   PL: Czyżbym… zbyt pospiesznie… wypełzł…
147. [Kwestia głosowa [choice_success_p_10516_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=choice_success_p_10516_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
148. [Kwestia głosowa [choice_success_p_10516_2] (Check Passed)] 수단을 가리지 않았기에.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=choice_success_p_10516_2].dlg
   limit: do 120 znaków
   EN: By whatever means necessary.
   PL: Bo nie przebierałem w środkach.
149. [Kwestia głosowa [choice_fail_n_10516_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=choice_fail_n_10516_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
150. [Kwestia głosowa [choice_fail_n_10516_1] (Check Failed)] 사족이었는가.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=choice_fail_n_10516_1].dlg
   limit: do 120 znaków
   EN: Feet painted on a snake, then.
   PL: Dorysowałem wężowi nogi?
151. [Kwestia głosowa [battle_clear_10516_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_clear_10516_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
152. [Kwestia głosowa [battle_clear_10516_1] (Victory Cry)] 소기의 목적은 달성되었으나, 손실이 있었다. 이는 새로이 모시는 주군의 뜻을 온전히 헤아리지 못한 탓으로 보인다. 날이 밝는대로 선인께 새로 받은 환을 녹여 뱀의 머릿수를 채우고, 수련을 게을리하지 않기로 했다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_clear_10516_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We accomplished what we set out to do, yet not without casualties. This likely stems from our failure to comprehensively understand the will of our new lord, whom we had recently begun to serve.\nTomorrow, at the first break of daylight, I will replenish the ranks of snakes with the Boluses newly bestowed by our Xianren and hone our skills without rest.
   PL: Zamierzony cel osiągnięto, lecz nie bez strat. Zdaje się, że to dlatego, iż nie pojęliśmy w pełni woli nowego pana, któremu służymy.\nGdy tylko się rozwidni, rozpuszczę nowe pigułki od Niebiańskiego Starszego, uzupełnię liczbę węży i nie zaniedbam ćwiczeń.
153. [Kwestia głosowa [battle_clear_ex_10516_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_clear_ex_10516_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
154. [Kwestia głosowa [battle_clear_ex_10516_1] (Extra Conditions Fulfilled)] 주군께서 패도가 아닌 정도를 택하셨다면, 이뤄내지 못할 결과였을 터. 뱀은 오늘과 같이 수단과 방법을 고르지 아니할 것입니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_clear_ex_10516_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only my lord, who walks the Path of the Hegemon, could have brought about such an outcome; those who walk the Path of Righteousness dare not do what is necessary.\nAs you have observed, my lord, your snakes will rule out no means in executing your commands.
   PL: Gdyby mój pan obrał drogę prawości, a nie hegemona, ten wynik byłby nieosiągalny.\nWęże, tak jak dziś, nie będą przebierać ani w środkach, ani w sposobach.
155. [Kwestia głosowa [battle_defeat_10516_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_defeat_10516_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
156. [Kwestia głosowa [battle_defeat_10516_1] (Defeat Wail)] 꼬인 것을 풀기엔 늦었으니, 꼬리를 자르는 수밖에. 남은 뱀은… 허물을 벗고 흩어지도록.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Heishou_10516.json :: dataList[id=battle_defeat_10516_1].dlg
   limit: do 160 znaków
   EN: It is too late to untangle this knot; let us cut tail and flee. Surviving snakes... are to shed their skins and scatter.
   PL: Na rozplątanie tego węzła za późno, pozostaje odciąć ogon. Ocalałe węże… niech zrzucą skórę i się rozproszą.
