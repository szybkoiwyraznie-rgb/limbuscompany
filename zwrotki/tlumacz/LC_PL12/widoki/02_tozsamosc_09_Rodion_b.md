# Grzesznik #09: Rodion — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Rodion** (로쟈) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Lobotomy E.G.O:: The Sword Sharpened with Tears — Rodion — 로보토미 E.G.O:: 눈물로 벼려낸 검
- ID Tożsamości: `10913` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9106 · HP bazowe: 90 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Charge, Sinking

1. [Karta Tożsamości — tytuł] 로보토미 E.G.O::\n눈물로 벼려낸 검
   źródło: Personalities.json :: dataList[id=10913].title
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lobotomy E.G.O::\nThe Sword Sharpened\nwith Tears
   PL: Lobotomy E.G.O::\nMiecz Hartowany Łzami
2. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities.json :: dataList[id=10913].name
   limit: do 40 znaków
   EN: Rodion
   PL: Rodion
3. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities.json :: dataList[id=10913].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 로쟈의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10913].desc
   limit: do 120 znaków
   EN: Rodion's 13th Identity
   PL: Trzynasta Tożsamość Rodion
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 기사의 보호
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=1].name ; dataList[id=1091301].levelList[level=2].name ; dataList[id=1091301].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: The Knight's Sanctuary
   PL: Azyl rycerza
6. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackTearsAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: [OnSucceedAttack] Gain 2 [BlackTearsAlly]
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 2
8. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">대상의 [Sinking]이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: <style="highlight">If target has 6+ [Sinking], Coin Power +1</style>
   PL: <style="highlight">Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1</style>
9. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1<style="highlight"></style>
10. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BlackTearsAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: [OnSucceedAttack] Gain 2 [BlackTearsAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 2<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 대상의 [Sinking]이 6 이상이면, 코인 위력 +1\n<style="highlight">[ProtectiveSword]이 3 이상이면, 합 위력 +1</style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [ProtectiveSword]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [ProtectiveSword] = 지키는 검 / Protecting Sword
   EN: If target has 6+ [Sinking], Coin Power +1\n<style="highlight">At 3+ [ProtectiveSword], Clash Power +1</style>
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1\n<style="highlight">Jeśli [ProtectiveSword] wynosi co najmniej 3: siła starcia +1</style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Sinking]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Sinking] 1</style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음<style="highlight">\n- [ProtectiveSword] 2당 [BlackTearsAlly] 1 추가로 얻음 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091301].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [ProtectiveSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [ProtectiveSword] = 지키는 검 / Protecting Sword
   EN: [OnSucceedAttack] Gain 2 [BlackTearsAlly]<style="highlight">\n- Gain 1 additional [BlackTearsAlly] for every 2 [ProtectiveSword] (max 2)</style>
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 2<style="highlight">\n- Za każde 2 pkt efektu [ProtectiveSword]: [BlackTearsAlly] dodatkowo 1 (maks. 2)</style>
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 정의의 힘으로
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=1].name ; dataList[id=1091302].levelList[level=2].name ; dataList[id=1091302].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: With the Power of Justice
   PL: Mocą sprawiedliwości
15. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +15%
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: [WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +15% damage
   PL: [WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +15%
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BlackTearsAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: [OnSucceedAttack] Gain 3 [BlackTearsAlly]
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 3
19. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 [Sinking]이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +15%
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: <style="highlight">If target has 6+ [Sinking], Coin Power +1</style>\n[WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +15% damage
   PL: <style="highlight">Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +15%
20. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2<style="highlight"></style>
21. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">2</style>)
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음\n<style="highlight">- [ProtectiveSword] 2당 [BlackTearsAlly] 1 추가로 얻음 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [ProtectiveSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [ProtectiveSword] = 지키는 검 / Protecting Sword
   EN: [OnSucceedAttack] Gain 3 [BlackTearsAlly]\n<style="highlight">- Gain 1 additional [BlackTearsAlly] for every 2 [ProtectiveSword] (max 2)</style>
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 3\n<style="highlight">- Za każde 2 pkt efektu [ProtectiveSword]: [BlackTearsAlly] dodatkowo 1 (maks. 2)</style>
23. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 [Sinking]이 6 이상이면, 코인 위력 +1\n<style="highlight">[ProtectiveSword] 2당 합 위력 +1 (최대 2)</style>\n[WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +15%
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [ProtectiveSword], [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [ProtectiveSword] = 지키는 검 / Protecting Sword; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: If target has 6+ [Sinking], Coin Power +1\n<style="highlight">Clash Power +1 for every 2 [ProtectiveSword] (max 2)</style>\n[WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +15% damage
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1\n<style="highlight">Za każde 2 pkt efektu [ProtectiveSword]: siła starcia +1 (maks. 2)</style>\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +15%
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">3</style>
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)<style="highlight"></style>
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음\n- [ProtectiveSword] <style="highlight">수치만큼</style> [BlackTearsAlly] 추가로 얻음 (최대 <style="highlight">5</style>)
   źródło: Skills_personality-09.json :: dataList[id=1091302].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [ProtectiveSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [ProtectiveSword] = 지키는 검 / Protecting Sword
   EN: [OnSucceedAttack] Gain 3 [BlackTearsAlly]\n- Gain additional [BlackTearsAlly] <style="highlight">equal to [ProtectiveSword]</style> (max <style="highlight">5</style>)
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 3\n- Zyskuje dodatkowo: [BlackTearsAlly] <style="highlight">w ilości wartości</style> efektu [ProtectiveSword] (maks. <style="highlight">5</style>)
27. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 아르카나 피어스
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=3].name ; dataList[id=1091303].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Arcana Pierce
   PL: Arcana Pierce
28. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 [Sinking]이 6 이상이면, 코인 위력 +1\n[ProtectiveSword] 2당 합 위력 +1 (최대 2)\n[WhenUse] [BlackTearsAlly]이 10 이상이면, [BlackTearsAlly]을 최대 20까지 소모\n- 피해량이 (소모한 수치 x 1.5)%만큼 증가\n[EndSkill] 대상이 사망하였다면, 이 스킬로 소모한 [BlackTearsAlly]의 절반만큼 [BlackTearsAlly] 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [ProtectiveSword], [WhenUse], [BlackTearsAlly], [EndSkill]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [ProtectiveSword] = 지키는 검 / Protecting Sword; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If target has 6+ [Sinking], Coin Power +1\nClash Power +1 for every 2 [ProtectiveSword] (max 2)\n[WhenUse] At 10+ [BlackTearsAlly], consume up to 20 [BlackTearsAlly]\n- Deal +(Stack consumed x 1.5)% damage\n[EndSkill] If target is defeated, regain half of [BlackTearsAlly] consumed by this Skill
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1\nZa każde 2 pkt efektu [ProtectiveSword]: siła starcia +1 (maks. 2)\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 10, zużywa: [BlackTearsAlly] (maks. 20)\n- Obrażenia rosną o (zużyta wartość x 1,5)%\n[EndSkill] Jeśli cel ginie, zyskuje: [BlackTearsAlly] w ilości połowy wartości efektu [BlackTearsAlly] zużytego tą umiejętnością
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [ProtectiveSword] 수치만큼 [Sinking] 부여 (최대 3)
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ProtectiveSword], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ProtectiveSword] = 지키는 검 / Protecting Sword; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict [Sinking] equal to [ProtectiveSword] (max 3)
   PL: [OnSucceedAttack] Nakłada: [Sinking] w ilości wartości efektu [ProtectiveSword] (maks. 3)
31. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 대상의 [Sinking]이 6 이상이면, 코인 위력 +1\n[ProtectiveSword] <style="highlight">1</style>당 합 위력 +1 (최대 <style="highlight">5</style>)\n[WhenUse] [BlackTearsAlly]이 10 이상이면, [BlackTearsAlly]을 최대 20까지 소모\n- 피해량이 (소모한 수치 x 1.5)%만큼 증가\n<style="highlight">- 소모한 수치 5당 기본 위력 +1</style>\n[EndSkill] 대상이 사망하였다면, 이 스킬로 소모한 [BlackTearsAlly]의 절반만큼 [BlackTearsAlly] 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [ProtectiveSword], [WhenUse], [BlackTearsAlly], [EndSkill]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [ProtectiveSword] = 지키는 검 / Protecting Sword; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If target has 6+ [Sinking], Coin Power +1\nClash Power +1 for <style="highlight">every</style> [ProtectiveSword] (max <style="highlight">5</style>)\n[WhenUse] At 10+ [BlackTearsAlly], consume up to 20 [BlackTearsAlly]\n- Deal +(Stack consumed x 1.5)% damage\n<style="highlight">- Base Power +1 for every 5 Stack consumed</style>\n[EndSkill] If target is defeated, regain half of [BlackTearsAlly] consumed by this Skill
   PL: Jeśli [Sinking] celu wynosi co najmniej 6: moc monety +1\nZa każde <style="highlight">1</style> pkt efektu [ProtectiveSword]: siła starcia +1 (maks. <style="highlight">5</style>)\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 10, zużywa: [BlackTearsAlly] (maks. 20)\n- Obrażenia rosną o (zużyta wartość x 1,5)%\n<style="highlight">- Za każde 5 zużytych pkt moc bazowa +1</style>\n[EndSkill] Jeśli cel ginie, zyskuje: [BlackTearsAlly] w ilości połowy wartości efektu [BlackTearsAlly] zużytego tą umiejętnością
32. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +<style="highlight">3</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">3</style>)
33. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] <style="highlight">[SwordCutwithTear]를 보유하였거나 이 코인에서 소모하였다면, 피해량 +20%</style>
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SwordCutwithTear]
   znaczenie tagów: [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: <style="highlight">If this unit has [SwordCutwithTear], or consumed it with this Coin, deal +20% damage</style>
   PL: <style="highlight">Jeśli efekt [SwordCutwithTear] jest obecny lub zużyty przy tej monecie: obrażenia +20%</style>
34. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [ProtectiveSword] 수치만큼 [Sinking] 부여 (최대 <style="highlight">5</style>)
   źródło: Skills_personality-09.json :: dataList[id=1091303].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ProtectiveSword], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ProtectiveSword] = 지키는 검 / Protecting Sword; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict [Sinking] equal to [ProtectiveSword] (max <style="highlight">5</style>)
   PL: [OnSucceedAttack] Nakłada: [Sinking] w ilości wartości efektu [ProtectiveSword] (maks. <style="highlight">5</style>)
35. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 빛바랜 믿음
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=1].name ; dataList[id=1091305].levelList[level=2].name ; dataList[id=1091305].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 10 · monety: 2 (−4)
   limit: do 40 znaków
   EN: Faded Faith
   PL: Wyblakła wiara
36. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [WhenUse] 정신력 7 감소
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: [WhenUse] Lose 7 SP
   PL: [WhenUse] Traci 7 pkt Poczytalności
37. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Umiejętność 4 (×0) (ulepszenie 2) — opis] <style="highlight">대상의 [Sinking] 3당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 정신력 7 감소
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Final Power +1 for every 3 [Sinking] on target (max 2)</style>\n[WhenUse] Lose 7 SP
   PL: <style="highlight">Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Traci 7 pkt Poczytalności
40. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Umiejętność 4 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 대상의 [Sinking] 3당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 정신력 7 감소
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: Final Power +1 for every 3 [Sinking] on target (max <style="highlight">3</style>)\n[WhenUse] Lose 7 SP
   PL: Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. <style="highlight">3</style>)\n[WhenUse] Traci 7 pkt Poczytalności
43. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">2</style>
44. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 2 얻음<style="highlight">\n- 전투 시작 시 보유한 [PenetratingSword] 2당 [BlackTearsAlly] 1 추가로 얻음 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091305].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [PenetratingSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword
   EN: [OnSucceedAttack] Gain 2 [BlackTearsAlly]\n<style="highlight">- Gain 1 additional [BlackTearsAlly] for every 2 [PenetratingSword] this unit had at Combat Start (max 2)</style>
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 2<style="highlight">\n- Za każde 2 pkt efektu [PenetratingSword] posiadane na początku walki: [BlackTearsAlly] dodatkowo 1 (maks. 2)</style>
46. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — nazwa] 눈물로 벼려낸 검으로
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=1].name ; dataList[id=1091306].levelList[level=2].name ; dataList[id=1091306].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 16 · monety: 3 (−4)
   limit: do 50 znaków
   EN: With the Tear-sharpened Sword
   PL: Mieczem hartowanym łzami
47. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [WhenUse] 정신력 10 감소\n[WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: [WhenUse] Lose 10 SP\n[WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +20% damage
   PL: [WhenUse] Traci 10 pkt Poczytalności\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +20%
48. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność 5 (×0) (ulepszenie 2) — opis] <style="highlight">대상의 [Sinking] 3당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 정신력 10 감소\n[WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: <style="highlight">Final Power +1 for every 3 [Sinking] on target (max 2)</style>\n[WhenUse] Lose 10 SP\n[WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +20% damage
   PL: <style="highlight">Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Traci 10 pkt Poczytalności\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +20%
52. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">2</style>)
54. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음\n<style="highlight">- 전투 시작 시 보유한 [PenetratingSword] 2당 [BlackTearsAlly] 1 추가로 얻음 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [PenetratingSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword
   EN: [OnSucceedAttack] Gain 3 [BlackTearsAlly]\n<style="highlight">- Gain 1 additional [BlackTearsAlly] for every 2 [PenetratingSword] this unit had at Combat Start (max 2)</style>
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 3\n<style="highlight">- Za każde 2 pkt efektu [PenetratingSword] posiadane na początku walki: [BlackTearsAlly] dodatkowo 1 (maks. 2)</style>
55. [Umiejętność 5 (×0) (ulepszenie 4) — opis] 대상의 [Sinking] 3당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 정신력 10 감소\n[WhenUse] [BlackTearsAlly]이 15 이상이면, [BlackTearsAlly] 5 소모하여 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=4].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse], [BlackTearsAlly]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: Final Power +1 for every 3 [Sinking] on target (max <style="highlight">3</style>)\n[WhenUse] Lose 10 SP\n[WhenUse] At 15+ [BlackTearsAlly], consume 5 [BlackTearsAlly] to deal +20% damage
   PL: Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. <style="highlight">3</style>)\n[WhenUse] Traci 10 pkt Poczytalności\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 15, zużywa: [BlackTearsAlly] 5, by zyskać obrażenia +20%
56. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] <style="highlight">[Sinking] 2 부여,</style> [Sinking] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2 [Sinking]</style> and +2 [Sinking] Count
   PL: [OnSucceedAttack] <style="highlight">Nakłada: [Sinking] 2,</style> [Sinking] (licznik +2)
58. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [BlackTearsAlly] 3 얻음\n- 전투 시작 시 보유한 [PenetratingSword] <style="highlight">수치만큼</style> [BlackTearsAlly] 추가로 얻음 (최대 <style="highlight">5</style>)
   źródło: Skills_personality-09.json :: dataList[id=1091306].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [BlackTearsAlly], [PenetratingSword]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword
   EN: [OnSucceedAttack] Gain 3 [BlackTearsAlly]\n- Gain additional [BlackTearsAlly] <style="highlight">equal to [PenetratingSword]</style> this unit had at Combat Start (max <style="highlight">5</style>)
   PL: [OnSucceedAttack] Zyskuje: [BlackTearsAlly] 3\n- Zyskuje dodatkowo: [BlackTearsAlly] <style="highlight">w ilości wartości</style> efektu [PenetratingSword] posiadanego na początku walki (maks. <style="highlight">5</style>)
59. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 아르카나 티어 앤 피어스
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=3].name ; dataList[id=1091307].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 20 · monety: 3 (−5)
   limit: do 40 znaków
   EN: Arcana: Tear and Pierce
   PL: Arcana: Tear and Pierce
60. [Umiejętność 6 (×0) (ulepszenie 3) — opis] 대상의 [Sinking] 3당, 최종 위력 +1 (최대 2)\n[WhenUse] 정신력 15 감소\n[WhenUse] [BlackTearsAlly]이 10 이상이면, [BlackTearsAlly]을 최대 20까지 소모\n- 피해량이 (소모한 수치 x 3)%만큼 증가\n[EndSkill] 대상이 사망하였다면, 이 스킬로 소모한 [BlackTearsAlly]의 절반만큼 [BlackTearsAlly] 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=3].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WhenUse], [BlackTearsAlly], [EndSkill]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Final Power +1 for every 3 [Sinking] on target (max 2)\n[WhenUse] Lose 15 SP\n[WhenUse] At 10+ [BlackTearsAlly], consume up to 20 [BlackTearsAlly]\n- Deal +(Stack consumed x 3)% damage\n[EndSkill] If target is defeated, regain half of [BlackTearsAlly] consumed by this Skill
   PL: Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Traci 15 pkt Poczytalności\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 10, zużywa: [BlackTearsAlly] (maks. 20)\n- Obrażenia rosną o (zużyta wartość x 3)%\n[EndSkill] Jeśli cel ginie, zyskuje: [BlackTearsAlly] w ilości połowy wartości efektu [BlackTearsAlly] zużytego tą umiejętnością
61. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
62. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여 (스킬당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking] (once per Skill)
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3 (1 raz na umiejętność)
63. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 이 코인에서 [SwordCutwithTear]를 소모하였다면, 코인 1회 재사용 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SwordCutwithTear]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [OnSucceedAttack] If this Coin consumed [SwordCutwithTear], Reuse Coin once (once per turn)
   PL: [OnSucceedAttack] Jeśli przy tej monecie zużyto efekt [SwordCutwithTear]: ponowne użycie monety 1 raz (1 raz na turę)
64. [Umiejętność 6 (×0) (ulepszenie 4) — opis] 대상의 [Sinking] 3당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 정신력 15 감소\n[WhenUse] [BlackTearsAlly]이 10 이상이면, [BlackTearsAlly]을 최대 20까지 소모\n- 피해량이 (소모한 수치 x 3)%만큼 증가\n<style="highlight">- 소모한 수치 5당 기본 위력 +1</style>\n[EndSkill] 대상이 사망하였다면, 이 스킬로 소모한 [BlackTearsAlly]의 절반만큼 [BlackTearsAlly] 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Sinking], [WhenUse], [BlackTearsAlly], [EndSkill]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Final Power +1 for every 3 [Sinking] on target (max <style="highlight">4</style>)\n[WhenUse] Lose 15 SP\n[WhenUse] At 10+ [BlackTearsAlly], consume up to 20 [BlackTearsAlly]\n- Deal +(Stack consumed x 3)% damage\n<style="highlight">- Base Power +1 for every 5 Stack consumed</style>\n[EndSkill] If target is defeated, regain half of [BlackTearsAlly] consumed by this Skill
   PL: Za każde 3 pkt efektu [Sinking] celu: moc końcowa +1 (maks. <style="highlight">4</style>)\n[WhenUse] Traci 15 pkt Poczytalności\n[WhenUse] Jeśli [BlackTearsAlly] wynosi co najmniej 10, zużywa: [BlackTearsAlly] (maks. 20)\n- Obrażenia rosną o (zużyta wartość x 3)%\n<style="highlight">- Za każde 5 zużytych pkt moc bazowa +1</style>\n[EndSkill] Jeśli cel ginie, zyskuje: [BlackTearsAlly] w ilości połowy wartości efektu [BlackTearsAlly] zużytego tą umiejętnością
65. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">+4</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">4</style>)
66. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">5</style> 부여 (스킬당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">5</style> [Sinking] (once per Skill)
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">5</style> (1 raz na umiejętność)
67. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 이 코인에서 [SwordCutwithTear]를 소모하였다면, 코인 1회 재사용 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091307].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SwordCutwithTear]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [OnSucceedAttack] If this Coin consumed [SwordCutwithTear], Reuse Coin once (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli przy tej monecie zużyto efekt [SwordCutwithTear]: ponowne użycie monety 1 raz (1 raz na turę)<style="highlight"></style>
68. [Obrona (ulepszenia 1,4) — nazwa] 기사의 믿음
   źródło: Skills_personality-09.json :: dataList[id=1091304].levelList[level=1].name ; dataList[id=1091304].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: The Knight's Faith
   PL: Wiara rycerza
69. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 최대 체력의 (정신력 / 5)%만큼 보호막 얻음 (턴당 1회)\n[WhenUse] [BlackTearsAlly] 3 얻음 (턴당 2회)\n[EndBattle] [SwordCutwithTear]가 3 미만이면, 정신력 15 감소하고 [SwordCutwithTear] 1 얻음 (턴당 1회)\n- [SwordCutwithTear]를 보유한 경우, (보유한 수치 x 15)만큼 정신력 추가로 감소
   źródło: Skills_personality-09.json :: dataList[id=1091304].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [WhenUse], [BlackTearsAlly], [EndBattle], [SwordCutwithTear]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndBattle] = [턴 종료 시] / [Turn End]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [CanDuelGuard]\n[StartBattle] Gain Shield equal to (SP / 5)% of this unit's max HP (once per turn)\n[WhenUse] Gain 3 [BlackTearsAlly] (2 times per turn)\n[EndBattle] At less than 3 [SwordCutwithTear], lose 15 SP and gain 1 [SwordCutwithTear] (once per turn)\n- If this unit has [SwordCutwithTear], lose ([SwordCutwithTear] Stack x 15) more SP
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje Tarczę równą (Poczytalność / 5)% maks. HP (1 raz na turę)\n[WhenUse] Zyskuje: [BlackTearsAlly] 3 (2 razy na turę)\n[EndBattle] Jeśli [SwordCutwithTear] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [SwordCutwithTear] 1 (1 raz na turę)\n- Jeśli efekt [SwordCutwithTear] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności
70. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091304].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
71. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n<style="highlight">[StartBattle] [ProtectiveSword] 2당, 코인 위력 +1 (최대 2)</style>\n[StartBattle] 최대 체력의 (정신력 / <style="highlight">3</style>)%만큼 보호막 얻음 (턴당 1회)\n[WhenUse] [BlackTearsAlly] <style="highlight">5</style> 얻음 (턴당 2회)\n[EndBattle] [SwordCutwithTear]가 3 미만이면, 정신력 15 감소하고 [SwordCutwithTear] 1 얻음 (턴당 1회)\n- [SwordCutwithTear]를 보유한 경우, (보유한 수치 x 15)만큼 정신력 추가로 감소
   źródło: Skills_personality-09.json :: dataList[id=1091304].levelList[level=4].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [ProtectiveSword], [WhenUse], [BlackTearsAlly], [EndBattle], [SwordCutwithTear]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ProtectiveSword] = 지키는 검 / Protecting Sword; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndBattle] = [턴 종료 시] / [Turn End]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [CanDuelGuard]\n<style="highlight">[StartBattle] Coin Power +1 for every 2 [ProtectiveSword] (max 2)</style>\n[StartBattle] Gain Shield equal to (SP / <style="highlight">3</style>)% of this unit's max HP (once per turn)\n[WhenUse] Gain <style="highlight">5</style> [BlackTearsAlly] (2 times per turn)\n[EndBattle] At less than 3 [SwordCutwithTear], lose 15 SP to gain 1 [SwordCutwithTear] (once per turn)\n- If this unit has [SwordCutwithTear], lose ([SwordCutwithTear] Stack x 15) more SP
   PL: [CanDuelGuard]\n<style="highlight">[StartBattle] Za każde 2 pkt efektu [ProtectiveSword]: moc monety +1 (maks. 2)</style>\n[StartBattle] Zyskuje Tarczę równą (Poczytalność / <style="highlight">3</style>)% maks. HP (1 raz na turę)\n[WhenUse] Zyskuje: [BlackTearsAlly] <style="highlight">5</style> (2 razy na turę)\n[EndBattle] Jeśli [SwordCutwithTear] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [SwordCutwithTear] 1 (1 raz na turę)\n- Jeśli efekt [SwordCutwithTear] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności
72. [Obrona (ulepszenia 1,4) — nazwa] 닳아버린 긍지
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].name ; dataList[id=1091308].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: kontra · moc bazowa: 12 · monety: 2 (−4)
   limit: do 40 znaków
   EN: Weathered Pride
   PL: Wytarta Duma
73. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] [BlackTearsAlly] 3 얻음 (턴당 2회)\n[EndBattle] [SwordCutwithTear]가 3 미만이면, 정신력 15 감소하고 [SwordCutwithTear] 1 얻음 (턴당 1회)\n- [SwordCutwithTear]를 보유한 경우, (보유한 수치 x 15)만큼 정신력 추가로 감소
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [BlackTearsAlly], [EndBattle], [SwordCutwithTear]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndBattle] = [턴 종료 시] / [Turn End]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [DuelCounter]\n[WhenUse] Gain 3 [BlackTearsAlly] (2 times per turn)\n[EndBattle] At less than 3 [SwordCutwithTear], lose 15 SP and gain 1 [SwordCutwithTear] (once per turn)\n- If this unit has [SwordCutwithTear], lose ([SwordCutwithTear] Stack x 15) more SP
   PL: [DuelCounter]\n[WhenUse] Zyskuje: [BlackTearsAlly] 3 (2 razy na turę)\n[EndBattle] Jeśli [SwordCutwithTear] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [SwordCutwithTear] 1 (1 raz na turę)\n- Jeśli efekt [SwordCutwithTear] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności
74. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091308].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Obrona (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091308].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091308].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Obrona (ulepszenia 1,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091308].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">[StartBattle] [PenetratingSword] 2당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [BlackTearsAlly] <style="highlight">5</style> 얻음 (턴당 2회)\n[EndBattle] [SwordCutwithTear]가 3 미만이면, 정신력 15 감소하고 [SwordCutwithTear] 1 얻음 (턴당 1회)\n- [SwordCutwithTear]를 보유한 경우, (보유한 수치 x 15)만큼 정신력 추가로 감소
   źródło: Skills_personality-09.json :: dataList[id=1091308].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [PenetratingSword], [WhenUse], [BlackTearsAlly], [EndBattle], [SwordCutwithTear]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword; [WhenUse] = [사용시] / [On Use]; [BlackTearsAlly] = 깊은 눈물 / Deep Tears; [EndBattle] = [턴 종료 시] / [Turn End]; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: [DuelCounter]\n<style="highlight">[StartBattle] Final Power +1 for every 2 [PenetratingSword] (max 2)</style>\n[WhenUse] Gain <style="highlight">5</style> [BlackTearsAlly] (2 times per turn)\n[EndBattle] At less than 3 [SwordCutwithTear], lose 15 SP and gain 1 [SwordCutwithTear] (once per turn)\n- If this unit has [SwordCutwithTear], lose ([SwordCutwithTear] Stack x 15) more SP
   PL: [DuelCounter]\n<style="highlight">[StartBattle] Za każde 2 pkt efektu [PenetratingSword]: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Zyskuje: [BlackTearsAlly] <style="highlight">5</style> (2 razy na turę)\n[EndBattle] Jeśli [SwordCutwithTear] wynosi mniej niż 3, traci 15 pkt Poczytalności i zyskuje: [SwordCutwithTear] 1 (1 raz na turę)\n- Jeśli efekt [SwordCutwithTear] jest obecny, traci dodatkowo (posiadana wartość x 15) pkt Poczytalności
79. [Pasywka bojowa (od ulepszenia 1) — nazwa] 눈물로 벼려낸 검 - !E.G.O 장비 동기화율 초과주의!
   źródło: Passives.json :: dataList[id=1091302].name
   limit: do 100 znaków
   EN: The Sword Sharpened with Tears - !ALERT: E.G.O GEAR SYNC THRESHOLD EXCEEDED!
   PL: Miecz Hartowany Łzami - !UWAGA: PRZEKROCZONO PRÓG SYNCHRONIZACJI E.G.O!
80. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 정신력이 0 이상이면, [BlessingAlly] 얻음\n- 사용하는 기본 스킬이 더하기 코인을 사용하는 스킬로 적용됨\n\n턴 시작 시 정신력이 0 미만이면, [DespairAlly] 얻음\n- 사용하는 기본 스킬이 빼기 코인을 사용하는 스킬로 적용됨\n\n[Charge] 횟수를 획득할 때, 대신 [BlackTearsAlly]을 얻음\n- [BlackTearsAlly]은 [Charge] 위력의 영향을 받지 않음
   źródło: Passives.json :: dataList[id=1091302].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingAlly], [DespairAlly], [Charge], [BlackTearsAlly]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [DespairAlly] = 절망 / Despair; [Charge] = 충전 / Charge; [BlackTearsAlly] = 깊은 눈물 / Deep Tears
   EN: Turn Start: at 0 or higher SP, gain [BlessingAlly]\n- Uses Plus Coin Skills as Base Skills\n\nTurn Start: at less than 0 SP, gain [DespairAlly]\n- Uses Minus Coin Skills as Base Skills\n\nWhen gaining [Charge] Count, gain [BlackTearsAlly] instead\n- [BlackTearsAlly] is unaffected by [Charge] Potency
   PL: Jeśli na początku tury Poczytalność wynosi co najmniej 0, zyskuje: [BlessingAlly]\n- Używane umiejętności podstawowe działają jak umiejętności z monetami dodatnimi\n\nJeśli na początku tury Poczytalność jest poniżej 0, zyskuje: [DespairAlly]\n- Używane umiejętności podstawowe działają jak umiejętności z monetami ujemnymi\n\nZamiast licznika efektu [Charge] zyskuje: [BlackTearsAlly]\n- Moc efektu [Charge] nie wpływa na efekt [BlackTearsAlly]
81. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 정신력에 따라 [BlessingAlly] 또는 [DespairAlly] 얻음
   źródło: Passives.json :: dataList[id=1091302].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BlessingAlly], [DespairAlly]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [DespairAlly] = 절망 / Despair
   EN: Depending on this unit's SP, gain either [BlessingAlly] or [DespairAlly]
   PL: Zależnie od Poczytalności zyskuje: [BlessingAlly] lub [DespairAlly]
82. [Pasywka bojowa (od ulepszenia 1) — nazwa] 배신 당한 기사의 속삭임
   źródło: Passives.json :: dataList[id=1091303].name
   limit: do 50 znaków
   EN: Whispers of the Betrayed Knight
   PL: Szepty zdradzonego rycerza
