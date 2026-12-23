# Grzesznik #04: Ryōshū — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Ryōshū** (료슈) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Drifting Blade of Hongyuan — Ryōshū — 홍원 방랑무사
- ID Tożsamości: `10413` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 82 · szybkość: 3–6 / 4–6 / 4–7 / 4–7
- odporności: Slash ×2 (Fatal), Penetrate ×0,5 (Endured), Hit ×1 (Normal) · słowa kluczowe: Poise, Rupture

1. [Karta Tożsamości — tytuł] 홍원 방랑무사
   źródło: Personalities.json :: dataList[id=10413].title
   limit: do 40 znaków
   EN: Drifting Blade of Hongyuan
   PL: Wędrowny szermierz z Hongyuan
2. [Karta Tożsamości — nazwa] 료슈
   źródło: Personalities.json :: dataList[id=10413].name
   limit: do 40 znaków
   EN: Ryōshū
   PL: Ryōshū
3. [Karta Tożsamości — nazwa z tytułem] 료슈
   źródło: Personalities.json :: dataList[id=10413].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 료슈의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10413].desc
   limit: do 120 znaków
   EN: Ryōshū's 13th Identity
   PL: Trzynasta Tożsamość Ryōshū
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 어이, 물러서라
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=1].name ; dataList[id=1041301].levelList[level=2].name ; dataList[id=1041301].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Hey, Back Off
   PL: Hej, odsuń się
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 1 증가\n[OnDirectAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnDirectAttack], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]; [Burst] = 파열 / Rupture
   EN: [WhenUse] Gain +1 [Breath] Count\n[OnDirectAttack] Inflict +1 [Burst] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +1)\n[OnDirectAttack] Nakłada: [Burst] (licznik +1)
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
8. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 1 증가\n[OnDirectAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst], [OnDirectAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] on self + [Burst] on target), Coin Power +1</style>\n[WhenUse] Gain +1 [Breath] Count\n[OnDirectAttack] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Gdy suma mocy [Breath] na sobie i [Burst] celu to min. 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +1)\n[OnDirectAttack] Nakłada: [Burst] (licznik +1)
9. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">2</style>
10. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 1 증가\n[OnDirectAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst], [OnDirectAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [OnDirectAttack] = [일방 공격 시] / [On Unopposed Attack]
   EN: <style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Burst] on target) (max 2)</style>\n[WhenUse] Gain +1 [Breath] Count\n[OnDirectAttack] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] Moc monety +1 za każde 6 sumy mocy [Breath] na sobie i [Burst] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +1)\n[OnDirectAttack] Nakłada: [Burst] (licznik +1)
11. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] <style="highlight">크리티컬 피해량 +20%</style>
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">+20% Damage on Critical Hit</style>
   PL: <style="highlight">Obrażenia krytyczne +20%</style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 3 — opis] <style="highlight">[CriticalOnSucceedAttack] [Burst] 1 부여</style>
   źródło: Skills_personality-04.json :: dataList[id=1041301].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Burst]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict 1 [Burst]</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] Nakłada: [Burst] 1</style>
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 명기누골[銘肌鏤骨]
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].name ; dataList[id=1041302].levelList[level=2].name ; dataList[id=1041302].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Engraved in Flesh and Bone [銘肌鏤骨]
   PL: Wyryte w ciele i kościach
15. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] (대상의 [Burst] / 5) + 1 만큼 [Breath] 얻음 (최대 6. 소수점 버림)
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain [Breath] equal to (([Burst] on target / 5) + 1) (max 6; rounded down)
   PL: [OnSucceedAttack] Zyskuje: [Breath] o wartości ([Burst] celu / 5) + 1 (maks. 6, w dół)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Burst]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Burst] = 파열 / Rupture
   EN: [CriticalOnSucceedAttack] Inflict 1 [Burst]
   PL: [CriticalOnSucceedAttack] Nakłada: [Burst] 1
20. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] on self + [Burst] on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: <style="highlight">[WhenUse] Gdy suma mocy [Breath] na sobie i [Burst] celu to min. 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
21. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +<style="highlight">2</style>)
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] (대상의 [Burst] / 5) + 1 만큼 [Breath] 얻음 (최대 6. 소수점 버림)<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain [Breath] equal to (([Burst] on target / 5) + 1) (max 6; rounded down)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] o wartości ([Burst] celu / 5) + 1 (maks. 6, w dół)<style="highlight"></style>
23. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=2].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Burst]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Burst] = 파열 / Rupture
   EN: [CriticalOnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
25. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: <style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Burst] on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count
   PL: <style="highlight">[WhenUse] Moc monety +1 za każde 6 sumy mocy [Breath] na sobie i [Burst] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +2)
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)<style="highlight"></style>
27. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] (대상의 [Burst] / 5) + <style="highlight">2</style> 만큼 [Breath] 얻음 (최대 6. 소수점 버림)
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain [Breath] equal to (([Burst] on target / 5) + <style="highlight">2</style>) (max 6; rounded down)
   PL: [OnSucceedAttack] Zyskuje: [Breath] o wartości ([Burst] celu / 5) + <style="highlight">2</style> (maks. 6, w dół)
28. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] <style="highlight">크리티컬 피해량 +20%</style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041302].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 가척아원[加斥我援]
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].name ; dataList[id=1041303].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Aiding Strike [加斥我援]
   PL: Uderzenie na odsiecz
32. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] [ProtectStanceRyoshu] 2 얻음\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ProtectStanceRyoshu], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ProtectStanceRyoshu] = 호위태세 / Protector's Stance; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Gain 2 [ProtectStanceRyoshu]\n[WhenUse] If target has 3+ types of negative effects, Final Power +1\n[WhenUse] At 6+ ([Breath] on self + [Burst] on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [Breath]
   PL: [WhenUse] Zyskuje: [ProtectStanceRyoshu] 2\n[WhenUse] Jeśli cel ma co najmniej 3 negatywne efekty: moc końcowa +1\n[WhenUse] Gdy suma mocy [Breath] na sobie i [Burst] celu to min. 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [Breath] 3
33. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
34. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnStartCoin] (자신의 [Breath] 위력 + 대상의 [Burst] 위력) 1당 크리티컬 피해량 +2% (최대 100%)
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Breath], [Burst]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [OnStartCoin] Deal +2% damage on Critical Hit for every ([Breath] on self + [Burst] on target) (max 100%)
   PL: [OnStartCoin] Obrażenia krytyczne +2% za każdy punkt sumy mocy [Breath] na sobie i [Burst] celu (maks. 100%)
39. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=3].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] [ProtectStanceRyoshu] 2 얻음\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 최종 위력 +1\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ProtectStanceRyoshu], [Breath], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ProtectStanceRyoshu] = 호위태세 / Protector's Stance; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [WhenUse] Gain 2 [ProtectStanceRyoshu]\n[WhenUse] If target has 3+ types of negative effects, Final Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Burst] on target) (max 2)</style>\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [Breath]
   PL: [WhenUse] Zyskuje: [ProtectStanceRyoshu] 2\n[WhenUse] Jeśli cel ma co najmniej 3 negatywne efekty: moc końcowa +1\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 sumy mocy [Breath] na sobie i [Burst] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n[WhenUse] Zyskuje: [Breath] 3
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
43. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnStartCoin] (자신의 [Breath] 위력 + 대상의 [Burst] 위력) 1당 크리티컬 피해량 +2% <style="highlight">(최대 120%)</style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Breath], [Burst]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: [OnStartCoin] Deal +2% damage on Critical Hit for every ([Breath] on self + [Burst] on target) <style="highlight">(max 120%)</style>
   PL: [OnStartCoin] Obrażenia krytyczne +2% za każdy punkt sumy mocy [Breath] na sobie i [Burst] celu <style="highlight">(maks. 120%)</style>
47. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041303].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Obrona (ulepszenia 1,4) — nazwa] 호위
   źródło: Skills_personality-04.json :: dataList[id=1041304].levelList[level=1].name ; dataList[id=1041304].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Sentinel
   PL: Straż
49. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] [ProtectStanceRyoshu] 2 얻음\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10%당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WinDuel] 대상의 [Burst]만큼 [Breath] 얻음 (최대 5, 턴당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041304].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [ProtectStanceRyoshu], [WhenUse], [WinDuel], [Burst], [Breath]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ProtectStanceRyoshu] = 호위태세 / Protector's Stance; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [CanDuelGuard]\n[StartBattle] Gain 2 [ProtectStanceRyoshu]\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WinDuel] Gain [Breath] by [Burst] on target (max 5; once per turn)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [ProtectStanceRyoshu] 2\n[WhenUse] Za każde 10% HP łącznie utraconego w tej walce poziom obrony tej umiejętności +1 (maks. 6, wg maks. HP w chwili aktywacji)\n[WinDuel] Zyskuje: [Breath] o wartości efektu [Burst] celu (maks. 5, 1 raz na turę)
50. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-04.json :: dataList[id=1041304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
51. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] [ProtectStanceRyoshu] 2 얻음\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10%당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WinDuel] 대상의 [Burst]만큼 [Breath] 얻음 (최대 5, 턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041304].levelList[level=4].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [ProtectStanceRyoshu], [WhenUse], [WinDuel], [Burst], [Breath]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ProtectStanceRyoshu] = 호위태세 / Protector's Stance; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [CanDuelGuard]\n[StartBattle] Gain 2 [ProtectStanceRyoshu]\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WinDuel] Gain [Breath] by [Burst] on target (max 5; once per turn)<style="highlight"></style>
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [ProtectStanceRyoshu] 2\n[WhenUse] Za każde 10% HP łącznie utraconego w tej walce poziom obrony tej umiejętności +1 (maks. 6, wg maks. HP w chwili aktywacji)\n[WinDuel] Zyskuje: [Breath] o wartości efektu [Burst] celu (maks. 5, 1 raz na turę)<style="highlight"></style>
52. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
53. [Pasywka bojowa (od ulepszenia 1) — nazwa] 군.가.곁.좋\n(군주라… 그런 가능성에서 곁을 지켰다면 더할 나위 없이 좋았겠군.)
   źródło: Passives.json :: dataList[id=1041302].name
   limit: do 90 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I.L.T.L.T.\n(I would've Liked to walk The Lord's path Together)
   PL: S.U.B.W.\n(Stać u boku władcy… nic lepszego bym nie chciała.)
54. [Pasywka bojowa (od ulepszenia 1) — opis] 자신을 제외한 아군의 스킬이 적에게 적중하면, 해당 공격 종료시 ‘어이, 물러서라’로 일방 공격 (턴 당 1회)\n\n대기해제 또는 복귀로 등장한 턴에 [ProtectStanceRyoshu] 2 얻음\n홍원 군주 홍루의 ‘흑수군주’ 패시브 효과로 일방공격 명령 받을 때 흑수 또는 가씨 가문 소속으로 간주함
   źródło: Passives.json :: dataList[id=1041302].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [ProtectStanceRyoshu]
   znaczenie tagów: [ProtectStanceRyoshu] = 호위태세 / Protector's Stance
   EN: When another ally's Skill hits an enemy: After that Attack, use "Hey, Back Off" as an Unopposed Attack against the enemy (once per turn)\n\nIn the same turn this unit Substituted in or Returned to the battlefield, gain 2 [ProtectStanceRyoshu]\nWhen this unit activates an Unopposed Attack due to The Lord of Hongyuan Hong Lu's "The Heishou Lord" Passive, treat this unit as if it has "Heishou Pack" or "Jia Family" Trait Keywords
   PL: Gdy umiejętność innego sojusznika trafi wroga, po tym ataku atakuje go jednostronnie: ‘Hej, odsuń się’ (1 raz na turę)\n\nW turze wejścia z rezerwy lub powrotu na pole walki zyskuje: [ProtectStanceRyoshu] 2\nGdy pasywka ‘Władca Heishou’ Władcy Hongyuan Hong Lu nakazuje atak jednostronny, ta jednostka liczy się jako należąca do Heishou lub rodu Jia
55. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 아군이 공격한 적에게 스킬 1로 일방공격
   źródło: Passives.json :: dataList[id=1041302].summary
   limit: do 120 znaków
   EN: Use Skill 1 as an Unopposed Attack against the enemy an ally attacked
   PL: Atak jednostronny Umiejętnością 1 na wroga zaatakowanego przez sojusznika
56. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Pride) — nazwa] 협객
   źródło: Passives.json :: dataList[id=1041301].name
   limit: do 40 znaków
   EN: Loyal Warrior
   PL: Rycerski wojownik
57. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Pride) — opis] 적이 아군을 공격하여 해당 아군이 사망했거나 체력이 25% 미만이면, 해당 공격 종료시 홍원 방랑무사 료슈가 ‘가척아원’으로 해당 적 일방 공격 (전투 당 1회)\n- 홍원 군주 홍루는 횟수 제한을 초과하여 이 효과 1회 추가 발동 가능\n\n‘군.가.곁.좋’ 패시브 효과로 ‘어이, 물러서라’ 발동 시, 해당 스킬 크리티컬 피해량 +30%. 자신을 제외한 정신력이 가장 낮은 아군 1명의 정신력 2 ~ 4 회복 (턴 당 1회. 정신력이 -40 이하인 아군 제외)
   źródło: Passives.json :: dataList[id=1041301].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If an ally is killed by enemy attack, or if the attacked ally's HP is at less than 25% after the attack: After that Attack, Drifting Blade of Hongyuan Ryōshū uses "Aiding Strike" as an Unopposed Attack against that enemy (once per Encounter)\n- The Lord of Hongyuan Hong Lu may activate this effect 1 more time past its usage limit\n\nIf "Hey, Back Off" is activated via the Passive 'I.L.T.L.T', the Skill deals +30% damage on Critical Hit and heals 2~4 SP for 1 other ally with the lowest SP (once per turn; excluding allies at -40 or lower SP)
   PL: Jeśli po ataku wroga sojusznik ginie lub ma poniżej 25% HP, po tym ataku Wędrowny szermierz z Hongyuan Ryōshū atakuje tego wroga jednostronnie: ‘Uderzenie na odsiecz’ (1 raz na walkę)\n- Władca Hongyuan Hong Lu może aktywować ten efekt 1 raz ponad limit\n\nGdy przez pasywkę ‘S.U.B.W.’ uruchamia się ‘Hej, odsuń się’: obrażenia krytyczne tej umiejętności +30%, a 1 inny sojusznik z najniższą Poczytalnością odzyskuje 2 ~ 4 pkt (1 raz na turę, poza sojusznikami z Poczytalnością -40 lub niższą)
58. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Pride) — podsumowanie] 아군이 치명적인 피해를 받으면, 공격자에게 스킬 3 사용. 상시 패시브 효과로 발동하는 스킬 1 강화
   źródło: Passives.json :: dataList[id=1041301].summary
   limit: do 160 znaków
   EN: When an ally is hit by a fatal attack, use Skill 3 against the Attacker. Enhance Skill 1 used by the always-active Passive
   PL: Gdy sojusznik otrzymuje śmiertelne obrażenia, używa Umiejętności 3 na atakującym. Wzmacnia Umiejętność 1 z pasywki stałej
59. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Glut., posiadane 3× Pride) — nazwa] 방랑
   źródło: Passives.json :: dataList[id=1041321].name
   limit: do 40 znaków
   EN: Drifter
   PL: Tułaczka
60. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Glut., posiadane 3× Pride) — opis] 전투 시작시 편성 순서가 가장 빠른 아군 1명이 자신의 [Breath] 위력 1당 보호막 1 얻음 (최대 10)
   źródło: Passives.json :: dataList[id=1041321].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Combat Start: The ally with the earliest Deployment order gains 1 Shield for every [Breath] on self (max 10)
   PL: Na początku walki sojusznik o najwcześniejszej pozycji w składzie zyskuje 1 pkt Tarczy za każdy punkt mocy [Breath] na sobie (maks. 10)