83. [Pasywka bojowa (od ulepszenia 1) — opis] 다음 효과로 인하여 정신력이 -40 미만으로 내려가지 않음\n- 자신이 사용하는 기본 스킬의 정신력 감소 효과\n- 아군 서포트 패시브의 정신력 감소 효과\n- [SwordCutwithTear]의 정신력 감소 효과\n- 자신의 정신력 감소 효과 조건 중 아군 사망으로 정신력이 감소할 경우\n\n이번 전투에서 정신력이 -45가 되는 피해를 받았을 때, 해당 턴 동안 정신력이 -44로 유지됨 (전투당 1회)\n(※ 정신력 피해에만 적용되며, 정신력이 변경되거나 E.G.O 스킬 사용과 같이 정신력을 소모하는 경우에는 적용되지 않음)
   źródło: Passives.json :: dataList[id=1091303].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [SwordCutwithTear]
   znaczenie tagów: [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: This unit's SP does not drop below -40 from the following effects:\n- SP loss effects on this unit's Base Skills\n- SP loss effects from allied units' Support Passives\n- SP loss effects from [SwordCutwithTear]\n- SP loss effects from ally death in this unit's 'Base factors decreasing Sanity'\n\nIn an Encounter, when this unit takes damage that brings its SP to -45, maintain this unit's SP at -44 for that turn (once per Encounter)\n(※ This applies only to SP damages; it does not apply to SP changes or SP consuming abilities like using E.G.O Skills)
   PL: Następujące efekty nie obniżają Poczytalności poniżej -40\n- Spadek Poczytalności od własnych umiejętności podstawowych\n- Spadek Poczytalności od pasywek wsparcia sojuszników\n- Spadek Poczytalności od efektu [SwordCutwithTear]\n- Spadek Poczytalności od własnych warunków po śmierci sojusznika\n\nGdy w tej walce obrażenia obniżyłyby Poczytalność do -45, w tej turze pozostaje ona na -44 (1 raz na walkę)\n(※ Dotyczy tylko obrażeń Poczytalności; nie działa, gdy Poczytalność się zmienia lub jest zużywana, np. przy umiejętności E.G.O)
84. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 일부 효과로 인해 정신력이 -40 미만으로 내려가지 않음\n정신력이 -44 미만으로 감소하지 않음 (전투 당 1회. 자신이 정신력 소모할 때 제외)
   źródło: Passives.json :: dataList[id=1091303].summary
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Certain effects cannot reduce this unit's SP below -40 \nSP does not drop below -44 (once per Encounter, does not work when this unit consumes its own SP)
   PL: Niektóre efekty nie obniżają Poczytalności poniżej -40\nPoczytalność nie spada poniżej -44 (1 raz na walkę; nie dotyczy własnego zużycia)
85. [Pasywka bojowa (od ulepszenia 1) — nazwa] 부수고, 찢어, 꿰뚫는다
   źródło: Passives.json :: dataList[id=1091304].name
   limit: do 40 znaków
   EN: Break, Tear, and Pierce
   PL: Rozbić, rozedrzeć, przebić
86. [Pasywka bojowa (od ulepszenia 1) — opis] [PenetratingSword]을 보유하였다면, 기본 공격 스킬을 사용하여 적에게 적중 전에 [PenetratingSword] 1을 소모하여 [Sinking] 1 부여\n- 이번 턴에 마지막으로 사용하는 기본 공격 스킬의 마지막 코인 적중 전에 남은 [PenetratingSword]이 2 이상이면, 대신 전부 소모하여 그 수치만큼 [Sinking] 부여\n\n[SwordCutwithTear]를 3개 보유하였다면, 기본 공격 스킬을 사용하여 적에게 마지막 코인 적중 전에 [SwordCutwithTear]를 전부 소모하여 [Sinking] 3, [Sinking] 횟수 3을 부여하고 해당 코인의 피해량 +50%\n- 이 효과가 발동하였다면, 해당 턴 종료 시 정신력이 0 미만이면 정신력이 0으로 초기화 (패닉 또는 E.G.O 침식 상태일 경우, 해제). 그 후, 정신력 30 회복
   źródło: Passives.json :: dataList[id=1091304].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n, [PenetratingSword], [Sinking], [SwordCutwithTear]
   znaczenie tagów: [PenetratingSword] = 꿰뚫는 검 / Piercing Sword; [Sinking] = 침잠 / Sinking; [SwordCutwithTear] = 눈물 벼리기 / Tear-sharpened
   EN: If this unit has [PenetratingSword]: before hitting an enemy with a Base Attack Skill, consume 1 [PenetratingSword] to inflict 1 [Sinking]\n- If this unit has 2+ [PenetratingSword] before this turn's final Base Attack Skill's final Coin hits, consume all of it instead to inflict it as [Sinking]\n\nIf this unit has 3 [SwordCutwithTear]: before hitting an enemy with the final Coin of a Base Attack Skill, consume all [SwordCutwithTear] to inflict 3 [Sinking] and +3 [Sinking] Count, and deal +50% damage with that Coin\n- If this effect activated, reset to 0 SP if this unit has less than 0 SP at Turn End. (when in Panic or 'E.G.O Corrosion', recover) Then, heal 30 SP
   PL: Jeśli jednostka ma efekt [PenetratingSword], przed trafieniem wroga podstawową umiejętnością ataku zużywa: [PenetratingSword] 1 i nakłada: [Sinking] 1\n- Jeśli przed trafieniem ostatnią monetą ostatniej w tej turze podstawowej umiejętności ataku zostało co najmniej 2 pkt efektu [PenetratingSword], zużywa wszystkie i nakłada: [Sinking] w tej ilości\n\nJeśli jednostka ma 3 pkt efektu [SwordCutwithTear], przed trafieniem wroga ostatnią monetą podstawowej umiejętności ataku zużywa cały efekt [SwordCutwithTear], nakłada: [Sinking] 3 i [Sinking] (licznik +3), a obrażenia tej monety +50%\n- Jeśli ten efekt zadziała i na koniec tury Poczytalność jest poniżej 0, wraca do 0 (Panika lub Korozja E.G.O ustępuje). Potem odzyskuje 30 pkt Poczytalności
87. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [PenetratingSword]을 소모하여 [Sinking] 부여\n- [PenetratingSword]이 3이면, 추가로 피해량 증가, 정신력이 0 미만이면 다음 턴에 정신력 회복
   źródło: Passives.json :: dataList[id=1091304].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [PenetratingSword], [Sinking]
   znaczenie tagów: [PenetratingSword] = 꿰뚫는 검 / Piercing Sword; [Sinking] = 침잠 / Sinking
   EN: Consume [PenetratingSword] to inflict [Sinking]\n- At 3 [PenetratingSword], deal more damage; at less than 0 SP, heal SP next turn
   PL: Zużywa: [PenetratingSword], nakłada: [Sinking]\n- Gdy [PenetratingSword] wynosi 3, obrażenia dodatkowo rosną; przy Poczytalności poniżej 0 odzyskuje ją w następnej turze
88. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Gloom, posiadane 3× Pride) — nazwa] 정의의 마법소녀 / 절망의 기사
   źródło: Passives.json :: dataList[id=1091301].name
   limit: do 60 znaków
   EN: Magical Girl of Justice / Knight of Despair
   PL: Magiczna dziewczyna sprawiedliwości / Rycerz Rozpaczy
89. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Gloom, posiadane 3× Pride) — opis] [BlessingAlly] 상태일 때,\n- 공격으로 받는 체력 피해량이 (정신력 / 2)%만큼 감소 (최대 20%)\n\n[DespairAlly] 상태일 때,\n- 기본 스킬로 가하는 피해량이 (-정신력 / 2)%만큼 증가 (최대 20%)
   źródło: Passives.json :: dataList[id=1091301].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingAlly], [DespairAlly]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [DespairAlly] = 절망 / Despair
   EN: When in [BlessingAlly] state...\n- Take -(SP / 2)% HP damage from attacks (max 20%)\n\nWhen in [DespairAlly] state...\n- Deal +(-SP/2)% damage with Base Skills (max 20%)
   PL: Gdy działa efekt [BlessingAlly]:\n- Obrażenia HP otrzymywane od ataków -(Poczytalność / 2)% (maks. 20%)\n\nGdy działa efekt [DespairAlly]:\n- Obrażenia zadawane podstawowymi umiejętnościami +(-Poczytalność / 2)% (maks. 20%)
90. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Gloom, posiadane 3× Pride) — podsumowanie] [BlessingAlly] 상태면 받는 피해량 감소\n[DespairAlly] 상태면 가하는 피해량 증가
   źródło: Passives.json :: dataList[id=1091301].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingAlly], [DespairAlly]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [DespairAlly] = 절망 / Despair
   EN: When in [BlessingAlly] state, take less damage\nWhen in [DespairAlly] state, deal more damage
   PL: Efekt [BlessingAlly]: mniejsze otrzymywane obrażenia\nEfekt [DespairAlly]: większe zadawane obrażenia
91. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Gloom, posiadane 3× Pride) — nazwa] 정의의 마법소녀 / 절망의 기사
   źródło: Passives.json :: dataList[id=1091311].name
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Gloom, posiadane 3× Pride) — opis] [BlessingAlly] 상태일 때,\n- 공격으로 받는 체력 피해량이 (정신력 / 2)%만큼 감소 (최대 20%)\n<style="highlight">- 전투 시작 시 [ProtectiveSword]이 3 이상이면, [Protection] 1 얻음\n- 전투 시작 시 [ProtectiveSword]이 5일 경우, 대신 [Protection] 2, [ParryingResultUp] 1 얻음</style>\n\n[DespairAlly] 상태일 때,\n- 기본 스킬로 가하는 피해량이 (-정신력 / 2)%만큼 증가 (최대 20%)\n<style="highlight">- 전투 시작 시 [PenetratingSword]이 3 이상이면, [AttackDmgUp] 1 얻음\n- 전투 시작 시 [PenetratingSword]이 5일 경우, 대신 [AttackDmgUp] 2, [ResultEnhancement] 1 얻음</style>
   źródło: Passives.json :: dataList[id=1091311].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BlessingAlly], [ProtectiveSword], [Protection], [ParryingResultUp], [DespairAlly], [PenetratingSword], [AttackDmgUp], [ResultEnhancement]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [ProtectiveSword] = 지키는 검 / Protecting Sword; [Protection] = 보호 / Protection; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [DespairAlly] = 절망 / Despair; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword; [AttackDmgUp] = 피해량 증가 / Damage Up; [ResultEnhancement] = 위력 증가 / Power Up
   EN: When in [BlessingAlly] state...\n- Take -(SP / 2)% HP damage from attacks (max 20%)\n<style="highlight">- Combat Start: at 3+ [ProtectiveSword], gain 1 [Protection]\n- Combat Start: at 5 [ProtectiveSword], gain 2 [Protection] and 1 [ParryingResultUp] instead</style>\n\nWhen in [DespairAlly] state...\n- Deal +(-SP/2)% damage with Base Skills (max 20%)\n<style="highlight">- Combat Start: at 3+ [PenetratingSword] gain 1 [AttackDmgUp]\n- Combat Start: at 5 [PenetratingSword], gain 2 [AttackDmgUp] and 1 [ResultEnhancement] instead</style>
   PL: Gdy działa efekt [BlessingAlly]:\n- Obrażenia HP otrzymywane od ataków -(Poczytalność / 2)% (maks. 20%)\n<style="highlight">- Jeśli na początku walki [ProtectiveSword] wynosi co najmniej 3, zyskuje: [Protection] 1\n- Jeśli na początku walki [ProtectiveSword] wynosi 5, zamiast tego zyskuje: [Protection] 2, [ParryingResultUp] 1</style>\n\nGdy działa efekt [DespairAlly]:\n- Obrażenia zadawane podstawowymi umiejętnościami +(-Poczytalność / 2)% (maks. 20%)\n<style="highlight">- Jeśli na początku walki [PenetratingSword] wynosi co najmniej 3, zyskuje: [AttackDmgUp] 1\n- Jeśli na początku walki [PenetratingSword] wynosi 5, zamiast tego zyskuje: [AttackDmgUp] 2, [ResultEnhancement] 1</style>
93. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Gloom, posiadane 3× Pride) — podsumowanie] [BlessingAlly] 상태면 받는 피해량이 감소하고, [ProtectiveSword] 수치에 따라 [Protection], [ParryingResultUp] 얻음\n[DespairAlly] 상태면 가하는 피해량이 증가하고, [PenetratingSword] 수치에 따라 [AttackDmgUp], [ResultEnhancement] 얻음
   źródło: Passives.json :: dataList[id=1091311].summary
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingAlly], [ProtectiveSword], [Protection], [ParryingResultUp], [DespairAlly], [PenetratingSword], [AttackDmgUp], [ResultEnhancement]
   znaczenie tagów: [BlessingAlly] = 가호 / Blessing; [ProtectiveSword] = 지키는 검 / Protecting Sword; [Protection] = 보호 / Protection; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [DespairAlly] = 절망 / Despair; [PenetratingSword] = 꿰뚫는 검 / Piercing Sword; [AttackDmgUp] = 피해량 증가 / Damage Up; [ResultEnhancement] = 위력 증가 / Power Up
   EN: When in [BlessingAlly] state, take less damage; gain [Protection] and [ParryingResultUp] based on this unit's [ProtectiveSword] Stack\nWhen in [DespairAlly] state, deal more damage; gain [AttackDmgUp] and [ResultEnhancement] based on this unit's [PenetratingSword] Stack
   PL: Efekt [BlessingAlly]: mniejsze otrzymywane obrażenia; zależnie od wartości efektu [ProtectiveSword] zyskuje: [Protection], [ParryingResultUp]\nEfekt [DespairAlly]: większe zadawane obrażenia; zależnie od wartości efektu [PenetratingSword] zyskuje: [AttackDmgUp], [ResultEnhancement]
94. [Pasywka wsparcia (od ulepszenia 3, posiadane 5× Gloom) — nazwa] 절망하는 모든 자들을 위해…
   źródło: Passives.json :: dataList[id=1091321].name
   limit: do 40 znaków
   EN: For All Those Who Despair...
   PL: Dla wszystkich, którzy rozpaczają…
95. [Pasywka wsparcia (od ulepszenia 3, posiadane 5× Gloom) — opis] 전투 시작 시, 편성 순서가 가장 빠른 아군에게 효과 적용\n\n정신력이 -15 이하면, 빼기 코인 스킬의 최종 위력 +1
   źródło: Passives.json :: dataList[id=1091321].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Combat Start: applies to the ally with the earliest Deployment order\n\nAt -15 or less SP, +1 Final Power to Minus Coin Skills
   PL: Na początku walki działa na sojusznika o najwcześniejszej pozycji w składzie\n\nPrzy Poczytalności -15 lub niższej: moc końcowa umiejętności z monetami ujemnymi +1
96. [Pasywka wsparcia (od ulepszenia 4, posiadane 5× Gloom) — nazwa] 절망하는 모든 자들을 위해…
   źródło: Passives.json :: dataList[id=1091331].name
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Pasywka wsparcia (od ulepszenia 4, posiadane 5× Gloom) — opis] 전투 시작 시, 편성 순서가 가장 빠른 아군에게 효과 적용\n\n정신력이 -15 이하면, 빼기 코인 스킬의 최종 위력 +1\n<style="highlight">정신력이 -30 이하면, 대신 빼기 코인 스킬의 최종 위력 +1, 피해량 +15%</style>
   źródło: Passives.json :: dataList[id=1091331].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n
   EN: Combat Start: applies to the ally with the earliest Deployment order\n\nAt -15 or less SP, +1 Final Power to Minus Coin Skills\n<style="highlight">At -30 or less SP, +15% damage and +1 Final Power to Minus Coin Skills instead</style>
   PL: Na początku walki działa na sojusznika o najwcześniejszej pozycji w składzie\n\nPrzy Poczytalności -15 lub niższej: moc końcowa umiejętności z monetami ujemnymi +1\n<style="highlight">Przy Poczytalności -30 lub niższej: zamiast tego moc końcowa umiejętności z monetami ujemnymi +1, obrażenia +15%</style>
98. [Kwestia głosowa [get_10913_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=get_10913_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
99. [Kwestia głosowa [get_10913_1] (Identity Acquisition)] 내게 남은 건 너를 처음으로 담당했다는 볼품없는 긍지밖에 없는데… 결국 선택받는 건… 그 쪽이야?
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=get_10913_1].dlg
   limit: do 170 znaków
   EN: All I had left was the hollow, weathered pride that I was the first one to manage you, and... you'd rather choose that kid...?
   PL: Została mi tylko nędzna duma, że to ja pierwsza się tobą opiekowałam… a i tak wybierasz… tamtego?
100. [Kwestia głosowa [lobby_morning_10913_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_morning_10913_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
101. [Kwestia głosowa [lobby_morning_10913_1] (Morning Greeting)] 아… 벌써 그렇게 됐어? 미안, WAW 환상체 관리법을 다시 공부해 보느라 날이 지난 줄도 몰랐네. …금방 교대해줄게.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_morning_10913_1].dlg
   limit: do 190 znaków
   EN: Oh... is it time already? Sorry, I was studying WAW Abnormality management all night, didn't even know it was morning. ... I'll tag in in a minute.
   PL: Ach… to już ta pora? Przepraszam, znowu wkuwałam, jak się opiekować Anomaliami klasy WAW, i nawet nie zauważyłam, że minęła noc. …Zaraz cię zmienię.
102. [Kwestia głosowa [lobby_noon_10913_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_noon_10913_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
103. [Kwestia głosowa [lobby_noon_10913_1] (Afternoon Greeting)] 복지팀은 자율 식사제야. 나한테 굳이 말하고 가지 않아도 되니까, 편하게 점심들 먹어. 나는… 적당한 샌드위치로도 족하거든. 생각할 게 많아서 말이야, 입맛도 없고.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_noon_10913_1].dlg
   limit: do 240 znaków
   EN: Welfare team doesn't have any lunch rules. You don't need to ask for my permission to eat, okay? Just go. I'll... just get a sandwich. I've got a lot on my mind and very little appetite.
   PL: W Zespole Socjalnym każdy je, kiedy chce. Nie musicie mi się meldować, idźcie spokojnie na obiad. Mnie… wystarczy jakaś kanapka. Za dużo myślę, nie mam apetytu.
104. [Kwestia głosowa [lobby_night_10913_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_night_10913_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
105. [Kwestia głosowa [lobby_night_10913_1] (Evening Greeting)] 요즘 우울해 보인다고? 아냐. 이 E.G.O 장비에 잠깐 젖어들어서 그렇게 보이는 거지… 아니면, 이제 밤이니까 좀 센치해진 걸지도 몰라. 응… 그런 거지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=lobby_night_10913_1].dlg
   limit: do 180 znaków
   EN: I look down? Nah, it's gotta be the E.G.O gear... Or, maybe it's just the night getting me all sentimental. Yeah... you know how it is.
   PL: Wyglądam ostatnio na przygnębioną? Nie. To pewnie dlatego, że na chwilę przesiąkłam tym sprzętem E.G.O… Albo po prostu noc mnie rozkleja. No… pewnie tak.
106. [Kwestia głosowa [smalltalk_10913_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
107. [Kwestia głosowa [smalltalk_10913_1] (Chatter #1)] O-01-73의 관리? 음… 그건 우리 팀에 다른 직원이 맡고 있어. 아마 그 친구가 더 잘 알지 않을까? 나는… 요새 그 환상체를 관리한 적이 없거든.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_1].dlg
   limit: do 210 znaków
   EN: Who's on O-01-73? Um... it's someone else on my team. So they should know better than I do, right? It's just... it's been a while since I managed that Abnormality.
   PL: Opieka nad O-01-73? Hm… Zajmuje się nią ktoś inny z zespołu. On pewnie wie więcej, nie? Ja… ostatnio w ogóle się tą Anomalią nie zajmowałam.
108. [Kwestia głosowa [smalltalk_10913_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
109. [Kwestia głosowa [smalltalk_10913_2] (Chatter #2)] 기사라는 거 말이야. 되게 불쌍한 직업인 것 같아. 신의 법도를 지키고, 용맹하지만 동시에 정의를 지켜야만 하고… 그런데, 문득 그런 생각이 드는거지. 내가 해왔던 모든 행동들이, 실은 무엇 하나 제대로 지키지 않았던 것은 아닐까 하는. 그러면 나는… 이 세상에 무슨 이유로 존재하는 걸까?
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_2].dlg
   limit: do 380 znaków
   EN: So about knights. Aren't they kind of depressing? Spending life upholding the laws of God and the pursuit of valor and justice... until one day, this feeling of doubt starts creeping in. What if everything I ever did... didn't actually protect or uphold anything? Then why… why do I even exist?
   PL: Wiesz, ci rycerze. To chyba strasznie smutny fach. Przestrzegać Bożych praw, być mężnym, a przy tym strzec sprawiedliwości… Aż tu nagle przychodzi taka myśl. A jeśli wszystko, co robiłam, tak naprawdę niczego porządnie nie obroniło? To po co ja w ogóle… jestem na tym świecie?
110. [Kwestia głosowa [smalltalk_10913_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
111. [Kwestia głosowa [smalltalk_10913_3] (Chatter #3)] 때로는 그런 생각을 하곤 해. 내가 이 E.G.O 장비를 받게 된 건, 어떤 능력을 인정받아서가 아니라… 그저 여기서 오래 살아남아서였을 뿐인 건 아닐까 하는.\n관리 방식에 맞춰서 감정상태 분석도, 인지이론 응용 프로세스도 절차대로 해냈어. 그럼에도 선택받지 못했다는 건…
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_3].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I get this idea from time to time. That I got this E.G.O gear not because someone actually acknowledged my skill or anything... but just because I happened to survive long enough.\nI did everything right. Emotional state analysis, cognitive theory application... everything. If none of that was enough to get her to choose me, then...
   PL: Czasem tak sobie myślę. Że dostałam ten sprzęt E.G.O nie dlatego, że ktoś docenił moje umiejętności… tylko po prostu dlatego, że długo tu przeżyłam.\nAnaliza stanu emocjonalnego zgodnie z metodą opieki, procedura stosowania teorii poznawczej, wszystko odhaczone. A i tak mnie nie wybrała, więc…
112. [Kwestia głosowa [smalltalk_10913_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
113. [Kwestia głosowa [smalltalk_10913_4] (Post-Uptie Chat 1)] 그래… 결국 그 아이가 죽었어. 네 탓은 아닐 거야. 하지만 넌 세상 모든 절망을 끌어안고 그렇게 울부짖고 있구나.\n…원래 너를 관리하던 건 나였으니까, 이젠 내가 해결해야만 하겠지. 자… 돌아가자, O-01-73.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_4].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yeah... the kid's dead. It probably wasn't your fault. But here you are, wailing with all the despair the world has to offer in your bosom.\n... I'm the one who originally managed you, so... I guess you're mine to deal with. Come on... let's go back, O-01-73.
   PL: No tak… w końcu ten dzieciak zginął. To pewnie nie twoja wina. Ale ty i tak tulisz całą rozpacz świata i tak wyjesz.\n…To ja się tobą najpierw opiekowałam, więc teraz to ja muszę to załatwić. Chodź… wracamy, O-01-73.
114. [Kwestia głosowa [smalltalk_10913_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
115. [Kwestia głosowa [smalltalk_10913_5] (Post-Uptie Chat 2)] 네 눈물로 벼려낸 검이, 그 수십 개의 칼날이… 모든 직원들을 상처입히고 있어. 정말… 네가 선택한 그 아이만 아니면, 나머진 다 죽어도 좋다는 거야? 그게… 기사야? 기사는, 울지 않는다며.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=smalltalk_10913_5].dlg
   limit: do 310 znaków
   EN: All those swords sharpened with your tears... dozens of them... they're hurting everyone. So you don't care if everyone dies, as long as it's not that kid you chose? And you call yourself... a knight? Knights never cry, you said so yourself.
   PL: Miecze, które wykułaś ze swoich łez, te dziesiątki ostrzy… ranią wszystkich pracowników. Naprawdę… byle nie ten dzieciak, którego wybrałaś, a reszta może zginąć? To ma być… rycerz? Przecież mówiłaś, że rycerz nie płacze.
116. [Kwestia głosowa [neglect_10913_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=neglect_10913_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
117. [Kwestia głosowa [neglect_10913_1] (Idle)] …응? 아, 아냐. 그냥 가끔 이래. 별 것도 아닌데 울적하고…
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=neglect_10913_1].dlg
   limit: do 130 znaków
   EN: ... Mm? O-oh, it's nothing. It's just a thing that happens sometimes. Feeling low over nothing...
   PL: …Hę? A, nie, nic. Czasem tak mam. Niby nic, a chandra…
118. [Kwestia głosowa [gacksung_10913_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=gacksung_10913_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
119. [Kwestia głosowa [gacksung_10913_1] (Uptying)] 나는 맞설 거야. 네게서 추출한 눈물과 별자리를 가지고. 네가 나를 선택했건, 그렇지 않던 간에. 난 관리자님의 명령을 수행해야만 하니까.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=gacksung_10913_1].dlg
   limit: do 230 znaków
   EN: I'm going to fight back with those tears and the constellations we extracted from you. It doesn't matter if I was your chosen one or not—I have to carry out the manager's orders.
   PL: Stawię ci czoła. Łzami i gwiazdozbiorami, które z ciebie wydobyliśmy. Wszystko jedno, czy mnie wybrałaś, czy nie. Muszę wykonać polecenie Kierownika.
120. [Kwestia głosowa [formation_10913_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=formation_10913_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
121. [Kwestia głosowa [formation_10913_1] (Deployment)] 복지팀의 협조가 필요한거지?
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=formation_10913_1].dlg
   limit: do 120 znaków
   EN: You need the Welfare Team's help, right?
   PL: Potrzebna pomoc Zespołu Socjalnego?
122. [Kwestia głosowa [battleentry_10913_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battleentry_10913_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
123. [Kwestia głosowa [battleentry_10913_1] (Stage Entry)] E.G.O 침식도… 양호. …아마도.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battleentry_10913_1].dlg
   limit: do 120 znaków
   EN: E.G.O Corrosion rate... acceptable. ... Probably.
   PL: Korozja E.G.O… w normie. …Chyba.
124. [Kwestia głosowa [battle_select_10913_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_select_10913_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
125. [Kwestia głosowa [battle_select_10913_1] (Viewed in Battle)] 음… 나중에 이야기할까? 지금은 좀 기분이 그렇네.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_select_10913_1].dlg
   limit: do 120 znaków
   EN: Um... can we talk later? I'm feeling a bit low.
   PL: Hm… pogadamy później? Teraz mam trochę kiepski nastrój.
126. [Kwestia głosowa [battle_endcommand_10913_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_endcommand_10913_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
127. [Kwestia głosowa [battle_endcommand_10913_1] (Commencing Attack)] 날카롭고… 정확하게.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_endcommand_10913_1].dlg
   limit: do 120 znaków
   EN: Keen... and precise.
   PL: Ostro… i celnie.
128. [Kwestia głosowa [battle_enemy_break_10913_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_enemy_break_10913_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
129. [Kwestia głosowa [battle_enemy_break_10913_1] (Enemy Stagger)] …너도 누군가에겐 아껴졌겠지만.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_enemy_break_10913_1].dlg
   limit: do 120 znaków
   EN: ... Even you must've had someone who cared about you.
   PL: …Ciebie też ktoś pewnie kiedyś kochał.
130. [Kwestia głosowa [battle_break_10913_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_break_10913_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
131. [Kwestia głosowa [battle_break_10913_1] (Staggered)] 지키겠다 맹세했는데…
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_break_10913_1].dlg
   limit: do 120 znaków
   EN: I swore to protect, but...
   PL: Przysięgałam chronić, a…
132. [Kwestia głosowa [battle_kill_10913_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_kill_10913_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
133. [Kwestia głosowa [battle_kill_10913_1] (Enemy Killed)] …나도 지킬게 많거든.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_kill_10913_1].dlg
   limit: do 120 znaków
   EN: ... I have a lot to protect, too.
   PL: …Ja też mam wiele do obrony.
134. [Kwestia głosowa [battle_dead_10913_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_dead_10913_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
135. [Kwestia głosowa [battle_dead_10913_1] (Death)] 날… 깨우지 마… 이대로… 잠들래.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_dead_10913_1].dlg
   limit: do 120 znaków
   EN: Please... don't wake me up... I... wanna rest.
   PL: Nie… budź mnie… Chcę tak… zasnąć.
136. [Kwestia głosowa [choice_success_p_10913_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=choice_success_p_10913_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
137. [Kwestia głosowa [choice_success_p_10913_2] (Check Passed)] 자, 봤지? 난 믿어주면… 배신하지 않아.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=choice_success_p_10913_2].dlg
   limit: do 120 znaków
   EN: See? Trust me... and there'll never be betrayal from me.
   PL: No, widzisz? Jak mi zaufasz… nie zawiodę.
138. [Kwestia głosowa [choice_fail_n_10913_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=choice_fail_n_10913_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
139. [Kwestia głosowa [choice_fail_n_10913_1] (Check Failed)] 아… 그냥 하지 말 걸 그랬나봐. 또 이렇게…
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=choice_fail_n_10913_1].dlg
   limit: do 120 znaków
   EN: Oh... I shouldn't even have tried. Every time I do, it's...
   PL: Ach… trzeba było w ogóle nie próbować. Znowu tak…
140. [Kwestia głosowa [battle_clear_10913_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_clear_10913_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
141. [Kwestia głosowa [battle_clear_10913_1] (Victory Cry)] 잘 됐네. 이제 여긴 정리하고 다른 쪽 복도를 지원하기로 하자. 제압 보고서는… 부탁할게. 나는 좀 쉬고 싶다. 하하.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_clear_10913_1].dlg
   limit: do 220 znaków
   EN: Nice. Let's clean this place up and go support another hallway that needs our help. Can... somebody else handle the report, please? I just want to rest a little. Ha ha.
   PL: No i dobrze. Posprzątajmy tu i chodźmy wesprzeć inny korytarz. Raport z tłumienia… zostawiam wam. Ja chcę trochę odpocząć. Ha, ha.
142. [Kwestia głosowa [battle_clear_ex_10913_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_clear_ex_10913_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
143. [Kwestia głosowa [battle_clear_ex_10913_1] (Extra Conditions Fulfilled)] …예전보다 많이 나아진 것 같다, 나도. 그러고 보니까… 그 환상체, 이제 가호를 내려준 아이가 없어졌지? …다시, 관리를 맡겨주실까?
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_clear_ex_10913_1].dlg
   limit: do 230 znaków
   EN: ... Even I've gotten a lot better than before, I think. Speaking of which, that Abnormality... the kid she blessed is gone, right? ... I wonder if they'll let me manage her again?
   PL: …Chyba też jestem dużo lepsza niż kiedyś. A skoro o tym mowa… tamtej Anomalii nie został już nikt, komu dała błogosławieństwo, prawda? …Może znowu dadzą mi się nią opiekować?
144. [Kwestia głosowa [battle_defeat_10913_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_defeat_10913_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
145. [Kwestia głosowa [battle_defeat_10913_1] (Defeat Wail)] 난 그 무엇도 제대로 해내질 못해… 결국 아무것도 지켜내지 못할 거야. 차라리, 차라리… 날 없애줘… 영원히 검을 잡지 못하게.
   źródło: PersonalityVoiceDlg/Voice_Rodion_LEGO_10913.json :: dataList[id=battle_defeat_10913_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I always screw everything up... and in the end, I'll fail to protect anything.\nJust... just end me, please... So I can't hold a blade ever again.
   PL: Niczego nie umiem zrobić porządnie… w końcu niczego nie obronię. Lepiej już, lepiej… mnie zlikwidujcie…\nżebym nigdy więcej nie chwyciła miecza.

## [000] R Corp. 4th Pack Reindeer — Rodion — R사 제 4무리 순록팀
- ID Tożsamości: `10914` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 0 · HP bazowe: 86 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Charge, Sinking

146. [Karta Tożsamości — tytuł] R사 제 4무리\n순록팀
   źródło: Personalities.json :: dataList[id=10914].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: R Corp. 4th Pack\nReindeer
   PL: Zespół Reniferów\n4. Stada R Corp.
147. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities.json :: dataList[id=10914].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities.json :: dataList[id=10914].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Karta Tożsamości — opis] 로쟈의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10914].desc
   limit: do 120 znaków
   EN: Rodion's 14th Identity
   PL: Czternasta Tożsamość Rodion
150. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 에너지 강타 - ‘성탄절에 출동 나오게한 대가야’
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=1].name ; dataList[id=1091401].levelList[level=2].name ; dataList[id=1091401].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 90 znaków
   EN: Energy Strike - 'That's What You Get for Giving Us Holiday Shifts!'
   PL: Energetyczny cios - ‘To za to, że kazaliście nam pracować w święta!’
151. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[Charge] 횟수가 5 이상이면, 코인 위력 +1\n[DefeatDuel] [Sinking] 4 얻음, 자신의 [Charge] 횟수 3 증가</style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [DefeatDuel], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">At 5+ [Charge] Count, Coin Power +1\n[DefeatDuel] Gain 4 [Sinking] and +3 [Charge] Count</style>
   PL: <style="highlight">Jeśli licznik efektu [Charge] wynosi co najmniej 5: moc monety +1\n[DefeatDuel] Zyskuje: [Sinking] 4, [Charge] (licznik +3)</style>
154. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttack] Gain +2 [Charge] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [Charge] (licznik +2)</style>
156. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=2].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[Charge]당 피해량 +12.5% (최대 50%)</style>\n<style="highlight">[Charge]이 2 이상이면, 코인 위력 +1</style>\n[Charge] 횟수가 5 이상이면, 코인 위력 +1\n[DefeatDuel] [Sinking] 4 얻음, 자신의 [Charge] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [DefeatDuel], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +12.5% damage for every [Charge] on self (max 50%)</style>\n<style="highlight">At 2+ [Charge], Coin Power +1</style>\nAt 5+ [Charge] Count, Coin Power +1\n[DefeatDuel] Gain 4 [Sinking] and +<style="highlight">4</style> [Charge] Count
   PL: <style="highlight">Za każdy punkt efektu [Charge]: obrażenia +12,5% (maks. 50%)</style>\n<style="highlight">Jeśli [Charge] wynosi co najmniej 2: moc monety +1</style>\nJeśli licznik efektu [Charge] wynosi co najmniej 5: moc monety +1\n[DefeatDuel] Zyskuje: [Sinking] 4, [Charge] (licznik +<style="highlight">4</style>)
159. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">3</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">3</style>)
160. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)<style="highlight"></style>
161. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 집중 - ‘크리스마스색으로 터져버려’
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=1].name ; dataList[id=1091402].levelList[level=2].name ; dataList[id=1091402].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 2 (+6)
   limit: do 80 znaków
   EN: Concentration - 'Burst and Pop with Christmas Colors!"
   PL: Skupienie - ‘Wybuchnij świątecznymi kolorami!’
162. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여, [Sinking] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking] and +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1, [Sinking] (licznik +1)
163. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[Charge] 횟수 5당 코인 위력 +1 (최대 2)\n[DefeatDuel] [Sinking] 5 얻음, 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [DefeatDuel], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Coin Power +1 for every 5 [Charge] Count (max 2)\n[DefeatDuel] Gain 5 [Sinking] and +2 [Charge] Count</style>
   PL: <style="highlight">Za każde 5 pkt licznika efektu [Charge]: moc monety +1 (maks. 2)\n[DefeatDuel] Zyskuje: [Sinking] 5, [Charge] (licznik +2)</style>
164. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여, [Sinking] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Sinking] and <style="highlight">+2</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">2</style>, [Sinking] (licznik +<style="highlight">2</style>)
165. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수 3 증가</style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttack] Gain +3 [Charge] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [Charge] (licznik +3)</style>
166. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수가 8 미만이면, [Sinking] 5 얻고 자신의 [Charge] 횟수 4 증가 (턴당 1회)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] At less than 8 [Charge] Count, gain 5 [Sinking] and +4 [Charge] Count (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli licznik efektu [Charge] jest mniejszy niż 8, zyskuje: [Sinking] 5 i [Charge] (licznik +4) (1 raz na turę)</style>
167. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[Charge]당 피해량 +15% (최대 60%)</style>\n[Charge] 횟수 5당 코인 위력 +1 (최대 2)\n[DefeatDuel] [Sinking] 5 얻음, 자신의 [Charge] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [DefeatDuel], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +15% damage for every [Charge] on self (max 60%)</style>\nCoin Power +1 for every 5 [Charge] Count (max 2)\n[DefeatDuel] Gain 5 [Sinking] and +<style="highlight">5</style> [Charge] Count
   PL: <style="highlight">Za każdy punkt efektu [Charge]: obrażenia +15% (maks. 60%)</style>\nZa każde 5 pkt licznika efektu [Charge]: moc monety +1 (maks. 2)\n[DefeatDuel] Zyskuje: [Sinking] 5, [Charge] (licznik +<style="highlight">5</style>)
168. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +2 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2, [Sinking] (licznik +2)<style="highlight"></style>
169. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">6</style> 증가
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">6</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">6</style>)
170. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수가 8 미만이면, [Sinking] 5 얻고 자신의 [Charge] 횟수 4 증가 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] At less than 8 [Charge] Count, gain 5 [Sinking] and +4 [Charge] Count (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli licznik efektu [Charge] jest mniejszy niż 8, zyskuje: [Sinking] 5 i [Charge] (licznik +4) (1 raz na turę)<style="highlight"></style>
171. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수가 8 이상이면, 4 소모하여 다음 턴에 [HitTakeDamageUp] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge], [HitTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [HitTakeDamageUp] = 타격 취약 / Blunt Fragility
   EN: <style="highlight">[OnSucceedAttack] At 8+ [Charge] Count, consume 4 [Charge] Count and inflict 1 [HitTakeDamageUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli licznik efektu [Charge] wynosi co najmniej 8, zużywa 4 pkt i nakłada na następną turę: [HitTakeDamageUp] 1 (1 raz na turę)</style>
172. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 정신 채찍 - ‘아하하…이것봐 우리 모두가 성탄절 폭죽이야’
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].name ; dataList[id=1091403].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 100 znaków
   EN: Mind Whip - 'Ahaha... Look, Everyone! We're the Fireworks this Christmas!'
   PL: Bicz umysłu - ‘Ahaha… Patrzcie, wszyscy jesteśmy świątecznymi fajerwerkami!’
173. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [Charge]당 피해량 +5% (최대 20%)\n[WhenUse] [Charge] 횟수가 5 이상 10 미만이면,\n- [Sinking] 5 얻음, 자신의 [Charge] 횟수 5 증가\n- 이 스킬이 [CantIdentify], [WideAreaRampage] 상태가 되고 공격 가중치 +1\n- [BeforeUse] [Charge]이 3 이상이면, [CantIdentify] 효과가 적용되지 않음\n[WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수를 모두 소모하고,\n- 코인 위력 +1\n- 10 초과하여 소모한 [Charge] 횟수 1당 피해량 +6% (최대 30%)
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [WhenUse], [Sinking], [CantIdentify], [WideAreaRampage], [BeforeUse]
   znaczenie tagów: [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [BeforeUse] = [사용전] / [Before Use]
   EN: Deal +5% damage for every [Charge] (max 20%)\n[WhenUse] At 5~9 [Charge] Count:\n- Gain 5 [Sinking] and +5 [Charge] Count\n- This Skill gains the following attributes: [CantIdentify], [WideAreaRampage], and Atk Weight +1\n- [BeforeUse] At 3+ [Charge], this Skill does not gain the [CantIdentify] effect\n[WhenUse] At 10+ [Charge] Count, consume all [Charge] Count to gain the following effects:\n- Coin Power +1\n- Deal +6% damage for every 1 excess [Charge] Count consumed past 10 (max 30%)
   PL: Za każdy punkt efektu [Charge]: obrażenia +5% (maks. 20%)\n[WhenUse] Jeśli licznik efektu [Charge] wynosi co najmniej 5, ale mniej niż 10:\n- Zyskuje: [Sinking] 5, [Charge] (licznik +5)\n- Ta umiejętność zyskuje: [CantIdentify], [WideAreaRampage]; waga ataku +1\n- [BeforeUse] Jeśli [Charge] wynosi co najmniej 3, efekt [CantIdentify] nie działa\n[WhenUse] Jeśli licznik efektu [Charge] wynosi co najmniej 10, zużywa cały licznik efektu [Charge],\n- moc monety +1\n- za każdy punkt zużytego licznika efektu [Charge] powyżej 10 obrażenia +6% (maks. 30%)
174. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 10% zadanych obrażeń
176. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 5% zadanych obrażeń
182. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [Charge]당 피해량 <style="highlight">+10% (최대 40%)</style>\n[WhenUse] [Charge] 횟수가 5 이상 10 미만이면, \n- [Sinking] 5 얻음, 자신의 [Charge] 횟수 5 증가\n- 이 스킬이 [CantIdentify], [WideAreaRampage] 상태가 되고 공격 가중치 +1\n- [BeforeUse] [Charge]이 3 이상이면, [CantIdentify] 효과가 적용되지 않음\n[WhenUse] [Charge] 횟수가 10 이상이면, [Charge] 횟수를 모두 소모하고,\n- 코인 위력 +<style="highlight">2</style>\n- 10 초과하여 소모한 [Charge] 횟수 1당 피해량 <style="highlight">+12% (최대 60%)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [WhenUse], [Sinking], [CantIdentify], [WideAreaRampage], [BeforeUse]
   znaczenie tagów: [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [CantIdentify] = [피아식별불가] / [Indiscriminate]; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [BeforeUse] = [사용전] / [Before Use]
   EN: Deal <style="highlight">+10%</style> damage for every [Charge] (max <style="highlight">40%</style>)\n[WhenUse] At 5~9 [Charge] Count:\n- Gain 5 [Sinking] and +5 [Charge] Count\n- This Skill gains the following attributes: [CantIdentify], [WideAreaRampage], and Atk Weight +1\n- [BeforeUse] At 3+ [Charge], this Skill does not gain the [CantIdentify] effect\n[WhenUse] At 10+ [Charge] Count, consume all [Charge] Count to gain the following effects:\n- Coin Power +<style="highlight">2</style>\n- Deal +<style="highlight">12</style>% damage for every 1 excess [Charge] Count consumed past 10 (max <style="highlight">60</style>%)
   PL: Za każdy punkt efektu [Charge]: obrażenia <style="highlight">+10% (maks. 40%)</style>\n[WhenUse] Jeśli licznik efektu [Charge] wynosi co najmniej 5, ale mniej niż 10:\n- Zyskuje: [Sinking] 5, [Charge] (licznik +5)\n- Ta umiejętność zyskuje: [CantIdentify], [WideAreaRampage]; waga ataku +1\n- [BeforeUse] Jeśli [Charge] wynosi co najmniej 3, efekt [CantIdentify] nie działa\n[WhenUse] Jeśli licznik efektu [Charge] wynosi co najmniej 10, zużywa cały licznik efektu [Charge],\n- moc monety +<style="highlight">2</style>\n- za każdy punkt zużytego licznika efektu [Charge] powyżej 10 obrażenia <style="highlight">+12% (maks. 60%)</style>
183. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)<style="highlight"></style>
184. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 10% zadanych obrażeń<style="highlight"></style>
185. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] <style="highlight">- 자신의 [Charge]이 3 이상이면, 대신 피해량의 20%만큼 흐트러짐 손상을 입힘</style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: <style="highlight">- At 3+ [Charge], raise Stagger Threshold by 20% of damage dealt instead</style>
   PL: <style="highlight">- Jeśli [Charge] wynosi co najmniej 3, zamiast tego zadaje obrażenia przełamania równe 20% zadanych obrażeń</style>
186. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 184 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Zadaje obrażenia przełamania równe 5% zadanych obrażeń<style="highlight"></style>
192. [Obrona (ulepszenia 1,4) — nazwa] 에너지 응집 - ‘반짝반짝 다들 빛나네 하하’
   źródło: Skills_personality-09.json :: dataList[id=1091404].levelList[level=1].name ; dataList[id=1091404].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: blok · moc bazowa: 10 · monety: 1 (+5)
   limit: do 90 znaków
   EN: Energy Condensation - 'Haha! Everybody's Sparkling and Glittering!'
   PL: Kondensacja energii - ‘Haha! Wszyscy błyszczą i lśnią!’
193. [Obrona (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Gain +3 [Charge] Count (once per turn)
   PL: [WhenUse] Zyskuje: [Charge] (licznik +3) (1 raz na turę)
194. [Obrona (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Charge] 횟수가 5 이상이면, 기본 위력 +2</style>\n[WhenUse] 자신의 [Charge] 횟수 3 증가 (턴당 2회)
   źródło: Skills_personality-09.json :: dataList[id=1091404].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] At 5+ [Charge] Count, Base Power +2</style>\n[WhenUse] Gain +3 [Charge] Count (2 times per turn)
   PL: <style="highlight">[WhenUse] Jeśli licznik efektu [Charge] wynosi co najmniej 5: moc bazowa +2</style>\n[WhenUse] Zyskuje: [Charge] (licznik +3) (2 razy na turę)
195. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Gloom, posiadane 2× Envy) — nazwa] 성탄절 장식된 뿔
   źródło: Passives.json :: dataList[id=1091401].name
   limit: do 40 znaków
   EN: Jolly Antlers
   PL: Świątecznie przystrojone poroże
196. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Gloom, posiadane 2× Envy) — opis] 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다 [Charge] 1 얻음\n\n적에게 침잠 위력을 부여하는 기본 공격 스킬 사용시 메인 타겟에게 [Sinking]이 없으면, [Sinking]을 5 얻고 해당 스킬 효과로 부여하는 [Sinking] 위력이 2배가 됨 (턴당 1회, 집중 전투면 부위로 취급)
   źródło: Passives.json :: dataList[id=1091401].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [Sinking] = 침잠 / Sinking
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter\n\nWhen using a Base Attack Skill that inflicts [Sinking] Potency, if the main target does not have [Sinking], this unit gains 5 [Sinking] and doubles the amount of Sinking Potency the Skill applies (once per turn; in Focused Encounters, the Part)
   PL: Za każde łącznie 10 pkt licznika efektu [Charge] zużytych w walce zyskuje: [Charge] 1\n\nPrzy użyciu podstawowej umiejętności ataku nakładającej moc Zatonięcia: jeśli główny cel nie ma efektu [Sinking], zyskuje: [Sinking] 5, a nakładana tą umiejętnością moc efektu [Sinking] się podwaja (1 raz na turę; w skupionej walce liczy się część)
197. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Gloom, posiadane 2× Envy) — podsumowanie] [Sinking]이 없는 적이면, [Sinking] 얻고 [Sinking] 위력 부여량 증가
   źródło: Passives.json :: dataList[id=1091401].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: If enemy does not have [Sinking], gain [Sinking] and inflict more [Sinking] Potency
   PL: Wróg bez efektu [Sinking]: zyskuje: [Sinking] i nakłada większą moc efektu [Sinking]
198. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Gloom, posiadane 2× Envy) — nazwa] 성탄절 장식된 뿔
   źródło: Passives.json :: dataList[id=1091411].name
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Gloom, posiadane 2× Envy) — opis] 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다 [Charge] 1 얻음\n\n적에게 침잠 위력을 부여하는 기본 공격 스킬 사용시 메인 타겟에게 [Sinking]이 없으면, [Sinking]을 5 얻고 해당 스킬 효과로 부여하는 [Sinking] 위력이 2배가 됨 (턴당 1회, 집중 전투면 부위로 취급)\n\n<style="highlight">자신의 체력이 35% 미만일 시, 기본 공격 스킬의 최종 위력 +1</style>
   źródło: Passives.json :: dataList[id=1091411].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge], [Sinking]
   znaczenie tagów: [Charge] = 충전 / Charge; [Sinking] = 침잠 / Sinking
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter\n\nWhen using a Base Attack Skill that inflicts [Sinking] Potency, if the main target does not have [Sinking], this unit gains 5 [Sinking] and doubles the amount of Sinking Potency the Skill applies (once per turn; in Focused Encounters, the Part)\n\n<style="highlight">At less than 35% HP, Base Attack Skills gain Final Power +1</style>
   PL: Za każde łącznie 10 pkt licznika efektu [Charge] zużytych w walce zyskuje: [Charge] 1\n\nPrzy użyciu podstawowej umiejętności ataku nakładającej moc Zatonięcia: jeśli główny cel nie ma efektu [Sinking], zyskuje: [Sinking] 5, a nakładana tą umiejętnością moc efektu [Sinking] się podwaja (1 raz na turę; w skupionej walce liczy się część)\n\n<style="highlight">Przy HP poniżej 35%: moc końcowa podstawowych umiejętności ataku +1</style>
200. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Gloom, posiadane 2× Envy) — podsumowanie] [Sinking]이 없는 적이면, [Sinking] 얻고 [Sinking] 위력 부여량 증가\n체력이 35% 미만이면, 최종 위력 +1
   źródło: Passives.json :: dataList[id=1091411].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: If enemy does not have [Sinking], gain [Sinking] and inflict more [Sinking] Potency\nAt less than 35% HP, Final Power +1
   PL: Wróg bez efektu [Sinking]: zyskuje: [Sinking] i nakłada większą moc efektu [Sinking]\nPrzy HP poniżej 35%: moc końcowa +1
201. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Gloom) — nazwa] 캐롤 속에 죽어가는 동료들
   źródło: Passives.json :: dataList[id=1091421].name
   limit: do 40 znaków
   EN: Carol of Dying Comrades
   PL: Kolęda konających towarzyszy
202. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Gloom) — opis] 정신력이 가장 낮은 아군 1명의 [Charge] 또는 특수 충전을 소모하고 적에게 [Sinking]을 부여하는 효과를 가진 스킬의 피해량 +10% (E.G.O 스킬 제외)
   źródło: Passives.json :: dataList[id=1091421].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [Charge], [Sinking], [TabExplain]
   znaczenie tagów: [Charge] = 충전 / Charge; [Sinking] = 침잠 / Sinking
   EN: 1 ally with the lowest SP: Skills that consume [Charge] or Unique Charge[TabExplain] and have effects that inflict [Sinking] against enemies deal +10% damage (except E.G.O Skills)
   PL: 1 sojusznik z najniższą Poczytalnością: obrażenia umiejętności, które zużywają efekt [Charge] lub specjalny Ładunek i nakładają efekt [Sinking] na wrogów, +10% (bez umiejętności E.G.O)
203. [Kwestia głosowa [get_10914_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=get_10914_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Kwestia głosowa [get_10914_1] (Identity Acquisition)] 잠… 깐만 기다려봐. 이것만 마저 달면 되니까…! 후, 됐다. 봐봐~ 이쁘지? …엥?! 지금 출동하라고?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=get_10914_1].dlg
   limit: do 160 znaków
   EN: Uh... Hang on a sec. I just have to top the tree, and... whew, it's done! Isn't it pretty? ... Huh?! We're setting off <i>now</i>?
   PL: Chwi… lę poczekaj. Jeszcze tylko to zawieszę…! Fuu, gotowe. Patrz~ Ładne? …Hę?! Mamy teraz wyruszać?
205. [Kwestia głosowa [lobby_morning_10914_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_morning_10914_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Kwestia głosowa [lobby_morning_10914_1] (Morning Greeting)] 오늘 같은 날은 아침 일찍 일어나야지~ 원래 어젯밤에 꾸며놓고 잤어야 했는데, 출동이다 훈련이다 해서 시간이 없었잖아?\n자, 이스는 저쪽부터 전구들 좀 붙여줘~
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_morning_10914_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Days like this, you've gotta be an early reindeer~ We were supposed to go to sleep <i>after</i> hanging up the Christmas balls, but with all the sorties and drills... There wasn't even a second to spare.\nHey, Ishy, you can start from there and hang the lights~
   PL: W taki dzień trzeba wstać wcześnie~ Właściwie mieliśmy wszystko przystroić wczoraj wieczorem przed snem, ale przez wyjazdy i ćwiczenia nie było czasu, nie?\nNo, Isiu, ty przyczep lampki od tamtej strony~
207. [Kwestia głosowa [lobby_noon_10914_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_noon_10914_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Kwestia głosowa [lobby_noon_10914_1] (Afternoon Greeting)] 점심에는 어마어마하게 큰 칠면조를 구울거라고~ 후… 이거, K사 쪽에서 개량된 완전 명품 품종인데, 엄청 비싸~ 가위바위보에서 진 게 내가 아니라서 다행이지, 후후.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_noon_10914_1].dlg
   limit: do 320 znaków
   EN: Brace your antlers, 'cause we're having the biggest damn turkey for lunch~ Whew, it's the latest gene-jazzed deluxe bird from K Corp., and it costs a whole paycheck~ Man, good thing I wasn't the one who lost that round of rock-paper-scissors. Heheh.
   PL: Na obiad upieczemy ogromniastego indyka~ Fuu… to ulepszona rasa z K Corp., absolutny luksus, strasznie drogi~ Całe szczęście, że to nie ja przegrałam w kamień, papier, nożyce, hi, hi.
209. [Kwestia głosowa [lobby_night_10914_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_night_10914_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Kwestia głosowa [lobby_night_10914_1] (Evening Greeting)] 아… 또 결국 이 모양이네… 오븐에 돌려 놓은 칠면조도 다 식을 거고… 장식은 다 뜯어서 버려야 하고…
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=lobby_night_10914_1].dlg
   limit: do 170 znaków
   EN: Ugh... Not this again... the turkey I put in the oven is gonna get cold... and now I'll have to peel off all the decos, too...
   PL: Ach… znowu to samo… Indyk w piekarniku całkiem wystygnie… a ozdoby trzeba będzie pozrywać i wyrzucić…
211. [Kwestia głosowa [smalltalk_10914_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Kwestia głosowa [smalltalk_10914_1] (Chatter #1)] 오늘은 와인 따야 하니까 뿔 아프다고 두통약 먹으면 안 된다니까? 어차피~ 이런 알약보단 맛있는 술 한 잔이 더 효과가 좋다구, 나 믿어. 알겠지?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_1].dlg
   limit: do 260 znaków
   EN: Sure, the antlers are killing me, but I'm not gonna take those painkillers 'cause today's the day I uncork that bottle! Believe me~ a nice glass of wine always works better than some stupid pill, okay?
   PL: Dzisiaj otwieramy wino, więc nie wolno brać tabletek od bólu głowy, nawet jak poroże boli, jasne? Zresztą~ kieliszek dobrego trunku działa lepiej niż takie pigułki, zaufaj mi. Dobra?
213. [Kwestia głosowa [smalltalk_10914_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_2].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Kwestia głosowa [smalltalk_10914_2] (Chatter #2)] 우리가 매번 팍팍하게 인상만 쓰고 돌아다니니까 다른 팀들이 우리랑 일하기 싫어하잖아~ 이번 기회에 다른 무리들이랑 다 같이 얘기도 하고, 밥도 먹고 그러면…!\n…인상 때문이 아니라… 이 뿔 레이저가 자기들 한테 튈까봐인 거라고…?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_2].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's 'cause we look all grumpy, that's why the other packs don't wanna team up with us~ Maybe we can use this chance to cozy up to the others and score a nice friendly dinner too...!\n... Oh, so it's not 'cause we're always so sour? They're just scared the mind whip'll zap them...?
   PL: Przez to, że ciągle łazimy z kwaśnymi minami, inne zespoły nie chcą z nami pracować~ Może przy tej okazji pogadamy ze wszystkimi Stadami, zjemy coś razem i…!\n…To nie przez miny… tylko boją się, że oberwą laserem z poroża…?
215. [Kwestia głosowa [smalltalk_10914_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_3].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Kwestia głosowa [smalltalk_10914_3] (Chatter #3)] 흐음, 이 전투복은 좀 벗고 있게 해주면 좋을텐데… 이런 부분에서 참 꽉 막힌 회사라니까. 뭐… 주황색이랑 빨간 망토랑 아주 안 어울리는 건 아닌 것 같긴 한데~
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_3].dlg
   limit: do 240 znaków
   EN: Mmgh, wish they'd let us ditch these battle suits and chill for a bit... This company's no joke with the rules. Well... guess orange and red capes sorta match the holiday mood, huh~
   PL: Hmm, fajnie by było, gdyby pozwolili zdjąć ten mundur bojowy… W takich sprawach ta firma jest strasznie sztywna. No… ale pomarańczowy i czerwona peleryna chyba nawet do siebie pasują~
217. [Kwestia głosowa [smalltalk_10914_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_4].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Kwestia głosowa [smalltalk_10914_4] (Post-Uptie Chat 1)] 하~ 진. 짜. 개판. 이네~ …열받아 죽겠는데 이 전구는 왜 자꾸 아까부터 반짝거려?! 익, 익! 어떻게 엉켰는지 빠지지도 않아?! 하… 일단 출동, 출동!
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_4].dlg
   limit: do 220 znaków
   EN: Hah~ What. A shit. Show. Why's this stupid bulb flickering now? It's pissing me off! Agh, ngh! How'd these wires get this tangled?! *sigh* Whatever, we gotta go! Mobilize!
   PL: Ha~ Co. Za. Bajzel~ …Jestem wściekła, a ta żarówka czemu od dłuższego czasu mruga?! Iii, iii! Jak to się poplątało, że nie chce zejść?! Ha… dobra, wymarsz, wymarsz!
219. [Kwestia głosowa [smalltalk_10914_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_5].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Kwestia głosowa [smalltalk_10914_5] (Post-Uptie Chat 2)] 하, 하하. 잘 됐지 뭐야? 피를 뒤집어 쓰니까 새빨개져서 코스튬 입을 필요도 없고. 내 머리에 매달린 걸 보니까 트리도 필요 없고. 이것 봐~ 헬멧도 빨갛게 빛나네? 성탄절 순록이 따로 없네. 하, 하하…
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=smalltalk_10914_5].dlg
   limit: do 370 znaków
   EN: Ha ha ha. Isn't that convenient? A quick shower with blood, and I don't even need to go out looking for a costume! And with this dangling from my head, we won't even need a tree! And would you look at that! My helmet's all red and glowy! I'm pretty much a holiday reindeer! Ha ha ha...
   PL: Ha, ha, ha. I dobrze, nie? Wystarczy oblać się krwią i już człowiek cały czerwony, kostium niepotrzebny. Patrząc na to, co mi wisi na głowie, choinka też niepotrzebna. Patrz~ Hełm też świeci na czerwono! Normalnie świąteczny renifer. Ha, ha, ha…
221. [Kwestia głosowa [neglect_10914_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=neglect_10914_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Kwestia głosowa [neglect_10914_1] (Idle)] 울면 안 돼~ 울면 안 돼~ 하아…
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=neglect_10914_1].dlg
   limit: do 120 znaków
   EN: Better not cry, better not cry~ Hah...
   PL: Lepiej nie płacz~ lepiej nie płacz~ Haa…
223. [Kwestia głosowa [gacksung_10914_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=gacksung_10914_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Kwestia głosowa [gacksung_10914_1] (Uptying)] …그래. 메리, 크리스마스. 이 은혜로운 밤에 나와서 일하고 있는 너희나, 우리들에게… 축복 같은 게 있기를.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=gacksung_10914_1].dlg
   limit: do 160 znaków
   EN: ... Yeah, Merry Christmas to us all. Let there be blessings or whatever to all the poor souls working the holy night away.
   PL: …No. Wesołych, Świąt. Niech wam, co wyszliście do roboty w tę błogosławioną noc, i nam… dostanie się choć trochę błogosławieństwa.
225. [Kwestia głosowa [formation_10914_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=formation_10914_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Kwestia głosowa [formation_10914_1] (Deployment)] 하… 응축전기파 집속 충전 대기 완료. 으으윽.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=formation_10914_1].dlg
   limit: do 120 znaków
   EN: Condensed electromagnetic wave focus, charged and ready. Ngh.
   PL: Ha… skupienie skondensowanej fali elektrycznej, ładunek gotowy. Uuugh.
227. [Kwestia głosowa [battleentry_10914_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battleentry_10914_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Kwestia głosowa [battleentry_10914_1] (Stage Entry)] 칠면조… 다 식겠네.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battleentry_10914_1].dlg
   limit: do 120 znaków
   EN: So it's gonna be cold turkey... for dinner, I mean.
   PL: Indyk… całkiem wystygnie.
229. [Kwestia głosowa [battle_select_10914_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_select_10914_1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Kwestia głosowa [battle_select_10914_1] (Viewed in Battle)] …하하. 저거 봐. 쟤들도 우리도 다들 반짝반짝 빛나네?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_select_10914_1].dlg
   limit: do 120 znaków
   EN: ... Ha ha. Would ya look at that. Everybody's twinkle-twinkle.
   PL: …Ha, ha. Patrz. I oni, i my, wszyscy tak ładnie mrugamy?
231. [Kwestia głosowa [battle_endcommand_10914_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_endcommand_10914_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Kwestia głosowa [battle_endcommand_10914_1] (Commencing Attack)] 왜 하필 오늘… 4무리 순록팀만… 그중에서도 우리 숙소만 이 작전에 투입되는거야…?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_endcommand_10914_1].dlg
   limit: do 180 znaków
   EN: Why's it gotta be today...? Why's it gotta be just the 4th Pack Reindeer, why's it gotta be <i>just</i> me and my roomies for this mission, huh...?
   PL: Czemu akurat dziś… tylko Zespół Reniferów 4. Stada… i to akurat nasza kwatera idzie na tę akcję…?
233. [Kwestia głosowa [battle_enemy_break_10914_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_enemy_break_10914_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Kwestia głosowa [battle_enemy_break_10914_1] (Enemy Stagger)] 하, 성탄절 장식색으로 알록달록하게 지져줄게.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_enemy_break_10914_1].dlg
   limit: do 120 znaków
   EN: Hah, I'll zap you in all the pretty colors. It's the Christmas special.
   PL: Ha, przysmażę cię na kolorowo, w barwach świątecznych ozdób.
235. [Kwestia głosowa [battle_break_10914_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_break_10914_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Kwestia głosowa [battle_break_10914_1] (Staggered)] 읏, 으윽…
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_break_10914_1].dlg
   limit: do 120 znaków
   EN: Ngh, nngh...
   PL: Ugh, uuugh…
237. [Kwestia głosowa [battle_kill_10914_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_kill_10914_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Kwestia głosowa [battle_kill_10914_1] (Enemy Killed)] 우리가 착한 아이였다면… 큭, 봐줬을 텐데. 그치?
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_kill_10914_1].dlg
   limit: do 130 znaków
   EN: Good kids on the nice list woulda gone easy on you... agh. Too bad we're on the naughty list, huh?
   PL: Gdybyśmy byli grzecznymi dziećmi… kh, darowałabym ci. Nie?
239. [Kwestia głosowa [battle_dead_10914_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_dead_10914_1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Kwestia głosowa [battle_dead_10914_1] (Death)] 진짜… 최악이네… 이러고 죽으면… 그냥 크리스마스 트리… 인데.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_dead_10914_1].dlg
   limit: do 120 znaków
   EN: This... is the worst... I'll be one... morbid Christmas tree...
   PL: Naprawdę… najgorzej… Jak tak zginę… to będę zwykłą choinką.
241. [Kwestia głosowa [choice_success_p_10914_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=choice_success_p_10914_2].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Kwestia głosowa [choice_success_p_10914_2] (Check Passed)] 정답! 자, 선물도 줄게!
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=choice_success_p_10914_2].dlg
   limit: do 120 znaków
   EN: Bingo! Here's a present for you!
   PL: Dobra odpowiedź! Masz, jeszcze prezent!
243. [Kwestia głosowa [choice_fail_n_10914_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=choice_fail_n_10914_1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Kwestia głosowa [choice_fail_n_10914_1] (Check Failed)] 꽝! …에휴. 나도 오늘은 꽝이야.
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=choice_fail_n_10914_1].dlg
   limit: do 120 znaków
   EN: Bzzt! ...Ugh. Yeah, today's not our day, huh?
   PL: Pudło! …Ech. Dzisiaj to ja też jestem jedno wielkie pudło.
245. [Kwestia głosowa [battle_clear_10914_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_clear_10914_1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Kwestia głosowa [battle_clear_10914_1] (Victory Cry)] 3… 2… 1… 올해 크리스마스 끝… 작전은 성공… 우리 팀 생존자는 둘인가…
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_clear_10914_1].dlg
   limit: do 150 znaków
   EN: 3... 2... 1... And with that, Christmas is officially yesterday... Mission accomplished... and our team's down to 2.
   PL: 3… 2… 1… Koniec tegorocznych Świąt… Akcja udana… z naszego zespołu przeżyły dwie osoby…
247. [Kwestia głosowa [battle_clear_ex_10914_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_clear_ex_10914_1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Kwestia głosowa [battle_clear_ex_10914_1] (Extra Conditions Fulfilled)] 오…? 생각보다 빨리 끝났는데? 너, 너희들 아직 안 피곤하지? 얼른 복귀하면 살짝 식은 건 다시 데워 먹으면 되니까…! 어, 얼른 돌아가자! 그래도 아직 크리스마스 끝나기까지 세 시간은 남았으니까!
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_clear_ex_10914_1].dlg
   limit: do 330 znaków
   EN: Ooh...? Hey, we wrapped that up ahead of schedule! Y-you guys aren't all tuckered out, right? Let's head back for the Christmas feast! We just gotta reheat 'em a little, y'know...! C'mon, move your butts! We still got, like, 3 hours' til Christmas ends!
   PL: Oo…? Skończyło się szybciej, niż myślałam? W-wy jeszcze nie jesteście zmęczeni, nie? Jak szybko wrócimy, to podgrzejemy, co trochę wystygło…! W-wracajmy szybko! Do końca Świąt zostały jeszcze trzy godziny!
249. [Kwestia głosowa [battle_defeat_10914_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_defeat_10914_1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Kwestia głosowa [battle_defeat_10914_1] (Defeat Wail)] 크…윽… 뿔이… 머리가 너무 아파… 아무도 안 남았어… 고요해… 다 죽었어… 설마… 우리팀 애들까지… 내가… 한 거야…?\n으, 으으…! 으아아아악!!!
   źródło: PersonalityVoiceDlg/Voice_Rodion_RCorp_10914.json :: dataList[id=battle_defeat_10914_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Agh... nngh... my antlers... my head... they hurt so much... They're all gone... it's so... silent... Everyone's dead... even the guys... on my team... Was I the one who...?\nAh... ahh...! Arrrgggh!!!
   PL: Kh… ugh… poroże… głowa tak strasznie boli… nikt nie został… cisza… wszyscy nie żyją… chyba nie… nawet nasi z zespołu… to ja… to zrobiłam…?\nU, uuu…! Aaaaaaa!!!

## [000] The Ring Fauvist Docent — Rodion — 약지 야수파 도슨트
- ID Tożsamości: `10915` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 71 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Bleed, Sinking

251. [Karta Tożsamości — tytuł] 약지 야수파\n도슨트
   źródło: Personalities.json :: dataList[id=10915].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Ring Fauvist\nDocent
   PL: Docent fowizmu\nSerdecznego Palca
252. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities.json :: dataList[id=10915].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities.json :: dataList[id=10915].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Karta Tożsamości — opis] 로쟈의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10915].desc
   limit: do 120 znaków
   EN: Rodion’s 15th Identity
   PL: Piętnasta Tożsamość Rodion
255. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 강렬한 덧칠
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=1].name ; dataList[id=1091501].levelList[level=2].name ; dataList[id=1091501].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Vehement Overpainting
   PL: Gwałtowne zamalowanie
256. [Umiejętność 1 (×3) (ulepszenie 1) — opis] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [IntenseColorsRodion]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante
   EN: If target has [IntenseColorsRodion], deal +20% damage
   PL: Jeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%
257. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
258. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091501].levelList[level=2].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
259. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1091501].levelList[level=2].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BearClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] Inflict 1 [BearClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [BearClawWoundAlly] 1
260. [Umiejętność 1 (×3) (ulepszenie 2) — opis] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n<style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IntenseColorsRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: If target has [IntenseColorsRodion], deal +20% damage\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)</style>
   PL: Jeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n<style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: moc końcowa +1 (maks. 2)</style>
261. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +5% (최대 15%)</style>\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, <style="highlight">합 위력 +1</style>, 최종 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IntenseColorsRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +5% damage for every type of negative effect on target (max 15%)</style>\nIf target has [IntenseColorsRodion], deal +20% damage\n[WhenUse] <style="highlight">Clash Power +1</style> and Final Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)
   PL: <style="highlight">Za każdy negatywny efekt celu: obrażenia +5% (maks. 15%)</style>\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: <style="highlight">siła starcia +1</style>, moc końcowa +1 (maks. 2)
262. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] <style="highlight">대상의 부정적인 효과가 4개 이상이면, 이 코인 재사용 (최대 1회)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">If target has 4+ types of negative effect, Reuse this Coin (max once)</style>
   PL: <style="highlight">Jeśli cel ma co najmniej 4 negatywne efekty: ponowne użycie tej monety (maks. 1 raz)</style>
263. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)<style="highlight"></style>
264. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091501].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BearClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [OnSucceedAttack] Inflict 1 [BearClawWoundAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [BearClawWoundAlly] 1<style="highlight"></style>
266. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 원색 표현
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].name ; dataList[id=1091502].levelList[level=2].name ; dataList[id=1091502].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Expression of Primary Colors
   PL: Wyraz barw podstawowych
267. [Umiejętność 2 (×2) (ulepszenie 1) — opis] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].desc
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
269. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1091502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 2 [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 2
272. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 6개 이상이면, [BoldBrushstrokesRodion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1091502].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] If target has 6+ types of negative effect, inflict 1 [BoldBrushstrokesRodion]
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej 6 negatywnych efektów, nakłada: [BoldBrushstrokesRodion] 1
273. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n<style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=2].desc
   (powtórzenie elementu 260 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] <style="highlight">3</style> 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] <style="highlight">3</style>
275. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +20% (최대 60%)</style>\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n<style="highlight">대상에게 찢긴 색채가 2종류 이상 있으면, 피해량 +20%</style>\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 대상의 부정적인 효과 2개당, 코인 위력 +1 (최대 3)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IntenseColorsRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +20% damage for every type of negative effect on target (max 60%)</style>\nIf target has [IntenseColorsRodion], deal +20% damage\n<style="highlight">If target has 2+ types of Mauled Color, deal +20% damage</style>\n[WhenUse] Final Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)\n<style="highlight">[WhenUse] Coin Power +1 for every 2 types of negative effects on target (max 3)</style>
   PL: <style="highlight">Za każdy negatywny efekt celu: obrażenia +20% (maks. 60%)</style>\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n<style="highlight">Jeśli cel ma co najmniej 2 rodzaje Rozdartej Barwy: obrażenia +20%</style>\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: moc końcowa +1 (maks. 2)\n<style="highlight">[WhenUse] Za każde 2 negatywne efekty celu: moc monety +1 (maks. 3)</style>
276. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 3 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 3 [EagleClawWoundAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 3<style="highlight"></style>
277. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 <style="highlight">5</style>개 이상이면, [BoldBrushstrokesRodion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091502].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] If target has <style="highlight">5</style>+ types of negative effect, inflict 1 [BoldBrushstrokesRodion]
   PL: [OnSucceedAttack] Jeśli cel ma co najmniej <style="highlight">5</style> negatywnych efektów, nakłada: [BoldBrushstrokesRodion] 1
278. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 야수파 - 포악한 전개
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].name ; dataList[id=1091503].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 50 znaków
   EN: Le Fauvisme - Déchaînement Brutal
   PL: Fowizm - Brutalne rozwinięcie
279. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n[BeforeUse] 대상의 부정적인 효과가 6개 이상이면,\n‘네 피부 아래 맥동하는 붉은 색감을 거칠게’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [IntenseColorsRodion], [BeforeUse], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: If target has [IntenseColorsRodion], deal +20% damage\n[BeforeUse] If target has 6+ types of negative effect, activate as "Burst Forth the Pulsing Crimson under Your Skin" (once per turn)\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)
   PL: Jeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n[BeforeUse] Jeśli cel ma co najmniej 6 negatywnych efektów,\naktywuje się jako ‘Wyrwij spod skóry pulsującą czerwień’ (1 raz na turę)\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)
280. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1091503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1091503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1091503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
283. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1091503].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1091503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 3 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1091503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 3 [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 3
286. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1091503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 282 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [BoldBrushstrokesRodion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] Inflict 1 [BoldBrushstrokesRodion]
   PL: [OnSucceedAttack] Nakłada: [BoldBrushstrokesRodion] 1
288. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +20% (최대 60%)</style>\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n[BeforeUse] 대상의 부정적인 효과가 6개 이상이면,\n‘네 피부 아래 맥동하는 붉은 색감을 거칠게’로 발동됨 (턴당 1회)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IntenseColorsRodion], [BeforeUse], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +20% damage for every type of negative effect on target (max 60%)</style>\nIf target has [IntenseColorsRodion], deal +20% damage\n[BeforeUse] If target has 6+ types of negative effect, activate as "Burst Forth the Pulsing Crimson under Your Skin" (once per turn)\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)
   PL: <style="highlight">Za każdy negatywny efekt celu: obrażenia +20% (maks. 60%)</style>\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n[BeforeUse] Jeśli cel ma co najmniej 6 negatywnych efektów,\naktywuje się jako ‘Wyrwij spod skóry pulsującą czerwień’ (1 raz na turę)\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)
289. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 대상의 부정적인 효과가 5개 이상이면, 다음 턴에 [BoldBrushstrokesRodion] 1 부여</style>
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: <style="highlight">[OnSucceedAttack] If target has 5+ types of negative effect, inflict 1 [BoldBrushstrokesRodion] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli cel ma co najmniej 5 negatywnych efektów, nakłada na następną turę: [BoldBrushstrokesRodion] 1</style>
290. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [BoldBrushstrokesRodion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091503].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] Inflict 1 [BoldBrushstrokesRodion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [BoldBrushstrokesRodion] 1<style="highlight"></style>
291. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 네 피부 아래 맥동하는 붉은 색감을 거칠게
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].name ; dataList[id=1091505].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 5 · monety: 4 (+3)
   limit: do 70 znaków
   EN: Burst Forth the Pulsing Crimson under Your Skin
   PL: Wyrwij spod skóry pulsującą czerwień
292. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WideAreaRampage]\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +40%\n[WhenUse] 메인 타겟의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [IntenseColorsRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [WideAreaRampage]\nIf target has [IntenseColorsRodion], deal +40% damage\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on the main target (max 2)
   PL: [WideAreaRampage]\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +40%\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] głównego celu: moc monety +1 (maks. 2)
293. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1091505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1091505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
295. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1091505].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1091505].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1091505].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 282 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1091505].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1091505].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1091505].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
301. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 4 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1091505].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 4 [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 4
302. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1091505].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1091505].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets of the attack
   PL: Ta moneta trafia wszystkie cele ataku
304. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1091505].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 282 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] [BoldBrushstrokesRodion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=3].coinlist[#3].coindescs[#3].desc ; dataList[id=1091505].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] Inflict 2 [BoldBrushstrokesRodion]
   PL: [OnSucceedAttack] Nakłada: [BoldBrushstrokesRodion] 2
306. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">대상의 부정적인 효과 1개당, 피해량 +15% (최대 90%)</style>\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +40%\n[WhenUse] 메인 타겟의 [Laceration]과 [Sinking]의 합 4당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-09.json :: dataList[id=1091505].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [IntenseColorsRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [WideAreaRampage]\n<style="highlight">Deal +15% damage for every type of negative effect on target (max 90%)</style>\nIf target has [IntenseColorsRodion], deal +40% damage\n[WhenUse] Coin Power +1 for every 4 ([Laceration] + [Sinking]) on the main target (max 2)
   PL: [WideAreaRampage]\n<style="highlight">Za każdy negatywny efekt celu: obrażenia +15% (maks. 90%)</style>\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +40%\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] głównego celu: moc monety +1 (maks. 2)
307. [Obrona (ulepszenia 1,3) — nazwa] 소재 다듬기
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].name ; dataList[id=1091504].levelList[level=3].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Trimming the Medium
   PL: Obróbka tworzywa
308. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [IntenseColorsRodion]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante
   EN: [DuelCounter]\nIf target has [IntenseColorsRodion], deal +20% damage
   PL: [DuelCounter]\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%