61. [Kwestia głosowa [get_10413_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=get_10413_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
62. [Kwestia głosowa [get_10413_1] (Identity Acquisition)] 지켜야 할 사람을 지키지 못한 나는 무얼 베면 좋지. 네놈은 알고 있나. …그래, 그리 기대하진 않았다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=get_10413_1].dlg
   limit: do 180 znaków
   EN: What else remains for me to cut down when I have already failed the one I was meant to protect? Do <i>you</i> know? ... Right, I didn't think so.
   PL: Nie obroniłam tego, kogo miałam bronić. Co mam teraz ciąć? Wiesz może? …Tak myślałam. Nie liczyłam na wiele.
63. [Kwestia głosowa [lobby_morning_10413_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_morning_10413_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
64. [Kwestia głosowa [lobby_morning_10413_1] (Morning Greeting)] 하. 아. …하루아침, 하루아침이면 모두 흩어지더군. 빛나던 과거든, 유망하던 가주 후보든. 그러니 아침은 빨리 지나갈수록 좋겠지. 덧없게 질 것을 아는 걸 쳐다보는 건, …역겹거든.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_morning_10413_1].dlg
   limit: do 400 znaków
   EN: B.O.D.Y... But One Day a Year. A single day is all that it takes for things to fall and scatter—be it the glory of bygone days, or the prospective candidacy of Family Hierarch. That's why mornings work best when they don't linger. Holding my gaze on what I know will be a fleeting nothingness... it turns my stomach.
   PL: J. R. …Jednego ranka, jednego ranka wszystko się rozsypuje. I świetlana przeszłość, i obiecujący kandydat na głowę rodu. Więc im szybciej minie ranek, tym lepiej. Patrzeć na coś, o czym wiem, że marnie przeminie… mdli mnie.
65. [Kwestia głosowa [lobby_noon_10413_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_noon_10413_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
66. [Kwestia głosowa [lobby_noon_10413_1] (Afternoon Greeting)] 앞으로도… 남은 날을, 다른 사람을 위해 칼을 쥐다 죽겠지. 홍원 천장에 매달린 저 가짜 조명이 꺼지고 켜지길 반복할 때마다…\n실패했던 호위를 계속해서 기억하면서.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_noon_10413_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'll live with a sword in hand, fighting in the service of others... to the last of my days. And every time that false light of Hongyuan's sky ceiling flickers on and off...\nI'll be reminded of that guard duty I failed.
   PL: Pewnie do końca swoich dni… będę trzymać miecz dla innych, aż zginę. Za każdym razem, gdy to fałszywe światło pod sufitem Hongyuan gaśnie i zapala się na nowo…\nwspominając ochronę, którą zawaliłam.
67. [Kwestia głosowa [lobby_night_10413_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_night_10413_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
68. [Kwestia głosowa [lobby_night_10413_1] (Evening Greeting)] 오늘 밤은 누구를 위해서 일하게 되지? 벌이는 중요하지 않다. …대관원에 닿을 수 있을 정도로 야망에 목마른 놈이면 좋겠어.\n같은 곳을 바라보는 편이 편할 테니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=lobby_night_10413_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Who will I be working for tonight? The coin doesn't matter.\n... Best if it's some fool thirsting for ambition enough to brush Daguanyuan's walls.\nSharing a target makes things simpler.
   PL: Dla kogo dziś w nocy przyjdzie mi pracować? Zapłata się nie liczy. …Byle to był ktoś tak spragniony władzy, że sięgnie aż do Daguanyuan.\nŁatwiej, gdy patrzy się w tę samą stronę.
69. [Kwestia głosowa [smalltalk_10413_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
70. [Kwestia głosowa [smalltalk_10413_1] (Chatter #1)] 새로운 가주를 떠받드는 노래가 벌써부터 홍원 저잣거리에 나돌다니, 제법 우습군… 그 자의 모습이 그리 평온해 보이던가.\n글쎄… 내 주군의 멱을 딸 때는 꽤나 사나워보이더만.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Songs praising the new Family Hierarch are already making rounds in Hongyuan's market squares. Laughable... If only they were there to see how violently my lord's throat was torn open.
   PL: Pieśni na cześć nowej głowy rodu już krążą po targowiskach Hongyuan. Śmiechu warte… Tak spokojnie wyglądała?\nBo ja wiem… Kiedy podrzynała gardło mojemu panu, wyglądała dość drapieżnie.
71. [Kwestia głosowa [smalltalk_10413_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
72. [Kwestia głosowa [smalltalk_10413_2] (Chatter #2)] 방랑무사라 해도 은혜라는 걸 알고 산다. 그리고… 잊고 살지도 않지. 다른 기억과는… 다르게.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_2].dlg
   limit: do 140 znaków
   EN: Even a drifting blade knows to repay a favor. That... I don't forget. Unlike the rest... of my memories.
   PL: Nawet wędrowny szermierz zna wdzięczność. I… o niej nie zapomina. W przeciwieństwie… do innych wspomnień.
73. [Kwestia głosowa [smalltalk_10413_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
74. [Kwestia głosowa [smalltalk_10413_3] (Chatter #3)] 사씨 가문과 왕씨 가문의 후보들… 이 끄나풀들로는 가주에게 도달하긴 어렵다. 더 파헤치려면… 역시 설가의 문을 두드려야 하나.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_3].dlg
   limit: do 220 znaków
   EN: Candidates of the Shi and Wang Families... Pawns with no real reach to get me closer to the Hierarch. If I want to dig further... the Xue Family is the door to knock on.
   PL: Kandydaci rodu Shi i rodu Wang… Przez tych pionków do głowy rodu się nie dobiorę. Żeby kopać głębiej… trzeba chyba zapukać do drzwi rodu Xue.
75. [Kwestia głosowa [smalltalk_10413_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
76. [Kwestia głosowa [smalltalk_10413_4] (Post-Uptie Chat 1)] 재적일… 주군 녀석은 가주가 되면 재적일을 바꿔보고 싶다고 말했던가. 대관원 사람치곤… 전위적이고, 진취적이었지.\n새로 올라온 놈은 그렇게 생각하진 않는 것 같은데… 내가 묻어준 그 녀석은 땅속에서 어떤 생각을 할지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_4].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Restructuring Day... My fool of a lord used to say he wanted to reform it. For someone from Daguanyuan, he was... radical. Progressive.\nThis newly-ascended idiot doesn't seem to share that outlook at all... Makes me wonder what the lord I laid in the ground would make of this farce.
   PL: Dzień Przebudowy… Mój głupi pan mówił chyba, że jak zostanie głową rodu, chciałby go zmienić. Jak na kogoś z Daguanyuan… był awangardowy. Postępowy.\nTa, co teraz siadła na stołku, chyba tak nie myśli… Ciekawe, co sądzi o tym ten, którego pochowałam, tam pod ziemią.
77. [Kwestia głosowa [smalltalk_10413_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
78. [Kwestia głosowa [smalltalk_10413_5] (Post-Uptie Chat 2)] 숫자를 늘리면 나를 처리할 수 있다고 생각했나… '자'를 풀다니.\n핫… 기쁘게 싸워주지. 흑수를 쓰는 놈들에게 이름이 알려졌다는 건 좋은 징조니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=smalltalk_10413_5].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: So they thought throwing numbers would do me in... Rats this time, huh?\nHah... bring it on. Good to know my name makes those cowards hiding behind the Heishou rattle.
   PL: Myśleli, że jak będzie ich więcej, to mnie załatwią… Wypuścili Zi.\nHa… Chętnie się z nimi zmierzę. Skoro ci, co używają Heishou, poznali moje imię, to dobry znak.
79. [Kwestia głosowa [neglect_10413_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=neglect_10413_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
80. [Kwestia głosowa [neglect_10413_1] (Idle)] 나는 진 꽃을 묻어주었지만… 내가 죽는 순간에 나를 묻을 이는… 없겠지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=neglect_10413_1].dlg
   limit: do 130 znaków
   EN: I buried the flower that had wilted... But once I'm dead, there will be no one left... to bury me.
   PL: Pochowałam kwiat, który przekwitł… ale kiedy ja umrę, nie będzie nikogo… kto mnie pochowa.
81. [Kwestia głosowa [gacksung_10413_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=gacksung_10413_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
82. [Kwestia głosowa [gacksung_10413_1] (Uptying)] 섬길 이 없이 정처 없는 걸음일 뿐인데, 이다지도 막으려는 자가 많나… 훗. 아무래도 죽은 자가 내 창끝을 움직이고 있다는 걸, 대관원에서도 아는 모양이지?
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=gacksung_10413_1].dlg
   limit: do 230 znaków
   EN: I drift aimlessly with no lord to serve, yet still they insist on standing in my way... Hah. No doubt Daguanyuan knows it's the body in the grave that guides the tip of my spear.
   PL: Chodzę bez celu, nie mając komu służyć, a tylu chce mnie zatrzymać… Hm. Widać w Daguanyuan też wiedzą, że to umarły kieruje grotem mojej włóczni.
83. [Kwestia głosowa [formation_10413_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=formation_10413_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
84. [Kwestia głosowa [formation_10413_1] (Deployment)] 잠시 같이 걸을 텐가? 네 목적지는 어디지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=formation_10413_1].dlg
   limit: do 120 znaków
   EN: Walk with me for a while. Where are you headed?
   PL: Przejdziesz się ze mną kawałek? Dokąd zmierzasz?
85. [Kwestia głosowa [battleentry_10413_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battleentry_10413_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
86. [Kwestia głosowa [battleentry_10413_1] (Stage Entry)] 길이 같으니, 거들어주지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battleentry_10413_1].dlg
   limit: do 120 znaków
   EN: Our paths align. I'll lend you a hand.
   PL: Skoro mamy wspólną drogę, pomogę.
87. [Kwestia głosowa [battle_select_10413_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_select_10413_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
88. [Kwestia głosowa [battle_select_10413_1] (Viewed in Battle)] 내 등 뒤에서 벗어나는 건, 그다지 옳은 선택은 아닐 텐데.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_select_10413_1].dlg
   limit: do 120 znaków
   EN: Straying from my back isn't a smart choice.
   PL: Wychodzenie zza moich pleców to niezbyt mądry wybór.
89. [Kwestia głosowa [battle_endcommand_10413_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_endcommand_10413_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
90. [Kwestia głosowa [battle_endcommand_10413_1] (Commencing Attack)] 기꺼이.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_endcommand_10413_1].dlg
   limit: do 120 znaków
   EN: Gladly.
   PL: Z przyjemnością.
91. [Kwestia głosowa [battle_enemy_break_10413_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_enemy_break_10413_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
92. [Kwestia głosowa [battle_enemy_break_10413_1] (Enemy Stagger)] 사정없이 몰아칠 테니…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_enemy_break_10413_1].dlg
   limit: do 120 znaków
   EN: Storm them without mercy...
   PL: Natrę bez litości…
93. [Kwestia głosowa [battle_break_10413_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_break_10413_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
94. [Kwestia głosowa [battle_break_10413_1] (Staggered)] …하아.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_break_10413_1].dlg
   limit: do 120 znaków
   EN: ... Hah.
   PL: …Haa.
95. [Kwestia głosowa [battle_kill_10413_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_kill_10413_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
96. [Kwestia głosowa [battle_kill_10413_1] (Enemy Killed)] 흩어져, 찾지 못하리.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_kill_10413_1].dlg
   limit: do 120 znaków
   EN: Scatter, never again to be found.
   PL: Rozprysną się i przepadną.
97. [Kwestia głosowa [battle_dead_10413_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_dead_10413_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
98. [Kwestia głosowa [battle_dead_10413_1] (Death)] 원통한 것은… 다만, 주군 놈에 대한 복수를 다 이루지 못하고… 죽는 것.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_dead_10413_1].dlg
   limit: do 120 znaków
   EN: My only regret... is that I die without avenging... that foolish lord of mine.
   PL: Żałuję tylko… że umieram, nie pomściwszy… mojego głupiego pana.
99. [Kwestia głosowa [choice_success_p_10413_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=choice_success_p_10413_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
100. [Kwestia głosowa [choice_success_p_10413_2] (Check Passed)] 받은 만큼 했을 뿐이다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=choice_success_p_10413_2].dlg
   limit: do 120 znaków
   EN: Only doing what I was paid for.
   PL: Zrobiłam tyle, ile mi zapłacono.
101. [Kwestia głosowa [choice_fail_n_10413_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=choice_fail_n_10413_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
102. [Kwestia głosowa [choice_fail_n_10413_1] (Check Failed)] …창 잡는 일만 시켜라.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=choice_fail_n_10413_1].dlg
   limit: do 120 znaków
   EN: ... Don't make me do anything that doesn't involve using a spear.
   PL: …Dawaj mi tylko robotę z włócznią.
103. [Kwestia głosowa [battle_clear_10413_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_clear_10413_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
104. [Kwestia głosowa [battle_clear_10413_1] (Victory Cry)] 만족스러운 얼굴은 아니군… 나도 알고 있다. 썩 좋은 결과는 아니니까. …난 돈은 안 받는다. 대신, 다음에 그날이 온다면 도와라. 대관원의 그놈 모가지를 칠 그날을.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_clear_10413_1].dlg
   limit: do 250 znaków
   EN: You don't look pleased... I know. It's not an outcome worth praising. ... I won't take your coin. In return, stand with me when the day comes—the day I cut off that usurper's head in Daguanyuan.
   PL: Nie wyglądasz na zadowolonego… Wiem. Wynik nie jest zbyt dobry. …Pieniędzy nie wezmę. W zamian pomóż mi, kiedy nadejdzie ten dzień. Dzień, w którym zetnę łeb tamtej z Daguanyuan.
105. [Kwestia głosowa [battle_clear_ex_10413_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_clear_ex_10413_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
106. [Kwestia głosowa [battle_clear_ex_10413_1] (Extra Conditions Fulfilled)] 나를 계속 고용해라.\n홍원의 여러 협객 중 내가 별나게 보일 수 있겠지. 하지만 그 후엔 흑수들보다도 뛰어나다는 걸 알게 될 거다. 그때는… 너와 나의 목적이 이뤄진 후다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_clear_ex_10413_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Keep me in your employ.\nI might look like a crackpot among Hongyuan's many blades, but soon you'll see I'm leagues above even the Heishou. And by the time you realize that... the objective will have been accomplished—yours and mine.
   PL: Zatrudniaj mnie dalej.\nPośród wielu błędnych rycerzy Hongyuan mogę wydawać się dziwaczką. Ale potem przekonasz się, że jestem lepsza nawet od Heishou. A wtedy… nasze cele, twój i mój, będą już osiągnięte.
107. [Kwestia głosowa [battle_defeat_10413_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_defeat_10413_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
108. [Kwestia głosowa [battle_defeat_10413_1] (Defeat Wail)] 아무래도… 내 창이 무딘가 보군. 그래서 그날도 지키지 못했나… 핫. 곧 보겠군, 주군 녀석.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Hongyuan_10413.json :: dataList[id=battle_defeat_10413_1].dlg
   limit: do 160 znaków
   EN: Looks like... my spear's lost its bite. Makes sense I failed him that day too... Hah. Be seeing you soon, my foolish lord.
   PL: Widać… moja włócznia się stępiła. To dlatego wtedy też nie zdołałam go obronić… Ha. Niedługo się zobaczymy, mój głupi panie.

## [000] Lobotomy E.G.O:: Faint Aroma & Solitude — Ryōshū — 로보토미 E.G.O:: 잔향・외로움
- ID Tożsamości: `10414` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9108 · HP bazowe: 75 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Sinking, Tremor

109. [Karta Tożsamości — tytuł] 로보토미 E.G.O::\n잔향・외로움
   źródło: Personalities.json :: dataList[id=10414].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lobotomy E.G.O::\nFaint Aroma & Solitude
   PL: Lobotomy E.G.O::\nUlotna Woń i Samotność
110. [Karta Tożsamości — nazwa] 료슈
   źródło: Personalities.json :: dataList[id=10414].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Karta Tożsamości — nazwa z tytułem] 료슈
   źródło: Personalities.json :: dataList[id=10414].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Karta Tożsamości — opis] 료슈의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10414].desc
   limit: do 120 znaków
   EN: Ryōshū's 14th Identity
   PL: Czternasta Tożsamość Ryōshū
113. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 탕. 탕.
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=1].name ; dataList[id=1041401].levelList[level=2].name ; dataList[id=1041401].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Penetrate · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Bang. Bang.
   PL: Pif. Paf.
114. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [BulletGodok] 1 소모
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1041401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1041401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletGodok]
   znaczenie tagów: [BulletGodok] = 탄환 - 고독 / Bullet - Solitude
   EN: Spend 1 [BulletGodok]
   PL: Zużywa: [BulletGodok] 1
115. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1041401].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1041401].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
116. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [BulletGodok] 1 소모
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1041401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1041401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1041401].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
118. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target has 6+ ([Vibration] + [Sinking]), Coin Power +1
   PL: [WhenUse] Jeśli suma efektów [Vibration] i [Sinking] celu wynosi co najmniej 6: moc monety +1
119. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Vibration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] Coin Power +1 for every 6 ([Vibration] + [Sinking]) on target (max 2)
   PL: [WhenUse] Moc monety +1 za każde 6 sumy efektów [Vibration] i [Sinking] celu (maks. 2)
120. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
121. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 공허에 피어나는 향기
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].name ; dataList[id=1041402].levelList[level=2].name ; dataList[id=1041402].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Blossoming Fragrance in the Void
   PL: Woń rozkwitająca w pustce
122. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [BulletGodok] 1 소모
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1041402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1041402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1041402].levelList[level=2].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneEGOThey]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneEGOThey] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 2 [AlriuneEGOThey]
   PL: [OnSucceedAttack] Nakłada: [AlriuneEGOThey] 2
125. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
126. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=2].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1041402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneEGOThey]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneEGOThey] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 3 [AlriuneEGOThey]
   PL: [OnSucceedAttack] Nakłada: [AlriuneEGOThey] 3
130. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1041402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
131. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1041402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1041402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [AlriuneEGOThey] 1당, 피해량 +1%
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=4].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Vibration], [Sinking], [AlriuneEGOThey]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [AlriuneEGOThey] = 잔향 / Faint Aroma
   EN: [WhenUse] Coin Power +1 for every 6 ([Vibration] + [Sinking]) on target (max 2)\n[WhenUse] Deal +1% damage for every [AlriuneEGOThey] on target
   PL: [WhenUse] Moc monety +1 za każde 6 sumy efektów [Vibration] i [Sinking] celu (maks. 2)\n[WhenUse] Obrażenia +1% za każdy punkt efektu [AlriuneEGOThey] celu
134. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
135. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 만개
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].name ; dataList[id=1041403].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Full Bloom
   PL: Pełen rozkwit
136. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1041403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneEGOThey]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneEGOThey] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 1 [AlriuneEGOThey]
   PL: [OnSucceedAttack] Nakłada: [AlriuneEGOThey] 1
138. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1041403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1041403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1041403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
141. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1041403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1041403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1041403].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
144. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 대상의 [Vibration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [AlriuneEGOThey] 1당, 피해량 +1%
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=4].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 피해
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal Gloom damage equal to [Sinking] on target
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe wartości efektu [Sinking] celu
146. [Umiejętność 4 (×0) (ulepszenie 1) — nazwa] 멈추지 않는 이야기
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].name
   kontekst: grzech: Sloth · typ: Penetrate · moc bazowa: 9 · monety: 3 (+1)
   limit: do 40 znaków
   EN: Stories that Never Cease
   PL: Niekończące się opowieści
147. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n[WideAreaRampage]\n이 스킬에서 [GodokPanicType]을 부여할 때, 대상이 이번 턴 또는 다음 턴에 부여될 [GodokPanicType]이 있으면 대신 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WideAreaRampage], [GodokPanicType], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [GodokPanicType] = 고독 / Solitude; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [CantDuel]\n[WideAreaRampage]\nWhen this Skill inflicts [GodokPanicType], if the target already has [GodokPanicType] this turn, or will be inflicted with [GodokPanicType] next turn, trigger [VibrationExplosion] instead; then, reduce target's [Vibration] Count by 1
   PL: [CantDuel]\n[WideAreaRampage]\nGdy ta umiejętność ma nałożyć [GodokPanicType] na cel, który ma dostać [GodokPanicType] w tej lub następnej turze, zamiast tego wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
148. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
149. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [GodokPanicType] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [GodokPanicType]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GodokPanicType] = 고독 / Solitude
   EN: [OnSucceedAttack] Inflict 2 [GodokPanicType] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [GodokPanicType] 2
150. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [GodokPanicType] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [GodokPanicType] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041405].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność 5 (×0) (ulepszenie 3) — nazwa] 황홀한 종말
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 12 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Magnificent End
   PL: Wspaniały koniec
155. [Umiejętność 5 (×0) (ulepszenie 3) — opis] [CantDuel]\n이 스킬은 외부 효과로 재사용할 수 없음\n이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 모든 대상의 [AlriuneEGOThey] 합 5당 최종 위력 +1 (최대 6)\n\n[EndSkill] 자신의 [AlriuneEGOWe] 소멸
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [AlriuneEGOThey], [EndSkill], [AlriuneEGOWe]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [AlriuneEGOThey] = 잔향 / Faint Aroma; [EndSkill] = [공격 종료시] / [Attack End]; [AlriuneEGOWe] = 꽃잎 / Petals
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nDeal +30% damage for every excess Atk Weight beyond the number of actual targets (in Focused Encounters, the Part)\n[WhenUse] Final Power +1 for every 5 (sum of [AlriuneEGOThey] on all targets) (max 6)\n\n[EndSkill] Lose all [AlriuneEGOWe] on self
   PL: [CantDuel]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\nObrażenia +30% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce liczone według części)\n[WhenUse] Moc końcowa +1 za każde 5 sumy efektów [AlriuneEGOThey] wszystkich celów (maks. 6)\n\n[EndSkill] Znika: [AlriuneEGOWe] na sobie
156. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AlriuneEGOThey] 5 부여
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneEGOThey]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneEGOThey] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 5 [AlriuneEGOThey]
   PL: [OnSucceedAttack] Nakłada: [AlriuneEGOThey] 5
157. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
158. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 피해
   źródło: Skills_personality-04.json :: dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#4].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Obrona (ulepszenia 1,4) — nazwa] 예.감.시.
   źródło: Skills_personality-04.json :: dataList[id=1041404].levelList[level=1].name ; dataList[id=1041404].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: A.A.T.
   PL: C.P.S.
162. [Obrona (ulepszenia 1,4) — opis] [EndBattle] [AlriuneEGOWe] 10 얻음 (턴당 1회)\n[EndBattle] 다음 턴에 [Vulnerable] 2, [Enhancement] 2 얻음 (턴당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041404].levelList[level=1].desc ; dataList[id=1041404].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [EndBattle], [AlriuneEGOWe], [Vulnerable], [Enhancement]
   znaczenie tagów: [EndBattle] = [턴 종료 시] / [Turn End]; [AlriuneEGOWe] = 꽃잎 / Petals; [Vulnerable] = 취약 / Fragile; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EndBattle] Gain 10 [AlriuneEGOWe] (once per turn)\n[EndBattle] Gain 2 [Vulnerable] and 2 [Enhancement] next turn (once per turn)
   PL: [EndBattle] Zyskuje: [AlriuneEGOWe] 10 (1 raz na turę)\n[EndBattle] Zyskuje na następną turę: [Vulnerable] 2, [Enhancement] 2 (1 raz na turę)
163. [Pasywka bojowa (od ulepszenia 1) — nazwa] 채워지지 않는 공허
   źródło: Passives.json :: dataList[id=1041402].name
   limit: do 40 znaków
   EN: A Void that Cannot be Filled
   PL: Pustka nie do wypełnienia
164. [Pasywka bojowa (od ulepszenia 1) — opis] 상시 적용 : [BulletGodok] 6개 보유\n\n[BulletGodok]이 1 이상일 때, 자신 또는 아군의 공격 종료시 적의 정신력이\n-40미만이거나 흐트러짐 상태면 '탕. 탕.'으로 일방공격 (턴당 1회)\n\n자신의 공격 종료시 [BulletGodok]이 0이면, 대상을 '멈추지 않는 이야기'로 일방공격하고 정신력을 10 소모하여 [FullReload]
   źródło: Passives.json :: dataList[id=1041402].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BulletGodok], [FullReload]
   znaczenie tagów: [BulletGodok] = 탄환 - 고독 / Bullet - Solitude; [FullReload] = 재장전 / Reload
   EN: Always Active: Begin Encounters with 6 [BulletGodok]\n\nAt 1+ [BulletGodok], if the enemy has less than -40 SP or is Staggered at this unit or an ally's Attack End, use 'Bang. Bang.' as an Unopposed Attack (once per turn)\n\nAttack End: At 0 [BulletGodok], use 'Stories that Never Cease' as an Unopposed Attack against the target and consume 10 SP to [FullReload]
   PL: Stale: ma: [BulletGodok] 6\n\nJeśli [BulletGodok] wynosi co najmniej 1, po ataku własnym lub sojusznika, gdy Poczytalność wroga\njest poniżej -40 lub wróg jest przełamany, atakuje go jednostronnie: ‘Pif. Paf.’ (1 raz na turę)\n\nJeśli po własnym ataku [BulletGodok] wynosi 0, atakuje cel jednostronnie: ‘Niekończące się opowieści’ i zużywa 10 pkt Poczytalności, wywołując: [FullReload]
165. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] '1-1스킬' 발동 및 [FullReload]
   źródło: Passives.json :: dataList[id=1041402].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [FullReload]
   znaczenie tagów: [FullReload] = 재장전 / Reload
   EN: Trigger 'Skill 1-1' and [FullReload]
   PL: Uruchamia umiejętność 1-1 i [FullReload]
166. [Pasywka bojowa (od ulepszenia 1, posiadane 1× Sloth, posiadane 2× Gloom) — nazwa] 시들지 않는 꽃
   źródło: Passives.json :: dataList[id=1041401].name
   limit: do 40 znaków
   EN: Unwithering Flower
   PL: Niewiędnący kwiat
167. [Pasywka bojowa (od ulepszenia 1, posiadane 1× Sloth, posiadane 2× Gloom) — opis] 적이 [Sinking] 피해를 받으면 [AlriuneEGOWe] 1 얻음\n적에게 부여된 [AlriuneEGOThey]만큼 [AlriuneEGOWe] 얻음\n[VibrationExplosion] 발생 시, [AlriuneEGOWe] 2 얻음
   źródło: Passives.json :: dataList[id=1041401].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [AlriuneEGOWe], [AlriuneEGOThey], [VibrationExplosion]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [AlriuneEGOWe] = 꽃잎 / Petals; [AlriuneEGOThey] = 잔향 / Faint Aroma; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Gain 1 [AlriuneEGOWe] if the enemy takes [Sinking] damage\nGain [AlriuneEGOWe] equal to [AlriuneEGOThey] inflicted every time enemies gain [AlriuneEGOThey]\nGain 2 [AlriuneEGOWe] every time Tremor Burst is triggered regardless of the unit
   PL: Gdy wróg otrzyma obrażenia od efektu [Sinking], zyskuje: [AlriuneEGOWe] 1\nZyskuje: [AlriuneEGOWe] w liczbie nałożonego na wrogów efektu [AlriuneEGOThey]\nGdy następuje [VibrationExplosion], zyskuje: [AlriuneEGOWe] 2
168. [Pasywka bojowa (od ulepszenia 1, posiadane 1× Sloth, posiadane 2× Gloom) — podsumowanie] [AlriuneEGOWe] 얻음
   źródło: Passives.json :: dataList[id=1041401].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlriuneEGOWe]
   znaczenie tagów: [AlriuneEGOWe] = 꽃잎 / Petals
   EN: Gain [AlriuneEGOWe]
   PL: Zyskuje: [AlriuneEGOWe]
169. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Sloth, posiadane 2× Gloom) — nazwa] 시들지 않는 꽃
   źródło: Passives.json :: dataList[id=1041411].name
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Sloth, posiadane 2× Gloom) — opis] 적이 [Sinking] 피해를 받으면 [AlriuneEGOWe] 1 얻음\n적에게 부여되는 [AlriuneEGOThey]만큼 [AlriuneEGOWe] 얻음\n[VibrationExplosion] 발생 시, [AlriuneEGOWe] 2 얻음\n\n자신의 공격 스킬 종료시, 자신의 [AlriuneEGOWe]이 30 이상이면, [AlriuneEGOThey]이 가장 높은 대상에게 '황홀한 종말' 발동\n\n흐트러진 대상에게 가하는 피해량 +(대상의 [AlriuneEGOThey])%\n\n이번 턴에 자신의 체력을 최대 체력의 10% 이상 잃으면, 최대 체력의 3%, 정신력 10 회복 (턴당 1회)
   źródło: Passives.json :: dataList[id=1041411].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [AlriuneEGOWe], [AlriuneEGOThey], [VibrationExplosion]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [AlriuneEGOWe] = 꽃잎 / Petals; [AlriuneEGOThey] = 잔향 / Faint Aroma; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Gain 1 [AlriuneEGOWe] if the enemy takes [Sinking] damage\nGain [AlriuneEGOWe] equal to [AlriuneEGOThey] inflicted every time enemies gain [AlriuneEGOThey]\nGain 2 [AlriuneEGOWe] every time Tremor Burst is triggered regardless of the unit\n\nAttack Skill End: At 30+ [AlriuneEGOWe], use 'Magnificent End' against the target that has the highest [AlriuneEGOThey] Stack\n\nDeal +([AlriuneEGOThey] on the target)% damage against Staggered targets\n\nIf this unit lost 10%+ HP this turn, heal 3% HP and 10 SP (once per turn)
   PL: Gdy wróg otrzyma obrażenia od efektu [Sinking], zyskuje: [AlriuneEGOWe] 1\nZyskuje: [AlriuneEGOWe] w liczbie nakładanego na wrogów efektu [AlriuneEGOThey]\nGdy następuje [VibrationExplosion], zyskuje: [AlriuneEGOWe] 2\n\nPo własnej umiejętności ataku, jeśli [AlriuneEGOWe] na sobie wynosi co najmniej 30, używa ‘Wspaniały koniec’ na celu z najwyższym efektem [AlriuneEGOThey]\n\nObrażenia zadawane przełamanym celom +(efekt [AlriuneEGOThey] celu)%\n\nJeśli w tej turze traci co najmniej 10% maks. HP, odzyskuje 3% maks. HP i 10 pkt Poczytalności (1 raz na turę)
171. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Sloth, posiadane 2× Gloom) — podsumowanie] [AlriuneEGOWe] 얻음
   źródło: Passives.json :: dataList[id=1041411].summary
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Sloth) — nazwa] 봄의 탄생
   źródło: Passives.json :: dataList[id=1041421].name
   limit: do 40 znaków
   EN: Spring's Genesis
   PL: Narodziny wiosny
173. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Sloth) — opis] 속도가 가장 빠른 아군 1명이 [Sinking] 위력, 횟수 또는 특수 침잠[TabExplain]을 부여하는 스킬로 적에게 적중 시 [Vibration]을 2 부여하고, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (턴당 1회)
   źródło: Passives.json :: dataList[id=1041421].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: [Sinking], [TabExplain], [Vibration], [VibrationExplosion]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: When the ally with the fastest Speed hits an enemy using a Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking', inflict 2 [Vibration] and trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (once per turn)
   PL: Gdy najszybszy sojusznik trafi wroga umiejętnością nakładającą moc lub licznik [Sinking] albo specjalne Zatonięcie[TabExplain], nakłada: [Vibration] 2 i wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (1 raz na turę)
174. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Sloth) — podsumowanie] [Vibration] 부여, [VibrationExplosion]
   źródło: Passives.json :: dataList[id=1041421].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration], [VibrationExplosion]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Inflict [Vibration], trigger [VibrationExplosion]
   PL: Nakłada: [Vibration], wywołuje: [VibrationExplosion]
175. [Kwestia głosowa [get_10414_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=get_10414_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Kwestia głosowa [get_10414_1] (Identity Acquisition)] …그 동화의 끝이 고작 그런 결말이었나. 하. 차라리 듣지 않는 편이 나았겠어.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=get_10414_1].dlg
   limit: do 180 znaków
   EN: ... To think that the fairy tale would wither into such an anticlimactic ending. Hah. Should've spared myself the trouble of hearing it out.
   PL: …I tak marnie kończy się ta baśń? Ha. Lepiej było jej nie słuchać.
177. [Kwestia głosowa [lobby_morning_10414_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_morning_10414_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Kwestia głosowa [lobby_morning_10414_1] (Morning Greeting)] …조용하군. 관리자놈이 깨어나기 전까진, 중.본.에 있을 테니 필요하면 부르도록.\n후우… 파.깡.은 좋아하는 것 같다만, 나는 이런 새파랗고 고요한 공간은 취향이 아니라서.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_morning_10414_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... It's too quiet. I'll be waiting at C.C. until that fool of a manager wakes up.\n*puff* The B.T.C. seems to be at home here, but I've got no taste for still-as-a-grave enclosures washed blue all over.
   PL: …Cicho tu. Dopóki Kierownik się nie obudzi, będę w C., więc wołaj, jak trzeba.\nFuu… N. P. to chyba lubi, ale mnie takie sine, ciche wnętrza nie odpowiadają.
179. [Kwestia głosowa [lobby_noon_10414_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_noon_10414_1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Kwestia głosowa [lobby_noon_10414_1] (Afternoon Greeting)] 이 숲내음에 묻히지 않는 걸 보면, 이번 커피는 그럭저럭 고급인가 보군.\n그래도 마실 생각은 없다. 블.커. 한 잔 할 시간에 담배 한 대 태우는 게 낫거든.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_noon_10414_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The coffee's aroma managed to cut through the forest's scent—it must be of somewhat passable quality this time. Still, I have no intention of taking a sip. Better to light one up than waste the time on a cup of B.C.
   PL: Skoro ten leśny zapach jej nie zagłusza, to ta kawa musi być w miarę porządna.\nI tak nie zamierzam jej pić. Zamiast na jedną C. K. wolę ten czas przeznaczyć na papierosa.
181. [Kwestia głosowa [lobby_night_10414_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_night_10414_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Kwestia głosowa [lobby_night_10414_1] (Evening Greeting)] …샌님이 관리자놈이랑 무슨 작당을 한 건지 모르겠지만… 퇴근 시간이 점점 앞당겨지고 있다.\n지루한 작업 시간이 줄어드는 건 좋다만, 예.감.시.도 같이 줄어드는 건 마음에 들지 않는군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=lobby_night_10414_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Not sure what that feeble stick-in-the-mud is scheming with the manager... but our clockout time is shifting earlier these days. Fewer hours of drudgery I like, but shaving down my A.A.T... not so much.
   PL: …Nie wiem, co ten laluś knuje z Kierownikiem… ale koniec zmiany jest coraz wcześniej.\nKrótszy nudny czas pracy mi odpowiada, ale to, że kurczy się też C. P. S., już mniej.
183. [Kwestia głosowa [smalltalk_10414_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Kwestia głosowa [smalltalk_10414_1] (Chatter #1)] 이 센스 없는 분.장.을 군말 없이 입고 다니는 건, 알.우.가 그만한 예술을 보여주었기 때문이다.\n시들지 않는 꽃들이 막무가내로 피어나, 피 대신 청청한 향기를 뿜어내는 그 광경은… 후우. 취향과는 멀지만 그럼에도 감격스러웠지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I endure wearing this tasteless P.G. without whining for one reason alone—because A.U. has shown me art worth enduring it for. The sight of unwithering flowers blooming uncontrollably, pouring out a refreshing scent rather than the metallic tang of blood... *puff* Far from my tastes, yet inspiring nonetheless.
   PL: Noszę ten pozbawiony gustu R. S. bez gadania, bo A. R. pokazała mi sztukę tej miary.\nNiewiędnące kwiaty, kwitnące na oślep i tryskające zamiast krwi świeżą wonią… Fuu. Daleko od mojego gustu, ale i tak mnie to wzruszyło.
185. [Kwestia głosowa [smalltalk_10414_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Kwestia głosowa [smalltalk_10414_2] (Chatter #2)] 내가 다른 괴물놈에게 다녀오면, 늙.여.의 방이 시꺼매진다는 거 알고 있나? 그럴 때 찾아가면… 제법 가치있는 이야기를 들을 수 있지. 이 세상의 것이 아닌 마카브르부터, 출처 모를 끔찍한 내러티브까지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_2].dlg
   limit: do 340 znaków
   EN: Did you know? Whenever I return from working on other monsters, the O.L.'s containment unit turns pitch-black. Visit it then... and you'll get to hear stories worth your time—from macabre tales not of this world to gruesome narratives with no discernible origin.
   PL: Wiesz, że kiedy wracam od innego potwora, pokój St. robi się czarny? Jak się wtedy do niej zajrzy… można usłyszeć całkiem wartościowe historie. Od makabry nie z tego świata po okropne opowieści nieznanego pochodzenia.
187. [Kwestia głosowa [smalltalk_10414_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_3].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Kwestia głosowa [smalltalk_10414_3] (Chatter #3)] 커피와는 다르게, 오래 두어도 식지 않는 것이 있지.\n원한. 분노. 열망. 그런 마음 속 상처엔 절대로 꽃 따위가 피어오르지 않는다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_3].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unlike coffee, some things don't get cold no matter how long you leave them neglected.\nResentment, anger, yearning... Flowers will never bloom in hearts wounded by such sentiments.
   PL: W przeciwieństwie do kawy, są rzeczy, które nie stygną, choćby długo stały.\nUraza. Gniew. Pragnienie. Na takich ranach w sercu żadne kwiaty nie wyrosną.
189. [Kwestia głosowa [smalltalk_10414_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_4].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Kwestia głosowa [smalltalk_10414_4] (Post-Uptie Chat 1)] 벌레놈들의 체액에서 사과맛이 난다는 소문, 들어본 적 있나?\n엔.팔.에 쩔어 지껄이는 헛소리… 라고 치부하기엔, 팀장놈이 사과맛이 아니라 오렌지맛이라고 정정해주고 다니더군. 후우… 단체로 미쳐버린 건가?
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_4].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ever heard the rumor that the bugs' fluids taste of apple? E.P.-addled fools spouting bullshit... Still, that imbecile of a Team Captain struts around correcting the employees that it's an orange flavor, not apple. *puff* Have they all gone nuts, the lot of them?
   PL: Słyszałeś plotkę, że płyny ustrojowe robali smakują jabłkiem?\nMożna by to zbyć jako bredzenie naćpanych Enk.… gdyby szef nie chodził i nie poprawiał wszystkich, że to nie jabłko, tylko pomarańcza. Fuu… zbiorowe szaleństwo?
191. [Kwestia głosowa [smalltalk_10414_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_5].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Kwestia głosowa [smalltalk_10414_5] (Post-Uptie Chat 2)] 좋아도 나가고, 싫어도 나가는 걸 나보고 어쩌라는 거지? 알.우.가 탈출한 건 내 탓이 아니다, 관리자.\n그러니 온동네를 돌아다니는 그 개체의 제압은 내가 아니라 팀장에게 맡기도록. 나는… 꽃으로 만들어질 예술적인 복도나 구경해야겠군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=smalltalk_10414_5].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: What do you want me to do? Good or Bad, Work Results don't seem to matter—that thing breaks containment either way. The A.U. escaping is not mine to answer for, Manager.\nHave the Team Captain deal with chasing that monster around every floor. I'll sit back and admire the floral carnage that will decorate the corridors.
   PL: Wychodzi, jak jej dobrze, wychodzi, jak jej źle, i co ja mam na to poradzić? To nie moja wina, że A. R. uciekła, Kierowniku.\nWięc tłumienie tego obiektu, który łazi po całej okolicy, zostaw szefowi, nie mnie. Ja… pooglądam sobie artystyczne korytarze, które zrobią się z kwiatów.
193. [Kwestia głosowa [neglect_10414_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=neglect_10414_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Kwestia głosowa [neglect_10414_1] (Idle)] 후. 어때? 이제 좀 정신이 맑아졌나?
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=neglect_10414_1].dlg
   limit: do 120 znaków
   EN: *blow* Well? Did that clear your head?
   PL: Fuu. I jak? Rozjaśniło ci się w głowie?
195. [Kwestia głosowa [gacksung_10414_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=gacksung_10414_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Kwestia głosowa [gacksung_10414_1] (Uptying)] 화살 한 발로 꿰뚫을 수 없다면, 거기에 총알 여섯 발을 얹어주면 그만이지.\n후우… 봤나? E.G.O는 이렇게 다루는 거다, 애송이들.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=gacksung_10414_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If a single bolt won't pierce through it, then emptying the whole cylinder of this six-shooter gets the job done.\n*puff* See that? That's how you use an E.G.O weapon, amateurs.
   PL: Jeśli jeden bełt nie przebije, wystarczy dołożyć do niego sześć kul.\nFuu… Widzieliście? Tak się obchodzi z E.G.O, żółtodzioby.
197. [Kwestia głosowa [formation_10414_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=formation_10414_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Kwestia głosowa [formation_10414_1] (Deployment)] 녹슨 총에 날카롭지 않은 화살촉. 훗. 장비 점검은 완벽하군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=formation_10414_1].dlg
   limit: do 120 znaków
   EN: A rusty gun and a dull arrowhead. Heh. Gears are in perfect condition.
   PL: Zardzewiały pistolet i tępe groty bełtów. Hm. Przegląd sprzętu bez zarzutu.
199. [Kwestia głosowa [battleentry_10414_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battleentry_10414_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Kwestia głosowa [battleentry_10414_1] (Stage Entry)] 채워지지 않을 공허를 남겨주지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battleentry_10414_1].dlg
   limit: do 120 znaków
   EN: I'll fire into you a void that cannot be filled.
   PL: Zostawię po sobie pustkę, której nic nie wypełni.
201. [Kwestia głosowa [battle_select_10414_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_select_10414_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Kwestia głosowa [battle_select_10414_1] (Viewed in Battle)] 회복 탄환을 쏠 거라면, 미리 말해라. 저번처럼 말없이 쏘면, 또 검집으로 쳐내버릴 테니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_select_10414_1].dlg
   limit: do 230 znaków
   EN: Give me a heads-up if you're gonna use a HP Recovery Bullet on me. Pull that trigger without warning like last time, and I'll slap away your fancy bullet with my scabbard again.
   PL: Jak masz strzelać regenerującym pociskiem, uprzedź. Jak znowu strzelisz bez słowa, odbiję go pochwą.
203. [Kwestia głosowa [battle_endcommand_10414_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_endcommand_10414_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Kwestia głosowa [battle_endcommand_10414_1] (Commencing Attack)] 파고들 시간이다, 잔.외.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_endcommand_10414_1].dlg
   limit: do 120 znaków
   EN: Time to burrow deep, F.A., S.
   PL: Czas się wgryźć, U. W. i S.
205. [Kwestia głosowa [battle_enemy_break_10414_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_enemy_break_10414_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Kwestia głosowa [battle_enemy_break_10414_1] (Enemy Stagger)] 꽃으로 잠들어…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_enemy_break_10414_1].dlg
   limit: do 120 znaków
   EN: Let the flowers lull you to sleep...
   PL: Zaśnij jak kwiat…
207. [Kwestia głosowa [battle_break_10414_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_break_10414_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Kwestia głosowa [battle_break_10414_1] (Staggered)] 쯧. 속에서 단내가 치미는군…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_break_10414_1].dlg
   limit: do 120 znaków
   EN: Tsk. I get this sweet smell even in my mouth...
   PL: Tsk. Mdła słodycz podchodzi mi do gardła…
209. [Kwestia głosowa [battle_kill_10414_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_kill_10414_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Kwestia głosowa [battle_kill_10414_1] (Enemy Killed)] …흙속에 파묻혀라.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_kill_10414_1].dlg
   limit: do 120 znaków
   EN: ... Be buried in the dust.
   PL: …Leż w ziemi.
211. [Kwestia głosowa [battle_dead_10414_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_dead_10414_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Kwestia głosowa [battle_dead_10414_1] (Death)] …졸리군. 벌써 봄잠을 잘 시간이… 되었나…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_dead_10414_1].dlg
   limit: do 120 znaków
   EN: ... Sleepy. Has the time come... for my spring hibernation...?
   PL: …Senna jestem. Już pora… na wiosenną drzemkę…?
213. [Kwestia głosowa [choice_success_p_10414_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=choice_success_p_10414_2].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Kwestia głosowa [choice_success_p_10414_2] (Check Passed)] 작업 결과는 좋음인가. 관리자, 곧 알.우.가 탈출할 거다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=choice_success_p_10414_2].dlg
   limit: do 120 znaków
   EN: Work Result Good? Manager, A.U.'s gonna break containment soon.
   PL: Wynik pracy: Dobry? Kierowniku, zaraz A. R. ucieknie.
215. [Kwestia głosowa [choice_fail_n_10414_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=choice_fail_n_10414_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Kwestia głosowa [choice_fail_n_10414_1] (Check Failed)] 작업 결과 나쁨. 후우… 또 탈출하겠군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=choice_fail_n_10414_1].dlg
   limit: do 120 znaków
   EN: Work Result, Bad. *puff* ... It's gonna escape again.
   PL: Wynik pracy: Zły. Fuu… znowu ucieknie.
217. [Kwestia głosowa [battle_clear_10414_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_clear_10414_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Kwestia głosowa [battle_clear_10414_1] (Victory Cry)] 관리직 사상자는 하나도 없이 멋모르고 돌아다니던 사무직놈들만 잔뜩 죽었더군. 하. 역시 탄창을 쥐여주는 건 낭비라는 생각이 들지 않나?.\n어차피 이런 상황에서 사.직.놈들에게 필요한 건 회복 탄환이 아니라 자기 머리에 쏠 실탄 한 발뿐이었을 텐데.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_clear_10414_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Not a single Agent casualty—just a heap of clueless Clerks lying dead. Hah. Makes you think it's a waste to let those fools have their own guns and bullets, doesn't it? What C.E.s really need to get themselves out of these pickles is not HP Recovery Bullets, but a single shot to blow their own brains out.
   PL: Ani jednej ofiary wśród agentów, za to pełno trupów z personelu biurowego, co łaził bez pojęcia. Ha. Nie uważasz, że dawanie im magazynków to marnotrawstwo?\nI tak w takiej sytuacji tym z P. B. przydałby się nie regenerujący pocisk, tylko jedna ostra kula w łeb.
219. [Kwestia głosowa [battle_clear_ex_10414_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_clear_ex_10414_1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Kwestia głosowa [battle_clear_ex_10414_1] (Extra Conditions Fulfilled)] 모처럼 괜찮은 예술을 보나 했더니, 벌써 목.에.를 전부 채웠군.\n…방지할 사고도, 해야할 뒷처리도 없나. 쯧, 돌아가지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_clear_ex_10414_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thought I'd get to admire some decent artistry for once, but I've already filled the E.Q.\n... No accidents to prevent, no aftermath to clean up. Tsk. Let's go back.
   PL: Myślałam, że wreszcie zobaczę porządną sztukę, a tu już cała K. E. zebrana.\n…Żadnych wypadków do zapobiegania, żadnego sprzątania? Tsk, wracamy.
221. [Kwestia głosowa [battle_defeat_10414_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_defeat_10414_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Kwestia głosowa [battle_defeat_10414_1] (Defeat Wail)] 훗. 마침내 오늘 그 어스름이라는 시련을 두 눈으로 목도… 할 수 있겠군.\n…이 불쾌한 감각. 또 시작이군. 다시 시간이 돌아가는 건가.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_LEGOEcho_10414.json :: dataList[id=battle_defeat_10414_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heh. So this is the day I finally get to see that Dusk Ordeal... with my own eyes.\n... This unpleasant feeling... It's starting again. Time is being rewound once more...
   PL: Hm. Wreszcie zobaczę dziś na własne oczy tę Próbę zwaną Zmierzchem… chyba.\n…To nieprzyjemne uczucie. Znowu się zaczyna. Czas znowu się cofa?

## [000] Blade of the House of Spiders — Ryōshū — 거미집의 검
- ID Tożsamości: `10415` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 66 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Burn, Bleed, Poise

223. [Karta Tożsamości — tytuł] 거미집의 검
   źródło: Personalities.json :: dataList[id=10415].title
   limit: do 50 znaków
   EN: Blade of the House of Spiders
   PL: Ostrze Domu Pająków
224. [Karta Tożsamości — nazwa] 료슈
   źródło: Personalities.json :: dataList[id=10415].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Karta Tożsamości — nazwa z tytułem] 료슈
   źródło: Personalities.json :: dataList[id=10415].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Karta Tożsamości — opis] 료슈의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10415].desc
   limit: do 120 znaków
   EN: Ryōshū's 15th Identity
   PL: Piętnasta Tożsamość Ryōshū
227. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 삼연[三連]
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].name ; dataList[id=1041501].levelList[level=2].name ; dataList[id=1041501].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 3 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Tripleslash [三連]
   PL: Potrójne cięcie
228. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] [Breath] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
229. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
230. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] (licznik +2)
231. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
232. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Combustion]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Combustion] = 화상 / Burn
   EN: [CriticalOnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [CriticalOnSucceedAttack] Nakłada: [Combustion] (licznik +1)
233. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [PhantomIncisionID] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict 2 [PhantomIncisionID]
   PL: [OnSucceedAttack] Nakłada: [PhantomIncisionID] 2
235. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [SojiRyoshuEchoPast]만큼 [PhantomIncisionID] 부여 (최대 4)
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SojiRyoshuEchoPast], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict [PhantomIncisionID] equal to [SojiRyoshuEchoPast] on self (max 4)
   PL: [OnSucceedAttack] Nakłada: [PhantomIncisionID] o wartości [SojiRyoshuEchoPast] na sobie (maks. 4)
236. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 4 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 2 [Laceration]
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 2
237. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 5 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x 2)% 만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=1].coinlist[#2].coindescs[#4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x 2)% of this Coin's final damage
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x 2)% końcowych obrażeń tej monety
238. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: <style="highlight">[WhenUse] At 6+ [Breath], Coin Power +1</style>\n[WhenUse] Gain +<style="highlight">3</style> [Breath] Count
   PL: <style="highlight">[WhenUse] Gdy [Breath] na sobie to min. 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] (licznik +<style="highlight">3</style>)
239. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1041501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1<style="highlight"></style>
240. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1041501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] (licznik +2)<style="highlight"></style>
241. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1041501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
242. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1041501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Combustion]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Combustion] = 화상 / Burn
   EN: [CriticalOnSucceedAttack] Inflict +1 [Combustion] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Nakłada: [Combustion] (licznik +1)<style="highlight"></style>
243. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1041501].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [PhantomIncisionID] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1041501].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict 2 [PhantomIncisionID]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [PhantomIncisionID] 2<style="highlight"></style>
245. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [SojiRyoshuEchoPast]만큼 [PhantomIncisionID] 부여 (최대 4)<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1041501].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SojiRyoshuEchoPast], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict [PhantomIncisionID] equal to [SojiRyoshuEchoPast] on self (max 4)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [PhantomIncisionID] o wartości [SojiRyoshuEchoPast] na sobie (maks. 4)<style="highlight"></style>
246. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 4 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#2].coindescs[#3].desc ; dataList[id=1041501].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 2<style="highlight"></style>
247. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 5 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x 2)% 만큼 참격 피해<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=2].coinlist[#2].coindescs[#4].desc ; dataList[id=1041501].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x 2)% of this Coin's final damage<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x 2)% końcowych obrażeń tej monety<style="highlight"></style>
248. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Laceration]의 합 6당 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041501].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] At 6+ [Breath], Coin Power +1\n<style="highlight">[WhenUse] Final Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)</style>\n[WhenUse] Gain +3 [Breath] Count
   PL: [WhenUse] Gdy [Breath] na sobie to min. 6: moc monety +1\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 6 sumy [Combustion] i [Laceration] celu (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +3)
249. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 삼연 - 잔[三連 - 殘]
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].name ; dataList[id=1041502].levelList[level=2].name ; dataList[id=1041502].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Tripleslash - Echoshear [三連 - 殘]
   PL: Potrójne cięcie - Echo
250. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [Breath] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].desc
   (powtórzenie elementu 228 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 231 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 1 [Laceration]
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 1
253. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
254. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x 3)%만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x 3)% of this Coin's final damage
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x 3)% końcowych obrażeń tej monety
258. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1041502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1041502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Inflict 1 [Laceration]<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Nakłada: [Laceration] 1<style="highlight"></style>
261. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1041502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2<style="highlight"></style>
262. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1041502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1041502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [CriticalOnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1041502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x 3)%만큼 참격 피해<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1041502].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x 3)% of this Coin's final damage<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x 3)% końcowych obrażeń tej monety<style="highlight"></style>
266. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Laceration]의 합 6당 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041502].levelList[level=4].desc
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 공간참[空間斬]
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].name ; dataList[id=1041503].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 10 · monety: 1 (+12)
   limit: do 40 znaków
   EN: Rend Space [空間斬]
   PL: Cięcie przestrzeni
268. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 4당 최종 위력 +1 (최대 5)\n[WhenUse] 자신의 [SojiRyoshuEchoPast] 1당 피해량 +5%\n[WhenUse] [Breath] 5 얻음\n[WhenUse] 자신의 [SojiRyoshuEchoPast] 2당 가중치 +1 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +15% (집중 전투의 경우, 부위로 판정)\n[EndSkill] 이 스킬의 적중 대상에게 [PhantomIncisionID]을 (자신의 [SojiRyoshuEchoPast] + 10)만큼 무작위로 나눠서 부여
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [SojiRyoshuEchoPast], [EndSkill], [PhantomIncisionID]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [EndSkill] = [공격 종료시] / [Attack End]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [WhenUse] Final Power +1 for every 4 [Breath] on self (max 5)\n[WhenUse] Deal +5% damage for every [SojiRyoshuEchoPast] on self\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain +1 Atk Weight for every 2 [SojiRyoshuEchoPast] on self (max 2)\n[WhenUse] Deal +15% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[EndSkill] Randomly inflict ([SojiRyoshuEchoPast] on self + 10) [PhantomIncisionID] between targets hit by this Skill
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Breath] na sobie (maks. 5)\n[WhenUse] Obrażenia +5% za każdy punkt efektu [SojiRyoshuEchoPast] na sobie\n[WhenUse] Zyskuje: [Breath] 5\n[WhenUse] Waga ataku +1 za każde 2 punkty efektu [SojiRyoshuEchoPast] na sobie (maks. 2)\n[WhenUse] Obrażenia +15% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce wg części)\n[EndSkill] Rozdziela losowo na trafione cele: [PhantomIncisionID] w liczbie (efekt [SojiRyoshuEchoPast] na sobie + 10)
269. [Umiejętność 3 (×1) (ulepszenia 3–4) — tekst klimatyczny] “검의 길? 뭐, 미련하게 가다 보면 공간 정돈 벨 수 있게 되지. 아. 물론 아지랑이처럼 잠깐 갈라져서 일렁거리는 게 다야. 시간 좀 지나면 원래대로 돌아오더라구.”
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].flavor ; dataList[id=1041503].levelList[level=4].flavor
   limit: do 420 znaków
   EN: "The Way of the Blade, huh? Yeah, sticking to a single path like a one-track-minded dumbass'll eventually get ya to cut stuff like space too. Oh, but don't flatter yourself—it just makes the split space shimmer for a bit like in the heat haze. Give it some time, and the cut closes like it was never even there in the first place."
   PL: “Droga miecza? No, jak się tępo idzie przed siebie, to w końcu potnie się i przestrzeń. A. Tyle że, wiadomo, tylko na chwilę się rozstąpi i zafaluje jak rozgrzane powietrze. Po jakimś czasie wraca do dawnego stanu.”
270. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% damage on Critical Hit
   PL: Obrażenia krytyczne +30%
271. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
272. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
273. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Combustion]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Combustion] = 화상 / Burn
   EN: [CriticalOnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count
   PL: [CriticalOnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1
274. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 5 — opis] [CriticalOnSucceedAttack] 대상의 [Laceration] 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Activate [Laceration] on target. Target loses 1 [Laceration] Count
   PL: [CriticalOnSucceedAttack] Wywołuje efekt [Laceration] celu. [Laceration] celu: licznik -1
275. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 6 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x 3)%만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=3].coinlist[#0].coindescs[#5].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 4당 최종 위력 +1 (최대 5)\n<style="highlight">[WhenUse] 메인 타겟의 [Combustion]과 [Laceration]의 합 6당 기본 위력 +1 (최대 5)</style>\n[WhenUse] 자신의 [SojiRyoshuEchoPast] 1당 피해량 +5%\n[WhenUse] [Breath] 5 얻음\n[WhenUse] 자신의 [SojiRyoshuEchoPast] 2당 가중치 +1 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 <style="highlight">+30%</style> (집중 전투의 경우, 부위로 판정)\n[EndSkill] 이 스킬의 적중 대상에게 [PhantomIncisionID]을 (자신의 [SojiRyoshuEchoPast] + 10)만큼 무작위로 나눠서 부여
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [Laceration], [SojiRyoshuEchoPast], [EndSkill], [PhantomIncisionID]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [EndSkill] = [공격 종료시] / [Attack End]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [WhenUse] Final Power +1 for every 4 [Breath] on self (max 5)\n<style="highlight">[WhenUse] Base Power +1 for every 6 ([Combustion] + [Laceration]) on the main target (max 5)</style>\n[WhenUse] Deal +5% damage for every [SojiRyoshuEchoPast] on self\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain +1 Atk Weight for every 2 [SojiRyoshuEchoPast] on self (max 2)\n[WhenUse] Deal <style="highlight">+30%</style> damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[EndSkill] Randomly inflict ([SojiRyoshuEchoPast] on self + 10) [PhantomIncisionID] between targets hit by this Skill
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty efektu [Breath] na sobie (maks. 5)\n<style="highlight">[WhenUse] Moc bazowa +1 za każde 6 sumy efektów [Combustion] i [Laceration] głównego celu (maks. 5)</style>\n[WhenUse] Obrażenia +5% za każdy punkt efektu [SojiRyoshuEchoPast] na sobie\n[WhenUse] Zyskuje: [Breath] 5\n[WhenUse] Waga ataku +1 za każde 2 punkty efektu [SojiRyoshuEchoPast] na sobie (maks. 2)\n[WhenUse] Obrażenia <style="highlight">+30%</style> za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce wg części)\n[EndSkill] Rozdziela losowo na trafione cele: [PhantomIncisionID] w liczbie (efekt [SojiRyoshuEchoPast] na sobie + 10)
277. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] 크리티컬 피해량 <style="highlight">+50%</style>
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal <style="highlight">+50%</style> damage on Critical Hit
   PL: Obrażenia krytyczne <style="highlight">+50%</style>
278. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3<style="highlight"></style>
279. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 3 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3<style="highlight"></style>
280. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Combustion]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Combustion] = 화상 / Burn
   EN: [CriticalOnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1<style="highlight"></style>
281. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 5 — opis] [CriticalOnSucceedAttack] 대상의 [Laceration] 발동. 대상의 [Laceration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Laceration]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Laceration] = 출혈 / Bleed
   EN: [CriticalOnSucceedAttack] Activate [Laceration] on target. Target loses 1 [Laceration] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Wywołuje efekt [Laceration] celu. [Laceration] celu: licznik -1<style="highlight"></style>
282. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 6 — opis] [CriticalOnSucceedAttack] 이 코인 최종 피해량의 ([SojiRyoshuEchoPast] x <style="highlight">4</style>)%만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041503].levelList[level=4].coinlist[#0].coindescs[#5].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x <style="highlight">4</style>)% of this Coin's final damage
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x <style="highlight">4</style>)% końcowych obrażeń tej monety
283. [Umiejętność 4 (×0) (ulepszenie 1) — nazwa] 천살[天殺]
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 16 · monety: 1 (+2)
   limit: do 50 znaków
   EN: Slay the Heavens - Tiansha [天殺]
   PL: Zgładzić niebiosa
284. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n이 스킬을 사용하는 동안 아군의 기본 정신력 감소 조건을 비활성화\n[WhenUse] 이번 전투 동안 공격 레벨 1 감소, 공격 기본 위력 1 증가 (전투당 4회)\n[TargetKill] 정신력 20 회복\n[TargetKill] 이 스킬로 가한 피해량만큼 [RyoshuEGOPF] 얻음
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [TargetKill], [RyoshuEGOPF]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [TargetKill] = [대상 처치 시] / [On Target Kill]; [RyoshuEGOPF] = 나생[羅生] / Entangled Life [羅生]
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\nDeactivates allies' "Base factors decreasing Sanity" while using this Skill\n[WhenUse] For this Encounter, lose 1 Offense Level and gain Base Power +1 for this unit's Attacks (4 times per Encounter)\n[TargetKill] Heal 20 SP\n[TargetKill] Gain [RyoshuEGOPF] equal to damage dealt using this Skill
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów\nW czasie jej użycia nie działają podstawowe warunki spadku Poczytalności sojuszników\n[WhenUse] Do końca walki poziom ataku -1, moc bazowa ataku +1 (4 razy na walkę)\n[TargetKill] Odzyskuje 20 pkt Poczytalności\n[TargetKill] Zyskuje: [RyoshuEGOPF] w liczbie obrażeń zadanych tą umiejętnością
285. [Umiejętność 4 (×0) (ulepszenie 1) — tekst klimatyczny] “퉷. 부모는 하늘 같다던가?”
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].flavor
   limit: do 150 znaków
   EN: "*spit* How does that saying go again? That ya gotta venerate your parents like you venerate the very heavens?"
   PL: “Tfu. Podobno rodzice są jak niebiosa?”
286. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [PhantomIncisionID] 20 부여
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Inflict 20 [PhantomIncisionID]
   PL: [OnSucceedAttack] Nakłada: [PhantomIncisionID] 20
287. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 거미집 소속 아군 인격이면, 대상 최대 체력의 120%만큼 고정 피해
   źródło: Skills_personality-04.json :: dataList[id=1041505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target is a The House of Spiders ally, deal 120% HP damage as fixed damage
   PL: [OnSucceedAttack] Jeśli cel to sojusznicza Tożsamość z Domu Pająków: stałe obrażenia równe 120% maks. HP celu
288. [Umiejętność 5 (×0) (ulepszenie 1) — nazwa] 필연쇄[必然殺]
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 10 · monety: 1 (+4)
   limit: do 40 znaków
   EN: Inevitable Termination [必然殺]
   PL: Nieuniknione zakończenie
289. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[WhenUse] 자신의 [Breath] 횟수 1 증가\n[BeforeAttack] 이 스킬을 호출한 스킬이 스킬 3이면,\n- 가중치가 [SojiRyoshuEchoFuture]을 보유한 모든 적의 수로 변경됨 (최소 1)\n- [SojiRyoshuEchoFuture]을 보유한 적을 대상으로 우선 지정\n[EndSkill] 대상의 [SojiRyoshuEchoFuture] 소멸
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Breath], [BeforeAttack], [SojiRyoshuEchoFuture], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SojiRyoshuEchoFuture] = 잔영 / Phantom Trace; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[WhenUse] Gain +1 [Breath] Count\n[BeforeAttack] If this Skill was triggered by Skill 3,\n- Apply this Skill's Atk Weight equal to the number of enemies that have [SojiRyoshuEchoFuture] (min 1)\n- Prioritize enemies that have [SojiRyoshuEchoFuture]\n[EndSkill] Target's [SojiRyoshuEchoFuture] expires
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnych i nie da się jej ponownie użyć za sprawą zewnętrznych efektów\n[WhenUse] Zyskuje: [Breath] (licznik +1)\n[BeforeAttack] Jeśli umiejętność, która ją wywołała, to Umiejętność 3:\n- waga ataku równa liczbie wszystkich wrogów z efektem [SojiRyoshuEchoFuture] (co najmniej 1)\n- wrogowie z efektem [SojiRyoshuEchoFuture] są celami w pierwszej kolejności\n[EndSkill] Znika: [SojiRyoshuEchoFuture] celu
290. [Umiejętność 5 (×0) (ulepszenie 1) — tekst klimatyczny] “호오… 무언가를 남겨내고 마는 지혜성도를 그런 방식으로도 쓸 수 있었나. 좀 치사하긴 해도, 반드시 맞을 수밖에 없는 공격이라니… 하! 그 검, 마음에 드는군!”
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].flavor
   limit: do 290 znaków
   EN: "Oho... What an ingenious way to use the Dihui Star's Blade, the sword that always leaves a lingering something in its wake. Attacks that are impossible to avoid seem a bit cheap, but... hah! I've got to say, I like that sword!"
   PL: “Hoo… Więc Miecza Gwiazdy Mądrości Ziemi, który zawsze coś po sobie zostawia, można użyć i w ten sposób. Trochę to nieczyste, ale atak, przed którym nie sposób się uchylić… Ha! Podoba mi się ten miecz!”
291. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [PhantomIncisionID] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 자신의 [SojiRyoshuEchoPast]만큼 [PhantomIncisionID] 부여 (최대 4)
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Activate [Combustion] on target. Target loses 1 [Combustion] Count
   PL: [OnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1
295. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 5 — opis] [CriticalOnSucceedAttack] [SlashTakeDamageUp] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041506].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [SlashTakeDamageUp]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SlashTakeDamageUp] = 참격 취약 / Slash Fragility
   EN: [CriticalOnSucceedAttack] Inflict 1 [SlashTakeDamageUp]
   PL: [CriticalOnSucceedAttack] Nakłada: [SlashTakeDamageUp] 1
296. [Umiejętność 6 (×0) (ulepszenie 3) — nazwa] 공간참 - 잔 [空間斬 - 殘]
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 16 · monety: 2 (+1)
   limit: do 50 znaków
   EN: Rend Space - Echoshear [空間斬 - 殘]
   PL: Cięcie przestrzeni - Echo
297. [Umiejętność 6 (×0) (ulepszenie 3) — opis] [WhenUse] 자신의 ([SojiRyoshuEntangle]) 수치만큼 이 스킬의 기본 위력이 1 감소하고, 스킬의 2코인 사용 전에 1코인이 추가됨\n[WhenUse] 자신의 [SojiRyoshuEchoPast] 수치당 마지막 코인 위력 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투의 경우, 부위로 판정)\n[EndSkill] 자신의 [SojiRyoshuEchoPast] 최솟값, 최댓값이 1 증가하고, [SojiRyoshuEchoPast]을 최솟값으로 초기화 (전투당 최대 2회 증가)\n[EndSkill] [PhantomIncisionTotalID] 50 소모
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SojiRyoshuEntangle], [SojiRyoshuEchoPast], [EndSkill], [PhantomIncisionTotalID]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SojiRyoshuEntangle] = 절연[絕緣] / String Severance [絕緣]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [EndSkill] = [공격 종료시] / [Attack End]; [PhantomIncisionTotalID] = 지혜성도 / Dihui Star's Blade
   EN: [WhenUse] For every [SojiRyoshuEntangle] on self, this Skill loses 1 Base Power and gains an extra Coin 1 before using Coin 2\n[WhenUse] The final Coin gains Coin Power +1 for every [SojiRyoshuEchoPast] on self\n[WhenUse] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[EndSkill] Raise [SojiRyoshuEchoPast]'s Min & Max Stack cap by 1 and reset [SojiRyoshuEchoPast] on self to minimum Stack (max 2 times per Encounter)\n[EndSkill] Consume 50 [PhantomIncisionTotalID]
   PL: [WhenUse] Moc bazowa tej umiejętności -1 za każdy punkt efektu ([SojiRyoshuEntangle]) na sobie, a przed 2. monetą dochodzi 1 moneta\n[WhenUse] Moc ostatniej monety +1 za każdy punkt efektu [SojiRyoshuEchoPast] na sobie\n[WhenUse] Obrażenia +50% za każdy cel mniej niż waga ataku tej umiejętności (w skupionej walce wg części)\n[EndSkill] [SojiRyoshuEchoPast] na sobie: min. i maks. wartość +1, potem [SojiRyoshuEchoPast] wraca do minimum (wzrost maks. 2 razy na walkę)\n[EndSkill] Zużywa: [PhantomIncisionTotalID] 50
298. [Umiejętność 6 (×0) (ulepszenie 3) — tekst klimatyczny] “처음 보는 렌드 스페이스. 새로운 형태로 공간을 베어내는 참격이네요.”\n”공간을 벤 뒤에도 계속 검을 수련하다 보면, 저마다의 방식으로 공간을 벨 수 있게 된다는 이야기, 들어보셨나요? 자신만의 포인트가 궤적에 묻어나오기 시작하면, 공간을 더 오래 갈라놓을 수도, 오히려 더 찰나와 같이 베어낼 수도 있답니다.”\n”공간을 베는 방법은 검을 쓰는 자들에겐 일종의 프라이드. 그 방식을 두고 말다툼이 벌어지기도 하죠. 후훗. 다른 마에스트로들과 예술로 다투던 때가 떠오르는 걸요?”
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].flavor
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This indeed paves a new avenue in the field of space-rending techniques."\n"Have you heard? One might think that rending the very fabric of space is the culmination of the Way of the Blade, but the path extends beyond that. Continue training, and one develops their own unique style of doing so. It adds another layer of artistry by leaving an unconventional touch to the universal technique, allowing for the rent to linger or, sometimes, even be reduced into the flash of an instant."\n"It is somewhat of a point of pride for those who walk the Way of the Blade, meaning that it is also a frequent point of contention in the field. Fuhu, it is reminiscent of the days I used to engage in discourse of comparable belligerence with the other Maestros."
   PL: “Rend Space, jakiego jeszcze nie było dane mi widzieć. Cięcie, które rozcina przestrzeń w zupełnie nowej formie.”\n”Czy obiło się o uszy, że kto po rozcięciu przestrzeni dalej ćwiczy miecz, ten z czasem tnie ją na swój własny sposób? Gdy na śladzie ostrza zaczyna wychodzić własny styl, przestrzeń można rozciąć na dłużej albo przeciwnie, ciąć krócej niż mgnienie.”\n”Sposób cięcia przestrzeni to dla władających mieczem rodzaj dumy. Zdarzają się o to nawet kłótnie. Hu, hu. Aż przypominają mi się dawne spory o sztukę z innymi Maestro.”
299. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
300. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
301. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
302. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +30%
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 270 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [PhantomIncisionID]을 모두 소모하여, 이 코인의 최종 피해량의 (소모값 / 10)%만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhantomIncisionID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: [OnSucceedAttack] Consume all [PhantomIncisionID] on target and deal Slash damage equal to ([PhantomIncisionID] consumed / 10)% of this Coin's final damage
   PL: [OnSucceedAttack] Zużywa cały efekt [PhantomIncisionID] celu; obrażenia od Cięcia równe (zużyta wartość / 10)% końcowych obrażeń tej monety
304. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] 이 코인의 최종 피해량의 ([SojiRyoshuEchoPast] x 4)%만큼 참격 피해
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [SojiRyoshuEchoPast]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: [CriticalOnSucceedAttack] Deal Slash damage equal to ([SojiRyoshuEchoPast] x 4)% of this Coin's final damage
   PL: [CriticalOnSucceedAttack] Obrażenia od Cięcia równe ([SojiRyoshuEchoPast] x 4)% końcowych obrażeń tej monety
305. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 4 — opis] [CriticalOnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#1].coindescs[#3].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 5 — opis] [CriticalOnSucceedAttack] 대상의 [Laceration] 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041507].levelList[level=3].coinlist[#1].coindescs[#4].desc
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność 7 (×0) (ulepszenie 3) — nazwa] 공간참 - 연[空間斬 - 緣]
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 14 · monety: 2 (+3)
   limit: do 60 znaków
   EN: Rend Space - String Connection [空間斬 - 緣]
   PL: Cięcie przestrzeni - Więź
308. [Umiejętność 7 (×0) (ulepszenie 3) — opis] [CantDuel]\n이 스킬은 대상의 수비 스킬을 발동시키지 않음\n[WhenUse] [Breath] 5 얻음\n[WhenUse] [SojiRyoshuShin] 얻음\n[EndSkill] 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Breath], [SojiRyoshuShin], [EndSkill]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [SojiRyoshuShin] = 신(心) - 지혜성[地慧星] / Shin (心) - Dihui Star [地慧星]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: [CantDuel]\nThis Skill does not trigger the target's Defense Skills\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain [SojiRyoshuShin]\n[EndSkill] Remove this unit's first Stagger Threshold (once per Encounter)
   PL: [CantDuel]\nTa umiejętność nie uruchamia umiejętności obronnej celu\n[WhenUse] Zyskuje: [Breath] 5\n[WhenUse] Zyskuje: [SojiRyoshuShin]\n[EndSkill] Usuwa 1 swój najwyższy próg przełamania (1 raz na walkę)
309. [Umiejętność 7 (×0) (ulepszenie 3) — tekst klimatyczny] “공간을 따라 이미 베어진 궤적에 잠깐이나마 상대를 공간째로 박제하듯 고정시켰는가.”\n”본래 저러한 참격에 당한 자는 너무 예리하게 베여, 베인 사실조차 인지하지 못할 것이오. 혹은 공간을 점한 검흔 때문에 사지를 움직이지 못하다, 뒤늦게 피를 토해냈을 테지.”\n”허나... 저 검격은 다르오.”\n”검으로 벤 것은 하나의 궤적이지만, 납도를 함과 동시에 그 궤적으로 지나갔을 수많은 베어냄을 사고하며 구현한 기예…”\n”으음, 그날 이후로 눈에 자주 밟히는구료. 저 참격과 같이 인과를 뒤집어 놓은 듯한 기예들이.”
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].flavor
   limit: do 940 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Taxidermied and immobilized does the foe lie in the trace the blade has rent in space."\n"Such bladework is oft of utter keenness that its victims know not that they have been hewn; or even if they are somehow cognizant of the fact, they are affixed by a bladetrail that has seized the space they inhabit, only to bleed when the moment passes."\n"Yet... the difference lies in how it cuts."\n"The blade has indeed hewn but a singular trace, yet in sheathing it the wielder has conjured in their mind the multitude of slashes that have followed the same path—a most precise technique."\n"Hm. Oft have I come across techniques such as that slash in the days following the incident, techniques that seem to contradict the very nature of causality."
   PL: “Więc na śladzie, który już przeciął przestrzeń, na mgnienie przyszpilono wroga wraz z nią, niby wypchany okaz.”\n”Kto padł ofiarą takiego cięcia, zwykle nie wie nawet, że go rozcięto, tak ostre było ostrze. Albo nie mógł ruszyć kończynami przez ślad ostrza, który zajął przestrzeń, i dopiero po czasie pluł krwią.”\n”Lecz… to cięcie jest inne.”\n”Mieczem wycięto jeden ślad, ale chowając ostrze do pochwy, pomyślano niezliczone cięcia, które mogłyby nim pójść, i je urzeczywistniono. To dopiero kunszt…”\n”Hmm, od tamtego dnia często widuję takie sztuki, jakby jak to cięcie stawiały przyczynę i skutek na głowie.”
310. [Umiejętność 7 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
311. [Umiejętność 7 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
312. [Umiejętność 7 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Combustion] 발동. 대상의 [Combustion] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Obrona (ulepszenia 1,4) — nazwa] 잔상보[殘像步]
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=1].name ; dataList[id=1041504].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Phantom Step [殘像步]
   PL: Krok widma
314. [Obrona (ulepszenie 1) — opis] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=1].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SojiRyoshuEntangle], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SojiRyoshuEntangle] = 절연[絕緣] / String Severance [絕緣]; [Breath] = 호흡 / Poise
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)
   PL: [StartBattle] Wyznacza 1 sojuszniczą Tożsamość z Domu Pająków o najpóźniejszej pozycji w składzie (2 razy na turę)\n- Jeśli [SojiRyoshuEntangle] na sobie wynosi co najmniej 1, wyznacza 1 więcej\n- Gdy cel skończy wszystkie wyposażone umiejętności tej tury, zostanie przełamany lub nie ma czego użyć, atakuje go jednostronnie: ‘Zgładzić niebiosa’ (1 raz na Tożsamość)\n- Uczeń Małego Palca z Domu Pająków Sinclair ma najniższy priorytet wyznaczenia\n[StartBattle] Zyskuje: [Breath] (licznik +3) (1 raz na turę)
315. [Obrona (ulepszenia 1,4) — tekst klimatyczny] “그건 내 잔상이다만”
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=1].flavor ; dataList[id=1041504].levelList[level=4].flavor
   limit: do 120 znaków
   EN: "What you're pursuing is my phantom."
   PL: “To tylko mój powidok.”