309. [Obrona (ulepszenia 1,3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091504].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
310. [Obrona (ulepszenia 1,3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BearClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091504].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Obrona (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 1 [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 1
313. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +20%\n<style="highlight">[BeforeUse] 자신에게 [TestWaitDocentRodion]이 없고, 대상의 부정적인 효과가 3개 이상이면, ‘크리틱’으로 발동됨\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=3].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [IntenseColorsRodion], [BeforeUse], [TestWaitDocentRodion], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [BeforeUse] = [사용전] / [Before Use]; [TestWaitDocentRodion] = 레플렉시옹 / Réflexion; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [DuelCounter]\nIf target has [IntenseColorsRodion], deal +20% damage\n<style="highlight">[BeforeUse] If this unit does not have [TestWaitDocentRodion] and if target has 3+ types of negative effect, activate as "Critique"\n[WhenUse] Final Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 2)</style>
   PL: [DuelCounter]\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +20%\n<style="highlight">[BeforeUse] Jeśli jednostka nie ma efektu [TestWaitDocentRodion], a cel ma co najmniej 3 negatywne efekty, aktywuje się jako ‘Krytyka’\n[WhenUse] Za każde 4 pkt sumy efektów [Laceration] i [Sinking] celu: moc końcowa +1 (maks. 2)</style>
314. [Obrona (ulepszenie 3) — moneta 1, efekt 3 — opis] <style="highlight">- 대상에게 이 효과가 없으면, 1 추가 부여</style>
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BearClawWoundAlly]
   znaczenie tagów: [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: <style="highlight">- If target does not have [BearClawWoundAlly], inflict 1 additional [BearClawWoundAlly]</style>
   PL: <style="highlight">- Jeśli cel nie ma tego efektu, nakłada dodatkowo 1</style>
315. [Obrona (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Obrona (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [EagleClawWoundAlly] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Inflict 1 [EagleClawWoundAlly]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [EagleClawWoundAlly] 1<style="highlight"></style>
317. [Obrona (ulepszenie 3) — moneta 2, efekt 3 — opis] <style="highlight">- 대상에게 이 효과가 없으면, 1 추가 부여</style>
   źródło: Skills_personality-09.json :: dataList[id=1091504].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EagleClawWoundAlly]
   znaczenie tagów: [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: <style="highlight">- If target does not have [EagleClawWoundAlly], inflict 1 additional [EagleClawWoundAlly]</style>
   PL: <style="highlight">- Jeśli cel nie ma tego efektu, nakłada dodatkowo 1</style>
318. [Obrona (ulepszenia 3–4) — nazwa] 크리틱
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].name ; dataList[id=1091506].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 5 · monety: 1 (+4)
   limit: do 40 znaków
   EN: Critique
   PL: Krytyka
319. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n대상의 부정적인 효과 1개당, 피해량 +8% (최대 40%)\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +30%\n[WhenUse] 대상에게 [IntenseColorsRodion]가 있으면, [ParryingResultUp] 2 얻음\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4 이상이면, 최종 위력 +3\n[EndSkillAll] [TestWaitDocentRodion] 2 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [IntenseColorsRodion], [WhenUse], [ParryingResultUp], [Laceration], [Sinking], [EndSkillAll], [TestWaitDocentRodion]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [EndSkillAll] = [스킬 종료시] / [Skill End]; [TestWaitDocentRodion] = 레플렉시옹 / Réflexion
   EN: [DuelCounter]\nDeal +8% damage for every type of negative effect on target (max 40%)\nIf target has [IntenseColorsRodion], deal +30% damage\n[WhenUse] If target has [IntenseColorsRodion], gain 2 [ParryingResultUp]\n[WhenUse] If target has 4+ ([Laceration] + [Sinking]), Final Power +3\n[EndSkillAll] Gain 2 [TestWaitDocentRodion]
   PL: [DuelCounter]\nZa każdy negatywny efekt celu: obrażenia +8% (maks. 40%)\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +30%\n[WhenUse] Jeśli cel ma efekt [IntenseColorsRodion], zyskuje: [ParryingResultUp] 2\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 4: moc końcowa +3\n[EndSkillAll] Zyskuje: [TestWaitDocentRodion] 2
320. [Obrona (ulepszenia 3–4) — moneta 1, efekt 1 — opis] 대상의 부정적인 효과 3개당, 이 코인 재사용 1회 (최대 2회)
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1091506].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Reuse this Coin once for every 3 types of negative effect on target (max 2 times)
   PL: Za każde 3 negatywne efekty celu: ponowne użycie tej monety 1 raz (maks. 2 razy)
321. [Obrona (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여 (스킬당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1091506].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration] (once per Skill)
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1 (1 raz na umiejętność)
322. [Obrona (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Sinking] 1 부여 (스킬당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1091506].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking] (once per Skill)
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1 (1 raz na umiejętność)
323. [Obrona (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [BearClawWoundAlly]와 [EagleClawWoundAlly] 중 무작위로 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=1091506].levelList[level=4].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BearClawWoundAlly], [EagleClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]
   EN: [OnSucceedAttack] Randomly inflict 1 [BearClawWoundAlly] or 1 [EagleClawWoundAlly]
   PL: [OnSucceedAttack] Nakłada losowo 1 z efektów: [BearClawWoundAlly] lub [EagleClawWoundAlly]
324. [Obrona (ulepszenia 3–4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 이 코인이 3번째 사용하는 코인이면, [BoldBrushstrokesRodion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=1091506].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoldBrushstrokesRodion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: [OnSucceedAttack] If this Coin is the 3rd Coin used, inflict 1 [BoldBrushstrokesRodion]
   PL: [OnSucceedAttack] Jeśli to 3. moneta w użyciu, nakłada: [BoldBrushstrokesRodion] 1
325. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n대상의 부정적인 효과 1개당, 피해량 <style="highlight">+10%</style> (최대 40%)\n대상에게 [IntenseColorsRodion]가 있으면, 피해량 +30%\n[WhenUse] 대상에게 [IntenseColorsRodion]가 있으면, [ParryingResultUp] 2 얻음\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4 이상이면, 최종 위력 +3\n<style="highlight">[WhenUse] 대상의 부정적인 효과 2개당, 합 위력 +2 (최대 6)</style>\n[EndSkillAll] [TestWaitDocentRodion] 2 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091506].levelList[level=4].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [IntenseColorsRodion], [WhenUse], [ParryingResultUp], [Laceration], [Sinking], [EndSkillAll], [TestWaitDocentRodion]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [WhenUse] = [사용시] / [On Use]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [EndSkillAll] = [스킬 종료시] / [Skill End]; [TestWaitDocentRodion] = 레플렉시옹 / Réflexion
   EN: [DuelCounter]\nDeal <style="highlight">+10%</style> damage for every type of negative effect on target (max 40%)\nIf target has [IntenseColorsRodion], deal +30% damage\n[WhenUse] If target has [IntenseColorsRodion], gain 2 [ParryingResultUp]\n[WhenUse] If target has 4+ ([Laceration] + [Sinking]), Final Power +3\n<style="highlight">[WhenUse] Clash Power +2 for every 2 types of negative effect on target (max 6)</style>\n[EndSkillAll] Gain 2 [TestWaitDocentRodion]
   PL: [DuelCounter]\nZa każdy negatywny efekt celu: obrażenia <style="highlight">+10%</style> (maks. 40%)\nJeśli cel ma efekt [IntenseColorsRodion]: obrażenia +30%\n[WhenUse] Jeśli cel ma efekt [IntenseColorsRodion], zyskuje: [ParryingResultUp] 2\n[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi co najmniej 4: moc końcowa +3\n<style="highlight">[WhenUse] Za każde 2 negatywne efekty celu: siła starcia +2 (maks. 6)</style>\n[EndSkillAll] Zyskuje: [TestWaitDocentRodion] 2
326. [Pasywka bojowa (od ulepszenia 1) — nazwa] 지도 편달
   źródło: Passives.json :: dataList[id=1091502].name
   limit: do 40 znaków
   EN: Mentorship
   PL: Opieka mentorska
327. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작시 (전장에 있는 스튜던트 인격 수)만큼 [ThankyouDocentRodion]를 얻음 (전투당 1회)\n\n턴 시작 시 무작위 약지 스튜던트 인격 2명에게 [AttackUp]나 [DefenseUp] 효과를 (전장에 있는 스튜던트 인격 수)만큼 무작위로 부여 (전투당 1회, 최대 부여량 2개, 야수파 스튜던트 우선 적용)
   źródło: Passives.json :: dataList[id=1091502].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [ThankyouDocentRodion], [AttackUp], [DefenseUp]
   znaczenie tagów: [ThankyouDocentRodion] = 경의 / L'Hommage; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Turn Start: Gain [ThankyouDocentRodion] equal to the number of The Ring Student Identities on the field (once per Encounter)\n\nTurn Start: Randomly apply (# of The Ring Student Identities on the field) [AttackUp] or [DefenseUp] to any 2 of The Ring Student Identities (max 2, once per Encounter. Prioritizes The Ring Fauvist Students)
   PL: Na początku tury zyskuje: [ThankyouDocentRodion] w liczbie równej liczbie Tożsamości Studentów na polu walki (1 raz na walkę)\n\nNa początku tury nakłada na 2 losowe Tożsamości Studentów Serdecznego Palca losowo efekty [AttackUp] lub [DefenseUp], tyle razy, ile Tożsamości Studentów jest na polu walki (1 raz na walkę, maks. 2; najpierw Studenci fowizmu)
328. [Pasywka bojowa (od ulepszenia 1) — nazwa] 야수파 - 야성적인 색채
   źródło: Passives.json :: dataList[id=1091503].name
   limit: do 50 znaków
   EN: Le Fauvisme - Couleurs Sauvages
   PL: Fowizm - Dzikie barwy
329. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 종료 시 [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion]를 전부 보유한 적에게 다음 턴에 [IntenseColorsRodion] 1 부여\n- 대상이 보유한 [BearClawWoundAlly], [EagleClawWoundAlly]가 각각 3/6/9 이상이면, 대신 [IntenseColorsRodion] 2/3/4 부여 (수치가 더 적은 쪽을 기준으로 함)\n\n다음 조건 중 1개를 만족했으면, 턴 종료 시 [FaubismWolfMaskRodion] 1 얻음\n- [IntenseColorsRodion] 3회 부여 시 (턴당 1회로 판정)\n- ‘크리틱’ 2회 스킬 종료 시\n- ‘네 피부 아래 맥동하는 붉은 색감을 거칠게’ 스킬 종료 시
   źródło: Passives.json :: dataList[id=1091503].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n, [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion], [IntenseColorsRodion], [FaubismWolfMaskRodion]
   znaczenie tagów: [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie; [IntenseColorsRodion] = 강렬한 색채 / Palette Vibrante; [FaubismWolfMaskRodion] = 야수파 - 마스크 드 루 / Le Fauvisme - Masque de Loup
   EN: Combat End: Inflict 1 [IntenseColorsRodion] next turn to enemies that have [BearClawWoundAlly], [EagleClawWoundAlly], and [BoldBrushstrokesRodion] simultaneously\n- If target has 3+/6+/9+ [BearClawWoundAlly] and [EagleClawWoundAlly] each, inflict 2/3/4 [IntenseColorsRodion] instead (amount inflicted is based on the effect that has the least Stack)\n\nTurn End: Gain 1 [FaubismWolfMaskRodion] if any 1 of the following conditions is met\n- Inflicted [IntenseColorsRodion] 3 times (counts as once per turn regardless of the number of times inflicted during combat)\n- Used "Critique" 2 times\n- Used "Burst Forth the Pulsing Crimson under Your Skin"
   PL: Na koniec walki nakłada na następną turę na wrogów z efektami: [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion] (wszystkimi naraz): [IntenseColorsRodion] 1\n- Jeśli [BearClawWoundAlly] i [EagleClawWoundAlly] celu wynoszą po 3/6/9 lub więcej, zamiast tego nakłada: [IntenseColorsRodion] 2/3/4 (liczy się mniejsza wartość)\n\nPo spełnieniu jednego z warunków na koniec tury zyskuje: [FaubismWolfMaskRodion] 1\n- Po 3. nałożeniu efektu [IntenseColorsRodion] (liczone raz na turę)\n- Po zakończeniu umiejętności ‘Krytyka’ po raz 2.\n- Po zakończeniu umiejętności ‘Wyrwij spod skóry pulsującą czerwień’
330. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Lust) — nazwa] 여기서는 조금 더 거칠게…!
   źródło: Passives.json :: dataList[id=1091501].name
   limit: do 60 znaków
   EN: Needs a Rougher Touch for this Part...!
   PL: Tu trzeba trochę ostrzej…!
331. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Lust) — opis] [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion] 부여량 +1
   źródło: Passives.json :: dataList[id=1091501].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion]
   znaczenie tagów: [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [EagleClawWoundAlly] = 찢긴 색채 [블뢰] / Mauled Color [Bleu]; [BoldBrushstrokesRodion] = 과감한 터치 / Touche Hardie
   EN: Inflict +1 more [BearClawWoundAlly], [EagleClawWoundAlly], and [BoldBrushstrokesRodion]
   PL: Nakładane: [BearClawWoundAlly], [EagleClawWoundAlly], [BoldBrushstrokesRodion] +1
332. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — nazwa] 부서지진 않게 조심조심…
   źródło: Passives.json :: dataList[id=1091521].name
   limit: do 50 znaków
   EN: Nice and Slow, Don't Let It Break...
   PL: Powoli, żeby nie pękło…
333. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — opis] 편성 순서가 가장 빠른 인격에게 아래 효과 적용\n- 색욕 공명 수가 홀수면, [Laceration] 위력 부여량 +1\n- 색욕 공명 수가 짝수면, [Sinking] 위력 부여량 +1\n- 해당 인격이 약지 소속 인격이면, 전투 시작시 [AttackUp] 1 또는 [DefenseUp] 1을 얻음
   źródło: Passives.json :: dataList[id=1091521].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Sinking], [AttackUp], [DefenseUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Apply the following effects to the Identity with the earliest Deployment order:\n- If Lust Reson. is of an odd number, inflict +1 more [Laceration] Potency\n- If Lust Reson. is of an even number, inflict +1 more [Sinking] Potency\n- If the said Identity is in The Ring faction, it gains 1 [AttackUp] or 1 [DefenseUp] at Combat Start
   PL: Na Tożsamość o najwcześniejszej pozycji w składzie działa:\n- Przy nieparzystym rezonansie Żądzy nakładana moc efektu [Laceration] +1\n- Przy parzystym rezonansie Żądzy nakładana moc efektu [Sinking] +1\n- Jeśli ta Tożsamość należy do Serdecznego Palca, na początku walki zyskuje: [AttackUp] 1 lub [DefenseUp] 1
334. [Kwestia głosowa [get_10915_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=get_10915_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [get_10915_1] (Identity Acquisition)] 거칠고 야만적이라고 할 땐 언제고, 왜들 이렇게 눈을 못 떼? 반하기라도 한 것처럼.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=get_10915_1].dlg
   limit: do 210 znaków
   EN: I distinctly remember you people calling my work "unrefined," "savage"... So why are ya having trouble looking away now? Look at you—it's like you're in love.
   PL: A kto mówił, że to toporne i barbarzyńskie? To czemu nie możecie oderwać oczu? Jakbyście się zakochali.
336. [Kwestia głosowa [lobby_morning_10915_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_morning_10915_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [lobby_morning_10915_1] (Morning Greeting)] 으으~ 아침부터 책 보는 건 여전히 체질에 안 맞다니까~ 그래도 어쩌겠어. 요즘 예술한다고 약지에 들어오는 애들이 좀 무서워? 공부 안 하고 게으르게 굴다간 금새 스튜던트한테 잡아먹힌다구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_morning_10915_1].dlg
   limit: do 320 znaków
   EN: Ugh~ My body says a hard "no" to starting the day with books~ But hey, what can I do about it? Newbies these days are coming in with real sharp elbows. Slack off and skip studying, and before ya know it, these Students'll be eating you for breakfast.
   PL: Uuu~ Czytanie książek od rana dalej mi nie służy~ Ale co zrobić. Dzieciaki, które teraz przychodzą do Serdecznego Palca robić sztukę, są trochę straszne, wiesz? Jak się nie będziesz uczyć i będziesz się lenić, Studenci zjedzą cię w mig.
338. [Kwestia głosowa [lobby_noon_10915_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_noon_10915_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [lobby_noon_10915_1] (Afternoon Greeting)] 저번에 뿔이랑 발굽만 소재로 분리한 뿔소 아직 남아있지? 그럼 남은 부위 중에 혀 몇개만 가져와줄래?\n얼마 전에 23구에 있는 갤러리에 갔을 때 들은 소문이 있는데, 뿔소 혀로 만든 샌드위치가 그렇게 별미라더라? 그래서 한번 만들어보려구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_noon_10915_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That ceratotaurus from before—the one we de-horned and de-hooved for that project—it's still there, right? Can you get me a few tongues from what's left?\nHeard something interesting when I visited District 23's gallery last time. Apparently, ceratotaurus tongues are great for sandwich fillings. Thought I'd try making one for myself!
   PL: Został jeszcze ten rogobyk, od którego oddzieliliśmy na materiał tylko rogi i kopyta? To przyniesiesz mi parę języków z tego, co zostało?\nNiedawno, jak byłam w galerii w Dystrykcie 23, usłyszałam plotkę, że kanapka z języka rogobyka to prawdziwy przysmak. To chcę taką zrobić.
340. [Kwestia głosowa [lobby_night_10915_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_night_10915_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [lobby_night_10915_1] (Evening Greeting)] 한밤중의 늑대 울음소리 들어본 적 있어? 아래로 짙게 깔리면서도, 온 신경을 건드리는 그 안개 같은 떨림. 후훗. 내가 다듬고 덧칠할 최고의 야수가 뭘지 듣자마자 딱 감이 오더라구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=lobby_night_10915_1].dlg
   limit: do 340 znaków
   EN: Ever heard a wolf howl in the middle of the night? That low, heavy hum, brushing against every nerve fiber like fog creeping under your skin... *chuckle* The moment I heard it, I knew. That was it—I knew exactly the perfect beast I wanted to reshape and paint over.
   PL: Słyszałeś kiedyś wycie wilka w środku nocy? To drżenie jak mgła, ciężko ścielące się przy ziemi, a jednocześnie szarpiące każdy nerw. Hi, hi. Jak tylko je usłyszałam, od razu wiedziałam, jaka bestia będzie najlepsza do obrabiania i zamalowywania.
342. [Kwestia głosowa [smalltalk_10915_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [smalltalk_10915_1] (Chatter #1)] 짜잔! 어때? 작품명 '죽은 호수'. 대호수 안에 살아가는 서로 다른 고래들의 가죽을 이어 붙여 대호수의 텍스쳐로 만들어낸 자신작이야!\n후훗. 너무 잘 만들어서 VIP 경매에 출품되는 거 아닌가 몰라? 어쩌면 비엔날레에 전시할 수 있을지도…
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ta-da! Whaddaya think? "Artwork: Dead Lake". With the Great Lake's patchwork texture as my inspiration, I took the hides of different Whales from the lake and stitched them together. Call it my signature piece!\nHehe... It might even be good enough for a VIP auction, who knows? Or maybe even a pedestal of its own at the Biennale...
   PL: Tadam! I jak? Tytuł dzieła: ‘Martwe Jezioro’. Moja duma: zszyłam skóry różnych wielorybów, które żyją w Wielkim Jeziorze, i zrobiłam z nich fakturę Wielkiego Jeziora!\nHi, hi. Wyszło tak dobrze, że może trafi na aukcję VIP? A może nawet wystawią je na biennale…
344. [Kwestia głosowa [smalltalk_10915_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_2].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [smalltalk_10915_2] (Chatter #2)] 그 무시무시한 곰을 처음 봤을 때부터 이 팔만큼은 꼭 갖고 싶었어. 탄력 넘치는 근섬유, 뻣뻣한 털, 그리고 부러지지 않는 발톱까지! 조금만 다른 생물로 꿰매어주면, 대담한 작품이 될 수 있을 거라 생각했거든. 결과는 당연히…? 잭팟이었지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_2].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The moment I saw that monster of a bear, I realized this arm had to be mine. Check it out: the springy tension in the muscle fibers, the coarse, stiff fur, and these unbreakable claws!\nI thought it'd be a bold, creative attempt to stitch and mesh this part with another creature that had a slightly different twist. The result? Jackpot, of course!
   PL: Od kiedy pierwszy raz zobaczyłam tego strasznego niedźwiedzia, musiałam mieć to ramię. Sprężyste włókna mięśni, sztywna sierść i jeszcze niełamliwe pazury!\nPomyślałam, że jak zszyję je z trochę innym stworzeniem, wyjdzie z tego odważne dzieło. Wynik był oczywiście…? Jackpot.
346. [Kwestia głosowa [smalltalk_10915_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_3].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [smalltalk_10915_3] (Chatter #3)] 아쉽네… 이렇게 제출하면 난 D+밖에 못줘.\n단번에 시선을 끌어당길 수 있을 만큼 강렬하고, 포악하게. 그럴 수 없다면 관람자 목덜미라도 잡아채서 인상에 남겨야 되는 게 야수파의 예술이잖아? 이런 어중간한 예술 하고 싶은 거면 얼른 다른 사조 알아보라구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_3].dlg
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hmm... yeah, no. Turn this in as is, and the best I can give you is a D+.\nArt's supposed to be ferocious, vicious—enough to seize attention with just a single glimpse. Still too basic to do that? Then at least try something that drags the spectators in by the collar—give them an impression of a lifetime. That's what Fauvism's all about, you know this! If you'd rather create some half-hearted nonsense like this, go join another school.
   PL: Szkoda… Jak to oddasz, dostaniesz ode mnie najwyżej D+.\nNa tyle mocno i drapieżnie, żeby jednym spojrzeniem przykuć wzrok. A jak się nie da, to chociaż złapać widza za kark i zapaść mu w pamięć: na tym polega sztuka fowizmu, nie? Jak chcesz robić taką połowiczną sztukę, to szybko poszukaj sobie innego nurtu.
348. [Kwestia głosowa [smalltalk_10915_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_4].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [smalltalk_10915_4] (Post-Uptie Chat 1)] 작품을 보다 못 견뎌서 뇌를 씻어내는 가짜 관람자는 필요 없어. 이왕 봤으면, 그 감상은 평생 흉져 남아야지… 강렬한 감상이야 말로 너희 같은 평범한 사람들이 할 수 있는 유일한 야수적 터치가 아니겠어?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_4].dlg
   limit: do 400 znaków
   EN: I've got no use for sham spectators who panic and rinse their brains clean because they can't stomach the tableau. If you've already breathed in the sight, then let it dig a scar in your sensibilities for life. That raw, visceral affect—that's the only fauve touch laypeople like you can add to art, isn't it?
   PL: Nie potrzebuję fałszywych widzów, którzy nie wytrzymują widoku dzieła i płuczą sobie mózg. Skoro już zobaczyliście, wrażenie powinno zostać na całe życie jak blizna… Mocne wrażenie to przecież jedyny dziki dotyk, na jaki stać zwykłych ludzi jak wy, nie?
350. [Kwestia głosowa [smalltalk_10915_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_5].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Kwestia głosowa [smalltalk_10915_5] (Post-Uptie Chat 2)] 예술, 뭐 그런 게 돈이 되나 싶어서 관심사에 안 둘 때도 있었지. 그런데… 우연히 맡아버렸지 뭐야? 숨막힐 정도로 짙은 짐승 비린내 사이에서 나는… 돈냄새를 말야.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=smalltalk_10915_5].dlg
   limit: do 280 znaków
   EN: I never gave much of a hoot about art 'cuz I thought it was a pauper's passion. Then one day... yup, I caught a whiff. There it was, drowned out under all that musky stink of beasts... the amazing perfume of cash.
   PL: Był czas, kiedy w ogóle mnie nie interesowało, bo nie wierzyłam, że na sztuce, czy czymś takim, da się zarobić. Ale… przypadkiem poczułam, wiesz? Wśród tego duszącego, gęstego zwierzęcego odoru… zapach pieniędzy.
352. [Kwestia głosowa [neglect_10915_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=neglect_10915_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Kwestia głosowa [neglect_10915_1] (Idle)] 뭐야. 그쪽에서 쳐다보고 있는 거였어? 난 또. 요즘 자꾸 복도를 알짱거리는 그 퍼런 헬멧들이 초대장도 없이 들어온 줄 알았잖아~
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=neglect_10915_1].dlg
   limit: do 160 znaków
   EN: Hello? So it was you staring? Almost thought you were one of those blue-helmet pests sneaking around the Corridor uninvited.
   PL: Co jest? To ty się tam gapiłeś? A ja myślałam, że to te niebieskie hełmy, co ostatnio ciągle szwendają się po Korytarzu, wlazły bez zaproszenia~
354. [Kwestia głosowa [gacksung_10915_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=gacksung_10915_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Kwestia głosowa [gacksung_10915_1] (Uptying)] 이 소리 들려? 서로 다른 생물의 뼈마디가 맞물리는 이 맹렬한 선율… 고작 힘줄 몇 가닥 당겼을 뿐인데도, 구조적으로 비틀림 하나 없이 착착…\n잠깐. 내 설명을 듣는 체도 안하고 도망치려구? 듣기 싫다면… 그 신체를 긁어서라도 잊지 못할 감상을 새겨줄 수밖에.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=gacksung_10915_1].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hear that? That's the feral melody of bones, all taken from different creatures, finally locking together. There—just a few tendons tugged, and it all clicks right into place, clean and snug...\nHey, wait up. Are ya not even gonna pretend to hear me out before making a break for it? Well, if you don't wanna... Guess I'll just have to carve it into your bones instead. That tends to leave an unforgettable <i>impression</i>.
   PL: Słyszysz to? Ta zażarta melodia zazębiających się kości różnych stworzeń… Pociągnęłam tylko za parę ścięgien, a wszystko układa się strukturalnie bez jednego wypaczenia, raz-dwa…\nChwila. Uciekacie, nawet nie udając, że słuchacie objaśnienia? Jak nie chcecie słuchać… to nie mam wyjścia, wydrapię wam niezapomniane wrażenie nawet na ciele.
356. [Kwestia głosowa [formation_10915_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=formation_10915_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Kwestia głosowa [formation_10915_1] (Deployment)] 내 작품. 또 보고 싶었나봐?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=formation_10915_1].dlg
   limit: do 120 znaków
   EN: Back for another look? Knew you'd pine for my work.
   PL: Moje dzieło. Znowu chciałeś je zobaczyć?
358. [Kwestia głosowa [battleentry_10915_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battleentry_10915_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Kwestia głosowa [battleentry_10915_1] (Stage Entry)] 저 살점을 찢으면, 더 붉게 칠해지겠지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battleentry_10915_1].dlg
   limit: do 120 znaków
   EN: Let's tear open some flesh and get more red into the mix.
   PL: Jak rozedrę to mięso, będzie jeszcze czerwieniej.
360. [Kwestia głosowa [battle_select_10915_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_select_10915_1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Kwestia głosowa [battle_select_10915_1] (Viewed in Battle)] 자꾸 보면 닳는다~?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_select_10915_1].dlg
   limit: do 120 znaków
   EN: Careful. You're undressing the artwork with your eyes.
   PL: Od patrzenia się zetrze~?
362. [Kwestia głosowa [battle_endcommand_10915_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_endcommand_10915_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Kwestia głosowa [battle_endcommand_10915_1] (Commencing Attack)] 어디에서도 볼 수 없을 색채로.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_endcommand_10915_1].dlg
   limit: do 120 znaków
   EN: With a palette of colors out of this world.
   PL: Barwami, jakich nigdzie nie zobaczysz.
364. [Kwestia głosowa [battle_enemy_break_10915_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_enemy_break_10915_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Kwestia głosowa [battle_enemy_break_10915_1] (Enemy Stagger)] 왜? 좀 긁혔어?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_enemy_break_10915_1].dlg
   limit: do 120 znaków
   EN: What's wrong? Did my claws get under your skin?
   PL: Co? Trochę cię podrapało?
366. [Kwestia głosowa [battle_break_10915_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_break_10915_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Kwestia głosowa [battle_break_10915_1] (Staggered)] 이번 소재는 보기보다 사납네?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_break_10915_1].dlg
   limit: do 120 znaków
   EN: Hmm. This material's got more bite than it looks.
   PL: Ten materiał jest drapieżniejszy, niż wygląda?
368. [Kwestia głosowa [battle_kill_10915_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_kill_10915_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Kwestia głosowa [battle_kill_10915_1] (Enemy Killed)] 아듀(Adieu).
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_kill_10915_1].dlg
   limit: do 120 znaków
   EN: Adieu.
   PL: Adieu.
370. [Kwestia głosowa [battle_dead_10915_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_dead_10915_1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Kwestia głosowa [battle_dead_10915_1] (Death)] 하. 벌써부터 작품에… 프리미엄 붙일 생각 없었는데…
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_dead_10915_1].dlg
   limit: do 120 znaków
   EN: Hah... Wasn't planning... on marking up my stuff... with a posthumous premium this soon.
   PL: Ha. Nie zamierzałam jeszcze… doliczać do dzieł premii pośmiertnej…
372. [Kwestia głosowa [choice_success_p_10915_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=choice_success_p_10915_2].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
373. [Kwestia głosowa [choice_success_p_10915_2] (Check Passed)] 후훗. 봤지? 내 터치가 살짝 들어간 것만으로도 때깔이 완전 달라진다구~
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=choice_success_p_10915_2].dlg
   limit: do 120 znaków
   EN: *chuckle* See that? Just a little touch from me and the tableau pops out with an extra kick~
   PL: Hi, hi. Widziałeś? Wystarczy odrobina mojego dotyku i od razu wygląda zupełnie inaczej~
374. [Kwestia głosowa [choice_fail_n_10915_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=choice_fail_n_10915_1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Kwestia głosowa [choice_fail_n_10915_1] (Check Failed)] 여기서는 조금 더 거칠게… 으엑! 부서졌잖아!
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=choice_fail_n_10915_1].dlg
   limit: do 120 znaków
   EN: Needs a rougher touch for this part... Eeep! It broke!
   PL: Tu trochę bardziej drapieżnie… Fuj! Pękło!
376. [Kwestia głosowa [battle_clear_10915_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_clear_10915_1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Kwestia głosowa [battle_clear_10915_1] (Victory Cry)] 뭐야뭐야? 생각보다 잔뜩 물어왔네? 요 기술은… 쓸만할 것 같으니까 가져가고, 이건… 무기로 쓰기엔 괜찮으니까 일단 챙길까? 후훗, 이만하면 됐어. 나머지 범작들은 적당히 폐기하고 돌아가자구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_clear_10915_1].dlg
   limit: do 330 znaków
   EN: Oh, wow! That's a way bigger haul than I expected. This technique... yeah, it looks useful—I'll keep that. I'll take this one too, it's got some potential as a weapon. Heh, that makes the cut. Time to head back! Just ditch the rest of these mediocre pieces.
   PL: Co jest, co jest? Naznosiliście więcej, niż myślałam? Ta technika… chyba się przyda, to ją wezmę, a to… jako broń ujdzie, to może na razie zabiorę? Hi, hi, to wystarczy. Resztę przeciętniaków wyrzućcie jakoś i wracamy.
378. [Kwestia głosowa [battle_clear_ex_10915_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_clear_ex_10915_1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Kwestia głosowa [battle_clear_ex_10915_1] (Extra Conditions Fulfilled)] …이 날카롭고 거친 궤적, 뜯겨나간 실처럼 엉망진창으로 도려내진 이 흉터들. 설마 거미집이 성공한 거야?\n잠깐! 그럼 이럴 때가 아니지… 돌아가서 마에스트로 씨에게 말해줘야해. 이 복도 어딘가에… 모든 손가락이 탐낼 만한 걸작이 있다는 걸.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_clear_ex_10915_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rough, jagged arc... and scars like threads ripped loose from a seam. Hang on, does that mean the House of Spiders actually did it?\nOkay, this isn't the time to be loitering here... The Maestro needs to hear this. Somewhere in this Corridor... there's a magnum opus that every Finger'll be drooling to get their hands on.
   PL: …Ta ostra, toporna trajektoria, te blizny wykrojone byle jak, jak wyrwane nici. Czyżby Domowi Pająków się udało?\nChwila! To nie czas na to… Trzeba wrócić i powiedzieć pani Maestro. Że gdzieś w tym Korytarzu… jest arcydzieło, którego pożądają wszystkie Palce.
380. [Kwestia głosowa [battle_defeat_10915_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_defeat_10915_1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Kwestia głosowa [battle_defeat_10915_1] (Defeat Wail)] 메르드(merde)! 말도 안돼! 아무리 신체파라고 해도, 마에스트로의 갤러리에 전시된 게 고작 이런 양산품이라니…\n빈손으로 돌아가긴 좀 아쉬운데… 아…! 쓸만한 도구라도 찾아볼까? 사연 붙을 만한 건 좀 노멀해도 챙기고.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Rings_10915.json :: dataList[id=battle_defeat_10915_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Merde! This doesn't make any sense! I know Corporism's washed-up, but how could a Maestro's gallery be filled with mass-produced trash...?\nGoing back empty-handed's kinda lame, though... Ah! I should probably pick up some usable tools at least. Mediocre ones too, if we can attach some kinda story to tug at the heartstrings.
   PL: Merde! Niemożliwe! Nawet jak na korporystów, w galerii Maestra wystawiać takie masówki…\nTrochę szkoda wracać z pustymi rękami… Ach…! Może poszukam chociaż przydatnych narzędzi? Takie, do których da się dorobić historię, wezmę, nawet jak są trochę zwyczajne.

## [000] The House of Spiders: The Thumb Nursefather — Rodion — 거미집 엄지 아비
- ID Tożsamości: `10916` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 66 · szybkość: 4–5 / 4–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Burn, Tremor

382. [Karta Tożsamości — tytuł] 거미집\n엄지 아비
   źródło: Personalities.json :: dataList[id=10916].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Thumb Nursefather
   PL: Dom Pająków:\nOjciec Kciuka
383. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities.json :: dataList[id=10916].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities.json :: dataList[id=10916].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Karta Tożsamości — opis] 로쟈의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10916].desc
   limit: do 120 znaków
   EN: Rodion’s 16th Identity
   PL: Szesnasta Tożsamość Rodion
386. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 콜피 디 탈리오
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].name ; dataList[id=1091601].levelList[level=2].name ; dataList[id=1091601].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Colpi di Taglio
   PL: Colpi di Taglio
387. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 10%)
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 10%)
   PL: [WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)
388. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
389. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091601].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1091601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
390. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
391. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091601].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1091601].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
392. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1</style>\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 10%)
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: <style="highlight">[WhenUse] At 6+ [Breath], Final Power +1</style>\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 10%)
   PL: <style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1</style>\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)
393. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 10%)
   źródło: Skills_personality-09.json :: dataList[id=1091601].levelList[level=4].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [Vibration], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] At 6+ [Breath], Final Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 10%)
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 10%)
394. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 기꺼이 이 탄환으로 꿰뚫어주지
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].name ; dataList[id=1091602].levelList[level=2].name ; dataList[id=1091602].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: I'll Gladly Blast a Hole Through Ya
   PL: Z przyjemnością przestrzelę cię na wylot
395. [Umiejętność 2 (×2) (ulepszenie 1) — opis] 턴 시작 시 [AccelBullet]이 없다면, ‘세치오나투라 디 체르보’로 변경됨\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [AccelBullet], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: Turn Start: If this unit does not have [AccelBullet], activate as "Sezionatura di Cervo"\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: Jeśli na początku tury jednostka nie ma efektu [AccelBullet], zmienia się w ‘Sezionatura di Cervo’\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
396. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [AccelBullet] 1 소모
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccelBullet]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round
   EN: Spend 1 [AccelBullet]
   PL: Zużywa: [AccelBullet] 1
397. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091602].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1091602].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
398. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1091602].levelList[level=2].coinlist[#0].coindescs[#2].desc ; dataList[id=1091602].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
399. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [AccelBullet] 1 소모
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여, [Vibration] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1091602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration] and +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1, [Vibration] (licznik +1)
401. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1091602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1091602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
402. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 턴 시작 시 [AccelBullet]이 없다면, ‘세치오나투라 디 체르보’로 변경됨\n<style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1</style>\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=2].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [AccelBullet], [WhenUse], [Breath], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: Turn Start: If this unit does not have [AccelBullet], activate as "Sezionatura di Cervo"\n<style="highlight">[WhenUse] At 6+ [Breath], Final Power +1</style>\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: Jeśli na początku tury jednostka nie ma efektu [AccelBullet], zmienia się w ‘Sezionatura di Cervo’\n<style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1</style>\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
403. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 턴 시작 시 [AccelBullet]이 없다면, ‘세치오나투라 디 체르보’로 변경됨\n[WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091602].levelList[level=4].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [AccelBullet], [WhenUse], [Breath], [Combustion], [Vibration], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: Turn Start: If this unit does not have [AccelBullet], activate as "Sezionatura di Cervo"\n[WhenUse] At 6+ [Breath], Final Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: Jeśli na początku tury jednostka nie ma efektu [AccelBullet], zmienia się w ‘Sezionatura di Cervo’\n[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
404. [Umiejętność 3 (×1) (ulepszenia 1,4) — nazwa] 세치오나투라 디 엘레판테
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].name ; dataList[id=1091603].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Sezionatura di Elefante
   PL: Sezionatura di Elefante
405. [Umiejętność 3 (×1) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1\n[BeforeAttack] 자신의 [FutureEyeOnRodion]을 최대 10 감소시킴 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [BeforeAttack], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] At 6+ [Breath], Final Power +1\n[BeforeAttack] Lose up to 10 [FutureEyeOnRodion] on self (once per turn)
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1\n[BeforeAttack] [FutureEyeOnRodion] na sobie maleje o maks. 10 (1 raz na turę)
406. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [AccelBullet] 1 소모
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
407. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091603].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1091603].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [AccelBullet] 1 소모
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091603].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
411. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1091603].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
412. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 3, efekt 1 — opis] [AccelBullet] 1 소모
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1091603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 396 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność 3 (×1) (ulepszenia 1,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1091603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
414. [Umiejętność 3 (×1) (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[BeforeAttack] 자신의 [FutureEyeOnRodion]을 최대 10 감소시킴 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=4].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [Vibration], [BeforeAttack], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] At 6+ [Breath], Final Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[BeforeAttack] Lose up to 10 [FutureEyeOnRodion] on self (once per turn)
   PL: [WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)</style>\n[BeforeAttack] [FutureEyeOnRodion] na sobie maleje o maks. 10 (1 raz na turę)
416. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n<style="highlight">- 이 스킬에서 소모한 [AccelBullet]만큼 효과 추가 발동 (최대 2회)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091603].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AccelBullet]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AccelBullet] = 가속탄 / Acceleration Round
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n<style="highlight">- Activate the above effect once more for every [AccelBullet] spent by this Skill (max 2 times)</style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n<style="highlight">- Aktywuje efekt dodatkowo tyle razy, ile [AccelBullet] zużywa ta umiejętność (maks. 2 razy)</style>
417. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 세치오나투라 디 코닐리오
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=1].name ; dataList[id=1091605].levelList[level=2].name ; dataList[id=1091605].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Sezionatura di Coniglio
   PL: Sezionatura di Coniglio
418. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia
419. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091605].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091605].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1091605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091605].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n<style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1</style>
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [WhenUse], [Breath]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n<style="highlight">[WhenUse] At 6+ [Breath], Final Power +1</style>
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia\n<style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1</style>
423. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[WhenUse] 자신의 [Breath]이 6 이상이면, 최종 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 기본 위력 +1 (최대 2)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091605].levelList[level=4].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [WhenUse], [Breath], [Combustion], [Vibration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[WhenUse] At 6+ [Breath], Final Power +1\n<style="highlight">[WhenUse] Base Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych; zewnętrzne efekty nie dają jej ponownego użycia\n[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc końcowa +1\n<style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc bazowa +1 (maks. 2)</style>
424. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — nazwa] 세치오나투라 디 체르보
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].name ; dataList[id=1091606].levelList[level=2].name ; dataList[id=1091606].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Sezionatura di Cervo
   PL: Sezionatura di Cervo
425. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [WhenUse] [FutureEyeOffRodion] 상태면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 4 증가\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [FutureEyeOffRodion], [SuperCoin], [Breath], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] If this unit is in [FutureEyeOffRodion] state, convert all Coins into [SuperCoin]s\n[WhenUse] Gain +4 [Breath] Count\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: [WhenUse] Jeśli ma efekt [FutureEyeOffRodion], wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +4)\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
426. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 5 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091606].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091606].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 5 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 5
427. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091606].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1091606].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여, [Vibration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091606].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091606].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration] and +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2, [Vibration] (licznik +2)
429. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091606].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1091606].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1091606].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1091606].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność 5 (×0) (ulepszenie 2) — opis] [WhenUse] [FutureEyeOffRodion] 상태면<style="highlight">, 최종 위력 +2</style>, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 4 증가\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=2].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [FutureEyeOffRodion], [SuperCoin], [Breath], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] If this unit is in [FutureEyeOffRodion] state, <style="highlight">gain Final Power +2</style> and convert all Coins into [SuperCoin]s\n[WhenUse] Gain +4 [Breath] Count\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: [WhenUse] Jeśli ma efekt [FutureEyeOffRodion]<style="highlight">: moc końcowa +2</style>, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +4)\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
432. [Umiejętność 5 (×0) (ulepszenie 4) — opis] [WhenUse] [FutureEyeOffRodion] 상태면, 최종 위력 +2, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 4 증가\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WinDuel] 남은 코인 수만큼 자신의 [FutureEyeOnRodion]을 감소 시키고, 감소한 수치 1당, 피해량 +5% (최대 15%)
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=4].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [FutureEyeOffRodion], [SuperCoin], [Breath], [Combustion], [Vibration], [WinDuel], [FutureEyeOnRodion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition
   EN: [WhenUse] If this unit is in [FutureEyeOffRodion] state, gain Final Power +2 and convert all Coins into [SuperCoin]s\n[WhenUse] Gain +4 [Breath] Count\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WinDuel] Lose (# of remaining Coins) [FutureEyeOnRodion] Stack on self; deal +5% damage for every Stack lost (max 15%)
   PL: [WhenUse] Jeśli ma efekt [FutureEyeOffRodion]: moc końcowa +2, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +4)\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WinDuel] [FutureEyeOnRodion] na sobie maleje o liczbę pozostałych monet; za każdy utracony punkt obrażenia +5% (maks. 15%)
433. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 대상의 [Vibration]이 10 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소</style>
   źródło: Skills_personality-09.json :: dataList[id=1091606].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration], [VibrationExplosion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: <style="highlight">[OnSucceedAttack] If target has 10+ [Vibration], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli [Vibration] celu wynosi co najmniej 10, wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1</style>
434. [Umiejętność 6 (×0) (ulepszenia 1,4) — nazwa] 처분
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].name ; dataList[id=1091607].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 5 (+3)
   limit: do 40 znaków
   EN: Disposal
   PL: Usunięcie
435. [Umiejętność 6 (×0) (ulepszenie 1) — opis] 대상의 현재 체력이 50% 이하면, 피해량 +50%\n[TeachersPreyRodion]을 보유한 대상 공격 시, 코인 위력 +1\n[WhenUse] 자신의 [AccelBullet]이 1 이상이면, 코인 위력 +1\n[EnemyKill] [TeachersPreyRodion]을 보유한 대상 처치 시, ‘처분’ 스킬 1개를 다음 턴에 사용할 스킬 목록에 추가함\n(이 효과로 추가된 ‘처분’ 스킬은 해당 효과를 발동하지 않음)\n[EnemyKill] [FullReload] (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [TeachersPreyRodion], [WhenUse], [AccelBullet], [EnemyKill], [FullReload]
   znaczenie tagów: [TeachersPreyRodion] = 사냥 표적 / Game Target; [WhenUse] = [사용시] / [On Use]; [AccelBullet] = 가속탄 / Acceleration Round; [EnemyKill] = [적 처치 시] / [On Kill]; [FullReload] = 재장전 / Reload
   EN: If target has 50%- current HP, deal +50% damage\nWhen attacking [TeachersPreyRodion], Coin Power +1\n[WhenUse] If this unit has 1+ [AccelBullet], Coin Power +1\n[EnemyKill] Upon killing [TeachersPreyRodion], add 1 "Disposal" to the list of Skills for the next upcoming turn (killing [TeachersPreyRodion] with the added "Disposal" does not trigger this effect again)\n[EnemyKill] [FullReload] (once per turn)
   PL: Jeśli obecne HP celu wynosi 50% lub mniej: obrażenia +50%\nPrzy ataku na cel z efektem [TeachersPreyRodion]: moc monety +1\n[WhenUse] Jeśli [AccelBullet] na sobie wynosi co najmniej 1: moc monety +1\n[EnemyKill] Po zabiciu celu z efektem [TeachersPreyRodion] dodaje 1 umiejętność ‘Usunięcie’ do listy umiejętności na następną turę\n(umiejętność ‘Usunięcie’ dodana w ten sposób nie wywołuje tego efektu)\n[EnemyKill] [FullReload] (1 raz na turę)
436. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091607].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091607].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1091607].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091607].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091607].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1091607].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1091607].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1091607].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
444. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=1091607].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
445. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=1091607].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=1091607].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność 6 (×0) (ulepszenia 1,4) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#4].coindescs[#0].desc ; dataList[id=1091607].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Umiejętność 6 (×0) (ulepszenie 1) — moneta 5, efekt 2 — opis] [AccelBullet] 최대 5까지 소모
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AccelBullet]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round
   EN: Spend up to 5 [AccelBullet]
   PL: Zużywa: [AccelBullet] (maks. 5)
449. [Umiejętność 6 (×0) (ulepszenie 1) — moneta 5, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 소모한 [AccelBullet]만큼 효과 추가 발동 (최대 2회)
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=1].coinlist[#4].coindescs[#2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AccelBullet]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AccelBullet] = 가속탄 / Acceleration Round
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- Activate the above effect once more for every [AccelBullet] spent (max 2 times)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n- Aktywuje efekt dodatkowo tyle razy, ile [AccelBullet] zużyto (maks. 2 razy)
450. [Umiejętność 6 (×0) (ulepszenie 4) — opis] 대상의 현재 체력이 50% 이하면, 피해량 +50%\n[TeachersPreyRodion]을 보유한 대상 공격 시, 코인 위력 +1\n[WhenUse] 자신의 [AccelBullet]이 1 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 5)</style>\n[EnemyKill] [TeachersPreyRodion]을 보유한 대상 처치 시, ‘처분’ 스킬 1개를 다음 턴에 사용할 스킬 목록에 추가함\n(이 효과로 추가된 ‘처분’ 스킬은 해당 효과를 발동하지 않음)\n[EnemyKill] [FullReload] (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TeachersPreyRodion], [WhenUse], [AccelBullet], [Combustion], [Vibration], [EnemyKill], [FullReload]
   znaczenie tagów: [TeachersPreyRodion] = 사냥 표적 / Game Target; [WhenUse] = [사용시] / [On Use]; [AccelBullet] = 가속탄 / Acceleration Round; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EnemyKill] = [적 처치 시] / [On Kill]; [FullReload] = 재장전 / Reload
   EN: If target has 50%- current HP, deal +50% damage\nWhen attacking [TeachersPreyRodion], Coin Power +1\n[WhenUse] If this unit has 1+ [AccelBullet], Coin Power +1\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 5)</style>\n[EnemyKill] Upon killing [TeachersPreyRodion], add 1 "Disposal" to the list of Skills for the next upcoming turn (killing [TeachersPreyRodion] with the added "Disposal" does not trigger this effect again)\n[EnemyKill] [FullReload] (once per turn)
   PL: Jeśli obecne HP celu wynosi 50% lub mniej: obrażenia +50%\nPrzy ataku na cel z efektem [TeachersPreyRodion]: moc monety +1\n[WhenUse] Jeśli [AccelBullet] na sobie wynosi co najmniej 1: moc monety +1\n<style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. 5)</style>\n[EnemyKill] Po zabiciu celu z efektem [TeachersPreyRodion] dodaje 1 umiejętność ‘Usunięcie’ do listy umiejętności na następną turę\n(umiejętność ‘Usunięcie’ dodana w ten sposób nie wywołuje tego efektu)\n[EnemyKill] [FullReload] (1 raz na turę)
451. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 5, efekt 2 — opis] [AccelBullet] 최대 5까지 소모\n이 코인 효과로 소모할 [AccelBullet] 1당, 피해량 +10% (최대 50%)
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=4].coinlist[#4].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [AccelBullet]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round
   EN: Spend up to 5 [AccelBullet]\nDeal +10% damage for every [AccelBullet] that will be spent by this Coin effect (max 50%)
   PL: Zużywa: [AccelBullet] (maks. 5)\nZa każdy punkt efektu [AccelBullet], który zużyje efekt tej monety: obrażenia +10% (maks. 50%)
452. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 5, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 소모한 [AccelBullet]만큼 효과 추가 발동 (최대 <style="highlight">3</style>회)
   źródło: Skills_personality-09.json :: dataList[id=1091607].levelList[level=4].coinlist[#4].coindescs[#2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [VibrationExplosion], [Vibration], [AccelBullet]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor; [AccelBullet] = 가속탄 / Acceleration Round
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- Activate the above effect once more for every [AccelBullet] spent (max <style="highlight">3</style> times)
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1\n- Aktywuje efekt dodatkowo tyle razy, ile [AccelBullet] zużyto (maks. <style="highlight">3</style> razy)
453. [Obrona (ulepszenia 1,4) — nazwa] 꺼져!
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].name ; dataList[id=1091604].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: kontra · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Fuck Off!
   PL: Spierdalaj!
454. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [FutureEyeOnRodion] 3 감소\n[EndBattle] 자신의 [AccelBullet]이 5 미만이면, [AccelBullet]이 5가 되도록 장전 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [FutureEyeOnRodion], [EndBattle], [AccelBullet], [TabExplain]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [EndBattle] = [턴 종료 시] / [Turn End]; [AccelBullet] = 가속탄 / Acceleration Round
   EN: [DuelCounter]\n[WhenUse] Lose 3 [FutureEyeOnRodion] on self\n[EndBattle] If this unit has less than 5 [AccelBullet], reload[TabExplain] [AccelBullet] to 5 (once per turn)
   PL: [DuelCounter]\n[WhenUse] [FutureEyeOnRodion] na sobie -3\n[EndBattle] Jeśli [AccelBullet] na sobie wynosi mniej niż 5, ładuje: [AccelBullet], aż będzie 5 (1 raz na turę)
455. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Obrona (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1091604].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1091604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Obrona (ulepszenia 1,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1091604].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 389 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [FutureEyeOnRodion] <style="highlight">4</style> 감소\n[EndBattle] 자신의 [AccelBullet]이 5 미만이면, [AccelBullet]이 5가 되도록 장전 (턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091604].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [WhenUse], [Combustion], [Vibration], [FutureEyeOnRodion], [EndBattle], [AccelBullet], [TabExplain]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [EndBattle] = [턴 종료 시] / [Turn End]; [AccelBullet] = 가속탄 / Acceleration Round
   EN: [DuelCounter]\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] Lose <style="highlight">4</style> [FutureEyeOnRodion] on self\n[EndBattle] If this unit has less than 5 [AccelBullet], reload[TabExplain] [AccelBullet] to 5 (once per turn)
   PL: [DuelCounter]\n<style="highlight">[WhenUse] Za każde 4 pkt sumy efektów [Combustion] i [Vibration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] [FutureEyeOnRodion] na sobie -<style="highlight">4</style>\n[EndBattle] Jeśli [AccelBullet] na sobie wynosi mniej niż 5, ładuje: [AccelBullet], aż będzie 5 (1 raz na turę)
460. [Obrona (ulepszenia 1,4) — nazwa] 예지
   źródło: Skills_personality-09.json :: dataList[id=1091608].levelList[level=1].name ; dataList[id=1091608].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: unik · moc bazowa: 3 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Precognition
   PL: Przewidywanie
461. [Obrona (ulepszenie 1) — opis] 스킬의 모든 코인을 회피 성공할 시, 공격한 적에게 ‘세치오나투라 디 코닐리오’로 일방 공격함 (턴당 1회)\n자신의 [FutureEyeOnRodion] 수치 2당, 코인 위력 +1 (최대 4)\n10을 초과하는 [FutureEyeOnRodion] 수치 2당, 기본 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 횟수 3 증가 (턴당 1회)\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 2회)\n[EndSkillAll] 자신의 [FutureEyeOnRodion] 2 감소
   źródło: Skills_personality-09.json :: dataList[id=1091608].levelList[level=1].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOnRodion], [WhenUse], [Breath], [OnSucceedEvade], [EndSkillAll]
   znaczenie tagów: [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [EndSkillAll] = [스킬 종료시] / [Skill End]
   EN: Upon successfully evading all Coins on a Skill, use "Sezionatura di Coniglio" as an Unopposed Attack against the attacker (once per turn)\nCoin Power +1 for every 2 [FutureEyeOnRodion] Stacks on self (max 4)\nBase Power +1 for every 2 excess [FutureEyeOnRodion] Stacks on self past 10 Stacks (max 4)\n[WhenUse] Gain +3 [Breath] Count (once per turn)\n[OnSucceedEvade] Gain 2 [Breath] (2 times per turn)\n[EndSkillAll] Lose 2 [FutureEyeOnRodion] on self
   PL: Po udanym uniku przed wszystkimi monetami umiejętności atakuje napastnika jednostronnie: ‘Sezionatura di Coniglio’ (1 raz na turę)\nZa każde 2 pkt wartości efektu [FutureEyeOnRodion] na sobie: moc monety +1 (maks. 4)\nZa każde 2 pkt wartości efektu [FutureEyeOnRodion] powyżej 10: moc bazowa +1 (maks. 4)\n[WhenUse] Zyskuje: [Breath] (licznik +3) (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] 2 (2 razy na turę)\n[EndSkillAll] [FutureEyeOnRodion] na sobie -2
462. [Obrona (ulepszenie 4) — opis] 스킬의 모든 코인을 회피 성공할 시, 공격한 적에게 ‘세치오나투라 디 코닐리오’로 일방 공격함 (턴당 1회)\n자신의 [FutureEyeOnRodion] 수치 2당, 코인 위력 +1 (최대 4)\n10을 초과하는 [FutureEyeOnRodion] 수치 2당, 기본 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 횟수 3 증가 (턴당 1회)\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 2회)\n<style="highlight">[OnSucceedEvade] 정신력 3 회복 (턴당 2회)</style>\n[EndSkillAll] 자신의 [FutureEyeOnRodion] 2 감소
   źródło: Skills_personality-09.json :: dataList[id=1091608].levelList[level=4].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [FutureEyeOnRodion], [WhenUse], [Breath], [OnSucceedEvade], [EndSkillAll]
   znaczenie tagów: [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [EndSkillAll] = [스킬 종료시] / [Skill End]
   EN: Upon successfully evading all Coins on a Skill, use "Sezionatura di Coniglio" as an Unopposed Attack against the attacker (once per turn)\nCoin Power +1 for every 2 [FutureEyeOnRodion] Stacks on self (max 4)\nBase Power +1 for every 2 excess [FutureEyeOnRodion] Stacks on self past 10 Stacks (max 4)\n[WhenUse] Gain +3 [Breath] Count (once per turn)\n[OnSucceedEvade] Gain 2 [Breath] (2 times per turn)\n<style="highlight">[OnSucceedEvade] Heal 3 SP (2 times per turn)</style>\n[EndSkillAll] Lose 2 [FutureEyeOnRodion] on self
   PL: Po udanym uniku przed wszystkimi monetami umiejętności atakuje napastnika jednostronnie: ‘Sezionatura di Coniglio’ (1 raz na turę)\nZa każde 2 pkt wartości efektu [FutureEyeOnRodion] na sobie: moc monety +1 (maks. 4)\nZa każde 2 pkt wartości efektu [FutureEyeOnRodion] powyżej 10: moc bazowa +1 (maks. 4)\n[WhenUse] Zyskuje: [Breath] (licznik +3) (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] 2 (2 razy na turę)\n<style="highlight">[OnSucceedEvade] Odzyskuje 3 pkt Poczytalności (2 razy na turę)</style>\n[EndSkillAll] [FutureEyeOnRodion] na sobie -2
463. [Pasywka bojowa (od ulepszenia 1) — nazwa] 예지안
   źródło: Passives.json :: dataList[id=1091602].name
   limit: do 40 znaków
   EN: The Eye of Precognition
   PL: Oko Przewidywania
464. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091602].desc
   limit: do 1670 znaków
   tokeny: zachowaj dokładnie: \n, [FutureEyeOnRodion], [FutureEyeOffRodion], [LookingFutureRodion], [SuperCoin], [ObsessionAndGreedRodion]
   znaczenie tagów: [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [LookingFutureRodion] = 가속하는 미래 / Accelerating Future; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ObsessionAndGreedRodion] = 신(心) - 불명예 / Shin (心) - Disgrace
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [FutureEyeOnRodion] 30\nGdy wartość efektu [FutureEyeOnRodion] na sobie spadnie do 0, [FutureEyeOnRodion] zmienia się w efekt: [FutureEyeOffRodion]\n\nGdy ma efekt [FutureEyeOnRodion], działają poniższe efekty\n- Przy każdym starciu zyskuje: [LookingFutureRodion] 1 (5 razy na umiejętność)\n- Po przyjęciu ataku jednostronnego lub ataku typu [SuperCoin] albo po przegranym starciu z umiejętnością ataku aktywuje się umiejętność ‘Przewidywanie’ (1 raz na turę)\n\nWartość efektu [FutureEyeOnRodion] maleje w poniższych przypadkach\n- Przy każdym starciu [FutureEyeOnRodion] -1\n- Gdy po przyjęciu ataku jednostronnego lub ataku typu [SuperCoin] pasywka aktywuje ‘Przewidywanie’, [FutureEyeOnRodion] -3\n- Gdy po przegranym starciu pasywka aktywuje ‘Przewidywanie’, [FutureEyeOnRodion] -5\n\nJeśli w walce [FutureEyeOnRodion] na sobie spadnie do 0, jednostka wpadnie w stan przełamania lub zginie Heathcliff (Uczeń Kciuka z Domu Pająków), zyskuje w następnej turze: [ObsessionAndGreedRodion]\n(jeśli przy wejściu z rezerwy Heathcliff (Uczeń Kciuka z Domu Pająków) już nie żyje, na początku tury zyskuje: [ObsessionAndGreedRodion])\n\nNa koniec tury, jeśli to pierwsze przełamanie w tej walce, wychodzi z przełamania (nie dotyczy wymuszonego przełamania)
465. [Pasywka bojowa (od ulepszenia 1) — nazwa] 보냐텔리 가문의 수치
   źródło: Passives.json :: dataList[id=1091603].name
   limit: do 50 znaków
   EN: The Shame of Famiglia Bognatelli
   PL: Hańba Rodu Bognatelli
466. [Pasywka bojowa (od ulepszenia 1) — opis] [AccelBullet] 소모한 수치 1당, [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[AccelBullet]을 소모하는 코인을 굴릴 때, [AccelBullet]이 없는 경우에도 공격을 취소하지 않음\n\n이 인격은 [Combustion], [Vibration]을 부여하는 인격으로만 취급됨\n\n턴 시작 시 슬롯 내 ‘처분’ 스킬이 있다면, 이전 턴에 자신이 가장 마지막으로 공격한 적에게 [TeachersPreyRodion] 부여 (집중 전투일 경우, 부위로 판정)\n- 대상이 없을 시, 체력이 가장 낮은 적에게 [TeachersPreyRodion] 부여
   źródło: Passives.json :: dataList[id=1091603].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [AccelBullet], [Breath], [Combustion], [Vibration], [TeachersPreyRodion]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [TeachersPreyRodion] = 사냥 표적 / Game Target
   EN: Gain 2 [Breath] and +2 [Breath] Count for every [AccelBullet] spent\nWhen flipping a Coin that spends [AccelBullet], the attack does not get canceled even when this unit is out of [AccelBullet]\n\nThis Identity counts only as an "Identity that inflicts [Combustion] and [Vibration]"\n\nTurn Start: If this unit has "Disposal" on its Dashboard, inflict [TeachersPreyRodion] on the enemy this unit attacked last in the previous turn (in Focused Encounters, the Parts count for this purpose)\n- If there are no targets that satisfy the condition above, inflict [TeachersPreyRodion] on the enemy that has the lowest HP
   PL: Za każdy punkt zużytego efektu [AccelBullet] zyskuje: [Breath] 2, [Breath] (licznik +2)\nPrzy rzucie monetą zużywającą [AccelBullet] atak nie zostaje anulowany nawet bez efektu [AccelBullet]\n\nTa Tożsamość liczy się tylko jako nakładająca: [Combustion], [Vibration]\n\nJeśli na początku tury w slotach jest umiejętność ‘Usunięcie’, nakłada: [TeachersPreyRodion] na wroga zaatakowanego jako ostatni w poprzedniej turze (w skupionej walce liczy się część)\n- Jeśli nie ma takiego celu, nakłada: [TeachersPreyRodion] na wroga z najniższym HP
467. [Pasywka bojowa (od ulepszenia 1) — nazwa] 재회[再会] - 엄지
   źródło: Passives.json :: dataList[id=1091604].name
   limit: do 40 znaków
   EN: Saikai [再会] - The Thumb
   PL: Ponowne spotkanie - Kciuk
468. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 시작 시 사망한 상태거나 전투 중 사망 시, 거미집의 검 료슈 인격이 아래 효과 얻음\n- [SojiRyoshuEchoPast] 1 얻음\n- 수비 스킬 코인 위력 +1, 보호막을 보유한 대상에게 가하는 기본 공격 스킬 피해량 +10%
   źródło: Passives.json :: dataList[id=1091604].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [SojiRyoshuEchoPast]
   znaczenie tagów: [SojiRyoshuEchoPast] = 얽힘 / Entanglement
   EN: If this unit is defeated at Encounter Start, or if this unit is defeated during the Encounter, Blade of the House of Spiders Ryōshū gains the following effects:\n- Gain 1 [SojiRyoshuEchoPast]\n- Defense Skill Coin Power +1, Base Attack Skills deal +10% damage against targets that have Shield
   PL: Jeśli na początku etapu jednostka nie żyje lub gdy ginie w walce, Tożsamość Ryōshū (Ostrze Domu Pająków) zyskuje poniższe efekty\n- Zyskuje: [SojiRyoshuEchoPast] 1\n- Moc monety umiejętności obronnych +1, obrażenia podstawowych umiejętności ataku zadawane celom z Tarczą +10%
469. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath, posiadane 2× Sloth) — nazwa] 팔레르모 스파다
   źródło: Passives.json :: dataList[id=1091601].name
   limit: do 40 znaków
   EN: La Spada di Palermo
   PL: La Spada di Palermo
470. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath, posiadane 2× Sloth) — opis] 보유한 [AccelBullet]이 1 이상이면, 스킬 3의 코인 위력 +1, 피해량 +25%\n\n메인 타겟의 [Combustion] 2당, 기본 스킬로 가하는 피해량 +1% (최대 15%)\n- 메인 타겟에게 보호막이 있으면, 대신 기본 스킬로 가하는 피해량 +3% (최대 45%)
   źródło: Passives.json :: dataList[id=1091601].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [AccelBullet], [Combustion]
   znaczenie tagów: [AccelBullet] = 가속탄 / Acceleration Round; [Combustion] = 화상 / Burn
   EN: If this unit has 1+ [AccelBullet], Skill 3 gains Coin Power +1 and deals +25% damage\n\nBase Skills deal +1% damage for every 2 [Combustion] on the main target (max 15%)\n- If the main target has Shield, Base Skills deal +3% damage instead (max 45%)
   PL: Jeśli ma co najmniej 1 punkt efektu [AccelBullet]: moc monety Umiejętności 3 +1, obrażenia +25%\n\nZa każde 2 pkt efektu [Combustion] głównego celu: obrażenia podstawowych umiejętności +1% (maks. 15%)\n- Jeśli główny cel ma Tarczę, zamiast tego obrażenia podstawowych umiejętności +3% (maks. 45%)
471. [Pasywka bojowa (od ulepszenia 3) — nazwa] 예지안
   źródło: Passives.json :: dataList[id=1091612].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Pasywka bojowa (od ulepszenia 3) — opis] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n<style="highlight">자신의 [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경된 턴 종료 시, 다음 효과 발동\n- [FullReload] (전투당 1회)\n- 다음 턴 시작 시 조작 슬롯에 ‘처분’이 없다면, 기본 스킬 하나를 ‘처분’으로 변경 (가장 왼쪽 슬롯의 위 스킬 우선)</style>\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091612].desc
   limit: do 2110 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [FutureEyeOnRodion], [FutureEyeOffRodion], [LookingFutureRodion], [SuperCoin], [FullReload], [ObsessionAndGreedRodion]
   znaczenie tagów: [FutureEyeOnRodion] = 예지안 / Eye of Precognition; [FutureEyeOffRodion] = 예지안 과열 / Eye of Precognition - Overheat; [LookingFutureRodion] = 가속하는 미래 / Accelerating Future; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [FullReload] = 재장전 / Reload; [ObsessionAndGreedRodion] = 신(心) - 불명예 / Shin (心) - Disgrace
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\n<style="highlight">At the end of the turn this unit's [FutureEyeOnRodion] is converted into [FutureEyeOffRodion], activate the following effects:\n- [FullReload] (once per Encounter)\n- At the start of the next turn, if this unit has no "Disposal" on its Dashboard, replace a Base Skill with "Disposal" (prioritizes the Skill on the leftmost Slot's top row)</style>\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered due to damage for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [FutureEyeOnRodion] 30\nGdy wartość efektu [FutureEyeOnRodion] na sobie spadnie do 0, [FutureEyeOnRodion] zmienia się w efekt: [FutureEyeOffRodion]\n\nGdy ma efekt [FutureEyeOnRodion], działają poniższe efekty\n- Przy każdym starciu zyskuje: [LookingFutureRodion] 1 (5 razy na umiejętność)\n- Po przyjęciu ataku jednostronnego lub ataku typu [SuperCoin] albo po przegranym starciu z umiejętnością ataku aktywuje się umiejętność ‘Przewidywanie’ (1 raz na turę)\n\nWartość efektu [FutureEyeOnRodion] maleje w poniższych przypadkach\n- Przy każdym starciu [FutureEyeOnRodion] -1\n- Gdy po przyjęciu ataku jednostronnego lub ataku typu [SuperCoin] pasywka aktywuje ‘Przewidywanie’, [FutureEyeOnRodion] -3\n- Gdy po przegranym starciu pasywka aktywuje ‘Przewidywanie’, [FutureEyeOnRodion] -5\n\n<style="highlight">Na koniec tury, w której [FutureEyeOnRodion] na sobie zmienił się w efekt [FutureEyeOffRodion], działają poniższe efekty\n- [FullReload] (1 raz na walkę)\n- Jeśli na początku następnej tury w slotach nie ma ‘Usunięcia’, 1 podstawowa umiejętność zmienia się w ‘Usunięcie’ (najpierw górna umiejętność w skrajnym lewym slocie)</style>\n\nJeśli w walce [FutureEyeOnRodion] na sobie spadnie do 0, jednostka wpadnie w stan przełamania lub zginie Heathcliff (Uczeń Kciuka z Domu Pająków), zyskuje w następnej turze: [ObsessionAndGreedRodion]\n(jeśli przy wejściu z rezerwy Heathcliff (Uczeń Kciuka z Domu Pająków) już nie żyje, na początku tury zyskuje: [ObsessionAndGreedRodion])\n\nNa koniec tury, jeśli to pierwsze przełamanie w tej walce, wychodzi z przełamania (nie dotyczy wymuszonego przełamania)
473. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — nazwa] 약해 빠진 것들
   źródło: Passives.json :: dataList[id=1091621].name
   limit: do 40 znaków
   EN: Weaklings, Not Worth Shit
   PL: Słabeusze, gówno warci
474. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — opis] 속도가 가장 빠른 아군 1명이 적에게 [VibrationExplosion] 시, 다음 턴에 공격 레벨 증가 2 얻음 (턴당 1회)\n- 엄지 소속의 경우 추가로 [Agility] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1091621].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationExplosion], [Agility]
   znaczenie tagów: [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Agility] = 신속 / Haste
   EN: 1 ally with the fastest Speed: When triggering [VibrationExplosion] on the enemy, gain 2 Offense Level Up next turn (once per turn)\n- If the said ally is "The Thumb" Identity, gain 1 [Agility] as well (once per turn)
   PL: Gdy 1 sojusznik z najwyższą szybkością wywoła [VibrationExplosion] u wroga, w następnej turze zyskuje 2 Wzrostu Poziomu Ataku (1 raz na turę)\n- Jeśli należy do Kciuka, dodatkowo zyskuje: [Agility] 1 (1 raz na turę)
475. [Kwestia głosowa [get_10916_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=get_10916_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Kwestia głosowa [get_10916_1] (Identity Acquisition)] …난 이미 기다릴 만큼 기다렸어. 이제야 좀 이 개같은 추위에서 벗어나나 싶더니… 고작 그 애새끼 하나 때문에 티켓이 백지 쪼가리가 됐다고? 하… 하하… 지랄도 정도껏 해야지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=get_10916_1].dlg
   limit: do 340 znaków
   EN: ... I've already waited way past what anyone oughta put up with. And right when I thought I was finally getting my ass outta this goddamn cold, what happens? My Ticket turns into blank scrap paper, all because of that mongrel brat! Ha... Haha... Gimme a fucking break.
   PL: …Ja już się naczekałam, ile trzeba. Już myślałam, że wreszcie wyrwę się z tego pieskiego zimna… a tu przez jednego bachora Los zrobiła się pustym świstkiem? Ha… ha-ha… Pieprzenie też musi mieć jakieś granice.
477. [Kwestia głosowa [lobby_morning_10916_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_morning_10916_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Kwestia głosowa [lobby_morning_10916_1] (Morning Greeting)] 윽… 머리야. 보드카 몇 병 비웠더니, 뒤지게 메스껍네. 크흠. 큼. 야, 히스클리프! 해장하게 술 좀 가져와!
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_morning_10916_1].dlg
   limit: do 230 znaków
   EN: Nngh... My fucking head's killin' me... A few bottles of vodka and I feel like I'm gonna puke my fuckin' guts out. *cough* Hey, Heathcliff! Get me some hair of the dog, stat!
   PL: Ugh… Moja głowa. Wypiłam parę butelek wódki i niedobrze mi jak cholera. Khm. Khm. Ej, Heathcliff! Przynieś coś do picia na kaca!