316. [Obrona (ulepszenie 4) — opis] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)\n<style="highlight">[OnSucceedEvade] [Breath] 1 얻음 (턴당 3회)</style>
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=4].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [SojiRyoshuEntangle], [Breath], [OnSucceedEvade]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SojiRyoshuEntangle] = 절연[絕緣] / String Severance [絕緣]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)</style>
   PL: [StartBattle] Wyznacza 1 sojuszniczą Tożsamość z Domu Pająków o najpóźniejszej pozycji w składzie (2 razy na turę)\n- Jeśli [SojiRyoshuEntangle] na sobie wynosi co najmniej 1, wyznacza 1 więcej\n- Gdy cel skończy wszystkie wyposażone umiejętności tej tury, zostanie przełamany lub nie ma czego użyć, atakuje go jednostronnie: ‘Zgładzić niebiosa’ (1 raz na Tożsamość)\n- Uczeń Małego Palca z Domu Pająków Sinclair ma najniższy priorytet wyznaczenia\n[StartBattle] Zyskuje: [Breath] (licznik +3) (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje: [Breath] 1 (3 razy na turę)</style>
317. [Pasywka bojowa (od ulepszenia 1) — nazwa] 재회[再会]
   źródło: Passives.json :: dataList[id=1041502].name
   limit: do 40 znaków
   EN: Saikai [再会]
   PL: Ponowne spotkanie
318. [Pasywka bojowa (od ulepszenia 1) — opis] 전투에 첫 등장 시, [SojiRyoshuEchoPast] 0, [SojiRyoshuEntangle] 0 얻음.\n\n전투에 첫 등장 시, 편성된 거미집 소속 아군 인격(자신 포함) 3명당 [SojiRyoshuEchoPast]의 최솟값, 최댓값이 1 증가 (최대 3)\n\n거미집 소속 인격이 출전중이면, 자신이 체력 피해를 받을 때 현재 체력 비율이 가장 낮은 거미집 소속 아군 인격에게 받은 체력 피해를 전가함\n\n체력이 0이 되는 피해를 받을 때 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n거미집 소속 아군 인격이 사망한 상태면, 아래 효과 적용\n- [SojiRyoshuEchoPast] 1 얻음\n- 사망한 인격에 따라 이번 전투 동안 아래 추가 효과를 얻음\n · 거미집 검지 아비 이상 : 기본 공격 스킬 사용시 마지막 코인이 [SuperCoin]으로 변경됨. 기본 공격 스킬의 [SuperCoin]의 피해량 +10%\n · 검지 대행자 - 개화[TabExplain] E.G.O:: 대행 돈키호테 : 기본 공격 스킬 사용시 [Breath] 2 얻음. 기본 공격 스킬 크리티컬 적중시 [Sinking] 1 부여\n · 거미집 중지 제자 이스마엘 : 방어 레벨 +2, 기본 스킬로 부여하는 [Combustion] 위력 +1\n · 거미집 약지 아비 홍루 : [MelodyBodyArt] 얻음\n · 거미집 약지 제자 파우스트 : 매 턴 시작시 최대 체력의 10%만큼 보호막 얻음\n · 거미집 소지 제자 싱클레어 : 매 턴 시작시 [Breath] 횟수 1, [CriticalDamageUp] 1 얻음\n\n대기 해제 또는 복귀할 인격이 없으면, 사망 상태인 아군 거미집 소속 인격 3명당 거미집의 검 료슈의 슬롯 수 +1 (최대 3회 증가)\n- 이 효과로 인해 해당 전투의 최대 슬롯 수를 초과하여 슬롯이 증가할 수 없음\n- 일부 콘텐츠의 슬롯 증가 제한 효과를 무시하고 발동 가능\n\n이 인격은 [Combustion], [Laceration], [Breath]을 부여하는 인격으로만 취급됨\n\n특정 조건 달성 시 이번 전투 동안 전투 BGM을 변경 (일부 전투 제외)
   źródło: Passives.json :: dataList[id=1041502].desc
   limit: do 2730 znaków
   tokeny: zachowaj dokładnie: \n, [SojiRyoshuEchoPast], [SojiRyoshuEntangle], [SuperCoin], [TabExplain], [Breath], [Sinking], [Combustion], [MelodyBodyArt], [CriticalDamageUp], [Laceration]
   znaczenie tagów: [SojiRyoshuEchoPast] = 얽힘 / Entanglement; [SojiRyoshuEntangle] = 절연[絕緣] / String Severance [絕緣]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn; [MelodyBodyArt] = 신체가 울리는 선율 / Somatic Frisson-inspiring Melody; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up …
   EN: Upon entering the Encounter for the first time, gain 0 [SojiRyoshuEchoPast] and 0 [SojiRyoshuEntangle]\n\nUpon entering the Encounter for the first time, for every 3 The House of Spiders Identities in the Loadout (including this unit), raise [SojiRyoshuEchoPast]'s Min & Max Stack cap by 1 (max 3)\n\nIf any of The House of Spiders allied Identities are on the field, transfer HP damage taken to The House of Spiders Identity that has the lowest current HP percentage\n\nWhen this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\nApply the following effects based on The House of Spiders ally death:\n- Gain 1 [SojiRyoshuEchoPast]\n- For this Encounter, gain additional effects based on which of The House of Spiders allied Identity was defeated\n · The House of Spiders: The Index Nursefather Yi Sang: On Base Attack Skill Use, convert the final Coin into [SuperCoin]. Deal +10% damage with Base Attack Skills' [SuperCoin]s\n · The Index Proxy - Effloresced E.G.O::Procuration Don Quixote: On Base Attack Skill Use, gain 2 [Breath]. On Crit using Base Attack Skills, inflict 1 [Sinking]\n · The House of Spiders: The Middle Apprentice Ishmael: Defense Level +2. Inflict +1 more [Combustion] Potency using Base Skills\n · The House of Spiders: The Ring Nursefather Hong Lu: Gain [MelodyBodyArt]\n · The House of Spiders: The Ring Apprentice Faust: Gain Shield equal to 10% HP at every Turn Start\n · The House of Spiders: The Pinky Apprentice Sinclair: Gain +1 [Breath] Count and 1 [CriticalDamageUp] at every Turn Start\n\nIf there are no Identities left to Substitute or Return, Blade of the House of Spiders Ryōshū gains +1 Skill Slot for every 3 The House of Spiders allies that are defeated (max 3 times)\n- This effect cannot increase Skill Slots beyond the maximum Skill Slot cap of this Encounter\n- For certain game contents, this effect can activate regardless of the contents' Skill Slot increase restriction\n\nThis Identity only counts as an "Identity that applies [Combustion], [Laceration], and [Breath]"\n\nWhen conditions are met, change battle music for the rest of the Encounter (excluding certain Encounters)
   PL: Przy pierwszym wejściu do walki zyskuje: [SojiRyoshuEchoPast] 0, [SojiRyoshuEntangle] 0.\n\nPrzy pierwszym wejściu do walki za każde 3 sojusznicze Tożsamości z Domu Pająków w składzie (wliczając tę) min. i maks. wartość [SojiRyoshuEchoPast] +1 (maks. 3)\n\nJeśli w walce jest Tożsamość z Domu Pająków, otrzymane obrażenia HP przenosi na sojuszniczą Tożsamość z Domu Pająków o najniższym odsetku HP\n\nPrzy obrażeniach, które sprowadziłyby HP do 0, w tej turze HP nie spada poniżej 1 (1 raz na walkę)\n\nJeśli zginęła sojusznicza Tożsamość z Domu Pająków, działają poniższe efekty\n- Zyskuje: [SojiRyoshuEchoPast] 1\n- Zależnie od poległej Tożsamości do końca walki zyskuje dodatkowo:\n · Ojciec Wskaziciela z Domu Pająków Yi Sang: przy podstawowej umiejętności ataku ostatnia moneta zmienia się w: [SuperCoin]. Obrażenia efektu [SuperCoin] tej umiejętności +10%\n · Pełnomocnik Wskaziciela - Rozkwitłe[TabExplain] E.G.O:: Pełnomocnictwo Don Quixote: przy podstawowej umiejętności ataku zyskuje: [Breath] 2. Jej trafienie krytyczne nakłada: [Sinking] 1\n · Uczeń Środkowego Palca z Domu Pająków Ishmael: poziom obrony +2, moc [Combustion] z podstawowych umiejętności +1\n · Ojciec Serdecznego Palca z Domu Pająków Hong Lu: zyskuje: [MelodyBodyArt]\n · Uczeń Serdecznego Palca z Domu Pająków Faust: na początku każdej tury zyskuje Tarczę równą 10% maks. HP\n · Uczeń Małego Palca z Domu Pająków Sinclair: na początku każdej tury zyskuje: [Breath] (licznik +1), [CriticalDamageUp] 1\n\nJeśli nie ma Tożsamości mogących wejść z rezerwy lub wrócić, za każde 3 poległe sojusznicze Tożsamości z Domu Pająków sloty Ryōshū, Ostrza Domu Pająków, +1 (maks. 3 razy)\n- Ten efekt nie zwiększy slotów ponad maksimum danej walki\n- Działa mimo ograniczeń wzrostu slotów w niektórych trybach\n\nTa Tożsamość liczy się tylko jako nakładająca: [Combustion], [Laceration], [Breath]\n\nPo spełnieniu określonego warunku zmienia muzykę bitewną do końca walki (poza niektórymi walkami)
319. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 받는 피해를 거미집 인격에게 전가
   źródło: Passives.json :: dataList[id=1041502].summary
   limit: do 120 znaków
   EN: Transfer damage taken to The House of Spiders Identities
   PL: Przenosi otrzymywane obrażenia na Tożsamości z Domu Pająków
320. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] ‘다시 만나고 싶지 않은 것은 다시 만나게 되고, 다시 만나고 싶은 것은 다시 만날 수 없다.’\n’그렇기 때문에 재회의 순간에는 마음을 독하게 먹어야 한다.’
   źródło: Passives.json :: dataList[id=1041502].flavor
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'The things I dread seeing again always come back. The things I ache to see again never do.'\n'That is why I must steel my heart cold in the moment of reunion.'
   PL: ‘To, czego nie chce się już spotkać, spotyka się znowu, a tego, co chce się spotkać, nie spotka się nigdy więcej.’\n’Dlatego w chwili ponownego spotkania trzeba stwardnieć sercem.’
321. [Pasywka bojowa (od ulepszenia 1) — nazwa] 시공간 잔상 분열
   źródło: Passives.json :: dataList[id=1041504].name
   limit: do 50 znaków
   EN: Spacetime Afterimage Collapse
   PL: Rozpad czasoprzestrzennego powidoku
322. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작시 무작위 적 1명에게 [SojiRyoshuEchoFuture] 부여 (집중 전투인 경우, 본체로 판정)\n- 사망한 아군 거미집 소속 인격 3명당, 추가로 무작위 적 1명에게 [SojiRyoshuEchoFuture] 부여 (최대 3개 생성)\n- 전투 시작 시 [SojiRyoshuEchoFuture]이 부여된 적을 기본 공격 스킬 메인 타겟으로 지정했으면, 해당 스킬 사용 전 ‘필연쇄’로 일방 공격함. (턴당 1회)\n- [SojiRyoshuEchoFuture]을 보유한 대상에게 기본 공격 스킬 사용시,\n · 해당 스킬 코인이 모두 [SuperCoin]으로 변경되고, 최종 위력 +1\n · [SojiRyoshuEchoPast] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1041504].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n, [SojiRyoshuEchoFuture], [SuperCoin], [SojiRyoshuEchoPast]
   znaczenie tagów: [SojiRyoshuEchoFuture] = 잔영 / Phantom Trace; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: Turn Start: Inflict [SojiRyoshuEchoFuture] on a random enemy (in Focused Encounters, the Core)\n- Inflict [SojiRyoshuEchoFuture] on 1 additional random enemy for every 3 defeated The House of Spiders allied Identities (max 3)\n- Combat Start: If an enemy that has [SojiRyoshuEchoFuture] is the main target of this unit's Base Attack Skills, use "Inevitable Termination" as an Unopposed Attack before using the said Base Attack Skill (once per turn)\n- On Base Attack Skill Use against target that has [SojiRyoshuEchoFuture],\n · Convert all Coins of the said Skill into [SuperCoin]s and gain Final Power +1\n · Gain 1 [SojiRyoshuEchoPast] (once per turn)
   PL: Na początku tury nakłada na 1 losowego wroga: [SojiRyoshuEchoFuture] (w skupionej walce liczy się Korpus)\n- Za każde 3 poległe sojusznicze Tożsamości z Domu Pająków nakłada na kolejnego losowego wroga: [SojiRyoshuEchoFuture] (maks. 3)\n- Jeśli na początku walki wróg z efektem [SojiRyoshuEchoFuture] jest głównym celem podstawowej umiejętności ataku, przed jej użyciem atakuje go jednostronnie: ‘Nieuniknione zakończenie’ (1 raz na turę)\n- Przy podstawowej umiejętności ataku na cel z efektem [SojiRyoshuEchoFuture]:\n · wszystkie jej monety zmieniają się w: [SuperCoin], moc końcowa +1\n · zyskuje: [SojiRyoshuEchoPast] 1 (1 raz na turę)
323. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] “끊임없이 나뉘어지고. 나뉘어 갈라진 미래를 마주하고. 그 미래 속에서 다시 베고.”\n”그렇게 분열하면서도 자아를 지켜낼 수 있다니, 근성 하나는 대단하군.”
   źródło: Passives.json :: dataList[id=1041504].flavor
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "To be frayed without cease, and face each frayed strand of the future, and again continue to sever within each and every one of those futures..."\n"To endure that much fragmentation without losing oneself... That's a helluva lot of grit."
   PL: “Bez końca się rozszczepiać. Stawać wobec rozszczepionej przyszłości. I ciąć w niej od nowa.”\n”Tak się rozpadać i mimo to nie zgubić własnego ja… trzeba przyznać, niezły hart ducha.”
324. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Pride) — nazwa] 잔상 반향
   źródło: Passives.json :: dataList[id=1041501].name
   limit: do 40 znaków
   EN: Afterimage Reverberation
   PL: Echo powidoku
325. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Pride) — opis] 자신의 20을 초과하는 [Breath] 위력 1당 자신의 기본 공격 스킬 크리티컬 피해량 +1% (최대 10%)\n자신의 기본 공격 스킬이 크리티컬 적중시, [PhantomIncisionID] 1 부여\n\n아군을 대상으로 한 공격 스킬로 삼천대세계 E.G.O 패시브[TabExplain] 발동 가능
   źródło: Passives.json :: dataList[id=1041501].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [PhantomIncisionID], [TabExplain]
   znaczenie tagów: [Breath] = 호흡 / Poise; [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: Deal +1% damage on Critical Hit using Base Attack Skills for every 1 surplus [Breath] past 20 [Breath] on self (max 10%)\nOn Crit using Base Attack Skills, inflict 1 [PhantomIncisionID]\n\nGreat Trichiliocosm Ryōshū E.G.O Passive can be activated using Attack Skills targeting allies
   PL: Za każdy punkt mocy [Breath] na sobie ponad 20 obrażenia krytyczne podstawowych umiejętności ataku +1% (maks. 10%)\nPrzy trafieniu krytycznym podstawowej umiejętności ataku nakłada: [PhantomIncisionID] 1\n\nAtaki wycelowane w sojuszników mogą wywołać pasywkę E.G.O Wielkiego Trzytysięcznego Świata[TabExplain]
326. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Pride) — podsumowanie] 크리티컬 피해량 증가[TabExplain], 크리티컬 적중시 [PhantomIncisionID] 부여
   źródło: Passives.json :: dataList[id=1041501].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain], [PhantomIncisionID]
   znaczenie tagów: [PhantomIncisionID] = 검흔[잔상] / Bladetrail [Afterimage]
   EN: Deal more damage on Critical Hit, inflict [PhantomIncisionID] On Crit
   PL: Większe obrażenia krytyczne[TabExplain]; przy trafieniu krytycznym nakłada: [PhantomIncisionID]
327. [Pasywka bojowa (od ulepszenia 3) — nazwa] 지혜성[地慧星]
   źródło: Passives.json :: dataList[id=1041503].name
   limit: do 40 znaków
   EN: Dihui Star [地慧星]
   PL: Gwiazda Mądrości Ziemi
328. [Pasywka bojowa (od ulepszenia 3) — opis] 자신의 [PhantomIncisionTotalID]가 50 이상이면, 해당 턴의 마지막 순서에 무작위 적에게 ‘공간참 - 연’ 발동 (전투당 1회)\n- 이 효과로 ‘공간참 - 연’을 사용한 후, 자신에게 아래 효과 적용\n· 이번 전투 동안 퇴각 불가\n· 턴 종료시 자신의 [PhantomIncisionTotalID]가 50 이상이면, 다음 턴 시작시 기본 스킬 하나를 ‘공간참 - 잔’으로 변경 (가장 왼쪽 슬롯의 아래 스킬 우선 적용)
   źródło: Passives.json :: dataList[id=1041503].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [PhantomIncisionTotalID]
   znaczenie tagów: [PhantomIncisionTotalID] = 지혜성도 / Dihui Star's Blade
   EN: At 50+ [PhantomIncisionTotalID], activate "Rend Space - String Connection" against a random enemy at the very end of that turn (once per Encounter)\n- After using "Rend Space - String Connection" due to this effect, apply the following effects on self:\n· Cannot Retreat for this Encounter\n· Turn End: At 50+ [PhantomIncisionTotalID], replace a Base Skill with "Rend Space - Echoshear" at the next Turn Start (prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)
   PL: Jeśli [PhantomIncisionTotalID] na sobie wynosi co najmniej 50, na końcu kolejności tej tury używa ‘Cięcie przestrzeni - Więź’ na losowym wrogu (1 raz na walkę)\n- Po użyciu ‘Cięcie przestrzeni - Więź’ tym efektem:\n· do końca walki nie może się wycofać\n· jeśli na koniec tury [PhantomIncisionTotalID] na sobie wynosi co najmniej 50, na początku następnej jedną podstawową umiejętność zmienia w ‘Cięcie przestrzeni - Echo’ (najpierw dolna umiejętność z lewego skrajnego slotu)
329. [Pasywka bojowa (od ulepszenia 3) — tekst klimatyczny] “지혜성도. 천살성도. 별이 벼려진 검을 두 개나 손에 넣었다면, 그대는 대체 어떤 별이라 할 수 있겠는가.”\n”지나친 욕심 끝에 망가지거나 베어져버린 별들이 있음을 그대의 아비 또한 말해주었을 터. 두 자루의 검 중, 오직 하나만을 고르시오.”
   źródło: Passives.json :: dataList[id=1041503].flavor
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Dihui Star's Blade, and Tiansha Star's Blade. If not merely one, but <i>two</i> star-forged blades have come to reside in your hands, then I am moved to wonder, which Star's name could possibly be ideal to represent you?"\n"Your Nursefather, too, must surely have furnished you with the tale—that there had been Stars which, at the terminus of immoderate coveting, were left broken and shorn. Thus, I suggest to you, of these two blades, appoint only one as yours."
   PL: “Miecz Gwiazdy Mądrości Ziemi. Miecz Gwiazdy Rzezi Niebios. Skoro w twych dłoniach znalazły się aż dwa miecze wykute z gwiazd, jakąż to gwiazdą można cię zwać?”\n”Że są gwiazdy, które przez nadmierną chciwość strzaskano lub ścięto, twój Ojciec zapewne ci już mówił. Z dwóch mieczy wybierz tylko jeden.”
330. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Pride) — nazwa] 사사[師事]
   źródło: Passives.json :: dataList[id=1041521].name
   limit: do 40 znaków
   EN: The Master's Tutelage [師事]
   PL: Przekazanie nauk
331. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Pride) — opis] 편성 순서가 가장 빠른 아군이 기본 스킬 사용시, [Breath] 위력 2 얻음 (턴당 3회)
   źródło: Passives.json :: dataList[id=1041521].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When the ally with the earliest Deployment order uses a Base Skill, the said ally gains 2 [Breath] Potency (3 times per turn)
   PL: Gdy sojusznik o najwcześniejszej pozycji w składzie używa podstawowej umiejętności, zyskuje: [Breath] (moc 2) (3 razy na turę)