479. [Kwestia głosowa [lobby_noon_10916_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_noon_10916_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Kwestia głosowa [lobby_noon_10916_1] (Afternoon Greeting)] 히스클리프! 내가 시킨 훈련은… 뭐야. 잘 하고 있네? 그래~ 계속 그렇게 쓸데없는 생각하지 말고, 내가 가르쳐준 대로만 해.\n잠시 중앙 쪽에 다녀올 테니까, 돌아올 때까지 테이블 깨끗하게 치워놔. 밥은 알아서 챙겨먹고.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_noon_10916_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heathcliff! Ya half-assin' that drill I gave ya—Well, shit. You're actually doing it right. That's it~ Keep it up. It's pointless to question and think. Just do <i>exactly</i> as I taught ya.\nI gotta swing by Central for a bit. Table better be squeaky clean by the time I'm back, ya hear me? And go grab yourself something to eat in the meantime.
   PL: Heathcliff! Ćwiczenie, które ci kazałam… Co jest. Dobrze ci idzie? No~ I dalej tak, nie myśl o głupotach, tylko rób, jak cię uczyłam.\nSkoczę na chwilę do centrali, więc do mojego powrotu masz wysprzątać stół do czysta. Jedzenie załatw sobie sam.
481. [Kwestia głosowa [lobby_night_10916_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_night_10916_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Kwestia głosowa [lobby_night_10916_1] (Evening Greeting)] …뭐야. 벌써 다 마셨잖아? 후우… 히스클리프 선반에서 다른 술 좀… 뭐야, 이새끼 어디 갔어? 히스클리프!!! <color=#8c63c2>부르셨습니까, 스승님.</color> 씨발, 그럼 내가 불렀지, 귀신이 불렀겠어? <color=#8c63c2>죄송합니다.</color> 쯧, 빠져가지고… 다음부턴 재깍재깍 튀어와. 알았어? <color=#8c63c2>예.</color>
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=lobby_night_10916_1].dlg
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#8c63c2>, </color>
   EN: ... Fuck me, already showin' bottom? *exhale* Heathcliff, get your ass over to the shelf and get me anothe—The hell? Where the fuck did that little mutt crawl off to? Hey, Heathcliff!! <color=#8c63c2>You called for me, Master?</color> Whaddaya think, dipshit?! Ya heard a ghost screamin' your name or something?! <color=#8c63c2>My sincerest apologies.</color> Tsk. Tighten the fuck up! Next time I call, you'll wanna show up right that second, or I'll... Capisce? <color=#8c63c2>Yes, ma'am.</color>
   PL: …Co jest. Już wszystko wypite? Fuu… Heathcliff, z półki przynieś inną… Co jest, gdzie ta gnida polazła? Heathcliff!!! <color=#8c63c2>Wołała mnie pani, mistrzyni?</color> Szlag, no a kto, duch cię wołał? <color=#8c63c2>Przepraszam.</color> Tsk, rozleniwiłeś się… Następnym razem masz przylatywać migiem. Zrozumiano? <color=#8c63c2>Tak.</color>
483. [Kwestia głosowa [smalltalk_10916_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Kwestia głosowa [smalltalk_10916_1] (Chatter #1)] 시발… 내가 여태껏 티켓한테 들인 시간이 얼만데, 그 애새끼한테 또 처음부터 가르쳐야 한다고? 말이 돼, 그게?\n후우… 중앙쪽 콘실리에레, 그 새끼한테 따로 연락은 없었어. 이상 그 꼴통도 괜찮다고 하는 걸 보면… 쯧, 일단 가르쳐봐야 하나.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Frickin' hell... After all that I went through teaching Ticket, I gotta start over from baby steps with her little brat?! This is bullshit! \n*puff* That Consigliere bitch from Central hasn't said jack shit yet... And that brick-headed nutjob Yi Sang says there's no problem, either... Tsk. Fine. Guess I should get started, then.
   PL: Szlag… Ile czasu wpakowałam w Los, a teraz mam od początku uczyć tego bachora? To ma sens?\nFuu… Od tej gnidy Consigliere z centrali nie było żadnej wiadomości. A skoro nawet ten pomyleniec Yi Sang mówi, że jest dobrze… tsk, chyba trzeba spróbować ją uczyć.
485. [Kwestia głosowa [smalltalk_10916_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_2].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Kwestia głosowa [smalltalk_10916_2] (Chatter #2)] 도망치면서 벤 게 있잖아. 그게 아까워서라도 요시히데는 천살성도… 그 유물을 포기 못해.\n…쯧. 그래도 교본 하나는 있는 게 낫겠네. 뭔 듣도 보도 못한 검술을 배웠거나, 자세가 엉망이 됐을지도 모르니까.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_2].dlg
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yoshihide's severed more than a few things on the run, hasn't she? The price she paid's just too damn huge for her to give up that Relic—the Tiansha Star's Blade.\n... Tsk. Well, havin' at least one Textbook prepped for her ain't a bad call. For all I know, she might've picked up some fuck-knows-what swordfighting style while she was gone—or got her education all messed up with nobody around to beat the proper stance into her.
   PL: Przecież odcięła coś, kiedy uciekała. Choćby dlatego, że szkoda jej tej straty, Yoshihide nie porzuci Miecza Gwiazdy Rzezi Niebios… tego Reliktu.\n…Tsk. Ale lepiej, żeby był chociaż jeden Podręcznik. Może nauczyła się jakiejś niesłychanej szermierki albo postawę ma do niczego.
487. [Kwestia głosowa [smalltalk_10916_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_3].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Kwestia głosowa [smalltalk_10916_3] (Chatter #3)] 다 끝나면 중앙쪽 콘실리에레, 그 새끼한테 모조리 받아내야겠어. 내가 쎄빠지게 고생한 보람은 있어야할 거 아냐.\n내 계급도 되찾고, 돈도 좀 뜯어내서 반병신된 티켓 몸뚱아리도 고치고… 교본도 그 실력이면 카포 자리 하나 정도는… 하. 나쁘지 않네.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_3].dlg
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once this shitshow is over, I'm gonna get that central Consigliere bitch to give me something for the trouble. Every last rotten bit of bullshit I'm eatin' out here better be worth a damn.\nFirst, I'll get myself reinstated, and get those bastards to cough up some cash to fix my half-crippled Ticket... And hell, Textbook can already hold his own sorry ass pretty well—might as well slap a Capo title on him... Yup, not a bad picture.
   PL: Jak to się skończy, wyduszę wszystko od tej gnidy Consigliere z centrali. Musi się w końcu opłacić, że harowałam jak głupia.\nOdzyskam stopień, wyciągnę trochę kasy i naprawię na wpół okaleczone ciało Losu… a Podręcznik z takimi umiejętnościami to chyba i stołek Capo… Ha. Nieźle.
489. [Kwestia głosowa [smalltalk_10916_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_4].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Kwestia głosowa [smalltalk_10916_4] (Post-Uptie Chat 1)] 요시히데, 너만 완성되면 보상 받을 수 있다니까? 바닥에 처박혀버린 내 계급도, 시궁창에서 썩어 문드러진 내 세월도! 그 꼬라지로 빌빌거리고 있는 내 티켓도! 전부! 전부 다! 보상 받을 수 있어!
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_4].dlg
   limit: do 390 znaków
   EN: Yoshihide, all I gotta do is see that you're completed, and I can get it all back... My rank, tossed down the shitter... All those years wasted rotting in this filthy cesspool... And my Ticket, busted and dragging herself around like some half-dead corpse! I'll fix it all! It'll all be worth it in the end!
   PL: Yoshihide, wystarczy, że ty zostaniesz ukończona, a dostanę zadośćuczynienie! Za mój stopień, który zleciał na samo dno, za moje lata, które zgniły w rynsztoku! Za mój Los, co ledwo zipie w takim stanie! Za wszystko! Absolutnie wszystko! Dostanę zadośćuczynienie!
491. [Kwestia głosowa [smalltalk_10916_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_5].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Kwestia głosowa [smalltalk_10916_5] (Post-Uptie Chat 2)] 다른 아비들 좀 이겼다고 기고만장해진 모양인데… 나는 달라. 그 퇴물 새끼들이랑은 다르다고.\n하, 하하! 나 로지온이야. 보냐텔리 가문의 전쟁영웅, 로지온! 파리 대왕 모가지도 따낸 내가, 너 같은 애새끼 목 하나 못 떨굴 것 같아?
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=smalltalk_10916_5].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Whacked a few Nursefathers? Thinkin' you're hot shit now, are ya? ... Too bad, I'm not them. I'm not one of those washed-up morons!\nHa... Haha! I'm <i>Rodion</i>. Rodion, the War Hero of Famiglia Bognatelli! I'm the motherfucker who lopped that ugly head off the Lord of Flies and lived to raise a glass to it! You? You're just some piece-of-shit brat—that pencil neck'll be hella lot easier to chop off!
   PL: Pokonałaś paru innych Ojców i chyba ci się w głowie przewróciło… Ale ja jestem inna. Nie taka jak te wysłużone gnidy.\nHa, ha-ha! Jestem Rodion. Rodion, wojenna bohaterka rodu Bognatellich! Ja, która ścięłam łeb nawet Władcy Much, miałabym nie dać rady utrąbić łba takiemu bachorowi jak ty?
493. [Kwestia głosowa [neglect_10916_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=neglect_10916_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Kwestia głosowa [neglect_10916_1] (Idle)] …쯧. 같이 술 한잔 하자고 부를 놈들이 없네… 약해빠진 것들. 벌레 새끼들한테 다 뒤져가지고…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=neglect_10916_1].dlg
   limit: do 210 znaków
   EN: ... Tsk. Great. Not a single damn idiot left to call over for a drink... Bunch of weak-ass pushovers. Got chewed up by those disgusting bugs and died like trash.
   PL: …Tsk. Nie ma nikogo, kogo mogłabym zawołać na kielicha… Słabeusze. Wszyscy pozdychali przez te robaki…
495. [Kwestia głosowa [gacksung_10916_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=gacksung_10916_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Kwestia głosowa [gacksung_10916_1] (Uptying)] 하하… 지금 네가 뭘 잊었는지… 뭘 희생하고 온 건지 알아?\n처음 검을 쥔 날부터, 네놈을 데리고 돌아온 그날까지… 내가, 내가 얼마나 애지중지 갈고 닦았는데… 이 배은망덕한 새끼가…!
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=gacksung_10916_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haha... Do you even have any idea who you forgot... what you threw away to get this far?\nFrom the first day her baby hands held a sword, all the way to the day she brought you here, I... You got any idea how I honed that Ticket of mine, day after day...? Ungrateful little bitch, how dare you forget my Ticket!
   PL: Ha-ha… Wiesz w ogóle, co zapomniałaś… co poświęciłaś, żeby tu przyjść?\nOd dnia, kiedy pierwszy raz chwyciła miecz, aż do dnia, kiedy przyprowadziła cię tutaj… Ja, ja tak ją pielęgnowałam i szlifowałam jak oczko w głowie… Ty niewdzięczna gnido…!
497. [Kwestia głosowa [formation_10916_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=formation_10916_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Kwestia głosowa [formation_10916_1] (Deployment)] 하씨. 날 뭘로 보고. 야. 덤벼. 특색을 데려와도 모자랄 판에 별 같잖은 것들이…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=formation_10916_1].dlg
   limit: do 240 znaków
   EN: Sonuvabitch... Think I'm some fuckin' pushover? C'mon, bring it on. Should've brought a Color Fixer if ya wanted the slightest bit of chance to survive this, you miserable cocksuckers...
   PL: Kurde. Za kogo wy mnie macie. Ej. Dawać. Tu by nawet Barwnego Fiksera było mało, a lezie jakaś hołota…
499. [Kwestia głosowa [battleentry_10916_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battleentry_10916_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Kwestia głosowa [battleentry_10916_1] (Stage Entry)] 눈 크게 뜨고 잘 봐.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battleentry_10916_1].dlg
   limit: do 120 znaków
   EN: Keep those eyes wide open and watch.
   PL: Otwórz szeroko oczy i dobrze patrz.
501. [Kwestia głosowa [battle_select_10916_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_select_10916_1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Kwestia głosowa [battle_select_10916_1] (Viewed in Battle)] 걸리적거리니까, 비켜. 쯧. 이래서 전쟁도 안 겪어본 것들은…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_select_10916_1].dlg
   limit: do 140 znaków
   EN: Fall back—you're gettin' in the way. Tsk. I just can't with greenhorns who haven't had a taste of the War...
   PL: Zawadzasz, z drogi. Tsk. Dlatego ci, co nie przeżyli wojny…
503. [Kwestia głosowa [battle_endcommand_10916_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_endcommand_10916_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Kwestia głosowa [battle_endcommand_10916_1] (Commencing Attack)] 자신 있으면 받아봐.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_endcommand_10916_1].dlg
   limit: do 120 znaków
   EN: Feelin' confident? Then parry this, asshole.
   PL: Jak jesteś taki pewny, to odbij to.
505. [Kwestia głosowa [battle_enemy_break_10916_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_enemy_break_10916_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Kwestia głosowa [battle_enemy_break_10916_1] (Enemy Stagger)] 더 하면 너 뒈진다?
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_enemy_break_10916_1].dlg
   limit: do 120 znaków
   EN: Ya know, you're one tap away from bitin' it.
   PL: Jeszcze trochę i zdechniesz, wiesz?
507. [Kwestia głosowa [battle_break_10916_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_break_10916_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Kwestia głosowa [battle_break_10916_1] (Staggered)] 이런 미친…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_break_10916_1].dlg
   limit: do 120 znaków
   EN: You've gotta be fucking kidding me...
   PL: Ty cholerny…
509. [Kwestia głosowa [battle_kill_10916_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_kill_10916_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Kwestia głosowa [battle_kill_10916_1] (Enemy Killed)] 하! 다음.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_kill_10916_1].dlg
   limit: do 120 znaków
   EN: Hah! Next!
   PL: Ha! Następny.
511. [Kwestia głosowa [battle_dead_10916_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_dead_10916_1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Kwestia głosowa [battle_dead_10916_1] (Death)] …내가, 내가 졌다고…? 이게 뭔… 개…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_dead_10916_1].dlg
   limit: do 120 znaków
   EN: ... I... How could I... lose...? What... the fu...
   PL: …Ja, ja przegrałam…? Co to… za psie…
513. [Kwestia głosowa [choice_success_p_10916_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=choice_success_p_10916_2].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
514. [Kwestia głosowa [choice_success_p_10916_2] (Check Passed)] 하. 고작 이걸 못 해서 부탁했니? 다음부터 이런 건 교본한테 시켜.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=choice_success_p_10916_2].dlg
   limit: do 120 znaków
   EN: *scoff* <i>This</i> is what you needed me for? Get Textbook to run your errands next time.
   PL: Ha. Nie dałeś rady czegoś takiego i przyszedłeś prosić? Następnym razem takie rzeczy zlecaj Podręcznikowi.
515. [Kwestia głosowa [choice_fail_n_10916_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=choice_fail_n_10916_1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
516. [Kwestia głosowa [choice_fail_n_10916_1] (Check Failed)] 몰라… 시발, 내가 이딴 것까지 알아야 돼?
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=choice_fail_n_10916_1].dlg
   limit: do 120 znaków
   EN: Fuck if I know... Do I have to bother knowing shit like this...?
   PL: Nie wiem… szlag, mam się jeszcze na tym znać?
517. [Kwestia głosowa [battle_clear_10916_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_clear_10916_1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
518. [Kwestia głosowa [battle_clear_10916_1] (Victory Cry)] …손가락에서 원했다는 검이 이거야? 이딴 쓰레기통 하나 만들려고, 우리가 여태까지 쌩으로 그 지랄을 했다니… 하, 웃기지도 않네.\n히스클리프. 꼴값 떨지 말고 일어나. 중앙 쪽에 연락 넣을 테니까, 뒈진 놈들 누구누구 있는지 확인해.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_clear_10916_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... So <i>this</i> is the "Blade" the Fingers were clamorin' for? All this time, we busted our asses just for some fuckin' landfill? Hah, what a sick joke... And it doesn't even have a punchline.\nHey, Heathcliff—on your feet, don't be a bitch! I'm callin' up Central. Ya go check which of the poor motherfuckers bought the farm.
   PL: …To ma być miecz, którego chciały Palce? Żeby zrobić taki śmietnik, harowaliśmy na sucho przez cały ten czas… ha, nawet nie śmieszne.\nHeathcliff. Nie wygłupiaj się, wstawaj. Dam znać do centrali, a ty sprawdź, kto zdechł.
519. [Kwestia głosowa [battle_clear_ex_10916_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_clear_ex_10916_1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
520. [Kwestia głosowa [battle_clear_ex_10916_1] (Extra Conditions Fulfilled)] …왜? 놀랐어? 내가 말했잖아. 난 듀엘에서도, 일기토에서도 져본 적 없다고.
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_clear_ex_10916_1].dlg
   limit: do 120 znaków
   EN: ... What, surprised? Told ya, didn't I? I don't lose duels. Never have, never will.
   PL: …Co? Zdziwiony? Przecież mówiłam. Nie przegrałam ani w Duelu, ani w walce jeden na jeden.
521. [Kwestia głosowa [battle_defeat_10916_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_defeat_10916_1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Kwestia głosowa [battle_defeat_10916_1] (Defeat Wail)] 너… 너…! 히스클리프, 네가… 네가 감히 나를… 커헉…
   źródło: PersonalityVoiceDlg/Voice_Rodion_KumoThumb_10916.json :: dataList[id=battle_defeat_10916_1].dlg
   limit: do 120 znaków
   EN: You... you little...! Heathcliff... You... You dare betray me, after everything...? Gah...
   PL: Ty… ty…! Heathcliff, ty… jak śmiesz mnie… Khhh…

## [000] Haute Couture:: Alteration Shop — Rodion — 오트쿠튀르:: 수선실
- ID Tożsamości: `10917` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 72 · szybkość: 2–6 / 4–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Charge, Tremor

523. [Karta Tożsamości — tytuł] 오트쿠튀르::\n수선실
   źródło: Personalities.json :: dataList[id=10917].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nAlteration Shop
   PL: Haute Couture::\nPracownia przeróbek
524. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities.json :: dataList[id=10917].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities.json :: dataList[id=10917].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
526. [Karta Tożsamości — opis] 로쟈의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=10917].desc
   limit: do 120 znaków
   EN: Rodion's 17th Identity
   PL: Siedemnasta Tożsamość Rodion
527. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 르투슈(Retouche)
   źródło: Skills_personality-09.json :: dataList[id=1091701].levelList[level=1].name ; dataList[id=1091701].levelList[level=2].name ; dataList[id=1091701].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 6 · monety: 1 (+6)
   limit: do 40 znaków
   EN: Retouche
   PL: Retouche
528. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] 대상이 아군이면, [Charge] 횟수 3, [AttackUp] 1 부여\n[EndSkill] 대상이 아군이면 아래 효과 발동 (턴당 1회)\n- 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1)\n- [NoirScissorShield] 1 부여\n- 대상이 [PersonalityCharge]이면, [Enhancement] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091701].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly], [EndSkill], [Charge], [AttackUp], [NoirScissorShield], [PersonalityCharge], [Enhancement]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [EndSkill] = [공격 종료시] / [Attack End]; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [PersonalityCharge] = 충전 인격 / Charge Identity …
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] If target is an ally, apply +3 [Charge] Count and 1 [AttackUp]\n[EndSkill] If target is an ally, activate the following effects (once per turn):\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n- Apply 1 [NoirScissorShield]\n- If target is [PersonalityCharge], apply 1 [Enhancement]
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] Jeśli cel to sojusznik, nakłada: [Charge] (licznik +3), [AttackUp] 1\n[EndSkill] Jeśli cel to sojusznik, działają poniższe efekty (1 raz na turę)\n- Nakłada Tarczę równą 5% maks. HP tej jednostki (min. 1)\n- Nakłada: [NoirScissorShield] 1\n- Jeśli cel to [PersonalityCharge], nakłada: [Enhancement] 1
529. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] 대상이 아군이면, [Charge] 횟수 <style="highlight">4</style>, [AttackUp] 1 부여\n[EndSkill] 대상이 아군이면 아래 효과 발동 (턴당 1회)\n- 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1)\n- [NoirScissorShield] 1 부여\n- 대상이 [PersonalityCharge]이면, [Enhancement] 1 부여<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091701].levelList[level=2].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [CantChangeTarget], [SupportAlly], [EndSkill], [Charge], [AttackUp], [NoirScissorShield], [PersonalityCharge], [Enhancement]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [EndSkill] = [공격 종료시] / [Attack End]; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [PersonalityCharge] = 충전 인격 / Charge Identity …
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] If target is an ally, apply +<style="highlight">4</style> [Charge] Count and 1 [AttackUp]\n[EndSkill] If target is an ally, activate the following effects (once per turn):\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n- Apply 1 [NoirScissorShield]\n- If target is [PersonalityCharge], apply 1 [Enhancement]<style="highlight"></style>
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] Jeśli cel to sojusznik, nakłada: [Charge] (licznik +<style="highlight">4</style>), [AttackUp] 1\n[EndSkill] Jeśli cel to sojusznik, działają poniższe efekty (1 raz na turę)\n- Nakłada Tarczę równą 5% maks. HP tej jednostki (min. 1)\n- Nakłada: [NoirScissorShield] 1\n- Jeśli cel to [PersonalityCharge], nakłada: [Enhancement] 1<style="highlight"></style>
530. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] 대상이 아군이면, [Charge] 횟수 4, [AttackUp] 1 부여\n[EndSkill] 대상이 아군이면 아래 효과 발동 <style="highlight">(턴당 2회)</style>\n- 자신의 최대 체력의 <style="highlight">10%</style>만큼 보호막 부여 (최소 1)\n- [NoirScissorShield] 1 부여\n- 대상이 [PersonalityCharge]이면, [Enhancement] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091701].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [CantChangeTarget], [SupportAlly], [EndSkill], [Charge], [AttackUp], [NoirScissorShield], [PersonalityCharge], [Enhancement]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [EndSkill] = [공격 종료시] / [Attack End]; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [PersonalityCharge] = 충전 인격 / Charge Identity …
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] If target is an ally, apply +4 [Charge] Count and 1 [AttackUp]\n[EndSkill] If target is an ally, activate the following effects <style="highlight">(2 times per turn)</style>:\n- Apply Shield equal to <style="highlight">10%</style> of this unit's max HP (min 1)\n- Apply 1 [NoirScissorShield]\n- If target is [PersonalityCharge], apply 2 [Enhancement]
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n\n[EndSkill] Jeśli cel to sojusznik, nakłada: [Charge] (licznik +4), [AttackUp] 1\n[EndSkill] Jeśli cel to sojusznik, działają poniższe efekty <style="highlight">(2 razy na turę)</style>\n- Nakłada Tarczę równą <style="highlight">10%</style> maks. HP tej jednostki (min. 1)\n- Nakłada: [NoirScissorShield] 1\n- Jeśli cel to [PersonalityCharge], nakłada: [Enhancement] 2
531. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 고정 그리고 패턴 따라 재단
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=1].name ; dataList[id=1091702].levelList[level=2].name ; dataList[id=1091702].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Pin and Trim Along the Patterns
   PL: Przypiąć i skroić według wykroju
532. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [StartBattle] 자신을 제외한 편성 순서가 가장 빠른 아군 1명 (충전 인격 우선)에게 [AttackUp] 2, 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1. 턴당 1회)\n- [PersonalityCharge]이면 [AttackUp] 1, 자신의 최대 체력의 5%만큼 보호막 추가 부여\n\n[WhenUse] 대상의 [Vibration] 위력이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수를 5 소모하여, 최종 위력 +2
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=1].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [PersonalityCharge], [WhenUse], [Vibration], [ChargeKhakiAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [PersonalityCharge] = 충전 인격 / Charge Identity; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [StartBattle] Apply the following effects to 1 other ally with the earliest Deployment Order (prioritizes [PersonalityCharge]; once per turn):\n- Apply 2 [AttackUp]\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n- If the said Identity is [PersonalityCharge], apply an additional 1 [AttackUp] and Shield equal to 5% of this unit's max HP\n\n[WhenUse] If target has 6+ [Vibration] Potency, Coin Power +1\n[WhenUse] Consume 5 [ChargeKhakiAlly] Count to gain Final Power +2
   PL: [StartBattle] Nakłada na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku): [AttackUp] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)\n- Jeśli to [PersonalityCharge], nakłada dodatkowo: [AttackUp] 1 i Tarczę równą 5% maks. HP tej jednostki\n\n[WhenUse] Jeśli moc efektu [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zużywa: [ChargeKhakiAlly] (licznik 5), by moc końcowa +2
533. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeKhakiAlly] 횟수 6 증가
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeKhakiAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] Gain +6 [ChargeKhakiAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeKhakiAlly] (licznik +6)
534. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [StartBattle] <style="highlight">자신과</style> 자신을 제외한 편성 순서가 가장 빠른 아군 1명 (충전 인격 우선)에게 [AttackUp] 2, 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1. 턴당 1회)\n- [PersonalityCharge]이면 [AttackUp] 1, 자신의 최대 체력의 5%만큼 보호막 추가 부여\n\n[WhenUse] 대상의 [Vibration] 위력이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수를 5 소모하여, 최종 위력 +2
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=2].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [AttackUp], [PersonalityCharge], [WhenUse], [Vibration], [ChargeKhakiAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [PersonalityCharge] = 충전 인격 / Charge Identity; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [StartBattle] Apply the following effects to <style="highlight">this unit and</style> 1 other ally with the earliest Deployment Order (prioritizes [PersonalityCharge]; once per turn):\n- Apply 2 [AttackUp]\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n- If the said Identity is [PersonalityCharge], apply an additional 1 [AttackUp] and Shield equal to 5% of this unit's max HP\n\n[WhenUse] If target has 6+ [Vibration] Potency, Coin Power +1\n[WhenUse] Consume 5 [ChargeKhakiAlly] Count to gain Final Power +2
   PL: [StartBattle] Nakłada na <style="highlight">siebie i</style> na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku): [AttackUp] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)\n- Jeśli to [PersonalityCharge], nakłada dodatkowo: [AttackUp] 1 i Tarczę równą 5% maks. HP tej jednostki\n\n[WhenUse] Jeśli moc efektu [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zużywa: [ChargeKhakiAlly] (licznik 5), by moc końcowa +2
537. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeKhakiAlly] 횟수 6 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1091702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeKhakiAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] Gain +6 [ChargeKhakiAlly] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [ChargeKhakiAlly] (licznik +6)<style="highlight"></style>
538. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1091702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)<style="highlight"></style>
539. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1091702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
540. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [StartBattle] 자신과 자신을 제외한 편성 순서가 가장 빠른 아군 (충전 인격 우선) 1명, <style="highlight">현재 체력 비율이 가장 낮은 아군 1명</style>에게 [AttackUp] 2, 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1. 턴당 1회)\n- [PersonalityCharge]이면 [AttackUp] 1, 자신의 최대 체력의 5%만큼 보호막 추가 부여\n\n<style="highlight">[WhenUse] 대상의 [Vibration] 위력 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수를 5 소모하여, 최종 위력 +2
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=4].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [AttackUp], [PersonalityCharge], [WhenUse], [Vibration], [ChargeKhakiAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [PersonalityCharge] = 충전 인격 / Charge Identity; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [StartBattle] Apply the following effects to this unit, 1 other ally with the earliest Deployment Order (prioritizes [PersonalityCharge]), <style="highlight">and 1 ally with the lowest current HP percentage</style> (once per turn):\n- Apply 2 [AttackUp]\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n- If the said ally is [PersonalityCharge], apply an additional 1 [AttackUp] and Shield equal to 5% of this unit's max HP\n\n<style="highlight">[WhenUse] Coin Power +1 for every 6 [Vibration] Potency on target (max 2)</style>\n[WhenUse] Consume 5 [ChargeKhakiAlly] Count to gain Final Power +2
   PL: [StartBattle] Nakłada na siebie, 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) <style="highlight">i 1 sojusznika z najniższym odsetkiem HP</style>: [AttackUp] 2 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)\n- Jeśli to [PersonalityCharge], nakłada dodatkowo: [AttackUp] 1 i Tarczę równą 5% maks. HP tej jednostki\n\n<style="highlight">[WhenUse] Za każde 6 pkt mocy efektu [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Zużywa: [ChargeKhakiAlly] (licznik 5), by moc końcowa +2
541. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [AmberResistDown] 1 부여 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091702].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AmberResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AmberResistDown] = 나태 내성 약화 / Sloth Resist Down
   EN: [OnSucceedAttack] Inflict 1 [AmberResistDown] (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [AmberResistDown] 1 (1 raz na turę)<style="highlight"></style>
542. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 쿠페 당 르 비에
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].name ; dataList[id=1091703].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Coupez dans le Biais
   PL: Coupez dans le Biais
543. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 자신의 [NoirScissorCut] 1당 피해량 +15% (최대 30%)\n\n[StartBattle] 자신을 제외한 편성 순서가 가장 빠른 아군 (충전 인격 우선) 1명, 현재 체력 비율이 가장 낮은 아군 1명에게 [NoirScissorShield] 1을 부여하고, 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1. 턴당 1회)\n\n[WhenUse] 대상의 [Vibration] 위력이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeKhakiAlly] 위력 3당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수를 5 소모하여, 최종 위력 +2\n\n[EndSkill] 자신의 [ChargeKhakiAlly] 횟수 5 증가
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n, [NoirScissorCut], [StartBattle], [NoirScissorShield], [WhenUse], [Vibration], [ChargeKhakiAlly], [EndSkill], [PersonalityCharge]
   znaczenie tagów: [NoirScissorCut] = 꽃가위 / Blossom Scissors; [StartBattle] = [전투 시작시] / [Combat Start]; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting; [EndSkill] = [공격 종료시] / [Attack End]; [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Deal +15% damage for every [NoirScissorCut] on self (max 30%)\n\n[StartBattle] Apply the following effects to 1 other ally with the earliest Deployment Order (prioritizes [PersonalityCharge]) and 1 ally with the lowest current HP percentage (once per turn):\n- Apply 1 [NoirScissorShield]\n- Apply Shield equal to 5% of this unit's max HP (min 1)\n\n[WhenUse] If target has 6+ [Vibration] Potency, Coin Power +1\n[WhenUse] Final Power +1 for every 3 [ChargeKhakiAlly] Potency (max 2)\n[WhenUse] Consume 5 [ChargeKhakiAlly] Count to gain Final Power +2\n\n[EndSkill] Gain +5 [ChargeKhakiAlly] Count
   PL: Za każdy punkt efektu [NoirScissorCut] na sobie: obrażenia +15% (maks. 30%)\n\n[StartBattle] Nakłada na 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) i 1 sojusznika z najniższym odsetkiem HP: [NoirScissorShield] 1 oraz Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)\n\n[WhenUse] Jeśli moc efektu [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Za każde 3 pkt mocy efektu [ChargeKhakiAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Zużywa: [ChargeKhakiAlly] (licznik 5), by moc końcowa +2\n\n[EndSkill] Zyskuje: [ChargeKhakiAlly] (licznik +5)
544. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1091703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 444 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
545. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [NoirScissorAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1091703].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirScissorAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirScissorAlly] = 마름질 표식 / Mark of Shearing
   EN: [OnSucceedAttack] Inflict 1 [NoirScissorAlly]
   PL: [OnSucceedAttack] Nakłada: [NoirScissorAlly] 1
546. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1091703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
547. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [NoirScissorAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1091703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1091703].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [ChargeKhakiAlly] 횟수가 5 이상이면, 5를 소모하여 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1091703].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeKhakiAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 5+ [ChargeKhakiAlly] Count, consume 5 [ChargeKhakiAlly] Count to trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli licznik efektu [ChargeKhakiAlly] na sobie wynosi co najmniej 5, zużywa 5, by wywołać: [VibrationExplosion]. [Vibration] celu: licznik -1
550. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 [NoirScissorCut] 1당 피해량 <style="highlight">+30% (최대 60%)</style>\n\n[StartBattle] 자신과 자신을 제외한 편성 순서가 가장 빠른 아군 (충전 인격 우선) 1명, 현재 체력 비율이 가장 낮은 아군 1명에게 [NoirScissorShield] 1을 부여하고, 자신의 최대 체력의 <style="highlight">10%</style>만큼 보호막 부여 (최소 1. 턴당 1회)\n\n<style="highlight">[WhenUse] 대상의 [Vibration] 위력 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeKhakiAlly] 위력 3당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수를 5 소모하여, 최종 위력 +2\n\n[EndSkill] 자신의 [ChargeKhakiAlly] 횟수 5 증가
   źródło: Skills_personality-09.json :: dataList[id=1091703].levelList[level=4].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [NoirScissorCut], [StartBattle], [NoirScissorShield], [WhenUse], [Vibration], [ChargeKhakiAlly], [EndSkill], [PersonalityCharge]
   znaczenie tagów: [NoirScissorCut] = 꽃가위 / Blossom Scissors; [StartBattle] = [전투 시작시] / [Combat Start]; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting; [EndSkill] = [공격 종료시] / [Attack End]; [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Deal <style="highlight">+30%</style> damage for every [NoirScissorCut] on self <style="highlight">(max 60%)</style>\n\n[StartBattle] Apply the following effects to this unit, 1 other ally with the earliest Deployment Order (prioritizes [PersonalityCharge]), and 1 ally with the lowest current HP percentage (once per turn):\n- Apply 1 [NoirScissorShield]\n- Apply Shield equal to <style="highlight">10%</style> of this unit's max HP (min 1)\n\n<style="highlight">[WhenUse] Coin Power +1 for every 6 [Vibration] Potency on target (max 2)</style>\n[WhenUse] Final Power +1 for every 3 [ChargeKhakiAlly] Potency (max 2)\n[WhenUse] Consume 5 [ChargeKhakiAlly] Count to gain Final Power +2\n\n[EndSkill] Gain +5 [ChargeKhakiAlly] Count
   PL: Za każdy punkt efektu [NoirScissorCut] na sobie: obrażenia <style="highlight">+30% (maks. 60%)</style>\n\n[StartBattle] Nakłada na siebie, 1 innego sojusznika o najwcześniejszej pozycji w składzie (najpierw Tożsamości Ładunku) i 1 sojusznika z najniższym odsetkiem HP: [NoirScissorShield] 1 oraz Tarczę równą <style="highlight">10%</style> maks. HP tej jednostki (min. 1; 1 raz na turę)\n\n<style="highlight">[WhenUse] Za każde 6 pkt mocy efektu [Vibration] celu: moc monety +1 (maks. 2)</style>\n[WhenUse] Za każde 3 pkt mocy efektu [ChargeKhakiAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Zużywa: [ChargeKhakiAlly] (licznik 5), by moc końcowa +2\n\n[EndSkill] Zyskuje: [ChargeKhakiAlly] (licznik +5)
551. [Umiejętność 4 (×0) (ulepszenie 1) — nazwa] 패턴 따기
   źródło: Skills_personality-09.json :: dataList[id=1091705].levelList[level=1].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 6 · monety: 1 (+3)
   limit: do 40 znaków
   EN: Patterning
   PL: Kopiowanie wykroju
552. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수 3 증가
   źródło: Skills_personality-09.json :: dataList[id=1091705].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [ChargeKhakiAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [CantDuel]\n[WhenUse] Gain +3 [ChargeKhakiAlly] Count
   PL: [CantDuel]\n[WhenUse] Zyskuje: [ChargeKhakiAlly] (licznik +3)
553. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeKhakiAlly] 위력이 3 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeKhakiAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [OnSucceedAttack] At 3+ [ChargeKhakiAlly] Potency, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Przy mocy efektu [ChargeKhakiAlly] min. 3: ponowne użycie monety (1 raz na umiejętność)
554. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-09.json :: dataList[id=1091705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [NoirScissorAlly] 1 부여
   źródło: Skills_personality-09.json :: dataList[id=1091705].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Umiejętność 5 (×0) (ulepszenie 1) — nazwa] 오려내기
   źródło: Skills_personality-09.json :: dataList[id=1091706].levelList[level=1].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 7 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Cutout
   PL: Wycięcie
557. [Umiejętność 5 (×0) (ulepszenie 1) — opis] [CantDuel]\n[WhenUse] 자신의 [ChargeKhakiAlly] 위력 3당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeKhakiAlly] 횟수 5 증가\n\n[EndSkill] 대상의 [NoirScissorAlly] 2 소모\n[EndSkill] [NoirScissorCut] 1 얻음
   źródło: Skills_personality-09.json :: dataList[id=1091706].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [ChargeKhakiAlly], [EndSkill], [NoirScissorAlly], [NoirScissorCut]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting; [EndSkill] = [공격 종료시] / [Attack End]; [NoirScissorAlly] = 마름질 표식 / Mark of Shearing; [NoirScissorCut] = 꽃가위 / Blossom Scissors
   EN: [CantDuel]\n[WhenUse] Final Power +1 for every 3 [ChargeKhakiAlly] Potency (max 2)\n[WhenUse] Gain +5 [ChargeKhakiAlly] Count\n\n[EndSkill] Consume 2 [NoirScissorAlly] on target\n[EndSkill] Gain 1 [NoirScissorCut]
   PL: [CantDuel]\n[WhenUse] Za każde 3 pkt mocy efektu [ChargeKhakiAlly] na sobie: moc końcowa +1 (maks. 2)\n[WhenUse] Zyskuje: [ChargeKhakiAlly] (licznik +5)\n\n[EndSkill] Zużywa: [NoirScissorAlly] 2 (na celu)\n[EndSkill] Zyskuje: [NoirScissorCut] 1
558. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-09.json :: dataList[id=1091706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-09.json :: dataList[id=1091706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 401 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Obrona (ulepszenia 1,4) — nazwa] 트리밍
   źródło: Skills_personality-09.json :: dataList[id=1091704].levelList[level=1].name ; dataList[id=1091704].levelList[level=4].name
   kontekst: grzech: Sloth · typ: obrona: kontra · moc bazowa: 7 · monety: 1 (+4)
   limit: do 40 znaków
   EN: Trimming
   PL: Trimming
561. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] 자신의 [ChargeKhakiAlly] 횟수 5 증가 (턴당 2회)\n[StartBattle] 자신과 자신을 제외한 현재 체력 비율이 가장 낮은 아군 2명에게 자신의 최대 체력의 5%만큼 보호막 부여 (최소 1. 턴당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091704].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [ChargeKhakiAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting
   EN: [DuelCounter]\n[StartBattle] Gain +5 [ChargeKhakiAlly] Count (2 times per turn)\n[StartBattle] Apply Shield equal to 5% of this unit's max HP to this unit and 2 other allies with the lowest current HP percentage (min 1, once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje: [ChargeKhakiAlly] (licznik +5) (2 razy na turę)\n[StartBattle] Nakłada na siebie i 2 innych sojuszników z najniższym odsetkiem HP Tarczę równą 5% maks. HP tej jednostki (min. 1; 1 raz na turę)
562. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-09.json :: dataList[id=1091704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1091704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle] 자신의 [ChargeKhakiAlly] 횟수 5 증가 (턴당 2회)\n[StartBattle] 자신과 자신을 제외한 현재 체력 비율이 가장 낮은 아군 2명에게 자신의 최대 체력의 <style="highlight">10%</style>만큼 보호막 부여 (최소 1. 턴당 1회)\n\n<style="highlight">[WhenUse] 자신의 [ChargeKhakiAlly] 횟수 5당 합 위력 +1 (최대 4)</style>
   źródło: Skills_personality-09.json :: dataList[id=1091704].levelList[level=4].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [ChargeKhakiAlly], [WhenUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeKhakiAlly] = 표류 관성 / Inertia of Drifting; [WhenUse] = [사용시] / [On Use]
   EN: [DuelCounter]\n[StartBattle] Gain +5 [ChargeKhakiAlly] Count (2 times per turn)\n[StartBattle] Apply Shield equal to <style="highlight">10%</style> of this unit's max HP to this unit and 2 other allies with the lowest current HP percentage (min 1, once per turn)\n\n<style="highlight">[WhenUse] Clash Power +1 for every 5 [ChargeKhakiAlly] Count (max 4)</style>
   PL: [DuelCounter]\n[StartBattle] Zyskuje: [ChargeKhakiAlly] (licznik +5) (2 razy na turę)\n[StartBattle] Nakłada na siebie i 2 innych sojuszników z najniższym odsetkiem HP Tarczę równą <style="highlight">10%</style> maks. HP tej jednostki (min. 1; 1 raz na turę)\n\n<style="highlight">[WhenUse] Za każde 5 pkt licznika efektu [ChargeKhakiAlly] na sobie: siła starcia +1 (maks. 4)</style>
564. [Pasywka bojowa (od ulepszenia 1) — nazwa] 표류 관성
   źródło: Passives.json :: dataList[id=1091702].name
   limit: do 40 znaków
   EN: Inertia of Drifting
   PL: Bezwład Dryfu
565. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [ChargeKhaki] 횟수를 10 소모할 때마다 [ChargeKhaki] 위력 1 얻음\n\n자신을 제외한 [NoirScissorShield]을 보유한 아군의 공격 종료시 대상에게 '패턴 따기' 발동 (턴당 1회)\n- [BeforeUse] 발동 대상의 [NoirScissorAlly]이 2 이상이면 대신 '오려내기'로 발동 (턴당 1회)
   źródło: Passives.json :: dataList[id=1091702].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki], [NoirScissorShield], [BeforeUse], [NoirScissorAlly]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting; [NoirScissorShield] = 두 가위 / Second is Welcome-snipping; [BeforeUse] = [사용전] / [Before Use]; [NoirScissorAlly] = 마름질 표식 / Mark of Shearing
   EN: Gain 1 [ChargeKhaki] Potency for every 10 cumulative [ChargeKhaki] Count this unit consumes in this Encounter\n\nAt Attack End of another ally that has [NoirScissorShield], activate "Patterning" against the said ally's target (once per turn)\n- [BeforeUse] If the said target has 2+ [NoirScissorAlly], activate as "Cutout" instead (once per turn)
   PL: Za każde łącznie 10 pkt licznika efektu [ChargeKhaki] zużyte w walce zyskuje: [ChargeKhaki] (moc +1)\n\nPo ataku innego sojusznika z efektem [NoirScissorShield] aktywuje na jego celu ‘Kopiowanie wykroju’ (1 raz na turę)\n- [BeforeUse] Jeśli [NoirScissorAlly] tego celu wynosi co najmniej 2, zamiast tego aktywuje ‘Wycięcie’ (1 raz na turę)
566. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 추가 공격 발동
   źródło: Passives.json :: dataList[id=1091702].summary
   limit: do 120 znaków
   EN: Activate additional attack
   PL: Aktywuje dodatkowy atak
567. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 1× Envy) — nazwa] 수선실의 꽃가위 소리
   źródło: Passives.json :: dataList[id=1091701].name
   limit: do 70 znaków
   EN: Snipping in the Alteration Shop are Blossom Scissors
   PL: W pracowni krawieckiej szczękają kwietne nożyce
568. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 1× Envy) — opis] 턴 종료시 자신의 [ChargeKhaki] 횟수만큼 다음 턴에 보호막 얻음\n자신의 [ChargeKhaki] 위력이 2/3/5 이상이면, 기본 스킬 최종 위력 +1/+2/+3
   źródło: Passives.json :: dataList[id=1091701].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeKhaki]
   znaczenie tagów: [ChargeKhaki] = 표류 관성 / Inertia of Drifting
   EN: Turn End: Gain Shield next turn equal to [ChargeKhaki] Count\nAt 2+/3+/5+ [ChargeKhaki] Potency, Base Skill Final Power +1/+2/+3
   PL: Koniec tury: na następną turę Tarcza równa licznikowi efektu [ChargeKhaki]\nPrzy mocy efektu [ChargeKhaki] min. 2/3/5: moc końcowa umiejętności podstawowych +1/+2/+3
569. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 1× Envy) — podsumowanie] 기본 스킬 최종 위력 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1091701].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Gain Base Skill Final Power
   PL: Wzrost mocy końcowej umiejętności podstawowych[TabExplain]
570. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Sloth) — nazwa] 한 가위
   źródło: Passives.json :: dataList[id=1091721].name
   limit: do 40 znaków
   EN: First is Thanks-snipping
   PL: Dziękczynne ciachnięcie
571. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Sloth) — opis] 속도가 가장 빠른 아군 1명의 참격 기본 스킬 피해량 +10%
   źródło: Passives.json :: dataList[id=1091721].desc
   limit: do 120 znaków
   EN: 1 ally with the fastest Speed deals +10% damage using Slash Base Skills
   PL: 1 sojusznik z najwyższą szybkością: obrażenia podstawowych umiejętności typu Cięcie +10%
572. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Sloth) — podsumowanie] 추가 참격 피해
   źródło: Passives.json :: dataList[id=1091721].summary
   limit: do 120 znaków
   EN: Bonus Slash damage
   PL: Dodatkowe obrażenia od Cięcia
573. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Sloth) — tekst klimatyczny] 가위 중 아끼는 단 한 가위를 당신에게도.
   źródło: Passives.json :: dataList[id=1091721].flavor
   limit: do 120 znaków
   EN: The single pair dearest to me, above all the rest... will be yours as well.
   PL: Ze wszystkich nożyc te jedne, najdroższe… niech będą także dla ciebie.
574. [Kwestia głosowa [get_10917_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=get_10917_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Kwestia głosowa [get_10917_1] (Identity Acquisition)] 어깨선이 조금 처졌고, 소매는 한 뼘쯤 짧아. 옷깃에 튀어나온 올은 자르는 편이 깔끔할 테고.\n후후, 손볼 데가 참 많은 고객님이네. 어디부터 고쳐줄까?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=get_10917_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Shoulder seams hanging a touch too low... hems of the arm a span too short. And that loose thread sticking out of your collar would look much cleaner snipped away.\nFuhu~ Lots of work to be done, this customer. So, which part would you like to have altered first?
   PL: Szew na ramieniu trochę opadł, a rękaw jest za krótki o dobrą piędź. Nitkę, co sterczy z kołnierza, lepiej obciąć, będzie schludniej.\nHm, hm, sporo przy tobie roboty, kliencie. Od czego mam zacząć?
576. [Kwestia głosowa [lobby_morning_10917_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_morning_10917_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Kwestia głosowa [lobby_morning_10917_1] (Morning Greeting)] 정문에도 빛이 들어오는 걸 보니, 투피스가 다른 곳으로 간 모양이야. 그 말은 즉… 기약 없이 기다리던 르누아르의 고객들이 앞다투어 이곳으로 온다는 뜻이지.\n…이방인을 썩 반기진 않을 거야. 사야할 것을 샀다면, 이만 이곳을 떠나도록 해.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_morning_10917_1].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh, the light's finally reaching the front door—Two-piece must've cleared out. And that means... every Noir customer who's been waiting forever for me to open is about to rush this place at once.\n... The Noirs are not so fond of strangers. Buy what you need and be on your way while you still can.
   PL: Skoro światło dociera już do głównego wejścia, Two-piece pewnie poszli gdzie indziej. A to znaczy… że klienci Le Noir, którzy czekali w nieskończoność, zaraz się tu zlecą na wyścigi.\n…Obcych raczej nie powitają z radością. Jeśli kupiłeś, co trzeba, lepiej już stąd idź.
578. [Kwestia głosowa [lobby_noon_10917_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_noon_10917_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Kwestia głosowa [lobby_noon_10917_1] (Afternoon Greeting)] 이 시간이면, 머리 위로 쏟아지는 햇살이 유난히 포근해. 눈을 뜨지 못할 만큼, 따스하게 쏟아져서…\n가끔은 손님이 오는 것도 잊고 꾸벅 잠들어버릴 것만 같아.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_noon_10917_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The sun feels especially gentle at this hour. It warms my hair and shoulders so, so cozily that I can hardly keep my eyes open...\nIf I'm not careful, I may doze off and forget that anyone ever came into the shop.
   PL: O tej porze promienie słońca, które leją się na głowę, są wyjątkowo miłe. Spływają tak ciepło, że aż nie da się otworzyć oczu…\nCzasem mam wrażenie, że zapomnę o klientach i po prostu przysnę.
580. [Kwestia głosowa [lobby_night_10917_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_night_10917_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Kwestia głosowa [lobby_night_10917_1] (Evening Greeting)] 이번 시즌 예약은 이미 마감됐어. 가볍게 덧대거나 꿰매어주는 건 가능하지만… 수준 높은 원단을 원한다면 기다림의 시간을 가져야 할 거야.\n이곳에는 이제 변변찮은 실밖에 남지 않아서… 단아하고 세련된 원단을 만들 수 없거든.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=lobby_night_10917_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This season's bookings are already closed. I can still patch a tear or stitch up something simple, but... if you're after quality fabric, you'll have to settle in for a wait.\nThere isn't much left here besides second-rate thread, and no amount of skill can coax fabrics of elegance and style out of that.
   PL: Zapisy na ten sezon są już zamknięte. Mogę coś lekko podszyć albo zacerować… ale jeśli chcesz materiału najwyższej jakości, musisz uzbroić się w cierpliwość.\nZostały mi tu już tylko marne nici… a z nich nie zrobię skromnego i wytwornego materiału.
582. [Kwestia głosowa [smalltalk_10917_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Kwestia głosowa [smalltalk_10917_1] (Chatter #1)] 여긴 다른 매장처럼 화려한 옷을 파는 곳이 아니야. 완성된 것을 걸고 뽐내는 자리가 아니거든.\n대신 내가 묵묵히 깁어온 원단을 팔고 있지. 굵은 실로 짠 튼튼한 천은 어떠니? 마음에 들지 않는다면 얇고 가벼운 격자무늬 천도 준비되어 있어.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_1].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As you can see, this place you've stumbled into is quite unlike the other stores. This isn't a place of exhibition, nor is it a place for finalized pieces. This is where I sell the fabrics I've been sitting here patching up in silence. Want something sturdy with fray-resistant fabric? Or if that doesn't suit your taste, I could find you a lighter checked fabric waiting to be given shape.
   PL: To nie jest sklep z efektownymi ubraniami jak inne. Tu nie wiesza się gotowych rzeczy, żeby się nimi chwalić.\nZa to sprzedaję materiały, które w ciszy cerowałam. Może mocne płótno tkane z grubej nici? A jeśli nie przypadnie ci do gustu, mam też cienką, lekką tkaninę w kratę.
584. [Kwestia głosowa [smalltalk_10917_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_2].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Kwestia głosowa [smalltalk_10917_2] (Chatter #2)] 엉킬 대로 엉켜 손쓸 수 없게 된 것들, 너무나 두터워 끼어들 틈조차 없는 것들. 백화점에는 아직 다듬어지지 않은 올이 너무나 많아. 그런 올들이 눈에 띌 때면 자꾸만 잘라내고 싶어져. 그게… 무엇이든 말이야.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_2].dlg
   limit: do 440 znaków
   EN: Some threads have knotted themselves past the point of untangling. Others are packed so densely that there isn't room to slip the shears through. This department store is littered with loose ends and lint that nobody has bothered to trim. Every time I spot one, I feel the urge to take my scissors to it... Whatever that loose end happens to be.
   PL: Rzeczy splątane tak, że nic już się z nimi nie zrobi, i rzeczy tak grube, że ostrze nie znajdzie szczeliny. W domu towarowym wciąż jest tyle nieobrobionych nitek. Kiedy któraś wpadnie mi w oko, aż mnie świerzbi, żeby ją obciąć. Cokolwiek… to by było.
586. [Kwestia głosowa [smalltalk_10917_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_3].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Kwestia głosowa [smalltalk_10917_3] (Chatter #3)] 요즘 들어 황금송진에서 새어 나오는 빛을 우러러보는 자들이 늘어난 것 같아. 르누아르의 엄중한 목소리만으론 부족했던 걸까…?\n하긴 추위에 떨 때는 햇살만큼 따스하고 포근한 게 없었지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_3].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The light leaking from the Golden Resin has been drawing more worshipers these days. Did they need more than what the stern Voice of Le Noir could give them...?\nThen again, nothing feels quite as warm or comforting as sunlight when you're freezing your fingers off.
   PL: Ostatnio chyba przybywa tych, którzy z czcią wpatrują się w światło sączące się ze Złotej Żywicy. Surowy Głos Le Noir im nie wystarczał…?\nZresztą, kiedy człowiek drży z zimna, nie ma nic cieplejszego i milszego od promieni słońca.
588. [Kwestia głosowa [smalltalk_10917_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_4].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Kwestia głosowa [smalltalk_10917_4] (Post-Uptie Chat 1)] 붉은 것들에 대한 소문은 들었어. 후후. 내면을 붉은 실로 꿰어놓으니, 겉으로 보이는 속셈마저도 참 뻔하더라.\n 아마 그들은 오래지 않아 나를 잘라내려 할 거야. 내가 가진 황금원단이 탐나서, 그리고 내가 앞으로 지어낼 모든 옷들이 두려워서 말이지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_4].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh, I've heard all about those red ones. *chuckle* The thread they've stitched their innards with is so conspicuously crimson that their intentions are showing through the exterior... and it can't be more obvious.\nSooner or later, they'll visit to see me snipped away—they covet my Golden Fabric, and I'd be a fool not to notice how they fear all the garments my scissors may create.
   PL: Słyszałam pogłoski o tych czerwonych. Hm, hm. Przeszyli sobie wnętrze czerwoną nicią, więc i zamiary mają widoczne jak na dłoni.\n Pewnie niedługo zechcą mnie odciąć. Bo marzy im się moja Złota Tkanina i boją się wszystkich ubrań, które jeszcze uszyję.
590. [Kwestia głosowa [smalltalk_10917_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_5].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Kwestia głosowa [smalltalk_10917_5] (Post-Uptie Chat 2)] 백화점의 모든 옷에는 실이 필요해. 모두가 욕망하는 옷도, 혐오하는 옷도, 결국 한 올의 실에서부터 시작돼. 그 실이 마련됐다면, 나머지는 내 가위날과 못이 할 일이지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=smalltalk_10917_5].dlg
   limit: do 300 znaków
   EN: The fabric that goes into every article of clothing within the Grand Magasin, be it desired or abhorred, begins with a single thread. Procure the thread, and we need only a nail to complete the rest. And my scissorblades, of course.
   PL: Każde ubranie w domu towarowym potrzebuje nici. I to, którego wszyscy pożądają, i to, którym się brzydzą, zaczyna się od jednej nitki. Kiedy nić jest gotowa, resztą zajmą się moje nożyce i gwóźdź.
592. [Kwestia głosowa [neglect_10917_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=neglect_10917_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Kwestia głosowa [neglect_10917_1] (Idle)] …자, 됐다. 감침질을 해두었으니, 오랫동안 너덜거리지 않을 거야.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=neglect_10917_1].dlg
   limit: do 140 znaków
   EN: ... There, done and done. I put in a careful whipstitch. The edge won't unravel again for a good long while.
   PL: …No, gotowe. Obrzuciłam brzegi, więc długo nie będą się strzępić.
594. [Kwestia głosowa [gacksung_10917_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=gacksung_10917_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Kwestia głosowa [gacksung_10917_1] (Uptying)] 나는 무엇이든 지어. 찢어진 것도, 타버린 것도, 아직 태어나지 않은 것도, 이제 곧 잠에 들 것까지도.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=gacksung_10917_1].dlg
   limit: do 180 znaków
   EN: Torn or burnt—bring the imperfect to me, and by my fingers they will be made whole. Even the unborn... and those drifting into sleep.
   PL: Uszyję wszystko. To, co podarte, to, co spalone, to, co się jeszcze nie narodziło, i nawet to, co zaraz zaśnie.
596. [Kwestia głosowa [formation_10917_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=formation_10917_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Kwestia głosowa [formation_10917_1] (Deployment)] 무언가를 자르고 싶다는 열망으로 가득한 눈이네. 무엇을 자르고 싶은지, 내게 말해줄래?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=formation_10917_1].dlg
   limit: do 150 znaków
   EN: I can see the desire to go <i>snip-snip!</i> in your eyes. Why don't you tell me what you'd like to put the scissors to?
   PL: Masz oczy pełne pragnienia, żeby coś przeciąć. Powiesz mi, co to takiego?
598. [Kwestia głosowa [battleentry_10917_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battleentry_10917_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Kwestia głosowa [battleentry_10917_1] (Stage Entry)] 끊어질 각오는 되었을까?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battleentry_10917_1].dlg
   limit: do 120 znaków
   EN: Are you prepared to be snipped away?
   PL: Gotowi na odcięcie?
600. [Kwestia głosowa [battle_select_10917_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_select_10917_1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Kwestia głosowa [battle_select_10917_1] (Viewed in Battle)] …저것에는 어떤 조각을 덧대어야 꿰매기 좋을까.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_select_10917_1].dlg
   limit: do 120 znaków
   EN: ... Which patch of fabric should I lay over that one to make the stitching easier?
   PL: …Jaką łatkę na to nałożyć, żeby dobrze się zszywało.
602. [Kwestia głosowa [battle_endcommand_10917_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_endcommand_10917_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Kwestia głosowa [battle_endcommand_10917_1] (Commencing Attack)] 실에서 바늘로.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_endcommand_10917_1].dlg
   limit: do 120 znaków
   EN: From thread to needle.
   PL: Z nici na igłę.
604. [Kwestia głosowa [battle_enemy_break_10917_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_enemy_break_10917_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Kwestia głosowa [battle_enemy_break_10917_1] (Enemy Stagger)] 결을 따라…
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_enemy_break_10917_1].dlg
   limit: do 120 znaków
   EN: Cut away along the grain...
   PL: Wzdłuż włókna…
606. [Kwestia głosowa [battle_break_10917_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_break_10917_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [Kwestia głosowa [battle_break_10917_1] (Staggered)] …실 한가닥에 매달린 삶.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_break_10917_1].dlg
   limit: do 120 znaków
   EN: ... Life hanging by a thread.
   PL: …Życie zawieszone na jednej nitce.
608. [Kwestia głosowa [battle_kill_10917_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_kill_10917_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Kwestia głosowa [battle_kill_10917_1] (Enemy Killed)] …마물러라.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_kill_10917_1].dlg
   limit: do 120 znaków
   EN: ... to finish the seam.
   PL: …I wykończyć szew.
610. [Kwestia głosowa [battle_dead_10917_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_dead_10917_1].desc
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [Kwestia głosowa [battle_dead_10917_1] (Death)] 단절되는 거구나… 이 모든 실들이…
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_dead_10917_1].dlg
   limit: do 120 znaków
   EN: So it's all coming apart now... every last thread...
   PL: Więc wszystko się zrywa… wszystkie te nici…
612. [Kwestia głosowa [choice_success_p_10917_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=choice_success_p_10917_2].desc
   (powtórzenie elementu 136 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Kwestia głosowa [choice_success_p_10917_2] (Check Passed)] 말했지? 내가 개켜둔 천들은 웬만해선 해지지 않는다구.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=choice_success_p_10917_2].dlg
   limit: do 120 znaków
   EN: Told you, didn't I? Once I've properly folded a piece of fabric, it doesn't fray so easily.
   PL: Mówiłam? Tkaniny, które poskładałam, nie strzępią się byle jak.
614. [Kwestia głosowa [choice_fail_n_10917_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=choice_fail_n_10917_1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
615. [Kwestia głosowa [choice_fail_n_10917_1] (Check Failed)] 네게 맞는 옷은 아니었나 봐. 조금 손봐야겠어.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=choice_fail_n_10917_1].dlg
   limit: do 120 znaków
   EN: Looks like the fit was wrong. I'll have to make a few alterations.
   PL: Chyba to ubranie nie było na ciebie. Trzeba będzie trochę poprawić.
616. [Kwestia głosowa [battle_clear_10917_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_clear_10917_1].desc
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [Kwestia głosowa [battle_clear_10917_1] (Victory Cry)] 얌전히 소리가 멎었네. 끊어질 각오는 되어있었나 봐?\n너의 남은 것들은… 음. 그래, 반듯하게 꿰매어 줄게. 르누아르들이 좋아할 거야.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_clear_10917_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You went quietly without much fuss. I suppose you really were prepared to be snipped away, hmm?\nAs for the pieces you've left behind... Hmm, sure. I'll stitch them together nice and neat.\nThe Noirs ought to love this.
   PL: Ucichło grzecznie. Widać byłeś gotów na odcięcie, co?\nTo, co z ciebie zostało… hm. Dobrze, zszyję to porządnie. Ludziom z Le Noir się spodoba.
618. [Kwestia głosowa [battle_clear_ex_10917_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_clear_ex_10917_1].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Kwestia głosowa [battle_clear_ex_10917_1] (Extra Conditions Fulfilled)] 옷감을 맵시 좋게 마르고, 바늘에 실을 꿰었으니…이제 꿰어 박고, 감쳐서, 공그러 마무리해야겠지.\n또 기울 게 있다면 다시 내게로 찾아와. 대신… 눈알은 이번보다 더 많이 가져와야 하는 거 알지?
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_clear_ex_10917_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The fabric's been cut to a flattering shape, and the needle's all threaded... Now all that's left is to stitch it in place, overcast the edges, and conceal the finish with a blind stitch.\nCome find me again if you ever need anything else altered. But next time... I'll be charging more eyeballs, okay?
   PL: Materiał zgrabnie skrojony, nić nawleczona… teraz tylko przeszyć, obrzucić i wykończyć krytym ściegiem.\nJeśli znów będzie coś do cerowania, przyjdź do mnie. Tylko… następnym razem przynieś więcej gałek ocznych, wiesz?
620. [Kwestia głosowa [battle_defeat_10917_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_defeat_10917_1].desc
   (powtórzenie elementu 144 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Kwestia głosowa [battle_defeat_10917_1] (Defeat Wail)] …솜씨가 좋네. 나를 끊어냈으니, 르누아르는 두 번 다시 내가 만든 원단을 손에 쥘 수 없을 거야.\n그래도 거센 박동을 눈에 담고 있는 너희라면… 내가 남긴 것들을 잘 써주겠지.
   źródło: PersonalityVoiceDlg/Voice_Rodion_Contem_10917.json :: dataList[id=battle_defeat_10917_1].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... You're pretty good. Now that you've snipped me away, you've denied the Noirs any possibility of procuring my fabrics again.\nThose eyes of yours have beheld such a fierce pulse... So I'm sure... you'll make good use of whatever remains of me.
   PL: …Zręczne ręce. Skoro mnie odcięliście, Le Noir już nigdy nie dostanie do rąk materiału mojej roboty.\nAle wy, z tym gwałtownym pulsem w oczach… dobrze wykorzystacie to, co po mnie zostanie.

## [?] Perky Penguins Sinnerling — Rodion — 펭귄반 수감생
- ID Tożsamości: `400033` (plik: `Personalities-x1p1c1.json`)

622. [Karta Tożsamości — tytuł] 펭귄반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400033].title
   limit: do 40 znaków
   EN: Perky Penguins Sinnerling
   PL: Grzeszniczek z grupy Pingwinków
623. [Karta Tożsamości — nazwa] 로쟈
   źródło: Personalities-x1p1c1.json :: dataList[id=400033].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Karta Tożsamości — nazwa z tytułem] 로쟈
   źródło: Personalities-x1p1c1.json :: dataList[id=400033].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Karta Tożsamości — opis] 로쟈의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400033].desc
   limit: do 120 znaków
   EN: Rodion's ??? Identity
   PL: Tożsamość nr ???: Rodion

## Kwestie testów Anomalii — Rodion: AbDlg_Rodion
- plik gry: `AbDlg_Rodion.json`

626. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 야, 이거 못하면 나 손목 건다. 응?
   źródło: AbDlg_Rodion.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Look, I’ll lop off my hand if I somehow don’t make it. Deal?
   PL: Słuchaj, jak to zawalę, daję sobie rękę uciąć. No?
627. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 쉬워보이네. 나한테 맡겨.
   źródło: AbDlg_Rodion.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: The odds are nice. Leave it to me.
   PL: Wygląda na łatwe. Zostaw to mnie.
628. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 해보지 뭐. 나 믿지?
   źródło: AbDlg_Rodion.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: Sure, why not. You trust me, yeah?
   PL: No to spróbuję. Ufasz mi, nie?
629. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 약~간의 운이 필요할 것 같긴 해.
   źródło: AbDlg_Rodion.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: This might take a tiiiiny bit of luck to pull off.
   PL: Przydałoby się odrobi~nkę szczęścia.
630. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 나는 빼줘, 알았지?
   źródło: AbDlg_Rodion.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Leave me out of this, m’kay?
   PL: Mnie w to nie mieszaj, dobra?
631. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 딴 애들이었으면 못했을걸?
   źródło: AbDlg_Rodion.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: I bet the others woulda gone bust.
   PL: Reszta by nie dała rady, założę się.
632. [Test Anomalii — 흑운회 로쟈 (Kurokumo Rodion) — kwestia] 내가 경고했었잖아.
   źródło: AbDlg_Rodion.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Totally warned ya.
   PL: A nie mówiłam?
633. [Test Anomalii — 로쟈 (Rodion) — kwestia] 야, 이거 못하면 나 손목 건다. 응?
   źródło: AbDlg_Rodion.json :: dataList[id=8].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   (powtórzenie elementu 626 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
634. [Test Anomalii — 로쟈 (Rodion) — kwestia] 쉬워보이네. 나한테 맡겨.
   źródło: AbDlg_Rodion.json :: dataList[id=9].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   (powtórzenie elementu 627 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Test Anomalii — 로쟈 (Rodion) — kwestia] 해보지 뭐. 나 믿지?
   źródło: AbDlg_Rodion.json :: dataList[id=10].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   (powtórzenie elementu 628 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
636. [Test Anomalii — 로쟈 (Rodion) — kwestia] 약~간의 운이 필요할 것 같긴 해.
   źródło: AbDlg_Rodion.json :: dataList[id=11].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   (powtórzenie elementu 629 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Test Anomalii — 로쟈 (Rodion) — kwestia] 나는 빼줘, 알았지?
   źródło: AbDlg_Rodion.json :: dataList[id=12].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Test Anomalii — 로쟈 (Rodion) — kwestia] 딴 애들이었으면 못했을걸?
   źródło: AbDlg_Rodion.json :: dataList[id=13].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
639. [Test Anomalii — 로쟈 (Rodion) — kwestia] 내가 경고했었잖아.
   źródło: AbDlg_Rodion.json :: dataList[id=14].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 632 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