332. [Kwestia głosowa [get_10415_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=get_10415_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Kwestia głosowa [get_10415_1] (Identity Acquisition)] 나락으로 데려가 주지. 아비들이 태워지고 베어질 수만 있다면… 잊고 싶은 모든 추악한 것들을 던져두고, 더 이상 떠오르지 못하게 가라앉힐 나락이 기꺼이 되어주고말고. 와라.\n그곳에서 모든 내가 모든 당신들을 베기 위해 기다리고 있을 테니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=get_10415_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I will take you to hell. If that's what it takes to burn and cut through the Nursefathers... Then yes, I will gladly become a bottomless pit for you to cast down every ugly secret you would rather forget and never see surfaced again.\nSo come. There in its depths... await all of me from every path, waiting with our blades drawn to cut down all of you.
   PL: Zabiorę was w otchłań. Jeśli tylko Ojcowie spłoną i zostaną ścięci… z chęcią stanę się otchłanią, w którą wrzuci się wszystko, co plugawe i co chce się zapomnieć, i zatopi tak, by nigdy nie wypłynęło. Chodźcie.\nTam każda ja czeka, by ściąć każdego z was.
334. [Kwestia głosowa [lobby_morning_10415_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_morning_10415_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [lobby_morning_10415_1] (Morning Greeting)] 나는 여기서 태어나 당신들의 손에 자라난 걸까. 아니면 당신들과 얽혀 버린 끝에, 나 또한 나에게서 태어나 스스로 길러진 걸까.\n그런 구분은 내게 아무런 의미도 없겠지. 내 세상은 언제나 해가 떠오르고, 해가 져서… 햇빛도, 시간도 비껴갈 뿐이니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_morning_10415_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Was I born here and raised by your hands, or am I merely a product of entanglement that was born from and nurtured by itself?\nTo me, it is a distinction without a difference. In my world, the dawn crows and eventide glows in the same heartbeat... Even the waves of sunlight and time slip by without touching me.
   PL: Czy urodziłam się tutaj i wyrosłam w waszych rękach? A może splątana z wami w końcu urodziłam się z siebie i sama się wychowałam?\nTakie rozróżnienie nic dla mnie nie znaczy. W moim świecie słońce zawsze wschodzi i zachodzi naraz… a światło i czas tylko mnie omijają.
336. [Kwestia głosowa [lobby_noon_10415_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_noon_10415_1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [lobby_noon_10415_1] (Afternoon Greeting)] 이 넓고 좁은 집에는 내가 살아가기 위해 필요한 모든 것이 있다. 매 끼니 배불리 먹을 밥도, 편히 낮잠을 즐길만한 침구도, 취미로 삼을 만한 놀잇감도 있지.\n다만, 그뿐이다. 그것 외엔 아무것도 없어. 무엇 하나… 미련을 둘만한 것이 없어.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_noon_10415_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This house, so vast yet so narrow at the same time, offers everything needed to sustain a life. Hearty food to fill my belly every meal, pillows and bedding soft enough to enjoy a nap, and even amusements fit for pastimes.\nBut that's where it stops. That's all there is. Not a single thing... worth leaving my heart behind for.
   PL: W tym przestronnym i ciasnym domu jest wszystko, czego potrzebuję do życia. Jest jedzenie, żeby najeść się do syta przy każdym posiłku, pościel, żeby wygodnie się zdrzemnąć, i zabawki na rozrywkę.\nTylko tyle. Poza tym nie ma nic. Nic… za czym warto by tęsknić.
338. [Kwestia głosowa [lobby_night_10415_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_night_10415_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [lobby_night_10415_1] (Evening Greeting)] 기억하고 싶지 않은 장면들과 마주해야 하는 이 끔찍하고 불쾌한 순간이… 적어도 잠을 청하고자 눈을 감았을 때만큼은 내게 흘러오지 않았다면 어땠을까.\n그랬다면… 다가오는 밤조차 싫어하게 될 일은 없었을 테지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=lobby_night_10415_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In these vile, revolting moments, I am again and again dragged before sights I wish I'd never have to recall. What would it have been like, I wonder, if I was spared such torture when I close my eyes and beg for sleep?\nIf only that'd been the case... then perhaps I would never have grown to abhor the inescapable promise of nightfall.
   PL: Gdyby ta okropna, nieprzyjemna chwila, w której muszę stanąć przed obrazami, których nie chcę pamiętać, nie przychodziła do mnie przynajmniej wtedy, gdy zamykam oczy, żeby zasnąć…\nWtedy… nie znienawidziłabym nawet nadchodzącej nocy.
340. [Kwestia głosowa [smalltalk_10415_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [smalltalk_10415_1] (Chatter #1)] 나가고 싶다는 생각을 해본 적 있어. 설령 복도 속을 정처 없이 헤매더라도 이 거미집을 벗어나고 싶다고. 하지만 그 모든 해방의 끝에도 행복과 자유는 내게 찾아오지 못하겠지.\n거미집을 벗어난들, 아비들은 여전히 태연한 채로 살아갈 테니까.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_1].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I've thought of leaving, once. Wanted to tear myself free from the House of Spiders, even if it meant I'd be doomed to wander aimlessly through the endless Corridors. But in the end, all the freedom in the world won't give me the happiness and liberation I crave.\nNot so long as I escaped the House with the Nursefathers still alive and kicking.
   PL: Myślałam kiedyś, żeby stąd wyjść. Uciec z Domu Pająków, nawet gdybym miała błąkać się bez celu po Korytarzach. Ale na końcu każdego wyzwolenia i tak nie czekałoby na mnie szczęście ani wolność.\nBo nawet gdybym uciekła z Domu Pająków, Ojcowie dalej żyliby sobie spokojnie.
342. [Kwestia głosowa [smalltalk_10415_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [smalltalk_10415_2] (Chatter #2)] 끔찍하게 얽혀오는 시간 속에서 헤아릴 수 없이 문을 두드리다 알게 되었지. 금고의 문을 열 수 있는 건 나뿐이지만, 그 문이 열리지 못하게 막는 건 거미집의 아비라면 누구나 가능했으리란 걸.\n시간을 대하는 감각도, 관점도 그 순간만큼은 안식처가 되어주지 못했어. 결국… 이렇게 얽혀버렸지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_2].dlg
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I banged and banged on that door more times than I could count, trapped between moments that came entangling in all their horrendousness... until an awful realization dawned on me—that while I was the only one who could open the Time Vault, there was nothing stopping any Nursefather of the House of Spiders from keeping it locked.\nEven my intuition and perspective in sensing the flow of time gave me no reprieve. In the end... I became helplessly entangled beyond any hope of undoing the threads.
   PL: Kiedy w czasie, który plątał się okropnie, pukałam do drzwi niezliczoną ilość razy, zrozumiałam. Drzwi sejfu mogę otworzyć tylko ja, ale zablokować je, żeby się nie otworzyły, mógł każdy Ojciec Domu Pająków.\nNi wyczucie czasu, ni sposób patrzenia nie dały mi wtedy schronienia. I w końcu… splątałam się.
344. [Kwestia głosowa [smalltalk_10415_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_3].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [smalltalk_10415_3] (Chatter #3)] 나는… 여전히 기다리고 있어. 벗어날 수 없고 하늘에 닿을 수도 없이 그저 부유하기만 하는 이곳에서… 모든 아비들을 베어내고, 태워내고, 끊어낼 그날을. 절실하게 기다리고 있어.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_3].dlg
   limit: do 340 znaków
   EN: I am... waiting still, even now. In this place no one can escape from—a place ever suspended, ever barred from touching the sky... Waiting for the day when I will slash and scorch through the Nursefathers until they are severed away. How I yearn for that moment.
   PL: Ja… wciąż czekam. Tutaj, skąd nie da się uciec i gdzie nie można sięgnąć nieba, gdzie można tylko unosić się w miejscu… czekam na dzień, w którym zetnę, spalę i odetnę wszystkich Ojców. Czekam rozpaczliwie.
346. [Kwestia głosowa [smalltalk_10415_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_4].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [smalltalk_10415_4] (Post-Uptie Chat 1)] 울고 싶은 건 언제나 나였어. 아비들이 내게 무엇을 바라는지 알게 된 후로 하루도 울고 싶지 않았던 날이 없었지.\n그러니… 당신들은 눈물 한 방울 흘려선 안 돼! 슬퍼서도, 기뻐서도, 그 어떤 이유에서도! 울어선… 안 돼.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_4].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'm the only one who always deserved to cry. Not a single day passed that I didn't want to weep from the moment I first learned what the Nursefathers wanted from me.\nAnd that's why... none of you are allowed to shed even a single drop of tear! Not from sorrow, not from joy, not for any reason at all! You have no right... to cry.
   PL: To ja zawsze chciałam płakać. Odkąd zrozumiałam, czego chcą ode mnie Ojcowie, nie było dnia, żebym nie chciała płakać.\nWięc… wam nie wolno uronić ani jednej łzy! Ani ze smutku, ani z radości, z żadnego powodu! Nie wolno… wam płakać.
348. [Kwestia głosowa [smalltalk_10415_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_5].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [smalltalk_10415_5] (Post-Uptie Chat 2)] 감정만이 남아, 정작 기억이 존재하지 않는다면… 이 증오를 거둘 수 있을까? 아니, 그럴 리 없지. 내 세계는 전부 살의로 얽혀버린지 오래거든.\n그러니 이곳엔 아무것도 남지 않아야해. 기억도, 시간도, 마음도 남아선 안 돼. 그게 날 키워낸 당신들과 내가 맞닥뜨린 결말이야.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=smalltalk_10415_5].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If emotion is the only thing that remains, and the memory itself no longer exists... Could I finally lay down this hatred? No, that is impossible. Not when every thread that has entangled with my world is shaking with the intent to kill.\nAnd so nothing must be allowed to remain here. Not memory, not time, not even the heart to hold them. <i>That</i> is the ending you, who have made me into who I am, and I, will meet.
   PL: Gdyby zostały same uczucia, a wspomnień by nie było… czy mogłabym porzucić tę nienawiść? Nie, to niemożliwe. Mój świat od dawna cały splątany jest żądzą mordu.\nDlatego nic nie może tu zostać. Ani wspomnienia, ani czas, ani serce. Takie zakończenie czeka was, którzy mnie wychowaliście, i mnie.
350. [Kwestia głosowa [neglect_10415_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=neglect_10415_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Kwestia głosowa [neglect_10415_1] (Idle)] 라… 라라… 라라… 라라…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=neglect_10415_1].dlg
   limit: do 120 znaków
   EN: La... lala... lala... lala...
   PL: La… la la… la la… la la…
352. [Kwestia głosowa [gacksung_10415_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=gacksung_10415_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Kwestia głosowa [gacksung_10415_1] (Uptying)] 모든 세상에 있을 당신들을 베고… 모든 당신들을 세상에서 도려낸다… \n베어진 것들은 모두 나 홀로 머금을 테니… 그저 아뢰야식으로 돌아갈 뿐…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=gacksung_10415_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I will cut down every one of you across every world... Scrape every last trace of you out of reality...\nAnd then, I alone will hold all that has been severed... It's nothing more than a return to a state of Arayashiki.
   PL: Zetnę każdego z was we wszystkich światach… wykroję każdego z was ze świata…\nWszystko, co ścięte, wezmę w siebie sama… to tylko powrót do Arayashiki…
354. [Kwestia głosowa [formation_10415_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=formation_10415_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Kwestia głosowa [formation_10415_1] (Deployment)] 자유로워질 수 없어. 이 거미줄을 끊어내지 않고서는…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=formation_10415_1].dlg
   limit: do 120 znaków
   EN: I cannot be free from here. Not without severing the spider's thread...
   PL: Nie będę wolna. Dopóki nie przetnę tej pajęczej nici…
356. [Kwestia głosowa [battleentry_10415_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battleentry_10415_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Kwestia głosowa [battleentry_10415_1] (Stage Entry)] 반드시 벤다. 아비들도, 거미집도, 지금까지와 앞으로의 모든 것을.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battleentry_10415_1].dlg
   limit: do 150 znaków
   EN: I will cut down every one of them. The Nursefathers, the House of Spiders, all that has been and all that will be.
   PL: Na pewno zetnę. Ojców, Dom Pająków, wszystko, co było i co będzie.
358. [Kwestia głosowa [battle_select_10415_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_select_10415_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Kwestia głosowa [battle_select_10415_1] (Viewed in Battle)] …이 시계 소리 또한 끊어지겠지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_select_10415_1].dlg
   limit: do 120 znaków
   EN: ... This ticking, too, will break away in the end.
   PL: …To tykanie też się urwie.
360. [Kwestia głosowa [battle_endcommand_10415_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_endcommand_10415_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Kwestia głosowa [battle_endcommand_10415_1] (Commencing Attack)] 그려낸 대로.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_endcommand_10415_1].dlg
   limit: do 120 znaków
   EN: As painted.
   PL: Jak namalowano.
362. [Kwestia głosowa [battle_enemy_break_10415_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_enemy_break_10415_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Kwestia głosowa [battle_enemy_break_10415_1] (Enemy Stagger)] 베어낼수록…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_enemy_break_10415_1].dlg
   limit: do 120 znaków
   EN: The more I cut...
   PL: Im więcej tnę…
364. [Kwestia głosowa [battle_break_10415_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_break_10415_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Kwestia głosowa [battle_break_10415_1] (Staggered)] 지금은… 돌아가고 싶지 않아…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_break_10415_1].dlg
   limit: do 120 znaków
   EN: Not now... I don't want to return yet...
   PL: Nie teraz… nie chcę jeszcze wracać…
366. [Kwestia głosowa [battle_kill_10415_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_kill_10415_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Kwestia głosowa [battle_kill_10415_1] (Enemy Killed)] …원망도 옅어지나.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_kill_10415_1].dlg
   limit: do 120 znaków
   EN: ... Does resentment dull, too?
   PL: …Żal też blednie?
368. [Kwestia głosowa [battle_dead_10415_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_dead_10415_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Kwestia głosowa [battle_dead_10415_1] (Death)] 죽는다 해도… 끊어지질 않나…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_dead_10415_1].dlg
   limit: do 120 znaków
   EN: Even in death... It still won't be severed...
   PL: Nawet gdy umrę… nie da się odciąć…
370. [Kwestia głosowa [choice_success_p_10415_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=choice_success_p_10415_2].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Kwestia głosowa [choice_success_p_10415_2] (Check Passed)] 해왔던 숙제들에 비하면, 별 것도 아닌 일이다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=choice_success_p_10415_2].dlg
   limit: do 120 znaków
   EN: This is hardly a challenge compared to the homework I've done so far.
   PL: W porównaniu z zadaniami, które odrabiałam, to nic takiego.
372. [Kwestia głosowa [choice_fail_n_10415_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=choice_fail_n_10415_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Kwestia głosowa [choice_fail_n_10415_1] (Check Failed)] 후… 감다뒤던가.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=choice_fail_n_10415_1].dlg
   limit: do 120 znaków
   EN: *puff* "SMH," was it.
   PL: Fuu… ‘rip’, czy jak to szło.
374. [Kwestia głosowa [battle_clear_10415_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_clear_10415_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Kwestia głosowa [battle_clear_10415_1] (Victory Cry)] 내가 원망한 만큼, 아비인 당신들도 절망해야 공평한 거잖아? 모두 잊자. 모두 지워내자. 나는 나를 잊고, 나를 지워낼 테니. 당신들도 내게서, 세상에서 도려내져 온데간데없이 사라지자.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_clear_10415_1].dlg
   limit: do 310 znaków
   EN: Isn't it only fair that you Nursefathers despair just as much as I have resented? Let us forget all. Erase all. I will forget and erase myself, and you too, will be forgotten—ripped out from the world until not even a trace of you remains.
   PL: Skoro ja was nienawidziłam, to sprawiedliwie, żebyście wy, Ojcowie, też rozpaczali, nie? Zapomnijmy wszystko. Wymażmy wszystko. Ja zapomnę siebie i wymażę siebie. Wy też dajcie się wykroić ze mnie, ze świata, i zniknijcie bez śladu.
376. [Kwestia głosowa [battle_clear_ex_10415_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_clear_ex_10415_1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Kwestia głosowa [battle_clear_ex_10415_1] (Extra Conditions Fulfilled)] …….
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_clear_ex_10415_1].dlg
   limit: do 120 znaków
   EN: …….
   PL: …
378. [Kwestia głosowa [battle_defeat_10415_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_defeat_10415_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Kwestia głosowa [battle_defeat_10415_1] (Defeat Wail)] 아직… 안 끝났어… 내가… 곧 당신들의 원망대로 끝 모를 우물이 되면, 잊고 싶은 무언가를 언제든, 어떤 것이든 갈아버릴 구덩이가 되면… 가장 먼저 내게 버려질 자들은 거미집… 당신들일 거야…\n저마다 외면받아 집에서 버려진, 기억조차 하고 싶지 않은 당신들이 버려질 거라고. 하… 하하…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_KumoPinky_10415.json :: dataList[id=battle_defeat_10415_1].dlg
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's... not... over yet. Soon... soon, I'll become the bottomless well <i>just</i> like you wished in your deepest desires—the abyss where everything and anything can be ground beyond the veil of oblivion. And when I do, you'll be the first in line to be cast into me, all of you in the House of Spiders...\nYes, you, the rejects of your own homes... Your own families want nothing more than to forget about you... Haha... Hahaha...
   PL: Jeszcze… nie koniec… Kiedy… niedługo stanę się bezdenną studnią, jak tego chcieliście, dołem, który zmiele cokolwiek, co chce się zapomnieć, kiedykolwiek… pierwsi wyrzuceni do mnie będziecie wy… Dom Pająków…\nWy, odtrąceni i porzuceni przez własne domy, o których nikt nie chce nawet pamiętać, zostaniecie wyrzuceni. Ha… ha, ha…

## [000] Haute Couture:: Le Noir Footwear Hall — Ryōshū — 오트쿠튀르:: 르누아르 신발관
- ID Tożsamości: `10416` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 73 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Charge, Tremor

380. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르누아르 신발관
   źródło: Personalities.json :: dataList[id=10416].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Noir\nFootwear Hall
   PL: Haute Couture::\nDział obuwia Le Noir
381. [Karta Tożsamości — nazwa] 료슈
   źródło: Personalities.json :: dataList[id=10416].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Karta Tożsamości — nazwa z tytułem] 료슈
   źródło: Personalities.json :: dataList[id=10416].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Karta Tożsamości — opis] 료슈의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10416].desc
   limit: do 120 znaków
   EN: Ryōshū's 16th Identity
   PL: Szesnasta Tożsamość Ryōshū
384. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 불결하군
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=1].name ; dataList[id=1041601].levelList[level=2].name ; dataList[id=1041601].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: You, Revolting Thing.
   PL: Odrażające
385. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [StartBattle] 자신의 [ChargeNoirAlly] 위력이 3, [ChargeNoirAlly] 횟수가 12 이상이면,\n[ChargeNoirAlly] 횟수를 6 소모하여 최대 체력의 5%만큼 보호막 얻음 (턴당 2회)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수가 10 미만이면, 자신의 [ChargeNoirAlly] 횟수 1 증가\n[WhenUse] [RealisationAlly] 최대 15 소모\n- 합 위력 +1\n- 피해량 +(소모한 [RealisationAlly] x 3)% (최대 45%)
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=1].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [ChargeNoirAlly], [WhenUse], [RealisationAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [StartBattle] At 3+ [ChargeNoirAlly] Potency and 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain Shield equal to 5% of this unit's max HP (2 times per turn)\n[WhenUse] At fewer than 10 [ChargeNoirAlly] Count, gain +1 [ChargeNoirAlly] Count\n[WhenUse] Consume up to 15 [RealisationAlly] to apply the following:\n- Clash Power +1\n- Deal +([RealisationAlly] consumed x 3)% damage (max 45%)
   PL: [StartBattle] Jeśli [ChargeNoirAlly] na sobie ma moc 3, a [ChargeNoirAlly] licznik co najmniej 12,\nzużywa: [ChargeNoirAlly] (licznik 6) i zyskuje Tarczę równą 5% maks. HP (2 razy na turę)\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma licznik poniżej 10, zyskuje: [ChargeNoirAlly] (licznik +1)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 15)\n- Siła starcia +1\n- Obrażenia +(zużyty [RealisationAlly] x 3)% (maks. 45%)
386. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +3 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +3)
388. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [StartBattle] 자신의 [ChargeNoirAlly] 위력이 3, [ChargeNoirAlly] 횟수가 12 이상이면,\n[ChargeNoirAlly] 횟수를 6 소모하여 최대 체력의 5%만큼 보호막 얻음 (턴당 2회)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수가 10 미만이면, 자신의 [ChargeNoirAlly] 횟수 <style="highlight">2</style> 증가\n[WhenUse] [RealisationAlly] 최대 15 소모\n- 합 위력 +1\n- 피해량 +(소모한 [RealisationAlly] x 3)% (최대 45%)
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=2].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [ChargeNoirAlly], [WhenUse], [RealisationAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [StartBattle] At 3+ [ChargeNoirAlly] Potency and 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain Shield equal to 5% of this unit's max HP (2 times per turn)\n[WhenUse] At fewer than 10 [ChargeNoirAlly] Count, gain +<style="highlight">2</style> [ChargeNoirAlly] Count\n[WhenUse] Consume up to 15 [RealisationAlly] to apply the following:\n- Clash Power +1\n- Deal +([RealisationAlly] consumed x 3)% damage (max 45%)
   PL: [StartBattle] Jeśli [ChargeNoirAlly] na sobie ma moc 3, a [ChargeNoirAlly] licznik co najmniej 12,\nzużywa: [ChargeNoirAlly] (licznik 6) i zyskuje Tarczę równą 5% maks. HP (2 razy na turę)\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma licznik poniżej 10, zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">2</style>)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 15)\n- Siła starcia +1\n- Obrażenia +(zużyty [RealisationAlly] x 3)% (maks. 45%)
389. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1041601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2<style="highlight"></style>
390. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">4</style>)
391. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [StartBattle] 자신의 [ChargeNoirAlly] 위력이 3, [ChargeNoirAlly] 횟수가 12 이상이면,\n[ChargeNoirAlly] 횟수를 6 소모하여 최대 체력의 5%만큼 보호막 얻음 (턴당 2회)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수가 <style="highlight">12</style> 미만이면, 자신의 [ChargeNoirAlly] 횟수 2 증가\n<style="highlight">[WhenUse] [NoirSuitAlly]가 50 이상이면,\n합 위력 +1, 피해량 +30%</style>\n[WhenUse] [RealisationAlly] 최대 15 소모\n<style="highlight">- 최종 위력 +1</style>\n- 피해량 +(소모한 [RealisationAlly] x 3)% (최대 45%)
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [ChargeNoirAlly], [WhenUse], [NoirSuitAlly], [RealisationAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [StartBattle] At 3+ [ChargeNoirAlly] Potency and 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain Shield equal to 5% of this unit's max HP (2 times per turn)\n[WhenUse] At fewer than <style="highlight">12</style> [ChargeNoirAlly] Count, gain +2 [ChargeNoirAlly] Count\n<style="highlight">[WhenUse] At 50+ [NoirSuitAlly], Clash Power +1 and deal +30% damage</style>\n[WhenUse] Consume up to 15 [RealisationAlly] to apply the following:\n<style="highlight">- Final Power +1</style>\n- Deal +([RealisationAlly] consumed x 3)% damage (max 45%)
   PL: [StartBattle] Jeśli [ChargeNoirAlly] na sobie ma moc 3, a [ChargeNoirAlly] licznik co najmniej 12,\nzużywa: [ChargeNoirAlly] (licznik 6) i zyskuje Tarczę równą 5% maks. HP (2 razy na turę)\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma licznik poniżej <style="highlight">12</style>, zyskuje: [ChargeNoirAlly] (licznik +2)\n<style="highlight">[WhenUse] Jeśli [NoirSuitAlly] wynosi co najmniej 50,\nsiła starcia +1, obrażenia +30%</style>\n[WhenUse] Zużywa: [RealisationAlly] (maks. 15)\n<style="highlight">- Moc końcowa +1</style>\n- Obrażenia +(zużyty [RealisationAlly] x 3)% (maks. 45%)
392. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">5</style> [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">5</style>)
393. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 와서 시착해봐라
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=1].name ; dataList[id=1041602].levelList[level=2].name ; dataList[id=1041602].levelList[level=4].name
   kontekst: grzech: Pride · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Come and Try It On
   PL: Chodź przymierzyć
394. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수가 12 이상이면, 6 소모하여 합 위력 +1, 피해량 +10%\n- 자신의 [ChargeNoirAlly] 횟수 2 증가\n[WhenUse] [RealisationAlly] 최대 20 소모\n- 합 위력 +1\n- 피해량 +(소모한 [RealisationAlly])% (최대 20%)
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [RealisationAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [WhenUse]\n- At 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain Clash Power +1 and deal +10% damage\n- Gain +2 [ChargeNoirAlly] Count\n[WhenUse] Consume up to 20 [RealisationAlly] to apply the following:\n- Clash Power +1\n- Deal +([RealisationAlly] consumed)% damage (max 20%)
   PL: [WhenUse]\n- Jeśli [ChargeNoirAlly] na sobie ma licznik co najmniej 12, zużywa 6: siła starcia +1, obrażenia +10%\n- Zyskuje: [ChargeNoirAlly] (licznik +2)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 20)\n- Siła starcia +1\n- Obrażenia +(zużyty [RealisationAlly])% (maks. 20%)
395. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (자신의 [ChargeNoirAlly] 위력+1)만큼 자신의 [ChargeNoirAlly] 횟수 증가 (최대 4)
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +([ChargeNoirAlly] Potency + 1) [ChargeNoirAlly] Count (max 4)
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +moc [ChargeNoirAlly] na sobie + 1) (maks. 4)
396. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +1)
397. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수가 12 이상이면, 6 소모하여 합 위력 +1, 피해량 +10%\n- 자신의 [ChargeNoirAlly] 횟수 2 증가\n[WhenUse] [RealisationAlly] 최대 20 소모\n- 합 위력 +1\n- 피해량 +(소모한 [RealisationAlly])% (최대 20%)<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=2].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [RealisationAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [WhenUse]\n- At 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain Clash Power +1 and deal +10% damage\n- Gain +2 [ChargeNoirAlly] Count\n[WhenUse] Consume up to 20 [RealisationAlly] to apply the following:\n- Clash Power +1\n- Deal +([RealisationAlly] consumed)% damage (max 20%)<style="highlight"></style>
   PL: [WhenUse]\n- Jeśli [ChargeNoirAlly] na sobie ma licznik co najmniej 12, zużywa 6: siła starcia +1, obrażenia +10%\n- Zyskuje: [ChargeNoirAlly] (licznik +2)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 20)\n- Siła starcia +1\n- Obrażenia +(zużyty [RealisationAlly])% (maks. 20%)<style="highlight"></style>
398. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (자신의 [ChargeNoirAlly] 위력+1)만큼 자신의 [ChargeNoirAlly] 횟수 증가 (최대 <style="highlight">6</style>)
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +([ChargeNoirAlly] Potency + 1) [ChargeNoirAlly] Count (max <style="highlight">6</style>)
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +moc [ChargeNoirAlly] +1) (maks. <style="highlight">6</style>)
399. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +1 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +1)<style="highlight"></style>
400. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, [VibrationExplosion].\n대상의 [Vibration] 횟수 1 감소</style>
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, wywołuje: [VibrationExplosion].\n[Vibration] celu: licznik -1</style>
401. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수가 12 이상이면,\n6 소모하여 <style="highlight">최종 위력 +1</style>, 피해량 <style="highlight">+20%</style>\n- 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가\n<style="highlight">[WhenUse] [NoirSuitAlly]가 50 이상이면, 피해량 +15%</style>\n[WhenUse] [RealisationAlly] 최대 20 소모\n<style="highlight">- 최종 위력 +1</style>\n- 피해량 +(소모한 [RealisationAlly])% (최대 20%)
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [NoirSuitAlly], [RealisationAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [WhenUse]\n- At 12+ [ChargeNoirAlly] Count, consume 6 [ChargeNoirAlly] Count to gain <style="highlight">Final Power +1</style> and deal <style="highlight">+20%</style> damage\n- Gain +<style="highlight">4</style> [ChargeNoirAlly] Count\n<style="highlight">[WhenUse] At 50+ [NoirSuitAlly], deal +15% damage</style>\n[WhenUse] Consume up to 20 [RealisationAlly] to apply the following:\n- <style="highlight">Final Power +1</style>\n- Deal +([RealisationAlly] consumed)% damage (max 20%)
   PL: [WhenUse]\n- Jeśli [ChargeNoirAlly] na sobie ma licznik min. 12,\nzużywa 6: <style="highlight">moc końcowa +1</style>, obrażenia <style="highlight">+20%</style>\n- Zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">4</style>)\n<style="highlight">[WhenUse] Jeśli [NoirSuitAlly] wynosi min. 50, obrażenia +15%</style>\n[WhenUse] Zużywa: [RealisationAlly] (maks. 20)\n<style="highlight">- Moc końcowa +1</style>\n- Obrażenia +(zużyty [RealisationAlly])% (maks. 20%)
402. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] (자신의 [ChargeNoirAlly] 위력 + <style="highlight">3</style>)만큼 자신의 [ChargeNoirAlly] 횟수 증가 (최대 6)
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +([ChargeNoirAlly] Potency + <style="highlight">3</style>) [ChargeNoirAlly] Count (max 6)
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +moc [ChargeNoirAlly] + <style="highlight">3</style>) (maks. 6)
403. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +<style="highlight">2</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +<style="highlight">2</style>)
404. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, [VibrationExplosion].\n대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, wywołuje: [VibrationExplosion].\n[Vibration] celu: licznik -1<style="highlight"></style>
405. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 트리플 스탬피드 스티칭
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].name ; dataList[id=1041603].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Hit · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Triple Stamped Stitching
   PL: Triple Stamped Stitching
406. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수가 10 이상이면, 최대 20까지 소모하여\n피해량 +(소모한 [ChargeNoirAlly] 횟수)% (최대 20%)\n- 자신의 [ChargeNoirAlly] 횟수 3 증가\n[WhenUse] [NoirSuitAlly] 40당, 합 위력 +1, 피해량 +10% (각각 최대 2, 최대 20%)
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [NoirSuitAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat
   EN: [WhenUse]\n- At 10+ [ChargeNoirAlly] Count, consume up to 20 [ChargeNoirAlly] Count to deal +([ChargeNoirAlly] Count consumed)% damage (max 20%)\n- Gain +3 [ChargeNoirAlly] Count\n[WhenUse] For every 40 [NoirSuitAlly], Clash Power +1 and deal +10% damage (max 2 and 20% respectively)
   PL: [WhenUse]\n- Jeśli [ChargeNoirAlly] na sobie ma licznik co najmniej 10, zużywa go maks. 20,\nobrażenia +(zużyty licznik [ChargeNoirAlly])% (maks. 20%)\n- Zyskuje: [ChargeNoirAlly] (licznik +3)\n[WhenUse] Za każde 40 punktów efektu [NoirSuitAlly] siła starcia +1, obrażenia +10% (maks. odpowiednio 2 i 20%)
407. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
409. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] 피해량 +([NoirSuitAlly] 수치/2)% (최대 50%)
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NoirSuitAlly]
   znaczenie tagów: [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat
   EN: Deal +([NoirSuitAlly] Stack / 2)% damage (max 50%)
   PL: Obrażenia +(wartość efektu [NoirSuitAlly]/2)% (maks. 50%)
410. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
412. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">[StartBattle] [NoirSuitAlly] 20 얻음 (턴당 1회)</style>\n[WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수가 10 이상이면, 최대 20까지 소모하여\n피해량 +(소모한 [ChargeNoirAlly] 횟수)% (최대 20%)\n- 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가\n[WhenUse] [NoirSuitAlly] <style="highlight">30</style>당, 합 위력 +1, 피해량 <style="highlight">+20%</style> <style="highlight">(각각 최대 3, 최대 60%)</style>
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [NoirSuitAlly], [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: <style="highlight">[StartBattle] Gain 20 [NoirSuitAlly] (once per turn)</style>\n[WhenUse]\n- At 10+ [ChargeNoirAlly] Count, consume up to 20 [ChargeNoirAlly] Count to deal +([ChargeNoirAlly] Count consumed)% damage (max 20%)\n- Gain +<style="highlight">5</style> [ChargeNoirAlly] Count\n[WhenUse] For every <style="highlight">30</style> [NoirSuitAlly], Clash Power +1 and deal +<style="highlight">20%</style> damage <style="highlight">(max 3 and 60% respectively)</style>
   PL: <style="highlight">[StartBattle] Zyskuje: [NoirSuitAlly] 20 (1 raz na turę)</style>\n[WhenUse]\n- Jeśli [ChargeNoirAlly] na sobie ma licznik min. 10, zużywa go maks. 20,\nobrażenia +(zużyty licznik [ChargeNoirAlly])% (maks. 20%)\n- Zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">5</style>)\n[WhenUse] Za każde <style="highlight">30</style> efektu [NoirSuitAlly] siła starcia +1, obrażenia <style="highlight">+20%</style> <style="highlight">(maks. 3 i 60%)</style>
413. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여, [Vibration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration] and <style="highlight">+3</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">3</style>, [Vibration] (licznik +<style="highlight">3</style>)
415. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] 피해량 +(<style="highlight">[NoirSuitAlly] 수치</style>)% (최대 <style="highlight">100%</style>)
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [NoirSuitAlly]
   znaczenie tagów: [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat
   EN: Deal +(<style="highlight">[NoirSuitAlly] Stack</style>)% damage (max <style="highlight">100%</style>)
   PL: Obrażenia +(<style="highlight">wartość efektu [NoirSuitAlly]</style>)% (maks. <style="highlight">100%</style>)
416. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
417. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, [VibrationExplosion] <style="highlight">2회</style>. 대상의 [Vibration] 횟수 <style="highlight">2</style> 감소
   źródło: Skills_personality-04.json :: dataList[id=1041603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion] <style="highlight">2 times</style>; then, reduce target's [Vibration] Count by <style="highlight">2</style>
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc min. 3, wywołuje: [VibrationExplosion] <style="highlight">(2 razy)</style>. [Vibration] celu: licznik -<style="highlight">2</style>
418. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 원 킥 - 쿠튀르 뮐티플
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].name ; dataList[id=1041605].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Hit · moc bazowa: 4 · monety: 4 (+4)
   limit: do 50 znaków
   EN: Single Kick - Couture Multiple
   PL: One Kick - Couture Multiple
419. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수를 최대 20까지 소모하여,\n피해량 +(소모한 [ChargeNoirAlly] 횟수)% (최대 20%)\n- 자신의 [ChargeNoirAlly] 횟수 3 증가\n[WhenUse] [RealisationAlly] 최대 60 소모\n- 소모한 [RealisationAlly]가 60 이상이면, 최종 위력 +1\n- 피해량 +(소모한 [RealisationAlly]/3)% (최대 20%)
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [RealisationAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [WhenUse]\n- Consume up to 20 [ChargeNoirAlly] Count to deal +([ChargeNoirAlly] Count consumed)% damage (max 20%)\n- Gain +3 [ChargeNoirAlly] Count\n[WhenUse] Consume up to 60 [RealisationAlly] to apply the following:\n- If 60+ [RealisationAlly] was consumed, Final Power +1\n- Deal +([RealisationAlly] consumed / 3)% damage (max 20%)
   PL: [WhenUse]\n- Zużywa: [ChargeNoirAlly] (licznik maks. 20),\nobrażenia +(zużyty licznik [ChargeNoirAlly])% (maks. 20%)\n- Zyskuje: [ChargeNoirAlly] (licznik +3)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 60)\n- Jeśli zużyty [RealisationAlly] wynosi co najmniej 60: moc końcowa +1\n- Obrażenia +(zużyty [RealisationAlly]/3)% (maks. 20%)
420. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +3)
422. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, [VibrationExplosion].\n대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, wywołuje: [VibrationExplosion].\n[Vibration] celu: licznik -1
423. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 2 이상이면, [VibrationExplosion].\n대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 2+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 2, wywołuje: [VibrationExplosion].\n[Vibration] celu: licznik -1
424. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Przebicia równe 10% końcowych obrażeń tej monety
426. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WhenUse]\n- 자신의 [ChargeNoirAlly] 횟수를 최대 20까지 소모하여,\n피해량 +(소모한 [ChargeNoirAlly] 횟수)% (최대 20%)\n- 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가\n[WhenUse] [RealisationAlly] 최대 60 소모\n- 소모한 [RealisationAlly] <style="highlight">30당</style>, 최종 위력 +1 <style="highlight">(최대 2)</style>\n- 피해량 +(소모한 [RealisationAlly]/3)% (최대 20%)
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [RealisationAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: [WhenUse]\n- Consume up to 20 [ChargeNoirAlly] Count to deal +([ChargeNoirAlly] Count consumed)% damage (max 20%)\n- Gain +<style="highlight">5</style> [ChargeNoirAlly] Count\n[WhenUse] Consume up to 60 [RealisationAlly] to apply the following:\n- Final Power +1 <style="highlight">for every 30</style> [RealisationAlly] consumed <style="highlight">(max 2)</style>\n- Deal +([RealisationAlly] consumed / 3)% damage (max 20%)
   PL: [WhenUse]\n- Zużywa: [ChargeNoirAlly] (licznik maks. 20),\nobrażenia +(zużyty licznik [ChargeNoirAlly])% (maks. 20%)\n- Zyskuje: [ChargeNoirAlly] (licznik +<style="highlight">5</style>)\n[WhenUse] Zużywa: [RealisationAlly] (maks. 60)\n- Za każde <style="highlight">30</style> zużytego efektu [RealisationAlly] moc końcowa +1 <style="highlight">(maks. 2)</style>\n- Obrażenia +(zużyty [RealisationAlly]/3)% (maks. 20%)
427. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 392 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여, [Vibration] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration] and +3 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3, [Vibration] (licznik +3)<style="highlight"></style>
429. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 3 이상이면,\n[VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 3+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3,\nwywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
430. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 2 이상이면,\n[VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 2+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 2,\nwywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
431. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: <style="highlight">[OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage</style>
   PL: <style="highlight">[OnSucceedAttack] Obrażenia od Przebicia równe 10% końcowych obrażeń tej monety</style>
432. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 416 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
433. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">15%</style>만큼 관통 피해
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">15</style>% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Przebicia równe <style="highlight">15%</style> końcowych obrażeń tej monety
434. [Obrona (ulepszenia 1,3,4) — nazwa] 고객 자식! 상품에 주름이 잡히고 있지 않나!
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=1].name ; dataList[id=1041604].levelList[level=3].name ; dataList[id=1041604].levelList[level=4].name
   kontekst: grzech: Sloth · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 80 znaków
   EN: Tch. Stupid Customer. You're Wrinkling the Merchandise!
   PL: Tsk. Głupi klient. Gnieciesz towar!
435. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면, 해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면, 해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [NoirSuitAlly], [RealisationAlly], [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n[WhenUse] Gain +2 [ChargeNoirAlly]  Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Jeśli [NoirSuitAlly] na sobie wynosi co najmniej 60, w następnej turze ten efekt zmienia się w: [RealisationAlly]\n- Jeśli [RealisationAlly] na sobie wynosi mniej niż 60, w następnej turze ten efekt zmienia się w: [NoirSuitAlly]\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +2) (2 razy na turę)
436. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Obrona (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)
438. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n<style="highlight">[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [NoirSuitAlly], [RealisationAlly], [BeforeUse], [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n<style="highlight">[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End</style>\n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Jeśli [NoirSuitAlly] na sobie wynosi co najmniej 60,\nw następnej turze ten efekt zmienia się w: [RealisationAlly]\n- Jeśli [RealisationAlly] na sobie wynosi mniej niż 60,\nw następnej turze ten efekt zmienia się w: [NoirSuitAlly]\n<style="highlight">[BeforeUse] Jeśli [RealisationAlly] na sobie wynosi co najmniej 60,\nużywa ‘One Kick - Couture Multiple’ (1 raz na turę)\n- Po tym efekcie, po ataku, zużywa cały: [RealisationAlly]</style>\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +2) (2 razy na turę)
439. [Obrona (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1041604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Obrona (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] (2 times per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1 (2 razy na turę)<style="highlight"></style>
441. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle]\n- 자신의 [NoirSuitAlly]가 60 이상이면,\n해당 효과가 다음 턴에 [RealisationAlly]로 변경됨\n- 자신의 [RealisationAlly]가 60 미만이면,\n해당 효과가 다음 턴에 [NoirSuitAlly]로 변경됨\n[BeforeUse] 자신의 [RealisationAlly]가 60 이상이면,\n‘원 킥 - 쿠튀르 뮐티플’로 발동됨 (턴당 1회)\n- 이 효과가 발동했으면, 공격 종료 시 [RealisationAlly] 전부 소모\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3/5 이상이면, 코인 위력 +1/+2</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [NoirSuitAlly], [RealisationAlly], [BeforeUse], [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [DuelCounter]\n[StartBattle]\n- At 60+ [NoirSuitAlly], convert the said effect into [RealisationAlly] next turn\n- At fewer than 60 [RealisationAlly], convert the said effect into [NoirSuitAlly] next turn\n[BeforeUse] At 60+ [RealisationAlly], activate as "Single Kick - Couture Multiple" (once per turn)\n- If the above effect was triggered, consume all [RealisationAlly] at Attack End\n<style="highlight">[WhenUse] At 3+/5+ [ChargeNoirAlly] Potency, Coin Power +1/+2</style> \n[WhenUse] Gain +2 [ChargeNoirAlly] Count (2 times per turn)
   PL: [DuelCounter]\n[StartBattle]\n- Jeśli [NoirSuitAlly] na sobie wynosi co najmniej 60,\nw następnej turze ten efekt zmienia się w: [RealisationAlly]\n- Jeśli [RealisationAlly] na sobie wynosi mniej niż 60,\nw następnej turze ten efekt zmienia się w: [NoirSuitAlly]\n[BeforeUse] Jeśli [RealisationAlly] na sobie wynosi co najmniej 60,\nużywa ‘One Kick - Couture Multiple’ (1 raz na turę)\n- Po tym efekcie, po ataku, zużywa cały: [RealisationAlly]\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3/5: moc monety +1/+2</style>\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +2) (2 razy na turę)
442. [Obrona (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여 (턴당 2회)
   źródło: Skills_personality-04.json :: dataList[id=1041604].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration] (2 times per turn)
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">2</style> (2 razy na turę)
443. [Pasywka bojowa (od ulepszenia 1) — nazwa] 르누아르 개버딘 원단
   źródło: Passives.json :: dataList[id=1041602].name
   limit: do 40 znaków
   EN: Le Noir: Gabardine Fabric
   PL: Le Noir: gabardyna
444. [Pasywka bojowa (od ulepszenia 1) — opis] 전장에 등장 시, [NoirSuitAlly] 25 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirSuitAlly]\n+ [RealisationAlly])/5%만큼 보호막 얻음
   źródło: Passives.json :: dataList[id=1041602].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [NoirSuitAlly], [RealisationAlly]
   znaczenie tagów: [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: Upon entering the field, gain 25 [NoirSuitAlly]\n\nTurn Start: Gain Shield equal to (([NoirSuitAlly] + [RealisationAlly]) / 5)% of this unit's max HP
   PL: Po wejściu na pole walki zyskuje: [NoirSuitAlly] 25\n\nNa początku tury zyskuje Tarczę równą ([NoirSuitAlly]\n+ [RealisationAlly])/5% maks. HP
445. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 보호막 얻음
   źródło: Passives.json :: dataList[id=1041602].summary
   limit: do 120 znaków
   EN: Gain Shield
   PL: Zyskuje Tarczę
446. [Pasywka bojowa (od ulepszenia 1) — nazwa] 보존
   źródło: Passives.json :: dataList[id=1041604].name
   limit: do 40 znaków
   EN: Conservation
   PL: Zachowanie
447. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를\n10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음\n\n턴 종료 시 자신의 [ChargeNoirAlly] 위력이 3 미만이면, [ChargeNoirAlly] 횟수를 전부 소모하여\n(소모한 수치 x 5)만큼 다음 턴에 보호막을 얻음\n\n자신의 [ChargeNoirAlly] 위력이 3 이상이면, [ChargeNoirAlly] 횟수가 12 미만일 때\n자신의 기본 스킬로 획득하는 [ChargeNoirAlly] 횟수 획득량 +1\n\n기본 공격 스킬 사용 시,\n- 대상의 [Vibration] 위력이 6 이상이면, 코인 위력 +1\n- 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1\n- 피해량 +(자신의 [ChargeNoirAlly] 위력 x 2)% (최대 10%)\n· ‘트리플 스탬피드 스티칭’, ‘원 킥 - 쿠튀르 뮐티플’이면,\n대신 피해량 +(자신의 [ChargeNoirAlly] 위력 x 4)% (최대 20%)
   źródło: Passives.json :: dataList[id=1041604].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [Vibration]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: Gain 1 [ChargeNoirAlly] Potency for every 10 cumulative [ChargeNoirAlly] Count this unit consumes in this Encounter\n\nTurn End: At fewer than 3 [ChargeNoirAlly] Potency, consume all [ChargeNoirAlly] Count to gain ([ChargeNoirAlly] Count consumed x 5) Shield next turn\n\nAt 3+ [ChargeNoirAlly] Potency, this unit's Base Skills gain +1 more [ChargeNoirAlly] Count when this unit has fewer than 12 [ChargeNoirAlly] Count\n\nOn Base Attack Skill Use,\n- If target has 6+ [Vibration] Potency, Coin Power +1\n- At 3+ [ChargeNoirAlly] Potency, Coin Power +1\n- Deal +([ChargeNoirAlly] Potency x 2)% damage (max 10%)\n· If the said Skill is "Triple Stamped Stitching" or "Single Kick - Couture Multiple", deal +([ChargeNoirAlly] Potency x 4)% damage instead (max 20%)
   PL: Za każde łącznie 10 zużytego w walce licznika\n[ChargeNoirAlly] zyskuje: [ChargeNoirAlly] (moc 1)\n\nJeśli na koniec tury [ChargeNoirAlly] na sobie ma moc poniżej 3, zużywa cały licznik [ChargeNoirAlly]\ni w następnej turze zyskuje Tarczę (zużyta wartość x 5)\n\nJeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, a [ChargeNoirAlly] licznik poniżej 12,\nzysk licznika efektu [ChargeNoirAlly] z podstawowych umiejętności +1\n\nPrzy podstawowej umiejętności ataku:\n- Jeśli [Vibration] celu ma moc co najmniej 6: moc monety +1\n- Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1\n- Obrażenia +(moc [ChargeNoirAlly] na sobie x 2)% (maks. 10%)\n· Dla ‘Triple Stamped Stitching’ i ‘One Kick - Couture Multiple’\nzamiast tego obrażenia +(moc [ChargeNoirAlly] na sobie x 4)% (maks. 20%)
448. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 보존 횟수가 일정 수치 미만이면 획득량 증가\n기본 공격 스킬 사용 시 코인 위력과 피해량이 증가
   źródło: Passives.json :: dataList[id=1041604].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At fewer than a certain number of Preservation Count, gain more Preservation Count\nOn Base Attack Skill Use, gain Coin Power and deal more damage
   PL: Przy liczniku Zachowania poniżej progu zyskuje go więcej\nPodstawowe umiejętności ataku: większa moc monety i obrażenia
449. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 2× Envy) — nazwa] 되먹임
   źródło: Passives.json :: dataList[id=1041601].name
   limit: do 40 znaków
   EN: Feedback
   PL: Sprzężenie zwrotne
450. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 2× Envy) — opis] 적에게 [VibrationExplosion] 시, [VibrationExplosion]의 흐트러짐 피해량 +15%\n- 자신의 [ChargeNoirAlly] 횟수가 12 이상이면, 대신 [VibrationExplosion] 시 자신의 [ChargeNoirAlly] 횟수 1을 소모하여 [VibrationExplosion]의 흐트러짐 피해량 +30% (대상별로 적용)\n\n자신에게 보호막이 있을 때 적에게 피격 시,\n대상 적에게 [Vibration] 위력 2 부여 (적 별로 턴당 2회)
   źródło: Passives.json :: dataList[id=1041601].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [ChargeNoirAlly], [Vibration]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ChargeNoirAlly] = 보존 / Preservation; [Vibration] = 진동 / Tremor
   EN: When triggering [VibrationExplosion] on the enemy, increase the Stagger Threshold raise by +15%\n- At 12+ [ChargeNoirAlly] Count, consume 1 [ChargeNoirAlly] Count when triggering [VibrationExplosion] to increase the Stagger Threshold raise by +30% instead (effect applied per target)\n\nWhen hit, if this unit has Shield, inflict 2 [Vibration] Potency on the attacker (2 times per turn per enemy)
   PL: Przy [VibrationExplosion] na wrogu obrażenia przełamania od [VibrationExplosion] +15%\n- Jeśli [ChargeNoirAlly] na sobie ma licznik co najmniej 12, zamiast tego przy [VibrationExplosion] zużywa licznik 1 efektu [ChargeNoirAlly]: obrażenia przełamania od [VibrationExplosion] +30% (osobno dla każdego celu)\n\nPo przyjęciu ciosu od wroga z Tarczą na sobie\nnakłada na tego wroga: [Vibration] (moc 2) (2 razy na turę na wroga)
451. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 2× Envy) — podsumowanie] 흐트러짐 피해량 증가
   źródło: Passives.json :: dataList[id=1041601].summary
   limit: do 120 znaków
   EN: Increase Stagger Threshold raise
   PL: Większe obrażenia przełamania
452. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Sloth, posiadane 1× Pride, posiadane 2× Envy) — tekst klimatyczny] 르누아르는 강한 진동으로 상대를 흔들리게 함으로써, 상대의 가치를 붕괴시킬 수 있다고 믿는다. 이는 격렬하게 진동할수록 매 순간 변화를 겪는다고 생각하기 때문으로, 르누아르의 전투 기술들은 이러한 방향성 위에서 구성되었다.\n\n그리고 이들은 기억하지도, 경험하지도 못했겠지만, 시지프 백화점 밖에도 같은 원리로 작동하고, 발전한 전투 기술들이 존재한다.
   źródło: Passives.json :: dataList[id=1041601].flavor
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Noirs believe they can collapse their opponents' worth by subjecting them to violent tremors—the more violently the target vibrates, the more changes it must undergo from moment to moment. The combat techniques of the Noirs were built upon that conviction.\n\nAnd though the Noirs neither remember nor have ever experienced it, beyond the Grand Magasin Sisyphe exist fighting techniques founded upon the very same principle and have since been refined far beyond.
   PL: Le Noir wierzą, że wstrząsając przeciwnikiem silnym drżeniem, można doprowadzić jego wartość do upadku. Im gwałtowniej coś drży, tym więcej zmian przechodzi w każdej chwili, a na tym założeniu zbudowano techniki walki Le Noir.\n\nChoć ani tego nie pamiętają, ani nigdy tego nie doświadczyli, poza Domem Towarowym Sisyphe istnieją techniki walki działające na tej samej zasadzie, i to o wiele bardziej rozwinięte.
453. [Pasywka bojowa (od ulepszenia 3) — nazwa] 르누아르 개버딘 원단
   źródło: Passives.json :: dataList[id=1041603].name
   (powtórzenie elementu 443 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Pasywka bojowa (od ulepszenia 3) — opis] 전장에 등장 시, [NoirSuitAlly] 25 얻음\n\n턴 시작 시,\n- 자신의 최대 체력의 ([NoirSuitAlly]\n+ [RealisationAlly])/5%만큼 보호막 얻음\n- [RealisationAlly]가 있으면, ‘트리플 스탬피드 스티칭’이 ‘원 킥 - 쿠튀르 뮐티플’로 적용됨
   źródło: Passives.json :: dataList[id=1041603].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [NoirSuitAlly], [RealisationAlly]
   znaczenie tagów: [NoirSuitAlly] = 르누아르 개버딘 원단 코트 / Le Noir: Gabardine Overcoat; [RealisationAlly] = 아르뮈르 에비이예 / Armure Éveillée
   EN: Upon entering the field, gain 25 [NoirSuitAlly]\n\nTurn Start:\n- Gain Shield equal to (([NoirSuitAlly] + [RealisationAlly]) / 5)% of this unit's max HP\n- If this unit has [RealisationAlly], convert "Triple Stamped Stitching" into "Single Kick - Couture Multiple"
   PL: Po wejściu na pole walki zyskuje: [NoirSuitAlly] 25\n\nNa początku tury:\n- zyskuje Tarczę równą ([NoirSuitAlly]\n+ [RealisationAlly])/5% maks. HP\n- jeśli ma efekt [RealisationAlly], ‘Triple Stamped Stitching’ działa jako ‘One Kick - Couture Multiple’
455. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 보호막 얻음
   źródło: Passives.json :: dataList[id=1041603].summary
   (powtórzenie elementu 445 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Pasywka wsparcia (od ulepszenia 3, posiadane 6× Sloth) — nazwa] 르누아르의 미덕과 가치
   źródło: Passives.json :: dataList[id=1041621].name
   limit: do 40 znaków
   EN: Le Noir's Virtue and Worth
   PL: Cnota i wartość Le Noir
457. [Pasywka wsparcia (od ulepszenia 3, posiadane 6× Sloth) — opis] [Charge], 특수 [Charge]을 보유한 아군 중 편성 순서가 가장 빠른 아군 1명이 기본 스킬을 사용하여 [VibrationExplosion]로 입히는 흐트러짐 피해량 +12.5%
   źródło: Passives.json :: dataList[id=1041621].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [Charge], [VibrationExplosion]
   znaczenie tagów: [Charge] = 충전 / Charge; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Among allies that have [Charge] or Unique [Charge], when 1 ally with the earliest Deployment Order triggers [VibrationExplosion] using its Base Skills, increase the Stagger Threshold raise by +12.5%
   PL: Gdy sojusznik o najwcześniejszej pozycji wśród mających efekt [Charge] lub specjalny [Charge] używa podstawowej umiejętności, obrażenia przełamania od jego efektu [VibrationExplosion] +12,5%
458. [Pasywka wsparcia (od ulepszenia 3, posiadane 6× Sloth) — podsumowanie] 진동 폭발 시 흐트러짐 피해량이 증가\n피격 시 진동 위력 부여
   źródło: Passives.json :: dataList[id=1041621].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Stagger Threshold raised by Tremor Burst\nInflict Tremor Potency when hit
   PL: Wybuch Drżenia: większe obrażenia przełamania\nPo przyjęciu ciosu nakłada moc Drżenia
459. [Kwestia głosowa [get_10416_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=get_10416_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Kwestia głosowa [get_10416_1] (Identity Acquisition)] 지면에 닿는 발의 개수는 곧 신발관에서 내려오는 은총의 상징.\n원레그인 내가, 아라모드(à la mode) 따위에 휘둘리는 고결하지 못한 고객을 응대할 이유가 있나?
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=get_10416_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The number of legs that touch the ground is a symbol of divine providence in the Footwear Hall.\nSo why should I, a One-leg, stoop to serve ignoble clientele who chase after every à la mode fad that passes by?
   PL: Liczba nóg dotykających ziemi to znak łaski, która spływa z Działu obuwia.\nCzemu ja, Jednonóg, mam obsługiwać nieszlachetnych klientów, którzy dają się nosić byle à la mode?
461. [Kwestia głosowa [lobby_morning_10416_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_morning_10416_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Kwestia głosowa [lobby_morning_10416_1] (Morning Greeting)] …한 시즌 사이 또 매장이 더러워졌군. 쯧. 다리 많은 것들은 진작 발도 들이지 못하게 막아야 했나.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_morning_10416_1].dlg
   limit: do 200 znaków
   EN: ... A single season was all it took for the store to get filthy again. Tch... maybe I should've kept anything with too many legs from coming in at all.
   PL: …Jeden sezon i sklep znowu zapaskudzony. Tsk. Trzeba było od razu nie wpuszczać tych z nadmiarem nóg.
463. [Kwestia głosowa [lobby_noon_10416_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_noon_10416_1].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Kwestia głosowa [lobby_noon_10416_1] (Afternoon Greeting)] 햇빛 아래, 황금송진으로 광을 낸 워크 부츠라… 고객놈들에게 팔기 아까운 예술품이 의도치 않게 만들어졌군. 이건… 고귀한 내가 신어야겠어.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_noon_10416_1].dlg
   limit: do 290 znaków
   EN: Work boots, burnished with the Golden Resin under the sunlight... Looks like I've inadvertently created a work of art far too precious to be sold to customers. This pair of boots... belongs on an exalted Noir like myself.
   PL: Buty robocze wypolerowane Złotą Żywicą w promieniach słońca… Niechcący wyszło dzieło sztuki, którego szkoda dla klienckiej hołoty. Te… będę nosić ja, szlachetna.
465. [Kwestia głosowa [lobby_night_10416_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_night_10416_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Kwestia głosowa [lobby_night_10416_1] (Evening Greeting)] 솔드 아웃. 이번에 올라온 고객들은 안목이 있군. 다. 넷. 놈. 매장 문을 닫을 시간이다.\n햇빛에 바래진 신발은 없는지, 지면에 남은 역겨운 자취가 없는지 다 확인 한 뒤에 들어가도록. 비천한 포레그인 네놈들의 유일한 쓸모니까.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=lobby_night_10416_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sold out. This season's clientele was not entirely blind to beauty. Hey, F.L.L., we're closing.\nCheck every shoe for the slightest sun fade <i>and</i> clean every disgusting track off the floor before you go. That's the only thing four-legged lowlives like you are good for.
   PL: Wyprzedane. Ci, co weszli w tym sezonie, mają oko. Ej, C.T. Zamykamy sklep.\nSprawdzić, czy żaden but nie wyblakł od słońca i czy na posadzce nie został jakiś obrzydliwy ślad, i dopiero wtedy wchodzić. Tylko do tego się nadajecie, nędzne Czworonogi.
467. [Kwestia głosowa [smalltalk_10416_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Kwestia głosowa [smalltalk_10416_1] (Chatter #1)] 나를 저열한 투레그와 똑같이 취급하지 마라. 정성껏 신발을 만들고, 판매하고, 지면을 밟아온 나는 두 다리에서 한 다리로 가는 경계에 걸쳤다.\n…그러니 원 포인트 원. 원레그에 한없이 가깝고, 투레그보다 아득히 고귀하지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Don't you dare lump me in with those wretched Two-legs. I've devoted myself to crafting shoes, selling them, and treading the ground—that places me right on the boundary between two legs and one.\nSo... It's 1.1. Infinitely close to One-leg, and far more exalted than any Two-legs.
   PL: Nie stawiaj mnie na równi z podłymi Dwunogami. Starannie robiłam buty, sprzedawałam je i deptałam ziemię, więc stoję na granicy między dwiema nogami a jedną.\n…Czyli jeden przecinek jeden. Nieskończenie blisko Jednonoga, nieporównanie szlachetniej niż Dwunóg.
469. [Kwestia głosowa [smalltalk_10416_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_2].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Kwestia głosowa [smalltalk_10416_2] (Chatter #2)] 브랜드 매니저가 말하길… 르루주가 거짓된 신을 모시기 시작했다는군. 고귀하지도 못한 자들이 명품관에 자리잡았다던가… 데카당스한 패션쇼가 시작되겠군. 흑과 적의 우열을 확실히 가릴 수 있겠어.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_2].dlg
   limit: do 360 znaków
   EN: The Brand Manager tells me... that the Rouges have begun worshipping a false god. It seems those unexalted creatures have installed themselves in the Luxury Hall as well... This will make for one décadent fashion show. Good. We can finally settle whether black or red belongs on top.
   PL: Menedżerka marki mówi… że Le Rouge zaczęli czcić fałszywego boga. Podobno nieszlachetna hołota rozsiadła się w Dziale luksusowym… Szykuje się dekadencki pokaz mody. Rozstrzygniemy wreszcie, czy górą czerń, czy czerwień.
471. [Kwestia głosowa [smalltalk_10416_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_3].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Kwestia głosowa [smalltalk_10416_3] (Chatter #3)] 두 그루 시즌 전부터 알음알음 이 층에 소문이 돌기 시작하더군. 르카키들이 모여 사는 어느 매장에 전설의 검이 숨겨져 있다던가… 흥, 그래봤자 내 검에 비하면 고귀하지도 않을 테지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_3].dlg
   limit: do 270 znaków
   EN: Rumors started making the rounds on this floor two arboreal seasons ago, about a legendary sword hidden in some store Le Kaki are squatting in. Hmph... doubt there's anything exalted about it next to my blade.
   PL: Od dwóch sezonów po tym piętrze chodzi pogłoska. Że w jakimś sklepie, gdzie gnieżdżą się ludzie z Le Kaki, ukryto legendarny miecz… Hm. I tak nie będzie tak szlachetny jak mój.
473. [Kwestia głosowa [smalltalk_10416_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_4].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Kwestia głosowa [smalltalk_10416_4] (Post-Uptie Chat 1)] 르누아르의 미학은 절제에서 시작된다. 그저 자신을 보여주지 못해 안달난 르루주놈들은 결코 이해하지 못한 패션이지.\n그놈들의 패션엔 하이라이트가 너무 많아. 어디 눈을 둬야할지 모르니, 자꾸만 밟. 분.을 참을 수가 없고.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_4].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The aesthetics of Le Noir are rooted in temperance. The Rouges are so busy trying to flaunt themselves that they can't even begin to understand our fashion philosophy.\nThose plebeians always put far too many highlights into a single look—that lack of focal point only makes me want to S.A.P them.
   PL: Estetyka Le Noir zaczyna się od umiaru. Mody, której ci z Le Rouge, wiecznie spragnieni, żeby się pokazać, nigdy nie pojmą.\nW ich modzie jest za dużo akcentów. Nie wiadomo, gdzie oko zawiesić, więc nie mogę powstrzymać chęci, żeby Z.P.
475. [Kwestia głosowa [smalltalk_10416_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_5].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Kwestia głosowa [smalltalk_10416_5] (Post-Uptie Chat 2)] 신발은 땅을 딛기 위해 만들어진 예술… 바닥에 닿는 면이 적을 수록, 작품은 더 고상해지고, 패션의 가치 또한 드높아진다.\n그 상식을 거부하고, 서스럼 없이 지면을 밟아대는 르루주의 디자이너놈들은… 모. 퇴. 해도 모자람이 없을 테지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=smalltalk_10416_5].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shoes are works of art made to tread the ground. The less of the sole that touches the ground, the more sublime the work becomes, and the higher its value as fashion.\nRouge designers who reject that common sense and stamp all over the ground without a second thought... deserve nothing less than to be shoved to the E.W.
   PL: But to dzieło sztuki stworzone do stąpania po ziemi… Im mniej podeszwy dotyka podłoża, tym dzieło szlachetniejsze, a moda cenniejsza.\nProjektanci Le Rouge, którzy odrzucają tę oczywistość i bez skrupułów depczą ziemię… zasługują najmniej na W.Z.D.
477. [Kwestia głosowa [neglect_10416_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=neglect_10416_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Kwestia głosowa [neglect_10416_1] (Idle)] …이번 고객은 두 다리로 걸어다니나. 하, 포레그들의 불쾌하기 짝이 없는 걸음걸이에 비하면… 한결 낫다만.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=neglect_10416_1].dlg
   limit: do 220 znaków
   EN: ... This customer walks on two legs. Hah! Still nowhere near noble, but compared to the disgusting way the Four-legs scuttle around... I suppose it's almost tolerable.
   PL: …Ten klient chodzi na dwóch nogach. Ha, w porównaniu z odrażającym chodem Czworonogów… jakoś ujdzie.
479. [Kwestia głosowa [gacksung_10416_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=gacksung_10416_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Kwestia głosowa [gacksung_10416_1] (Uptying)] 오직 한 다리로 몸을 지탱해본 적 있나? 이 고귀한 걸음을 이해치 못했다면, 추락은 당연한 운명이지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=gacksung_10416_1].dlg
   limit: do 190 znaków
   EN: Ever tried holding your entire body up on a single leg? If you can't comprehend the nobility behind this gait, then you're bound to trip and fall.
   PL: Utrzymałeś kiedyś całe ciało na jednej nodze? Kto nie pojmuje tego szlachetnego kroku, tego upadek czeka jak w banku.
481. [Kwestia głosowa [formation_10416_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=formation_10416_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Kwestia głosowa [formation_10416_1] (Deployment)] 르루주놈들의 이. 계. 를 무너뜨릴 시간이군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=formation_10416_1].dlg
   limit: do 120 znaków
   EN: Time to put an end to the Rouges' U.S.
   PL: Czas zburzyć N.P. tych z Le Rouge.
483. [Kwestia głosowa [battleentry_10416_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battleentry_10416_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Kwestia głosowa [battleentry_10416_1] (Stage Entry)] 순리대로, 고결하게.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battleentry_10416_1].dlg
   limit: do 120 znaków
   EN: As befits the natural order. As befits the elevated.
   PL: Wedle porządku. Szlachetnie.
485. [Kwestia głosowa [battle_select_10416_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_select_10416_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Kwestia głosowa [battle_select_10416_1] (Viewed in Battle)] 너희처럼 다. 많. 고객은 상대하지 않는다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_select_10416_1].dlg
   limit: do 120 znaków
   EN: Hm... Too many. I don't deal with customers who stand on S.M.L.
   PL: Nie obsługuję klientów, którzy jak wy mają Z.W.N.
487. [Kwestia głosowa [battle_endcommand_10416_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_endcommand_10416_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Kwestia głosowa [battle_endcommand_10416_1] (Commencing Attack)] 특별히 접대해주지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_endcommand_10416_1].dlg
   limit: do 120 znaków
   EN: I'll make an exception and receive you.
   PL: Obsłużę was wyjątkowo.
489. [Kwestia głosowa [battle_enemy_break_10416_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_enemy_break_10416_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Kwestia głosowa [battle_enemy_break_10416_1] (Enemy Stagger)] 주제를 모르는군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_enemy_break_10416_1].dlg
   limit: do 120 znaków
   EN: Insole-ent fools.
   PL: Za wysokie progi na wasze nogi.
491. [Kwestia głosowa [battle_break_10416_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_break_10416_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Kwestia głosowa [battle_break_10416_1] (Staggered)] 큭!
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_break_10416_1].dlg
   limit: do 120 znaków
   EN: Khh...!
   PL: Khh!
493. [Kwestia głosowa [battle_kill_10416_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_kill_10416_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Kwestia głosowa [battle_kill_10416_1] (Enemy Killed)] 어울리는 결말이다.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_kill_10416_1].dlg
   limit: do 120 znaków
   EN: A <i>fitting</i> end.
   PL: Koniec w sam raz na miarę.
495. [Kwestia głosowa [battle_dead_10416_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_dead_10416_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Kwestia głosowa [battle_dead_10416_1] (Death)] 이건… 완벽하지 않군…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_dead_10416_1].dlg
   limit: do 120 znaków
   EN: How... imperfect...
   PL: To… nie jest doskonałe…
497. [Kwestia głosowa [choice_success_p_10416_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=choice_success_p_10416_2].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Kwestia głosowa [choice_success_p_10416_2] (Check Passed)] 시. 장. 상황에 맞춰 코디하는 건 기본이지.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=choice_success_p_10416_2].dlg
   limit: do 130 znaków
   EN: Remember T.A.P. The "when and where" are the first things to consider when choosing what to wear.
   PL: Strój dobrany do C.M. Podstawa.
499. [Kwestia głosowa [choice_fail_n_10416_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=choice_fail_n_10416_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Kwestia głosowa [choice_fail_n_10416_1] (Check Failed)] 천. 것. 사이에 있던 탓에 감이 떨어졌군…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=choice_fail_n_10416_1].dlg
   limit: do 120 znaków
   EN: Spending too long around things of B.E. dulled my eye...
   PL: Za długo siedziałam wśród N.S. i straciłam wyczucie…
501. [Kwestia głosowa [battle_clear_10416_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_clear_10416_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Kwestia głosowa [battle_clear_10416_1] (Victory Cry)] 질기고 탐욕스러운 이 가죽… 르루주 놈들도 쓸모가 있군. 신발 깔창으로는 이만한 재료가 없으니.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_clear_10416_1].dlg
   limit: do 150 znaków
   EN: Such tough and avaricious hide... Guess these Rouges do have some use. Their flayed skin is perfect for insoles.
   PL: Twarda, chciwa skóra… Nawet z tych z Le Rouge jest jakiś pożytek. Na wkładki do butów lepszego materiału nie ma.
503. [Kwestia głosowa [battle_clear_ex_10416_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_clear_ex_10416_1].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Kwestia głosowa [battle_clear_ex_10416_1] (Extra Conditions Fulfilled)] 신발관에 남아있는 모든 황금송진이 내 손에 들어왔나. 훗. 바라마지 않던 아틀리에를 꾸밀 수 있겠군.
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_clear_ex_10416_1].dlg
   limit: do 200 znaków
   EN: Finally, every last Golden Resin left in the Footwear Hall is now mine. Heh... This should be enough to furnish the atelier the way I've always wanted.
   PL: Cała Złota Żywica z Działu obuwia trafiła w moje ręce? Hm. Urządzę wreszcie wymarzone atelier.
505. [Kwestia głosowa [battle_defeat_10416_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_defeat_10416_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Kwestia głosowa [battle_defeat_10416_1] (Defeat Wail)] 불쾌하기… 짝이 없군… 고결해야할 신발관이… 역겨운 르루주 따위의 발 밑에…
   źródło: PersonalityVoiceDlg/Voice_Ryoshu_Contem_10416.json :: dataList[id=battle_defeat_10416_1].dlg
   limit: do 150 znaków
   EN: What... a disgrace... To see the exalted Footwear Hall... trampled under the disgusting feet... of the Rouges...
   PL: Co za… odrażające… Szlachetny Dział obuwia… pod nogami… obrzydliwych ludzi z Le Rouge…

## [?] Early Elephants Sinnerling — Ryōshū — 코끼리반 수감생
- ID Tożsamości: `400028` (plik: `Personalities-x1p1c1.json`)

507. [Karta Tożsamości — tytuł] 코끼리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400028].title
   limit: do 40 znaków
   EN: Early Elephants Sinnerling
   PL: Grzeszniczek z grupy Słoników
508. [Karta Tożsamości — nazwa] 료슈
   źródło: Personalities-x1p1c1.json :: dataList[id=400028].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Karta Tożsamości — nazwa z tytułem] 료슈
   źródło: Personalities-x1p1c1.json :: dataList[id=400028].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Karta Tożsamości — opis] 료슈의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400028].desc
   limit: do 120 znaków
   EN: Ryōshū's ??? Identity
   PL: Tożsamość nr ???: Ryōshū

## Kwestie testów Anomalii — Ryōshū: AbDlg_Ryoshu
- plik gry: `AbDlg_Ryoshu.json`

511. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 너무 쉬워서 하기가 싫군.
   źródło: AbDlg_Ryoshu.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: So easy, I don’t even wanna bother.
   PL: Za łatwe. Nie chce mi się.
512. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 다른 놈도 많은데, 굳이 나여야만 하나?
   źródło: AbDlg_Ryoshu.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: Does it really have to be me when the others are right there?
   PL: Tylu innych typów, a musisz akurat mnie?
513. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 할 만하네.
   źródło: AbDlg_Ryoshu.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: Seems manageable.
   PL: Da się zrobić.
514. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 추천은 안 하지만, 나야 시켜주면 좋지.
   źródło: AbDlg_Ryoshu.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: Nothing I’d recommend, but I won’t say no to it.
   PL: Nie polecam, ale jak dasz, to biorę.
515. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 역경을 이겨내는 것이 아름다운 법이지.
   źródło: AbDlg_Ryoshu.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Overcoming the impossible is where true beauty lies.
   PL: Piękno tkwi w przezwyciężaniu przeciwności.
516. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 아름다운 작품을 하나 만들었지.
   źródło: AbDlg_Ryoshu.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: Got a fine piece of work out of it.
   PL: Powstało piękne dzieło.
517. [Test Anomalii — 료슈 (Ryōshū) — kwestia] 흠, 해보긴 했는데 잘 안됐군.
   źródło: AbDlg_Ryoshu.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Hm, I tried, but it didn't work out.
   PL: Hm. Próbowałam, nie wyszło.
